# A variational problem on two half-chains

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-094 · First edition

## Abstract

The maximal height has a limit described by two independent half-line surface functions. We give the critical variational constant, the supercritical quadratic correction, bounds of linear order at fixed subcritical coupling and an expansion through inverse fourth order for large potential width.

## Setting and related work

Arlinskii and Tsekanovskii give the free half-line threshold in Example 4.6. Longhi studies spectral singularities at a boundary impurity. The optimization here includes independent real potentials on the two sides.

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

## Supercritical perturbation

Fix $\gamma>1$. For bounded real profiles $|v_j^\sigma|\le1$ on arms $\sigma=L,R$, take the potentials $wv_j^\sigma$. In $\Im z\ge\tau/2$ the free operator has bounded resolvent off any fixed neighbourhood of $i\tau$, by the rank-one resolvent formula and decay at infinity. A small circle around this simple eigenvalue thus gives a unique analytic continuation for small complex $w$, with radius and remainder bounds uniform in both profiles.

Put $s=\gamma^{-2}$, expand $z=i\tau+wz_1+w^2z_2+\cdots$ and denote the arm average by an overbar on real quantities. For

$$
X_n^\sigma=\sum_{l\ge0}(-s)^l(z_1-v_{n+l}^\sigma)
$$

the reciprocal surface function at site $n$ has first coefficient $X_n^\sigma$. Indeed the recurrence $m_n=(z-wv_n-m_{n+1})^{-1}$ starts at $-i\sqrt s$ in order zero. The next coefficients are $sX_n$ and $s(z_2-m_{n+1,2})+i s^{3/2}X_n^2$. The product of the endpoint reciprocals is $-\gamma^2$, giving $X_0^L=-X_0^R$ and $z_1=(1+s)\sum_{j\ge0}(-s)^j\overline v_j$ real. Iterating the second coefficient and comparing the product gives

$$
\Im z_2=(1+s)\left(s^{3/2}\sum_{n\ge1}(-s)^{n-1}\overline{X_n^2}
-\frac{\sqrt s}2(X_0^L)^2\right).
$$

We have $|X_n|\le2/(1-s)$ by the formula for $z_1$. Keeping only odd $n$ gives $\Im z_2\le4s^{3/2}/(1-s)^3=4/\tau^3$. Taking both profiles $v_j=(-1)^j$ makes all even $X_n$ zero and all odd ones $2/(1-s)$. For real $w$ complex conjugation followed by negation and the same alternating change of signs on both arms gives $z(-w)=-\overline{z(w)}$. The imaginary part is even. Therefore

$$
M(2w,\gamma)=\tau+4w^2/\tau^3+O_\gamma(w^4).
$$

For reference, the two-period profile has a candidate root satisfying

$$
z^2-i\tau z-w^2-iw(\gamma+\gamma^{-1})=0.
$$

This follows by applying the two-step transfer to $(1,i\gamma)^{\mathsf T}$. For a root with positive imaginary part and period multiplier $\rho$, summing the two eigenvalue equations against the conjugate components gives $\gamma(1-|\rho|^2)=\Im z\,(1+|\psi_1|^2)$ with $\psi_0=1$. Thus $|\rho|<1$. In particular the relevant root is a genuine eigenvalue.

## Critical scaling

At $\gamma=1$ the two-period solution gives $\Im z\sim\sqrt w$. Write $\eta=\sqrt w$. For any competing root with $y=\Im z\ge c\eta$ the free rank-one resolvent formula on the two channels gives the bound

$$
y^{-1}\left(1+\frac{\gamma}{\min_{\pm}|1\pm i\gamma r|}\right)
$$

on the norm away from free eigenvalues, since $\|(z-J)^{-1}e_0\|^2=-\Im r/y\le1/y$. An eigenvalue after a perturbation of norm at most $w$ requires that bound to be at least $1/w$. The denominator with the plus sign has real part at least one. Thus $|1-i\gamma r|=O_c(\eta)$, also true at a free eigenvalue. For $\gamma=1+O(\eta)$ this implies $r=-i+O_c(\eta)$ and $|z|=O_c(\eta)$ from $z=r+r^{-1}$, uniformly for bounded scaled offsets.

For actual potentials $|V_j|\le w$ the free kernel from zero to $j$ is $r^{j+1}$ by the recurrence. The Neumann expansion gives

$$
m_V=r+\sum_{j\ge0}r^{2j+2} V_j+O(w^2/y^2)
$$

when $w/y$ is small. The remainder uses the preceding endpoint norm bound on each side of the interior resolvent. Set $z=\eta\zeta$. On $j\eta\le t<(j+1)\eta$ put $f_\eta(t)=(-1)^j(V_j^L+V_j^R)/(2w)$. For $\gamma=1+\kappa\eta+o(\eta)$ with bounded $\kappa$, the product equation implies

$$
\zeta/2-i\kappa-\int_0^\infty f_\eta(t)e^{i\zeta t}\,dt=o(1).
$$

Indeed $r=-i\exp(i\arcsin(z/2))$ near zero on the upper side, and both surface functions differ from $-i$ by $O(\eta)$. The mean surface value is $-i/\gamma+O(\eta^2)$ at a root. The Riemann approximation is uniform on compact subsets of the upper half-plane by truncation and exponential decay. Weak-star compactness in the unit ball of real $L^\infty$, sequential here by separability of $L^1$, gives a limiting $f$ with $|f|\le1$.

Conversely, use the cell averages of any such $f$, multiplied by $w(-1)^j$, on both arms. Then $(m_V+i/\gamma)/\eta$ converges locally uniformly to the left side with $f$ in place of $f_\eta$. The limiting analytic function is nonzero at sufficiently high imaginary arguments. Rouché's theorem approximates every upper zero. Thus equal arms suffice for this leading-order optimization even though the upper bound allows independent choices.

### The convex set at a given frequency

Write $Y=\Im\zeta>0$, $u=\Re\zeta/Y$, and rescale the integration variable by $Y$. Negating the potentials and reflecting the real part permits $u\ge0$. The criterion becomes

$$
\frac{Y^2}2(u+i)-i\kappa Y\in Z_u,\qquad
Z_u=\left\{\int_0^\infty f(t)e^{-t+iut}\,dt : f\text{ real measurable},\ |f|\le1\right\}.
$$

The set is compact, convex and centrally symmetric. Its support function is $H_u(\phi)=\int_0^\infty e^{-t}|\cos(ut-\phi)|\,dt$. For $u>0$ and $-\pi/2\le\phi\le\pi/2$ integration between successive zeros and summation of a geometric series give

$$
H_u(\phi)=\frac{\cos\phi+u\sin\phi+2u e^{-(\phi+\pi/2)/u}/(1-e^{-\pi/u})}{1+u^2}.
$$

Extend by period $\pi$. At $u=0$ use $|\cos\phi|$. Denote the largest feasible $Y$ over $u\ge0$ by $C(\kappa)$. The constant control $f=1$ before rescaling gives $\zeta^2/2-i\kappa\zeta=i$, whence

$$
C(\kappa)\ge Y_0=\kappa+\sqrt{(\sqrt{\kappa^4+4}+\kappa^2)/2}>0.
$$

The real and imaginary coordinates imply $uY^2\le2$ and $|Y^2/2-\kappa Y|\le1$. Thus the maximum exists by compactness and continuity of the support inequalities. The same compactness proves upper semicontinuity in $\kappa$. Holding the optimizing control fixed and using Rouché's theorem on small circles proves lower semicontinuity. The subsequence argument above now yields, uniformly over compact $\kappa$ intervals,

$$
M(2w,1+\kappa\sqrt w)/\sqrt w\longrightarrow C(\kappa).
$$

### The central constant

At $\kappa=0$ the criterion yields $C_\star=C(0)$ with

$$
C_\star^2=2\sup_{u>0}\inf_{u\cos\phi+\sin\phi>0}
\frac{H_u(\phi)}{u\cos\phi+\sin\phi}.
$$

Equivalently the inner infimum is the minimum over $\ell\in\mathbb R$ of the integral of $e^{-t}|(1+u\ell)\sin(ut)-\ell\cos(ut)|$. This normalizes the supporting functional to take value one on $u+i$. A vertical normal and a normal along $u+i$ bound it above by $\min(u,1/\sqrt{1+u^2})$. At $u=1$ take $f(t)=\operatorname{sgn}(\sin t)$. Its integral is $(1+i)\coth(\pi/2)/2$. Hence $C_\star\ge\sqrt{\coth(\pi/2)}>1$, whereas the simple period-two profile gives one.

A supporting normal at the maximizing boundary point gives $f(t)=\operatorname{sgn}\cos(ut-\phi)$ almost everywhere since the integrand functional has a unique maximizing sign off its discrete zero set. Undoing the height rescaling and rounding the period to the nearest integer to $2\pi/(\eta u C_\star)$ gives two-valued profiles after multiplication by $(-1)^j$. Their step functions converge on every fixed interval except at sign boundaries, which suffices by the integral limit. A repeated sign pattern of odd length may require twice that length after multiplication.

Numerical optimization gives $u\approx1.01546$ and $C_\star\approx1.045165$. An independent angular grid gives estimates of 1.045118 and 1.045294 for the lower and upper approximations. For the upper calculation take one trial support direction per interval in $0.5\le u\le1.7$, adding the half-width to the numerator and subtracting it from the denominator. Both Lipschitz constants are at most one by integration. Outside this range use the two analytic bounds above. For the lower calculation at $u=1.01546$ maximize the reciprocal ratio over angles, using Lipschitz constants one for the support and 1.45 for the denominator. The program adds a numerical margin to each grid estimate. Its floating-point results are illustrative. The variational formula specifies the exact constant.

## Large potential width

For fixed $\gamma>0$, as $W\to\infty$,

$$
M(W,\gamma)=\gamma-\gamma/W^2+\gamma^3/W^4+O_\gamma(W^{-6}).
$$

Translate to $[0,W]$. Use endpoint zero and all subsequent sites $W$ on both arms. Then $\psi_n=r^n$ with $r=(i\gamma-W)^{-1}$ and $z=i\gamma+r$ gives a square-summable mode if $W^2+\gamma^2>1$. Its height is $y_0=\gamma-\gamma/(W^2+\gamma^2)$.

Consider any candidate $z=x+iy$ with $y\ge y_0$. Normalize the two endpoint squares in modulus to sum to one and let $t^2$ be the total remaining mass. The imaginary part of the eigenvalue equation gives $y\le\gamma/(1+t^2)$, so $t^2\le1/(W^2+\gamma^2-1)$. Taking real parts only in the endpoint equations gives $-t\le x\le W+t$. For a tail operator $H$ the tail mass per unit endpoint mass is $\langle e_1,((H-x)^2+y^2)^{-1}e_1\rangle$. Compression to the first two sites before inversion gives a lower bound by the Schur complement, namely

$$
\left(A^2+1+y^2-\frac{(A+D)^2}{D^2+2+y^2}\right)^{-1},\qquad
A=v_1-x,\quad D=v_2-x.
$$

If $|A|\le W-2/W$ the denominator is at most $W^2+y^2-1$ for large $W$. Otherwise reflect the variables if needed so $A>0$, whence $-t\le x\le2/W$ and $-2/W\le D\le W+t$. The quotient being subtracted has no interior minimum there, since $A+D>0$ and its derivative has sign $2+y^2-AD$. At the left endpoint its size is of order $W^2$ and at the right it is at least $4-O_\gamma(W^{-2})$. Also $A^2\le W^2+2+O_\gamma(W^{-2})$. Summing the two weighted estimates gives $t^2\ge(W^2+\gamma^2-1+O_\gamma(W^{-2}))^{-1}$. The height bound now gives $M=y_0+O_\gamma(W^{-6})$.

This constant-tail profile is never exactly maximizing when $W,\gamma>0$ and $|r|<1$. The derivative of its simple eigenvalue when both copies of site $n$ change together is $(1-r^2)r^{2n}$ by the complex symmetric eigenvector formula using the transpose and the sum of the geometric series. The argument of $r^2$ is $2\arctan(\gamma/W)$ modulo $2\pi$, strictly between zero and $\pi$. Irrational rotation is dense, and a rational rotation has period at least three with equally spaced points. Some $n\ge1$ has derivative with negative imaginary part, so reducing that site slightly increases the height. At $W=\gamma=1$, $n=3$ gives $-1/16-i/8$.

## References

1. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
2. [S. Longhi. Spectral singularities in a non-Hermitian Friedrichs-Fano-Anderson model](https://arxiv.org/abs/1001.0964)
