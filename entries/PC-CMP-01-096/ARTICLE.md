# The band centre in the weak-potential limit

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-096 · First edition

## Abstract

At fixed subcritical coupling the leading coefficient exists. It is the supremum of a countable family of two-arm transfer problems. Detunings diverging on the weak-potential scale have a sharp explicit coefficient, with strict loss at every fixed noncentral carrier.

## Setting and related work

Arlinskii and Tsekanovskii and Longhi give the free and boundary-impurity settings. Liu treats rational frequencies and sign potentials for embedded eigenvalues. The averaging and the controlled two-arm reduction here concern a different complex root condition.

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

For $\gamma=0.6$ the two numerical target heights are about 1.1936621 in the moving-carrier example and 0.5487234 for this particular central profile. With $w=0.0000625$ the finite prefixes continued by an exactly free tail give about 1.1934641 and 0.5487259. These are roots for constructed profiles.

## References

1. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
2. [S. Longhi. Spectral singularities in a non-Hermitian Friedrichs-Fano-Anderson model](https://arxiv.org/abs/1001.0964)
3. [Wencai Liu. Criteria for embedded eigenvalues for discrete Schrödinger operators](https://arxiv.org/abs/1805.02817)
