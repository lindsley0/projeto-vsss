# goleiro.py

class GoleiroAzul:
    def __init__(self, robot_index, field_data, control):
        self.robot_index = robot_index
        self.field_data = field_data
        self.control = control
        self.area_x = 0.5  # limite da área do gol azul

    def update(self):
        try:
            # Verifica se o índice é válido
            if self.robot_index >= len(self.field_data.robots):
                print(f"[ERRO] Robô goleiro {self.robot_index} não existe em field_data.robots")
                return

            robo = self.field_data.robots[self.robot_index]
            ball = self.field_data.ball

            # Se ainda não há dados do FIRASim
            if robo is None or ball is None:
                print(f"[ERRO] Posição indisponível (robo={robo}, bola={ball})")
                return

            # Goleiro acompanha a bola apenas dentro da sua área
            target_x = max(min(ball.position.x, self.area_x), 0)
            target_y = ball.position.y

            dx = target_x - robo.position.x
            dy = target_y - robo.position.y

            # Atualização de posição (apenas local)
            robo.position.x += dx * 0.5
            robo.position.y += dy * 0.5

            # Velocidades proporcionais
            vx = dx * 4.0
            vy = dy * 4.0

            # Envia para o FIRASim
            self.control.transmit_robot(self.robot_index, vx, vy)

        except IndexError:
            print(f"[ERRO] Robô goleiro {self.robot_index} não encontrado!")
        except Exception as e:
            print(f"[ERRO Goleiro] {e}")



