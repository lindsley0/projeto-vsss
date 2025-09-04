FIELD_WIDTH = 1.3
FIELD_LENGTH = 1.5

GOAL_WIDTH = 0.4
GOAL_DEPTH = 0.1

GOAL_AREA_WIDTH = 0.7
GOAL_AREA_DEPTH = 0.15

ROBOT_SIZE = 0.075
WHEEL_RADIUS = 0.025
BALL_RADIUS = 0.02135


class Pose2D:
    def __init__(self, x: float = 0, y: float = 0, theta: float = 0):
        self.x = x
        self.y = y
        self.theta = theta

    def __str__(self):
        return f'x: {self.x:.02f}  y: {self.y:.02f}  th: {self.theta:.02f}'

    def __repr__(self):
        return f'Pose2D({self})'


class EntityData:
    def __init__(self):
        self.position = Pose2D()
        self.velocity = Pose2D()

    def __str__(self):
        return (
            f'Position: {self.position}\n'
            f'Velocity: {self.velocity}\n'
        )

    def __repr__(self):
        return f'EntityData({self})'


class FieldData:
    def __init__(self):
        # Estrutura nativa do FIRASim (3 robôs por time)
        self.robots_blue = [EntityData() for _ in range(3)]
        self.robots_yellow = [EntityData() for _ in range(3)]

        # Bola
        self.ball = EntityData()

    # Acesso por papéis (índices fixos: 0=goleiro, 1=zagueiro, 2=atacante)
    def goleiro_azul(self): return self.robots_blue[0]
    def zagueiro_azul(self): return self.robots_blue[1]
    def atacante_azul(self): return self.robots_blue[2]

    def goleiro_amarelo(self): return self.robots_yellow[0]
    def zagueiro_amarelo(self): return self.robots_yellow[1]
    def atacante_amarelo(self): return self.robots_yellow[2]

    def __str__(self):
        msg = f'BALL\n{self.ball}'
        for i, r in enumerate(self.robots_blue):
            msg += f'\nROBOT_BLUE_{i}\n{r}'
        for i, r in enumerate(self.robots_yellow):
            msg += f'\nROBOT_YELLOW_{i}\n{r}'
        return msg

    def __repr__(self):
        return f'FieldData({self})'
