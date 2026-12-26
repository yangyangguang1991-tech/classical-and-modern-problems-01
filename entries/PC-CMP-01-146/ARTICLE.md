# Return-time sampling in the cancellation limit

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-146 · First edition

## Abstract

Sampling at a hit and sampling at a random time give the same refined limit without an extra small-error hypothesis. At cancellation two paths with the same limiting ratios exhibit opposite signs for both sampling rules.

## Setting and related work

We use the mean value theorem of Siegel and the entry and return framework of Marklof. The required integration and sampling identities are derived here. For the background on successive minimal vectors see Chevallier.

## Contents

- [The random lattice model](#the-random-lattice-model)
- [Successive records and the row test](#successive-records-and-the-row-test)
- [From line constraints to a probability](#from-line-constraints-to-a-probability)
- [Unit length with two positive sides](#unit-length-with-two-positive-sides)
- [Uniform covering as one side vanishes](#uniform-covering-as-one-side-vanishes)
- [Uniform error at unit length](#uniform-error-at-unit-length)
- [A unit interval with an endpoint at zero](#a-unit-interval-with-an-endpoint-at-zero)
- [Logarithmic loss in the one-sided integral](#logarithmic-loss-in-the-one-sided-integral)
- [The loss as the short width vanishes](#the-loss-as-the-short-width-vanishes)
- [A series and rational enclosure for the endpoint constant](#a-series-and-rational-enclosure-for-the-endpoint-constant)
- [Alternating directional thresholds](#alternating-directional-thresholds)
- [Averaging the first crossing](#averaging-the-first-crossing)
- [Jointly shrinking the short side and the deficit](#jointly-shrinking-the-short-side-and-the-deficit)
- [Heights above the reciprocal short width](#heights-above-the-reciprocal-short-width)
- [Two scales for the joint limit](#two-scales-for-the-joint-limit)
- [The return law at the cancellation scale](#the-return-law-at-the-cancellation-scale)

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

## Uniform error at unit length

For $0\le A\le1$ and $B=1-A$ we have, uniformly,

$$
QV(u)=K_A+O((1+u)^2/Q),\qquad
QS(u)=K_A+O((1+u)/\sqrt Q).
$$

By reflection and the two-sided bound with both widths at least $1/100$, take $0\le A\le1/100$. In the large part of the covering range put $H=Xw/Q$, $t_0=1+\delta$ and choose the first row $d>Ht_0-A/t_0$. Renumber it zero, which translates the initial phase. The first two samples are below $Q$. If $H\ge0$, concavity gives $f(z_0)>-A$. If $H<0$ and $d>0$, the first mark is positive. If $H<0$ and $d\le0$, convexity gives at least one of the two samples bracketing $t_0$ above $-A$, while both are below $B$ by $|H|(t_0+1)^2<B$. Thus in a void the first mark is at least $B$, and likewise for the first marks on all subsequent rows. Consequently

$$
B/t_0+Ht_0\le d\le1+Ht_0-A/t_0,\qquad x=1-p_0\le2\delta .
$$

Indeed $B/z+Hz$ decreases on $(0,t_0]$ and the upper envelope $z(1+Ht_0-A/t_0-Hz)$ has derivative above $1/2$ there with final value $B+\delta$. The possible $d$ interval has length at most $\delta$, and $0<d<2$.

### Two slope ranges

When $A\le32(\delta+|H|)$, set $t=1-\alpha$, $q=\lceil(1-x)/t\rceil$. For $2\le q\le w$, row $q-1$ gives $B\le(1+\delta-x-(q-1)t)(q+2|H|)$, hence

$$
(1-2\delta)/q\le t\le
1/q+\delta/(q-1)+A/(q(q-1))+2|H|/(q^2(q-1)).
$$

Including the end cases yields total length $O(\delta\log w+|H|)$.

For $A>32(\delta+|H|)$ use the original indices since neither first mark can escape across the opposite edge. Here $d=\beta$ since the selected interval has upper end below one. The initial inequalities give $x=1-p\le2\delta$ and $y=1-p_{-1}\le\delta/(A+H)<1/31$. If $a'=p-p_{-1}\le0$, then $|a'|\le x$. Otherwise at $j=\lfloor x/a'\rfloor+1$,

$$
B\le(j+2)(\delta+p_j)\le(j+2)\delta+x+3a'.
$$

As $a'\le y$, this forces $j\delta>4/5$ and $a'=O(\delta^2)$. This range therefore adds only slopes within $O(\delta)$ of an integer.

For $|H|\le H_*\le1/32$ we now have a common slope set of length $O(\delta\log w+H_*)$, with either $p$ or $p_1$ in $[1-2\delta,1]$. The combined projected area is $O(\delta(\delta\log w+H_*))$. At fixed $X$ the interval for $d$ gives volume $O(\delta^2(\delta\log w+|H|))$. Both statements hold for the zero-drift first-height model by the same inequalities.

### Integration

Above $R=\sqrt Q$ integrate the volume bound with multiplicity to $10^{-3}Q$ over bounded $X$. This costs $O_T((\log Q)/Q)$ before normalization by integrating $w^{-3}\log w+1/(Qw)$. Extending the model integral costs the same order. Below $R$ use uniqueness and the row comparison. Up to $W$ it costs $O_T((1+W)^2/Q)$. On $W<w\le R$ take $H_*=Tw/Q\le T/w$ for sufficiently large $Q$. The projected area of the two events together is $O_T(w^{-2}\log w)$ independently of $X,\beta$. Intersect the boundary strips and the changes in threshold with this projection. The error is bounded by a constant times $Q^{-1}\int_W^R w^{-1}\log w\,dw$. This proves the void formula after normalization. Difference quotients of step $(1+u)Q^{-1/2}$ prove the return estimate.

## A unit interval with an endpoint at zero

Take $(a,b)=(0,1)$, reflecting if necessary. Put $G_0(w)=\mathbb E(1-\max_{j\ge0}\{1/(w^{-1}+p_j)-j\})_+$ and $K_0=\zeta(2)^{-1}\int_0^\infty G_0(w)\,dw$. Then $0<K_0<\infty$ and

$$
V(u)=K_0/Q+O(Q^{-4/3}),\qquad S(u)=K_0/Q+O(Q^{-7/6}).
$$

### Changing the primitive direction

Fix $W=10^4$ and consider $v=(x,w)$ with $w>W$, $h=|x|w$. Write $d_v(P)=xy-w\xi$ for $P=(\xi,y)$. Ignore the null boundary cases. If $x\le-8/Q$ and $h\le2/5$ the reflected row test forces a hit. For the reflected widths $A=1,B=0$ the upper margin at $t=1$ is $1-2h\ge1/5$, exceeding the perturbation $16/w$. For $d>0$, $H\ge2\sqrt h>2h$ and $wZ<8/|x|$.

Now take $x\ge8/Q$, $h\le3/5$. A void requires $h\le\beta\le h+x$. Indeed if $\beta>h+x$ the last point just below the real zero $\beta/x$ in that row has height above one and mark strictly between zero and $\beta$. In row $1+\beta$ take the last point $P_1$ below the zero, distance $\lambda w$ from it. Its height lies between $(1-h)/x>1$ and $2/x<Q$. Thus

$$
1\le\lambda(1+\beta-h\lambda),\qquad
\beta-h\ge(1-\lambda)(1/\lambda-h)\ge(1-\lambda)(1-h).
$$

Put $b'=(\beta-h)/x\in[0,1]$. Just below the zero $w+b'$ in row $\beta$, the last point $P_0$ has height $b'\le y_0\le1$ or it would be a hit. Put $a'=(y_0-b')/w$, $\theta=1-\lambda-a'$. Then

$$
v'=P_1-P_0=(x',w')=(\theta x,1/x+\theta w),\qquad \det(v,v')=1.
$$

Since $a'\le1/w$ and $1-\lambda\le3/(2w)$, we have $|\theta|\le2/w$, $w<w'<2/x$ and $|x'|w'<3/w$. A large negative $x'\le-8/Q$ is excluded above. If $x'\ge8/Q$ then $\theta>0$ and the new row residue must lie in $[x'w',x'w'+x']$. But

$$
d_{v'}(P_0)=(w'/w)\beta-y_0/w=1+\theta\beta-a'.
$$

For $\theta\beta-a'\ge0$ its residue is strictly below $\theta\le x'w'$. Otherwise the residue is at least $1-1/w$, too large. Hence $|x'|<8/Q$. This uses a single basis change without assuming the new vector is a record.

### Covering directions

Set $\eta=10^{-3}$, $\rho=10^{-6}$ and $T=4/\rho$. Let $j$ be the first record above $W$. Use $k=j$ if it satisfies the appropriate product bound $2/5$ or $3/5$ according to sign. Otherwise use $k=j+1$ by alternation and the product sum bound, and $w_j>(2/5)w_{j+1}$. If $w_k>\rho Q$ the preceding record $j-1$ has $w\le W$ and $|X|\le T$. Otherwise use $k$ directly when $|x_k|<8/Q$. In the remaining positive case use $v'$ if $w'\le\eta Q$, and if not use $k$ since $x_k<2/(\eta Q)$. In all cases there is an upward primitive vector with $|X|\le T$ and

$$
0<w\le W\quad\text{or}\quad W<w\le\eta Q,\quad |H|=|X|w/Q\le1/32
$$

where the product restriction applies to the second range. Here $8\eta$ and $2\rho/\eta$ are both below $1/32$.

### The lowest available row

For the second range let $\delta=1/w$, $t=1+\delta$. Choose the first row $d>Ht$. If $d\le0$ then $H<0$ and the sample following the first has $t<z\le t+1$ with positive mark at most $|H|(t+1)^2<1$. Thus $d>0$. The first sample is positive, so

$$
1\le z(d-Hz)\le z(1+Ht-Hz),\qquad
1/t+Ht\le d\le1+Ht,\qquad t-z\le2/w.
$$

Indeed the upper envelope has derivative above $1/2$ and $1/z+Hz$ decreases on the range. The possible residue length is at most $1/w$, and conditional on that residue and shear the selected phase remains uniform. Hence the phase volume is at most $2/w^2$. For the model the first row alone gives

$$
G_0(w)\le 1/w-\log(1+1/w)\quad(w\ge1).
$$

Also $G_0(w)\ge1-w$ at small $w$. Each positive-side row is necessary for the integral. To see this for $k\ge1$ choose $k<w^2/(1+w)<k+1$, $p=1-(k-1/2)t'$, $\alpha=t'$ with $t'>0$ small. Before $k$ phases tend to one and starting at $k$ to zero among finitely many relevant rows. Omitting $k$ leaves limiting maximum $w/(1+w)<1$ and including it strictly reduces the length on an open set.

Use $R=Q^{1/3}$. Above $R$ count with multiplicity for the upper bound, costing $O(1/(QR))$ for both void and model. Below $R$ use uniqueness and the row comparison with integrated error $O_T(R^2/Q^2)$. These imply the first estimate. Difference quotients with step $Q^{-1/6}$ give the second.

## Logarithmic loss in the one-sided integral

With $K_{0,R}$ the integral truncated at $R$,

$$
G_0(w)=\frac{\log w}{3w^3}+O(w^{-3}),\qquad
K_0-K_{0,R}=\frac{\log R}{6\zeta(2)R^2}+O(R^{-2}).
$$

To see this put $\delta=1/w$, $p=1-x$, $t=1-\alpha$, $\beta=1-h$. All row constraints reduce to

$$
\delta+1-\{x+jt\}\ge1/(j+1-h),\qquad j\ge0.
$$

Here braces denote fractional part. At $j=0$ we need $0\le x\le\delta$, $0\le h\le c/(1+c)$ with $c=\delta-x$. The length $P(x,h)$ of allowable $t$ is $c\log w+O(\delta)$ uniformly.

### Upper bound from a second crossing

Take $q=\lceil(1-x)/t\rceil$. The cases $q=1$ and $q>w$ cost at most $x$ and $(1-x)/\lfloor w\rfloor$. For $2\le q\le w$ use row $q-1$ to obtain

$$
qt-1\ge-x,\qquad
t\le 1/q+c/(q-1)-h/(q(q-h)(q-1)).
$$

If $qt-1=-d<0$ then $d\le x$. At $j=bq$ with $b=\lfloor x/d\rfloor+1$ the phase is $bd-x\in(0,d]$. Hence $bq+1\ge1/(\delta+d)\ge w/2$. For $w\ge12$ and $q\le w/6$ this implies $x/d\ge b-1\ge w/(6q)$, giving $1/q-t\le6x/w$. For larger $q$ sum $x/q$ instead. The negative part contributes only $O(\delta)$, leaving at most $c/(q-1)$ for each nonnegative part.

### Complete sufficient intervals

Every $1/q\le t\le(1+c)/q$ with $2\le q\le\lfloor w\rfloor$ works, up to null endpoints. Indeed $x+(q-1)t\le1-1/q+\delta-c/q\le1$, so these first-crossing intervals have disjoint interiors. Through $q-1$ the left side of the row inequality is at least $(1+c)(1-j/q)$. Multiplication by $j+1-h$ gives a concave quadratic at least one at both ends. For $j\ge q-1$, reducing $j$ modulo $q$ in $j/q$ yields the lower bound $1/q+c-jc/q$. At $q-1$ it agrees with the preceding bound. At $J=w-1+h$ it equals $c+(wx+(1-h)c)/q\ge\delta$. Again use concavity after multiplication up to $J$. Beyond $J$ the term $\delta$ suffices.

Writing $H_j=\sum_{i=1}^j1/i$, $m=\lfloor w\rfloor$, $b=\lfloor w/6\rfloor$, these arguments give

$$
c(H_m-1)\le P(x,h)\le cH_{m-1}
+x(1+6b/w+H_m-H_b)+(1-x)/m.
$$

Integrating first in $h$ then in $x$ gives $\log w\int_0^\delta c^2/(1+c)\,dc+O(\delta^3)$. In particular for $w\ge12$,

$$
\frac{\delta^3(\log w-1)}{3(1+\delta)}
\le G_0(w)\le\delta^3((\log w)/3+3),
$$

using $m\ge11w/12$, $H_m-H_b\le\log12$ and $\int_0^\delta cx\,dx=\delta^3/6$. Integrating the tail proves the truncation formula.

## The loss as the short width vanishes

On $B=1-A$ define, with the braces denoting fractional part,

$$
M(X,T)=\int_0^1\prod_{1\le m<T}
1_{\{\{mr-X/T\}\ge 1/m-1/T\}}\,dr,\qquad
J=\int_0^1\int_X^\infty\frac{M(X,T)}{1+T-X}\,dT\,dX .
$$

These $X,T$ are local scaled variables. Then

$$
K_0-K_A\sim \frac{J}{2\zeta(2)}A\log(1/A)\quad(A\downarrow0).
$$

The coefficient is continuous at the endpoint with right difference quotient tending to negative infinity. For $T\le1$ we have $M=1$ and for $T>1$ the first condition gives $M\le1/T$. Thus $2\log2-1\le J\le2\log2$ and the integral beyond $D\ge1$ is at most $1/D$.

### Separating the two changes of width

Write $\delta=1/w$, $p=1-x$, $\alpha=1-t$, $\beta=1-h$, $z_j=\delta+p_j$. Add width $A$ on the negative side while keeping positive width one. Call the lost volume $F_A(w)$. Next shorten the positive width to $1-A$ and call the restored volume $R_A(w)$. Then $\zeta(2)(K_0-K_A)=\int_0^\infty(F_A-R_A)\,dw$.

The restoration integrates to $O(A)$. Indeed bounded heights cost $O(A)$ by the threshold Lipschitz constant $w$, and above $1/A$ the uniform zero-drift volume bound costs $O(A^2(1+\log(1/A)))$. For the remaining large $w\le1/A$ we have $A\le\delta$. The shortened positive first row gives $x,h\le2\delta$ and the slope set has length $O(\delta\log w)$ independently of them. For a changed first decision, at fixed $h$ the width in $x$ is at most $A/(1-h)$. For changed row $j\ge1$, at fixed $x,h$ its phase is uniform in $t$ and the affected width at most $A/(j+1-h)$. Summing through $w$ gives $O(A\delta^2\log w)$ in total per unit height, integrable as asserted.

For $w\le1/A$ only the first negative row can cause loss since $A/z_j\le1$. With $\mathcal P_w$ the positive tests $z_j(j+1-h)\ge1$ for all $j\ge0$,

$$
F_A(w)=\int_0^1\int_0^1\int_0^{A/z_{-1}}1_{\mathcal P_w}\,dh\,dt\,dx.
$$

Here $x,h\le\delta$. For $t<x$ the phase $p_{-1}=1+t-x$ gives cost $O(A\delta^2\log w)$ using the one-sided slope bound at $h=0$. For $t>x$, $p_{-1}=t-x$. The part through $4\delta$ costs $O(A\delta)$ by $1/z_{-1}\le1/\delta$. For $t>D\delta$, $4\le D<w$, each $2\le q=\lceil(1-x)/t\rceil\le1+w/D$ has width $O(\delta/q)$ by the first crossing estimate, while $1/z_{-1}\le1/t\le2q$. The case $q=1$ costs at most a constant times $A\delta^2$. Thus the part beyond $D\delta$ costs $O(A\delta/D)$ and the total is $O(A/w)$ for large $w\le1/A$.

### The shared phase limit

As $w\to\infty$ and $Aw^2\to0$ with $A>0$, we claim $wF_A(w)/A\to J$. On $x<t<D\delta$ put

$$
x=\delta X,\quad t=\delta T,\quad h=sA/(\delta(1+T-X)),\qquad 0<s<1.
$$

The rescaled volume element is $dX\,dT\,ds/(1+T-X)$ and $h=o(\delta)$. Row zero passes eventually at fixed $X<1$. Rows with $j+1-h\ge w$ pass automatically. In each interval between integer crossings of $x+jt$ the product $z_j(j+1-h)$ is concave in $j$. The first index after a crossing has phase at least $1-t$ and passes for $j\ge1$. Extend the last segment to the first automatic index if no crossing intervenes. Thus for fixed noninteger $T$ the only other checks eventually needed are immediately before crossings $1\le m<T$. Outside integer ties these occur at

$$
j_m=\lfloor(m-x)/t\rfloor,\qquad p_{j_m}=\delta T\{mw/T-X/T\}.
$$

The product there equals $(m/T)(1+T\{mw/T-X/T\})+O_D(\delta)$. All conditions therefore share the single phase $\{w/T\}$.

On $b'\le T\le D$ with $b'>0$ put $v=1/T$. The measures of $(v,\{wv\})$ with Lebesgue input tend weakly to product area, by partition into periods $1/w$. Include $X,s$ and weight $v^{-2}$. Boundaries at integer $T$, $T=X$, $X=1$, fractional-part jumps and threshold equalities form finitely many null surfaces. Off arbitrarily small neighbourhoods of them the tests stabilize uniformly. The part $0<T<b'$ has volume at most $b'$. Let $b'\downarrow0$ and $D\to\infty$ using both tail bounds. This proves the claim.

Finally put $l=\log(1/A)$. On $l\le w\le A^{-1/2}/l$ the claim holds uniformly by the sequential criterion. Its integral gives $(J+o(1))A(l/2-2\log l)$. Up to $l$ and from $A^{-1/2}/l$ to $A^{-1/2}l$ the cost is $O(A(1+\log l))$. Beyond this use $F_A\le G_0$ and the one-sided tail bound to obtain $O(A/l)$. This proves the equivalent. The same leading loss holds for $K_0-QV(u)$ and $K_0-QS(u)$ whenever $(1+u)Q^{-1/2}=o(A\log(1/A))$.

## A series and rational enclosure for the endpoint constant

With the preceding definition of $J$ one has

$$
J=2\log2-1+\tfrac12\zeta(2)-\sum_{n\ge1}c_n(\zeta(n+2)-1),\quad
c_n=\sum_{i=1}^n\frac{(-1)^{i-1}(i-1)!(n-i+1)!}{i(n+1)!}.
$$

The enclosures are

$$
1.073141081797<J<1.073141081798,\qquad
0.326195773868<J/(2\zeta(2))<0.326195773869.
$$

For $T>1$ the first condition permits $r=(X-s)/T\bmod1$ with $0<s\le1$ and $|dr|=ds/T$. Later conditions compare the representative of $m(X-s)-X$ modulo $T$ with $T/m-1$. For $s\ge X$ it is at least $T-m\ge T/m-1$ for $m<T$, ignoring null endpoints. For $s<X$ let $d=X-s$ and $k=\lceil X/d\rceil\ge2$. Before $k$ the same negative representative argument applies. From $k$ until $T$ the representative is $md-X$, increasing while the threshold decreases. Thus one test $T\le k(1+kd-X)$ suffices, automatic when $T\le k$. For $kd=X$ the fractional part is zero, consistently with this test.

The contribution through $T=1$ is $2\log2-1$. Keeping only the first condition above one gives $\int_1^\infty\log(1+1/T)\,dT/T=\zeta(2)/2$ by the alternating series. For the rejected part at fixed $k$ set $u=kd-X$ with $0\le u\le X/(k-1)$ and $|ds|=du/k$. Integrating over $T>k(1+u)$ gives

$$
I_k=\frac1k\int_0^1\int_0^{X/(k-1)}
\frac{\log(1+(1-X)/(k(1+u)))}{1-X}\,du\,dX
$$

with continuous value at $X=1$. Change order and use $v=(1-X)/(1+u)$. The range $0\le u\le(1-v)/(k-1+v)$ yields

$$
I_k=\int_0^1\frac{1-v}{k(k-1+v)}\frac{\log(1+v/k)}v\,dv
=\sum_{n\ge1}c_n k^{-n-2}.
$$

Expand the geometric factor and logarithm. The degree group uses the beta integral of $v^{i-1}(1-v)^{n-i+1}$. Even omitting $1/i$, its absolute sum at fixed $v$ is at most $1-v$ by binomial expansion. Thus $|c_n|\le1/2$, all interchanges are absolutely convergent and the error after $R$ groups is at most $2^{-R}$ by $\zeta(n+2)-1\le2^{-n-2}(1+2/(n+1))$.

The accompanying rational computation takes $R=52$ and the looser error $4\cdot2^{-R}$. It rounds finite sums in units of $10^{-27}$ and encloses the remaining tails by integrals. It uses $\zeta(2)=2\sum_{i\ge1}2^{-i}/i^2+\log^2 2$, obtained by differentiating the sum of the dilogarithms at $x,1-x$ plus $\log x\log(1-x)$ and comparing $x=1/2$ with the limit at zero. The logarithm uses the positive odd-power series at $1/3$. These bounds concern the coefficient itself, independently of any finite-width error.

## Alternating directional thresholds

Let $A,B>0$, $L=A+B\le1$, $\epsilon=1-L$, $m=\min(A,B)$ and

$$
T_D=\frac{(D-\epsilon)(1+L-D)}{2(D+\epsilon)},\quad
U=\min(T_A,T_B,11/20),\quad
V_*=\min(\max(T_A,T_B),11/20).
$$

Work on any compact subset of the following sufficient range, including its relative interior at $L=1$,

$$
m>2\epsilon,\qquad AB>\epsilon(1+\epsilon),\qquad
V_*>1/\sqrt5,\qquad 4U(U+V_*)>1 .
$$

We will prove

$$
Q V(u)=C u+O(1),\qquad L Q S(u)=C u+O(\sqrt u),
$$

$$
C=\frac1{\zeta(2)}\int_0^\epsilon
\frac{\epsilon-x}{1-x}
\left(\log\frac{A}{A-x}+\log\frac{B}{B-x}\right)\,dx .
$$

For $\epsilon>0$ this constant is positive. Symmetric intervals with $2/\sqrt5<L\le1$ qualify by substitution in $T_{L/2}$, increasing through $1/\sqrt5$ at the lower endpoint. Other examples are $(0.300,0.591)$, $(0.200,0.710)$ and $(0.020,0.971)$. No necessity claim is made.

### Bounded length of an exceptional string

Slightly decrease the two capped thresholds to $a_1\le b_1$ with $b_1>1/\sqrt5$ and $4a_1(a_1+b_1)>1$, preserving equality of thresholds when applicable. Assign them to record signs as inherited from $T_A$ for positive and $T_B$ for negative. There is a uniform $s$ such that every $s$ successive records include a product no larger than the assigned threshold.

Indeed from the alternating basis determinants we have $v_{i+1}=v_{i-1}+d_i v_i$ with $d_i$ a positive integer. With $r=w_{i-1}/w_i$, $t=|x_{i+1}|/|x_i|$,

$$
h=h_i=1/(d_i+r+t),\quad
h_{i-1}=r(1-rh),\qquad h_{i+1}=t(1-th).
$$

In a string exceeding the thresholds, an internal $d_i\ge2$ is impossible since

$$
h_{i-1}+h_{i+1}\le r+t-h(r+t)^2/2
=(1-d_i^2h^2)/(2h)\le(1-4h^2)/(2h).
$$

For a middle threshold $a_1$ the left side exceeds $2b_1$, contradicting $4a_1(a_1+b_1)>1$. Interchanging them also contradicts this bound. Thus all internal digits are one. Both ratios, from opposite ends, iterate $g(x)=1/(1+x)$, with fixed point $\rho=(\sqrt5-1)/2$ and $|(g^2)'|\le1/4$ on $[0,1]$. Choose $q$ so that $0<(1+2\rho-2\cdot4^{-q})^{-1}<b_1$. Among the middle two positions of $s=4q+4$ choose the larger threshold. Each ratio has undergone at least $2q$ iterations there, forcing $h_i<b_1$. Compactness makes the decrease and length uniform.

### The two direction rectangles

Take sufficiently large fixed $W$ and small $c>0$. If $w>W$, $|X|\ge8$ and the product is below or equal to its reduced threshold, reflect as necessary and apply the row test. The strict margin at $t=1$ is

$$
(L+h)^2-(1+h-A)^2-4hA=2(1+A-L)(T_A-h)>0.
$$

Changing $t$ costs $O(1/W)$. Here $L>4/5>h$, so $2\sqrt{hL}>2h$ and in the last-sample case $d+H<4$, $wZ<Q$. Hence in a void there must be a record with $|X|<8$ among the first $s$ above $W$. Use the earliest. If its height exceeds $cQ$, all preceding products starting from the first above $W$ exceed $a_1$, so $w_i/w_{i+1}>a_1$. The first height above $W$ then exceeds $a_1^s cQ$. Use its predecessor. Thus some upward primitive vector lies in

$$
0<w\le W,\quad |X|\le D_0/c,\qquad\text{or}\qquad
W<w\le cQ,\quad |X|\le8,\qquad D_0=a_1^{-s}.
$$

The first rectangle costs $O_{W,c}(Q^{-1})$ in probability. The second contains at most one primitive vector for $16c<1$. We next calculate its contribution.

## Averaging the first crossing

Work in the second rectangle and set $\delta=1/w$, $H=Xw/Q$, $\omega=\delta+|H|$, $z_j=\delta+p_j$, $q=p_{-1}$. The following estimates hold for sufficiently large $W$ and sufficiently small $c$, with constants independent of further changes of those cutoffs. Every first sample lies below $Q$ and cannot escape across the opposite edge of the mark interval. Hence the necessary and sufficient conditions on first samples are

$$
\beta\ge B/z_j-j+H z_j,\qquad
1-\beta\ge A/z_{-1-j}-j-Hz_{-1-j}\quad(j\ge0).
$$

We also use these with $H=0$. The first rows imply

$$
B-O(\omega)\le\beta\le B+\epsilon+O(\omega),\quad
p\ge B/(B+\epsilon)-O(\omega),\quad q\ge A/(A+\epsilon)-O(\omega).
$$

Consider $a'=p-q>0$, reversing the sides and the signs of $H,a'$ for the other half. Write $x=1-p$, $k=\lfloor x/a'\rfloor+1$. The phase $p_k=ka'-x$ belongs to $(0,a']$. Initial inequalities give $1\ge L/(\delta+p)+Ha'$ and therefore

$$
x+a'\le\epsilon/(A+\epsilon)+O(\omega),\qquad
x\le\epsilon+\delta+O(|H|a').
$$

Row $k$ gives $B\le(k+\beta-Hz_k)z_k\le k\delta+(1+\beta)(x+a')+O(\omega)$. Since

$$
B-(1+B+\epsilon)\epsilon/(A+\epsilon)
=(AB-\epsilon(1+\epsilon))/(A+\epsilon)>0,
$$

we have $k\delta$ bounded below and $a'=O(\delta)$. Put $a'=\delta v$. Then $x\le\epsilon+O(\delta)$ and $Bv\le x(1+v)+O(\delta)$ since $z_k\le\delta(1+v)$. Thus $v\le\epsilon/(B-\epsilon)+O(\delta)$ and $|a'|\ll\delta(\epsilon+\delta)$ for either sign. Choose a fixed $v_0<1$ strictly above both limiting bounds by $m>2\epsilon$. The common phase area is $O(\delta(\epsilon+\delta)^2)$ since $1-p,1-q=O(\epsilon+\delta)$.

### Sufficiency and high rows

Conversely take $0<v\le v_0$ and require the two initial rows. Then $p,q\ge L-O(\delta)$. Positive indices above $Bw$ and negative-side indices above $Aw$ automatically pass, since $\beta,1-\beta$ stay away from zero and $|H|$ is small. Up to $Aw$, the negative phases $q-ja'$ are at least $L-Av_0-O(\delta)>0$. Only boundedly many indices can matter there, and each fixed additional index changes the phase by $O(j\delta)$ while subtracting $j$ from the threshold. On the positive side at most one crossing occurs through $Bw$, and $B/z+Hz$ decreases between crossings. Thus only row $k$ needs an additional test, automatic if $k>Bw$.

Now $\max(\beta,1-\beta)+|H|<L$ by the initial bounds and $m>2\epsilon$. Away from $X$ within $16w/Q$ of $\beta,\beta-1$, emptiness further requires exactly $\beta-1<X<\beta$. Outside this interval the real zero of the nearest crossing row has both neighbours in range. Their absolute marks sum to at most $\max(\beta,1-\beta)+|H|$ by direct substitution, forcing a hit. Inside, each absolute mark is increasing or concave with upper endpoint value at least 16. The omitted strips cost $O(\delta(\epsilon+\delta)w/Q)$ in volume by the phase constraint.

### The residual phase is shared

Put $r=k-x/(\delta v)$, so $z_k=\delta(1+vr)$. The initial $\beta$ interval can be replaced by $[B/p,1-A/p]$ with symmetric difference $O(\delta+w/Q)$, interpreting reversed intervals as empty. We need only $p\ge3/4$. The extra test after multiplication by $v$ is

$$
x(1+vr)-Bv+\delta v(1+vr)(r+\beta-Hz_k)\ge0 .
$$

For fixed $v$ partition $x$ into intervals of length $\delta v$. On each full one $r$ traverses the unit interval uniformly in reverse. Freeze $x$ at the left endpoint, integrate in $r$, and restore $x$. The weight $(1-L/p)_+$ is Lipschitz here. A changed decision lies in $|x(1+vr)-Bv|\le O(\delta)$, of width $O(\delta)$ at fixed $v,r$. For the frozen decision the same bound applies after enlarging the strip by $O(\delta v)$. The last partial interval costs at most $\delta v$. Thus the averaging error before the phase Jacobian is $O(\delta)$ uniformly even at small $v$.

After integrating $X$ over length one, the $\beta$ weight is $(1-L/p)_+$. Now $0\le x\le\epsilon$, $0<v\le x/(B-rx)<v_0$. Integrating in $v,r$ produces $\log(B/(B-x))$. The opposite sign gives the other logarithm. With the Jacobian $\delta\,dp\,dv$, the volume $J_Q(w)$ in $X,p,\alpha,\beta$ at height $w$ therefore satisfies

$$
J_Q(w)=\frac{\zeta(2)C}w+O(w^{-2}+Q^{-1}),\qquad
0\le J_Q(w)\ll w^{-1}(\epsilon+1/w)^2.
$$

The second bound follows directly from the common phase area. Integrate the first from $W$ to $cQ$, include the possible contribution of the first rectangle and divide by $Q\zeta(2)$. This proves the void estimate. Monotone difference quotients with step $u^{-1/2}$ give the return estimate.

## Jointly shrinking the short side and the deficit

Fix $0<\gamma<1/2$ and let

$$
A\downarrow0,\qquad 0\le\epsilon\le\gamma A,\qquad
B=1-A-\epsilon,\quad L=1-\epsilon,\qquad Q=e^u\ge A^{-6}.
$$

The coefficient $K_A$ refers to the unit interval with widths $A,1-A$. All constants may depend on $\gamma$. We compute the small-height part of $QV(u)$ in a direction decomposition whose cutoffs now depend on $A$.

The directional thresholds have $\liminf T_A\ge(1-\gamma)/(1+\gamma)>1/3$ and $T_B\to1/2$. Use $a_1=0.32,b_1=0.48$ in the alternating-record argument. They satisfy both strict numerical conditions. Take its fixed $s$ and set

$$
W=C_0/A,\quad c=c_0 A,\quad D_0=a_1^{-s},\quad T=D_0/c,\quad c'=c/(4D_0)
$$

with $C_0$ sufficiently large and $c_0$ sufficiently small. The directional margin above $W$ is at least a constant times $A$ on both sides, while the perturbation is $O(A/C_0)$. The same covering proof now gives

$$
0<w\le W,\quad |X|\le T,\qquad\text{or}\qquad
W<w\le cQ,\quad |X|\le8 .
$$

Cut the second range provisionally at $c'Q$. The determinant of any pair in the retained union has magnitude at most $\max(2TW/Q,Tc'+8W/Q,16c')<1$. The primitive integral there has no multiplicity.

### Phase projection at small heights

Use $\delta=1/w$, $H=Xw/Q$, $z_j=\delta+p_j$ and $h_0=T(1+W)/Q=O(A^{-2}/Q)$. Thus $|H|(1+\delta)\le h_0$. At bounded heights use the full phase square. For sufficiently large $w\le W$ we have $A\le C_0\delta$ and $h_0=o(\delta)$. Use the first row above $H(1+\delta)-A/(1+\delta)$. The argument for vanishing short width still applies since $B=1-A-\epsilon$ tends to one. Its possible upper label is below one since $h_0=o(A)$, and its lower label is positive, so it is row $\beta$. The derivative bound on the mark envelope now gives $1-p=O(\delta+\epsilon)$ since the upper value at $1+\delta$ is $B+\delta+\epsilon$. The first mark gives $1-\beta=O(\delta+A+\epsilon)$.

Set $x=1-p$, $t=1-\alpha$, $q=\lceil(1-x)/t\rceil$. For $2\le q\le w$ the sample before the first wrap requires $B\le(1+\delta-x-(q-1)t)(q+2h_0)$, hence

$$
(1-O(\delta))/q\le t\le
1/q+\delta/(q-1)+(A+\epsilon)/(q(q-1))+2h_0/(q^2(q-1)).
$$

Including $q=1$ and $q>w$, the combined slope length is $O(\delta\log w)$. The common projected area, independent of $\beta,X$, is $O(\delta^2\log w)$, integrable at infinity. It includes both zero-drift models with positive width $B$ and $1-A$.

### Crossing a row zero

Exclude strips of width $4h_0$ at $\beta=0,1$ and $X=\beta,\beta-1$, with volume cost $O(TWh_0)=O(A^{-4}/Q)$. Inside $\beta-1<X<\beta$ the low samples suffice and removing $H$ changes each threshold by at most $h_0$, within the same cost.

Outside, use row $d=\beta$ for $X>\beta$ or $d=\beta-1$ for $X<\beta-1$. Write $D=|d|$, $h=|H|$. The zero has samples on both sides inside the observation range by the strips. The two absolute marks are

$$
\lambda(D-h\lambda),\quad(1-\lambda)(D+h(1-\lambda)),\qquad
\lambda=\{DQ/(w|X|)-z_j\}
$$

for $j=0,-1$ respectively. Both missing implies $D\ge1-\epsilon-h_0$ by their sum. The positive mark is at least $B$, giving $1-\lambda\le A+\epsilon$ in the first case and $\lambda\le A+\epsilon+h_0$ in the second.

For a circular arc $I$ of length $\ell$, substitution $t=R/v$ gives

$$
\int_0^T1_{\{\{R/v\}\in I\}}\,dv\le\ell T+2T^2/R .
$$

Indeed the first partial interval costs at most $T^2/R$, and on full intervals replacing the decreasing density $R/t^2$ by its left value costs at most that amount by telescoping. Use $R=DQ/w$, $D\ge1/2$ and $\ell=O(A)$ to obtain $O(1)$ allowed length in $|X|$ for fixed remaining variables. Multiply by the $\beta$ width $O(\epsilon+h_0)$ and the integrable phase projection. Thus exterior crossings cost $O(\epsilon+h_0)$.

### Restoring the positive width

In the interior the $X$ length is one. Call the integral up to $W$ with zero drift and actual widths, divided by $\zeta(2)$, $K^\circ$. It is independent of $u$ at fixed endpoints. Extend the positive width to $1-A$. Bounded heights cost $O(\epsilon)$. At larger heights put $h'=1-\beta=O(\delta)$. A changed row zero requires a band in $x$ of width at most $\epsilon/(1-h')$ at fixed $h'$. Use the common slope length above. A changed positive index $j\ge1$ requires $j\le w$ and costs at most $\epsilon/j$ in $\alpha$ at fixed $x,h'$ by phase uniformity. The combined change is $O(\epsilon\delta^2\log w)$ per height. The remaining unit tail beyond $W$ costs $O(A^2\log(1/A))$ by the uniform phase volume estimate. We have proved

$$
K^\circ=K_A+O_\gamma(\epsilon+A^2\log(1/A)).
$$

The small rectangle therefore contributes $K_A+O_\gamma(\epsilon+A^2\log(1/A)+A^{-4}/Q)$ to $QV(u)$. The height requirement used here gives $h_0=O(A^4)$ and $A^{-4}/Q\le A^2$.

## Heights above the reciprocal short width

In the second rectangle put $\eta=1/C_0+8c_0$, so $\omega=\delta+|H|\le\eta A$. Choose $\eta$ small in terms of $\gamma$ before taking $A$ small. The initial marks cannot escape on opposite sides since $|H|(1+\delta)^2<A$. With $q=p_{-1}$ and $a'=p-q$ the two rows give

$$
\begin{gathered}
B-O(\omega)\le\beta\le1-A+O(\omega),
\\
x=1-p\le(\gamma+O(\eta+A))A,\qquad
1-q\le\gamma/(1+\gamma)+O(\eta).
\end{gathered}
$$

Use $p\ge B/(1-A+O(\omega))-\delta$ and $q\ge A/(A+\epsilon+O(\omega))-\delta$ separately.

For $a'>0$, $k=\lfloor x/a'\rfloor+1$ gives $B\le k\delta+(1+\beta)(x+a')+O(\omega)$ as in the first crossing argument. Since $x+a'=1-q\le1/3+O(\eta)$ this forces $k\delta\ge0.30$ and $a'=O(A\delta)$. For $a'<0$ interchange the two sides, replacing $H,\beta$ by $-H,1-\beta$. With $x'=1-q$ and $k=\lfloor x'/|a'|\rfloor+1$ we have $x'+|a'|=x$ and

$$
A\le k\delta+(2-\beta)x+O(\omega),\quad
k\delta\ge(1-\gamma-O(\eta+A))A,\quad
\frac{|a'|}{\delta}\le\frac{\gamma+O(\eta+A)}{1-\gamma-O(\eta+A)} .
$$

Here $(k-1)|a'|\le x'$ and $\delta\le\eta A$. Hence both signs permit a uniform bound $|a'|\le v_0\delta$ for some $\gamma/(1-\gamma)<v_0<1$.

### Row reduction and integration

Orient so the increasing phase has width $D$ and the opposite phase width $D'=L-D$. Reuse $p,q,\beta,H,x$ in this orientation. Set $a'=\delta v$, $0<v\le v_0$. The first two rows now give $1-p,1-q=O(A)$ since $|p-q|\le\delta$. Each initial absolute row label exceeds $2|H|(1+\delta)$. Indices above $Dw,D'w$ respectively are automatic. On the decreasing side $q-ja'\ge1-O(A)-v_0>0$ through $D'w$. Large indices pass automatically and fixed additional indices pass by the $O(j\delta)$ phase change and the subtraction of $j$. The increasing side wraps at most once through $Dw$ and $D/z+Hz$ decreases up to $1+\delta$. Only $k=\lfloor x/a'\rfloor+1$ needs another test.

We have $\min(\beta,1-\beta)\ge A-O(\omega)$ and $\max(\beta,1-\beta)+|H|<L$. Outside strips of width $16w/Q$ at the two $X$ thresholds the high test therefore gives exactly $\beta-1<X<\beta$. The real zero on an exterior crossing row is more than a step from both ends since $w/Q\le c_0 A$ and the labels stay at least $A-O(\omega)$ from zero. In the interior the upper absolute marks exceed one. The joint widths in $p,\beta$ are each $O(A)$, the slope width $O(\delta)$. Hence $J_Q(w)\ll_\gamma A^2\delta$ and the strips cost $O_\gamma(A^2\delta w/Q)$.

The phase area element is $\delta\,dx\,dv$. Replacing the first $\beta$ interval by $[D/p,1-D'/p]$ changes volume by $O(A\delta(\delta+w/Q))$ because $x=O(A)$ and the thresholds move by $O(\delta+w/Q)$. The crossing test is

$$
x(1+vr)-Dv+\delta v(1+vr)(r+\beta-Hz_k)\ge0,\qquad
r=k-x/(\delta v).
$$

Freeze $x$ in cells of length $\delta v$, integrate the uniformly traversed $r$ and restore $x$. The weight $(1-L/(1-x))_+$ is Lipschitz and at most $\epsilon$. Its variation on an interval of total length $O(A)$ and the last partial cell cost $O(A\delta)$. The changed decisions lie in $|x(1+vr)-Dv|\le C_1\delta$ of width $O(\delta)$ at fixed $r,v$, costing $O(A\delta)$ again before the Jacobian. The main range is $x\le\epsilon$ and $0<v\le x/(D-rx)<v_0$. Integrating first in $v,r$ gives $\log(D/(D-x))$.

Adding orientations gives $J_Q(w)=\zeta(2)C/w+O_\gamma(A\delta(\delta+w/Q))$ with $C$ as in the directional theorem. Integrating the error to $c'Q$ costs $O(A/W+Ac')=O(A^2)$. The discarded range $(c'Q,cQ]$ costs $O(A^2)$ by the volume bound even when counted with multiplicity. Since $C=O_\gamma(A^2)$, replacing $\log(c'Q/W)$ by $u$ costs $O_\gamma(A^2\log(1/A))$. Thus

$$
QV(u)=K_A+Cu+O_\gamma(\epsilon+A^2\log(1/A)+A^{-4}/Q).
$$

## Two scales for the joint limit

Take $Q\ge2A^{-6}$ and put $E=\epsilon+A^2\log(1/A)+A^{-4}/Q$, $r=\epsilon/A$. The preceding void estimate gives

$$
LQS(u)=K_A+Cu+O_\gamma(\sqrt{(1+Cu)E}).
$$

Indeed hold the endpoints fixed and use monotonicity with step $h=\sqrt{E/(1+Cu)}$. The nearby observations meet the height condition. After scaling by $Q$, the main-term error is $O(C+h(1+Cu))$ and the remainder costs $O(E/h)$.

Define

$$
F_*(r)=\int_0^1(1-t)\log(1/(1-rt))\,dt
=\sum_{j\ge1}\frac{r^j}{j(j+1)(j+2)},\qquad
H_*(r)=\frac{F_*(r)}{r\zeta(2)}
$$

with $H_*(0)=1/(6\zeta(2))$. Substitute $x=\epsilon t$ in $C$. The other logarithm and the denominator correction cost $O_\gamma(\epsilon)$ inside the integral. Since $F_*(r)\ge r/6$,

$$
C=\epsilon^2(F_*(r)+O_\gamma(\epsilon))/\zeta(2)
=(\epsilon^3/A)H_*(r)(1+O_\gamma(A)).
$$

At zero deficit take $C=0$. If $r\to r_0$ and $u\epsilon^3/A\to\lambda<\infty$, then $QV$ and $LQS$ tend to $K_0+\lambda H_*(r_0)$. When $u\epsilon^3/A\to\infty$ both are equivalent to $Cu$. For $\epsilon=A/4$ the order-one increase occurs at $u$ of order $A^{-2}$, whereas for $\epsilon=A^2$ it occurs at $A^{-5}$.

For the finer scale set $c_*=J/(2\zeta(2))$ and assume $u\epsilon^3/(A^2\log(1/A))\to\tau<\infty$. Since $E=o(A\log(1/A))$,

$$
\frac{QV(u)-K_0}{A\log(1/A)}\longrightarrow -c_*+\tau H_*(r_0).
$$

Thus the approach is from below or above according to the strict sign of this limit. For $LQS$ the preceding difference bound immediately gives the same conclusion if $E=o(A^2\log^2(1/A))$. Removing that additional condition requires controlling the part independent of observation length before differencing.

## The return law at the cancellation scale

Keep the joint hypotheses. Then both sampling conventions give the refined limit without the additional small-error condition,

$$
\frac{LQS(u)-K_0}{A\log(1/A)},\qquad
\frac{QV(u)-K_0}{A\log(1/A)}
\ \longrightarrow\ -c_*+\tau H_*(r_0).
$$

Retain $K^\circ$, the zero-drift integral to $W$ at the actual widths. At fixed endpoints this does not change with $u$. In the small rectangle keep the strips of total error $O(A^{-4}/Q)$ and the same interior calculation. We sharpen the exterior estimate.

### Restricting exterior crossings

On the crossing side $D\ge1-\epsilon-h_0$. The nearest opposite row must miss at its first sample. Hence

$$
\begin{aligned}
X>\beta&:\quad 1-\beta\le\epsilon+h_0,\quad A\le(1+\delta)(\epsilon+2h_0),\\
X<\beta-1&:\quad \beta\le\epsilon+h_0,\quad B\le(1+\delta)(\epsilon+2h_0).
\end{aligned}
$$

Indeed the relevant opposite rows have labels $\beta-1$ and $\beta$ respectively and $|H|z_j\le h_0$. The positive case now has $w=O_\gamma(1)$ and the negative case $w=O_\gamma(A)$. For the latter, the reciprocal arc bound gives $O(AT+wT^2/Q)=O(1)$ in $|X|$, so the widths in $w,\beta$ give $O_\gamma(A^2)$.

For the positive case write $\lambda_0=\{\beta Q/(wX)-z_0\}$, $s=1-\lambda_0$, $e=1-B$. Necessarily $0\le s\le e$. For $X\ge4$ put $M=\lfloor X/2\rfloor$. The zeros of rows $\beta+j$ for $1\le j\le M$ are more than one step from the endpoints by $X-\beta-j\ge X/2-1$ and the bound on $h_0$. The preceding samples must have positive mark at least $B$. Thus

$$
\theta=\{Q/(wX)-\alpha\},\qquad
\{j\theta-s\}\ge B/(\beta+j)\ge(1-e)/(j+1).
$$

At fixed $w,X,p,\beta$, $s$ is fixed and $\theta$ uniform. These are constraints on a single rotation.

For $0\le s\le e<1/4$ the possible rotations are covered by $[0,s)$, the intervals

$$
[1-1/j-e/((j-1)j),\,1-1/j+s/j),\qquad 2\le j\le M,
$$

and $[1-1/(M+1)-e/(M(M+1)),1]$. Indeed if $\theta\ge s$ the first test gives $\theta\ge(1-e)/2$. Once the current left endpoint is reached, either $j\theta-s<j-1$ and we are in that interval, or subtracting $j-1$ in the test gives the next left endpoint. The sum of lengths is $O(1/M+e\log(2M))$.

On $Y\le X<2Y$ for dyadic $Y\ge4$, bound the $\alpha$ length first and then integrate the condition $s\le e$ in $X$ by the reciprocal arc estimate. Including $0<X<4$, the total is at most a constant times

$$
A\left(A+Q^{-1}+
\sum_{\substack{4\le Y\le T\\ Y\ {\rm dyadic}}}
(Y^{-1}+A\log(2Y))(AY+Y^2/Q)\right)
=O_\gamma(A^2\log(1/A)+A^{-4}/Q).
$$

The initial factor comes from the $\beta$ range. Use $\sum Y\log(2Y)=O(T\log T)$.

### Differencing with fixed widths

Put $E_0=A^2\log(1/A)+A^{-4}/Q$. Including the upper rectangle yields $QV=K^\circ+Cu+O_\gamma(E_0)$ already for $Q\ge A^{-6}$. For $Q\ge2A^{-6}$ take step $\sqrt{E_0/(1+Cu)}$ at fixed $W,A,B$. Hence

$$
LQS(u)=K^\circ+Cu+O_\gamma(\sqrt{(1+Cu)E_0}).
$$

On the refined scale $Cu=O(A\log(1/A))$ and the error is $O_\gamma(A\sqrt{\log(1/A)})$. Only now substitute $K^\circ-K_A=O_\gamma(A)$ to obtain the claim.

### No universal sign after cancellation

At exact cancellation in the limiting parameters both signs occur at the next scale. Fix $0<r_0\le\gamma$ and $\epsilon=r_0 A$. Put $l=\log(1/A)$ and choose either of the observation lengths

$$
u_\pm=\frac{K_0-K_A\pm A l^{3/4}}{C(A,B)} .
$$

Both are eventually positive of order $l/A$, so the height requirement holds. The coefficient equivalents give $\tau=c_*/H_*(r_0)$ for both choices. Yet $QV-K_0$ and $LQS-K_0$ at $u_\pm$ are each $\pm A l^{3/4}+O_\gamma(A\sqrt l)$ by the preceding estimates. Thus the limiting ratios alone cannot select a sign. This does not give a second term on a separately prescribed path.

## References

1. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
2. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
3. [Nicolas Chevallier. The natural extension of the Gauss map and the Hermite best approximations](https://www.numdam.org/articles/10.5802/jtnb.1219/)
