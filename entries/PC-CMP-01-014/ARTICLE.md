# Arithmetic filters for the missing constant

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-014 · First edition

## Abstract

A square test recovers the missing integer constant in an eleven-vertex example. A monotonicity condition on positive square roots of the cards gives a separate uniqueness criterion.

## Setting and related work

The determinant criterion follows Seven and Ünal. Spier supplies the complement result. Sciriha and Farrugia give background on reconstruction and adjugates. The density assertion uses the Chebotarev theorem.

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

## The integer constant

Write $f=F_0+c$ with $F_0(0)=0$. Hadamard's inequality gives $|c|\le\lfloor\sqrt{\prod_i d_i}\rfloor$. For an odd prime $p$ and $t\in\mathbb F_p$, two nonzero card values of opposite quadratic character exclude $c=-F_0(t)$ modulo $p$. Indeed at a root of $f$ their product must equal a square by Jacobi's identity.

For the eleven-vertex example the degree product gives bound 101, and the residue modulo four is two. There are 50 candidates. The primes 3, 5, 7, 11, 13 and 23 successively leave 17, 14, 9, 6, 2 and 1. The last two before the final test are $-22$ and 2. Thus the constant is 2. All card coefficients are included in the program.

**Scope of the test.** For a monic irreducible factor of a candidate take a root $\alpha$ and $K=\mathbb Q(\alpha)$. If a nonzero product $u=g_i(\alpha)g_j(\alpha)$ is nonsquare in $K$, choose a finite normal closure containing $K(\sqrt u)$ and an automorphism fixing $K$ and reversing $\sqrt u$. By Chebotarev a positive-density set of rational primes realizes its conjugacy class. Choose a prime above each with that Frobenius and avoid ramification, two and the finitely many primes dividing the norm of $u$. The reduction of $\alpha$ is fixed by Frobenius and belongs to the prime field, while the square root is negated. The candidate fails there. Conversely, if all products on every factor are zero or squares in that number field, write their square roots as rational polynomials in $\alpha$ and clear denominators. Outside finitely many primes the products at every linear root are squares or zero. Thus the filter alone has a definite algebraic limitation.

**A real-root criterion.** Let $r$ be the largest card root, and on $x>r$ put
$$
 D(x)=\frac{\sum_i d_i\sqrt{g_i(x)}}{\sum_i\sqrt{g_i(x)}} .
$$
If $g_i'g_j\le g_j'g_i$ throughout this interval whenever $d_i>d_j$, the integer polynomial is unique. For an implementation with top eigenvalue $\rho\ge r$ of multiplicity $b$, the diagonal resolvent shows that the limits of $g_i(x)/(x-\rho)^{b-1}$ at $\rho$ are a common positive constant times the diagonal of the top spectral projector. Its diagonal square roots give the sum of the positive unit Perron vectors on the components attaining $\rho$, extended by zero elsewhere. This vector $y$ satisfies $d^\top y=\rho e^\top y$, so $D(\rho+)=\rho$, including an endpoint with zero denominator. The derivative $D'$ is the weighted covariance of $d_i$ and $g_i'/(2g_i)$ with weights proportional to the square roots. The pairwise order makes this nonpositive. Therefore $x-D(x)$ increases strictly, allowing at most one such root. Then $c=-F_0(\rho)$.

The criterion is conditional. At $x=3$ the cards numbered 6 and 10 in the example have values 11504 and 11856, derivatives 57976 and 57232 and degrees 3 and 2. Their cross difference is 28966528. Here $3>r$ since each remaining component has maximum degree at most three and is not 3-regular. The square filter works even though the ordering fails.

## Scope of the result

The tests are sufficient criteria. If several constants survive the residue tests and the ordering condition fails, the proof supplies no general rule for selecting the correct constant.

## References

1. [Thomás Jung Spier. Efficient reconstruction of the characteristic polynomial](https://arxiv.org/abs/2503.17853)
2. [Lv, Wang and Zhang. Nearly Cospectral Graphs and the Polynomial Reconstruction Problem](https://doi.org/10.37236/14650)
3. [Seven and Ünal. Congruence invariants of matrix mutation](https://doi.org/10.1016/j.jpaa.2025.107920)
4. [A. E. Brouwer. Numbers of characteristic polynomials and cospectral graphs for A](https://aeb.win.tue.nl/graphs/cospectral/cospectralA.html)
5. [Alexander Farrugia. Recovering the characteristic polynomial of a graph from entries of the adjugate matrix](https://www.um.edu.mt/library/oar/bitstream/123456789/137225/1/Recovering_the_characteristic_polynomial_of_a_graph_from_entries_of_the_adjugate_matrix%282022%29.pdf)
6. [Irene Sciriha. Polynomial reconstruction. Old and new techniques](https://www.um.edu.mt/library/oar/bitstream/123456789/28359/1/Polynomial_reconstruction_old_and_new_techniques_2002.pdf)
7. [MIT 18.785, Lecture 28. Global class field theory and the Chebotarev density theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf)
8. [Sciriha and Stanić. The polynomial reconstruction problem. The first 50 years](https://doi.org/10.1016/j.disc.2023.113349)
