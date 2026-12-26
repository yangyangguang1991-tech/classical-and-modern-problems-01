# Weak bonds and rotating detuning

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-099 · First edition

## Abstract

For all sufficiently weak positive couplings, every finite detuning lies strictly below the moving-carrier limit. For fixed detuning above one the weak-coupling slope is twice the reciprocal of a one-switch periodic value.

## Setting and related work

Arlinskii and Tsekanovskii and Longhi study boundary impurities. Liu treats rational carrier effects for embedded eigenvalues. Kao and Osting study a related optimization for self-adjoint periodic spectral gaps. The objective here is a complex eigenvalue height with two independently controlled arms.

## Contents

- [Reduction to two half-lines](#reduction-to-two-half-lines)
- [Fixed subcritical coupling](#fixed-subcritical-coupling)
- [Compactness and loss of dependence on the tail](#compactness-and-loss-of-dependence-on-the-tail)
- [Carriers away from the central scale](#carriers-away-from-the-central-scale)
- [The continuous control problem at the centre](#the-continuous-control-problem-at-the-centre)
- [The rotating boundary](#the-rotating-boundary)
- [The contribution of a moving switch](#the-contribution-of-a-moving-switch)
- [Large detuning and a neighbourhood of criticality](#large-detuning-and-a-neighbourhood-of-criticality)
- [Weak coupling and a comparison function](#weak-coupling-and-a-comparison-function)
- [The limiting envelope at rotating detuning](#the-limiting-envelope-at-rotating-detuning)
- [The weak-coupling slope at fixed detuning above one](#the-weak-coupling-slope-at-fixed-detuning-above-one)
- [Diverging detunings at weak coupling](#diverging-detunings-at-weak-coupling)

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

## The contribution of a moving switch

On $(0,\pi)$ put $p=\phi-k+k\cos\phi$ and $q=(\phi-k)\cos\phi-2\sin\phi+k$, extended periodically with period $\pi$. The positive excess at the real axis is

$$
v_\epsilon(0)=D(d)\epsilon^2+O_{d_1}(\epsilon^3),\qquad
D(d)=\frac{k(3-2k^2/3)+(k-2/k)d^2}{2\sqrt{k^2+d^2}}>0 .
$$

Insert $v=\epsilon p+\epsilon^2(D+cq)$. Outside the short end intervals the first orders give $p'=1-k\sin\phi$ and $(cq)'=-c((\phi-k)\sin\phi+\cos\phi)$. The additive constant in the first equation is fixed by the second-order periodicity condition since $\int_0^\pi p\sin\phi\,d\phi=0$ and $\int_0^\pi(1-k\sin\phi)\cos\phi\,d\phi=0$.

The third-order integrand on the smooth branch $b=1$, after removing $-cD\sin\phi$, is

$$
-c^2q\sin\phi-\frac k2 p^2\sin\phi+
[c^2\sin\phi-k(1-k\sin\phi)]p\cos\phi+
c^2(1-k\sin\phi)\cos^2\phi .
$$

At the switch write $\phi=\epsilon t$, combining the two ends of a period. Relative to the choice $b=\operatorname{sgn}\sin\phi$, the minimum after removing the outer factor $\epsilon$ has correction

$$
-\epsilon[\max(|kt+c|,d)-\operatorname{sgn}(t)(kt+c)]+O(\epsilon^2).
$$

The displayed leading term is supported on a bounded interval in $t$. Substitution $x=kt+c$ gives areas $c^2$ for $|x|-\operatorname{sgn}(x-c)x$ and $d^2$ for $(d-|x|)_+$. Thus the third-order correction to the integral is $-(c^2+d^2)/k$.

Direct integration over $[0,\pi]$ gives

$$
\int q\sin\phi=-k/2,\quad
\int p\sin\phi\cos\phi=k/6,\quad
\int p\cos\phi=k^2-2,\quad
\int p^2\sin\phi=5k^2/3-4.
$$

Adding the switch term gives $2cD=c^2k+k(4-5k^2/3)-(c^2+d^2)/k$, yielding the formula. Both coefficients are positive since $2<k^2<9/2$.

The trial differential residual is $O(\epsilon^2)$ over width $O(\epsilon)$ near switching and $O(\epsilon^3)$ elsewhere. The true trajectory with the same initial value differs by $O(\epsilon^3)$ over one period. Since the field is $O(\epsilon)$-Lipschitz in $v$, this changes the integrated displacement by only $O(\epsilon^4)$. The scaled switch expansions have uniform second-order errors before the outside factor, preserved by taking the minimum. The trial initial value therefore has return displacement $O(\epsilon^4)$ after the cancellation just proved. Dividing by the contraction gap gives initial error $O(\epsilon^3)$ uniformly up to $d=0$.

## Large detuning and a neighbourhood of criticality

For each fixed $0<\gamma<1$ put $y_\gamma=4\gamma/(\pi(1-\gamma^2))$. Then

$$
Y(u,\gamma)=y_\gamma-\frac{y_\gamma}{2u^2}
\left[1-\frac8{\pi^2}+\left(3-\frac{\pi^2}6\right)y_\gamma^2\right]
+O_\gamma(|u|^{-3}).
$$

Indeed $g_0(y_\gamma)=g_\gamma$ and $g_0'=k/\sqrt{1+k^2y^2}$. Insert the real-axis expansion into the criterion and bracket the stated value from both sides by adding and subtracting a sufficiently large multiple of $|u|^{-3}$. The expansion is uniform on a fixed positive neighbourhood of $y_\gamma$. The leading comparison function $g_0(y)+D(1/y)y^2/u^2$ is increasing there for large $|u|$. Higher heights away from that neighbourhood are bounded by the universal radial estimate and have $g_0>g_\gamma$ by a fixed margin. This proves the expansion for the global height at fixed detuning.

For all $\gamma$ sufficiently close to one from below, every finite detuning gives strict loss relative to $y_\gamma$. Otherwise along a sequence $\gamma\uparrow1$ there would be roots with $y\ge y_\gamma$. The uniform large-height estimate implies $|u|/y\to\infty$, since $\kappa y\ge\kappa/(k\sinh\kappa)\to1/k$. Thus $d\to0$ and $\epsilon\to0$. The positive coefficient $D(d)$ stays bounded below, so $v_\epsilon(0)>0$, contradicting the real-axis criterion for $g_0(y)\ge g_\gamma$. The moving-carrier construction attains the limiting coefficient. For any maximizing lattice sequence $\Re z\to0$ by the strict bound at noncentral carriers and $|\Re z|/w\to\infty$ by compactness at bounded detuning.

## Weak coupling and a comparison function

Use the notation $k=\pi/2$, $y_\gamma=4\gamma/(\pi(1-\gamma^2))$ and $\kappa=-\log\gamma$. We prove directly that for all sufficiently small $\gamma>0$ every fixed finite detuning gives height strictly below $y_\gamma$, while $L(\gamma)=y_\gamma$. We also compute the weak-coupling slope for each rotating detuning $u>1$.

At a root at least one arm has $\Re h\ge\kappa$, since $h=2\operatorname{artanh}S$ and the mean is $\kappa$. For $S=e^{-g+i\phi}$ this gives

$$
\cosh g\le\cosh g_\gamma\cos\phi,\qquad
g_\gamma=\log((1+\gamma)/(1-\gamma))=g_0(y_\gamma),\qquad
g_0(y)=\operatorname{arsinh}(ky).
$$

In a counterexample sequence $\gamma\downarrow0$ with $y\ge y_\gamma$ we have $y\to0$ by the general upper bound. On this arm $g/y\le g_0(y)/y\to k$ in the sense of an upper bound and the principal angle tends to zero. By symmetry take $u\ge0$.

On bounded $z=g/y$ intervals the backward equations are $\dot z=1-bz\sin\phi+O(y^2)$ and $\dot\phi=u-a+b\cos\phi+O(y^2)$. For a positive piecewise smooth $\pi$-periodic function $W$ a sufficient condition for invariance of $z\ge W(\phi)$ at zero damping is

$$
uW'+\max\{|W'|,|W\sin\phi+W'\cos\phi|\}\le1 .
$$

Indeed minimize $\dot z-W'\dot\phi$ over the diamond. If $W(0)>k$ at $u=u_0$, replace $W$ by $(1-\eta)W$ with $(1-\eta)W(0)>k$. The inward margin is at least $\eta-O(y^2+|u-u_0|)$, ruling out a counterexample subsequence tending to this detuning. Both one-sided slopes are tested at a corner. While a trajectory stays on the corner angle its angular velocity vanishes almost everywhere there. The origin is interior in the disc picture and the estimate passes from free terminal data to infinite tails by contraction.

For $0\le u\le3/5$ use $W=(5/8)(1+|\phi-k|)$ on $[0,\pi]$. Without the factor $5/8$ both absolute values in the comparison are at most one. On a linear segment $(W\sin\phi+W'\cos\phi)'=W\cos\phi$, so it suffices to check the endpoints and $k$. The left side is at most $(5/8)(1+3/5)=1$, while $W(0)=(5/8)(1+k)>k$.

For $[3/5,17/20]$ and $[17/20,1]$ use the two rational arrays in the program with 64 equal angular pieces each and node denominator $10^6$. Both have $W(0)=63/40$. The same endpoint test applies and $uW'$ uses the worst endpoint of the detuning range. Integer intervals with denominator $10\cdot2^{70}$ give upper bounds below 0.988520 and 0.995606 respectively. The arrays are checked directly.

## The limiting envelope at rotating detuning

For $u>1$ all angular speeds in the limiting system are positive. Minimizing the angular slope at $W\ge0$ gives on $[0,\pi]$

$$
W'=\min\left\{\frac1{u+1},\frac{1-W\sin\phi}{u+\cos\phi}\right\}.
$$

The omitted branch with $b=-1$ has numerator at least one and denominator at most $u+1$. A trajectory starting at zero ends positive. A large initial value is bounded above by the solution following the second field everywhere, whose return has slope $(u-1)/(u+1)<1$. There is thus a positive periodic solution. The field is nonincreasing in $W$, so separation cannot increase. For both positive periodic candidates there is a common open interval just after zero on which the second field is strictly active. There the separation contracts strictly, giving uniqueness and local strict contraction over a period.

The second field is active exactly when $W\ge\tan(\phi/2)/(u+1)$. At equality the derivative of the difference is $(1-\tfrac12\sec^2(\phi/2))/(u+1)$. Its sign is positive before $k$ and negative after. The initial difference is positive and the final limit is negative infinity, so there is one downward crossing $s\in[k,\pi)$. A tangency at $k$ cannot give an additional crossing since at equality there the difference has strictly negative second derivative from the left. Before the switch $(W/(u+\cos\phi))'=1/(u+\cos\phi)^2$. Put $\alpha=(u-1)/(u+1)$, $x=\cot(s/2)$. Integration of the two pieces gives

$$
W(0)=B(x,\alpha)=(x^2+\alpha)I(x,\alpha)+(1+x^2)\arctan x,\qquad
I=\int_x^\infty\frac{1+t^2}{(t^2+\alpha)^2}\,dt .
$$

The crossing value also gives $W(0)=(1-\alpha)(1/x+2\arctan x)/2$, determining the switch.

### Strict inequality on the rotation range

In fact $B(x,\alpha)>k$ for $0<\alpha<1$, $0\le x\le1$. For $\alpha\ge9/10$ we have $B(0,\alpha)=k(1+\alpha)/(2\sqrt\alpha)$, $B_x(0,\alpha)=-(1-\alpha)/\alpha$ and

$$
B_{xx}=2(I+\arctan x)-\frac{2x(1-\alpha)}{(x^2+\alpha)(1+x^2)}
\ge2k-\frac{1-\alpha}{\sqrt\alpha}
$$

since $I\ge k-\arctan x$. Minimizing the resulting quadratic proves the assertion if $2k^2\alpha^{3/2}-k\alpha(1-\alpha)>(1+\sqrt\alpha)^2$. The right side is at most four and the left is at least $2(1.57)^2(0.9)(0.948)-1.572(0.1)>4$. The excluded endpoint $\alpha=1$ has equality at zero.

On $[X,Z]\times[A,D]\subset[0,1]\times[0,9/10]$ use the lower bound $(X^2+A)I(Z,D)+(1+X^2)\arctan X$ by monotonicity of the integrand and its lower limit. If $r=\max(x,\sqrt\alpha)\le1/20$, then $(x^2+\alpha)I\ge r^2\int_r^\infty (4t^4)^{-1}dt=1/(12r)\ge5/3$ with the origin treated by a lower limit. Elsewhere use

$$
I(Z,D)=\frac{1+D}{2D}\frac{\arctan(\sqrt D/Z)}{\sqrt D}
-\frac{(1-D)Z}{2D(Z^2+D)} .
$$

The program computes square roots by integer Newton iteration and $\pi$ by Machin's identity. Reciprocal and angle-difference formulas reduce arctangents to alternating Taylor series on $[0,1/2]$. It bisects along the longer side until the lower bound exceeds an upper bound on $k$ by more than $10^{-9}$. The calculation visits 183861 rectangles, ending with 91931 leaves of maximum depth 26 and minimum downward-rounded excess above $1.43\cdot10^{-9}$. Display conversions to floating point follow the comparisons. This proves the strict inequality for every finite rotation rate. The previous comparison now excludes all bounded detuning subsequences.

## The weak-coupling slope at fixed detuning above one

For each fixed $u>1$,

$$
Y(u,\gamma)=2\gamma/W(0)+O_u(\gamma^3).
$$

Indeed near the positive periodic curve the actual angular field for $z=g/y$ differs by $O_u(y^2)$ from the limiting minimum, since $\sinh(yz)/y=z+O(y^2)$, $\cosh(yz)=1+O(y^2)$ and the denominators stay positive. The return map has the same order of error. Local strict contraction of the limiting return and opposite signs of displacement on either side give a perturbed periodic solution $W_y=W+O_u(y^2)$. Angular comparison, the periodic controls and the winding argument show that $g=yW_y(\phi)$ and its interior in the disc are reachable. The two equal arms at angle zero can realize the target for $y=2\gamma/W(0)-C_u\gamma^3$ with sufficiently large $C_u$.

Conversely the necessary one-arm inequality and $\sinh g_\gamma=O(\gamma)$ give $g\le g_\gamma-c\phi^2/\gamma$ by the mean value theorem. The radial bound gives $g\ge y(W(0)-C_u|\phi|-C_u y^2)$. Completing the square and using $y=O(\gamma)$ yields $yW(0)\le g_\gamma+O_u(\gamma^3)$, as required.

## Diverging detunings at weak coupling

The large-detuning expansion must be uniform down to $y=0$. Put $\epsilon=1/u$, $C=\sqrt{1+k^2y^2}$ and $q=(g-g_0)/y$. The minimum equation is

$$
q'=\epsilon\min\left\{\frac1{1+\epsilon},
\frac{1-F_y(q)\sin\phi}{1+\epsilon H_y(q)\cos\phi},
\frac{1+F_y(q)\sin\phi}{1-\epsilon H_y(q)\cos\phi}\right\}
$$

with $F_y(q)=\sinh(g_0+yq)/y$, $H_y(q)=\cosh(g_0+yq)$. These functions extend smoothly to $0\le y\le1$ near $q=0$, with $F_0=k+q$. At zero in $q$ the values are $k,C$, the first derivatives $C,ky^2$ and $F_y''(0)=ky^2$. The return displacement starts at $\epsilon(\pi-2F_y(q))$. Outside switching intervals of total length $O(\epsilon)$ the derivative of the field is $-\epsilon F_y'(q)|\sin\phi|+O(\epsilon^2)$. This gives a uniform contraction gap at least $c\epsilon$ and a periodic boundary with derivative $O(\epsilon)$.

For clarity write $p=\phi-k+k\cos\phi$, $Q=(\phi-k)\cos\phi-2\sin\phi+k$. With trial function $q=\epsilon p+\epsilon^2(d+CQ)$, the third-order integrand after removing $-Cd\sin\phi$ on the smooth branch is

$$
-C^2Q\sin\phi-\tfrac12ky^2p^2\sin\phi+
[C^2\sin\phi-ky^2(1-k\sin\phi)]p\cos\phi+
C^2(1-k\sin\phi)\cos^2\phi.
$$

Near $\phi=\epsilon t$ the correction is the integral of $-[\max(|kt+C|,1)-\operatorname{sgn}(t)(kt+C)]$, equal to $-(C^2+1)/k$ as in the moving-switch calculation. The four integrals there give $2Cd=C^2k+ky^2(4-5k^2/3)-(C^2+1)/k$. Consequently

$$
q_\epsilon(0)=d(y)\epsilon^2+O(\epsilon^3),\qquad
d(y)=\frac{k-2/k+k(3-2k^2/3)y^2}{2\sqrt{1+k^2y^2}} .
$$

The residual is $O(\epsilon^2)$ on the switching length $O(\epsilon)$ and $O(\epsilon^3)$ elsewhere. The actual trajectory error on a period is $O(\epsilon^3)$ and re-entry into the displacement integral costs $O(\epsilon^4)$ by the $O(\epsilon)$ Lipschitz constant. The three scaled branches have uniform first-order approximations with second-order errors inside the switch. This contributes only $O(\epsilon^4)$ after integration and multiplication by $\epsilon$. Division by the uniform contraction gap proves the stated remainder. In particular $d(y)$ is bounded below by a positive constant. At $y=0$ the limiting periodic solution gives $W(0)=k+(k-2/k)/(2u^2)+O(u^{-3})$.

Now the distinguished arm of any counterexample must satisfy

$$
g\ge g_0+cy\epsilon^2-C_1y\epsilon|\phi|,\qquad
g\le g_0-c_2\phi^2/y.
$$

The first bound follows from the boundary derivative. The second uses $\cosh g\le\cosh g_0\cos\phi$ and $\sinh g_0=ky$. Completing the square yields $cy\epsilon^2\le C_2 y^3\epsilon^2$, impossible as $y\to0$. Bounded and diverging detunings are both excluded. Compactness at fixed finite detuning and positive height gives strict loss for the supremum there. The moving-carrier construction realizes the limiting global coefficient. Maximizing lattice sequences must have $\Re z\to0$ and $|\Re z|/w\to\infty$ by the noncentral bound and compactness at finite detuning.

At $u=2$ the switch calculation gives $W(0)\approx1.60245617$ and slope about 1.24808406. Numerical integration on the real ray at $\gamma=0.02,0.005$ gives $y/\gamma$ about 1.24851155 and 1.24811077 respectively.

## References

1. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
2. [S. Longhi. Spectral singularities in a non-Hermitian Friedrichs-Fano-Anderson model](https://arxiv.org/abs/1001.0964)
3. [Wencai Liu. Criteria for embedded eigenvalues for discrete Schrödinger operators](https://arxiv.org/abs/1805.02817)
4. [Chiu-Yen Kao, Braxton Osting. Extremal Spectral Gaps for Periodic Schrödinger Operators](https://arxiv.org/abs/1805.04210)
