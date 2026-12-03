import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()

    lines = []
    with open(args.file) as file:
        for line in file.readlines():
            lines.append(line.strip())

    squares = 0
    for (i, _) in enumerate(lines):
        for (j, _) in enumerate(lines[0]):
            if lines[i][j] == '#':
                for ni in range(i+1, len(lines)):
                    if lines[ni][j] == '#':
                        side = ni-i
                        if j + side < len(lines[0]):
                            if lines[i][j + side] == '#' and lines[ni][j + side] == '#':
                                squares += 1

    print(squares)

if __name__ == "__main__":
    main()