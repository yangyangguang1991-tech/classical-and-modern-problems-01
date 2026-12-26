# Directions for a vanishing short side

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-139 · First edition

## Abstract

Two sign-dependent product bounds and one basis change cover every void, with constants uniform in the short width down to zero.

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

## Uniform covering as one side vanishes

For $A+B=1$ let $K_A$ be the integral of $G$ divided by $\zeta(2)$, with the side of width zero inactive. Reflection gives $K_A=K_{1-A}$. We obtain an absolute covering bound for $0\le A\le1/100$. Write $W=10^6$, $\delta=1/w$, $h=|x|w$ and take $w>W$, $|x|\ge8/Q$.

For negative $x$ and $h\le2/5$ the reflected margin $B(2-2h-B)\ge0.99/5$ forces a hit by the row test. For positive $x$, $h\le3/5$ and $A\ge100\delta$, the margin $A(2-2h-A)\ge79\delta$ exceeds the perturbation $16\delta$ and again forces a hit. The bounds $2\sqrt h>2h$ and $d+H<4$ apply in both cases.

### When the direct margin is small

Assume $x>0$, $h\le3/5$, $A<100\delta$ and a void. If $\beta>h+x$ the two points around the zero in row $\beta$ are in the observation range. For lower distance $\lambda w$ their absolute marks are

$$
P=\lambda(\beta-h\lambda),\qquad R=(1-\lambda)(\beta+h(1-\lambda)).
$$

Missing requires $P\ge B,R\ge A$. Thus $\lambda>1/2$ and $P+R=\beta+h(1-2\lambda)<1$, impossible. Hence $\beta\le h+x$. Repeat at $1+\beta$, where the two heights are admissible since $1+\beta-h\ge2/5>x$ and $1+\beta+h<3$. The positive mark and then the sum imply

$$
(1-\lambda)(1-h)\le x+A,\qquad
\beta\ge h-2h(1-\lambda).
$$

Indeed the positive mark is at most $1+x-(1-\lambda)(1-h)$. Consequently $1-\lambda\le252\delta$ and $h(1-504\delta)\le\beta\le h+x$.

Put $b'=(\beta-h)/x\in[-504,1]$. Write $P_1$ for the lower sample of the second pair and $P_0$ for the last sample below the zero $w+b'$ in row $\beta$. Its height $y_0$ lies in $[b',1]$, since otherwise its mark is positive and at most $\beta<B$. Set $a'=(y_0-b')/w$, $\theta=1-\lambda-a'$. Subtraction gives a second basis vector

$$
v'=P_1-P_0=(x',w')=(\theta x,1/x+\theta w),\quad \det(v,v')=1.
$$

Both $a'$ and $|\theta|$ are at most $505\delta$, so $w<w'<2/x$ and $|x'|w'\le506\delta$. A new $x'\le-8/Q$ is impossible. If $x'\ge8/Q$, the same requirements must hold for its residue. But for $P_0=(\xi_0,y_0)$,

$$
x'y_0-w'\xi_0=1+\theta\beta-a',\qquad h'=x'w'=\theta(1+h\theta).
$$

If $\theta\beta-a'\ge0$ its residue is at most $0.601\theta<h'(1-504/w')$. Otherwise it is at least $1-505\delta>h'+x'$. Thus $|x'|<8/Q$.

### The covering bound

Start with the first record above $W$. If the positive product bound $3/5$ or negative bound $2/5$ as appropriate fails, the next record meets its bound, and the first height exceeds $2/5$ of the next. If the selected height exceeds $10^{-6}Q$, go back to the record preceding the first, whose $|X|$ is then below $4\cdot10^6$ by determinants. Otherwise keep the selected vector if $|X|<8$, or use the changed basis vector just obtained. If its new height exceeds $10^{-3}Q$ keep the old vector since $x<2000/Q$.

It follows that every void outside null sets admits an upward primitive direction with $|X|\le T=4\cdot10^6$ and either $0<w\le W$ or $W<w\le10^{-3}Q$ with $|X|w/Q\le1/32$. The constants are independent of the short side.

## References

1. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
2. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
3. [Nicolas Chevallier. The natural extension of the Gauss map and the Hermite best approximations](https://www.numdam.org/articles/10.5802/jtnb.1219/)
