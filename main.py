from lib import *

# Board yet to be filled with it's parameters. Implemented as single
# array to consume less memory ig
def mainloop():
    while True:
        try:
            print("Let's generate board. Enter the dimensions in the format 'LxW'")
            print("NOTE: the numbers shouldn't be too big, recommended value is 10x10")
            dimensions = str(input())
            length, width = dimensions.split('x')

            board: Board = Board(length=int(length), width=int(width))

            generate_board(board.plan, True, {'0': 1, '1': 1, 'B': 28})

            # Pathfinding
            moves: list[Move] = find_path(board=board, tokens=5)
            for move in moves[1:]:
                board.plan[move.fromY * board.length + move.fromX] = 'x'
            print(board)

        except Exception as e:
            print(e)

        ans = input("Would you like to continue? [Y/n]: ")
        if ans in ['', 'y', 'Y', "yes", "Yes"]:
            continue
        elif ans in ['n', 'N', 'no', 'No']:
            print("Wraping up...")
            break
        else:
            print("Unsupported answer. Assuming 'yes'.")
            continue

def main(debug_mode: str = "") -> None:
    if debug_mode == "board_gen":
        test_run = Test()
        test_run.test_board_generation()
        return

    elif debug_mode == "pathfinding":
        test_run = Test()
        test_run.test_pathfinding()
        return

    else:
        mainloop()


main()
