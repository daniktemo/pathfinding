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

def main(debug_mode: str = "") -> None:
    if debug_mode == "board_gen":
        test_run = lib.Test()
        test_run.test_board_generation()
        return

    if debug_mode == "pathfinding":
        test_run = lib.Test()
        test_run.test_pathfinding()
        return

    while True:
        try:
            lib.generate_board(board, True, {'0': 1, '1': 1, 'b': 10})
            moves: list[lib.Move] = lib.find_path(board, 10)
            for move in moves:
                print(move)
        except Exception as e:
            print(e)

main("board_gen")
