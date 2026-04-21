import random
import time
import lib

# Board yet to be filled. Implemented as single array
# to consume less memory ig
board = [
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_'
]


def main():
    try:
        lib.generate_board(board, True, {'0': 1, '1': 1, 'b': 10})
        moves: list[lib.Move] = lib.find_path(board, 10)
    except Exception as e:
        print(e)
