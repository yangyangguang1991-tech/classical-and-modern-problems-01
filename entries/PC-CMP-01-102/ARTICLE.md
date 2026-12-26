# Independent potentials near criticality

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-102 · First edition

## Abstract

For bounded detuning near the critical coupling the two independent arms improve the leading coefficient precisely below a unique absolute detuning. Two rational endpoints enclose the transition within a width of four times ten to the power minus sixteen.

## Setting and related work

Arlinskii and Tsekanovskii and Longhi study boundary impurities. Liu treats rational carrier effects for embedded eigenvalues. The analysis concerns the attainable complex response of two controlled half-lines in the weak-potential limit.

## Contents

- [Reduction to two half-lines](#reduction-to-two-half-lines)
- [Fixed subcritical coupling](#fixed-subcritical-coupling)
- [Compactness and loss of dependence on the tail](#compactness-and-loss-of-dependence-on-the-tail)
- [Carriers away from the central scale](#carriers-away-from-the-central-scale)
- [The continuous control problem at the centre](#the-continuous-control-problem-at-the-centre)
- [Fixed detuning near the critical coupling](#fixed-detuning-near-the-critical-coupling)

## Reduction to two half-lines

Take a path of length $N\ge3$ with unit nearest-neighbour hopping and real diagonal entries in an interval of width $W=2w$. Join its ends by fixed real entries $a,b$ with $ab=-\gamma^2<0$. Let $Y_N$ be the maximum of $|\Im z|$ over the potential cube and the eigenvalues. Real translations preserve heights, so use $[-w,w]$. For a half-line starting at site zero write $J_v$ for the self-adjoint Jacobi operator with diagonal $v$ and unit hopping, and put

$$
m_v(z)=\langle e_0,(z-J_v)^{-1}e_0\rangle .
$$

Then $M(W,\gamma)=\lim_{N\to\infty}Y_N$ exists and is the greatest positive imaginary part of a solution of

$$
1+\gamma^2 m_L(z)m_R(z)=0
$$

over two independently chosen half-lines, with value zero if there is no such solution. Equivalently connect the two initial sites by the complex symmetric hopping $i\gamma$ in both directions. The endpoint equations after applying the two resolvents give exactly this determinant. The norm of the Hermitian imaginary part is $\gamma$, so $M\le\gamma$.

Indeed let $G=(z-J_N)^{-1}$ for the finite open path. The ratio of perturbed to open determinants is

$$
1-(a+b)G_{1N}-ab(G_{11}G_{NN}-G_{1N}^2).
$$

On a compact subset of the upper half-plane the functions $(z-x)^{-1}$ on the common real spectral interval admit uniform approximation by polynomials in $x$, uniformly over $z$ by a finite net. A polynomial of fixed degree sees only a bounded prefix at each end and has zero opposite-corner entry for large $N$. Along any sequence with coordinatewise convergence at both ends the ratios therefore converge locally uniformly to the half-line determinant. Row sums bound the spectral locations and the two potential sequences have compact product space. This gives the upper limit and attainment of a positive supremum. Conversely place increasingly long prefixes at both ends of each sufficiently long chain, with arbitrary admissible filler. The limiting determinant tends to one at imaginary infinity and has isolated zeros. Rouché's theorem on small circles gives approximation of each nonreal zero along all lengths. The real finite matrices have conjugate spectra, so only the upper half-plane is required.

For equal arms the symmetric and antisymmetric channels are $J_v\pm i\gamma P_0$ with $P_0=e_0e_0^*$. The free function is $r=(z-\sqrt{z^2-4})/2$, $|r|<1$, by the tail recurrence. For $W=0$ the only upper root occurs for $\gamma>1$ at $z_0=i\tau$, $\tau=\gamma-\gamma^{-1}$. This is the free model of Arlinskii and Tsekanovskii, Example 4.6, after scaling their hopping $1/2$ to one and taking their boundary parameter equal to $\gamma/2$.

## Fixed subcritical coupling

For fixed $0<\gamma<1$ the peak is bounded above and below by positive multiples of $w$ as $w\downarrow0$. Write $S$ for the unilateral shift, $J=S+S^*$ and $d=\pm i\gamma$. Since $S^*S=I$ and $SS^*=I-P_0$,

$$
(J+dP_0)(I-dS)=(I-dS)J.
$$

The similarity on the direct sum of the two free channels has condition number at most $(1+\gamma)/(1-\gamma)$. Any admissible pair of perturbations has norm at most $w$ before this similarity, yielding the upper bound by the self-adjoint resolvent estimate.

Use identical three-periodic arms for the lower bound. Write $A(x)=\left(\begin{smallmatrix}x&-1\\1&0\end{smallmatrix}\right)$ and take one-period transfer $A(s)A(t)A(s)$ with $s=e^{-\epsilon}+u$, $t=e^\epsilon+u$ and $\sinh\epsilon=w$. These arguments describe a complex energy displacement $u$ from a real reference energy with two potential values separated by $2w$. The upper-channel vector $(1,i\gamma)^{\mathsf T}$ is an eigenvector of the period product if

$$
(1-\gamma^2)(st-1)+i\gamma(2s-t-s^2t)=0 .
$$

The simple root at zero continues to

$$
u=\frac{-\gamma^2+i\gamma(1-\gamma^2)}{(1-\gamma^2)^2+\gamma^2}\epsilon+O_\gamma(\epsilon^2).
$$

With $\psi_0=1$ and period multiplier $\rho$, summing the imaginary parts of the three equations against $\overline{\psi_j}$ gives $\gamma(1-|\rho|^2)=\Im u\sum_{j=0}^2|\psi_j|^2$. Thus the solution decays, proving a positive linear lower bound. No optimality of this period is needed.

## Compactness and loss of dependence on the tail

Fix $0<\gamma<1$ and write the potentials as $wv_j$, $|v_j|\le1$. For any tail surface function $m$ the resolvent identity and the self-adjoint formula for the squared norm of a resolvent column give

$$
|m-r_z|\le\frac{w}{\Im z}\sqrt{(-\Im m)(-\Im r_z)},\qquad
r_z=(z-\sqrt{z^2-4})/2 .
$$

Put $\Im z=wy$. In considering positive limiting heights we can take $y\ge c>0$ and the similarity bound gives $y\le(1+\gamma)/(1-\gamma)$ at a root. The comparison bounds the ratio of the negative imaginary parts above and below. Real parts of roots are bounded since both resolvents are small far from the real spectra. If the real part approaches an edge or a point outside the free band, then $m-r_z\to0$ on both arms and the real limit $r$ would satisfy $r^2=-1/\gamma^2$. This is impossible. Thus on a subsequence carrying a positive limiting height the carrier stays in a compact interior band interval and every tail value lies in a common compact subset of the lower half-plane.

For two inputs $m,m'$ use the hyperbolic distance defined by

$$
\sinh(d(m,m')/2)=\frac{|m-m'|}{2\sqrt{(-\Im m)(-\Im m')}} .
$$

A common backward step $m_j=(z-wv_j-m_{j+1})^{-1}$ translates both inputs down by $wy$ before a real Möbius isometry. If $-\Im m,-\Im m'\le B$, the displayed quantity contracts by at least the factor expressed by the upper bound $B/(B+wy)$. Replacing the tail beyond $\lceil T/w\rceil$ sites by the free tail therefore changes the initial value by $O(e^{-c'T})$. Constants are uniform on compact carrier intervals and for $y$ bounded above and away from zero. The argument applies locally uniformly in complex scaled energy.

## Carriers away from the central scale

Write $E=\Re z=2\cos k$, $0<k<\pi$, $\sigma=\sin k$ and $r=e^{-ik}$. Use the disc variable $s=(m-r)/(m-\overline r)$. Expanding the exact Möbius recurrence at $z=E+iwy$ gives

$$
s_j=e^{-2ik}\left(s_{j+1}+\frac{w}{2\sigma}(y+i v_j)(1-s_{j+1})^2+O(w^2)\right).
$$

For $s_{j+1}=R e^{i\phi}$, $R\ge\varepsilon>0$, the backward change of modulus divided by $w/(2\sigma)$ is

$$
y[(1+R^2)\cos\phi-2R]+(1-R^2)v_j\sin\phi+O_\varepsilon(w).
$$

Group $B$ sites with $B\to\infty$ and $wB\to0$. The modulus and the error relative to free angular motion vary by $O_\varepsilon(wB)$ inside such a group. The mean cosine tends to zero, and independent choices of potential sign are bounded by the mean of $|\sin\phi|$.

* If $k\to k_0$ with $k_0/\pi$ irrational, uniform trigonometric approximation and geometric sums give limiting mean $A=2/\pi$, uniformly in the starting angle.
* For $k_0/\pi=l/q$ in lowest terms with $q\ge3$, also take $B|k-k_0|\to0$ and $B$ a multiple of $q$. With $b=q/\gcd(q,2)$ the upper bound is $A_q=1/(b\sin(\pi/(2b)))$. Indeed the angles reduce modulo $\pi$ to $b$ equally spaced points. Summing their sines on $[0,\pi]$ gives a maximum at the midpoint offset.
* For $k\to\pi/2$ with $|k-\pi/2|/w\to\infty$ choose $B|k-\pi/2|\to\infty$. The even and odd subsequences traverse arbitrarily many cycles with vanishing mesh, giving $A=2/\pi$. With no divergence assumption one can always use $A=1$.

Every endpoint limit satisfies $2yR\le A(1-R^2)$ with the appropriate bound. If the endpoint exceeded the positive equilibrium by a fixed margin, every backward group with that margin would decrease the modulus by at least $c_1wB$. Following the sites in the opposite direction would then force modulus above one. The within-group variation can first be made smaller than half the margin, so the estimate applies inductively.

The root condition pairs the endpoints by the isometric involution $I(m)=-1/(\gamma^2m)$. Its fixed point $m_*=-i/\gamma$ is the hyperbolic midpoint of $r,I(r)$. If both endpoints are in the same closed disc about $r$, that disc intersects its image, so its radius reaches the midpoint. The required disc modulus is

$$
\rho_\gamma(k)=\sqrt{\frac{1+\gamma^2-2\gamma\sin k}{1+\gamma^2+2\gamma\sin k}} .
$$

It follows at the limiting carrier that

$$
y\le A\,\frac{2\gamma\sin k_0}{\sqrt{(1-\gamma^2)^2+4\gamma^2\cos^2 k_0}}.
$$

At a noncentral rational angle, $\sin k_0\le\cos(\pi/(2b))$ by the minimum distance to the centre. Hence $A_q\sin k_0\le b^{-1}\cot(\pi/(2b))<2/\pi$. The common bound for every sequence with $|\Re z|/w\to\infty$ is therefore

$$
L_{\rm av}=\frac{4\gamma}{\pi(1-\gamma^2)},
$$

with strict inequality in the limiting bound for each fixed noncentral carrier.

### Attainment with a slowly moving carrier

Use $k_w=\pi/2+\sqrt w$, $E_w=2\cos k_w$ and $v_j=\operatorname{sgn}\sin(2(j+1)k_w)$ on both arms, choosing either sign at zeros. Put $z=E_w+w\xi$, $S_j=e^{-2ijk_w}s_j$ and $t_j=e^{2i(j+1)k_w}$. The rotated recurrence becomes

$$
S_j-S_{j+1}=\frac{iw(v_j-\xi)}{2\sin k_w}
(\overline t_j-2S_{j+1}+t_jS_{j+1}^2)+O(w^2).
$$

On a fixed slow interval of length $T$ the variation within a group is $O(wB)$. Even and odd subsequences give means zero for $t,v$ and means $-2i/\pi,2i/\pi$ for $v\overline t,vt$. Per cycle the rectangular quadrature error is bounded by the variation times the angular step, and the incomplete fraction is $O(1/(B\sqrt w))$. Choosing $B\sqrt w\to\infty$, $wB\to0$, summing the errors and applying Grönwall's inequality on fixed intervals gives the backward flow

$$
\dot S=(1-S^2)/\pi+i\xi S .
$$

The free terminal value tends to zero. For $\xi=iy$ the real flow from zero tends to the positive equilibrium $yR=(1-R^2)/\pi$. Tail truncation permits the limit $T\to\infty$ locally uniformly in the upper half-plane. At $R=(1-\gamma)/(1+\gamma)$ the endpoint is $m_*$ and $y=L_{\rm av}$. The equilibrium varies strictly on this axis, so the zero of the limiting holomorphic function is isolated. Rouché's theorem gives genuine lattice roots for all sufficiently small $w$. Their detunings diverge after division by $w$.

More generally at fixed irrational $k/\pi$ take $\alpha=\arg((m_*-r)/(m_*-\overline r))$ and add $\alpha$ to the sign potential phase. Averages of the piecewise continuous phase functions are uniform in the starting point by continuous majorants and minorants. The flow is now

$$
\dot S=\left((e^{i\alpha}-e^{-i\alpha}S^2)/\pi+i\xi S\right)/\sin k.
$$

Its equilibrium at $\xi=iy$ is $e^{i\alpha}R$. Taking $R=\rho_\gamma(k)$ and repeating the root argument realizes the carrier bound with $A=2/\pi$.

## The continuous control problem at the centre

At $z=w\xi$ use $k=\pi/2$ in the rotated recurrence and slow distance $t=wj$ increasing outwards. In an adjacent pair put $a=(v_{2j}+v_{2j+1})/2$ and $b=(-v_{2j}+v_{2j+1})/2$. The range is exactly $|a|+|b|\le1$. The alternating factors $t_j=-1,1$ give the limiting equation on each arm

$$
-S'(t)=i(\xi-a(t))S(t)+\frac{ib(t)}2(1+S(t)^2).
$$

Here the letters $a,b$ denote real controls, independent of the original corner entries. Solve backwards from $S(T)=0$ and then take $T\to\infty$. The free lattice tail is $O(w)$ in the disc coordinate. On every finite interval the paired controls have weak-star convergent subsequences and the interpolated rotating responses are uniformly Lipschitz. The controls enter linearly in the integral equation, so uniform convergence of the responses suffices to pass to the limit. The control constraint is preserved by convexity. Conversely average any admissible measurable pair on cells of length $2w$ and use potentials $w(a-b),w(a+b)$. The averages converge in local $L^1$ and uniqueness follows from the local Lipschitz bound in $S$. The disc bound follows by approximation. Holomorphic boundedness yields local uniform convergence for $\Im\xi>0$ by the normal family theorem. The exponential truncation estimate passes to this limit, giving a well-defined half-line response independent of remote terminal data obtained from admissible controls.

At the endpoint $m=-i(1+S)/(1-S)$ and the root equation is

$$
D_\gamma(\xi)=(1-S_L)(1-S_R)-\gamma^2(1+S_L)(1+S_R)=0 .
$$

In backward time the radial derivative is at most $-y|S|+(1-|S|^2)/2$ for $y=\Im\xi>0$. Thus $|S|\le\sqrt{1+y^2}-y$. As $y\to\infty$ the determinant tends to $1-\gamma^2\ne0$. Its zeros are isolated. Every bounded scaled lattice root with a positive limiting height therefore gives a root for limiting controls, and every continuous root is approximated by lattice roots by local uniform convergence and Rouché's theorem.

### A countable formula

On each arm choose finitely many rational lengths $\ell_j>0$ and admissible rational controls $a_j,b_j$, ordered from the endpoint outwards. Put

$$
G_j=\begin{pmatrix}i(\xi-a_j)/2&i b_j/2\\-i b_j/2&-i(\xi-a_j)/2\end{pmatrix},
\qquad P=e^{\ell_1G_1}\cdots e^{\ell_mG_m}.
$$

Then $S(0,\xi)=P_{12}/P_{22}$ by projective action on $(0,1)^{\mathsf T}$. The empty word gives zero. The disc bound prevents a zero denominator. Denote by $\Lambda$ the supremum of $\Im\xi$ over the upper zeros for all such pairs of words. Rational step functions are dense on finite intervals in the admissible controls in $L^1$. Truncation, continuous dependence and persistence of zeros show that this is also the supremum over measurable controls, without requiring attainment by a finite word.

The two constructions and the subsequence bounds give

$$
L(\gamma)=\lim_{w\downarrow0}\frac{M(2w,\gamma)}w
=\max(L_{\rm av},\Lambda).
$$

In fact $\Lambda\ge L_{\rm av}$. Take $\xi=U+\zeta$, $a=0$, $b(t)=-\operatorname{sgn}\sin(Ut)$ and $Z=e^{iUt}S$. Then

$$
-Z'=i\zeta Z+ib(t)(e^{iUt}+e^{-iUt}Z^2)/2.
$$

Averaging the bounded fast factors on each complete period gives the earlier flow $(1-Z^2)/\pi+i\zeta Z$ in backward time as $U\to\infty$. The slow derivative is uniformly bounded on fixed compact parameter sets. Tail constants are independent of fixed real $U$ because in passing from the lattice one can take $w|U|$ small and keep the carrier in the same compact interval. Thus zero persistence gives the inequality and $L=\Lambda$.

If continuous roots have unbounded real detuning tending to infinity in modulus, approximate each by a lattice root within $o(w)$, choosing $w$ small enough that $w|\xi|\to0$. The nonresonant bound gives upper limiting height at most $L_{\rm av}$. Any strict excess of $L$ over $L_{\rm av}$ would then be attained at finite detuning by weak-star compactness and uniform truncation. This implication alone gives the strict estimate $L<2\gamma/(1-\gamma^2)$. Equality with the latter bound would require attainment at a finite detuning where the hyperbolic discs are tangent and both endpoints equal $m_*$. Thus $S(0)$ would be positive real and on the maximal radius. For $S=Re^{i\phi}$ the actual backward derivative is

$$
\dot R=-yR+b(1-R^2)\sin\phi/2.
$$

Near this endpoint continuity would make it bounded above by a negative constant. Moving a short distance outwards would violate the universal radius bound.

### An explicit central response

Take $(a,b)=(1,0)$ for length $\pi/2$, then $(0,1)$ forever. At $\xi=iy$ the tail equilibrium is $i(\sqrt{1+y^2}-y)$. Thus $S(0)=\exp(-\pi y/2-\operatorname{arsinh}y)$ and the equal-arm condition gives the unique positive solution

$$
\pi y/2+\operatorname{arsinh}y=\log((1+\gamma)/(1-\gamma)).
$$

## Fixed detuning near the critical coupling

Consider the continuous weak-potential model just derived, then take $\gamma\uparrow1$. Write $\kappa=-\log\gamma$, $v=|u|$, where $\xi=u+iy$. Let $Y(u,\gamma)$ and $Y_{\rm eq}(u,\gamma)$ be the greatest possible heights for independent and identical arms respectively, with zero when there is no upper root. The logarithmic variable $h=2\operatorname{artanh}S$ has $|\Im h|<\pi/2$ and the product equation becomes $(h_L+h_R)/2=\kappa$. Conjugation and negating both controls allow $u=v\ge0$.

For a single arm put $\delta=1/y$, $\tau=yt$ in backward time and $Q=2yS$. Then

$$
\frac{dQ}{d\tau}=(-1+i\delta(v-a))Q+ib(1+\delta^2Q^2/4),\qquad |a|+|b|\le1 .
$$

With zero terminal data $|Q|\le2$ for sufficiently small $\delta$, since the outward radial derivative on that circle is at most $-2+1+\delta^2$. This bound passes to the infinite tail.

### The bounded-detuning law

Let $l=l(v)\in(0,1)$ be the unique solution of $1+l+(1+v)\log l=0$. Define

$$
C_{\rm eq}(v)=l+v\log(1+l),\qquad
s(v)=e^{-1+v/2}(1-v)^{(1-v)/2}\quad(0\le v\le1/4).
$$

There is a unique crossing $v_c\in(0,1/4)$ of these two functions. Put $C(v)=s(v)$ for $v<v_c$ and $C(v)=C_{\rm eq}(v)$ for $v\ge v_c$. Then for each fixed $u$,

$$
Y(u,\gamma)=\sqrt{C(v)/\kappa}+O_u(\sqrt\kappa),\qquad
Y_{\rm eq}(u,\gamma)=\sqrt{C_{\rm eq}(v)/\kappa}+O_u(\sqrt\kappa).
$$

Thus the leading gain from independent controls occurs precisely at $|u|<v_c$. In particular at zero the two squared coefficients are $e^{-1}$ and the positive solution of $x e^x=e^{-1}$.

### Uniform expansion over controls

With $v$ bounded the equation first gives $\Re Q=O_v(\delta)$ by convolution with the unit-mass exponential kernel. Introduce real variables

$$
z'=-z+b,\qquad x'=-x+(a-v)z
$$

starting at zero. Substituting the first estimate into the imaginary part gives $\Im Q=z+O_v(\delta^2)$ and then $\Re Q=\delta x+O_v(\delta^3)$. The real nonlinear term contains $\delta^2\Re Q\Im Q$. Since $yh=Q+\delta^2Q^3/12+O(\delta^4)$ and $\Re(Q^3)=O_v(\delta)$, we obtain

$$
y\Im h=z+O_v(y^{-2}),\qquad y^2\Re h=x+O_v(y^{-2}).
$$

These errors are uniform over measurable controls and terminal depths.

### Right boundary of the single-arm set

Write $F(z)$ for the largest $x$ attainable at $z\in[-1,1]$. A sufficient condition for an upper barrier is

$$
F-zF'\ge -vz+\max(|z|,|F'|).
$$

This follows by maximizing $x'-F'z'$ at $x=F(z)$. A stationary trajectory attains $E(z)=|z|(1-|z|)-vz$ by $b=z$ and $a=\operatorname{sgn}(z)(1-|z|)$.

Start from the negative equilibrium $(-1,v)$. Use $(a,b)=(-1,0)$ until $z=-l$, then $(0,1)$ towards one. Direct integration gives the graph $L$,

$$
\begin{aligned}
L(-t)&=vt-(1+v)t\log t,\quad L'(-t)=1+(1+v)\log t &&(l\le t\le1),\\
L(z)&=-vz-(1-z)P,\quad P=L'(z)=-l+v\log((1-z)/(1+l)) &&(-l\le z<1).
\end{aligned}
$$

Take endpoint values by continuity. The common slope is $-l$. Both pieces are concave and $L(0)=C_{\rm eq}$. On the first piece $-t\le L'(-t)\le t$ by $t\ge l$ and $\log t\le t-1$. On $[-l,0]$ we have $P\le-|z|$. Thus on the negative side $L$ is a barrier and $L\ge E$.

For $0\le v<1$ put $w_0=1-v$, $r=w_0l(0)$. The positive equilibrium $(w_0,0)$ uses $(a,b)=(v,w_0)$. To decrease $z$ take $(1,0)$ down to $r$ then $(0,-1)$. To increase $z$ use $(0,1)$. These give the graph $R$,

$$
\begin{aligned}
R(z)&=-vz+(1+z)P,\quad P=R'=r+v\log((1+z)/(1+r)) &&(-1<z\le r),\\
R(z)&=w_0 z\log(w_0/z),\quad R'=w_0(\log(w_0/z)-1) &&(r\le z\le w_0),\\
R(z)&=-vz-(1-z)P,\quad P=R'=-w_0+v\log((1-z)/v) &&(w_0\le z<1).
\end{aligned}
$$

For $v=0$ the last interval is empty. The slopes match. On $[0,r]$ the quantity $P-z$ increases towards the left from zero, the middle derivative lies between $-z$ and $z$ by the equation for $l(0)$, and on the last part $P+z$ has maximum zero at $w_0$. Hence $R$ is a barrier on the positive side and $R\ge E$ there.

For positive $z$ the remaining condition on $L$ is $P\le-z$, equivalent to $L\ge E$. For negative $z$ the remaining condition on $R$ is $P\ge-z$, equivalent to $R\ge E$. Thus the maximum of the graphs satisfies the barrier condition and is attainable. For rigor the graphs are locally Lipschitz in the interior. On any part with $x>F(z)$ the difference has derivative at most $-(x-F(z))$ almost everywhere, using either active slope at a crossing and the stationary bound when $z'=0$. The free initial point is feasible. At finite time $|z|<1$, so comparison in the interior followed by the limit gives $F=\max(L,R)$. On the negative side $R$ is convex and $L$ concave, with $R(-1)=L(-1)=v$ and $R(0)=r-v\log(1+r)\le L(0)$. Thus $F=L$ on $[-1,0]$.

For $v\ge1/4$ the single graph $L$ already suffices. On the positive side it remains to show $D(z)=z-l+v\log((1-z)/(1+l))\le0$. For $v\ge1$ it decreases in $z$. Otherwise it peaks at $z=1-v$ and decreases pointwise with $v$, since $l$ increases. At $v=1/4$ we have $l>1/3$, so the peak is below $5/12-\log(16/3)/4<0$. The logarithm bounds follow by taking two and five terms of the positive series for $2\operatorname{artanh}((x-1)/(x+1))$ at $3$ and $16/3$, respectively.

### Pairing the endpoints

To leading order the two $z$ values are opposite. The largest leading value of $y^2\kappa$ is thus bounded by $\max_{0\le t\le1}(F(t)+F(-t))/2$, and by $F(0)$ for equal arms. Pairing two points on $L$ gives its maximum at zero by concavity. For $v\le1/4$ also consider $R(t)+L(-t)$. On $[0,r]$ its derivative is $r+l+v\log((1+l)/(1+r))>0$. After $r$, $R'(t)$ decreases and $L'(-t)$ increases in the weak sense. The unique maximum lies on the two zero-$b$ arcs, at $t=s(v)$ from equality of the derivatives. Indeed $l<e^{-1}\le s(v)<1/2<w_0$ by substituting $e^{-1}$ into the defining equation and using $(\log s)'=-\log(1-v)/2$. At this point the mean is exactly $t$.

On $[0,1/4]$ we have $s'<1/12$ whereas $C_{\rm eq}'>\log(1+l(0))>\log(5/4)>1/12$. At zero $C_{\rm eq}<s$ and at $1/4$ strict concavity of $L$ and $R\le L$ give $C_{\rm eq}>s$. This proves unique crossing. Outward integer evaluation of $\log(C_{\rm eq}/s)$ at the two rational endpoints gives opposite strict signs and proves

$$
0.1706141949664654<v_c<0.1706141949664658.
$$

The computation uses 160 terms of the inverse hyperbolic tangent series for the logarithm with an explicit bound on the remainder, and bisection with interval signs for $l$.

### Exact cancellation for the original flow

The expansion and continuity give the limiting upper bounds. Since $F(1)+F(-1)=0$ and the maximizing mean is positive, near-optimal endpoints stay in an interior compact interval where $F$ is Lipschitz. An $O_v(y^{-2})$ pairing error therefore costs at most $O_v(y^{-2})$ in $y^2\kappa$. For equal arms $z=O_v(y^{-2})$ directly.

For the reverse inequality apply the maximizing controls in rescaled time to the exact $Q$ equation. The last segment of the negative-tail arm ends either at $-s(v)$ with speed $s(v)>0$ for $b=0$, or at zero with speed one for $b=1$. Its length is strictly positive. From the endpoint differential equation the derivative of the actual scaled imaginary response with respect to this duration differs by $O_v(y^{-2})$ from that speed. Thus a continuous adjustment of length $O_v(y^{-2})$ cancels the imaginary sum exactly, adjusting both arms together in the equal case. Constant deep controls use the attracting equilibria selected by free terminal data. After correction the real mean equals $y^{-2}(C(v)+O_v(y^{-2}))$ continuously in $y$. The heights $\sqrt{C(v)/\kappa}\pm A_v\sqrt\kappa$ bracket the desired value for sufficiently large $A_v$. The intermediate value theorem and the upper bound give the stated expansion. The same argument with $C_{\rm eq}$ treats identical controls.

### Numerical examples

The table gives attained $y^2\kappa$ after adjusting the final duration in the complex equation.

| Detuning | Height 12 | Height 90 | Limiting coefficient |
|---:|---:|---:|---:|
| 0 | 0.366733 | 0.367859 | 0.367879 |
| 0.10 | 0.367666 | 0.368812 | 0.368833 |
| 0.17 | 0.369503 | 0.370692 | 0.370713 |
| 0.18 | 0.375025 | 0.375941 | 0.375958 |
| 0.50 | 0.558872 | 0.560930 | 0.560967 |
| 1 | 0.862298 | 0.868033 | 0.868137 |
| 3 | 2.105698 | 2.179925 | 2.181273 |

For 42 comparisons including both arm restrictions, a projective matrix exponential calculation differs from fourth-order integration by at most $6.0\cdot10^{-10}$ in this scaled coefficient, with absolute phase residual below $8.3\cdot10^{-12}$ in the reported run.

## References

1. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
2. [S. Longhi. Spectral singularities in a non-Hermitian Friedrichs-Fano-Anderson model](https://arxiv.org/abs/1001.0964)
3. [Wencai Liu. Criteria for embedded eigenvalues for discrete Schrödinger operators](https://arxiv.org/abs/1805.02817)
