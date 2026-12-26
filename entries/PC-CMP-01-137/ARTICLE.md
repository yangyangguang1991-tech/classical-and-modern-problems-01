# The transition to unit length

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-137 · First edition

## Abstract

The transition scale for two widths bounded away from zero is set by the cube of the length deficit times the logarithmic gap. We prove the limit and a joint error in a compact range of widths.

## Setting and related work

We use the mean value theorem of Siegel and the entry and return framework of Marklof. The required integration and sampling identities are derived here. For the background on successive minimal vectors see Chevallier.

## Contents

- [The random lattice model](#the-random-lattice-model)
- [Successive records and the row test](#successive-records-and-the-row-test)
- [From line constraints to a probability](#from-line-constraints-to-a-probability)
- [Unit length with two positive sides](#unit-length-with-two-positive-sides)
- [A concrete subunit range](#a-concrete-subunit-range)
- [Averaging the first crossing](#averaging-the-first-crossing)
- [Two competing contributions at length one](#two-competing-contributions-at-length-one)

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

## A concrete subunit range

Take $2/5\le A,B\le3/5$, $99/100\le L=A+B\le1$ and $\epsilon=1-L$. Then, with constants uniform in the indicated range,

$$
Q V(u)=Cu+O(1),\qquad LQ S(u)=Cu+O(\sqrt u),
$$

$$
C=\frac1{\zeta(2)}\int_0^\epsilon\frac{\epsilon-x}{1-x}
\left(\log\frac{A}{A-x}+\log\frac{B}{B-x}\right)\,dx .
$$

For fixed $L<1$ this gives a strictly positive coefficient and positive exponential moments are finite precisely for orders below one. At $L=1$ this formula alone leaves the constant term undetermined.

For $w>W\ge10^4$, $|X|\ge8$, $h\le1/2$ the row test forces a hit. Reflect as necessary. The upper margin at $t=1$ is $L^2-(1-A)^2+2h(L-1-A)\ge0.2101$ by minimizing at $L=0.99$, $h=1/2$ and testing both endpoints for $A$. The perturbation costs at most $16/W$ and $2\sqrt{hL}>2h$. In the last-sample case $d+H<4$, $wZ<Q$.

In a void take the first record above $W$ and the next. At least one has $|X|<8$ by the product sum bound. If the earliest such height exceeds $cQ$ for small fixed $c\le10^{-5}$, the first height exceeds $cQ/2$. This follows from $h_j>1/2$ and $w_j/w_{j+1}>h_j$ if the second was needed. Take the record preceding the first. We have covered the void by two possible rectangles with $D_0=2$,

$$
0<w\le W,\quad |X|\le D_0/c,\qquad\text{or}\qquad
W<w\le cQ,\quad |X|\le8.
$$

The first costs $O_{W,c}(Q^{-1})$. The second contains at most one primitive direction since $16c<1$. The calculation below applies since $m=\min(A,B)>2\epsilon$ and $AB>\epsilon(1+\epsilon)$.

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

## Two competing contributions at length one

For $A,B$ bounded away from zero, put $A_*=A/L$, $B_*=B/L$. Denote by $K_*=K(A_*,B_*)$ the unit coefficient, using the integral of $G$ for those normalized endpoints. In the preceding subunit range, including $L=1$, as $\epsilon\to0$ and $u\to\infty$, set $d=\max(\epsilon^{1/3},Q^{-1/5})$. Then

$$
QV(u)=K_*+Cu+O(d),\qquad
LQS(u)=K_*+Cu+O(\sqrt{(1+Cu)d}).
$$

### Separating directions

Use $W=1/d$, $c=d$, $T=D_0/c$ for the two covering rectangles. For all sufficiently small $d$ the bounds above hold. Retain the large rectangle only up to $cQ/(4D_0)$. The two retained parts together contain at most one primitive vector. Indeed the cross determinant has magnitude at most $1/4+8W/Q<1$, and the small rectangle has bound $2TW/Q<1$. Restoring the removed part costs $O(C+1/W+c)$ in $QV$ by integration of the estimate for $J_Q$. The full large part contributes $C\log(cQ/W)+O(1/W+c)=Cu+O(d)$ since $C=O(\epsilon^3)$ by the defining integral.

In the small rectangle delete strips of width $4(\epsilon+T(1+W)/Q)$ at $\beta=0,1$ and $X=\beta,\beta-1$. The cost in parameter volume is $O(TW(\epsilon+T(1+W)/Q))$. Outside, if $X$ is beyond the two thresholds the straddling absolute marks sum to less than $L$ and both heights are admissible. Inside, each absolute mark has upper endpoint above one and its minimum at an end. Removing drift from the low test costs at most $T(1+W)/Q$ per threshold.

Normalize the widths. At bounded heights the cost is $O(\epsilon)$ per unit height and $X$, since $1/z_j\le w$. At larger heights the unnormalized zero-drift interval contains the normalized one. On the larger feasible set the two first rows and $1/z\ge2-z$ imply $1-p,1-q=O(\epsilon+1/w)$. Hence the $\beta,p,\alpha$ volume change is $O(\epsilon w(\epsilon+1/w)^2)=O(\epsilon)$ since $W\epsilon\le1$. Summing the errors gives

$$
O(TW\epsilon+T^2W(1+W)/Q)=O(d).
$$

The resulting integral is exactly the unit coefficient truncated at $W$. Its tail is $O(W^{-3})$ by the two-sided phase estimate, uniform for normalized widths bounded away from zero. This bound and fixed-height continuity also prove continuity of $K_*$.

### Critical scale

Expanding the logarithms gives

$$
C=\epsilon^3/(6\zeta(2)A_*B_*)+O(\epsilon^4).
$$

Keeping the current widths fixed when differencing, use step $h=\sqrt{d/(1+Cu)}$. The scaled difference quotients have error $O(h(1+Cu)+C+d/h)$, giving the stated return error. If $A\to A_0>0$, $B\to B_0>0$ and $\epsilon^3u\to\lambda<\infty$, both scaled quantities converge to

$$
K(A_0,B_0)+\lambda/(6\zeta(2)A_0B_0).
$$

When $\epsilon^3u\to\infty$ both are equivalent to $Cu$.

## References

1. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
2. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
3. [Nicolas Chevallier. The natural extension of the Gauss map and the Hermite best approximations](https://www.numdam.org/articles/10.5802/jtnb.1219/)
