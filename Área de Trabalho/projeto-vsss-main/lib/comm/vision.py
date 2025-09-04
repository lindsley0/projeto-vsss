# lib/comm/vision.py
import logging
import numpy as np
from google.protobuf.json_format import MessageToDict
from .receiver import Receiver
from .protocols import packet_pb2
from ..core.data import FieldData, EntityData, Pose2D
from .thread_job import Job


class ProtoVision(Receiver):
    """
    Recebe pacotes do FIRASim e atualiza um FieldData com posição e velocidade
    da bola e dos robôs de ambos os times.
    """
    def __init__(self, team_color_yellow: bool, field_data: FieldData = None,
                 vision_ip='224.0.0.1', vision_port=10002):
        super().__init__(vision_ip, vision_port)
        self.team_color_yellow = team_color_yellow
        self.field_data = field_data if field_data else FieldData()

    def receive(self):
        """Recebe os dados do Receiver"""
        return super().receive()

    def receive_dict(self):
        """Recebe o pacote Protobuf e converte em dict"""
        data = self.receive()
        env = packet_pb2.Environment()
        try:
            env.ParseFromString(data)
        except Exception as e:
            logging.error(f"Erro ao decodificar pacote Protobuf: {e}")
            return {}

        # converte em dict para facilitar acesso
        return MessageToDict(env, preserving_proto_field_name=True)

    def update(self):
        """Atualiza o FieldData interno com os dados recebidos"""
        if self.field_data is None:
            logging.error("FieldData não instanciado")
            return

        vision_dict = self.receive_dict()
        if not vision_dict:
            return

        self._update_field_data_from_dict(self.field_data, vision_dict)

    def _update_entity_from_dict(self, entity: EntityData, data: dict, rotate_field=False):
        """Atualiza posição e velocidade de uma entidade (bola ou robô)"""
        multiplier = -1 if rotate_field else 1
        sum_to_angle = np.pi if rotate_field else 0

        entity.position.x = data.get('x', 0) * multiplier
        entity.position.y = data.get('y', 0) * multiplier
        entity.position.theta = self._normalize_angle(data.get('orientation', 0) + sum_to_angle)

        entity.velocity.x = data.get('vx', 0) * multiplier
        entity.velocity.y = data.get('vy', 0) * multiplier
        entity.velocity.theta = data.get('vorientation', 0)

    def _update_field_data_from_dict(self, field_data: FieldData, data: dict):
        """Atualiza o FieldData completo a partir do dict do FIRASim"""
        if self.team_color_yellow:
            team_list = data.get('robots_yellow', [])
            foe_list = data.get('robots_blue', [])
            rotate_field = True
        else:
            team_list = data.get('robots_blue', [])
            foe_list = data.get('robots_yellow', [])
            rotate_field = False

        # Atualiza bola
        if 'ball' in data:
            self._update_entity_from_dict(field_data.ball, data['ball'], rotate_field)

        # Atualiza robôs do time
        for i, robot in enumerate(team_list):
            if i < len(field_data.robots):
                self._update_entity_from_dict(field_data.robots[i], robot, rotate_field)

        # Atualiza robôs adversários
        for i, robot in enumerate(foe_list):
            if i < len(field_data.foes):
                self._update_entity_from_dict(field_data.foes[i], robot, rotate_field)

    def _normalize_angle(self, angle):
        """Normaliza o ângulo para [-pi, pi]"""
        angle = angle % (2 * np.pi)
        if angle > np.pi:
            angle -= 2 * np.pi
        return angle

    def get_field_data(self):
        """Retorna o FieldData atualizado"""
        return self.field_data


class ProtoVisionThread(Job):
    """
    Roda a atualização de visão em thread separada.
    """
    def __init__(self, team_color_yellow: bool, field_data: FieldData = None,
                 vision_ip='224.0.0.1', vision_port=10002):
        self.vision = ProtoVision(team_color_yellow, field_data, vision_ip, vision_port)
        super().__init__(self.vision.update)
