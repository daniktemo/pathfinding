import time
from lib import Board, Move, Test, generate_board, find_path

# Board yet to be filled with it's parameters. Implemented as single
# array to consume less memory ig
board = Board(board=[
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_',
    '_', '_', '_', '_', '_', '_', '_', '_'
], length=8, width=9)

def main(debug_mode: str = "") -> None:
    if debug_mode == "board_gen":
        test_run = Test()
        test_run.test_board_generation()
        return

    if debug_mode == "pathfinding":
        test_run = Test()
        test_run.test_pathfinding()
        return


    try:
        generate_board(board.plan, True, {'0': 1, '1': 1, 'b': 10})
        moves: list[Move] = find_path(board=board, tokens=10)
        for move in moves:
            board.plan[move.toY * board.length + move.toX] = 'x'
        print(board)

    except Exception as e:
        print(e)

main()
