# Structure at equality in group counting bounds

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-034 · First edition

## Abstract

For four classes of odd group orders, equality in the counting bound is equivalent to a large Sidon set in a quotient or an almost complete system of reflected pairs with all transversals Sidon.

## Setting and related work

The arithmetic upper bound is derived here using the container method of Campos and Samotij and Tianchi Yang. The reflected pairs are related to the symmetric Sidon sets of Forey, Fresán and Kowalski. We distinguish their condition from the transversal property.

## Contents

- [Counting in finite abelian groups](#counting-in-finite-abelian-groups)
- [A budget for directed differences](#a-budget-for-directed-differences)
- [Lifting from a quotient](#lifting-from-a-quotient)
- [Arithmetic restrictions on the logarithmic count](#arithmetic-restrictions-on-the-logarithmic-count)
- [Equality at odd orders](#equality-at-odd-orders)

## Counting in finite abelian groups

Let $G$ have order $N$, put $D=\sqrt N$ and write $Z(G)$ for the number of its Sidon subsets, including the empty set. A Sidon set has distinct sums of unordered pairs with repetition. This is the convention of Eberhard and Manners. It implies that distinct points have distinct doubles, unlike the convention requiring at least three different elements in a forbidden equality in Babai and Sós. Equivalently every nonzero ordered difference has at most one representation. Write $C_t(G)$ for the number of Sidon sets of size $t$. All logarithms are natural.

### Encoding by small blocks

For fixed $\eta>0$ we construct at most $\exp((\eta+o(1))D)$ families of disjoint nonempty blocks $P_i$ of size $r_i<L=\lfloor(\log N)^{1/3}\rfloor$ and total size $O_\eta(D)$. Every Sidon set can be encoded by one family, at most one chosen point per block and $o(D)$ additional points. The additional points have at most $\exp(o(D))$ possible records per family. Estimates are uniform at fixed $\eta$.

For $U\subseteq G$ write $Q(U)$ for the number of four-element subsets admitting a nontrivial equal sum. If $p_s$ counts unordered representations of $s$ by distinct points then
$$
 Q(U)\le\sum_s\binom{p_s}2\le3Q(U).
$$
Indeed two different representations have no common point, and four points allow three pairings. For $Q(U)\le Nx$, $x\ge1$, Cauchy–Schwarz and $\sum_s p_s=\binom{|U|}2$ give $|U|=O(Dx^{1/4})$. The four-uniform hypergraph of these subsets has maximum codegrees $\Delta_2\le3|U|,\Delta_3\le3,\Delta_4\le1$, by considering a prescribed sum or an ordered difference of the other points.

By Theorem D of Campos and Samotij, for $0<\tau\le1/128$ each independent set lies in a container $C\subseteq U$ determined by a subset of the independent set of size at most $128\tau |U|$. Every subhypergraph $H'$ of the induced hypergraph on $C$ satisfies
$$
 e(H')\le |C|\max_{2\le j\le4}\tau^{1-j}\Delta_j(H').
$$
Following the iteration in Tianchi Yang's Lemma 4.1, start with $x=N^2$ and repeatedly halve $x$. The initial bound follows by ordering three entries of an equality to determine the fourth. If $Q(U)>Nx/2$ apply the theorem with $\tau=A x^{-1/3}$, otherwise keep the set. Relative to $Nx$, the new edge bound is at most an absolute constant times
$$
 \max\{x^{-1/6}/A,\ x^{-1/12}/(A^2\sqrt N),\ x^{1/4}/(A^3\sqrt N)\}.
$$
Take large absolute $A$, then sufficiently large fixed $B$, stopping at the first $x<B$. The parameters are then admissible and each bound is at most $1/2$ after inclusion of the constant. Counting the possible determining subsets costs $O_A(D x^{-1/12}\log x)$ in logarithm per step. The sum is $O_A(DB^{-1/12}\log B)\le\eta D$ by increasing $B$. Each final $U$ has $|U|=O_\eta(D)$ and $Q(U)=O_\eta(N)$.

### Repeated doubles and short paths

Remove every fibre $\{x\in U:2x=s\}$ of size at least $(\log N)^2$. A Sidon target takes at most one point per fibre, so this costs $O_\eta(D/(\log N)^2)$ points with $\exp(o(D))$ possible records. For the remaining $U$ write $b_s$ for the fibre sizes. We have $\sum p_s^2=O_\eta(N)$ and $\sum b_s^2\le |U|(\log N)^2$. Consequently
$$
 \sum_s (2p_s+b_s)^2=O_\eta(N),\qquad
 \sum_s b_sp_s=O_\eta(N^{3/4}\log N)=o(N).
$$
The first sum is also the sum of squares of ordered difference counts, by rearranging an equality. The second counts progressions with distinct endpoints. This handles arbitrary amounts of two-torsion.

List sums with at least $D/\log N$ representations by unordered pairs of distinct points and nonzero differences with at least as many ordered representations. The difference list is sign-symmetric and the combined length is $O_\eta((\log N)^2)$. A pairing forming an equal sum is active if its common sum and both repeated differences are unlisted. Include a four-set in the active hypergraph whenever it admits an active pairing. Fixing a pair of vertices in an active pairing gives at most $3D/\log N$ possibilities for the remaining pair by the three possible roles, so this bounds $\Delta_2$. A final container step with $\tau=1/L$ contributes only $\exp(O_\eta(D\log L/L))$ choices. Each final container $C$ has at most
$$
 O_\eta(D\max\{LD/\log N,L^2,L^3\})=o(N)
$$
active four-sets.

In $C$ join distinct points when their sum or difference is listed. Repeatedly remove an induced connected set of size $L$ from any component with at least $L$ vertices, for instance using breadth-first search with a fixed ordering. These are large blocks. The remaining components are the small blocks $P_i$. No edge joins two distinct small blocks and each block has internal diameter less than $L$. Every edge is realized by a listed reflection or translation. There are at most
$$
 (1+O_\eta((\log N)^2))^L=N^{o(1)}
$$
compositions of fewer than $L$ steps, including the identity for padding. Each map $x\mapsto\pm x+b$ connects at most one unordered pair of distinct target points, by uniqueness of sums and nonzero ordered differences. Removing endpoints of such pairs costs at most $2N^{o(1)}$ points and $\exp(o(D))$ choices. At most one point then remains per block. Large blocks contribute $O_\eta(D/L)$ further recorded points and at most $(1+L)^{O_\eta(D/L)}=\exp(o(D))$ choices. This proves the encoding.

## A budget for directed differences

Delete $o(N)$ ordered pairs between distinct small blocks as follows, always deleting reverses too. Remove all representations of listed differences, at most $O_\eta(|C|\log^2 N)$, and all pairs giving $h=-h\ne0$, at most $|C|\log^2 N$ by the fibre restriction. Remove pairs on progressions of three distinct points and on active four-sets. Their total is $o(N)$ by the estimates above.

For a fixed surviving directed difference $h$ the pairs form a matching when viewed without orientation. Sharing an endpoint would give identical pairs, a self-inverse difference or a progression. Also all such pairs use one unordered block pair. Indeed if $x-y=x'-y'=h$, the four distinct points satisfy $x+y'=x'+y$. Since this pairing is inactive and $h$ is unlisted, either the common sum or $x-x'$ is listed. The corresponding two graph edges join points within the same respective small blocks.

For $i<j$ put $d_{ij}=|(P_i-P_j)\cup(P_j-P_i)|/2$ before deletions. The excess of the sum of union sizes over the total number of group elements is at most the number of deleted pairs. Giving each ordered pair between blocks $i,j$ weight $1/\min(r_i,r_j)$ makes the contribution of each surviving directed difference at most one. Restoring the losses and adding diagonal weight $\sum_i r_i=O_\eta(D)$ gives
$$
 2\sum_{i<j} d_{ij}\le N+o(N),\qquad
 \sum_{i,j}\max(r_i,r_j)\le N+o(N),\qquad
 \sum_i\sqrt{r_i}\le(1+o(1))D .
$$
For all but $o(N)$ block pairs there was no deletion between them, whence $d_{ij}\ge\max(r_i,r_j)$. If for some such pairs of common bounded size $r$ we show $d_{ij}\ge r+1$, the second budget can charge one more for each ordered block pair involved. Count their actual surviving differences and use the matching bound on all others.

## Lifting from a quotient

If $H$ is a subgroup of order $r$ and $S$ is Sidon in $G/H$, taking at most one representative from each coset in $S$ gives a Sidon set. Projecting an equal sum fixes the multiset of cosets, which in turn fixes the points. Thus
$$
 Z(G)\ge(1+r)^{|S|},\qquad C_t(G)\ge\binom{|S|}{t}r^t .
$$
For a prime power $q$ let $M=q^2+q+1$. Singer's construction gives a Sidon set of size $q+1$ in the cyclic group of order $M$. Identify this group with $\mathbb F_{q^3}^\times/\mathbb F_q^\times$ and use the projective points of the trace-zero plane. The trace is nonzero since its polynomial is of degree $q^2<q^3$. A nonscalar multiplier generates the field and cannot preserve this plane. Thus a nonidentity translate meets it in exactly one projective point, giving uniqueness of each nonzero difference.

## Arithmetic restrictions on the logarithmic count

Write $c_r=\log(1+r)/\sqrt r$. In each row below $\log Z(G)/D\le c_r+o(1)$ as $N\to\infty$. The first four constants are attained as upper limits by cyclic groups in their respective classes.

| Condition on the order | Index r | Bound, rounded |
|---|---:|---:|
| None | 4 | 0.8047189562 |
| Odd | 5 | 0.8012991945 |
| Odd and indivisible by 5 | 3 | 0.8003774226 |
| Coprime to 30 | 7 | 0.7859550265 |
| Coprime to 210 | 2 | 0.7768361992 |

### Translations and reflections at odd order

For $N$ odd consider only blocks of size at most eight. Choose a root $x_i$ and a fixed path to each point within its block. By the composition bound
$$
 P_i=(x_i+A_i)\sqcup(-x_i+B_i)
$$
with offsets drawn from one set of size $N^{o(1)}$. One sign may be absent. For roots $x,y$ with offsets $A,B$ and $C,E$, outside $o(N)$ block pairs we have
$$
 d_{ij}=|(A-C)\cup(E-B)|+|(A-E)\cup(C-B)|.
$$
Indeed the four centres are $x-y,-x+y,x+y,-x-y$. An overlap of differently centred translates forces one of $2x,2y,2(x-y),2(x+y)$ into a list of size $N^{o(1)}$. Since doubling is invertible and the roots distinct this costs only $O_\eta(D)N^{o(1)}=o(N)$ pairs. Enumerating both directions gives the formula.

Suppose the two sizes equal $r$. If each block uses just one sign, equality $d_{ij}=r$ requires the difference set of two $r$-sets to have size $r$. All the translates of the first by negatives of the second must coincide. Its stabilizer then has at least $r$ elements and at most $r$ elements. Both sets, and hence both blocks, are cosets of the same subgroup of size $r$. This elementary argument is also consistent with Kneser's theorem. If only one block uses both signs, each term in the formula is at least $r$. If both do, each term is at least the largest of the four offset sizes. Equality thus requires $r$ even and all sizes equal to $r/2$. Each participating difference set must have size $r/2$, forcing a subgroup of that order. We may therefore charge $r+1$ when $r$ is odd and $r\nmid N$, or when $r$ is even and $(r/2)\nmid N$. For $r=2$ common-centre reflected pairs explain the need for the half order.

### Optimizing the estimate

Let $W_{ij}=\max(r_i,r_j)$, adding one in odd order for equal sizes from three to eight satisfying either exclusion just proved. The exceptional pairs and diagonals cost only $o(N)$ such increments. Thus $\sum_{i,j}W_{ij}\le N+o(N)$. For each row and its index $r$, with $\ell_i=\log(1+r_i)$,
$$
 \ell_i\ell_j\le c_r^2 W_{ij}
$$
with a uniform strict gap in the coefficient unless $r_i=r_j=r$.

To see this, $\log^2(1+x)/x$ is strictly decreasing for $x\ge4$, since $\log(1+x)-2x/(1+x)$ is positive there and increasing. For unequal lengths with larger length $j$ between two and eight the ratio is at most $\log(j)\log(1+j)/j<0.582$. At $j\ge9$ it is at most $c_9^2<c_2^2$. Penalized equal-length ratios are below $0.541$. For the rest the comparisons are
$$
 c_4>c_5>c_3>c_6>c_7>c_2=c_8>c_9>c_1,\qquad c_2^2>0.603.
$$
Use $\log9=2\log3$ for the equality. The finite inequalities can be certified by reducing each logarithm to arguments in $[1,2]$ by powers of two, then using $y=(x-1)/(x+1)$ and the first 26 terms of $2\operatorname{arctanh}y$ with remainder at most $2y^{53}/(53(1-y^2))$. Odd order penalizes four and eight. Successively excluding factors five, three and seven penalizes five, then three and six, then seven.

It follows that $(\sum_i\ell_i)^2\le c_r^2(N+o(N))$. Include the family and record costs and let $\eta\downarrow0$. For sharpness at indices four, five and three take $q=2^j$ in the Singer construction and orders $r(q^2+q+1)$. The factor $q^2+q+1$ is odd and indivisible by five, since modulo five a nontrivial cube root of unity is impossible and $q=1$ gives three. At index seven take $q=2^{2j+1}$ to avoid divisibility by three as well. The quotient lower bound divided logarithmically by $\sqrt{r(q^2+q+1)}$ tends to $c_r$. Thus even among odd cyclic orders there are two different subsequential limits $c_5$ and $c_3$. The last upper bound includes large primes. Its attainability is left unresolved.

## Equality at odd orders

Fix one of the four odd-order rows of the count theorem and a sequence of finite abelian groups whose orders satisfy that row and tend to infinity. For its index $r$, the equality $\log Z(G)=(c_r+o(1))D$ holds if and only if the corresponding condition below holds along the sequence.

* For $r=5,3,7$, eventually there is an order-$r$ subgroup $H$ with a Sidon subset of $G/H$ of size $(1+o(1))\sqrt{N/r}$.
* For $r=2$, there are $(1+o(1))\sqrt{N/2}$ pairwise disjoint two-element sets $\{x,c-x\}$ with a common $c\in G$ such that every selection taking at most one element per pair is Sidon.

The subgroup and centre may vary with the group. Sufficiency follows by lifting in the first case and by counting three choices per pair in the second.

### Extracting a common shape

Take $\eta\to0$ sufficiently slowly in the encoding. More precisely, for $\eta=1/m$ take increasing thresholds $N_m$ beyond which the finitely many normalized errors in the budgets and exceptional costs are at most $1/m$. Use this choice for $N_m\le N<N_{m+1}$. Assign each true set one encoding. Some family now accounts for $\exp((c_r+o(1))D)$ true sets with only $\exp(o(D))$ possible additional records. It follows from the matching upper bound that $\sum_i\ell_i=(c_r+o(1))D$. The strict gap for other length pairs implies
$$
 \sum_{(r_i,r_j)\ne(r,r)}W_{ij}=o(N),\qquad
 \#\{i:r_i=r\}=(1+o(1))D/\sqrt r .
$$
Indeed the first bound controls the square of the sum of square roots of the other block sizes. Their entire logarithmic choice count is $o(D)$ since $\log(1+s)=O(\sqrt s)$. This gives the second assertion. All but $o(N)$ pairs of the $r$-blocks have $d_{ij}=r$, since the lower charge $r$ on the regular pairs already uses $N+o(N)$ of the directed budget. We may also exclude the $o(N)$ pairs where the offset formula fails.

Some $r$-block has all but $o(D)$ other $r$-blocks as good neighbours by averaging. For odd $r$ the equality analysis forces it and these neighbours to be cosets of one subgroup $H$, uniquely determined by its translation stabilizer. When $r=2$ and the group order is odd there is no subgroup of order two. Both blocks must use both signs. With singleton offsets $A=\{a\},B=\{b\},C=\{f\},E=\{e\}$ equality of the two union sizes to one forces $a+b=f+e$. Thus all the retained pairs have the same sum $c$.

On the retained $b'=(1+o(1))D/\sqrt r$ blocks at least $\exp((c_r+o(1))D)$ distinct selections are genuinely Sidon, since the discarded choices and records cost only $\exp(o(D))$ and taking subsets preserves the property.

### Eliminating residual conflicts

For odd $r$ consider any nontrivial equal sum among the retained coset indices in $G/H$. No term occurs on both sides after cancellation. Different doubles cannot coincide in the odd-order quotient. Thus three or four indices occur and at least one has multiplicity one. Choose representatives. If the sums differ by $h\in H$, adjust a representative appearing once to obtain equality in $G$. Each such conflict therefore forbids at least one selection on at most four blocks. For $r=2$ use directly the blocks supporting a violating selection.

Take a maximal family of conflicts with disjoint block supports and let its size be $m$. Independent uniform choices among $1+r$ possibilities per block show that the number of admissible selections is at most
$$
 (1+r)^{b'}(1-(1+r)^{-4})^m .
$$
Comparison gives $m=o(D)$. Remove the at most $4m$ supporting blocks. By maximality the remaining system has no conflict. This proves necessity. The actual number of valid choices is essential, since few exceptional block pairs alone need not have a small vertex cover.

### Reflected pairs

Translate by $-c/2$ and write the pairs as $\{\pm x_i\}$. The condition is equivalent to the sets
$$
 \{\pm x_i\pm x_j\},\qquad i<j,
$$
each having size four and being mutually disjoint. The four values are distinct and nonzero by odd order and disjointness. Coincidence from two disjoint index pairs violates the condition directly. If an index is shared, equal signs would cancel and identify two different orbits. Opposite signs give a double equal to the sum of points from the other two orbits. Conversely a violating transversal gives a repeated signed sum for four different points, or by rewriting $2x=y+z$ as $x-y=z-x$ for three points. Equality between distinct doubles is impossible.

Consequently $4\binom{b'}2\le N-1$ and equality in the asymptotic count requires coverage of a proportion $1-o(1)$ of the nonzero elements. This leaves the existence of such near covers in prime cyclic groups open here. The symmetric Sidon condition of Forey, Fresán and Kowalski, which permits nontrivial equalities only at the centre sum, suffices after discarding a fixed point. Its converse fails. In the group modulo eleven every transversal of $\{\pm1,\pm3\}$ is Sidon, but $1+1=3+(-1)\ne0$. That equality uses both points of one orbit.

## References

1. [Tianchi Yang. Hypergraph containers with deferred constraints](https://arxiv.org/abs/2611.39808)
2. [Marcelo Campos, Wojciech Samotij. Towards an optimal hypergraph container lemma](https://arxiv.org/abs/2408.06617)
3. [Sean Eberhard, Freddie Manners. The apparent structure of dense Sidon sets](https://arxiv.org/abs/2107.05744)
4. [László Babai and Vera T. Sós. Sidon Sets in Groups and Induced Subgraphs of Cayley Graphs](https://www.sciencedirect.com/science/article/pii/S0195669885800019)
5. [Matt DeVos. A short proof of Kneser's addition theorem for abelian groups](https://arxiv.org/abs/1303.3539)
6. [Arthur Forey, Javier Fresán and Emmanuel Kowalski. Sidon Sets in Algebraic Geometry](https://people.math.ethz.ch/~kowalski/algebraic-sidon-sets.pdf)
7. [James Singer. A theorem in finite projective geometry and some applications to number theory](https://doi.org/10.2307/1990067)
