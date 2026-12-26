# The first departure from alternation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-105 · First edition

## Abstract

Every optimizer departs from the common alternating profile within bounded distance of the first predicted phase crossing. The excess height has matching exponential bounds with a quadratic prefactor. Independent arms and equal arms have the same leading gain.

## Setting and related work

Hetényi and Dóra study non-Hermitian hopping defects. Arlinskii and Tsekanovskii give the free half-line model. Karabash, Logachova and Verbytskyi use squared eigenfunctions in a related continuum resonance problem. The optimization and lattice estimates here concern real bounded diagonal controls.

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

## A reference state and its variations

Use $M_{\rm eq}$ for the maximum with identical arms. Write $g=\gamma+\gamma^{-1}$ and

$$
z_A=\frac{i\tau+\sqrt{4w^2-\tau^2+4iwg}}2,\qquad Y_A=\Im z_A .
$$

The alternating profile has $\psi_{2k}=\rho^k$, $\psi_{2k+1}=i\gamma\rho^{k+1}$ in the symmetric channel, where $r_1=z_A-w-i\gamma=i\gamma\rho$. These formulas work for **all** $\gamma,w>0$. Indeed the square root has positive parts $U,V$ with $U>2w$ and $|\tau|<V=2wg/U<g$, by squaring and using $g^2-\tau^2=4$. Thus $r_1$ has positive real part and negative imaginary part. The cell identity above gives decay. The bilinear norm is

$$
S_A=\sum_{n\ge0}\psi_n^2=(1-\gamma^2\rho^2)/(1-\rho^2)\ne0
$$

since both parts of $\rho$ are negative. The boundary equation fixes an eigenvector up to a scalar. A generalized vector would force $S_A=0$ by multiplication by $\psi^{\mathsf T}$. The other channel is dissipative in the opposite direction, so this is a simple upper root.

For a simple eigenvalue of a complex symmetric operator the derivative with respect to an actual diagonal entry is $\psi_j^2/D$, where $D$ is the sum of the squares over the entire state, without conjugation. Differentiate the equation and use the transposed eigenvector. For a simultaneous variation on equal arms one can use the symmetric channel alone. On the even sublattice the arguments of these derivatives advance by $\arg\rho^2$, neither zero nor $\pi$ modulo $2\pi$. The orbit is dense or has at least three equally spaced points. Some derivative therefore has negative imaginary part. Reducing that even potential slightly improves the alternating height at every positive amplitude. More generally a periodic tail at a simple optimum cannot have a nonreal squared decaying multiplier. On any nonzero residue class both signs would recur at one and the same control value. For a negative squared multiplier every such height derivative must vanish.

## The first departure

Fix $\gamma>1$ henceforth. Set

$$
\alpha=2/\tau,\qquad X=\pi/(\alpha w),\qquad D_w=s^X=\exp(-\pi\tau\log\gamma/w).
$$

After a possible simultaneous sign reversal, every maximizing pair in either problem first departs from alternation at $N=X+O_\gamma(1)$, where we take the earlier departure. Moreover

$$
c_\gamma w^2 D_w\le M_{\rm eq}(2w,\gamma)-Y_A
\le M(2w,\gamma)-Y_A\le C_\gamma w^2 D_w .
$$

All constants below may depend on the fixed coupling.

**Initial alignment.** In the second-order bound, equality requires $|X_1|=2/(1-s)$ on both arms, hence $|z_1|=c_*=(1+s)/(1-s)$. Equality in the series for $z_1$ forces a common alternating profile up to sign. Orient by $z_1\ge0$ using the symmetry above. Uniform perturbation estimates, coordinatewise continuity of the absolutely convergent coefficients and product compactness now imply that every family of optimizers converges coordinatewise to this profile.

For each arm let $\delta_j=\arg(m_j/(-i\sqrt s))$ near zero. Uniformly in the site, the expansion above gives $\delta_j=\sqrt{s}wX_j+O(w^2)$. Also

$$
X_j+X_{j+1}=\frac{2z_1}{1+s}-v_j-(1-s)\sum_{l\ge0}(-s)^l v_{j+1+l}
\ge\frac{2z_1}{1+s}-2 .
$$

Thus each step is $O(w)$ and two successive steps have sum at least $cw$ since $c_*>1+s$. With $\psi_0^L=1$ the other endpoint is $(z-wv_0^L-m_1^L)/(i\gamma)=1+O(w)$. The successive amplitude ratios are $m_j$ for $j\ge1$, so $D=2/(1+s)+O(w)$. Define the unwrapped argument

$$
\Theta_n^\sigma=\arg((\psi_0^\sigma)^2/D)+2\sum_{j=1}^n\delta_j^\sigma .
$$

For $\sin\Theta_n^\sigma\ne0$ maximization forces $v_n^\sigma=(-1)^n\operatorname{sgn}\sin\Theta_n^\sigma$. The drift bounds force exact alternation from some fixed $n_0$ through $\epsilon/w$ for small fixed $\epsilon>0$.

For the remaining finite prefix put $p_n=n\bmod 2$, $b=2s/(1-s^2)$. At the reference state the argument equals

$$
(n+p_n)\delta+\beta,\qquad
\delta=\arg(\rho/(-s))=\alpha w+O(w^3),\qquad
\beta=\arg(1/S_A)=\alpha b w+O(w^2).
$$

These follow from the radical, with $\rho(-w)=\overline{\rho(w)}$ on the local branch. For each fixed $n$ the limiting coefficient of $\Theta_n^\sigma/w$ is the same strictly positive coefficient. Indeed the first derivatives are coordinatewise continuous, including those of the normalization by a summable bound $C(j+1)r^{2j}$ for any fixed $\sqrt{s}<r<1$ after reducing the amplitude range. This proves exact alternation on the full initial segment.

**Propagation and crossing.** For profiles sharing a prefix through site $J-1$, interpolate the remaining potentials linearly. On the high branch $\sqrt s-Cw\le |m_j|\le r_w=\sqrt s+Cw<1$. Summing the eigenvalue derivatives from $J$ onwards and integrating gives root displacement $O(w r_w^{2J})$. At common energy the deep responses differ by $O(w)$ by the resolvent identity. At each shared site this difference is multiplied by the product of the two responses. Energy differentiation costs at most $(\Im z)^{-2}$. Hence, for $1\le j\le J$, the response differences along the interpolation are bounded by

$$
Cw(r_w^{2(J-j)}+r_w^{2J}).
$$

The total phase error through $J$ is $O(w)$ since $Jr_w^{2J}$ stays bounded. This also applies when one profile is the reference. A departure before $\pi/\delta-K$ contradicts the positive sine at the first changed site for sufficiently large fixed $K$, using the initial segment already established. If the prefix persists past $\lceil\pi/\delta\rceil+K+1$, a site there has negative sine while still alternating. The strict improvement above precludes an infinite unchanged pair. Thus $N=\pi/\delta+O(1)=X+O(1)$.

**Bounds.** Choose $J=\lfloor X\rfloor-L$ with $L$ a sufficiently large fixed integer. Interpolating to either optimizer gives $\Theta_J=\pi+O(w)$ throughout. The height derivatives at $n\ge J$ are bounded by $C r_w^{2n}\min(1,w(1+n-J))$. Multiply by $2w$ and sum to obtain the upper bound since $r_w^{2J}=O(D_w)$. Conversely flip an even site just beyond $\lceil\pi/\delta\rceil+K$ on both reference arms. The same prefix comparison keeps its argument between $\pi+cw$ and $\pi+Cw$ throughout for large fixed $K$. Its normalized squared amplitude in modulus is at least $c(\sqrt s-Cw)^{2n}\ge c'D_w$. Integration gives the lower bound.

The radical gives $Y_A=\tau+4w^2/\tau^3-16(\tau^2+5)w^4/\tau^7+O(w^6)$. The maximum agrees with this analytic function to every algebraic order but admits no real analytic extension across zero, by strict positivity of the difference.

## Comparing two arms

For **any** two profiles with the common prefix just used, write $f_\sigma=1/m_0^\sigma=f_A+b_\sigma$. On $|z-z_A|\le w$ the same fixed-energy propagation gives $b_\sigma=O(wD_w)$. Cauchy's estimate gives $b_\sigma'=O(D_w)$ on the half disc. The second derivative of $f_A$ stays bounded and $f_A'(z_A)=S_A\to1/(1+s)$ by differentiating the tail resolvent. The roots $Z_\sigma$ formed by duplicating one arm and the mixed root $Z$ are within $O(wD_w)$ of $z_A$. Expanding $f_\sigma(Z_\sigma)=i\gamma$ and $f_L(Z)f_R(Z)=-\gamma^2$ gives

$$
Z_\sigma=z_A-b_\sigma(z_A)/S_A+O(wD_w^2),\qquad
Z=(Z_L+Z_R)/2+O(wD_w^2).
$$

Thus $0\le M-M_{\rm eq}\le CwD_w^2$. In particular the two improvements over alternation have ratio tending to one.

## Validating a small difference

For $\gamma=2$ and identical arms the root is a fixed point of $z\mapsto w+2i+m_1(z)$ when $v_0=1$. On $\Im z\ge7/5$ its Lipschitz constant is at most $q=25/49$ by the resolvent identity. A backwards step in the tail variable has the same bound on the closed lower half-plane. With integer scale $U$, start the tail at zero beyond depth $h$ such that $q^h<1/U$. The omitted response has modulus at most $5/7$ before propagation. The rational potentials enter each denominator exactly. Truncating the two output coordinates towards zero costs less than $2/U$ per step and preserves the half-plane. The added endpoint potential costs less than $1/U$ on truncation.

The program tests a computed residual of at most $50/U$ in the sum norm on coordinates. The true Euclidean residual is then at most $(50+1+1+2/(1-q))/U<57/U$. It checks that the closed disc of radius $200/U$ stays in the strip. Since $57+200q<200$, contraction gives a unique fixed point there. Subtracting the imaginary centres with uncertainty $400/U$ in either direction encloses the gain. This argument needs no accuracy assumption on the method used to find the centres.

At $\gamma=2$, $w=1/25$, reversing site 59 on both alternating arms raises the height by approximately $1.1331086127525\times10^{-38}$. The disc computation uses $U=10^{100}$ and $h=450$. It gives positive endpoints separated by $8\times10^{-98}$ for this specified change. The scan used to select the site is illustrative.

## References

1. [Balázs Hetényi, Balázs Dóra. Localized states and skin effect around non-Hermitian impurities in tight-binding models](https://arxiv.org/abs/2508.00519)
2. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
3. [Illya M. Karabash, Olga M. Logachova, Ievgen V. Verbytskyi. Nonlinear bang-bang eigenproblems and optimization of resonances in layered cavities](https://arxiv.org/abs/1508.04706)
