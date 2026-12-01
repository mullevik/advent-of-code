from math import prod
from collections import Counter
import heapq


def p1(inp: str) -> str:

    cnt = Counter([int(line) for line in inp.split("\n") if line.strip()])

    return str(prod(x[0] for x in cnt.most_common(3)))


def p2(inp: str) -> str:

    cnt = Counter([int(line) for line in inp.split("\n") if line.strip()])

    return str(prod(y[0] for y in heapq.nsmallest(3, cnt.items(), key=lambda x: x[1])))
