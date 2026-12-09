import argparse

def deduce(board: list[list[str]], i: int, j: int) -> str | None:
    top_force = i > 0 and board[i-1][j] in ['|', 'F', '7']
    top_block = i == 0 or board[i-1][j] in ['#', '-', 'L', 'J']
    bottom_force = i < len(board)-1 and board[i+1][j] in ['|', 'L', 'J']
    bottom_block = i == len(board)-1 or board[i+1][j] in ['#', '-', 'F', '7']
    left_force = j > 0 and board[i][j-1] in ['-', 'F', 'L']
    left_block = j == 0 or board[i][j-1] in ['#', '|', '7', 'J']
    right_force = j < len(board[0])-1 and board[i][j+1] in ['-', '7', 'J']
    right_block = j == len(board[0])-1 or board[i][j+1] in ['#', '|', 'F', 'L']

    blocks = 0
    forces = 0
    for b in [top_block, bottom_block, left_block, right_block]:
        if b:
            blocks += 1
    for f in [top_force, bottom_force, left_force, right_force]:
        if f:
            forces += 1

    if blocks > 2 or forces > 2:
        raise(RuntimeError(f'wtf do I do for ({i}, {j})'))
    if (top_block and left_block) or (bottom_force and right_force):
        return 'F'
    if (top_block and right_block) or (bottom_force and left_force):
        return '7'
    if (bottom_block and left_block) or (top_force and right_force):
        return 'L'
    if (bottom_block and right_block) or (top_force and left_force):
        return 'J'
    if (top_block and bottom_block) or (left_force and right_force):
        return '-'
    if (left_block and right_block) or (top_force and bottom_force):
        return '|'

    return None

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

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()
    board = []
    with open(args.file) as file:
        for line in file.readlines():
            board.append([c for c in line.strip()])

    while True:
        changed = 0
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == '.':
                    if d := deduce(board, i, j):
                        board[i][j] = d
                        changed += 1
        if changed == 0:
            break
    print(cost(board))

if __name__ == "__main__":
    main()