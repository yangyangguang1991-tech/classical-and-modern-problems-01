# Edge recovery from vertex-deleted polynomials

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-015 · First edition

## Abstract

A factorization test recovers each edge in an explicit class of graphs. In the remaining cases it determines the action on a subspace and bounds the number of possible adjacencies.

## Setting and related work

The reconstruction input is the ordinary polynomial deck. Spier gives the walk information and the complement theorem. The proof includes the maximal-rank step and uses Jacobi identities to read entries.

## A reconstruction theorem modulo four

For a simple undirected graph of order $n\ge3$, let $f=\det(xI-A)$ and let $g_i$ be the vertex-deleted polynomials in any order. The data are integral. The derivative identity $f'=\sum_i g_i$ determines every nonconstant coefficient exactly. Also $-[x^{n-3}]g_i$ counts edges of the card. Summing and dividing by $n-2$ gives the original edge count, hence the degree corresponding to each card.

**Theorem.** The polynomial deck determines $f$ and the characteristic polynomial of the complement modulo four.

Spier's Theorems 9 and 12 cover even order, odd order below maximal binary walk rank, and passage to the complement. We prove the remaining assertion for $n=2m+1$ and binary walk rank $m+1$.

Write bars for reduction modulo two, $e$ for the all-ones column and $a=\bar A e$. In the determinant expansion, reverse a canonically selected cycle of length at least three to cancel terms in pairs. Only matchings survive. Hence
$$
 \bar f=xh^2,\qquad \bar g_i=q_i^2,\qquad \bar D_{ij}=xk_{ij}^2
$$
for the double deletion $D_{ij}$ with $i\ne j$. The monic polynomials $h,q_i$ have degree $m$ and are known, since the missing constant is even. Put $k_{ii}=0$, $K=(k_{ij})$, $q=(q_i)$ and $P=\operatorname{adj}(xI-A)$. Jacobi's identity $P_{ij}^2=g_i g_j-fD_{ij}$ for distinct indices gives
$$
 \bar P=qq^\top+xhK .
$$
The diagonal follows from the cards. In $\mathbb F_2(x)$ put $R=(xI-\bar A)^{-1}$. Symmetry and $R'=R^2$ imply $((Re)_i)^2=R'_{ii}=q_i^2/(x^2h^2)$. Thus $Re=q/(xh)$ and $\bar P e=hq$. Differentiating $\bar f$ gives $\sum_i q_i=h$. From $(xI-\bar A)q=xhe$ we get $q^\top a=0$. Substituting into $\bar P a=x\bar P e-\bar f e$ proves
$$
 Ka=q+he .
$$

Lift $h,q_i$ coefficientwise to zero-one integer polynomials $H,Q_i$. Define
$$
 U=(f-xH^2)/2,\qquad L_i=(g_i-Q_i^2)/2,\qquad S=\sum_i a_i\bar L_i .
$$
In $(\mathbb Z/4)[x]/(xH)$, $P_{ij}-Q_iQ_j$ is even, so their squares coincide. Expand Jacobi's identity there, cancel the common term and divide by two before reducing modulo two. This is valid because a monic divisor gives a free module over $\mathbb Z/4$ in which the elements killed by two are exactly the even elements. We obtain
$$
 \bar L_i q_j^2+\bar L_j q_i^2\equiv x\bar U k_{ij}^2\pmod{xh}.
$$
The diagonal version is zero on both sides. Multiply by $a_j$ and sum over $j$. Since squaring is additive, $q^\top a=0$ and $Ka=q+he$ yield
$$
 q_i^2(S-x\bar U)\equiv0\pmod{xh}.
$$

The expansion $Re=\sum_{j\ge0}\bar A^je\,x^{-j-1}=q/(xh)$ shows that the coefficient columns of $q$, in descending order, are a unit triangular transform of $e,\bar Ae,\ldots,\bar A^me$. The first dependence would trap all later columns in the earlier span. Maximal rank therefore makes these $m+1$ columns independent. The row polynomials span all polynomials of degree at most $m$, including 1. Square such a linear combination and sum the row congruences to get $S\equiv x\bar U\bmod xh$.

Testing constants zero and two in the integrated polynomial suffices. Their right sides differ by $x$, which cannot vanish modulo $xh$ of degree at least two. Exactly one passes. Repeated factors of $h$ cause no problem. At lower rank the row congruences distinguish the two residues precisely when $h$ fails to divide some $q_i^2$. The low-rank theorem of Spier covers the remaining cases. No conclusion about a unique integer constant in general follows.

For the edges $12,15,23,24,34$ on five vertices, $f=x^5-5x^3-2x^2+4x+2$ and $h=S=x+x^2$. The test gives constant two. Exhaustive small graphs and fixed-seed larger tests in the accompanying implementation compare the selected residue with direct integer determinants after the decoder has processed the cards alone.

## Reading edges

Let $a=n\bmod2$ and $m=\lfloor n/2\rfloor$, now allowing both parities. Write
$$
 \bar f=x^a h^2,\qquad \bar g_i=x^{1-a}q_i^2,\qquad
 \bar D_{ij}=x^a z_{ij}^2
$$
for distinct indices. Lift $h,q_i$ to $H,Q_i$ as before and write $U=(f-x^aH^2)/2$, $L_i=(g_i-x^{1-a}Q_i^2)/2$ reduced modulo two. For each monic irreducible $p$ dividing $h$ prescribe
$$
 v_p(k)=\left\lceil\max(v_p(h)-v_p(U),0)/2\right\rceil
$$
with $v_p(0)=\infty$, and no other factors.

Jacobi gives $\bar P_{ij}=x^{1-a}q_iq_j+x^ahz_{ij}$. Repeating the monic quotient calculation modulo $x^aH$ gives
$$
 x^{1-a}(L_iq_j^2+L_jq_i^2)\equiv x^a U z_{ij}^2\pmod{x^a h}.
$$
For odd $n$ divide through by $x$. Thus $Uz_{ij}^2\bmod h$ is known in either parity. The kernel of this binary linear map is precisely the multiples of $k$. The difference of two monic solutions of degree $m-1$ has degree at most $m-2$. If $\deg k\ge m-1$, uniqueness follows. Existence is supplied by the graph. The coefficient of $x^{n-2}$ in the resulting off-diagonal adjugate entry is the adjacency bit, by expanding the resolvent at infinity.

In general let $L=h/k$. Choices of the monic solutions change each resolvent entry by a polynomial divided by $L$. Diagonal entries are known. The strictly negative part of $LR$ at infinity is $L(\bar A)R$, by polynomial division, so one recovers $L(\bar A),\bar A L(\bar A),\ldots$. Adjoin the binary walk columns, recoverable by Spier's Theorem 8, to the image of $L(\bar A)$ and call the span $E$. The next columns give the action on $E$.

With $d=\operatorname{codim} E$, differences of realizations are alternating forms on the quotient, allowing at most $2^{d(d-1)/2}$ possibilities. At $d=2$ the only nonzero difference is $st^\top+ts^\top$ for a basis $s,t$ of $E^\perp$. More generally row $i$ is unique if every nonzero vector of $E^\perp$ vanishing at $i$ has weight greater than $2\min(d_i,n-1-d_i)$. This bounds the distance between two rows of the prescribed degree. Append the corresponding coordinate vector to $E$ by symmetry and repeat.

For an eleven-cycle with chords $13,14$ one finds $h=x^5+x^4+x$ and $k=h$. With chords $13,49$ one obtains $h=x^5+x^4+x^3$, $k=x^3+x^2+x$ and residual codimension two. The nonzero orthogonal masks, first vertex in the lowest bit, are 718, 1530 and 1844. The alternative violates the card degrees. These examples illustrate two separate sufficient tests.

## Scope of the result

The forced subspace and degree constraints need not settle every adjacency by this method. The argument gives no classification of all graphs with an ambiguous deck.

## References

1. [Thomás Jung Spier. Efficient reconstruction of the characteristic polynomial](https://arxiv.org/abs/2503.17853)
2. [Lv, Wang and Zhang. Nearly Cospectral Graphs and the Polynomial Reconstruction Problem](https://doi.org/10.37236/14650)
