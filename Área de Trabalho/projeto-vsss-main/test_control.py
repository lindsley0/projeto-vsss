# test_control.py

import threading
import time
from jogadores.team_azul.atacante_azul import AtacanteAzul
from jogadores.team_azul.goleiro_azul import GoleiroAzul
from jogadores.team_azul.zagueiro_azul import ZagueiroAzul
from jogadores.team_amarelo.atacante_amarelo import AtacanteAmarelo
from jogadores.team_amarelo.goleiro_amarelo import GoleiroAmarelo
from jogadores.team_amarelo.zagueiro_amarelo import ZagueiroAmarelo

class TestControl:
    def __init__(self, field_data, control, vision):
        self.field_data = field_data
        self.control = control
        self.vision = vision

        # Controle da partida
        self.running = False

        # ----------------------
        # Robôs do time azul
        # ----------------------
        self.atacante_azul = AtacanteAzul(0, self.field_data, self.control)
        self.zagueiro_azul = ZagueiroAzul(1, self.field_data, self.control)
        self.goleiro_azul  = GoleiroAzul(2, self.field_data, self.control)

        self.robots = [self.goleiro_azul, self.zagueiro_azul, self.atacante_azul]

        # ----------------------
        # Robôs do time amarelo
        # ----------------------
        self.atacante_amarelo = AtacanteAmarelo(0, self.field_data, self.control)
        self.zagueiro_amarelo = ZagueiroAmarelo(1, self.field_data, self.control)
        self.goleiro_amarelo  = GoleiroAmarelo(2, self.field_data, self.control)

        self.robots_amarelo = [
            self.goleiro_amarelo, self.zagueiro_amarelo, self.atacante_amarelo
        ]

        # Thread para o loop contínuo dos robôs
        self.thread = threading.Thread(target=self._run_loop, daemon=True)
        self.thread.start()

    # --------------------------
    # Controle da partida
    # --------------------------
    def start(self):
        self.running = True
        print("Partida iniciada")

    def stop(self):
        self.running = False
        # parar todos os robôs
        for i in range(len(self.robots)):
            self.control.transmit_robot(i, 0, 0)
        # Substituição aqui: usar método genérico se transmit_robot_amarelo não existir
        for i in range(len(self.robots_amarelo)):
            if hasattr(self.control, "transmit_robot_amarelo"):
                self.control.transmit_robot_amarelo(i, 0, 0)
            else:
                self.control.transmit_robot(team_color_yellow=True, robot_index=i, vx=0, vy=0)
        print("Partida parada")

    def reset(self):
        self.stop()
        # Opcional: reposicionar bola e robôs no FIRASim
        print("Partida resetada")

    # --------------------------
    # Loop interno contínuo
    # --------------------------
    def _run_loop(self):
        """Loop interno que atualiza os robôs continuamente"""
        while True:
            if self.running:
                try:
                    # Atualiza dados do FIRASim em tempo real
                    # Substituição feita aqui
                    self.field_data = self.vision.get_field_data()

                    # Atualiza a lógica de cada robô azul
                    for robo in self.robots:
                        robo.update()

                    # Atualiza a lógica de cada robô amarelo
                    for robo in self.robots_amarelo:
                        robo.update()

                except Exception as e:
                    print(f"Erro no loop dos robôs: {e}")
            time.sleep(0.05)  # Atualização a cada 50ms

    def loop(self):
        """Método alternativo para rodar a lógica (não usado se _run_loop estiver ativo)"""
        while True:
            if self.running:
                for robo in self.robots:
                    robo.update()
                for robo in self.robots_amarelo:
                    robo.update()
            time.sleep(0.05) 
