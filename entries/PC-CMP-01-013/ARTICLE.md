# Reconstruction of the characteristic polynomial modulo four

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-013 · First edition

## Abstract

The multiset of integral vertex-deleted polynomials determines every coefficient of the original and complementary characteristic polynomials modulo four.

## Setting and related work

Spier proves the even-order and deficient-rank assertions. Lv, Wang and Zhang relate constant differences for a graph and its complement. The proof below handles the odd maximal-rank case by coupling all the Jacobi equations.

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

## References

1. [Thomás Jung Spier. Efficient reconstruction of the characteristic polynomial](https://arxiv.org/abs/2503.17853)
2. [Lv, Wang and Zhang. Nearly Cospectral Graphs and the Polynomial Reconstruction Problem](https://doi.org/10.37236/14650)
