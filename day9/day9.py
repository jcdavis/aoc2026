import argparse
import sys

sys.setrecursionlimit(20000)

def deduce(board: list[list[str]], i: int, j: int) -> set[str]:
    top_force = i > 0 and board[i-1][j] in ['|', 'F', '7']
    top_block = i == 0 or board[i-1][j] in ['#', '-', 'L', 'J']
    bottom_force = i < len(board)-1 and board[i+1][j] in ['|', 'L', 'J']
    bottom_block = i == len(board)-1 or board[i+1][j] in ['#', '-', 'F', '7']
    left_force = j > 0 and board[i][j-1] in ['-', 'F', 'L']
    left_block = j == 0 or board[i][j-1] in ['#', '|', '7', 'J']
    right_force = j < len(board[0])-1 and board[i][j+1] in ['-', '7', 'J']
    right_block = j == len(board[0])-1 or board[i][j+1] in ['#', '|', 'F', 'L']

    candidates = set(['-', '|', 'F', '7', 'L', 'J'])

    if top_block:
        candidates.discard('|')
        candidates.discard('J')
        candidates.discard('L')
    if top_force:
        candidates.discard('-')
        candidates.discard('F')
        candidates.discard('7')
    if bottom_block:
        candidates.discard('|')
        candidates.discard('F')
        candidates.discard('7')
    if bottom_force:
        candidates.discard('-')
        candidates.discard('J')
        candidates.discard('L')
    if left_block:
        candidates.discard('-')
        candidates.discard('J')
        candidates.discard('7')
    if left_force:
        candidates.discard('|')
        candidates.discard('F')
        candidates.discard('L')
    if right_block:
        candidates.discard('-')
        candidates.discard('F')
        candidates.discard('L')
    if right_force:
        candidates.discard('|')
        candidates.discard('J')
        candidates.discard('7')

    return candidates

def is_valid(board: list[list[str]], expected_loop_size: int) -> bool:
    visited = set()
    tovisit = [(0,0)]
    # hack
    assert(board[0][0] != '#')
    while len(tovisit) > 0:
        (i,j) = tovisit.pop()
        if (i,j) in visited:
            continue
        visited.add((i, j))
        if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]):
            raise(RuntimeError(f'{i},{j} OOB'))
        c = board[i][j]

        assert(c != '#')
        assert(c != '.')
        if c == '|' or c == 'L' or c == 'J':
            tovisit.append((i-1, j))
        if c == '|' or c == 'F' or c == '7':
            tovisit.append((i+1, j))
        if c == '-' or c == 'J' or c == '7':
            tovisit.append((i, j-1))
        if c == '-' or c == 'F' or c == 'L':
            tovisit.append((i, j+1))

    return len(visited) == expected_loop_size

def backtrack(board: list[list[str]], pos: int, expected_loop_size) -> bool:
    global attempts
    while True:
        if pos == len(board)*len(board[0]):
            return is_valid(board, expected_loop_size)
        i = pos // len(board[0])
        j = pos % len(board[0])
        if board[i][j] == '.':
            break
        pos += 1

    for c in deduce(board, i, j):
        board[i][j] = c
        forced = forced_moves(board)
        # print(f'Placing {c} at {i},{j} forced len({forced})')
        #print(f'Attempting to place {c} at {i},{j}')
        if backtrack(board, pos + 1, expected_loop_size):
            return True
        for (ni, nj) in forced:
            board[ni][nj] = '.'
    board[i][j] = '.'
    return False


costs = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '#': 0,
    '.' : 0
}

def cost(board: list[list[str]]) -> int:
    cost = 0
    for (i, row) in enumerate(board):
        for (j, c) in enumerate(row):
            pos = 1+i+1000*j
            cost += pos*costs[c]
    return cost

def forced_moves(board: list[list[str]]) -> list[(int, int)]:
    placed = []
    while True:
        changed = 0
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == '.':
                    candidates = deduce(board, i, j)
                    if len(candidates) == 1:
                        board[i][j] = next(iter(candidates))
                        placed.append((i, j))
                        changed += 1
        if changed == 0:
            break
    return placed

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()
    board = []
    with open(args.file) as file:
        for line in file.readlines():
            board.append([c for c in line.strip()])

    # Place all tiles with only 1 possible value
    forced_moves(board)

    for row in board:
        print("".join(row))

    expected_loop_size = len(board) * len(board[0])
    for row in board:
        for c in row:
            if c == '#':
                expected_loop_size -= 1
    assert(backtrack(board, 0, expected_loop_size))
    #print(board)
    print(cost(board))

if __name__ == "__main__":
    main()