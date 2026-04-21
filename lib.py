import random
from enum import Enum

class Move(Enum):
    Up = [0, -1],
    Down = [0, 1],
    Left = [-1, 0],
    Right = [1, 0]

# Randomly chooses starting and finishing positions and
# positions of the obstacles
def generate_board(board: list[str], spawn_obstacles: bool = True, obstacles: dict[str, int] = {'0': 1, '1': 1}) -> None:
    # Error handling before main iteration
    if obstacles['0'] > 1:
        raise(Exception("There cannot be more than 1 starting point"))

    # Going throug the dictionary and placing each obstacle
    for obstacle, amount in obstacles.items():
        if obstacle == '0' or obstacle == '1':
            for _ in range(amount):
                pos = random.randint(0, len(board) - 1)
                # rerolling position untill it is empty
                while board[pos] != '_':
                    pos = random.randint(0, len(board) - 1)
                board[pos] = obstacle

        elif (obstacle != '0' or obstacle != '1') and spawn_obstacles:
            for _ in range(amount):
                pos = random.randint(0, len(board) - 1)
                # rerolling position untill it is empty
                while board[pos] != '_':
                    pos = random.randint(0, len(board) - 1)
                board[pos] = obstacle

# Takes board and amount of move tokens and returns a list of moves
# needed to reach targer. Uses dfs ot reach the taget.
# moves <= tokens
def find_path(board: list[str], tokens: int) -> list[Move]:
    moves: list[Move] = []
    return moves

class Test:
    def __init__(self):
        return

    def test_board_generation(self) -> None:
        # Test 1: no obstacles, default
        print(
            "Test 1: no obstacles, just 1 start and 1 end.\n"
            "board:"
        )
        board1 = [
            '_', '_', '_',
            '_', '_', '_',
            '_', '_', '_'
        ]
        generate_board(board1, False)
        for y in range(3):
            print(board1[y*3], board1[1 + y*3], board1[2 + y*3])

        # Test 2: some obstacles present
        print(
            "Test 2: some obstacles, 1 start and 1 end.\n"
            "board:"
        )
        board2 = [
            '_', '_', '_',
            '_', '_', '_',
            '_', '_', '_'
        ]
        generate_board(board2, True, {'0': 1, '1': 1, 'b': 2, 'w': 1})
        for y in range(3):
            print(board2[y*3], board2[1 + y*3], board2[2 + y*3])

        # Test 3: obstacles included, but disabled, 1 beginning, 2 ends
        print(
            "Test 3: obstacles disabled, 1 start and 2 ends.\n"
            "board:"
        )
        board3 = [
            '_', '_', '_',
            '_', '_', '_',
            '_', '_', '_'
        ]
        generate_board(board3, False, {'0': 1, '1': 2, 'b': 2})
        for y in range(3):
            print(board3[y*3], board3[1 + y*3], board3[2 + y*3])

        # Test 4: no obstacles, 2 beinnings and 1 end (should except)
        print(
            "Test 4: 2 stars, 1 ends, controlled error.\n"
            "error:"
        )
        board4 = [
            '_', '_', '_',
            '_', '_', '_',
            '_', '_', '_'
        ]
        try:
            generate_board(board4, False, {'0': 2, '1': 1, 'b': 2})
            for y in range(3):
                print(board4[y*3], board4[1 + y*3], board4[2 + y*3])
        except Exception as e:
            print(e)

    def test_pathfinding(self) -> None:
        pass
