# The first exit at rescaled heights

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-144 · First edition

## Abstract

The first wrap on the side with increasing phase gives the uniform high contribution. Together with the bounded-height integral it gives the leading joint void estimate.

## Setting and related work

We use the mean value theorem of Siegel and the entry and return framework of Marklof. The required integration and sampling identities are derived here. For the background on successive minimal vectors see Chevallier.

## Contents

- [The random lattice model](#the-random-lattice-model)
- [Successive records and the row test](#successive-records-and-the-row-test)
- [From line constraints to a probability](#from-line-constraints-to-a-probability)
- [Unit length with two positive sides](#unit-length-with-two-positive-sides)
- [Uniform covering as one side vanishes](#uniform-covering-as-one-side-vanishes)
- [Uniform error at unit length](#uniform-error-at-unit-length)
- [Alternating directional thresholds](#alternating-directional-thresholds)
- [Averaging the first crossing](#averaging-the-first-crossing)
- [Jointly shrinking the short side and the deficit](#jointly-shrinking-the-short-side-and-the-deficit)
- [Heights above the reciprocal short width](#heights-above-the-reciprocal-short-width)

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

## References

1. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
2. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
3. [Nicolas Chevallier. The natural extension of the Gauss map and the Hermite best approximations](https://www.numdam.org/articles/10.5802/jtnb.1219/)
