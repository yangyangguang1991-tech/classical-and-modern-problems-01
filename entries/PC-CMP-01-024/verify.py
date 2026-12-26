"""Finite examples and arithmetic checks. Run with assertions enabled."""

import json
from collections import defaultdict, deque
from itertools import combinations_with_replacement, cycle, product
from math import isqrt, prod


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def intervals():
    primes = [23, 29, 31, 43, 53, 59, 61, 67, 71, 73, 83, 89, 97]
    bands = checks = anchors = max_overlap = 0
    for p in primes:
        require(prime(p), "composite modulus")
        for length in range(2, (p - 1) // 10 + 1, 2):
            overlap = [0] * p
            for b in range(0, p, length):
                bands += 1
                def arc(lo, hi):
                    return {(b + i) % p for i in range(lo * length, hi * length)}
                W, U, T = arc(-2, 3), arc(-1, 3), arc(-1, 2)
                for anchor in W:
                    overlap[anchor] += 1
                for t0, v, d in product(range(b, min(b + length, p)),
                                        range(length), range(length)):
                    require((t0 + v - d) % p in T, "point outside T")
                    checks += 1
                for t, d in product(T, range(length)):
                    require((t + d) % p in U, "target outside U")
                    checks += 1
                for u, v in product(U, range(length)):
                    require((u - v) % p in W, "reserve outside W")
                    checks += 1
            anchors += p
            max_overlap = max(max_overlap, max(overlap))
            require(max(overlap) <= 6, "reserve shared by too many bands")
    return dict(primes=primes, even_L="10 L < p", bands=bands, inclusions=checks,
                anchor_points=anchors, maximum_overlap=max_overlap)


def carries_and_parabolas():
    half_pairs = poly_pairs = 0
    for n in range(2, 101):
        sums = {}
        for a, b in product(range(2 * n), repeat=2):
            i, e1 = divmod(a, 2)
            j, e2 = divmod(b, 2)
            h = 2 * i // n
            if e1 != e2 or h != 2 * j // n:
                continue
            key = (e1, h, (a + b) % (2 * n))
            require(sums.setdefault(key, i + j) == i + j, "integer carry")
            half_pairs += 1
    for p in range(3, 98, 2):
        if not prime(p):
            continue
        seen = set()
        for i, j in combinations_with_replacement(range(p), 2):
            key = ((i + j) % p, (i * i + j * j) % p)
            require(key not in seen, "repeated unordered pair")
            seen.add(key)
            poly_pairs += 1
    return dict(integer_moduli=[2, 100], half_cell_pairs=half_pairs,
                odd_prime_limit=97, unordered_pairs_including_diagonals=poly_pairs)


def assign(edges, k):
    """Edges indexed by original point. Vertices are (table, band, x, z)."""
    incidence = defaultdict(list)
    for i, pair in enumerate(edges):
        for side, vertex in enumerate(pair):
            require(vertex[0] == side, "bad table number")
            incidence[vertex].append(i)

    def bad(i, side, used):
        vertex = edges[i][side]
        band = vertex[:2]
        if len(used) == k or band in used:
            return True
        return any(bad(j, 1 - side, used | {band})
                   for j in incidence[vertex] if j != i)

    marked = {i for i in range(len(edges)) if any(bad(i, s, set()) for s in (0, 1))}
    reached, owner = set(), {}
    for root in sorted(incidence):
        if root in reached:
            continue
        reached.add(root)
        queue = deque([root])
        while queue:
            here = queue.popleft()
            for i in incidence[here]:
                if i in marked or i in owner:
                    continue
                there = edges[i][1 - here[0]]
                require(there not in reached, "cycle survived marking")
                reached.add(there)
                queue.append(there)
                owner[i] = there
    require(len(owner) + len(marked) == len(edges), "lost edge")
    require(len(set(owner.values())) == len(owner), "duplicate destination")
    require(all(v in edges[i] for i, v in owner.items()), "nonincident destination")
    return marked, owner


def tiny_graphs():
    # Exhaustive simple bipartite graphs with three vertices on each side.
    # The compressed version intentionally repeats a band at different x.
    count = removed = retained = 0
    for compressed in (False, True):
        def vertex(side, i):
            return side, (i // 2 if compressed else i), i, 0
        choices = [(vertex(0, i), vertex(1, j)) for i, j in product(range(3), repeat=2)]
        for k in (2, 4, 6):
            for bits in range(1 << len(choices)):
                marked, owner = assign([e for i, e in enumerate(choices) if bits >> i & 1], k)
                count += 1
                removed += len(marked)
                retained += len(owner)
    marked, owner = assign([choices[0], choices[0]], 6)
    require(marked == {0, 1} and not owner, "parallel pair survived")
    return dict(graph_tests=count, marked_edges=removed, assigned_edges=retained,
                parallel_edge_test=True)


P, L, J = 1031, 64, 5
AB = ((7, 11), (13, 17))
MODS = tuple(n for n in range(2 * P + 1, 2 * P + 200) if prime(n))[:6]
PERIOD = prod(MODS)


def f(s, x):
    a, b = AB[s]
    return (x * x + a * x + b) % P


def shift(s, b):
    return 17 * (b // L) + 9 * s


def digit(point, modulus, width, offset=0):
    """Integer-only rounding for T(a) = {(a + offset)/modulus}."""
    return divmod(2 * width * ((point + offset) % modulus) // modulus, 2)


def encode(serial, prescriptions):
    """CRT constructs integers for rational torus projections in both tables.

    A prescription (band, x, v) sets t = band + 16 and three lower half-cells.
    It just creates input data. All later decisions re-project the integers.
    """
    residues = [0] * 6
    for s, (b, x, v) in prescriptions.items():
        d = (x % (2 * L)) // 2
        y = (f(s, x) + b + 16 + d - v) % P
        for i, (u, size, off) in enumerate(((x, P, 0), (y, P, 0), (v, L, shift(s, b)))):
            j = 3 * s + i
            residues[j] = ((u * MODS[j] + size - 1) // size - off) % MODS[j]
    value = 0
    for r, q in zip(residues, MODS):
        scale = PERIOD // q
        value += r * scale * pow(scale, -1, q)
    return value % PERIOD + (serial + 1) * PERIOD


def project(point, s, reserve_band=None):
    qx, qy, qv = MODS[3 * s:3 * s + 3]
    x, ex = digit(point, qx, P)
    y, ey = digit(point, qy, P)
    t0 = (y - f(s, x)) % P
    b = t0 // L * L if reserve_band is None else reserve_band
    require((t0 - b + 2 * L) % P < 5 * L, "outside reserve window")
    v, ev = digit(point, qv, L, shift(s, b))
    z = (y + v) % P
    d, ed = digit(x, 2 * L, L)
    t = (z - f(s, x) - d) % P
    require((t - b + L) % P < 3 * L, "class outside target interval")
    sigma = (ex, ey, ev, 2 * v // L, 2 * x // P, ed, 2 * d // L)
    return (s, b, x, z), (s, b, t, sigma)


def packing():
    require(prime(P) and 10 * L < P and len(MODS) == 6, "invalid model")
    # A five-edge path, a star, seven isolated edges in a common class,
    # and one four-cycle. Coordinates below use band indices before scaling.
    shape = [((0, 0), (0, 0)), ((1, 2), (0, 0)), ((1, 2), (1, 2)),
             ((2, 4), (1, 2)), ((2, 4), (2, 4))]
    shape += [((0, 2), (3 + i, 2 * i)) for i in range(3)]
    shape += [((6, 2 * i), (0, 2 * i + 2)) for i in range(7)]
    shape += [((a, 20), (b, 20)) for a, b in product((7, 8), repeat=2)]
    outside = [encode(i, {s: (band * L, x, (5 * i + 7 * s) % 17)
                          for s, (band, x) in enumerate(pair)})
               for i, pair in enumerate(shape)]
    edges = [tuple(project(a, s)[0] for s in (0, 1)) for a in outside]
    for s in (0, 1):
        coarse = defaultdict(list)
        for pair in edges:
            coarse[pair[s][:3]].append(pair[1 - s][1])
        for other in coarse.values():
            require(len(other) <= L // 16 and len(set(other)) == len(other),
                    "coarse sparse conditions violated")
    marked, owner = assign(edges, (L - 1).bit_length())
    require(marked == set(range(15, 19)), "unexpected marked edges")
    loads = [sum(v[0] == s for v in owner.values()) for s in (0, 1)]
    require(min(loads) > 0, "only one table used")
    classes = defaultdict(list)
    for i, v in sorted(owner.items()):
        check, key = project(outside[i], v[0])
        require(check == v, "projection changed")
        classes[key].append(i)

    supply = defaultdict(dict)
    serial = len(outside)
    for key in sorted(classes):
        s, b, _, _ = key
        for x in range(0, 32, 2):
            a = encode(serial, {s: (b, x, 31)})
            serial += 1
            vertex, check = project(a, s, b)
            require(check == key and vertex[2] == x, "wrong reserve class")
            supply[key][x] = a
    all_spares = [a for pool in supply.values() for a in pool.values()]
    require(len(set(outside + all_spares)) == serial, "overlapping inputs")
    require(min(map(len, supply.values())) >= J, "thin reserve")

    orders = cycle((3, 5, 4, 2, 5))
    used, groups, consumed = set(), [], set()
    for key, ids in sorted(classes.items()):
        s, b, t, sigma = key
        require(len({owner[i][2] for i in ids}) == len(ids), "same x in class")
        pending = deque(ids)
        fills = 0
        while pending:
            size = next(orders)
            batch = [pending.popleft() for _ in range(min(size, len(pending)))]
            occupied = {owner[i][2] for i in batch}
            extra = [a for x, a in supply[key].items() if x not in occupied][:size - len(batch)]
            points = [outside[i] for i in batch] + extra
            fills += bool(extra)
            require(len(points) == size and len(set(points)) == size, "wrong group size")
            require(not used.intersection(points), "input reused")
            used.update(points)
            consumed.update(batch)
            sums = [a + c for a, c in combinations_with_replacement(points, 2)]
            require(len(sums) == len(set(sums)), "repeated integer sum")
            groups.append(dict(table=s, band=b, t=t, sigma=sigma, order=size, edges=batch,
                               reserves=len(extra), integer_points=[str(a) for a in points]))
        require(fills <= 1, "more than one fill in one class")
    require(consumed == set(owner), "missing nonexceptional point")
    require(any(not g["reserves"] for g in groups) and any(g["reserves"] for g in groups),
            "want both unfilled and filled examples")
    return dict(p=P, L=L, J=J, projection_moduli=MODS, linear_coefficients=AB,
                input_edges=len(edges), marked=sorted(marked), table_loads=loads,
                assigned_edges=len(owner), classes=len(classes), candidate_count=len(all_spares),
                candidate_uses=len(used) - len(owner), total_consumed=len(used),
                groups=groups)


if __name__ == "__main__":
    print(json.dumps(dict(intervals=intervals(), rounding=carries_and_parabolas(),
                          forests=tiny_graphs(), packing=packing(),
                          scope="Finite checks of the two projections and forest assignment. Remaining points use the separate completion argument."),
                     indent=2))
