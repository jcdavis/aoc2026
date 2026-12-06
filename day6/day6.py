import argparse
from collections import defaultdict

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

    depths = {}
    to_visit = set()
    next = set()
    depth = 0

    for (n, adj) in edges.items():
        if len(adj) == 2:
            to_visit.add(n)

    while True:
        if len(to_visit) == 1:
            print(to_visit)
            return
        for n in to_visit:
            depths[n] = depth
            for adj in edges[n]:
                if adj not in depths:
                    next.add(adj)
        depth += 1
        to_visit = next
        next = set()

if __name__ == "__main__":
    main()