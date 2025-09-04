# zagueiro.py
class ZagueiroAzul:
    def __init__(self, robot_index, field_data, control):
        self.robot_index = robot_index
        self.field_data = field_data
        self.control = control

    def update(self):
        try:
            # Garante que o índice existe
            if self.robot_index >= len(self.field_data.robots):
                print(f"[ERRO] Robô zagueiro {self.robot_index} não existe em field_data.robots")
                return

            robo = self.field_data.robots[self.robot_index]
            ball = self.field_data.ball

            # Se ainda não há dados atualizados
            if robo is None or ball is None:
                print(f"[ERRO] Posição indisponível (robo={robo}, bola={ball})")
                return

            # Zagueiro tenta se posicionar entre a bola e o gol
            target_x = (ball.position.x + 0.5) / 2  # aproxima do meio do campo
            target_y = ball.position.y

            dx = target_x - robo.position.x
            dy = target_y - robo.position.y

            # Atualiza posição (simulação interna, não no FIRASim)
            robo.position.x += dx * 0.5
            robo.position.y += dy * 0.5

            # Calcula velocidade proporcional
            vx = dx * 4.0
            vy = dy * 4.0

            # Envia comando ao FIRASim
            self.control.transmit_robot(self.robot_index, vx, vy)

        except IndexError:
            print(f"[ERRO] Robô zagueiro {self.robot_index} não encontrado!")
        except Exception as e:
            print(f"[ERRO Zagueiro] {e}")

