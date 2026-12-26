"""A reference decision procedure using direct generation on residual sets."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import isqrt


def by_differences(row):
    seen = set()
    for i, j in combinations(row, 2):
        d = abs(j-i)
        if d in seen:
            return False
        seen.add(d)
    return True


def profiles(total, available, maximum):
    if total == 0:
        yield ()
        return
    if total > available * maximum or available == 0:
        return
    for size in range(min(total, maximum), (total-1)//available, -1):
        for tail in profiles(total-size, available-1, size):
            yield (size,) + tail


def decide(n, q):
    if n < 1 or q < 1:
        raise ValueError("positive parameters required")
    cap = (1+isqrt(1+8*(n-1)))//2
    weight = {x: abs(2*x-n-1) for x in range(1, n+1)}

    def offset(size):
        return -size*size

    @lru_cache(None)
    def solve(points, sizes):
        if len(sizes) == 1:
            return (points,) if len(points) == sizes[0] and by_differences(points) else None
        price = (sum(weight[x] for x in points) + sum(map(offset, sizes))) // len(sizes)
        for size in sorted(set(sizes), reverse=True):
            index = sizes.index(size)
            rest = sizes[:index] + sizes[index+1:]
            for row in combinations(points, size):
                if sum(weight[x] for x in row) + offset(size) > price:
                    continue
                if by_differences(row):
                    tail = solve(tuple(x for x in points if x not in row), rest)
                    if tail is not None:
                        return (row,) + tail
        return None

    for sizes in profiles(n, min(q, n), cap):
        solution = solve(tuple(range(1, n+1)), sizes)
        if solution is not None:
            return solution
    return None


def by_sums(row):
    sums = [x+y for x,y in combinations_with_replacement(row, 2)]
    return len(sums) == len(set(sums))


def assign(n, q):
    colours = []

    def visit(x):
        if x == n+1:
            return True
        for row in colours:
            row.append(x)
            if by_sums(row) and visit(x+1):
                return True
            row.pop()
        if len(colours) < q:
            colours.append([x])
            if visit(x+1):
                return True
            colours.pop()
        return False
    return visit(1)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("parameters", nargs="*", type=int)
    args = parser.parse_args().parameters
    if args:
        if len(args) != 2:
            parser.error("give the interval length and the number of colours")
        answer = decide(*args)
        print("Impossible" if answer is None else answer)
        return
    for n in range(1, 16):
        for q in range(1, 5):
            answer = decide(n, q)
            if (answer is not None) != assign(n, q):
                raise ValueError((n,q))
            if answer is not None:
                if len(answer) > q or any(not by_sums(row) for row in answer):
                    raise ValueError(answer)
                if sorted(x for row in answer for x in row) != list(range(1,n+1)):
                    raise ValueError(answer)
    print("All 60 decisions agree.")


if __name__ == "__main__":
    main()
