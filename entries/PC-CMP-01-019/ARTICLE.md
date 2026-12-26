# The first obstruction in sparse forests

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-019 · First edition

## Abstract

At vanishing mean degree the first transition for reconstruction of the graph occurs at edge probability of order n to the power minus 11/10. The critical success probability is the probability of at most one occurrence of an explicit tree in the limiting Poisson law.

## Setting and related work

Stevanović and Brankov study trees characterized by eigenvalues and angles. The proof here uses a component exchange and an exhaustive calculation allowing arbitrary sizes for competing components.

## Information supplied by the deck

Let $A$ be the adjacency matrix of a simple undirected graph on $n\ge3$ vertices, $F=\det(xI-A)$ and $g_i=\det(xI-A_{-i})$, where the subscript deletes row and column $i$. The ordinary polynomial deck is the unordered multiset of the $g_i$. Equal decks can be aligned by giving matching cards the same index. We have $F'=\sum_i g_i$. Thus all coefficients except the constant are determined. In particular the power sums of the eigenvalues through degree $n-1$ are known by Newton's identities. The coefficient of $x^{n-3}$ in $g_i$ is minus the number of edges remaining. Summing those counts and dividing by $n-2$ gives the edge count and then each degree $d_i$. For $n\ge4$ the cubic trace of a card is six times its triangle count. Each original triangle survives on $n-3$ cards. Thus the number of triangles through each vertex is also known.

## Certifying a forest from diagonal resolvents

When $F$ is known the ratios $r_i=g_i/F$ are the diagonal entries of $(xI-A)^{-1}$. They are sums of nonnegative spectral weights divided by $x$ minus the corresponding eigenvalue. The largest pole seen at each vertex is its component's Perron root and the residue is the squared coordinate of the unit positive Perron vector on that component. For an isolated vertex it is one. Summing these individual residues over the vertices gives the component count $k$, even when components have equal radii. Therefore the cycle rank $|E|-n+k$ is determined. If the original graph is a forest every competitor is a forest as well.

## A threshold from a two-component exchange

For $G(n,p)$ assume $d=(n-1)p\to0$. The probability of unique recovery up to isomorphism from the ordinary polynomial deck tends to one for $p\ll n^{-11/10}$ and to zero for $p\gg n^{-11/10}$, where the comparisons here mean ratios tending to zero and infinity respectively. At $p\sim c n^{-11/10}$ with $0<c<\infty$, it tends to
$$
e^{-\lambda}(1+\lambda),\qquad \lambda=c^{10}/4.
$$
The competitor may be any simple graph. A degree-zero vertex $i$ supplies $F=xg_i$ in every realization, allowing the forest test above.

### The exchange

Let $U$ be rooted at a vertex joined to one leaf and to the centre of a three-vertex path. Let $V$ have two three-vertex paths attached at their endpoints to a common new root. The orders are five and seven. With $\odot$ denoting identification of roots put $P=U\odot V$, $A_0=U\odot U$ and $B_0=V\odot V$. Their orders are 11, 9 and 13. The unique degree-four root of $P$ permits two long paths to be exchanged and two leaves at the short fork to be exchanged, so $|\operatorname{Aut}P|=4$.

The two halves supply the same root self-energy because
$$
1/x+x/(x^2-2)=2(x^2-1)/(x^3-2x).
$$
At a joined root the reciprocal diagonal resolvent equals the sum of the two reciprocal root resolvents minus $x$. The full determinant equals this reciprocal times the product of the root-deleted determinants. Hence $F(P)^2=F(A_0)F(B_0)$, writing $F(T)$ for the polynomial of $T$. At a nonroot vertex, eliminating the opposite half modifies only the root through the common self-energy. The diagonal resolvent there is independent of the opposite choice. The two forests $P\sqcup P$ and $A_0\sqcup B_0$ have the same numbers of each half and of joined roots. Multiplying their paired diagonal resolvents by the common polynomial pairs all 22 cards. The component orders distinguish the forests. Adding any common disjoint components preserves this equality.

### Finite lemma with no bound on competitor orders

A forest with an isolated vertex and all components of order at most ten is determined by its deck. With order bound eleven it has a nonisomorphic competitor exactly when it has two or more copies of $P$. The following finite computation is part of the proof.

For each $K=10,11$ generate rooted trees of size at most $K$ by all multisets of smaller rooted trees with total size one less than the desired order. Sorting the parenthesis encodings of the children gives unique rooted codes, and taking the minimum across all roots gives unrooted representatives. Tabulate every value $t=r_i(17)$ together with its possible degrees. The maximum degree in any competitor is at most $K-1$, so 17 exceeds the spectral radius of every competitor and of every subtree.

For a branch after cutting the parent edge the intrinsic root value is $u=1/(17-\sum u_{\rm child})$. Reconnecting gives $t=u+u^2t'$ by a block inverse, with $t'$ the full parent value. Maintain sets of branches indexed by the value required at their parent. Initially all sets are empty. For every type $(t,d)$ choose a multiset of $d-1$ branches requiring parent value $t$, then place the new branch in the set for $t'=(t-u)/u^2$ if this is an allowed value. For a whole tree use $d$ children and keep it if $t=u$. Retain old branches and repeat until the sets stop growing. Induction on branch height includes every finite competitor. The program fails unless equality of successive sets is reached. Equality of cardinalities suffices because the update is monotone. Extra coincidences at the single evaluation only enlarge the list.

Use a column for each candidate tree recording the multiplicities of its evaluated root values. Exact rational generation and elimination modulo 1009 give the following table.

| Bound | Input trees | Values | Branches | Final trees | Modular rank |
|---:|---:|---:|---:|---:|---:|
| 10 | 201 | 1175 | 2023 | 204 | 204 |
| 11 | 436 | 2949 | 5222 | 444 | 443 |

The extra orders are $11,12,12$ and $12,12,13,13,13,13,13,17$ respectively. Modular rank is a lower bound on rational rank by minors. In the second case the displayed exchange is a genuine nonzero relation, so the full kernel is generated by $2P-A_0-B_0$ in component coordinates. The coefficient of $B_0$ makes this primitive over the integers. Since the input has no 13-vertex component, a nonzero feasible exchange requires at least two copies of $P$. This proves the finite lemma.

### Random component counts

For $d\to0$ the expected number of cycles is bounded by $\sum_{j\ge3}(np)^j/(2j)=o(1)$. The expected edge count is $o(n)$, so there is an isolated vertex with high probability. Any component of size at least a fixed $k$ contains a tree on $k$ vertices. Its occurrence probability is bounded by $O_k(n(np)^{k-1})$ by counting embeddings. Use $k=11$ below the threshold and $k=12$ in the critical window.

The number of isolated copies of $P$ has expectation
$$
(n)_{11}p^{10}(1-p)^{11(n-11)+45}/4,
$$
where $(n)_j$ is the falling factorial. Distinct occurrences must be disjoint. For fixed $j$ the ratio of the factorial moment to the $j$-th power of the mean tends to one. The vertex-choice ratio tends to one and the only edge correction is $(1-p)^{-121\binom j2}$. Thus in the critical window the count converges to $\operatorname{Poisson}(\lambda)$. The finite lemma gives success exactly at counts zero and one with probability tending to one. Above the window the mean diverges and the second moment suffices. The obstruction also applies for $d=O(\log n)$ whenever $nd^{10}e^{-11d}\to\infty$, since the other components are unrestricted.

## References

1. [Dragan Stevanović and Vladimir Brankov. Some trees characterized by eigenvalues and angles](https://doiserbia.nb.rs/img/doi/0350-1302/2006/0350-13020693019S.pdf)
