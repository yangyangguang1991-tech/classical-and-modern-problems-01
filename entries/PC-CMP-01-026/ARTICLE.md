# Equal-length decompositions near an interval

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-026 · First edition

## Abstract

The eventual threshold for exact partitions of an interval into J-mark rulers is asymptotic to J. A quantitative estimate permits holes and extends some prescribed families.

## Setting and related work

Xu, Xiu, Fan and Liang give the extension conjecture and state the earlier bound of Kløve in their Theorem 10. We combine two instances of the exponential construction of Ruzsa and use the short prime interval theorem of Baker, Harman and Pintz.

## Intervals with missing points

Let $H(I,J)$ be the least number of consecutive integers capable of accommodating $I$ pairwise disjoint Golomb rulers with $J$ marks each. A ruler has distinct positive differences, equivalently distinct sums of unordered pairs including doubles. A difference can occur on several rulers. Let $\iota(J)$ be the least integer such that $H(I,J)=IJ$ for every $I\ge\iota(J)$.

**Theorem.** Put $L_J=J^{3/4}\sqrt{\log J}$ with natural logarithms. There is an absolute $C$ such that for all sufficiently large $J$ and every $I\ge J+C L_J$, any $IJ$ distinct integers in an interval of at most $IJ+\lfloor J^{3/2}\log J\rfloor$ positions partition into $I$ rulers of size $J$. In particular
$$
 J-O(\sqrt J)\le \iota(J)\le J+O(L_J),\qquad \iota(J)/J\longrightarrow1.
$$
Up to $\lfloor\sqrt J\log J\rfloor$ disjoint rulers in $[IJ]$ may be prescribed in advance, provided the number of remaining rulers is at least $J+C L_J$. Treat the prescribed marks as holes and then restore them. This gives a range of the one-ruler extension in Conjecture 4 of Xu, Xiu, Fan and Liang without assuming the shorter partition exists. The range does not reach $I=J-2$ in their Conjecture 5.

### Two orthogonal partitions

First assume $I\le3J$. Translate the interval to $[m]$ with $m=IJ+h$, where $h\le J^{3/2}\log J$ positions are absent. Let $p$ be the least prime with $n=p(p-1)\ge m$. Theorem 1 of Baker, Harman and Pintz implies
$$
 p=\sqrt{IJ}+O(J^{0.525}+\sqrt J\log J)=\sqrt{IJ}+o(L_J).
$$
Indeed take $y=(1+\sqrt{1+4m})/2$ and $x=y+2y^{0.525}$. For large $y$ the prime interval $[x-x^{0.525},x]$ lies to the right of $y$.

Embed $[m]$ in $\mathbb Z/n\cong\mathbb Z/(p-1)\times\mathbb F_p$. With coordinates $(u,v)$ and a primitive root $g$, colour by $v-a g^u$ for fixed $a\ne0$. Each class is a translate of Ruzsa's modular Sidon set. Indeed for a nonzero directed difference in this class the first coordinate $d$ is nonzero and the second coordinate $a g^u(g^d-1)$ determines its starting point. Two classes of distinct slopes meet in at most one point, as subtraction determines $g^u$. Use two slopes for rows and columns. The surviving points form the edges of a simple bipartite graph, and every subset of a row or column is Sidon over the integers.

For each class $A$ in the entire cyclic group we have
$$
 \big||A\cap[m]|-m/p\big|\le C_1\sqrt p\log p .
$$
Up to a factor of modulus one its nontrivial Fourier coefficients have the form $\sum_{x\ne0}\chi(x)\exp(2\pi i b x/p)$ with $\chi$ a multiplicative character. When $b=0$, $\chi$ is nontrivial and the sum vanishes. Otherwise the squared modulus, by substituting $x=ty$ into the double sum, is $\sum_{t\ne0}\chi(t)(p{\bf1}_{t=1}-1)$, equal to $p$ or one. For the interval the coefficient at frequency $1\le j<n$ has modulus at most $n/(2\min(j,n-j))$ by the geometric sum. Fourier inversion and the harmonic sum give the bound.

Write $h_b(a)$ for the number of holes of colour $b$ at slope $a$. Two different holes receive equal colours for at most one slope, so for a uniform nonzero slope
$$
 \mathbb E_a\sum_b(h_b(a)-h/p)^2
 \le h+h(h-1)/(p-1)-h^2/p\le2h,
$$
using $h\le p(p-1)$. For $h>0$ at least three quarters of slopes thus have every deviation at most $\sqrt{8h}$. For $h=0$ all slopes work. Choose two different good slopes. Write $d_v$ for any row or column degree and set
$$
 k=I-p,\qquad t=p-J,\qquad D=IJ/p=J+kJ/p.
$$
The preceding bounds give
$$
 D-C_2L_J\le d_v\le D+C_2\sqrt J\log J.
$$
The sharper upper estimate uses only $h_b(a)\ge0$ and $h/p\le\sqrt J\log J$. This asymmetry supplies the slack for column sampling.

### Redistribution by a flow

Write $u=\sqrt{I/J}\in[1,\sqrt3]$. Then $t=(u-1)J+o(L_J)$ and $k=u(u-1)J+o(L_J)$ uniformly. Since $I-J\ge C L_J$, enlarging $C$ and then taking $J$ sufficiently large yields
$$
 J<p\le1.8J,\quad C L_J/4\le k<p,\quad
 k/t\ge0.95,\quad a_{\min}:=\min_v(d_v-J)\ge0.95\, kJ/p .
$$
In particular $a_{\min}/k+a_{\min}/t>1$ since $0.95(1+0.95)>1.8$.

Select a uniformly random set $B$ of $k$ columns. Each row $v$ must transfer $a_v=d_v-J$ edges to these columns. The number $b_v$ of its neighbours in $B$ satisfies
$$
 \mathbb E b_v-a_v=J-(1-k/p)d_v
 \ge J k^2/p^2-C_2\sqrt J\log J\ge3\sqrt{J\log J}
$$
for $C$ sufficiently large. In an ordered sample without replacement the probability of nonneighbours at $j$ specified positions is at most $(1-d_v/p)^j$. Expanding $\mathbb E(1+x)^{k-b_v}$ for $x\ge0$ therefore bounds it by the corresponding binomial moment. Applying the exponential moment proof of Hoeffding's bound gives $\Pr(b_v<a_v)\le\exp(-18J\log J/k)$. The sum over all $p$ rows is less than one, so fix $B$ with $b_v\ge a_v$ everywhere.

Since $\sum_v a_v=kJ$ over the rows, the integral max-flow min-cut theorem reduces the desired redistribution to
$$
 \sum_{v\in S}a_v\le\sum_{b\in B}\min(J,e_b(S))
$$
for every set $S$ of rows, where $e_b(S)$ counts neighbours in $S$. Give arcs from the source to rows capacity $a_v$, row-to-column edges capacity one, and arcs from the selected columns to the sink capacity $J$. For fixed source-side rows each column contributes the cheaper of the two displayed capacities.

For $|S|\le J$ the right side equals $\sum_{v\in S}b_v$. Otherwise let $T$ be its complement among the rows and $y=|T|<t$. Each column deficit is
$$
 (J-e_b(S))_+=(e_b(T)-(d_b-J))_+\le(y-a_{\min})_+ .
$$
The total deficit is at most $ky(1-a_{\min}/t)_+\le a_{\min}y\le\sum_{v\in T}a_v$. This proves the cut inequality in all cases. Give transferred edges to their columns and keep the others in their rows, producing exactly $p+k=I$ rulers.

### Arbitrarily many classes

Put $A=\lceil J+C L_J\rceil$. Write $I\ge A$ as a sum of integers in $[A,2A-1]$ by adding the remainder after division by $A$ to the last summand. Eventually $2A-1\le3J$. Sort the original points and split the list into consecutive groups of sizes $J$ times these integers. No individual span has more holes than the entire interval. The theorem now follows by partitioning each group separately.

For a single ruler $x_1<\cdots<x_J$ in $[N]$ take the $M=uJ-u(u+1)/2$ distinct differences $x_{i+h}-x_i$ with $1\le h\le u=\lfloor\sqrt J\rfloor$. Their sum lies between $M(M+1)/2$ and $(N-1)u(u+1)/2$ by cancellation at fixed $h$. Hence $N\ge J^2-O(J^{3/2})$, giving the lower bound on $\iota(J)$ by taking $N=J\iota(J)$. The scale of the upper error comes from comparing $Jk^2/p^2$ with the interval discrepancy. Its optimal order is undetermined by this argument.

## References

1. [Xiaodong Xu, Baoxin Xiu, Changjun Fan, Meilian Liang. Some constructive results on Disjoint Golomb Rulers](https://arxiv.org/abs/2409.14409)
2. [Imre Ruzsa. Solving a linear equation in a set of integers I](https://doi.org/10.4064/aa-65-3-259-282)
3. [R. C. Baker, G. Harman and J. Pintz. The difference between consecutive primes, II](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf)
