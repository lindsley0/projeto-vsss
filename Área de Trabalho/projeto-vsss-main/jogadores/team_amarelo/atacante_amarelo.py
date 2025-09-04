# atacante_amarelo.py
import math

class AtacanteAmarelo:
    def __init__(self, robot_index, field_data, control):
        self.robot_index = robot_index
        self.field_data = field_data
        self.control = control

    def update(self):
        try:
            # Garante que o índice existe
            if self.robot_index >= len(self.field_data.foes):
                print(f"[ERRO] Robô atacante amarelo {self.robot_index} não existe em field_data.foes")
                return

            # Pega o robô adversário pelo índice
            robo = self.field_data.foes[self.robot_index]
            bola = self.field_data.ball

            # Se posições não foram atualizadas ainda, evita erro
            if robo is None or bola is None:
                print(f"[ERRO] Posição indisponível (robo={robo}, bola={bola})")
                return

            # Calcula vetor até a bola
            dx = bola.position.x - robo.position.x
            dy = bola.position.y - robo.position.y
            dist = math.sqrt(dx**2 + dy**2)

            # Se já está na bola -> ir para o gol adversário (gol azul, lado esquerdo)
            if dist < 0.2:
                goal_x, goal_y = -1.5, 0
                dx = goal_x - robo.position.x
                dy = goal_y - robo.position.y

            # Normalizar direção
            norm = math.sqrt(dx**2 + dy**2)
            if norm > 0:
                dx /= norm
                dy /= norm
            else:
                dx, dy = 0, 0  # evita divisão por zero

            # Velocidade (ganho ajustado)
            vx = dx * 1.5
            vy = dy * 1.5

            # Envia comando ao FIRASim
            self.control.transmit_robot(self.robot_index, vx, vy)

        except IndexError:
            print(f"[ERRO] Robô atacante amarelo {self.robot_index} não encontrado!")
        except Exception as e:
            print(f"[ERRO Atacante Amarelo] {e}")
