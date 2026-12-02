import argparse
from collections import defaultdict

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()
    counts = defaultdict(int)
    with open(args.file) as file:
        for line in file.readlines():
            counts[int(line)] += 1
    items = sorted(list(counts.items()), key=lambda t: -t[1])
    total = items[0][0]*items[1][0]*items[2][0]
    print(total)


if __name__ == "__main__":
    main()