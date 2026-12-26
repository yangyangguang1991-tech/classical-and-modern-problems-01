# Truncation of the two-sided integral

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-131 · First edition

## Abstract

The integral tail has an explicit inverse cubic leading term. Keeping only the nearest two rows would give inverse square decay. Every fixed additional row changes the coefficient.

## Setting and related work

We use the mean value theorem of Siegel and the entry and return framework of Marklof. The required integration and sampling identities are derived here. For the background on successive minimal vectors see Chevallier.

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

## Successive records and the row test

We consider $a=-A$, $b=B$ with $A,B\ge0$, $L=A+B$. Almost surely there are no horizontal or vertical base vectors. Among upward vectors record each new minimum of the absolute horizontal coordinate as height increases. These records $v_j=(x_j,w_j)$ form a doubly infinite sequence. Both projections are dense, and each bounded rectangle contains only finitely many lattice vectors. Together these facts give existence and uniqueness at each height cutoff and heights tending to zero and infinity at the two ends. The vectors are primitive. See Chevallier for background on planar minimal vectors.

Consecutive records have opposite horizontal signs, since otherwise subtraction would improve the earlier record below the next height. They form a basis. In a proper sublattice a point from another coset could be reduced to coefficients in $[-1/2,1/2]$ on these two vectors. Its absolute horizontal coordinate would be below $|x_j|$ and its absolute height below $w_{j+1}$, a contradiction after choosing the sign. Thus

$$
1=|x_j|w_{j+1}+|x_{j+1}|w_j,\qquad
h_j+h_{j+1}<1,\qquad h_j=|x_j|w_j.
$$

The strict difference is $(|x_j|-|x_{j+1}|)(w_{j+1}-w_j)$.

For an upward primitive vector $(x,w)$ with $x>0$, write $h=xw$, $z=y/w$, $t=1+1/w$. In any row $d\in\beta+\mathbb Z$ the marks are $f(z)=z(d-hz)$ with $z$ spaced by one. Choose the first row strictly above $ht-A/t$, so $f(t)>-A$ and $0<z\le t$ gives $f(z)>-A$ by concavity. A negative direction can first be reflected with $A,B$ exchanged.

If $1+w<Q$, the first sample above height one suffices for $d\le0$ or $d>0$ and $d^2<4hB$. In the remaining case put $H=(d^2+4hA)^{1/2}$ and $Z=(d+H)/(2h)$. If $2h<H<L+h$ and $wZ<Q$, the last sample strictly below $Z$ is a hit. Indeed $Z>t$, the function decreases on $[Z-1,Z]$ and $f(Z)=-A$, $f(Z-1)=-A+H-h<B$. Thus a useful sufficient upper margin is

$$
(1+ht-A/t)^2+4hA<(L+h)^2 .
$$

## From line constraints to a probability

Consider a rectangle $0<w\le W$, $|X|\le T$ in the row coordinates, with $T\ge2$ and $W,T$ fixed. For $L\ge1$ and sufficiently large $Q$, up to parameter volume $O_{L,W,T}(Q^{-1})$, emptiness within this rectangle is equivalent to

$$
\beta-1<X<\beta,\quad
\beta\ge D_+,\quad 1-\beta\ge D_-,
$$

$$
D_+=\max_{j\ge0}\{B/(w^{-1}+p_j)-j\},\qquad
D_-=\max_{j\ge0}\{A/(w^{-1}+p_{-1-j})-j\}.
$$

Here and below a row of zero width imposes no restriction in the zero-drift formula. To prove the assertion exclude $\beta$ near zero or one and $X$ near $\beta,\beta-1$, each within $3T(1+L)(1+w)/Q$. If $X>\beta$, the real zero $y_*=\beta Q/X$ lies between $1+w$ and $Q-w$. The samples straddling it have opposite signs and sum of absolute marks

$$
\beta+(Xw/Q)(1-2\lambda)<1
$$

where the lower one is $\lambda w$ below the zero. They cannot both miss. Use reflection on the other side. Inside the indicated $X$ interval the sign is fixed and the absolute mark is increasing or concave. Its value at $Q$ exceeds both widths. Only the lowest heights need testing. With $\delta=1/w$, $H=Xw/Q$ and $z_j=\delta+p_j$ the exact inequalities here are

$$
\beta\ge B/z_j-j+H z_j,\quad
1-\beta\ge A/z_{-1-j}-j-H z_{-1-j},\qquad j\ge0 .
$$

Each threshold changes by at most $T(1+w)/Q$ on setting $H=0$, as does its maximum. This costs the same order of volume in $\beta$, with no factor for the number of rows. Integrating first in $X$ over length one and then in $\beta,p,\alpha$ leaves

$$
G(w)=\mathbb E_{p,\alpha}(1-D_+-D_-)_+.
$$

The error per unit $w$ before multiplying by $1/(Q\zeta(2))$ is $O_{L,T}((1+w)/Q)$, also for growing cutoffs $W=o(Q)$, by the same argument. In that case require $2TW/Q<1$ for uniqueness in the rectangle. In passing from a void estimate to a gap estimate we use that $LS(u)$ lies between the two negative difference quotients of $V$ at $u$ with any positive step below $u$, by monotonicity.

## Unit length with two positive sides

Let $A,B>0$, $A+B=1$. Then

$$
K=\zeta(2)^{-1}\int_0^\infty G(w)\,dw,\qquad
V(u)=K/Q+O_{A,B}(Q^{-2}),\quad
S(u)=K/Q+O_{A,B}(Q^{-3/2}).
$$

Each maximum needs only $j\le w$. All error constants here may depend on both widths.

### Covering a void by possible directions

Take $m=\min(A,B)$, $W=1000/(AB)$, $c=m/1024$ and $T=2/c$. For $w>W$, $h=|x|w\le1/2$ and $|x|\ge8/Q$ the row test forces a hit. Indeed the margin at $t=1$ is $A(2-2h-A)\ge AB$ and changing $t$ costs at most $16/w$. In the last-sample case $H\ge2\sqrt h>2h$, $wZ<8/|x|$. The same estimates apply after reflection.

Take the first record $j$ above $W$. In a void one of $j,j+1$ has $|x|<8/Q$ by the product sum bound. Take the first such record. Use it if its height is at most $cQ$. Otherwise $w_j>cQ/2$, since if we needed the second record then $h_j>1/2$ forces $w_j>w_{j+1}/2$. In that event use $j-1$. Thus either $w\le W$ and $|X|\le T$, or $W<w\le cQ$ and $|X|\le8$.

### Volume at large heights

For sufficiently large $w$ in the second rectangle write $\delta=1/w$, $H=Xw/Q$, $z_j=\delta+p_j$. Here $|H|\le m/32$. Even before testing high crossings the first sample in every nonnegative row cannot be at or below $-A$, and the first in every negative row cannot reach $B$. Thus both exact low inequalities above are necessary. The same analysis applies to the model $H=0$. With $q=p_{-1}$, use $1/z\ge2-z$ on the initial rows to obtain

$$
(B-H)(1-p)+(A+H)(1-q)\le\delta .
$$

The available $\beta$ length is at most $\delta$. Both $1-p,1-q$ are $O(\delta)$. Write $a'=p-q$ for the signed increment. For $a'>0$ let $k$ be least with $p+ka'>1$. Then $0<p_k\le a'$ and

$$
k\ge B/(\delta+a')-2\gg_{A,B}\delta^{-1},\qquad
(k-1)a'\le1-p.
$$

For $a'<0$ start at $q$ and increment by $-a'$. Hence $|a'|=O(\delta^2)$, the common phase area is $O(\delta^3)$, and the full phase and shift volume is $O(\delta^4)$.

### Total error

Take $R=Q^{1/3}$. The directions above $R$ cost $O(Q^{-1}R^{-3})$ by primitive averaging even with multiplicity. This also bounds the corresponding model integral after normalization. Below $R$ there is at most one primitive vector in $|X|\le T$ by determinants. Use the bounded-height comparison up to a sufficiently large fixed $W_1\ge W$. For $W_1<w\le R$ we have $|H|\le m/32$ for large $Q$. The low-constraint intervals in $\beta$ for the actual and model thresholds differ in length of symmetric difference by $O_T(w/Q)$ even when one is empty. Their combined phase projection has area $O(w^{-3})$ by the preceding bounds.

With actual low constraints $\beta=B+H+O(1/w)$ stays away from both ends. The high-crossing test only requires deleting strips of width $O_T(w/Q)$ in $X$ near $\beta,\beta-1$. Integrate the strip width for fixed $\beta$ on the same phase envelope, independent of $X$. Thus the two errors together before normalization cost at most a constant times

$$
\int_{W_1}^R(w/Q)w^{-3}\,dw=O(Q^{-1}).
$$

This proves the void estimate. Since $G(w)\ge1-w$ at small $w$, the coefficient is positive. The return estimate follows by differencing with step $Q^{-1/2}$.

## The cost of truncating the integral

Under the two-sided unit assumptions, let $K_R$ truncate $K$ at $w=R$. Then

$$
G(w)=1/(6ABw^4)+O_{A,B}(w^{-5}),\quad
K-K_R=1/(18AB\zeta(2)R^3)+O_{A,B}(R^{-4}).
$$

Indeed in the positive part write $p=1-\delta r$, $a'=p-q=\delta^2v$, $q=1-\delta r-\delta^2v$. The support is in a bounded rectangle in $r,v$ by the first crossing bound, and the area element is $\delta^3\,dr\,dv$. The initial two rows leave length $\delta(1-r)_++O(\delta^2)$.

For positive $v$ the first crossing is at $k=\lfloor r/(\delta v)\rfloor+1$. Feasibility requires $k\ge B/\delta-O(1)$, hence $r\ge Bv-O(\delta)$. Conversely $r\ge Bv$ gives $k>B/\delta$. From $k$ onwards all positive additional terms are nonpositive. Before $k$ the phases increase. On the negative side $q-ja'$ stays $1-O(\delta)$ through $A/\delta$, so all additional terms are negative or inactive. Thus the initial length is exact there. For negative $v$ exchange the sides, using distance parameter $r+\delta v$ and increment $-v$. The necessary inequality is $r\ge-Av-O(\delta)$ and $r+\delta v\ge-Av$ suffices. A possible violation of $q\le1$ lies in a strip $r=O(\delta)$.

Apart from strips of area $O(\delta)$, the leading region is $0\le r\le1$, $-r/A\le v\le r/B$. Length on those strips is $O(\delta)$, giving

$$
G(w)=\delta^4\int_0^1(1-r)(r/A+r/B)\,dr+O_{A,B}(\delta^5).
$$

Integration proves both formulas. With only the initial rows one can instead put $1-p=\delta r$, $1-q=\delta t$, obtaining length $\delta(1-Br-At)_++O(\delta^2)$ on $Br+At\le1$. This gives $1/(6ABw^3)+O(w^{-4})$, changing even the power.

For every fixed $k\ge1$ choose $w$ with $k<Bw^2/(1+w)<k+1$. Set $p=1-(k-1/2)t$, $\alpha=t$ and take small positive $t$. On a bounded neighbourhood of $w$ only finitely many terms matter. The positive phases tend to one before index $k$ and to zero thereafter. Negative phases tend to one. With $k$ removed the limiting available length is $1/(1+w)$, and reinstatement strictly reduces it. The strict change persists in an open set. Reflect to get the negative side. Thus each fixed row matters to the integral.

If both widths are multiplied by $\lambda>1$, define the analogous integral by the same maxima. As $\lambda\downarrow1$ the integrands increase pointwise to $G$ by local finiteness, so the coefficients converge by monotone convergence. This statement alone gives no uniform time error.

## References

1. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
2. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
3. [Nicolas Chevallier. The natural extension of the Gauss map and the Hermite best approximations](https://www.numdam.org/articles/10.5802/jtnb.1219/)
