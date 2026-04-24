import random

# Class that connects the board and its parameters
class Board:
    def __init__(self, length: int, width: int, template: list[str] = []) -> None:
        self.length = length # x-accis
        self.width = width   # y-accis
        if not template:
            self.plan = ['_' for _ in range(length * width)]
        else:
            self.plan = template # Mostly for testing where it's prefereble to have full control over the board

    def __str__(self) -> str:
        result: str = ""
        for y in range(self.width):
            result += ' '.join(self.plan[y * self.length : (y+1) * self.length])
            result += '\n'
        return result

class Position:
    def __init__(self, posX: int, posY: int) -> None:
        self.x = posX
        self.y = posY

    def __eq__(self, other) -> bool:
        if self.x == other.x and self.y == other.y:
            return True
        else:
            return False

class Move:
    def __init__(self, start_pos: Position, end_pos: Position):
        self.fromX, self.fromY = start_pos.x, start_pos.y
        self.toX, self.toY = end_pos.x, end_pos.y

# Randomly chooses starting and finishing positions and
# positions of the obstacles
def generate_board(board: list[str], spawn_obstacles: bool = True, obstacles: dict[str, int] = {'0': 1, '1': 1}) -> None:
    # Error handling before main iteration
    if obstacles['0'] > 1:
        raise(Exception("There cannot be more than 1 starting point"))

    if sum(obstacles.values()) > len(board):
        raise(Exception("There are more obstacles than squares ont he board"))

    # Going throug the dictionary and placing each obstacle
    for obstacle, amount in obstacles.items():
        if obstacle in ['0', '1']:
            for _ in range(amount):
                pos = random.randint(0, len(board) - 1)
                # rerolling position untill it is empty
                while board[pos] != '_':
                    pos = random.randint(0, len(board) - 1)
                board[pos] = obstacle

        elif (obstacle not in ['0', '1']) and spawn_obstacles:
            for _ in range(amount):
                pos = random.randint(0, len(board) - 1)
                # rerolling position untill it is empty
                while board[pos] != '_':
                    pos = random.randint(0, len(board) - 1)
                board[pos] = obstacle

# Finds all possible moves
def find_all_moves(board: Board, curr_pos: Position) -> list[Move]:
    moves: list[Move] = []

    if curr_pos.x - 1 >= 0 and board.plan[curr_pos.y * board.length + curr_pos.x - 1] in ['_', '1']:
        moves.append(Move(curr_pos, Position(curr_pos.x - 1, curr_pos.y)))
    if curr_pos.x + 1 < board.length and board.plan[curr_pos.y * board.length + curr_pos.x + 1] in ['_', '1']:
        moves.append(Move(curr_pos, Position(curr_pos.x + 1, curr_pos.y)))
    if curr_pos.y - 1 >= 0 and board.plan[(curr_pos.y - 1) * board.length + curr_pos.x] in ['_', '1']:
        moves.append(Move(curr_pos, Position(curr_pos.x, curr_pos.y - 1)))
    if curr_pos.y + 1 < board.width and board.plan[(curr_pos.y + 1) * board.length + curr_pos.x] in ['_', '1']:
        moves.append(Move(curr_pos, Position(curr_pos.x, curr_pos.y + 1)))

    return moves

# Takes board and amount of move tokens and returns a list of
# moves needed to reach targer. Uses dfs ot reach the taget.
# moves <= tokens
def find_path(board: Board, tokens: int) -> list[Move]:
    start_pos: Position = Position(0, 0)
    end_pos: Position = Position(0, 0)

    # Locating starting position
    for i in range(len(board.plan)):
        if board.plan[i] == '0':
            start_pos.x = i % board.length
            start_pos.y = i // board.length

    # BFS scans the board and finds the move
    queue: list[Position] = [start_pos]
    # visited: list = [(start_pos.x, start_pos.y)] # Storing visited squares to not visit them twice
    visited: dict[tuple, Position] = {}           # Storing positions and moves that lead to them. Needed to get full path

    while queue and tokens > 0:
        size = len(queue)

        for _ in range(size):
            curr_pos = queue.pop(0)
            moves = find_all_moves(board, curr_pos)

            for move in moves:
                if (move.toX, move.toY) not in visited:
                    queue.append(Position(move.toX, move.toY))
                    # visited.append((move.toX, move.toY))
                    visited[(move.toX, move.toY)] = curr_pos

            if board.plan[curr_pos.y * board.length + curr_pos.x] == '1':
                end_pos = curr_pos
                tokens = -1
                break

        tokens -= 1

    if tokens == 0:
        raise(Exception("The target is out of reach due to lacking movement range"))
    elif tokens > 0:
        raise(Exception("The target is out of range, likely due to being behind the unpassable wall"))

    # Gaining actual path
    correct_moves: list[Move] = []
    curr_pos = end_pos
    while curr_pos != start_pos:
        prev_pos = visited[(curr_pos.x, curr_pos.y)]
        correct_moves.append(Move(prev_pos, curr_pos))
        curr_pos = prev_pos

    correct_moves.reverse()
    return correct_moves

class Test:
    def __init__(self):
        return

    def test_board_generation(self) -> None:
        # Test 1: no obstacles, default
        print(
            "Test 1: no obstacles, just 1 start and 1 end.\n"
            "board:"
        )
        board1: list[str] = [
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
        board2: list[str] = [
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
        board3: list[str] = [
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
        board4: list[str] = [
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
        # Test 1: simple test
        print("\nTest 1: obtaining correct moves\n result:")
        board1 = Board(template=[
            '0', '_', '_',
            'b', 'b', '_',
            '_', '_', '_',
            '1', 'b', '_',
            '_', '_', '_',
        ], length=3, width=5)
        moves1 = find_path(board1, 10)

        for move in moves1[1:]:
            board1.plan[move.fromY * board1.length + move.fromX] = 'x'
        print(board1)

        # Test 2: out of movement range
        print("\nTest 2: The goal is out of movement range\n error:")
        board2 = Board(template=[
            '0', '_', '_',
            '_', '_', '_',
            '_', 'b', '_',
            '_', '_', '1',
            '_', '_', '_',
        ], length=3, width=5)
        try:
            moves2 = find_path(board2, 4)
            for move in moves2[1:]:
                board2.plan[move.fromY * board2.length + move.fromX] = 'x'
            print(board2)
        except Exception as e:
            print(e)

        # Test 3: unpassable wall
        print("\nTest 3: The goal is behind the wall\n error:")
        board3 = Board(template=[
            '0', '_', '_',
            '_', '_', '_',
            '_', '_', '_',
            '_', 'B', 'B',
            '_', 'B', '1',
        ], length=3, width=5)
        try:
            moves3 = find_path(board3, 10)
            for move in moves3[1:]:
                board3.plan[move.fromY * board3.length + move.fromX] = 'x'
            print(board3)
        except Exception as e:
            print(e)
