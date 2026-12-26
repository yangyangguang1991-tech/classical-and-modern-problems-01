# Odd cofactors and the constant coefficient

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-012 · First edition

## Abstract

The three deck tests determine a residue in odd order. The universal complement moduli are exactly two and four.

## Setting and related work

Seven and Ünal give an even-diagonal determinant criterion. The graph argument below supplies its specialization. Spier gives the complement result modulo four. The classical cospectral example is also recorded in the tables of Brouwer.

## Determinants in odd order

For an undirected simple graph on $n\ge3$ vertices write $A$ for its adjacency matrix and $f(x)=\det(xI-A)$. Let $g_i$ be the characteristic polynomial after deletion of vertex $i$. We receive the multiset of integral polynomials. Since $\sum_i g_i=f'$, integration in characteristic zero determines all but the constant. The coefficient of $x^{n-3}$ in $g_i$ is minus the corresponding card's edge count. Sum the counts and divide by $n-2$ to get the original edge count $E$. Subtraction gives all degrees $d_i$ in card order.

Let $n$ be odd, $S=\{i:g_i(0)\text{ is odd}\}$ and $T$ its complement. The even-diagonal determinant test of Seven and Ünal specializes to
$$
 \det A\equiv 2e(S)\pmod4,
$$
where $e(S)$ counts internal edges. Here is a direct argument. The binary matrix is alternating. At rank at most $n-3$, all principal cofactors vanish modulo two and the Smith form gives $8\mid\det A$. Otherwise the rank is $n-1$ and the binary adjugate equals $ss^\top$ for the nonzero kernel vector $s$. Its diagonal identifies $s$ with the indicator of $S$. Replace one basis vector indexed by $S$ by that indicator, lifted with entries zero and one. The change is unimodular. Congruence gives an odd complementary minor, even off-diagonal entries in the replaced row and column, and diagonal entry $2e(S)$. Expansion proves the formula.

Three sufficient tests follow.

1. If $|S|<n$ and all odd traces through $|S|$ vanish, the induced graph on $S$ is bipartite. Its vertex degrees are even because $As=0$ modulo two. Thus its edges decompose into even cycles. Newton's identities recover the required traces. If $S$ is the whole vertex set, use $E$ directly.
2. If $|T|\le2$, use $e(S)=E-\sum_{i\in T}d_i+e(T)$. A pair in $T$ has an internal edge exactly when either member has odd degree, since each has an even number of neighbours in $S$.
3. For even $t$, two odd card values $g_i(t),g_j(t)$ in distinct classes modulo eight force $f(t)\equiv2\bmod4$. Indeed Jacobi's identity says their product differs from a square by $f(t)$ times an odd-order alternating determinant modulo two. The latter determinant is even. If $4\mid f(t)$ the two odd values have product one modulo eight and must be equal there. Subtract the known $f(t)-f(0)$.

A nine-cycle on vertices 1 through 9 with extra neighbours $\{1,2\}$ for 10 and $\{6,9\}$ for 11 gives $S=\{1,\ldots,9\}$, $e(S)=9$ and determinant $-2$. This tests the second criterion outside the rank-deficient case.

## The complement modulus

The moduli $m\ge2$ for which the characteristic polynomial modulo $m$ always determines its complement modulo $m$ are exactly 2 and 4. Spier's Theorem 12 gives four. For two put $t=x+1$ in the matrix determinant lemma to obtain $\bar f_{\rm comp}(x)=\bar f(t)(1+n/t)$. Indeed for the all-ones vector $e$, $e^\top A^j e$ is even for every $j>0$, by alternation at odd powers and repeated halving at even powers over the binary field. Conversely the classical cospectral pair $K_{1,4}$ and $C_4\sqcup K_1$ has polynomial $x^3(x^2-4)$. Their complements have four and two triangles. The coefficient of $x^2$ therefore differs by four, forcing $m\mid4$. The two graphs have different deletion decks.

## References

1. [Thomás Jung Spier. Efficient reconstruction of the characteristic polynomial](https://arxiv.org/abs/2503.17853)
2. [Lv, Wang and Zhang. Nearly Cospectral Graphs and the Polynomial Reconstruction Problem](https://doi.org/10.37236/14650)
3. [Seven and Ünal. Congruence invariants of matrix mutation](https://doi.org/10.1016/j.jpaa.2025.107920)
4. [A. E. Brouwer. Numbers of characteristic polynomials and cospectral graphs for A](https://aeb.win.tue.nl/graphs/cospectral/cospectralA.html)
