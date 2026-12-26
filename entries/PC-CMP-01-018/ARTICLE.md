# Recovering the integer spectrum across edge densities

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-018 · First edition

## Abstract

For every sequence of edge probabilities the polynomial deck determines the whole characteristic polynomial with probability tending to one. An algorithm with polynomial bit complexity recovers it without an input density. The graph itself can remain ambiguous.

## Setting and related work

Farrugia discusses the polynomial reconstruction problem. The random matrix inputs are from Lei and Rinaldo, Abbe, Fan, Wang and Zhong, and Erdős, Knowles, Yau and Yin. Cvetković and Lepović give the classical equal-angle examples.

## Contents

- [Information supplied by the deck](#information-supplied-by-the-deck)
- [The polynomial at positive edge density](#the-polynomial-at-positive-edge-density)
- [Signs at a rational irreducible factor](#signs-at-a-rational-irreducible-factor)
- [Recovering the polynomial at every edge probability](#recovering-the-polynomial-at-every-edge-probability)
- [Sufficient conditions for the graph itself](#sufficient-conditions-for-the-graph-itself)
- [An obstruction from components](#an-obstruction-from-components)

## Information supplied by the deck

Let $A$ be the adjacency matrix of a simple undirected graph on $n\ge3$ vertices, $F=\det(xI-A)$ and $g_i=\det(xI-A_{-i})$, where the subscript deletes row and column $i$. The ordinary polynomial deck is the unordered multiset of the $g_i$. Equal decks can be aligned by giving matching cards the same index. We have $F'=\sum_i g_i$. Thus all coefficients except the constant are determined. In particular the power sums of the eigenvalues through degree $n-1$ are known by Newton's identities. The coefficient of $x^{n-3}$ in $g_i$ is minus the number of edges remaining. Summing those counts and dividing by $n-2$ gives the edge count and then each degree $d_i$. For $n\ge4$ the cubic trace of a card is six times its triangle count. Each original triangle survives on $n-3$ cards. Thus the number of triangles through each vertex is also known.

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

## Recovering the polynomial at every edge probability

For every sequence $p=p_n\in[0,1]$, with probability tending to one the ordinary polynomial deck of $G(n,p)$ determines its full integer characteristic polynomial among all graphs of the same order. There is a polynomial-time algorithm, independent of $p$, that succeeds with this probability.

Write $d=(n-1)p$. For $d\le0.9\log n$ the expected number of isolated vertices is $n(1-p)^{n-1}\ge n^{0.1-o(1)}$. The variance divided by the squared mean is bounded by the reciprocal mean plus $p/(1-p)$, by counting pairs. An isolated vertex $i$ gives $F=xg_i$ for every realization. For $p\ge1/2$ the positive-density argument applies uniformly. It remains to consider $d\ge0.9\log n$ and $p\le1/2$. Again an isolated vertex settles that case immediately if present.

### Random matrix estimates

Let $L=\max_{j>1}|\lambda_j|$ and orient the unit Perron vector $u$ nonnegatively. Theorem 5.2 of Lei and Rinaldo applied with scale $np$ gives $\|A-\mathbb EA\|=O(\sqrt d)$ with high probability. Hence $\rho=d+O(\sqrt d)$, the largest eigenvalue is simple and $L=O(\sqrt d)$. The maximum degree is $O(d)$ by a Chernoff bound and a union bound.

Apply Corollary 2.1 and Lemma 7 of Abbe, Fan, Wang and Zhong to $A+pI$ with expectation $pee^\top$, gap $np$ and unit population vector $e/\sqrt n$. The condition number is one. The population row norm divided by the gap is $1/\sqrt n$. Each row is independent of the matrix with that row and column removed. Take $\gamma=C/\sqrt d$ in the spectral concentration assumption. For the row concentration inequality the diagonal fluctuation is zero and the other entries are independent centred Bernoulli variables. Use $\alpha=4\log n/(np)$ in Lemma 7. A failure probability at most $2n^{-4}$ per row suffices, with function
$$
\phi(s)=(2+\alpha)/\max(1,\log(1/s)),\qquad\phi(0)=0.
$$
This function is nondecreasing with $\phi(s)/s$ nonincreasing. We have $\gamma+\phi(\gamma)=o(1)$ and $\phi(1)=O(1)$. The rank-one conclusion gives uniformly
$$
u_i=(d_i+p)/(np\sqrt n)+o(n^{-1/2}).
$$
This is an absolute error. In particular $u_i\asymp n^{-1/2}$ at vertices of degree at least $d/20$, called high vertices, and $u_i=O(n^{-1/2})$ everywhere.

With high probability no edge joins two low vertices. Conditional on an edge, the remaining incident degrees at its endpoints are independent. Thus the expected number of such edges is at most $nd\exp(-2(I(1/20)-o(1))d)$, where $I(a)=1-a+a\log a$ and $1.8I(1/20)>1$. In the branch without isolated vertices every low vertex has a high neighbour, giving $u_i\ge c/(d\sqrt n)$ by the eigenvector equation. Positivity and simplicity imply connectedness.

### A common interval for every competitor

Put $V=n^{-1}\sum_i(d_i-\bar d)^2$. With high probability $V\asymp d$. Indeed for $Y_e=A_e-p$, the uncentred sum about $d$ equals $2\sum_eY_e^2+2\sum_{\{e,f\}}Y_eY_f$, the last sum over unordered adjacent distinct edges. Its expectation is $nd(1-p)$ and variance $O(nd+nd^2)$ since any centred edge appearing only once kills the corresponding mixed expectation. The correction $n(\bar d-d)^2$ is $O_{\Pr}(d)$. The spectral measure of the unit constant vector gives $(\rho-\bar d)(\bar d-\lambda_2)\le V$ by integrating $(\rho-x)(\lambda_2-x)\ge0$ on the spectrum. Thus $\rho-\bar d=O(1)$.

Take the smallest even $k\ge\max(6,4\log n/\log d)$. Then $k/d\to0$ and $n(L/\rho)^k=o(1)$. The readable bound $B_k^k=\operatorname{tr}A^k-\bar d^k$ satisfies
$$
(B_k/\rho)^k\le 1-(\bar d/\rho)^k+n(L/\rho)^k=o(1).
$$
In particular $B_k\le\rho 2^{-1/k}<\bar d$ eventually. Every realization has largest eigenvalue at least $\bar d$ and all other eigenvalues of absolute value at most $B_k$. The interval $I$ defined using the largest even $m<n$ now has length at most $n^{O(1)}\exp(-cn/k)$, by the mean value theorem applied to the $m$-th root. Without knowing $p$, use the minimum of all bounds $B_j$ at positive even $j<n$.

### Excluding a second root

Use the same function $D$ as in the positive-density proof. Set $S_u=\sum_i u_i$, $T=\sum_i(d_i-\rho)^2/u_i$ and $Z=\sum_i1/u_i$. At vertex $i$ let $y_j=u_j/u_i$ for its neighbours. Since $\sum_{j\sim i}y_j=\rho$, weighted Cauchy–Schwarz gives
$$
(d_i-\rho)^2\le\rho\sum_{j\sim i}(1-y_j)^2/y_j.
$$
Divide by $u_i$, sum and use the edge identity in the positive-density proof. This yields $T\le-\rho\sum_i(d_i-\rho)/u_i$. The resolvent expansion there with $L$ in place of $B$ gives
$$
2 S_u\rho^2 D'(\rho)\le -T+\frac{d_{\max}}{\rho-L}\sqrt{TZ}.
$$
The middle term cancels exactly because $\sum_i(d_i-\rho)u_i=0$. On the high vertices $\sum(d_i-\rho)^2\ge cnd$ with high probability. The full sum is at least $nV$ and the number of low vertices times $d^2$ is $o_{\Pr}(nd)$ by the one-vertex Chernoff bound and Markov's inequality. The high-vertex bounds on $u_i$ give a ratio of the corresponding contributions to $T$ and $Z$ at least $cd$. At each low vertex $(d_i-\rho)^2\ge cd^2$. Hence $T/Z\ge cd$ and $D'(\rho)<0$ for large $n$.

On $I$ the gap and the lower bound for $u_i$ keep all $b_i(x)$ positive with inverse bounded by a polynomial. The square roots, their first two derivatives and therefore $D''$ have polynomial bounds after cancellation of the common factor. Consequently $D'<1/2$ throughout $I$ for large $n$. As before every realization must give a fixed point there. The fixed point is unique and determines $F$.

### Bit complexity

First use any isolated vertex. Otherwise compare the even-moment bounds by exact powers of nonnegative rationals and construct outward enclosures for $I$. Use $M=n^3$ bits after the binary point for the target accuracy. If the required gap or a positive lower endpoint cannot be certified, return undecided. On the high-probability event both margins exceed inverse polynomial size. Taking sufficiently many guard bits bounds the excess interval length by $O(2^{-M})$.

At a dyadic midpoint evaluate $g_i$ exactly and enclose its nonnegative square root by rational bisection. On the successful event the same positivity and derivative bounds hold on this slightly enlarged interval. The common product and the lower bounds on $b_i$ imply $\sum_i\sqrt{g_i}\ge1$. On $|x|\le2n$ the values of the card polynomials and of $F_0'$ are bounded by $(4n)^{O(n)}$ from the eigenvalue bound. Thus $M+O(n\log n)$ bits of absolute working precision suffice for the ratio to error $2^{-M}$, allowing polynomially many bits for exact rational intermediate operations. Bisect by the sign of $D(x)-x$. If its enclosure contains zero, the derivative bound puts the midpoint within $4\cdot2^{-M}$ of the root. Otherwise continue to that interval width. Rounding $-F_0(x)$ to the nearest integer now gives the exact constant. Reject undefined square roots or insufficient precision and cap the number of bisections by $O(M+\log n)$. These tests give a polynomial time bound even on exceptional inputs.

## Sufficient conditions for the graph itself

For a connected graph with known $F$, let $f$ be the rational irreducible factor of the Perron root. The positive projection
$$
P_\rho(i,j)=\sqrt{g_i(\rho)g_j(\rho)}/F'(\rho)
$$
has entries in $\mathbb Q(\rho)$ by the adjugate formula. Take its algebraic conjugates for all roots of $f$, write $P$ for their sum, $C$ for their eigenvalue-weighted sum, and $Q=I-P$. If the remaining spectrum is in $[l,r]$, put $t=(l+r)/2$ and $\ell_i=Q_{ii}$. Then
$$
|A_{ij}-(C+tQ)_{ij}|\le (r-l)\sqrt{\ell_i\ell_j}/2
$$
by compressing $A-tI$ to the range of $Q$. A strict bound below one half at each off-diagonal pair recovers all entries by rounding. A finer test puts variables $z_\lambda$ on the remaining projection entries, imposes $\sum z_\lambda=Q_{ij}$ and $|z_\lambda|\le\sqrt{P_\lambda(ii)P_\lambda(jj)}$, and optimizes $\sum\lambda z_\lambda$. A single binary value in the resulting interval after adding $C_{ij}$ determines that edge. The empty residual spectrum gives $A=C$ directly.

If the residual diameter is less than two the residual roots are one integer or two consecutive integers. Indeed every irreducible factor is totally real with roots in an interval of length less than two. Translate the interval inside $[-1,1]$. For degree $m$ the Vandermonde determinant, using monic rescaled Chebyshev columns and Hadamard's bound, gives
$$
\sqrt{|\operatorname{disc}|}\le m^{m/2}2^{-(m-1)(m-2)/2}.
$$
For $m\ge5$ this is less than one and decreases. For $m=3,4$ it is below the totally real Minkowski lower bound $m^m/m!$ on the square root of the field discriminant, which divides the polynomial discriminant. For $m=2$ the positive nonsquare discriminant is at least five. Thus only linear factors occur. Since $P_{ii}>0$, the rounding condition is strict. If at least five roots remain counted with multiplicity, one has multiplicity at least three. Its multiplicity on every card is at least two. Interlacing forces it in every realization, and integration fixes $F$ without an extra input.

For example replace the four vertices of a path by modules of sizes $2,2,3,4$, alternately independent and complete starting with independent. Join consecutive modules completely. Then
$$
F=x^3(x+1)^4 f,\qquad f=x^4-4x^3-19x^2+42x+48.
$$
Modulo seven the gcd of $f$ and $x^{49}-x$ is one, excluding linear and quadratic factors. Increasing each module size independently by any nonnegative multiple of seven leaves the quotient polynomial unchanged modulo seven. The remaining within-module eigenvalues are zero and minus one, giving an infinite family reconstructed among unrestricted competitors.

When $F=fg$ with two distinct irreducible factors and $f$ the Perron factor, the sign result gives every competitor as $C+D_0(A-C)D_0$ for a diagonal sign matrix $D_0$. A changed edge requires $C_{ij}=1/2$. This is impossible if the resultant of $f,g$ is odd, since the Bézout formula for the projection has denominator dividing that resultant.

For fixed $0<p<1$, on the high-probability event of Theorem 2.16 of Erdős, Knowles, Yau and Yin, the nonprincipal coordinates have magnitude at most $n^{-1/2+o(1)}$. The shift by a scalar diagonal and scaling used to normalize the matrix preserve eigenvectors. Together with a residual diameter $O(\sqrt n)$, the condition $\deg f\ge n-n^{1/2-\epsilon}$ for fixed $\epsilon>0$ suffices for rounding. The argument does not prove that this degree condition typically holds.

## An obstruction from components

The two 19-vertex trees in the program illustrate the equal-angle phenomenon of Cvetković and Lepović. Direct integer arithmetic gives the same polynomial and all 19 cards in matching order after sorting. The total numbers of walks of length nine are 35,506 and 35,498, proving nonisomorphism. Replacing a component of one type by the other preserves the whole deck by multiplication and changes the multiset of component types.

For $d=O(\log n)$ the expected number of components of a specified such type $T$ is asymptotic to $nd^{18}e^{-19d}/|\operatorname{Aut}T|$ when the mean is positive. Distinct overlapping vertex sets cannot both realize components. For disjoint sets the joint probability divided by the product is $(1-p)^{-361}=1+o(1)$. The second moment gives nonuniqueness with high probability whenever $nd^{18}e^{-19d}\to\infty$, in particular at any fixed positive limiting mean degree. Polynomial recovery and graph recovery therefore have different scopes.

## References

1. [Alexander Farrugia. Graphs Having Most of Their Eigenvalues Shared by a Vertex Deleted Subgraph](https://www.mdpi.com/2073-8994/13/9/1663)
2. [Jing Lei, Alessandro Rinaldo. Consistency of spectral clustering in stochastic block models](https://arxiv.org/abs/1312.2050)
3. [Emmanuel Abbe, Jianqing Fan, Kaizheng Wang, Yiqiao Zhong. Entrywise Eigenvector Analysis of Random Matrices with Low Expected Rank](https://arxiv.org/abs/1709.09565)
4. [László Erdős, Antti Knowles, Horng-Tzer Yau, Jun Yin. Spectral statistics of Erdős-Rényi graphs I: Local semicircle law](https://arxiv.org/abs/1103.1919)
5. [Dragoš Cvetković and Mirko Lepović. Cospectral graphs with the same angles and with a minimal number of vertices](https://www.jstor.org/stable/43666387)
