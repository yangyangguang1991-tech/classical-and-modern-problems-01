# A price bound for exact Sidon partitions

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-027 · First edition

## Abstract

A capacity identity and an average-price bound give a complete decision procedure for partitioning a finite interval into a prescribed number of Sidon classes.

## Setting and related work

This article isolates a general decision method from the author’s interval preprint and gives a separate reference implementation. The cyclic problem has a different collision test.

## An exact decision procedure for finite intervals

A Sidon class is a set whose unordered two-term sums, including repeated summands, are distinct. This is equivalent to uniqueness of positive differences, by rearranging a collision. Overlapping covers may be made disjoint by assigning each point to one covering class. We ask for a partition of $\{1,\ldots,n\}$ into at most $q$ classes. The method below is an exposition and general implementation of the price argument in [Yang, The eight- and nine-colour Sidon-Ramsey numbers](https://hexagonmath.org/2612.05269v2). The setting of [Yang, Exact certificates for modular Sidon-Ramsey numbers, cyclic lifts and anti-Ramsey partitions](https://hexagonmath.org/2612.07030v1) requires differences in a cyclic group. Here differences are ordinary positive integers. The maximal-row strategy is related to the complement searches of Roldán-Pensado, Raggi and Garibay.

**Capacity.** Take any proved upper bound $b$ on the size of a single class, for example the largest $b$ satisfying $\binom b2\le n-1$. Include empty classes and write $r$ for the number of sizes equal to $b$. The other sizes satisfy
$$
 \sum_{s_i<b}(b-1-s_i)=r-n+q(b-1).
$$
Enumerating nonincreasing profiles satisfying this identity, the sum constraint and the size bounds is exhaustive. Empty classes can then be discarded.

**Generating one row.** Translate its least point to zero and fix its span $s$. Insert interior points in increasing order, testing all new differences against each other and against the differences already used, including differences from the fixed last endpoint. If the last interior prefix point is $a$ and $m\ge2$ gaps to the end remain, $s-a$ must be at least the sum of the $m$ smallest unused positive differences. These gaps all involve a future point. The case of a single remaining gap needs a separate convention, because its difference is already present if both endpoints have been inserted. Simply accept the finished row after the collision tests. Every valid row survives each prefix and every admissible translation can then be restored.

**Symmetry.** Use symmetric integer weights $w(x)=w(n+1-x)$ and give a row its point-weight sum. When anchoring at a largest row of minimum weight among those of maximum size, reflection may keep one representative. The partners tied in weight must all remain eligible even when their indices precede the retained representative. A prescribed anchor and an independent lower index bound need not be compatible. The reference implementation avoids this interaction by omitting reflection.

**Prices.** With an integer offset $a_s$ per size, put
$$
 P(S)=\sum_{x\in S}w(x)+a_{|S|},\qquad
 B(U,t)=\sum_{x\in U}w(x)+\sum_s t_s a_s .
$$
Here $U$ is the uncovered set, $t_s$ the remaining multiplicity and $m=\sum_s t_s>0$. Every completion has total price $B$. Its cheapest row costs at most $\lfloor B/m\rfloor$. Try every eligible row up through this bound, remove its points and decrement the appropriate multiplicity. End with an exact Sidon test on the last row. Induction on $m$ proves completeness and each positive answer is a partition by construction. Offsets may be negative since only the averaging identity is used.

If $d$ large rows still cost at least $z$ each and the smaller rows have total unadjusted lower bound $G$, then $dz+G$ cannot exceed the remaining weight $T$. For $m$ smaller rows their cheapest adjusted price is at most $(T-dz+\sum_s t_sa_s)/m$, where the sum uses only their quotas. Absence of a candidate through that bound is decisive only if the range has been fully generated. A lazy sorted list can extend the parent prefix before filtering the newly exposed rows, since points and permitted sizes only disappear along a branch. A truncated list must fall back to direct generation when its coverage is insufficient.

The program instead generates rows directly on each uncovered set and compares the decisions with independent restricted-growth colour assignments and unordered sums. The small comparison range tests the implementation. The induction establishes the general finite criterion.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [Yang-Guang Yang. The eight- and nine-colour Sidon-Ramsey numbers](https://hexagonmath.org/2612.05269v2)
3. [Yang-Guang Yang. Exact certificates for modular Sidon-Ramsey numbers, cyclic lifts and anti-Ramsey partitions](https://hexagonmath.org/2612.07030v1)
