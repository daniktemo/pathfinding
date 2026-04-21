import random
from enum import Enum

class Move(Enum):
    Up = [0, -1],
    Down = [0, 1],
    Left = [-1, 0],
    Right = [1, 0]

# Randomly chooses starting and finishing positions and
# positions of the obstacles
def generate_board(board: list[str], spawn_obstacles: bool = True, obstacles: dict[str, int] = {'0': 1, '1': 1}):
    # Error handling before main iteration
    if obstacles['0'] > 1:
        raise(Exception("There cannot be more than 1 starting point"))

    # Going throug the dictionary and placing each obstacle
    for obstacle, amount in obstacles.items():
        if obstacle == '0' or obstacle == '1':
            for _ in range(amount):
                pos = random.randint(0, len(board) - 1)
                board[pos] = obstacle

        elif obstacle != '0' or obstacle != '1' and spawn_obstacles:
            for _ in range(amount):
                pos = random.randint(0, len(board) - 1)
                board[pos] = obstacle

# Takes board and amount of move tokens and returns a list of moves
# needed to reach targer. Uses dfs ot reach the taget.
# moves <= tokens
def find_path(board: list[str], tokens: int) -> list[Move]:
    moves = []
    return moves

class Test:
    def test_board_generation(self):
        pass

    def test_pathfinding(self):
        pass
