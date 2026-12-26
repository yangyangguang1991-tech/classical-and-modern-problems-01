# Reconstruction of almost all labelled graphs

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-017 · First edition

## Abstract

With probability tending to one the ordinary polynomial deck of a uniform labelled graph determines its isomorphism class and a realization can be found in polynomial time. A separate argument recovers the polynomial at every fixed positive density.

## Setting and related work

The deterministic reduction uses Spier and the complement context of Lv, Wang and Zhang. The distributional inputs are Lemmas 8.5, 8.8 and 8.9 of Xiang, version two. The conclusion for eigenvalues and angles addresses the question following Corollary 8 of Arvind, Fuhlbrück, Köbler and Verbitsky.

## Contents

- [Information supplied by the deck](#information-supplied-by-the-deck)
- [A reconstruction theorem modulo four](#a-reconstruction-theorem-modulo-four)
- [Reading edges](#reading-edges)
- [A bounded-rank uniqueness theorem](#a-bounded-rank-uniqueness-theorem)
- [Almost all labelled graphs](#almost-all-labelled-graphs)
- [The polynomial at positive edge density](#the-polynomial-at-positive-edge-density)
- [Signs at a rational irreducible factor](#signs-at-a-rational-irreducible-factor)

## Information supplied by the deck

Let $A$ be the adjacency matrix of a simple undirected graph on $n\ge3$ vertices, $F=\det(xI-A)$ and $g_i=\det(xI-A_{-i})$, where the subscript deletes row and column $i$. The ordinary polynomial deck is the unordered multiset of the $g_i$. Equal decks can be aligned by giving matching cards the same index. We have $F'=\sum_i g_i$. Thus all coefficients except the constant are determined. In particular the power sums of the eigenvalues through degree $n-1$ are known by Newton's identities. The coefficient of $x^{n-3}$ in $g_i$ is minus the number of edges remaining. Summing those counts and dividing by $n-2$ gives the edge count and then each degree $d_i$. For $n\ge4$ the cubic trace of a card is six times its triangle count. Each original triangle survives on $n-3$ cards. Thus the number of triangles through each vertex is also known.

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

## Almost all labelled graphs

For $G\sim G(n,1/2)$ the ordinary polynomial deck determines $G$ up to isomorphism with probability tending to one. There is a polynomial-time algorithm that outputs a realization with that probability. No independence assumption on a possible competitor is made.

We use $F=f$ for the original characteristic polynomial. The polynomial $L=h/k$ above is determined by the cards. It suffices to show that $\dim\ker L(\bar A)$ is tight. The action on $\operatorname{im} L(\bar A)$ then bounds the binary difference rank between any two aligned realizations. For each fixed rank bound the bounded-rank uniqueness theorem applies, since the degrees and triangle counts are determined. First choose the bound with arbitrarily small limiting tail probability, then let $n$ tend to infinity.

### Distributional input and a local determinant test

Let $K$ now denote the binary span of $e,\bar A e,\ldots$ and $\mathcal D$ this sequence up to and including the first dependency. Let $\mu$ be the minimal polynomial of $e$, and set $\mu_0=\mu$ in even order and $\mu_0=\mu/x$ in odd order. The following inputs are Xiang's Lemmas 8.5, 8.8 and 8.9 in version two of the cited preprint.

* We have $h=\mu_0\gamma'$ with $J_0=\deg\gamma'$ satisfying $\Pr(J_0\ge s)\le(4/3)4^{-s}$. Given its degree, $\mu_0$ is uniform among monic binary polynomials of that degree.
* The form $q_A(z)=\sum_{i<j}A_{ij}z_i z_j$ restricts to a linear form on $K$, with polar form zero there. Given $\mathcal D$ this restriction is uniform on an affine subspace of $K^*$. Outside a $\mathcal D$-measurable exceptional event of probability $O(n^2 2^{-n/2})$, the codimension is at most one. Indeed the space of allowed coefficient vectors contains $e^\perp$ on the complementary event.

Fix an irreducible $\beta\ne x$ of degree $d$ appearing once in $\mu_0$ and absent from $\gamma'$. For a root $\lambda$ in $\mathbb F_{2^d}$ set
$$
w=\big[\mu(X)/(X-\lambda)\big](\bar A)e .
$$
This is a nonzero $\mathcal D$-measurable eigenvector, by independence of the cyclic basis over the extended field. The algebraic multiplicity of $\lambda$ is two. For every corresponding eigenvector $z$,
$0=z^\top\bar A z=\lambda(\sum_i z_i)^2$.
Thus $e$ is orthogonal to the eigenspace and lies in $\operatorname{im}(\bar A-\lambda I)$. If $\lambda$ were semisimple this image would have zero projection to the primary component, contrary to $\beta\mid\mu$. The geometric multiplicity is one. The adjugate at $\lambda$ is a nonzero multiple of $ww^\top$. Normalize the first nonzero coordinate $w_j$ to one, so the complementary principal minor is nonzero.

Write $q_*(z)=\sum_{i<j}z_i z_j$. Then
$$
\beta\mid U\quad\Longleftrightarrow\quad q_A(w)=\lambda q_*(w).
$$
Take the ring $(\mathbb Z/4)[T]/(\widetilde\beta)$ for a monic lift, let $\widetilde\lambda=T$ and lift $w$ with coordinate $j$ equal to one. Replace the $j$-th basis vector by this lift in a congruence of $\widetilde\lambda I-A$. The $j$-th row and column are even, and the complementary principal minor is a unit. Modulo four only the diagonal entry times this minor contributes to the determinant. Vanishing is therefore equivalent to
$$
\widetilde\lambda\sum_i\widetilde w_i^2-2\sum_{i<j}A_{ij}\widetilde w_i\widetilde w_j=0.
$$
The lifted coordinate sum is even, so its square is zero. Also $H(\widetilde\lambda)^2=0$. Dividing the two even expressions by two in the free module and reducing to the residue field gives the test.

Write $w=\sum_l\theta_l w^{(l)}$ in a binary basis of the extension. The binary coefficient vectors lie in $K$. The span of the coordinates of $w$ contains one and is closed under multiplication by $\lambda$ by the eigenvector equation. It is the whole field, so the $d$ coefficient vectors are independent. Since the polar form vanishes,
$$
q_A(w)=\sum_l\theta_l^2 q_A(w^{(l)}).
$$
The squared basis is again a basis. Equality to the fixed value $\lambda q_*(w)$ therefore imposes $d$ independent linear equations before restriction to the conditional affine space.

### Controlling all factors at once

A simple factor of $h$ remains in $L$ exactly when it divides $U$. For a prescribed squarefree product $D_1$ of nonzero-root irreducibles of total degree $j$, consider the event that they are simple in $\mu_0$, absent from $\gamma'$ and retained in $L$. Each coefficient space above lies in $K\cap\ker\beta(\bar A)$, and these spaces form a direct sum by coprimality. Thus $j$ equations have conditional rank at least $j-1$ outside the exceptional event. We condition on $\mathcal D$ alone. Absence from $\gamma'$ is used as an implication to the equations, without conditioning on that absence. Since $\Pr(D_1\mid\mu_0)\le2^{-j}$, the required event outside the exception has probability at most $2^{1-2j}$. Summing over at most $2^j$ products of each degree $j\ge s$ gives $2^{2-s}$.

Let $R$ be the total degree, including multiplicity, contributed by repeated irreducibles of $\mu_0$. For the largest square divisor $g^2$ we have $R\le3\deg g$. By summing over monic $g$,
$\Pr(R\ge s)\le\sum_{j\ge s/3}2^{-j}$.
The degree of simple factors shared with $\gamma'$ plus that of $\gamma'$ itself is at most $2J_0$. A simple factor $x$ can add at most one further degree. In the primary decomposition the kernel dimension is bounded by
$$
\sum_{\beta\mid L}\deg\beta\ v_\beta(x^{n\bmod2}h^2),
$$
where the sum runs over distinct irreducibles. The preceding bounds give $\Pr(\dim\ker L(\bar A)\ge s)=O(e^{-cs})$ for an absolute $c>0$. The exceptional probability satisfies the same bound for $s\le n$, and the tail vanishes for $s>n$. This proves the required tightness.

### Reconstruction algorithm and scope

Compute the affine space of alternating binary matrices acting as prescribed on the recovered subspace. For codimension $d_0>\sqrt{\log_2 n}$ return undecided. Otherwise enumerate at most $2^{d_0(d_0-1)/2}$ candidates and verify every card by integer arithmetic. Binary polynomial factorization, the linear systems and the determinant computations take polynomial time, including coefficient bit lengths. The cut-off loses probability $o(1)$. An implementation may also branch over four possible constants modulo four, discarding inconsistent or excessively large branches. The true branch is retained with high probability and every accepted realization is checked against the full integral deck.

This proves the almost-all assertion for the eigenvalue-and-angle invariant asked about after Corollary 8 of Arvind, Fuhlbrück, Köbler and Verbitsky. That invariant supplies $F$ and each diagonal entry of each spectral projection $P_\lambda$. Consequently $g_i=F\sum_\lambda P_\lambda(ii)/(x-\lambda)$. The question given the adjacency spectrum alone is separate.

The conclusion transfers to $|p-1/2|=O(1/n)$. The likelihood ratio relative to the fair graph has second moment $(1+4(p-1/2)^2)^{\binom n2}=O(1)$, so Cauchy–Schwarz transfers any event of vanishing probability. The bounded-rank argument holds more widely, but the binary distribution input above is specific to the fair law.

## The polynomial at positive edge density

For any sequence of probabilities $p$ bounded below by a positive constant, with probability tending to one the deck of $G(n,p)$ determines the whole characteristic polynomial among all simple graphs. The argument uses a real fixed point.

Uniformly over vertices and distinct pairs, the degrees and codegrees are $pn+O(\sqrt{n\log n})$ and $p^2n+O(\sqrt{n\log n})$, by concentration. Write $\bar d$ for the average degree and $\rho$ for the largest eigenvalue. The graph is connected and $\rho\sim pn$. From $\operatorname{tr}A^4=\sum_{ij}(A^2_{ij})^2=p^4n^4+o(n^4)$ we obtain the deck quantity $B=(\operatorname{tr} A^4-\bar d^4)^{1/4}=o(n)$. Every realization has largest eigenvalue at least $\bar d$, and every other eigenvalue has absolute value at most $B$. For the largest even $m<n$ put $S=\operatorname{tr}A^m$. All candidate largest eigenvalues lie in
$$
I=[(S-(n-1)B^m)^{1/m}, S^{1/m}].
$$
For large $n$ the left endpoint is positive and the length is smaller than every fixed negative power of $n$, by $B/\bar d\to0$.

For the original graph take an orthonormal eigenbasis with positive Perron vector $u$. Uniformly $u_i\asymp n^{-1/2}$. The upper bound follows by Cauchy–Schwarz in $\rho u_i=(Au)_i$. For the lower bound use $\sum_i u_i\ge1/\max_i u_i$ and the codegree bound in $A^2u$. Put
$$
D(x)=\frac{\sum_i d_i\sqrt{g_i(x)}}{\sum_i\sqrt{g_i(x)}},\quad
r_i(x)=\sum_{j>1}\frac{u_{ji}^2}{x-\lambda_j},\quad
b_i(x)=u_i^2+(x-\rho)r_i(x).
$$
Here $u_{ji}$ is coordinate $i$ of the $j$-th eigenvector. The resolvent gives $g_i(x)=b_i(x)\prod_{j>1}(x-\lambda_j)$. On $I$, each $b_i\asymp n^{-1}$ with derivatives $O(n^{-1})$ and $O(n^{-2})$ of orders one and two by the spectral gap. Cancel the common factor in $D$ and differentiate to get $|D''|=O(n)$.

At $\rho$ we have $D(\rho)=\rho$ by summing the Perron equation, and
$$
2\Big(\sum_i u_i\Big)D'(\rho)=\sum_i(d_i-\rho)r_i(\rho)/u_i.
$$
Expanding $1/(\rho-\lambda_j)$ through the linear term gives
$$
r_i(\rho)=1/\rho-2u_i^2/\rho+R_i,\quad
0\le R_i\le d_i/(\rho^2(\rho-B)).
$$
This uses the zero diagonal of $A$ and $(A^2)_{ii}=d_i$. The middle term cancels in the derivative. The Perron equation summed edge by edge gives
$$
\sum_i\frac{d_i-\rho}{u_i}
=-\sum_{\{i,j\}\in E}\frac{(u_i-u_j)^2(u_i+u_j)}{u_i^2u_j^2}\le0.
$$
Since $\max_i|d_i-\rho|=o(n)$, the remainder contributes $o(1)$ to $D'(\rho)$. Hence $D'<1$ on $I$ for large $n$.

Every competing largest root $\rho'$ is simple by the gap, and $g_i(\rho')>0$ for every card by the bounds just proved using the original realization. Its nonnegative Perron vector is therefore proportional to $(\sqrt{g_i(\rho')})_i$ by the spectral projection formula. Consequently $D(\rho')=\rho'$. Strict decrease of $D(x)-x$ implies $\rho'=\rho$. If $F_0$ is the primitive of $\sum_i g_i$ with zero constant, the only possible polynomial is $F_0-F_0(\rho)$.

## Signs at a rational irreducible factor

Suppose two aligned realizations have the same $F$. At a simple monic rational irreducible factor $f$, their adjugates are symmetric of rank one over $\mathbb Q[x]/(f)$ with equal diagonals. Choose a shared nonzero diagonal entry. The rank-one identity determines each entry in its column up to sign, and the entire matrix then follows. The two matrices thus differ by conjugation by a diagonal sign matrix modulo $f$. Monicity and integrality permit reduction modulo two. Each entry of the difference is divisible by the least common multiple of the reductions of all such factors. Taking their product would require additional coprimality.

For a connected original graph the simple Perron eigenvalue has a strictly positive eigenvector, so its projection admits no sign ambiguity in any aligned realization. All conjugate eigenlines are also common. If $f$ contains this root, the rational difference rank is at most $n-\deg f$, and reduction modulo two cannot increase it. This observation does not assert a bounded degree deficit in a random graph.

## References

1. [Thomás Jung Spier. Efficient reconstruction of the characteristic polynomial](https://arxiv.org/abs/2503.17853)
2. [Lv, Wang and Zhang. Nearly Cospectral Graphs and the Polynomial Reconstruction Problem](https://doi.org/10.37236/14650)
3. [Ziqing Xiang. Almost all graphs are determined by their generalized spectrum](https://arxiv.org/abs/2610.11047v2)
4. [V. Arvind, Frank Fuhlbrück, Johannes Köbler, Oleg Verbitsky. On a Hierarchy of Spectral Invariants for Graphs](https://arxiv.org/abs/2310.04391)
