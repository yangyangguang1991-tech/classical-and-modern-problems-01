# Integer certificates in four small dimensions

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-060 · First edition

## Abstract

Four short integer combinations of local covering equations exclude one-sided triple-error tilings in dimensions 6, 10, 13 and 15 without restrictions on the centre set.

## Setting and related work

Wei and Schwartz describe the limited-magnitude error model and ask about tilings with general centres. The local certificates use only permutation and reflection averaging about a fixed centre.

## Four local certificates for three positive errors

**Theorem.** If $n=6,10,13$ or $15$, no translates of the zero-one vectors of weight at most three tile $\mathbb Z^n$ with unique coverage.

Denote this ball by $V$ and assume a tiling with centre indicator $f$. Translate a centre to zero. For $P_\pm f(x)=\sum_{v\in V}f(x\pm v)$ we have $P_- f=1$ and $P_+f\le1$ because no two centres differ by a nonzero vector of $V-V$. The nonnegative difference $1-P_+f$ is killed by $P_-$, which contains the identity. Thus $P_+f=1$. Define the finite average

$$
F(y)=\frac1{2n!}\sum_{\sigma\in S_n}(f(\sigma y)+f(-\sigma y)).
$$

It satisfies $P_+F=1$, $F\ge0$, $F(0)=1$, and vanishes at each nonzero vector with only entries $0,\pm1$ and at most three entries of each sign. These vectors constitute $(V-V)\setminus\{0\}$.

Let $E_{ab}$ denote the equation at $a$ negative units and $b$ positive units. Write $U_{p,q,j}$ for the value with $p$ negative units, $q$ positive units and $j$ twos, all remaining coordinates zero. Reflection identifies $U_{p,q,0}=U_{q,p,0}$. Selecting $i,j,h$ positions respectively among the negative, positive and zero coordinates gives

$$
\sum_{i+j+h\le3}\binom ai\binom bj\binom{n-a-b}h U_{a-i,b-j+h,j}=1 .
$$

Use nonnegative indices with nonzero binomial factors. Drop the known zeros. None of the rows below contains the origin term. Each combination has positive right side and all remaining coefficients nonpositive.

| Dimension | Combination | Right side |
|---:|---|---:|
| 6 | $22E_{11}-23E_{21}-122E_{22}+40E_{32}-28E_{33}+154E_{40}-11E_{42}-31E_{50}$ | 1 |
| 10 | $15E_{40}-3E_{50}-10E_{51}$ | 2 |
| 13 | $21E_{40}-2E_{50}-17E_{51}-E_{60}$ | 1 |
| 15 | $467E_{40}-29E_{50}-429E_{51}-E_{01}-6E_{11}$ | 2 |

For the last three rows only $E_{40}$ has positive weight. Its surviving columns are $U_{4,h,0}$ for $0\le h\le3$ with coefficients $\binom{n-4}h$. After combining rows their respective coefficients are

| Dimension | 0 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|
| 10 | 0 | −35 | −125 | 0 |
| 13 | −4 | −81 | −119 | −21 |
| 15 | −42 | −174 | −145 | −165 |

For six dimensions the following list exhausts the nonzero combined coefficients. Read each line in increasing $q$ and use $p\ge q$ when $j=0$.

| $j$ | $p$ | Range of $q$ | Coefficients |
|---:|---:|---|---|
| 0 | 4 | 0 to 2 | −1, −3, −2 |
| 0 | 5 | 0 to 1 | −31, −31 |
| 1 | 0 | 0 to 1 | −1, −156 |
| 1 | 1 | 0 to 2 | −24, −298, −1096 |
| 1 | 2 | 0 to 3 | −23, −205, −569, −244 |
| 1 | 3 | 1 to 2 | −8, −4 |
| 1 | 4 | 1 | −22 |
| 2 | 1 | 0 | −244 |
| 2 | 2 | 0 to 1 | −2, −496 |
| 2 | 3 | 0 to 1 | −4, −44 |
| 2 | 4 | 0 | −11 |
| 3 | 3 | 0 | −28 |

All four rows therefore contradict nonnegativity. For a second check the program adds errors coordinate by coordinate, sorts the resulting vectors and takes the lexicographically smaller of the sorted vector and its sorted negative. It independently derives the same columns from the binomial formula. In the output, counts are ordered by entries $-2,-1,1,2$. A column with $j>0$ is represented after reflection by $(j,q,p,0)$.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
