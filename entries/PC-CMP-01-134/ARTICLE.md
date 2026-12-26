# A remainder for one-sided long gaps

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-134 · First edition

## Abstract

The one-sided void error is at most a constant times the squared log height divided by squared height. We deduce a separate error for sampling at hits.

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

## A sharper observation-length error

For the same one-sided law,

$$
V(u)=K_0/Q+O((1+u)^2/Q^2),\qquad
S(u)=K_0/Q+O((1+u)/Q^{3/2}).
$$

These errors concern the limiting process. Use the covering directions above. When $w>W$ renumber the selected first row $d>H(1+\delta)$ as row zero. Conditional on the other parameters this translates the phase. Now $x=1-p_0\le2\delta$ in this numbering, and $1/(1+\delta)+H(1+\delta)\le d\le1+H(1+\delta)$. All first samples in rows $d+j$, $j\ge0$, have positive mark. With $t=1-\alpha$ and $q=\lceil(1-x)/t\rceil$, for $2\le q\le w$ row $q-1$ forces

$$
1\le(1+\delta-x-(q-1)t)(q+2|H|),\quad
\frac{1-2\delta}{q}\le t\le\frac1q+\frac{\delta}{q-1}
+\frac{2|H|}{q^2(q-1)} .
$$

The end cases cost $O(\delta)$. The union of slope intervals has length $O(\delta\log w+|H|)$. Multiplying by the widths in $d,x$ bounds the conditional phase volume by $O(w^{-3}\log w+|H|w^{-2})$.

Take $R=\sqrt Q$. Above $R$, integrating this bound with multiplicity to $\eta Q$ and $|X|\le T$ costs $O_T((\log Q)/Q)$ before normalization. Extending the model integral has the same cost. Below $R$ the direction is unique. Use the fixed-height estimate up to $W$.

On $W<w\le R$ replace $|H|$ in the slope intervals by $T/w$. Since the selected $d$ lies in $(0,2)$, either $p$ or $p+\alpha$ modulo one belongs to $[1-2\delta,1]$. The model satisfies this with $H=0$. Thus both events lie over a common phase set independent of $X,\beta$ of area $O_T((\log w)/w^2)$. Restricting the boundary strips and the threshold changes in the row comparison to that projection costs $O_T((\log w)/(Qw))$ per unit $w$. This estimates a symmetric difference, without needing equivalence inside deleted strips. Integrate to $R$ and multiply by $1/(Q\zeta(2))$ to obtain the first error. Difference quotients with step $(1+u)Q^{-1/2}$ give the other.

## References

1. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
2. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
3. [Nicolas Chevallier. The natural extension of the Gauss map and the Hermite best approximations](https://www.numdam.org/articles/10.5802/jtnb.1219/)
