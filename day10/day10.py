import argparse

# Assumes each section of the maze cannot interact
def score(maze: list[list[str]]) -> int:
    total = 0
    cache = {}
    def recurse(i: int, j: int) -> int:
        if maze[i][j] == 'S':
            return 0
        if maze[i][j] == '#':
            return 100000000
        if (i,j) in cache:
            return cache[(i,j)]
        cache[(i,j)] = 100000000
        cache[(i,j)] = 1 + min(recurse(i-1, j), recurse(i+1, j), recurse(i, j-1), recurse(i, j+1))
        return cache[(i,j)]

    for (i, row) in enumerate(maze):
        for (j, c) in enumerate(row):
            if c == '@':
                result = recurse(i,j)
                total += result
    return total

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()
    scores = 1
    with open(args.file) as file:
        maze = []
        for line in file.readlines():
            if len(line) > 1:
                maze.append([c for c in line.strip()])
            else:
                scores *= score(maze)
                maze = []
    scores *= score(maze)
    print(scores)


if __name__ == "__main__":
    main()