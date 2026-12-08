import argparse
from collections import defaultdict

def bfs(edges: dict[str, list: str], start: str) -> dict[str, int]:
    depths = {}
    to_visit = set([start])
    next_set = set()
    depth = 0

    while True:
        for n in to_visit:
            depths[n] = depth
            for adj in edges[n]:
                if adj not in depths:
                    next_set.add(adj)
        if len(to_visit) == 1 and depth > 0:
                    return depths
        depth += 1
        to_visit = next_set
        next_set = set()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()
    edges = defaultdict(list)
    with open(args.file) as file:
        for line in file.readlines():
            (l, r) = line.strip().split('-')
            for node in r.split(','):
                edges[l].append(node)
                edges[node].append(l)

    corner_depths = {}
    for (n, adj) in edges.items():
        if len(adj) == 2:
            corner_depths[n] = bfs(edges, n)

    #print(corner_depths)
    important = ["1", "2", "3", "2026"]
    for n in important:
         for (corner, depths) in corner_depths.items():
              print(f'{n} is {depths[n]} from {corner}')

if __name__ == "__main__":
    main()