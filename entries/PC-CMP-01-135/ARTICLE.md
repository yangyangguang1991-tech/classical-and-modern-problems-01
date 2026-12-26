# Directional thresholds below unit length

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-135 · First edition

## Abstract

Two alternating product thresholds extend the linear prefactor in the long-gap law to asymmetric intervals and to centred lengths greater than two divided by the square root of five. The thresholds are sufficient.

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

## References

1. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
2. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
3. [Nicolas Chevallier. The natural extension of the Gauss map and the Hermite best approximations](https://www.numdam.org/articles/10.5802/jtnb.1219/)
