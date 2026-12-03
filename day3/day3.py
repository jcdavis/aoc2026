import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()

    lines = []
    with open(args.file) as file:
        for line in file.readlines():
            lines.append(line.strip())

    indices = []

    for (i, _) in enumerate(lines):
            for (j, _) in enumerate(lines[0]):
                if lines[i][j] == '#':
                    indices.append((i, j))

    squares = 0
    for (i, _) in enumerate(lines):
        for (j, _) in enumerate(lines[0]):
            if lines[i][j] == '#':
                for (oi, oj) in indices:
                    if oi > i and oj >= j:
                        di = oi - i
                        dj = oj - j
                        if (i + dj, j - di) in indices and (oi + dj, oj - di) in indices:
                            squares += 1

    print(squares)

if __name__ == "__main__":
    main()