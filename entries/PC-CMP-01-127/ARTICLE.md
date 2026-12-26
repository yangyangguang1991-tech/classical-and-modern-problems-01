# Exponential bounds for long gaps

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-127 · First edition

## Abstract

For every bounded mark interval of positive length we obtain exponential upper and lower bounds. For intervals extending more than sixteen units on both sides we give the exact leading constant and quantitative remainders.

## Setting and related work

We use the mean value theorem of Siegel and the entry and return framework of Marklof. The required integration and sampling identities are derived here. Kleinbock and Mirzadeh study dimension drop for homogeneous flows. Strömbergsson studies avoidance by random lattices. The estimates below use a direct planar argument.

## The random lattice model

Fix a nonempty bounded interval $(a,b)$ of length $L$. Draw a lattice $\Lambda$ of covolume one in the plane with Haar probability, then translate uniformly on $\mathbb R^2/\Lambda$ to obtain $\mathcal A$. A hit has coordinates $(\xi,y)$ with $y>0$ and mark $-\xi y\in(a,b)$. Use log height as time. Set

$$
Q=e^u,\quad
\Omega_Q=\{(\xi,y):1<y<Q,\ a<-\xi y<b\},\qquad
V(u)=\Pr(\mathcal A\cap\Omega_Q=\varnothing).
$$

Let $S(u)$ be the probability at a hit that the next gap exceeds $u$. Interpret any application to a limiting switching process after taking its observation-time limit, with the interval already translated by its phase correction. The results below are statements about this probability space.

The coordinates $t=-\xi y,\lambda=\log y$ have area element $dt\,d\lambda$. Diagonal rescaling gives stationarity. Averaging over the translation torus unfolds a sum over possible starts to area measure. Thus intensity is $L$, and at a hit the starting mark is uniform in $(a,b)$ with point $(-t,1)$ and lattice $(-t,1)+\Lambda$, independently of the Haar base. Indeed one unfolds starts in a unit log interval and rescales the base to put each start at height one.

For $N=\#(\mathcal A\cap\Omega_Q)$ one has $\mathbb E N=\operatorname{Var}N=Lu$. For the factorial second moment unfold the start, sum over nonzero differences in the base and apply Siegel's mean value theorem. The resulting integral is the product of the two areas. Hence $V(u)\le1/(1+Lu)$, with infinitely many hits in either direction almost surely. Integrate the length $(g-u)_+$ of void starts in a gap of length $g$ using stationarity and the start law, or unfold the preceding hit at time $-s$ and integrate $L S(u+s)$ for $s>0$. This gives the entry and return identity of Marklof in the form

$$
V(u)=L\int_u^\infty S(v)\,dv,\qquad
S(u)=-V'_+(u)/L .
$$

We use the primitive vector mean formula with density $1/\zeta(2)$ by Möbius inversion of Siegel's theorem. Given a marked primitive vector $v$, choose the second column $v'+\alpha v$ with $\det(v,v')=1$. The integral over marked lattices has measure $dv\,d\alpha/\zeta(2)$ for $0\le\alpha<1$. Indeed left multiplication by a determinant-one matrix preserves area and translates the fibre coordinate modulo one. Invariance gives the formula with constant fixed by the primitive mean.

For $v=(X/Q,w)$, $w>0$, take $v'=(-1/w,0)$. With independent uniform translation coordinates $\beta,\tau$ along the second and first columns respectively, each row $d=\beta+n$, $n\in\mathbb Z$, has

$$
y\in w(\tau+d\alpha+\mathbb Z),\qquad
-\xi y=\frac y w(d-Xy/Q).
$$

The first height above one is $y_n=1+wp_n$ with $p_n$ the representative of $p+n\alpha$ in $(0,1]$, where $p\equiv\tau+\beta\alpha-1/w$. Thus $p,\alpha,\beta$ are independent uniform variables, and $p_0,p_{-1}$ are also independent of one another. Other rows use this same rotation. The integral element is $dX\,dw\,d\alpha\,d\beta\,dp/(Q\zeta(2))$. An integral over primitive vectors counts with multiplicity unless uniqueness or an explicit partition is proved.

## Exponential bounds for arbitrary intervals

For each fixed interval there exist positive $c,C,\kappa$ such that both $S(u)$ and $V(u)$ lie between $ce^{-u}$ and $Ce^{-\kappa u}$ for $u\ge1$. The argument uses a height contraction and direct avoidance estimates. Compare the homogeneous flow setting of Kleinbock and Mirzadeh and the convex avoidance problem studied by Strömbergsson. Neither comparison supplies the sharp exponent here.

Reflect horizontally to arrange $R=\max(|a|,|b|)=b$. Put $r=1/(16\max(1,R))$. A primitive vector in $(-1/(4Q),0)\times(r,2r)$ occurs with probability $r/(4Q\zeta(2))$ by uniqueness from the determinant bound. Independently take $t>R/(1+r)$ at a hit, with fixed positive probability. Every candidate difference from $(-t,1)$ has determinant with that vector of magnitude below $1/4+4Rr<1$. Thus any hit must be a positive integer step along it, which makes its mark exceed $R$. This proves both lower bounds by the integral identity.

### A contracting average

Let $\lambda$ be shortest base length. Reduce a second basis vector parallel to a shortest one, leaving components at most $\lambda/2$ parallel and $1/\lambda$ perpendicular. Thus $\lambda^2\le2/\sqrt3$ and the covering radius is at most $(\lambda+\sqrt{\lambda^{-2}+\lambda^2/4})/2<2/\lambda$. Use $H=\lambda^{-1/2}$. For an integer $M>256$ define

$$
g=\operatorname{diag}(M,M^{-1}),\qquad U_{s,d}(\xi,y)=(\xi+sy+d,y).
$$

Then $gU_{s,d}g^{-1}=U_{M^2s,Md}$. Average over the children $gU_{i/M^2,j/M}X$ of a state $X$, with $0\le i<M^2$, $0\le j<M$. This operator satisfies

$$
PH\le\rho H+2M,\qquad \rho=16/\sqrt M<1 .
$$

The linear maps and inverses have norm at most $2M$. If $\lambda\ge1/(2M)$ the new height is at most $2M$. Otherwise the transformed shortest vector stays shorter than one and remains shortest by area. For unit direction $(x,y)$ with $|y|\le1/2$, $|x+sy|>1/3$. Otherwise, with $z=-x/y$ and $N=M^2$, the average inverse square root of the stretch is at most

$$
\sqrt{2/M}\,N^{-1}\sum_{i=0}^{N-1}\max(|i/N-z|,1/N)^{-1/2}\le16/\sqrt M .
$$

Group distances in intervals of width $1/N$ with at most two points each and use $\sum_{k\le N}k^{-1/2}\le2\sqrt N$.

### A fixed loss of parameter area

Put $B_*=2M/(1-\rho)$ and choose $H_*>2B_* /(1-\rho)$. At every state of height at most $H_*$ there is a point within $2H_*^2$ of $(-3M^k/4,3M^k/2)$ for sufficiently large fixed $k$. Take $d=1/2$ and $s=(-\xi-1/2-(a+b)/(2y))/y$. Then $1/4<s<3/4$, $5/4<y/M^k<7/4$ and at step $k$ the mark equals the interval midpoint. Varying the parameters changes the mark by at most $y^2|\Delta s|+y|\Delta d|$. Hence a uniformly positive square of parameters works. For fixed sufficiently large $J\ge k$ it contains a full rectangle of the grid with sides $M^{-2J},M^{-J}$ and area $\delta=M^{-3J}$.

By conjugation, iteration on parameter rectangles leaves a normalized remainder acting by $U_{s',d'}$ on each child. Thus in blocks of $J$ levels discard at least one such rectangle when starting below the height threshold. For $D>B_*/\delta$ the surviving weight with original probabilities is bounded by

$$
D(1-\delta 1_{\{H\le H_*\}})+\rho^JH+B_* \le \theta(D+H)
$$

with a fixed $\theta<1$. Below the threshold the saving is at least $D\delta-B_*$ and above it at least $(1-\rho)H/2$. The surviving area after $m$ blocks is at most $\theta^m(D+H)/D$. Integrate over Haar probability, for which $\mathbb E H<\infty$ since $\Pr(\lambda<r)\le\pi r^2$. Each initial shear and translation preserves that law. If $2M^{mJ}\le Q$, avoiding the window requires surviving every block since a tested hit at level $n$ has original height in $(M^n,2M^n)$. Maximize $m$ to obtain $\kappa=-\log\theta/(J\log M)$. Use $LS(u)\le V(u-1)$ for the other bound.

### Exact rate for a wide interval

Suppose $A_0=\min(b,-a)>16$. For every $1\le Y\le Q/2$ an empty window leaves the rectangle $|\xi|<A_0/(2Y)$, $Y<y<2Y$ empty. Diagonal scaling by $(Y/\sqrt{A_0},\sqrt{A_0}/Y)$ makes this a square of side $\sqrt{A_0}$. The covering bound forces a primitive vector of length below $4/\sqrt{A_0}<1$. Its direction in the original lattice is unique and locally constant by strictness, hence common to all $Y$. At the two ends we find $v=(X/Q,w)$ with $|X|<8$, $0<w<4/A_0$, taking the upward sign outside a null set. Such a vector is unique for large $Q$ by determinants.

In the row coordinates above, if $X>\beta$ the row $d=\beta$ has zero at $y_*=\beta Q/X<Q$. Except for $\beta\le8(1+w)/Q$ the point just below has height above one and absolute mark at most $8$. Reflect for $X<\beta-1$. Thus outside strips of volume $O(Q^{-1})$ we need $\beta-1<X<\beta$. Within that range each row has constant sign and absolute mark increasing or concave. Excluding $X$ within $Rw/Q$ of the ends makes the upper endpoint safe. The lowest point suffices on every row.

On the nearest two rows, apart from strips of width $8(1+w)/Q$ in $\beta$, this gives $bw/(1+wp)<\beta<1+aw/(1+wq)$ with $q=p_{-1}$. Feasibility requires $w<1/(L-1)$ so $bw$ and $-aw$ are bounded strictly below one. All other rows are then harmless. Integrating over $X$ of length one and over $\beta$ gives

$$
K=\frac1{\zeta(2)}\int_0^{4/A_0}\int_0^1\int_0^1
(1-bw/(1+wp)+aw/(1+wq))_+\,dp\,dq\,dw,
$$

$$
V(u)=K e^{-u}+O_{a,b}(e^{-2u}),\qquad
S(u)=K e^{-u}/L+O_{a,b}(e^{-3u/2}).
$$

The second estimate follows by bounding $LS$ by the backward and forward negative differences of $V$ divided by step $e^{-u/2}$. The positive part is between $(1-Lw)_+$ and $(1-(L-1)w)_+$ on its support, giving $1/(2L)\le\zeta(2)K\le1/(2(L-1))$, with strict lower bound by positive phases. The positive exponential moments in this case are finite exactly for exponents below one. For general intervals the argument leaves the sharp rate open.

## Scope of the result

For a general interval the two exponential rates in the bounds need not agree. The sharp asymptotic in this article requires the additional size and position hypotheses.

## References

1. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
2. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
3. [Dmitry Kleinbock, Shahriar Mirzadeh. Dimension drop for diagonalizable flows on homogeneous spaces](https://arxiv.org/abs/2207.13155)
4. [Andreas Strömbergsson. On the probability of a random lattice avoiding a large convex set](https://arxiv.org/abs/1008.3805)
