# The coefficient throughout the subcritical regime

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-100 · First edition

## Abstract

For every fixed coupling between zero and one, the optimal coefficient is 4γ/[π(1 − γ²)]. A computer-assisted single-arm bound gives strict loss at every finite detuning. Maximizing carriers approach the band centre with diverging rescaled detuning.

## Setting and related work

Arlinskii and Tsekanovskii and Longhi study boundary impurities. Liu treats rational carrier effects for embedded eigenvalues. Kao and Osting study a related optimization for self-adjoint periodic spectral gaps. The objective here is a complex eigenvalue height with two independently controlled arms.

## Contents

- [Reduction to two half-lines](#reduction-to-two-half-lines)
- [Fixed subcritical coupling](#fixed-subcritical-coupling)
- [Compactness and loss of dependence on the tail](#compactness-and-loss-of-dependence-on-the-tail)
- [Carriers away from the central scale](#carriers-away-from-the-central-scale)
- [The continuous control problem at the centre](#the-continuous-control-problem-at-the-centre)
- [The rotating boundary](#the-rotating-boundary)
- [A sharp bound uniform in detuning](#a-sharp-bound-uniform-in-detuning)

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

## A sharp bound uniform in detuning

For every fixed $0<\gamma<1$,

$$
\lim_{w\downarrow0} M(2w,\gamma)/w=\frac{4\gamma}{\pi(1-\gamma^2)} .
$$

Every maximizing sequence in the centred potential convention satisfies $\Re z\to0$ and $|\Re z|/w\to\infty$. The sign construction with $k_w=\pi/2+\sqrt w$ attains the coefficient in the limit. The remaining argument is a computer-assisted proof of the upper bound at every finite detuning. Its complete integer verification is included.

### Reduction to a single arm

For $S=e^{-g+i\phi}$ set $h=2\operatorname{artanh}S$. The endpoint condition is $(h_L+h_R)/2=\kappa=-\log\gamma$ since $|\Im h|<\pi/2$. At least one arm has $\Re h\ge\kappa$. We prove for every finite $u=\Re\xi$ and $y=\Im\xi>0$ that

$$
y|\sinh(\Re h)|<2/\pi .
$$

This excludes the claimed coefficient at finite detuning since $\sinh\kappa=(1-\gamma^2)/(2\gamma)$. The remaining carrier bounds, compactness and construction above give the theorem. The single-arm constant is sharp as a supremum. For fixed $y$ the rotating boundary proved above tends to $g=\operatorname{arsinh}(\pi y/2)$ at angle zero, where $\sinh(\Re h)=1/\sinh g$.

In the following calculation write $k=\pi/2$, $K=1/k$, $A_0=\sqrt{1+k^2y^2}$, $d=1/A_0$, $m=1-d^2$, $v=|u|/A_0$ and $\rho=\sinh g/(ky)$. Set $C(\rho)=\sqrt{d^2+m\rho^2}$. Use conjugation to take $u\ge0$ and multiply backward time by $A_0$. The equations become

$$
\dot\rho=C(\rho)(K-b\rho\sin\phi),\qquad
\dot\phi=v-da+bC(\rho)\cos\phi .
$$

Since $\tanh(\Re h)=\cos\phi/\cosh g$, the desired bound is equivalent to $\rho^2-1+\sin^2\phi/m>0$, or $C(\rho)>|\cos\phi|$. Physical parameters have $0<d<1$. The certificate includes limiting parameter faces where needed. A free deep tail has $S=0$, corresponding to infinite $\rho$.

For a positive $\pi$-periodic lower barrier $f$, minimize $\dot\rho-f'\dot\phi$ at $\rho=f$ over $|a|+|b|\le1$. For $p=f'$ the sufficient inequalities are

$$
\frac{vp+d|p|}{C(f)}\le K,\qquad
\frac{vp}{C(f)}+|f\sin\phi+p\cos\phi|\le K .
$$

Strict margins prevent a downward crossing. At a corner both one-sided slopes suffice, including intervals of residence where the angular derivative vanishes almost everywhere. At a zero of $S$ the trajectory returns to the interior in disc coordinates. Apply comparison first with free terminal data and then use the half-line limit. For each fixed physical parameter the strict phase margin is uniform over all angles.

### Piecewise linear barriers for $0\le v\le2$

Cover $[0,1]\times[0,2]$ in $(d,v)$ by closed rectangles. Each has a candidate cyclic row on the mesh $j\pi/N$ with even $N$ and node heights of denominator $10^9$. Floating-point relaxation and preliminary tests only propose candidates and subdivisions. The final tests use integer intervals rounded outwards on a grid of denominator $10\cdot2^{70}$. Sorted vertical slabs verify exact coverage without interior overlap. Endpoints of the slab tests are dyadic, and both closed sides cover shared edges.

For each segment the range of $d^2+(1-d^2)f^2$ is bounded using the endpoint values of $f$ and $d^2$. For $vp$ use the appropriate endpoint of $v$ according to the slope sign. The derivative of $f\sin\phi+p\cos\phi$ is $f\cos\phi$ and $\pi/2$ is a node, so the absolute maximum occurs at a segment endpoint. The phase test uses the smaller endpoint sine, the smaller height and the lower endpoint of $d$ to bound $f^2-1+\sin^2\phi/(1-d^2)$ from below. The program checks positivity of the heights and both margins. Machin's formula and alternating series bound $\pi$, sine and cosine. The calculation gives 2390 rectangles and 1524992 angular segments, with minimum comparison slack above $2.1199\cdot10^{-5}$ and phase slack above 0.0083312.

### An angular return for $v\ge2$

Set $e=1/v$. When $eC<1$, every angular velocity is positive. Taking the smallest angular derivative gives

$$
\rho'=eC\min\left\{\frac{K}{1+ed},
\frac{K-\rho\sin\phi}{1+eC\cos\phi},
\frac{K+\rho\sin\phi}{1-eC\cos\phi}\right\}.
$$

Start at $\rho(0)=1+e^2c$ with $c=K^2m/2+1/32-7me/32$. We certify a positive return difference and the phase bound over the entire arc. Repeat the arc with a downward jump every $\pi$. Scalar comparison holds on the continuous pieces, whose field is a minimum of locally Lipschitz fields. Along the vertical seam the angular velocities point to the right because $C$ is increasing in the radius and $eC<1$ at the larger endpoint. Thus the jump cannot allow escape.

Write $S_\phi=\sin\phi$, $J=\cos\phi$, $H=K-S_\phi$. Define

$$
\begin{gathered}
A=K\phi+J-1,\qquad
B=c+mA^2/2+(K\phi-1)J-2KS_\phi+1,
\\
B'=mAH-AS_\phi-HJ .
\end{gathered}
$$

Use the exact substitution

$$
\rho=1+eA+e^2B+e^3Z,\qquad Y=B+eZ,\qquad X=A+eY,
$$

$$
T=mY+\frac{md^2X^2}{C+1+meX},\qquad U=mA+eT .
$$

Here $C^2=(1+meX)^2+md^2e^2X^2$, so $C=1+eU$. Substituting into the second branch gives exactly

$$
Z'=R=\frac{TH-YS_\phi-UXS_\phi-HUJ-B'CJ}{1+eCJ}.
$$

We have $Z(0)=0$, $A(0)=A(\pi)=0$ and $B(0)=B(\pi)=c$. The return difference is $e^3 Z(\pi)$.

### Treatment of switching

Put $\ell=5/2$ and $\operatorname{sinc}x=\sin x/x$ with value one at zero. On the first part $\phi=es$ for $0\le s\le\ell$ use $dZ/ds=eR$. Here $e\ell\le1.25<\pi/2$, $C\ge d$ and the enclosure verifies $\rho>1/2$. The second branch beats the third. Comparing with the first amounts to $(1+ed)\rho\sin\phi+eKC\cos\phi\ge eKd$, which follows from $\sin\phi\ge1-\cos\phi$ and $(1+ed)\rho>eKd$.

In the middle use $\phi=e\ell+(\pi-2e\ell)x$, $0\le x\le1$, so $dZ/dx=(\pi-2e\ell)R$. Here $\sin\phi/e\ge\ell\operatorname{sinc}(e\ell)$. Each step checks $(1+ed)\rho\ell\operatorname{sinc}(e\ell)>K(d+C)$. Because $eC<1$, this also implies $\rho\sin\phi/e>KC$. Both comparisons therefore select the second branch.

On the final arc take $\phi=\pi-es$, $s$ decreasing from $\ell$ to zero. Put $j=\cos(es)$, $b_s=s\operatorname{sinc}(es)$. Subtracting the competing fractions gives

$$
\frac{dZ}{d(-s)}=eR-\max\left\{0,
\frac{C[K(d+Cj)-(1+ed)\rho b_s]}{(1-eCj)(1+ed)},
\frac{2C[KCj-\rho b_s]}{1-e^2C^2j^2}\right\}.
$$

This retains switches inside a parameter box. All rescaled fields extend to $e=0$, so the calculation covers the closed rectangle including that face. Only $e>0$ is used for strictly positive unscaled return.

### The phase margin

Let $G=e^{-2}(\rho^2-1+\sin^2\phi/m)$, with $e^{-2}$ the reciprocal square of the parameter. Use $m_*=\max(1/32,\sup m)$ in place of $m$ in the last denominator for a lower bound. On an end arc $\sin\phi/e=b_s$ and $A/e$ equals $Ks-es^2\operatorname{sinc}^2(es/2)/2$ or its negative. Hence

$$
G\ge(2+eX)(A/e+Y)+b_s^2/m_* .
$$

In the middle $|A|\le K\sin\phi$. Indeed on the first half $A$ is concave and vanishes at both ends, and $(K\sin\phi-A)'=\sin\phi-K(1-\cos\phi)\ge0$. Use reflection on the other half. For $b=\sin\phi/e$ this gives

$$
G\ge b^2/m_*-(2+eX)Kb+(2+eX)Y,\qquad b\ge\ell\operatorname{sinc}(e\ell).
$$

Use the upper coefficient of the negative linear term, check monotonicity to the right of the chosen lower endpoint and substitute that endpoint. When the parameter box stays sufficiently far from zero a direct enclosure gives another lower bound, and the larger valid bound is used.

### Validated integration

Quantities are represented as $x_0+x_dp+x_eq+x_t t+[-r,r]$ with shared variables of modulus at most one for the two parameters and the time within a step. Coefficients and radii are integer multiples of $2^{-64}$. Product errors include the four coefficient rounding errors and $|x_0|r_y+|y_0|r_x+\operatorname{rad}(x)\operatorname{rad}(y)$ where the radius sums the absolute linear coefficients and remainder. For composition use a first-order Taylor expansion with a second-derivative bound over the entire range. Integer square roots give outward bounds. Sine and cosine at the centre use 17 updates after their initial terms for arguments of modulus at most 3.2. The next terms are each below $2^{-64}$. For sinc and its derivative use 12 updates on arguments of modulus at most 1.2525, with next terms again below $2^{-64}$. The second derivative has modulus at most $1/3$ by integrating $\cos(tx)$ over $0\le t\le1$. Reported intermediate endpoints are rounded outwards to the $2^{-32}$ grid.

Each of the three pieces has 128 equal steps in the primary calculation. On a step of length $h$ first enclose the derivative throughout $|Z-Z_n|\le6h$ or, if needed, $32h$. A strict bound below the chosen speed guarantees containment by first exit. If the derivative enclosure is $[a,b]$ with midpoint $\mu$, use the refined tube

$$
Z_n+h(1+t)\mu/2+[-h(b-a)/2,h(b-a)/2].
$$

The implementation adds a small dyadic enlargement. Re-evaluate the field and phase on this entire tube. The time coefficient integrates to zero. Retain the two shared parameter coefficients and the full remainder. A failed sign, tube, denominator, branch, phase or return check triggers subdivision or failure. No interpolation between parameter boxes is used.

The primary calculation visits 463 rectangles with 232 terminal rectangles and maximum depth 10. It gives $0.88172<\rho<1.09916$, $Z(\pi)>0.00010899$ and $G>0.00062928$. With $c=K^2m/2+9/256-15me/64$, $\ell=9/4$ and 256 steps per part the second calculation gives 158 terminal rectangles, $Z(\pi)>0.0020799$ and $G>0.0012541$. The arithmetic routines are shared. A numerical integration of the original three-branch equation at 20 parameter points checks the return enclosures, using the limiting coefficient at $e=0$. The two rigorous parameter ranges meet at $v=2$, completing the proof.

## References

1. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
2. [S. Longhi. Spectral singularities in a non-Hermitian Friedrichs-Fano-Anderson model](https://arxiv.org/abs/1001.0964)
3. [Wencai Liu. Criteria for embedded eigenvalues for discrete Schrödinger operators](https://arxiv.org/abs/1805.02817)
4. [Chiu-Yen Kao, Braxton Osting. Extremal Spectral Gaps for Periodic Schrödinger Operators](https://arxiv.org/abs/1805.04210)
