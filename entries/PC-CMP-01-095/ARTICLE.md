# A crossover at the critical bond

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-095 · First edition

## Abstract

A convex support condition defines a continuous crossover function. The convergence is uniform for bounded scaled offsets. Direct lattice estimates determine both outer regimes as the coupling and half-width vary together.

## Setting and related work

The free threshold is in Arlinskii and Tsekanovskii, Example 4.6. Longhi studies the semi-infinite chain with an imaginary boundary impurity. The simultaneous variation of coupling and potential width is treated here through the surface functions.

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

## The two tails of the crossover function

For $k\to+\infty$,

$$
C(-k)\sim\frac2{\pi k},\qquad
C(k)=2k+\frac1{2k^3}+O(k^{-7}).
$$

For the first estimate use the vertical support. The integral of $e^{-t}|\sin(ut)|$ is at most $2/\pi$, since the absolutely convergent cosine series of $|\sin x|$ has constant term $2/\pi$ and coefficients $-4/(\pi(4j^2-1))$ at frequency $2j$. The exponential average of each cosine is $1/(1+4j^2u^2)>0$. Thus $kY+Y^2/2\le2/\pi$. Conversely take $u=k$. Grouping the support integral into intervals of length $\pi/u$ shows uniform convergence to $2/\pi$ in every direction, because the weight varies relatively by $O(1/u)$ in a period. Hence $Z_k$ contains the disc of radius $2/\pi-\varepsilon$ for large $k$. The target at $Y=(2/\pi-2\varepsilon)/k$ lies in this disc for fixed small $\varepsilon>0$ and large $k$.

For positive offset $k$, the real part imposes $u\le2/Y^2$. The vertical support is at most $u$ since $|\sin(ut)|\le ut$. Consequently $Y-2k\le4/Y^3$. The explicit alternating lower bound $Y_0$ exceeds $2k$ and expands to $2k+1/(2k^3)+O(k^{-7})$, proving the result.

## Joint approach from below

Suppose $\delta=1-\gamma\downarrow0$ and $w=o(\delta^2)$. Then

$$
M(2w,\gamma)\sim\frac{2w}{\pi\delta}.
$$

Set $s=w/\delta$. For candidates with $y=\Im z\ge cs$ the resolvent bound gives $|1-i\gamma r|=O(w/y)=O(\delta)$, hence $|z|=O(\delta)$. Write $2\arcsin(z/2)=\alpha+i\beta$. Then $|\alpha|=O(\delta)$ and $\beta/y\to1$ uniformly by analyticity and reality on the real interval. The two Born expansions have errors $O(\delta^2)$ and the two surface functions differ by $O(\delta)$. Their product fixes their mean to $-i/\gamma+O(\delta^2)$. With $f_j=(-1)^j(V_j^L+V_j^R)/(2w)$ this gives

$$
z/2+i\delta=w\sum_{j\ge0}f_j e^{(-\beta+i\alpha)(j+1)}+O(\delta^2).
$$

The imaginary part yields the upper bound. Indeed $\beta\sum_{j\ge1}e^{-\beta j}|\sin(\alpha j)|$ differs from the corresponding integral by $O(\beta+|\alpha|)$ by summing variations on unit intervals. The integral is at most $2/\pi$ by the preceding Fourier argument. Absorb the $O(\delta^2)$ term into $\delta(1+O(\delta))$ before multiplying by $\beta/w$. This gives $\limsup\delta M/w\le2/\pi$ for maximizing sequences of this scale.

For a matching construction take $a=\sqrt w$, $x_0=2\sin(a/2)$ and identical potentials

$$
V_j=w(-1)^j\operatorname{sgn}\sin(a(j+1))
$$

with either sign at zeros. Put $z=x_0+s\xi$. Now $s\ll a\ll\delta$, with both ratios tending to zero. On compact subsets of $\Im\xi>0$ we have $2\arcsin(z/2)=a+s\xi(1+o(1))$ and $r+i=o(\delta)$. In the Born sum the fast function $e^{ix}\operatorname{sgn}\sin x$ has mean $2i/\pi$. Grouping in full periods gives quadrature error $O(a)$ by bounded variation and slow-weight error $O(s/a)$ per unit of bounded slow time $s(j+1)$. The exponential tail is uniformly small after truncation. Since $\int_0^\infty e^{i\xi t}\,dt=i/\xi$,

$$
(m_V+i/\gamma)/\delta\longrightarrow i+2/(\pi\xi).
$$

The simple upper zero at $2i/\pi$ gives the lower bound by Rouché's theorem. In particular the maximizing roots do lie in the scale used for the upper estimate.

## Joint approach from above

Suppose $\delta=\gamma-1\downarrow0$ and $w=o(\delta^2)$. With $\tau=\gamma-\gamma^{-1}$,

$$
M(2w,\gamma)=\tau+\frac{4w^2}{\tau^3}+O(w^4/\delta^7).
$$

Take a circle of radius $c\delta$ about $i\tau$ contained in $\Im z\ge\tau/2$. On and outside the circle in that region $|1-i\gamma r|\ge c'\delta$. Near energy zero use $z-i\tau=(r-r_0)(1-1/(rr_0))$ with $r_0=-i/\gamma$, since $|r|$ stays bounded below there. Elsewhere the denominator is uniformly separated from zero, as $r$ near $-i$ forces $z$ near zero. The other denominator has real part at least one. The free resolvent norm is thus $O(\delta^{-2})$.

For every fixed normalized real pair of profiles the circle still isolates a simple eigenvalue when the complex amplitude satisfies $|w|\le c''\delta^2$, by continuity of the Riesz projection and the resolvent bound. The continuation stays within $c\delta$ of its initial value. Cauchy's estimates for its displacement give coefficient bounds $C\delta(C'/\delta^2)^j$. The imaginary part for real amplitude has only even orders. The optimized quadratic term computed above is $4/\tau^3$, attained by alternation. The remaining series is uniformly $O(w^4/\delta^7)$. These joint estimates follow on the lattice without interchanging the two limiting operations.

### Numerical examples

At offsets $-2,-1,-1/2,0,1/2,1,2$ the sampled support inequalities give approximate values 0.2932, 0.4940, 0.7002, 1.0452, 1.5698, 2.2721 and 4.0582. They illustrate the crossover and are not interval enclosures. A separate computation at $w=\delta^4$ uses finite prefixes of the sign construction followed by an exactly free half-line. The ratios $\delta\Im z/w$ are about 0.6086, 0.6232 and 0.6301 for $\delta=0.08,0.04,0.02$, respectively. The final comparison evaluates the explicit two-period root.

## References

1. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
2. [S. Longhi. Spectral singularities in a non-Hermitian Friedrichs-Fano-Anderson model](https://arxiv.org/abs/1001.0964)
