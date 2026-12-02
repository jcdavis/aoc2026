import argparse
from collections import defaultdict

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()

    colors = 'roygbv'
    pos = 0
    dist = 0
    counts = defaultdict(int)

    with open(args.file) as file:
        for c in file.readlines()[0].strip():
            counts[c] += 1

        while len(counts) > 0:
            maxdist = 0
            next_color = -1
            for c in counts.keys():
                idx = colors.find(c)
                d = len(colors) if idx == pos else (idx - pos + len(colors)) % len(colors)
                if d > maxdist:
                    maxdist = d
                    next_color = idx
            counts[colors[next_color]] -= 1
            if counts[colors[next_color]] == 0:
                del(counts[colors[next_color]])
            dist += maxdist
            pos = next_color

    print(dist)


if __name__ == "__main__":
    main()