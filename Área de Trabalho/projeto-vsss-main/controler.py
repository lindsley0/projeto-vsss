# controler.py
import sys
import os
import threading
import time

# Adiciona a raiz do projeto ao sys.path para que 'lib' seja encontrado
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Verifica se existe a pasta 'lib' na raiz do projeto
LIB_DIR = os.path.join(BASE_DIR, "lib")
if os.path.isdir(LIB_DIR) and LIB_DIR not in sys.path:
    sys.path.insert(0, LIB_DIR)

from test_control import TestControl
from partida.tela_partida import Painel

# Bibliotecas FIRASim
from lib.comm.control import ProtoControl
from lib.core.data import FieldData
from lib.comm.vision import ProtoVision

def main():
    # ----------------------
    # Inicialização do FIRASim
    # ----------------------
    # Time azul
    control_azul = ProtoControl(team_color_yellow=False, control_ip="127.0.0.1", control_port=20011)
    # Time amarelo
    control_amarelo = ProtoControl(team_color_yellow=True, control_ip="127.0.0.1", control_port=20012)

    field_data = FieldData()
    vision = ProtoVision(team_color_yellow=False, field_data=field_data)

    # ----------------------
    # Inicializa o controlador
    # ----------------------
    controller = TestControl(field_data, control_azul, vision)
    painel = Painel(controller)

    # ----------------------
    # Inicializa variáveis internas para facilitar acesso
    # ----------------------
    team_azul = []
    team_amarelo = []
    ball = None

    # ----------------------
    # Atualização contínua do field_data
    # ----------------------
    def update_field_data():
        nonlocal team_azul, team_amarelo, ball
        while True:
            try:
                vision.update()  # atualiza a visão
                # Substituição feita aqui
                new_field_data = vision.get_field_data()  # FieldData atualizado pela thread

                # Só atualiza se houver dados válidos
                if (new_field_data and new_field_data.ball is not None and
                    all(r is not None for r in new_field_data.robots_blue) and
                    all(r is not None for r in new_field_data.robots_yellow)):

                    # Atualiza o controller
                    controller.field_data = new_field_data

                    # Converte para variáveis internas
                    team_azul = new_field_data.robots_blue
                    team_amarelo = new_field_data.robots_yellow
                    ball = new_field_data.ball

            except Exception as e:
                print(f"Erro lendo posições: {e}")
            time.sleep(0.05)

    threading.Thread(target=update_field_data, daemon=True).start()

    painel.root.mainloop()

if __name__ == "__main__":
    main()
