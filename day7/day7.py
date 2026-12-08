import argparse
from dataclasses import dataclass
import re

@dataclass
class Node:
    pass

@dataclass
class Position(Node):
    x: int
    y: int

@dataclass
class Offset(Node):
    dx: int
    dy: int
    other: str

@dataclass
class Between(Node):
    a: str
    b: str

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file')
    args = parser.parse_args()
    nodes = {}
    cache = {}

    with open(args.file) as file:
        for line in file.readlines():
            if point := re.search(r"(\w+) is at (\w+),(\w+)", line):
                nodes[point.group(1)] = Position(
                    int(point.group(2)),
                    int(point.group(3))
                )
            elif offset := re.search(r"(\w+) is ([-+0-9]+),([-+0-9]+) from (\w+)", line):
                nodes[offset.group(1)] = Offset(
                    int(offset.group(2)),
                    int(offset.group(3)),
                    offset.group(4)
                )
            elif between := re.search(r"(\w+) is between (\w+) and (\w+)", line):
                nodes[between.group(1)] = Between(
                    between.group(2),
                    between.group(3)
                )
            else:
                raise(RuntimeError(f'Didnt parse {line}'))

    def recurse(node: str) -> (int, int):
        if node in cache:
            return cache[node]

        match nodes[node]:
            case Position(x, y):
                cache[node] = (x,y)
            case Offset(dx, dy, other):
                (ox, oy) = recurse(other)
                cache[node] = (ox + dx, oy + dy)
            case Between(a, b):
                (ax, ay) = recurse(a)
                (bx, by) = recurse(b)
                cache[node] = ((ax + bx)/2, (ay + by)/2)
        return cache[node]

    print(recurse("SHOVEL"))

if __name__ == "__main__":
    main()