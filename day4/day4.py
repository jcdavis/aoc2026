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
    with open(args.file) as file:
        all = "".join([f.strip() for f in file.readlines()])
        print(min_cost(all))

if __name__ == "__main__":
    main()