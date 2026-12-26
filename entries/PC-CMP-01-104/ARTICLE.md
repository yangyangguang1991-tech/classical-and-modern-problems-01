# Two-sided bounds by finite grids

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-104 · First edition

## Abstract

On any closed interval of absolute detunings strictly below one we give a finite approximation scheme for independent and identical arms, including multiple roots. At coupling one half and detuning one fiftieth we certify a gain strictly above 0.0069.

## Setting and related work

Arlinskii and Tsekanovskii and Longhi study boundary impurities. Liu treats rational carrier effects for embedded eigenvalues. The analysis concerns the attainable complex response of two controlled half-lines in the weak-potential limit.

## Contents

- [Reduction to two half-lines](#reduction-to-two-half-lines)
- [Fixed subcritical coupling](#fixed-subcritical-coupling)
- [Compactness and loss of dependence on the tail](#compactness-and-loss-of-dependence-on-the-tail)
- [Carriers away from the central scale](#carriers-away-from-the-central-scale)
- [The continuous control problem at the centre](#the-continuous-control-problem-at-the-centre)
- [The exact central height](#the-exact-central-height)
- [The rotating boundary](#the-rotating-boundary)
- [Finite bounds on a compact detuning interval](#finite-bounds-on-a-compact-detuning-interval)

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

## The exact central height

Keep $0<\gamma<1$, let $\kappa=-\log\gamma$ and write $Y(u,\gamma)$ for the supremum of heights $y>0$ with a continuous root at $\xi=u+iy$, taking zero if empty. Put $A=\operatorname{arsinh}y$. The height $Y_0=Y(0,\gamma)$ is the unique positive solution of

$$
P_*(y)=\max_{0\le s\le\pi/2}\frac{\sin s}{\cosh(A+ys)}
=\tanh\kappa=\frac{1-\gamma^2}{1+\gamma^2}.
$$

The maximizing angle $s_*$ satisfies $\cot s_*=y\tanh(A+ys_*)$. One arm has constant normalized potential $+1$ for length $s_*$ in slow distance, then pairs $(-1,+1)$ forever. The other arm is its negative. This height also describes lattice roots constrained to the imaginary axis in the weak limit.

### The entire reachable boundary

At zero detuning the evolution in backward time is $\dot S=(-y-ia)S+ib(1+S^2)/2$. Changing the sign of $b$ implements $S\mapsto-S$. Negating both controls implements conjugation. Fold by these symmetries into the first quadrant and write $S=e^{-g+i(\pi/2-s)}$ with $0\le s\le\pi/2$. In the interior,

$$
\dot g=y-b\sinh g\cos s,\qquad
\dot s=a-b\cosh g\sin s .
$$

We have $g\ge A$. Define $B(s)=\sinh(A+ys)\cos s-y\cosh(A+ys)\sin s$. Its derivative is $-(1+y^2)\sinh(A+ys)\sin s$. Thus $B$ decreases strictly from $y$ to a value below $-y$. Define $s_c$ by $B(s_c)=-y$ and put $C=(\sinh(A+ys_c)+y\cos s_c)/\sin s_c$. The attainable nonzero points are exactly $g\ge f(s)$ where

$$
f(s)=\begin{cases}
A+ys,&0\le s\le s_c,\\
\operatorname{arsinh}(C\sin s-y\cos s),&s_c\le s\le\pi/2.
\end{cases}
$$

The zero point is attainable as well. To prove necessity set $H=g-f(s)$. On the boundary, minimizing over the diamond of controls gives

$$
\dot H\ge y-\max\{|f'|,|\sinh f\cos s-f'\cosh f\sin s|\}.
$$

On the first part $f'=y$ and $|B|\le y$. On the second part the expression in the second absolute value is $-y$. Both derivatives agree at the junction. On the second part $f'>0$ and $f'\le y$. Indeed let $V=\sinh f\cos s+y-y\cosh f\sin s=(f'-y)\cosh f\sin s$. At any zero $V'=-(1+y^2)\sinh f\sin s<0$, so $V$ is negative after its zero at $s_c$.

The boundary derivative is nonnegative. Local Lipschitz continuity gives $\dot H\ge-K|H|$ near the boundary and prevents an exit. Axis crossings are covered by reflecting the neighbouring quadrants. On time sets where the trajectory remains on an axis the angular speed vanishes almost everywhere, and the radial inequality at that boundary follows from the same controls. A neighbourhood of the origin is feasible, so crossings of zero cause no problem. The uniform truncation estimate passes the assertion to the half-line.

For sufficiency take $(a,b)=(0,1)$ in the deep tail. The equilibrium selected by the free terminal condition is $i e^{-A}$. The control $(1,0)$ gives $\dot s=1,\dot g=y$ along the first part. To follow the second part take $(0,-1)$, giving $\dot s=\cosh f\sin s>0$ and equality in the boundary derivative. Adding a zero-control prefix scales the modulus by any factor in $(0,1]$ at fixed angle. The remaining quadrants follow by symmetry.

### Joining two responses

Put $h=\log((1+S)/(1-S))$ with $|\Im h|<\pi/2$. The root condition is $h_L+h_R=2\kappa$. On the right half of the disc $\Re h=\operatorname{artanh}P$ with $P=2\Re S/(1+|S|^2)=\sin s/\cosh g$ after reflection in the real axis. On the left $\Re h\le0$. It suffices to maximize $P$ on the boundary. On its first part the equation for $s_*$ gives a unique maximum since the cotangent decreases and the other side increases. There $B(s_*)=-y\sin s_*/\cosh(A+ys_*)>-y$, so $s_*<s_c$. On the second part put $U=C\sin s-y\cos s$. Differentiating $\sin s/\sqrt{1+U^2}$ gives the sign of $\cos s-yU$, already negative at the junction and decreasing thereafter.

The function $P_*$ is continuous and strictly decreasing from one to zero. The sum of the real parts of the two responses is at most $2\operatorname{artanh}P_*$. Taking the maximum and its conjugate attains the bound with imaginary parts cancelling. This proves the formula. If the arms must coincide, $S=(1-\gamma)/(1+\gamma)>0$ forces $s=\pi/2$. The limiting equal-arm height solves $C(y)=2\gamma/(1-\gamma^2)$. Indeed

$$
C(y)=\min_{0<s\le\pi/2}\frac{\sinh(A+ys)+y\cos s}{\sin s}.
$$

The derivative in $s$ has sign $-B(s)-y$, and the expression increases strictly in $y$. Thus $C$ grows continuously from zero to infinity. The real-axis endpoint gives strictly smaller $P$ than the interior maximum, so the equal-arm height is strictly smaller.

On the lattice $m_{-V}(iwy)=-\overline{m_V(iwy)}$ by alternating signs. Take the optimizing prefix length fixed at $s_*(Y_0)$, rounded to the nearest even number of sites after division by $w$. Follow it by infinite alternation. With opposite arms the real scalar equation is $\gamma^2|m_V(iwy)|^2=1$. The limiting $P$ at that fixed prefix decreases strictly in $y$. The residual therefore has opposite signs on either side of $Y_0$ arbitrarily close to it. Uniform convergence and the intermediate value theorem give roots exactly on the imaginary axis for all sufficiently small $w$. Compactness gives the reverse inequality.

### Detuning and the coupling endpoints

Since $\sinh(A+ys)\ge y(1+s)$ and $1+s>2\sin s$ on the interval, $P_*<(1+4y^2)^{-1/2}$. Hence $Y_0<\gamma/(1-\gamma^2)$. Replacing the controls by $((a-u)/(1+|u|),b/(1+|u|))$ and rescaling time sends a detuned root to one at zero detuning. Conversely for $d=1-|u|>0$ use $a=u+d a_0$, $b=d b_0$ from a central control. Thus

$$
(1-|u|)_+Y_0\le Y(u,\gamma)\le(1+|u|)Y_0 .
$$

In particular $|u|\le4/\pi-1$ ensures strict loss relative to $L_{\rm av}$.

As $\gamma\downarrow0$, $s_*=\pi/2+O(y^2)$ and $1-P_*=(1+\pi/2)^2y^2/2+O(y^4)$, giving $Y_0\sim4\gamma/(\pi+2)$. As $\gamma\uparrow1$, $ys_*\to1$ and $P_*\sim1/(e y^2)$ from the stationarity equation. Hence $Y_0\sim[e(1-\gamma)]^{-1/2}$. For identical arms $B(t/y)/y\to e^t(1-t)$ locally uniformly, giving $ys_c\to t_c=1+W_0(e^{-1})$ by monotonicity, where $W_0(x)e^{W_0(x)}=x$ and $W_0(x)>0$ for $x>0$. Thus $C(y)/y^2\to(e^{t_c}+1)/t_c=e^{t_c}$ and the equal-arm height is asymptotic to $\sqrt{W_0(e^{-1})/(1-\gamma)}$.

### A uniform estimate at large height

Variation of constants gives

$$
S(0)=\frac i2\int_0^\infty e^{(-y+iu)t-i\int_0^t a}\,b(t)(1+S(t)^2)\,dt .
$$

For $y\ge1$ use $|S|\le1/(2y)$. Removing the integrated control from the phase costs at most $\tfrac12\int t e^{-yt}\,dt$. The quadratic term and $h-2S$ cost $O(y^{-3})$. Thus for $r=|u|/y$,

$$
y\Re h\le F(r)+O(1/y),\qquad F(r)=\int_0^\infty e^{-s}|\sin(rs)|\,ds
=\frac{r}{1+r^2}\coth\frac{\pi}{2r}.
$$

The last expression follows by half-period summation, with value zero at the origin. Taylor coefficients of $(1+x^2/3)\sinh x-x\cosh x$ give $x\coth x\le1+x^2/3$. Consequently $F(r)\le(2/\pi)(1-(1-\pi^2/12)/(1+r^2))$. The bound is uniform in detuning. At a root with $y\ge L_{\rm av}=2/(\pi\sinh\kappa)$ one would have $\kappa y\ge2/\pi-O(\kappa^2)$. Averaging the two upper estimates therefore requires $1/(1+r^2)=O(\kappa)$ and $|u|\ge c\kappa^{-3/2}$ for small $\kappa>0$.

## The rotating boundary

Write $Y(u,\gamma)$ for the greatest continuous height at detuning $u$, taking zero when there is no upper root. Complex conjugation and negation of the two controls reduce the calculation to $u>0$. In backward time write $S=e^{-g+i\phi}$, so

$$
\dot g=y-b\sinh g\sin\phi,\qquad
\dot\phi=u-a+b\cosh g\cos\phi .
$$

Set $k=\pi/2$, $d=1/y$, $c=\sqrt{k^2+d^2}$, $g_0=\operatorname{arsinh}(ky)$, $v=g-g_0$ and $\epsilon=y/u$. Define $F(v)=k\cosh v+c\sinh v$ and $H(v)=c\cosh v+k\sinh v$. For $0\le d\le d_1<\infty$ the fields and any fixed number of derivatives are bounded uniformly near $v=0$. The endpoint $d=0$ is used only for uniform estimates. For small $\epsilon$ the angular speed is positive near this curve. Minimizing $dg/d\phi$ over the control diamond gives the $\pi$-periodic equation

$$
v'=\epsilon\min\left\{
\frac1{1+\epsilon d},
\frac{1-F(v)\sin\phi}{1+\epsilon H(v)\cos\phi},
\frac{1+F(v)\sin\phi}{1-\epsilon H(v)\cos\phi}\right\}.
$$

A linear fraction with positive denominator takes its minimum at a vertex, and the omitted fourth value exceeds the first one. The return map is $v\mapsto v+\epsilon(\pi-2F(v))+O(\epsilon^2)$ and has opposite displacements at the ends of a small interval about zero. It contracts there. Outside angles within $K\epsilon$ of $\pi\mathbb Z$, for sufficiently large fixed $K$ the active sign is $b=\operatorname{sgn}\sin\phi$. After removing the outside factor $\epsilon$, the derivative in $v$ is $-F'(v)|\sin\phi|+O(\epsilon)$. On the remaining angular length $O(\epsilon)$ the field is uniformly Lipschitz after the same scaling. Integrating the difference quotient for the logarithm of the separation of two solutions gives contraction factor at most $1-c_1\epsilon$ for a uniform $c_1>0$. There is a unique nearby periodic graph $v_\epsilon=O(\epsilon)$, whose first derivative and its Lipschitz constant are $O(\epsilon)$ by the minimum formula.

### Why this boundary gives the full set

Every control has angular derivative of $g$ at least the graph derivative on the boundary. Local scalar comparison implies invariance of $g\ge g_0+v_\epsilon(\phi)$, the region containing the free response. Conversely choose a minimizing vertex measurably along the graph and use $dt=d\phi/\dot\phi$ to construct the periodic control over $2\pi$. Its periodic solution is the actual half-line response. Indeed in the hyperbolic length element $2|dS|/(1-|S|^2)$ the terms other than $-yS$ generate disc isometries. This follows directly by differentiating the length of a tangent vector along the flow. The term $-yS$ contributes log derivative $-y(1+|S|^2)/(1-|S|^2)\le-y$. Thus any two initial values contract in hyperbolic distance by a factor at most $e^{-yt}$ over time $t$. Free terminal data pushed from arbitrarily far away recover the bounded periodic trajectory.

Shifting the periodic control gives every boundary point. Multiply each shift by $\tau\in[0,1]$. The endpoint depends continuously on the shift and $\tau$ by local $L^1$ continuity of translation and uniform tail decay. At zero the loop is constant at the origin, and at one it winds once around the interior. Any omitted interior point other than the origin would contradict invariance of winding number. The reachable set is exactly the closed region.

In the coordinate $h=2\operatorname{artanh}S$ this region is strictly convex for small $\epsilon$. Put $R=e^{-g_0}$ and normalize the image by $2R$. For the unperturbed curve $R^{-1}\operatorname{artanh}(Re^{i\phi})$ the rate of change of tangent angle is

$$
\Re\frac{1+R^2e^{2i\phi}}{1-R^2e^{2i\phi}}>0.
$$

Both the speed and this rate have uniform positive lower bounds for $R\le R_1<1$, using the unit circle at $R=0$. Position, first derivative and almost everywhere second derivative of the perturbed curve differ by $O(\epsilon)$. The tangent angle is absolutely continuous and remains strictly increasing, giving strict convexity for this simple curve. Thus the two-arm condition $(h_L+h_R)/2=\kappa=-\log\gamma$ is achievable exactly when $h=\kappa$ itself is reachable. Equal arms suffice, and the criterion is

$$
g_0(y)+v_\epsilon(0)\le g_\gamma,\qquad
g_\gamma=-\log\tanh(\kappa/2)=\log((1+\gamma)/(1-\gamma)).
$$

## Finite bounds on a compact detuning interval

Fix $0<\gamma<1$ and $0\le a_*<1$. For $|u|\le a_*$ let $Y$ be the maximal continuous root height on $\Re\xi=u$ for independent arms, and $Y_{\rm eq}$ the analogue with equal controls. We give a finite procedure which works with multiple zeros as well as simple ones. For small mesh $h$ its largest accepted height $\hat y$ satisfies

$$
\hat y-C h^{1/N}\le Y\le\hat y+h
$$

with explicit constants depending only on $\gamma,a_*$. The same procedure restricted to equal words bounds $Y_{\rm eq}$.

### Affine rescaling and a strict separation

For $0<\lambda\le1$, $|d|\le1-\lambda$, a root $\xi$ gives a root $d+\lambda\xi$ by using controls $a'(t)=d+\lambda a(\lambda t)$ and $b'(t)=\lambda b(\lambda t)$. A change of time proves equality of endpoint responses. This preserves the equal-arm restriction. In either model the height lies between $1-|u|$ and $1+|u|$ times its central value, using respectively $(\lambda,d)=(1-|u|,u)$ and $(1/(1+|u|),-u/(1+|u|))$.

Put $Y_0=Y(0,\gamma)$ and $E_0=Y_{\rm eq}(0,\gamma)$. The central comparison gives $Y_0>E_0>0$, so

$$
Y-Y_{\rm eq}\ge Y_0-E_0-|u|(Y_0+E_0)>0
\quad\text{if}\quad |u|<(Y_0-E_0)/(Y_0+E_0).
$$

At $\gamma=1/2$ integer intervals in the program give $0.465<Y_0<0.466$ and $0.439<E_0<0.440$. For each rational test height the root in angle is bracketed by signs of its stationary or switching equation. Taylor intervals for sine, cosine and their hyperbolic versions on arguments of modulus at most two use a remainder bounded by $8\cdot2^{50}/50!<10^{-32}$. This gives strict gain for $|u|<25/905$ and at $u=1/50$ the gain exceeds $0.98(0.465)-1.02(0.440)=0.0069$. The interval is sufficient and need not be maximal.

### Small residuals imply nearby roots

For fixed controls use the holomorphic function $F=D_\gamma/(4(1+\gamma^2))$ with $|F|\le1$ in the upper half-plane. Put $\kappa=-\log\gamma$, $H=1/\sinh\kappa$ and choose $0<\eta\le(1-a_*)E_0/2$. The radial estimate and the two-arm condition give $2\eta\le Y,Y_{\rm eq}\le H$. At $iR$ the responses have modulus below $1/(2R)$. Expanding $D_\gamma$ gives

$$
|F(iR)|\ge c=\frac{1-\gamma^2}{8(1+\gamma^2)}
\quad\text{for}\quad R\ge H+4(1+\gamma^2)/(1-\gamma^2)+2.
$$

Map to the unit disc by $\zeta=(\xi-iR)/(\xi+iR)$. For $|\Re\xi|\le a_*$ and $\eta\le\Im\xi\le H+1$ we have $|\zeta|\le r$, where

$$
r=\sqrt{1-\frac{4R\eta}{a_*^2+(R+H+1)^2}},\quad
r_2=(1+r)/2,\quad N=\max\left(1,\left\lceil\frac{\log(1/c)}{\log(1/r_2)}\right\rceil\right).
$$

Jensen's formula bounds the number of zeros in $|\zeta|\le r_2$ by $N$ counting multiplicity. Divide out their unit-disc Blaschke factors. The remaining $G$ satisfies $|G|\le1$ by the maximum principle on circles tending to the unit circle and $|G(0)|\ge c$. Harnack's inequality for $-\log|G|$ on the disc of radius $r_2$ gives $|G|\ge g_*=c^{(r_2+r)/(r_2-r)}$ on the smaller disc. If $|F|\le\varepsilon<g_*$ there must be a zero with factor of modulus at most $(\varepsilon/g_*)^{1/N}$. Since $|1-\overline{\zeta_j}\zeta|\le2$, inversion of the disc map gives a genuine root at distance at most

$$
d_\varepsilon=\frac{4R}{(1-r)(1-r_2)}(\varepsilon/g_*)^{1/N}.
$$

All constants are uniform over the controls.

### The grid and a stopping condition

Take $0<h<1$, $\eta h\le1$. On each arm keep $T=h\lceil|\log h|/(\eta h)\rceil$ and put zero controls beyond. Replace the controls on each cell of length $h$ by their averages and round $a+b,a-b$ separately to a finite mesh of spacing at most $h$ in $[-1,1]$. Every resulting word is admissible. Put $R_s=\sqrt{1+\eta^2}-\eta$ and $C_0=H+a_*+4$. In the region $\eta\le y\le H$ the field and its Lipschitz constant in $S$ are at most $C_0$ and $|S|\le R_s$.

Freeze $S$ at the common cell input. The frozen integrals of the original and averaged controls are identical by affinity. The two freezing errors are each at most $C_0^2h^2/2$ and rounding adds at most $2h^2$. The local Euclidean error is at most $(C_0^2+2)h^2$. The segment in the disc gives a hyperbolic distance bound twice this divided by $1-R_s^2$. As proved above, each subsequent cell multiplies the hyperbolic distance by at most $e^{-\eta h}$. Since $1-e^{-\eta h}\ge\eta h/2$ and the initial tail error after propagation is at most $2\operatorname{artanh}(R_s)e^{-\eta T}$, the final Euclidean error is at most $Ah$ with

$$
A=2\operatorname{artanh}R_s+\frac{4(C_0^2+2)}{\eta(1-R_s^2)} .
$$

By bilinearity and the normalization the error in $F$ is also at most $Ah$.

Use a height mesh in $[\eta,H]$ containing its endpoints and with maximum spacing $h$. Enumerate all pairs of words, or only equal pairs. At each height compute $|F|$ by the matrix exponential products above to an enclosing interval of width at most $h$. Accept a height if some lower endpoint is at most $(A+2/\eta+1)h$, allowing an upper rational approximation to this threshold with excess at most $h$. The Cauchy estimate gives $|F'|\le2/\eta$. Approximating a maximizing root by a word and moving to the nearest mesh height therefore gives an accepted point. This proves $Y\le\hat y+h$.

Conversely an accepted word has residual at most $\varepsilon_h=(A+2/\eta+3)h$. Require $\varepsilon_h<g_*$ and $d_{\varepsilon_h}<1$. There is a root $u'+iy'$ within $d_{\varepsilon_h}$ of $u+i\hat y$. Return to the prescribed line with

$$
\lambda=\frac{1-a_*}{1-a_*+|u'-u|},\qquad d=u-\lambda u'.
$$

Indeed $|d|\le(1-\lambda)a_*+\lambda|u-u'|=1-\lambda$. The resulting height is at least $\hat y-[1+(H+2)/(1-a_*)]d_{\varepsilon_h}$, giving the explicit lower bound. Reduce $h$ until the two smallness conditions hold and $h+[1+(H+2)/(1-a_*)]d_{\varepsilon_h}$ is below the target tolerance. For computable inputs take conservative rational bounds in the defining inequalities and refine the finite interval evaluations. Matrix denominators stay nonzero by the disc flow. The procedure proves finiteness and can require extremely large word lists. The accompanying program implements the separate short certificate for the strict separation.

## References

1. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
2. [S. Longhi. Spectral singularities in a non-Hermitian Friedrichs-Fano-Anderson model](https://arxiv.org/abs/1001.0964)
3. [Wencai Liu. Criteria for embedded eigenvalues for discrete Schrödinger operators](https://arxiv.org/abs/1805.02817)
