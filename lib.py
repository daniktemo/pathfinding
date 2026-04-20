class Move:
    def __init__(self, X0: int, Y0: int, X1: int, Y1: int):
        self.fromX = X0
        self.fromY = Y0
        self.toX = X1
        self.toY = Y1

# Takes board and number of move tokens and returns a list of moves
# needed to reach targer
def find_path(board: list[str], tokens: int) -> list[Move]:
    pass