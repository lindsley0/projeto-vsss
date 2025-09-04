# zagueiro_amarelo.py

class ZagueiroAmarelo:
    def __init__(self, robot_index, field_data, control):
        self.robot_index = robot_index
        self.field_data = field_data
        self.control = control

    def update(self):
        try:
            # Verifica se índice é válido
            if self.robot_index >= len(self.field_data.foes):
                print(f"[ERRO] Robô zagueiro amarelo {self.robot_index} não existe em field_data.foes")
                return

            robo = self.field_data.foes[self.robot_index]
            ball = self.field_data.ball

            # Se não tem dados ainda
            if robo is None or ball is None:
                print(f"[ERRO] Posição indisponível (robo={robo}, bola={ball})")
                return

            # Zagueiro se posiciona entre a bola e o gol amarelo
            target_x = (ball.position.x - 0.5) / 2  # puxando para o lado esquerdo
            target_y = ball.position.y

            dx = target_x - robo.position.x
            dy = target_y - robo.position.y

            # Atualização de posição (só local, não afeta o FIRASim)
            robo.position.x += dx * 0.5
            robo.position.y += dy * 0.5

            # Velocidade proporcional
            vx = dx * 4.0
            vy = dy * 4.0

            # Envia comando para o FIRASim
            self.control.transmit_robot(self.robot_index, vx, vy)

        except Exception as e:
            print(f"[ERRO Zagueiro Amarelo] {e}")
