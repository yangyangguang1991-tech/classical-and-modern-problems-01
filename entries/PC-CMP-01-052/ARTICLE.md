# Small quotients for restricted triple sums

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-052 · First edition

## Abstract

Prime projections exclude orders 26, 130, 232 and 299. At order 15 there are six labelled kernels and at order 64 there are eight. The argument describes all normalizations and tests each admissible suffix.

## Setting and related work

The perfect restricted basis problem and the order-64 constructions are due to Bajnok, Berson and Just. The enumerations count labelled kernels as well as normalized column sets.

## Prime projections and small quotients

For a perfect restricted triple basis $A$, the set $T=A\cup\{0\}$ has size $k=|A|+1$. The singleton sums and distinct triple sums in $T$ give the whole group exactly once. Its order is $N=k(k^2-3k+8)/6$.

For each odd prime $p\mid N$ take a surjection onto the additive group of $\mathbb F_p$. The images $u_i$ of the elements of $T$ include zero and at least one nonzero element since the basis generates the group. Write $P_j=\sum_i u_i^j$ with $P_0=k$. The singleton and triple sums are uniform. Summing their powers for $1\le j<p-1$ and excluding repeated indices gives

$$
\begin{aligned}
0={}&6P_j+\sum_{a+b+c=j}\binom{j}{a,b,c}P_aP_bP_c\\
&-3\sum_{a+b=j}\binom ja2^aP_aP_b+2\cdot3^jP_j .
\end{aligned}
$$

The coefficient of $P_j$ is $C_j=3k^2-3k+6-3k\cdot2^j+2\cdot3^j$. Every other term contains lower positive powers. For the following rows $k<p-1$ and all $C_1,\ldots,C_k$ are nonzero modulo $p$.

| $k$ | $N$ | $p$ | Coefficients |
|---:|---:|---:|---|
| 6 | 26 | 13 | 1, 3, 6, 9, 6, 12 |
| 10 | 130 | 13 | 1, 5, 12, 10, 10, 9, 4, 11, 11, 8 |
| 12 | 232 | 29 | 17, 15, 23, 17, 26, 20, 23, 16, 21, 1, 16, 8 |

Induction forces $P_1,\ldots,P_k$ to vanish. Newton's identities then give only zero roots, impossible.

### Order 299

Here $k=13$ and the group is the product of the two additive fields of orders 13 and 23. Modulo 13 the coefficients through index eleven repeat $12,11,8$. Thus $P_0,\ldots,P_{11}$ vanish in that field. The multiplicity vector is orthogonal to the first twelve power vectors. Their rank is twelve by Vandermonde and their common orthogonal space consists of constants. If the common residue is zero, all thirteen entries of the projection have to be zero because zero occurs. Otherwise total size thirteen forces each field element once.

Modulo 23 the coefficients are

$$
11,14,9,12,11,11,17,1,0,22,0,11,14 .
$$

Among the first thirteen positive powers only $P_9,P_{11}$ may survive, since a product of at least two lower surviving powers has degree at least eighteen. Newton's identities therefore give $\prod_i(X-u_i)=X^{13}+aX^4+bX^2$. For all $23^2$ pairs divide out each linear factor as often as possible. The only complete splittings are $(0,0)$ with all roots zero, $(0,1)$ with two zeros and the negatives of the nonzero squares, and $(0,-1)$ with two zeros and all the nonzero squares $R$. The first fails generation and the others are exchanged by negation.

Write $T$ as the graph of $f$ on the first factor. Rescale its argument to place the other zero at 1. Rescale the values by the square $f(2)^{-1}$. We have $f(0)=f(1)=0$, $f(2)=1$, and the unused values are $R\setminus\{1\}$. Appending a point $a$ requires its singleton and all $a+x+y$ for distinct old points to be mutually different and absent among previous sums. This is necessary for every prefix of a solution. The forward enumeration uses residues modulo 299. The reverse enumeration reconstructs every sum from coordinate pairs at each node.

| Points fixed | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Increasing arguments | 1 | 10 | 86 | 601 | 2008 | 2027 | 83 | 0 |
| Decreasing free arguments | 1 | 10 | 86 | 556 | 2113 | 2365 | 54 | 0 |

Neither order reaches ten points. Thus no solution exists.

### Order 64

In the elementary group a binary kernel has dimension one. Its nonzero word must have weight seven, yielding exactly the repetition code. In each other group list the cyclic factors in decreasing order. A generating set has an element with odd first coordinate. Scaling that coordinate by a unit and subtracting multiples of it from the others sends this element to $e_1$ by an automorphism, since each remaining order divides the first.

Start with $B=\{e_1\}$. List all other nonzero elements in lexicographic order. Write $U_j(B)$ for all sums of at most $j$ distinct members, including the empty sum. To append $x$ from the unused suffix, require $(x+U_2(B))\cap U_3(B)=\varnothing$ and at least $6-|B|$ later elements. Continue with the strict suffix after $x$. The new sums are distinct among themselves because $U_2(B)$ already has unique representations. This tests every possible completion once. The counts at depth six include only prefixes that leave at least one later element available.

| Factor orders | Six columns | Seven columns |
|---|---:|---:|
| 64 | 3480 | 0 |
| 32, 2 | 7645 | 0 |
| 16, 4 | 14162 | 0 |
| 16, 2, 2 | 23844 | 0 |
| 8, 8 | 22080 | 0 |
| 8, 4, 2 | 50500 | 0 |
| 8, 2, 2, 2 | 100800 | 0 |
| 4, 4, 4 | 128960 | 0 |
| 4, 4, 2, 2 | 228936 | 0 |
| 4, 2, 2, 2, 2 | 540288 | 2688 |

In the last row each successful set has six elements of order four. The 32 such group elements are equivalent under automorphisms by the normalization. For each image of the first generator, the remaining generators induce an ordered basis of the involution subgroup modulo $2G$, with 20160 choices and two lifts per vector. Two surjections give the same kernel precisely when they differ by a target automorphism. Thus the number of kernels is

$$
\frac{2688\cdot32}{6}\cdot\frac{7!}{32\cdot20160\cdot16}=7.
$$

For an order-four generator $f$ and the four remaining generators $v_i$, use $2f,3f$, the four $v_i+f$ and $\sum v_i+f$ as in Proposition 9 of Bajnok, Berson and Just. The unique order-two column can occupy any of seven positions, distinguishing the seven kernels.

### Order 15

This group is cyclic. Testing the 1001 four-subsets of its fourteen nonzero residues by the singleton and triple criterion leaves $\{1,2,4,8\}$ and its negative. Dividing the ordered count by the eight automorphisms gives six kernels.

## References

1. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
