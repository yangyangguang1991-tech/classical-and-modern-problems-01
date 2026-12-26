# Necessary lattice lines and the effect of an offset

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-129 · First edition

## Abstract

We give the least required row cutoff on each side, prove strict convexity in the offset when only the first rows matter and evaluate the endpoint coefficient in closed form for lengths at least two.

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

## Superunit intervals

Assume $L>1$, allowing either endpoint to be zero. With $r=1/(L-1)$,

$$
K=\frac1{\zeta(2)}\int_0^r G(w)\,dw,\qquad
V(u)=K/Q+O_{A,B}(Q^{-2}),\qquad
S(u)=K/(LQ)+O_{A,B}(Q^{-3/2}).
$$

The maxima need only indices through $\lceil r\max(A,B)\rceil$. In particular the positive exponential moments of the gap are finite exactly for orders below one.

### Forcing a bounded rectangle

Set $W=100(1+L)^2/(L-1)$, $C=4(1+L)$ and $\epsilon=\min(1/4,(L-1)/8)$. Suppose $w>W$. If $h\le\epsilon$ and $w<Q/2$, the first sample on the chosen row is a hit. Indeed for positive $d$ the upper bound $td\le t+ht^2-A<B$ follows from $1/w<(L-1)/100$ and $t<2$.

Also if $h\le1/2$ and $|x|\ge C/Q$ there must be a hit. Reflect as needed. Here $w\le Q/(2C)$. At $t=1$ the upper margin is at least

$$
(L+h)^2-(1+h-A)^2-4hA
\ge\min((L-1)(L+1+2h),2L-1-2h)\ge2(L-1)
$$

by concavity in $A$ and evaluation at the endpoints. Changing to $t=1+1/w$ costs at most $4(1+L)^2/w$. In the remaining positive-row case $H\ge2\sqrt{hL}>2h$ and $wZ=(d+H)/(2|x|)<C/|x|\le Q$. Apply the row test.

Let $m$ be the first record above $W$. In a void any record above $W$ with $|x|<C/Q$ has $w\ge\epsilon Q/C$ by the first test. If $|x_m|\ge C/Q$, the second gives $h_m>1/2$, forcing $|x_{m+1}|<C/Q$ and $w_m>w_{m+1}/2$ by the basis identity. Thus always $w_m\ge\epsilon Q/(2C)$. The preceding record satisfies $w\le W$, $|X|\le2C/\epsilon$. This rectangle contains at most one upward primitive vector for large $Q$, since the determinant of any two is bounded by $4CW/(\epsilon Q)$.

Use the row integral there. The two initial rows require $Lw/(1+w)\le1$, giving $w\le r<W$. Larger indices than the stated cap cannot improve a maximum. The integral error is $O(Q^{-2})$ including normalization. Taking difference quotients of step $Q^{-1/2}$ proves the return estimate. Finally

$$
1/(2L)\le\zeta(2)K\le1/(2(L-1))
$$

by integrating the bounds $(1-Lw)_+\le G(w)\le(1-(L-1)w)_+$ on $0<w<r$, using the initial rows for the upper bound and $D_++D_-\le Lw$ for the lower.

## Exactly which rows are necessary

The last necessary index on the side of width $c>0$ is

$$
m(c,L)=\max(0,\lceil c/(L(L-1))\rceil-1).
$$

The increase over the first term is at most $cw^2/(1+w)-j\le c/(L(L-1))-j$. Thus equality at the cutoff can be discarded. Conversely, for $1\le k<B/(L(L-1))$ choose $w<r$ with $k<Bw^2/(1+w)<k+1$, possible by strict increase and continuity. Put $p=1-(k-1/2)t$, $\alpha=t$ for small positive $t$. Among finitely many relevant indices, phases tend to one before $k$ and to zero from $k$ onwards on the positive side. The negative phases tend to one. Omitting index $k$ gives limiting maxima $Bw/(1+w)$ and $Aw/(1+w)$ and positive available length. Restoring it strictly increases the positive maximum and reduces the length. The strict inequalities persist on an open set away from phase jumps. Reflecting gives necessity on the other side. Thus using only the nearest rows is exact precisely when $\max(A,B)\le L(L-1)$.

For example $A=0$, $B=11/10$, $w=3$, $p=9/10$, $\alpha=11/100$, $\beta=19/20$, $X=0$ pass the first requirement $33/37$, but $p_1=1/100$ gives $330/103-1>1$. The sample at height $103/100$ has mark $1339/2000$. The last necessary positive index is nine.

### Translation at fixed length

For $L\ge2$ write $k_L(b)=K(L-b,b)$ on $0\le b\le L$, and $g_p(w)=w/(1+wp)$. Then $\zeta(2)k_L(b)$ is the integral to $r$ of the mean of $(1-bg_p-(L-b)g_q)_+$ over independent uniform $p,q$. It is symmetric under $b\mapsto L-b$ and strictly convex. For distinct widths and almost all $p\ne q$ the two expressions before taking positive parts decrease from one to negative values at $r$ and have distinct zeros. Between the zeros the convexity inequality is strict for any interior mixture. Integration proves the claim. Hence centring uniquely minimizes the coefficient and the two endpoints maximize it. The convexity argument also holds on any nondegenerate subinterval where only the nearest rows matter.

At the endpoint substitute $v=w/(1+wp)$ and integrate to $v=1/L$. This gives

$$
\zeta(2)k_L(L)=\int_0^{1/L}(1-Lv)\int_0^1(1-pv)^{-2}\,dp\,dv
=1+(L-1)\log(1-1/L).
$$

## References

1. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
2. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
3. [Nicolas Chevallier. The natural extension of the Gauss map and the Hermite best approximations](https://www.numdam.org/articles/10.5802/jtnb.1219/)
