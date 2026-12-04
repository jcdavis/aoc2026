import argparse

def min_cost(line: str) -> int:
    for i in range(1, len(line)):
        fixed = {} # pos -> character fixed
        works = True
        for (j, c) in enumerate(line):
            pos = j % i
            if c == '?':
                continue
            if pos in fixed:
                if fixed[pos] == c:
                    continue
                else:
                    works = False
                    break
            else:
                fixed[pos] = c
        if works:
            return i

    return len(line)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()

    costs = 0
    with open(args.file) as file:
        for line in file.readlines():
            costs += min_cost(line.strip())

    print(costs)

if __name__ == "__main__":
    main()