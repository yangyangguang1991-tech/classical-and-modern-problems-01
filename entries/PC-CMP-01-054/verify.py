"""The two prime projections of the one-sided triple-error ball in dimension twelve."""
from itertools import combinations, product
from fractions import Fraction


def require(condition):
    if not condition:
        raise ValueError("arithmetic check failed")


def splits(a,b):
    f = [0]*14
    f[13], f[4], f[2] = 1, a, b
    for t in range(23):
        while len(f) > 1:
            g = [f[-1]]
            for y in f[-2:0:-1]:
                g.append((y+t*g[-1]) % 23)
            if (f[0]+t*g[-1]) % 23:
                break
            f = g[::-1]
    return len(f) == 1


def determinant(matrix):
    rows = [list(map(Fraction,row)) for row in matrix]
    value = 1
    for i in range(len(rows)):
        j = next(j for j in range(i,len(rows)) if rows[j][i])
        if j != i:
            rows[j],rows[i] = rows[i],rows[j]
            value *= -1
        pivot = rows[i][i]
        value *= pivot
        for row in rows[i+1:]:
            multiplier = row[i]/pivot
            for k in range(i,len(row)):
                row[k] -= multiplier*rows[i][k]
    return value


def main():
    require([(a,b) for a,b in product(range(23),repeat=2) if splits(a,b)]
            == [(0,0),(0,1),(0,22)])
    for p in (13,23):
        k=13
        zeros = [j for j in range(1,min(p-1,14))
                 if (3*k*k-3*k+6-3*k*2**j+2*3**j)%p == 0]
        require(zeros == ([] if p == 13 else [9,11]))
        labels = list(range(13)) if p==13 else [0,0]+sorted({i*i%23 for i in range(1,23)})
        sums = [[0]*12 for _ in range(p)]
        counts = [0]*p
        for size in range(4):
            for S in combinations(range(12),size):
                label = sum(labels[i+1] for i in S)%p
                counts[label] += 1
                for i in S:
                    sums[label][i] += 1
        require(counts == [299//p]*p)
        rows = list(range(1,12))+[12 if p==13 else 14]
        d = determinant([[x-y for x,y in zip(sums[i],sums[0])] for i in rows])
        require(d == (16 if p==13 else -1168))
        print("Prime",p,"determinant",d)


if __name__ == "__main__":
    main()
