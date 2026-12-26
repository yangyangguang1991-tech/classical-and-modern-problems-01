"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
import math
import random
from collections import deque, Counter
from itertools import combinations_with_replacement


def plane(p):
    """Search for an irreducible cubic whose root generates the projective quotient."""
    size = p**2+p+1
    for a in range(1, p):
        for b in range(1, p):
            if any((u**3+a*u+b) % p == 0 for u in range(p)):
                continue
            labels = {}
            x, y, z = 1, 0, 0
            for index in range(size):
                inv = pow(x or y or z, -1, p)
                point = (x*inv % p, y*inv % p, z*inv % p)
                if point in labels:
                    break
                labels[point] = index
                x, y, z = -b*z % p, (x-a*z) % p, y
            if len(labels) == size:
                return labels, [b, a, 0, 1]
    raise ArithmeticError('no generating polynomial')


def sidon(points, modulus=None):
    sums = [a+b for a, b in combinations_with_replacement(points, 2)]
    if modulus:
        sums = [s % modulus for s in sums]
    assert len(sums) == len(set(sums))


def incidence(p):
    labels, poly = plane(p)
    lines = []
    for a, b, c in labels:
        line = [j for (x, y, z), j in labels.items() if (a*x+b*y+c*z) % p == 0]
        assert len(line) == p+1
        sidon(line, len(labels))
        lines.append(line)
    assert len({tuple(line) for line in lines}) == len(labels)
    pairs = Counter((u,v) for line in lines for u in line for v in line if u != v)
    assert len(pairs) == len(labels)*(len(labels)-1) and max(pairs.values()) == 1
    return lines, poly


def allocate(edges, orders, side):
    """Use a capacitated row-to-column flow, independently of the Hall proof."""
    degree = [0]*(2*side)
    for i,j in edges:
        degree[i] += 1
        degree[side+j] += 1
    sizes = [[] for _ in degree]
    target = used = 0
    for vertex, d in enumerate(degree):
        target += d
        while orders and 2*(used+orders[0]) <= target:
            length = orders.popleft()
            sizes[vertex].append(length)
            used += length
    assert not orders and used == len(edges)
    loads = [sum(part) for part in sizes]
    source, sink = len(degree), len(degree)+1
    graph = [[] for _ in range(sink+1)]
    def arc(u,v,cap):
        fwd = [v, cap, len(graph[v])]
        graph[v].append([u, 0, len(graph[u])])
        graph[u].append(fwd)
        return fwd
    for i in range(side):
        arc(source, i, loads[i])
        arc(side+i, sink, degree[side+i]-loads[side+i])
    pointers = {(i,j):arc(i,side+j,1) for i,j in edges}
    total = 0
    while True:
        level = [-1]*len(graph)
        level[source] = 0
        pending_queue = deque([source])
        while pending_queue:
            u = pending_queue.popleft()
            for v, cap, _ in graph[u]:
                if cap and level[v] == -1:
                    pending_queue.append(v)
                    level[v] = level[u]+1
        if level[sink] == -1:
            break
        pos = [0]*len(graph)
        def push(u, amount):
            if u == sink:
                return amount
            while pos[u] < len(graph[u]):
                e = graph[u][pos[u]]
                v, cap, rev = e
                if cap and level[v] == level[u]+1:
                    sent = push(v, min(amount, cap))
                    if sent:
                        e[1] -= sent
                        graph[v][rev][1] += sent
                        return sent
                pos[u] += 1
            return 0
        while (sent := push(source, len(edges))):
            total += sent
    assert total == sum(loads[:side])
    bags = [[] for _ in degree]
    for (i,j), point in edges.items():
        destination = i if pointers[i,j][1] == 0 else side+j
        bags[destination].append(point)
    result = []
    for bag, lengths in zip(bags, sizes):
        assert len(bag) == sum(lengths)
        for length in lengths:
            result.append([bag.pop() for _ in range(length)])
    return result, min(degree), total


def check_partition(equal):
    rng = random.Random(203950)
    side, jmax, p = 211, 5, 11
    labels, poly = plane(side)
    width = 2*len(labels)
    for i in range(side):
        sidon([labels[1,i,j] for j in range(side)], len(labels))
        sidon([labels[1,j,i] for j in range(side)], len(labels))
    # A deliberately small instance with an explicit projection onto an incomplete square.
    edges = {(i,j): 2*labels[1,i,j]+width*rng.randint(1,10000)
             for i in range(side) for j in range(side) if (i+2*j) % side != 0}
    outside = [10**10 + x*x+19*x for x in range(350)]
    before = set(edges.values()) | set(outside)
    assert len(before) == len(edges)+len(outside) and len(before)%jmax == 0
    lengths = []
    remaining = len(before)
    while remaining:
        size = min(remaining,jmax if equal else rng.randint(1,jmax))
        remaining -= size
        lengths.append(size)
    pending_queue = deque(lengths)
    lines, smallpoly = incidence(p)
    m = len(lines)
    groups, history = [], []
    for step in range(5):
        if not outside:
            break
        candidates = [e for e in edges if 5*step <= (e[1]-e[0])%side < 5*(step+1)]
        for attempt in range(200):
            prime = 2**61-1
            a,b = rng.randrange(1,prime),rng.randrange(prime)
            def index(x):
                return ((x*a+b)%prime)*(2*m)//prime
            supplies = {index(edges[e]):e for e in candidates}
            reps = {}
            rest = []
            for x in outside:
                if index(x) in reps:
                    rest.append(x)
                else:
                    reps[index(x)] = x
            if 8*(2*m-len(supplies)) <= m and 2*m*len(rest) <= len(outside)**2:
                break
        else:
            raise ArithmeticError('insufficient pencil coverage')
        start = len(edges)
        for half in (0,1):
            forbidden = set()
            for line in lines:
                if sum(2*j+half in supplies for j in line) <= jmax:
                    forbidden.update(line)
            hub = next(x for x in range(m) if x not in forbidden)
            seen = set()
            for line in lines:
                if hub not in line:
                    continue
                bucket = [2*j+half for j in line if j not in seen]
                seen.update(line)
                marks = [i for i in bucket if i in reps]
                while marks:
                    length = pending_queue.popleft()
                    selected, marks = marks[:length],marks[length:]
                    points = [reps[i] for i in selected]
                    choices = [i for i in bucket if i not in selected and i in supplies]
                    for i in choices[:length-len(points)]:
                        points.append(edges.pop(supplies[i]))
                    assert len(points) == length
                    groups.append(points)
            assert len(seen) == m
        history.append(dict(outside=len(outside), remaining=len(rest), taken=start-len(edges),
                            missing=2*m-len(supplies), a=a,b=b))
        outside = rest
    assert not outside
    final, minimum, flow = allocate(edges,pending_queue,side)
    groups.extend(final)
    assert [len(g) for g in groups] == lengths
    assert Counter(x for g in groups for x in g) == Counter(before)
    for g in groups:
        sidon(g)
    return dict(equal=equal,points=len(before),groups=len(groups),periods=history,
                last_edges=len(edges),minimum_degree=minimum,row_flow=flow,
                lengths=dict(Counter(lengths)),cubic211=poly,cubic11=smallpoly)


def constants():
    for j in range(2,100002):
        R = math.ceil(math.log2(6+2*math.log2(j)))
        assert 16*j*j*2 < 1 << (1 << R)
        Q = 1 << (math.isqrt(512**2 * j*j*R-1)).bit_length()
        assert 512*Q**2 <= (1 << 29)*R*j*j and (Q//(8*R))*(Q//2) >= 8192*j*j
        q = 1 << (2*j-1).bit_length()
        assert 16*j*(q+1-j) >= 2*(q*q+q+1)
        q *= 2
        assert 16*j*j <= q*q+q+1 < 64*j*j
    return 100000


if __name__ == '__main__':
    print(json.dumps(dict(constants=constants(), examples=[check_partition(t) for t in (True,False)]),indent=2))
