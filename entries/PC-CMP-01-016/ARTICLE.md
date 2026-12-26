# Low-rank changes of adjacency matrices

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-016 · First edition

## Abstract

Two-star changes preserve the whole characteristic polynomial under deck alignment. In an independent-edge graph of density bounded away from zero and one, any nonisomorphic competitor matching degrees and triangle counts has binary difference rank tending to infinity in probability.

## Setting and related work

Spier studies polynomial recovery. Seven and Ünal give related congruence criteria. Xiang studies generalized spectra. The bounded-rank probability estimate here uses elementary exposure and counting.

## Information supplied by the deck

Let $A$ be the adjacency matrix of a simple undirected graph on $n\ge3$ vertices, $F=\det(xI-A)$ and $g_i=\det(xI-A_{-i})$, where the subscript deletes row and column $i$. The ordinary polynomial deck is the unordered multiset of the $g_i$. Equal decks can be aligned by giving matching cards the same index. We have $F'=\sum_i g_i$. Thus all coefficients except the constant are determined. In particular the power sums of the eigenvalues through degree $n-1$ are known by Newton's identities. The coefficient of $x^{n-3}$ in $g_i$ is minus the number of edges remaining. Summing those counts and dividing by $n-2$ gives the edge count and then each degree $d_i$. For $n\ge4$ the cubic trace of a card is six times its triangle count. Each original triangle survives on $n-3$ cards. Thus the number of triangles through each vertex is also known.

## Changes covered by two vertices

Suppose two aligned realizations agree after deleting vertices $u,v$. Put $B=A_{-\{u,v\}}$, $R=(xI-B)^{-1}$ and $D=\det(xI-B)$. Let $a,b$ be the two external adjacency columns and $t$ the edge between the two vertices. Equal external degrees fix $p=a+b$ over the integers. Equal edge totals then fix $t$. The two cards determine $\alpha=a^\top Ra=x-g_v/D$ and $\beta=b^\top Rb=x-g_u/D$. Since $2\gamma=p^\top Rp-\alpha-\beta$ also determines $\gamma=a^\top Rb$, the Schur complement gives the same polynomial
$$
F=D\big((x-\alpha)(x-\beta)-(t+\gamma)^2\big)
$$
in both graphs. If $p$ is cyclic for $B$ over the rationals, expanding $p^\top Ra=\alpha+\gamma$ at infinity determines all $p^\top B^j a$ and hence $a,b$ as well.

Uniqueness up to isomorphism need not hold. Use two adjacent hubs and four disjoint six-vertex blocks, two cycles of length six and two pairs of triangles. Every block is joined completely to one hub. In the first graph put both cycles at one hub and both pairs at the other. In the second graph put one block of each kind at each hub. The two vertices of degree 13 are recognizable, and the block structures at them differ. Every full block contributes $6/(x-2)$ to its hub's Schur complement, by regularity. After a block vertex is deleted, exchanging the hubs if necessary places the changed contribution at the same hub. The products of block determinants agree. After a hub deletion there are again two attached blocks and the full determinant product is unchanged. Thus all 26 aligned cards agree. The common constant term is 8960. With one cycle and one pair moved, the changed edges form a complete bipartite graph with parts of size two and twelve.

## A determinant lift in odd order

Let $n$ be odd, $S=\{i:\det A_{-i}\text{ is odd}\}$, and $e(S)$ the number of internal edges. If $S$ is empty, the alternating binary matrix has rank at most $n-3$. Indeed rank $n-1$ would give a nonzero symmetric rank-one adjugate and a nonzero diagonal entry. The Smith form then gives $8\mid\det A$. Otherwise the rank is $n-1$, and the diagonal of the binary adjugate is the indicator $s$ of $S$, a kernel vector. For $j\in S$ replace the $j$-th standard basis vector by its integral lift $s$. This is unimodular. The resulting congruence has complementary block $B=A_{-j}$, off-diagonal column $2y$ and corner $2e(S)$. Its determinant is
$$
2e(S)\det B-4y^\top\operatorname{adj}(B)y\equiv2e(S)\det B\pmod8.
$$
The inverse of an invertible alternating binary matrix is alternating, by substituting $z=Bw$ into $z^\top B^{-1}z$. Thus the omitted term vanishes modulo eight. If $|S|\le2$ the kernel condition forces $e(S)=0$. If the complement of $S$ has at most two vertices, each outside degree into $S$ is even. Its total degree therefore determines by parity the possible outside edge. The handshaking identity then recovers $e(S)$. In general the argument does not recover $e(S)$ modulo four from the cards alone.

## A bounded-rank uniqueness theorem

Fix $r$ and $0<\delta\le1/2$. For $G\sim G(n,p)$ with $\delta\le p\le1-\delta$, with probability tending to one every labelled graph $H$ agreeing vertex by vertex in degree and triangle count and satisfying
$$
\operatorname{rank}_{\mathbb F_2}(A_G-A_H)\le r
$$
is isomorphic to $G$. The event is simultaneous over all competitors, including those chosen after seeing $G$. The following proof uses only independence of the original edges.

### Changes incident with a bounded set

Fix a set $K$ of $k$ vertices, with $k$ constant. Suppose no edge outside $K$ changes. Expose all edges between $K$ and the remaining vertices, whose incidence rows in $G$ are $u_i$. Every possible row occurs at least $c_k n$ times with high probability simultaneously for all $K$, by binomial concentration and a union bound over at most $n^k$ choices. Constants may depend on $\delta$. The corresponding rows $v_i$ in $H$ have the same weights. Fix a candidate list and $H[K]$, at most $2^{kn+O_k(1)}$ choices, and expose $G[K]$. For each $u$ choose a most frequent corresponding $v=\phi(u)$. The pair class has size at least $\epsilon_k n$.

If $\phi(u)\cdot\phi(w)\ne u\cdot w$ over the integers, these two classes are distinct by weight preservation. Condition on all remaining edges except the rectangle between the classes. In each triangle-count difference for a first-class vertex, the unknown part is that same nonzero coefficient times a row sum in the rectangle. Triangles entirely outside the core cancel and those with two core vertices are already fixed. Each equation has probability at most $C_k/\sqrt n$ by the maximum binomial mass, independently across rows. The power $\epsilon_k n$ absorbs all candidate choices. Thus every successful list preserves all these inner products. Unit rows map to distinct unit rows. Testing against them makes $\phi$ a single coordinate permutation.

Permute the candidate core accordingly and let $S$ be the outside rows still differing. This operation preserves every outside degree and triangle count. If $S$ is nonempty some coordinate $l$ differs in $h\ge |S|/k$ rows. Each of at least $\epsilon_k n$ correct unit rows $u_i=v_i=e_l$ imposes
$$
\sum_{j\in S}(u_{jl}-v_{jl})A_{ij}=0.
$$
The rows are independent for a fixed candidate. The largest atom of the signed sum is at most $\min(1-\delta,C_\delta/\sqrt h)$, by conditioning on one variable and then by conditioning on the smaller sign class. For $|S|\le B$ only polynomially many lists need be considered. For $|S|>B$ choose the fixed constant $B$ so large that the bound raised to $\epsilon_k n$ absorbs $2^{kn+O_k(1)}$. Thus all rows agree. The triangle count at a row of weight two now recovers the corresponding core edge. This also covers $k=1$ without the final step, and $k=0$ is immediate.

### Removing changes inside a small residual set

Suppose the changes lie on stars of a fixed-size set $K$ or inside a disjoint set $T$ of at most $\epsilon n$ vertices. By exposure of the core stars, at least $c_k n$ outside vertices have no core neighbour, uniformly over $K$. For these vertices outside $T$, equal degrees imply that they have no core neighbour in $H$ either. If the binary difference $\Delta[T]$ is nonzero, triangle equality modulo two at each such vertex $i$ requires
$$
\sum_{\{j,l\}\text{ changed in }T} A_{ij} A_{il}=0.
$$
Fix a changed edge and condition on all but its two coordinates in this row. The resulting polynomial $xy+ax+by+c$ is nonzero at some binary input, of probability at least $\delta^2$. The rows are independent, giving probability at most $(1-\delta^2)^{c_k n-|T|}$.

A binary alternating matrix of rank at most $r$ can be represented by assigning each vertex a vector in $\mathbb F_2^r$ and pairing them by one alternating form. Take the quotient by the radical and pad by zeros. There are at most $2^{r|T|+O(r^2)}$ possible restrictions. Sum also over all $K,T$. Choosing $\epsilon=\epsilon(k,r,\delta)>0$ sufficiently small works because the binary entropy of $\epsilon$ and $r\epsilon$ both tend to zero. No list of changed core edges is needed in this step.

### Reduction to the two cases

There are at most $m=2^r$ vector types, with no changes inside one type. If a type of size at least $\eta n$ has $h\ge T_0$ changed neighbours per vertex, preserving degrees forces half of those neighbours to have been adjacent at each vertex. Odd $h$ is impossible. The constraints on different vertices in this type involve disjoint edges and have probability at most $(C_\delta/\sqrt{T_0})^{\eta n}$. For fixed $\eta$ choose $T_0$ large enough to absorb all $m^n$ type assignments and the fixed number of forms.

Choose $m+2$ decreasing positive constants $\eta_0,\ldots,\eta_{m+1}$ starting at one. Given $\eta_i$, take the corresponding $T_0$, then make $m\eta_{i+1}$ smaller than every residual-set constant for $k\le mT_0$. Among the $m+1$ intervals $(\eta_{i+1}n,\eta_i n]$ one contains no type size. All types above this interval together have fewer than $mT_0$ distinct changed neighbours. Take their union as the core $K$. The types below the interval contain in total at most $m\eta_{i+1}n$ vertices. Outside $K$ all changes lie inside this small set. The residual argument removes them and the bounded-core argument gives isomorphism. All constants are fixed before $n$ tends to infinity. The proof does not give a uniform growing-rank statement.

## References

1. [Thomás Jung Spier. Efficient reconstruction of the characteristic polynomial](https://arxiv.org/abs/2503.17853)
2. [Seven and Ünal. Congruence invariants of matrix mutation](https://doi.org/10.1016/j.jpaa.2025.107920)
3. [Ziqing Xiang. Almost all graphs are determined by their generalized spectrum](https://arxiv.org/abs/2610.11047v2)
