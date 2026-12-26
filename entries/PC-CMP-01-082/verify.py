"""Exact supplementary tests for the signed triple-error ball. Python 3.11+."""
from math import comb, gcd, isqrt
from pathlib import Path
import json
import subprocess
import sys


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def third_degree():
    p, h, j = 13159, 6579, 2040
    require(gcd(j, h) == 51 and h // 51 == 129, "image size")
    root = pow(2, (p - 1) // 43, p)
    orbit = [pow(root, i, p) for i in range(43)]
    require(len(set(orbit)) == 43 and pow(root, 43, p) == 1, "order")
    minimum = min(sum(min(x * a % p, -x * a % p) for x in orbit)
                  for a in range(1, p))
    require(minimum == 109623 and minimum > 2 * (184143 // 51), "cubic term")
    require(51 * sum(i // 2 for i in range(129)) == 208896 > 184143, "lower degrees")


def two_cosets():
    h = 264144
    j = 117673
    require(gcd(h, j) == 1 and j + h // 2 == 249745, "two cosets")
    require(2 * j < h <= 3 * j and 2 * j + h // 2 > h, "support")
    require(sum(i // 2 for i in range(h // 2)) > 207226, "quadratic bound")


def check(n, p, unit):
    volume = 1 + 2*n*n + 8*comb(n, 3)
    require(n >= 5 and p >= 5 and volume % p == 0, n)
    require(all(p % t for t in range(2, isqrt(p)+1)), n)
    require((p-4)**2 > 24*n and gcd(unit, p-1) == 1, n)

    def coefficient(j):
        return (12*(n*n+1) - 3*(2*n+1)*pow(2, j, p) + 2*pow(3, j, p)) % p

    require(coefficient(p-1) != 0, n)
    require(all(coefficient(j) for j in range(2*(n//p))), n)
    h = (p-1)//2
    hits = []
    s = 3*(2*n+1) % p
    t = 2
    a = 12*(n*n+1) % p
    for i in range(1, h):
        s, t = 4*s % p, 9*t % p
        if (a-s+t) % p == 0:
            hits.append(i)
    reachable = bytearray(h)
    reachable[0] = 1
    for j in hits:
        for i in range(j, h):
            reachable[i] |= reachable[i-j]
    support = [i for i, value in enumerate(reachable) if value]
    if n == 184143:
        require(p == 13159 and support == [0, 2040, 4080, 6120], n)
        third_degree()
    elif n == 207226:
        require(p == 528289 and support == [0, 117673, 235346, 249745], n)
        two_cosets()
    else:
        degree = max(unit*i % h for i in support)
        require(degree == 0 or sum(i//degree for i in range(h)) > n, n)


def small():
    from math import lcm
    remaining = []
    for n in range(4, 50):
        volume = 1 + 2*n*n + 8*comb(n, 3)
        period = lcm(*(3**i+s for i in range(2, n+1) for s in [-1, 1]))
        if volume % 3 and pow(period, n, volume) == 0:
            remaining.append(n)
    require(remaining == [4, 14], "small dimensions")
    require(all(x**3 - 3*x*x - 70*x - 6 for x in [-6,-3,-2,-1,1,2,3,6]), "integer roots")
    require(all((x**3-3*x*x+14*x-6) % (6*x) or
                (x**3-3*x*x+14*x-6) // (6*x) < 5
                for x in [-6,-3,-2,-1,1,2,3,6]), "rational case")


def cells():
    exclude = (2, 5, 7, 11, 13, 17, 19, 29, 31, 41)
    for p in exclude[1:]:
        roots = [n for n in range(p) if (1 + 2*n*n + 8*comb(n,3)) % p == 0]
        require(roots == ([4] if p in (5,13) else []), p)
        for n in roots:
            require(all((12*(n*n+1) - 3*(2*n+1)*pow(2,j,p) + 2*pow(3,j,p)) % p
                        for j in range(2,p,2)), p)
    maximum = 0
    for m in range(3,31347,3):
        if any(m%p == 0 for p in exclude):
            continue
        s = 1
        while m % 3**(s+1) == 0:
            s += 1
        for r in range(1,s+1):
            v = (2*s-2*r+5)*(2*m + m//3**r + 3**r - 4)
            maximum = max(maximum, v)
    require(maximum == 964446, maximum)
    k = 500003
    require(4*k-2*maximum > 0 and (4*k-2*maximum)**2 > 49*k, k)
    print("The period cell contains at least 31347 centres.")


def main():
    here = Path(__file__).resolve().parent
    data = json.loads((here / "witnesses.json").read_text(encoding="ascii"))
    small()
    cells()
    require(len(data) == len({n for n, _, _ in data}) == 150, "distinct dimensions")
    for n, p, unit in data:
        check(n, p, unit)
    print("All 150 descent arguments passed.", flush=True)
    if sys.argv[1:] == ["--descent-only"]:
        return
    executable = here / ("arithmetic.exe" if sys.platform == "win32" else "arithmetic")
    residues = subprocess.check_output([str(executable)], text=True)
    require(list(map(int, residues.splitlines())) == [n for n, _, _ in data], "coverage")
    print("All dimensions from 4 through 250000 are excluded.")


if __name__ == "__main__":
    main()
