import argparse
from collections import defaultdict

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()

    colors = 'roygbv'
    pos = 0
    dist = 0
    with open(args.file) as file:
        for c in file.readlines()[0].strip():
            idx = colors.find(c)
            if idx == pos:
                dist += len(colors)
            else:
                dist += (idx - pos + len(colors)) % len(colors)
                pos = idx
            #print(f'saw {c} traveled {dist} now as {pos}')
    print(dist)


if __name__ == "__main__":
    main()