# A density integral and the first obstruction

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-125 · First edition

## Abstract

We obtain a continuous density with explicit truncation error. At the first interference by a noncollinear point the cumulative loss has a cubic, logarithmically enhanced cubic or seven-halves power law.

## Setting and related work

Hetényi and Dóra study non-Hermitian hopping defects. Arlinskii and Tsekanovskii give the free half-line model. Karabash, Logachova and Verbytskyi use squared eigenfunctions in a related continuum resonance problem. The optimization and lattice estimates here concern real bounded diagonal controls. Karabash, Koch and Verbytskyi relate resonances of continuous media to time-optimal control. Frączek, Shi and Ulcigrai supply the curve theorem. The unbounded base estimate uses Kleinbock, Shi and Weiss. We use the mean value theorem of Siegel and compare the rational-shift normalization with Ghosh, Kelmer and Yu. The gap identity is a form of the entry and return relation studied by Marklof. El-Baz, Marklof and Vinogradov give related direction statistics.

## Contents

- [Reduction to two half-lines](#reduction-to-two-half-lines)
- [Supercritical perturbation](#supercritical-perturbation)
- [A reference state and its variations](#a-reference-state-and-its-variations)
- [The first departure](#the-first-departure)
- [Comparing two arms](#comparing-two-arms)
- [The lattice coefficient](#the-lattice-coefficient)
- [Infinitely many transitions](#infinitely-many-transitions)
- [Uniform theorem for moving phases](#uniform-theorem-for-moving-phases)
- [From successor order to a repeating word](#from-successor-order-to-a-repeating-word)
- [Counting exceptional amplitudes and optimizers](#counting-exceptional-amplitudes-and-optimizers)
- [Frozen slopes distinguish oriented maximizers](#frozen-slopes-distinguish-oriented-maximizers)
- [A resonance near an odd period](#a-resonance-near-an-odd-period)
- [Accumulation with a saturated initial marker](#accumulation-with-a-saturated-initial-marker)
- [Two switching sequences on the left](#two-switching-sequences-on-the-left)
- [Variation with coupling](#variation-with-coupling)
- [Reducing the two sequences to a phase](#reducing-the-two-sequences-to-a-phase)
- [Critical counts with prescribed index residues](#critical-counts-with-prescribed-index-residues)
- [Sliding windows and successive gaps](#sliding-windows-and-successive-gaps)
- [Selecting the translation law](#selecting-the-translation-law)
- [Location dependence of short gaps](#location-dependence-of-short-gaps)
- [The density at all positive gaps](#the-density-at-all-positive-gaps)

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

## The lattice coefficient

Write the normalized potentials $v_n=(-1)^n(1-2x_n)$ with $0\le x_n\le1$. By the first departure bound it suffices to optimize over $x_n=0$ for $n<J=\lfloor X\rfloor-L$, taking fixed $L$ large enough. Put

$$
d=\frac{1-s}{1+s},\qquad C=\frac{1+s^2}{1-s^2},\qquad
u_c=\frac{2d\sqrt{1+s}}{1+\sqrt{1+s}}.
$$

Choose the unique odd $m$ with $u=m-X+C\in[0,2)$. For $0\le u\le u_c$ take $(j,v,t)=(m,u,u/(2d))$, and otherwise take $(m-2,u-2,0)$. Define

$$
\mathcal C_\gamma(X)=2(1+s)\alpha s^{j-X}
\left[\frac{s}{1-s}(v+1+b)+vt-dt^2\right].
$$

For either optimal height $M_\bullet$ we have, uniformly in phase,

$$
M_\bullet(2w,\gamma)=Y_A+w^2D_w\left[\mathcal C_\gamma(X)+O_\gamma(w)\right].
$$

The coefficient is positive, continuous, nonconstant and periodic of period two. A common profile with $x_n=0$ before $j$, $x_j=t$ and $x_n=1$ afterwards attains this accuracy.

### The quadratic response

In the symmetric channel put $G=(z_A-J_{A,[1,\infty)})^{-1}$ for the alternating arm with the initial site deleted. Then $G_{1n}=\psi_n$, $f_A'(z_A)=S_A$ and

$$
\psi_n=(-i\sqrt s)^n(\rho/(-s))^{(n+p_n)/2}.
$$

With $V_n=-2w(-1)^n x_n$ the Neumann expansion of the boundary function gives

$$
Z-z_A=\frac{1}{S_A}
 \left[\sum_n\psi_n^2 V_n+\sum_{j,k}\psi_jV_jG_{jk}V_k\psi_k\right]
 +O(w^3s^J+wD_w^2).
$$

Indeed the exterior vectors restricted to the support have norm $O(s^{J/2})$ because $|\rho|/s=1+O(w^2)$ and $J=O(1/w)$. The resolvent has bounded norm and $\|V\|\le2w$. The cost of reevaluating at the displaced root is the boundary derivative error already proved.

In the quadratic term replace $G_{jk}$ by $(-i\sqrt s)^{|j-k|}/(ig)$. The first resolvent identity costs $O(w)$ in operator norm in passing to the free half-line at $i\tau$. Direct substitution gives the remaining image kernel $-(-i\sqrt{s})^{j+k}/(ig)$ of restricted norm $O(s^J)$. Replace each exterior vector by $i(-i\sqrt s)^j$ at a norm cost $O(ws^{J/2})$. Indeed the extra argument differs from $\pi/2$ by $O(w(1+|j-X|))$ and the modulus factor differs from one by $O(jw^2 e^{C_1jw^2})$. Both estimates sum geometrically. For $j\le k$ the imaginary part of the resulting product including $V_jV_k$ is $4w^2s^k(-1)^jx_jx_k/g$.

In the linear term the unwrapped argument equals $\pi+\alpha w(n-X+p_n+b)+O(w^2(1+|n-X|))$. In particular the vanishing quadratic coefficient of $\delta$ matters here. The quadratic error bound for the sine expansion is summable with the same weights. Since $d=2/(\alpha g)$ we obtain

$$
\frac{\Im Z-Y_A}{2(1+s)\alpha w^2D_w}=\mathcal F_X(x)+O(w),
$$

$$
\mathcal F_X=\sum_{n\ge J}s^{n-X}
\left[(n-X+p_n+b)x_n+d\left((-1)^n x_n^2+2x_n\sum_{i=J}^{n-1}(-1)^i x_i\right)\right].
$$

For independent arms take the average of these functionals by the two-arm comparison. The estimates apply uniformly to all allowed tails.

### Solving the variational problem

The series converges uniformly on the compact product cube. Write $T_n=\sum_{k\ge n}s^{k-n}x_k$ and divide the $n$-th derivative by $s^{n-X}$ to get

$$
H_n=n-X+p_n+b+2d\left(\sum_{i=J}^{n-1}(-1)^ix_i+(-1)^nT_n\right).
$$

For even $e$ and odd $o$,

$$
H_{e+1}-H_e=2-2(1-s)T_{e+1},\qquad
H_{o+1}-H_o=2(1-s)T_{o+1}.
$$

Both are nonnegative. Any two successive increments sum to at least $2s$ by $T_n=x_n+sT_{n+1}$. For large $L$ the first derivative is negative and the later ones eventually positive. A negative derivative forces zero at a maximum and a positive one forces one. Even coordinates are strictly convex separately, so an even derivative cannot vanish there. At most one odd coordinate can be partial. A full reversal starting at an odd site $o$ would give $H_o=H_{o-1}$ by $T_o=1/(1-s)$, contradicting the signs on the two sides.

Every maximum thus has the announced shape for some odd $j$. On a full tail from $k$ the combination $(-1)^n+2\sum_{i=k}^{n-1}(-1)^i$ equals $(-1)^k$. Summing the series now gives

$$
\mathcal F_X=s^{j-X}\left[\frac{s}{1-s}(v+1+b)+vt-dt^2\right],\qquad v=j-X+C.
$$

An interior solution needs $0<v<2d$ and $t=v/(2d)$. For $t=0$ the inequalities $H_j=v\le0$, $H_{j+1}=v+2>0$ require $-2<v\le0$. Only $m,m-2$ can occur. When $0<u<2d$ the partial value minus the full one, divided by $s^{m-X}$, is

$$
\frac{u^2}{4d}-\frac{1+s}{s}u+\frac{1-s}{s}.
$$

It changes sign once there, from positive to negative at $u_c$. At zero the interface is $m$ with $t=0$. The two descriptions agree at the periodic seam, and the two values agree at the crossing. Positivity follows also from the lower bound for the gain at each fixed phase along $m\to\infty$. On the first open interval the expression is a nonzero quadratic times a nonconstant exponential, hence nonconstant.

As $u$ approaches a point strictly inside either region, translate indices by $m$ and extract a coordinatewise convergent subsequence. Fixed left padding can be enlarged, and geometric domination passes the value to the limit. The unique winning profile forces convergence at every fixed relative site. For independent arms both must maximize the limiting average. In particular at phases converging to $0<u_0<u_c$ every optimizer eventually has an interior potential on both arms, with $x_m\to u_0/(2d)$.

## Infinitely many transitions

On either optimal arm let $n_k$ be the first even site with $\Theta_{n_k}\ge k\pi$ for $k\ge1$. Then

$$
n_1=X+O(1),\qquad n_{k+1}-n_k=X+O(1)
$$

with constants independent of $k$. Between successive transitions, outside fixed-width neighbourhoods of their endpoints, $(-1)^jv_j=(-1)^k$. This gives infinitely many changes for each sufficiently small positive amplitude.

Indeed the one-step bound $Cw$ and positive two-step drift $cw$ hold uniformly at every depth. Each parity subsequence grows without bound. In a segment of $n$ sites at most $O(1+nw)$ phases are within $2Cw$ of $\pi\mathbb Z$. Each parity visits each such window only a bounded number of times and the total range has length $O(nw)$. Elsewhere neighbouring sines have the same strict sign, forcing opposite saturated potentials. Summing disjoint pairs yields

$$
\left|\sum_{j=a+1}^{a+n}v_j\right|\le C'(1+nw)
$$

uniformly in $a$. The long initial prefix gives $z_1=c_*+O(D_w)$. Summing the series for $X_j$ over the segment and applying the last bound also to all its translates gives $nz_1/(1+s)+O(1+nw)$. Thus

$$
\Theta_{a+n}-\Theta_a=\alpha wn+O(w+nw^2).
$$

The two-step drift bounds each crossing distance by $O(1/w)$ and the overshoot by $O(w)$. Substitution yields the asserted spacing, including the first distance since $\Theta_0=O(w)$. The odd crossings differ from the even ones by boundedly many sites. Away from those windows the strict variation rule gives the stated signs.

## Uniform theorem for moving phases

Fix $\gamma>1$. For all sufficiently small $w>0$, with no restriction on the phase, **every** global maximizer has identical arms, so $M=M_{\rm eq}$. Each arm is eventually periodic. If there are infinitely many sites with $|h_j|<w$ their gaps are bounded for this maximizer. Neither the gap bound nor the period is asserted to be uniform in amplitude.

Use the first departure and spacing results above. Write $h_j=wv_j$, $r=-i\sqrt s$, $q_j=\psi_j^2/D$ with the full bilinear normalization unless using the symmetric channel, and $\Theta_j=\arg((-1)^jq_j)$ unwrapped. Fix $\rho_0<1$ bounding the modulus of products of any two tail ratios on a fixed small complex disc about $i\tau$. Constants may depend on $\gamma$ only.

### Marking each transition

At the true high root $z$ one has

$$
\Theta_j-\Theta_{j-1}=
2\sqrt{s}w\left(\frac1{1-s}-\sum_{l\ge0}(-s)^lv_{j+l}\right)+O(w^3)\ge-Cw^3 .
$$

Indeed at $z_A$ reflection makes the argument odd for any fixed normalized profile, and the change to $z$ costs $O(wD_w)$. The parenthesis is nonnegative. At a remote site $j\ge c_0/w$ the regular part $B_j$ of the diagonal resolvent at $z$ is $-i/g+O(w)$ with bounded energy derivative. Use the fixed contour to remove the potentials at cost $O(w)$ and compare the free diagonal with the full line, whose endpoint correction costs $O(\rho_0^j)$ after increasing $\rho_0$ if necessary. For a real change $x$ of modulus at most $2w$, cancellation of the simple pole gives

$$
z'-z=\frac{q_j x}{1-B_j(z')x}=q_jx+q_j(-i/g+O(w))x^2 .
$$

When $q_j/|q_j|=-1+O(w)$ the quadratic term has strictly positive imaginary part at least $c|q_j|x^2$. Stationarity precludes an interior site there. Taking $x=-2h_j$ at an endpoint gives $|\Im q_j|\ge cw|q_j|$.

Subtract $k\pi$ in the window where the phase crosses that value. In each adjacent pair one normalized square points near the negative axis and hence stays at least $cw$ in angle from the crossing. The one-step lower bound rules out a return from nonnegative to nonpositive. The two-step drift allows at most one zero, necessarily with $q_j>0$. At sites of parity $k$ the control changes from $-w$ to $+w$ across the crossing, with opposite signs on the other parity. The first fully changed endpoint cannot have parity $k$. Otherwise the alternating continuation beginning with $+w$ would give angle increment $O(w^3+w\rho_0^{c/w})$ there, too little to cross from the preceding negative side. The same estimate excludes $+w$ at a zero. At an interior site with $h_j=w(2t-1)$ the increment is $4\sqrt s\,w(1-t)+O(w^3+w\rho_0^{c/w})$, so $1-t\ge c$.

Mark the interior site if present (type P), otherwise the last unchanged site (type F). The marker $j_k$ has parity $k$, potential $w(2t_k-1)$ with $t_k=0$ for F and $0<t_k\le1-c$ for P. After it the sequence starts with $-w$ and alternates up to the next window. Write

$$
e_k=\frac{\Theta_{j_k}-k\pi}{\alpha w},\quad
D_k=j_{k+1}-j_k=X+O(1),\quad
-2+\epsilon\le e_k\le0.
$$

Here $D_k$ is odd, $e_k=0$ at P, and the lower bound for F follows from the next negative-direction site being on the positive side by at least $cw$ while its increment is $2\alpha w+O(w^3+w\rho_0^{c/w})$. We have

$$
e_{k+1}-e_k=D_k-X+d-2dt_{k+1}+O(w).
$$

Indeed in coordinates after the marker, the reference sum through $D_k$ is $\alpha w(D_k+1)+O(w^2)$. The partial change and following reversal add, after division by $\alpha w$,

$$
-(1-s)\sum_{n=1}^{D_k}(-s)^{D_k-n}
(2t_{k+1}+2s/(1-s))=-2dt_{k+1}+d-1+O(s^{D_k}).
$$

Later windows contribute exponentially little. We will use this approximate recurrence over bounded numbers of steps only.

### Comparing arbitrary successor tails

Compare either the two arms from their endpoints, or the successors of any two interior sites of one maximizer. In the latter case use the starting sites as local origins, subtracting their crossing multiples of $\pi$. Their normalized squares are positive real, and the successor words agree for at least $c/w$ sites. For endpoints $f_\nu=z-w-m_{1,\nu}$ satisfy $f_L f_R=-\gamma^2$ and $q_{0,L}/q_{0,R}=f_R/f_L$. Write

$$
A_i=\prod_{j=1}^i m_{j,L}m_{j,R},\quad A_0=1,\quad
\Delta h_i=h_{i,L}-h_{i,R},\qquad W_j=\sum_{i\ge j}A_i\Delta h_i .
$$

Subtracting the continued fractions and differentiating absolutely convergent sums at fixed potentials gives

$$
m_{j,L}-m_{j,R}=W_j/A_{j-1},\quad |W_j|\le Cw|A_j|,
\qquad W_1'=\sum_{j\ge1}(2i/g+O(w))W_j.
$$

The derivative coefficient is the sum of the two log derivatives at $j$, each $i/g+O(w)$ by free comparison. All products here are actual products, even arbitrarily deep in the arm.

Suppose $|\Im W_1|\le Cw|W_1|$, allowing zero. For different tails there is a first differing site $N$ in a negative real direction and a sign $\sigma$ such that

$$
W_j=\sigma |W_j|(1+O(w))\quad(j\le N),\qquad
|W_1|\le\cdots\le|W_N|,\quad |W_N|\ge cw|A_N|,
$$

$$
H=\sum_{j=1}^N|W_j|\ge\max(N|W_1|,c|W_N|/w),
\qquad W_1'=\sigma(2i/g+O(w))H .
$$

Every earlier difference is at a common marker with at least one P. To prove this, proceed from difference to difference. At site $i$ suppose previous tail-sum moduli are nondecreasing and the preceding difference is at least $c/w$ sites away, as at the first difference. Since

$$
\log(m_{j,L}/m_{j,R})=(r+O(w))W_j/A_j ,
$$

the absolute sum through $i$ is $O(|W_i|/|A_i|)=O(w)$ by geometric decay of $A_i/A_j$. In the final $c/w$ terms $W_j=W_i$, and $\sum_{j=1}^i A_i/A_j=1/(1+s)+O(w)$ by replacing each factor by $-s$, with errors summed by $\sum_{l\ge1}l\rho_0^{l-1}$. The starting phase difference is zero for interior origins and $O(|W_1|)$ for endpoints, exponentially small relative to $|W_i|/|A_i|$. Thus

$$
\Theta_{i,L}-\Theta_{i,R}
=\Im\left[(-2i/g+O(w))W_i/A_i\right].
$$

This estimate also holds at a common marker without a difference if the same tail-sum hypotheses hold.

Different controls require opposite height derivative signs or at least one vanishing derivative. Hence both phases are within $O(w)$ of the same $k\pi$. The drift puts both markers within bounded distance. The exact product argument gives

$$
\frac{A_i}{|A_i|}=(-1)^i
 \exp\left(\tfrac{\mathrm i}2(\Theta_{i,L}+\Theta_{i,R}-\Theta_{0,L}-\Theta_{0,R})\right)
 =(-1)^{i+k}(1+O(w)).
$$

In one window write controls as the old sign times $w(1-2x)$, with fractions zero before a marker, $t$ at it and one afterwards. Two such sequences of fractions are ordered throughout the window. Their nonzero differences therefore have one sign, and the alternation of $A_{i+l}/A_i=(-s)^l(1+O(w))$ for bounded $l$ puts all products $A_j\Delta h_j$ in the same direction up to $O(w)$. Later windows contribute $O(w|A_i|\rho_0^{c/w})$.

If $(-1)^{i+k}=-1$ the controls differ by $2w$ in modulus. This gives the lower bound and stops the induction at $N=i$. For the positive direction, the box condition implies $\Delta h_i(\Theta_{i,L}-\Theta_{i,R})\ge0$. If $W_i\ne0$ lies within angle $O(w)$ of the real axis, the phase comparison gives $\Delta h_i\Re W_i<0$. A full difference here or another difference later in this window would yield the opposite strict sign and $|W_i|\ge cw|A_i|$ by the common product direction. Indeed distinct marker positions differ by at least two sites and give a full intervening difference. The same lower bound rules these cases out when $W_i=0$. Hence this difference is at a common marker with at least one P.

Choose $\sigma=\operatorname{sgn}\Re W_1$ if nonzero, otherwise take minus the sign of the first control difference. At a positive-direction difference $W_{i+1}=W_i-A_i\Delta h_i$ adds a nonzero vector in the same cone of half-angle $Cw$ about $\sigma$. With uniform $C$ this cone is closed under addition and the modulus strictly increases. The next difference is at least $c/w$ sites away. The process must stop because a positive nondecreasing modulus cannot tend to zero. At least $c/w$ terms ending at $N$ equal $W_N$, and $\sum_{j>N}|W_j|\le Cw|A_N|\le C'|W_N|$. The derivative identity proves the claimed estimate.

### Equality of the arms

Use $\Phi_\nu=\log(f_\nu/(i\gamma))$, $\Phi=(\Phi_L+\Phi_R)/2$, $U=(\Phi_L-\Phi_R)/2$. At the maximizing root $\Phi(z)=0$, $p=\Phi'(z)=((1+s)^{-1}+O(w))/(i\gamma)$. Put $T=U(z)/p$, $B=U'(z)/p$. The shared prefix makes $U$ and its first two derivatives exponentially small on a fixed smaller disc. Duplicating each arm separately solves $\Phi\pm U=0$. Taylor expansion first gives $|z_\pm-z|\le C|T|$ by absorbing the quadratic error. Substitution yields

$$
z_\pm-z=\mp T/(1\pm B)+O(|T|^2),\qquad
(z_++z_-)/2-z=BT/(1-B^2)+O(|T|^2).
$$

Neither root can improve the height. Thus $|\Im T|\le C(|B|+|T|)|T|$. Since $f_R-f_L=W_1$,

$$
T=-((1+s)/2+O(w))W_1,\quad
B=-((1+s)/2+O(w))W_1'+O(|W_1|).
$$

The cone hypothesis holds. For different arms with $W_1\ne0$ the mean improvement has leading imaginary part $((1+s)^2/(2g)+O(w))H|W_1|$. Since $H\ge N|W_1|$ and $N\ge c/w$, the quadratic error cannot offset it. If $W_1=0$ both copies retain the root and are maximizers. At the first difference one arm has a P. Its derivative for varying that site in just one arm of the duplicated pair is $q_i/(1\pm B)$ by implicit differentiation of the averaged logarithm. Both old and new derivatives must be real, forcing $\Im B=0$. This contradicts $|\Im B|\ge cH>0$. Thus both arms agree.

## From successor order to a repeating word

Now work in the symmetric channel. For an interior site $a$ let $m^{(a)}$ be its successor response and $R_a=\Re m^{(a)}(z)$. The difference $\eta=m^{(b)}-m^{(a)}$ and its first two derivatives are exponentially small on a fixed disc because of their common initial signs. Copy the old successor at $b$ to $a$. Eliminating the right arm adds the energy-dependent diagonal term $\eta$, even when the two sites are on the same arm. Cancellation of the simple pole gives

$$
z'-z=\frac{q_a\eta(z')}{1-B_a(z')\eta(z')}.
$$

This follows first off the pole by the rank-one determinant identity and then by analytic extension. Bounded regular part and small derivative give $|z'-z|\le2q_a|\eta(z)|$ and then $z'-z=q_a(\eta(z)+O(e^{-c/w}|\eta(z)|))$. Reverse copying shows that the cone hypothesis holds for $W_1=-\eta(z)$. If $W_1=0$, copying retains the root. Differentiating in the new site gives $q_a/(1-q_a\eta'(z))$, necessarily real. For different successors the tail-sum result would give $\Im W_1'\ne0$. Thus distinct successors have distinct real parts.

If $R_a>R_b$ then

$$
0<h_b+w<R_a-R_b .
$$

Indeed let $\Delta=R_a-R_b$. Copy from $b$ to $a$ and increase $h_a$ by $\Delta$. This stays interior since the upper margin is at least $cw$. The new perturbation at $z$ is purely imaginary. If $h_b+w\ge\Delta$ one can also copy backwards and decrease $h_b$ by $\Delta$. Both signs of the imaginary perturbation must then be nonpositive up to a relative exponentially small error, forcing zero. The first copy remains interior with unchanged root and again forces $\Im\eta'(z)=0$, impossible.

### Ordering the next interior events

Let $K_a$ count the markers after $a$ through the next P, or be infinity if no such site exists. Two successors starting at P have matching marker positions as long as both next markers are F. Indeed after shared full markers the phase difference at the latest one is $O(w\rho_0^{c/w})$ by summing geometric decay from the next possible difference. The next two odd gaps differ by at most $2-\epsilon+O(w)<2$ by the marker recurrence. If both next markers are P, their gap difference is bounded by $2d+O(w)<2$. At this common P the phases agree. If the tails differed, the phase comparison through this site would contradict agreement since $W_j=W_1\ne0$ up to and including this marker and $A_i$ points near the positive real axis. This handles a difference at the marker itself as well. Thus equal counts give identical entire successor sequences, including the case of two infinite counts.

For different counts let the next differing marker types be F on the left and P with fraction $t$ on the right. The gap equation gives $e_F=D_F-D_P+2dt+O(w)$. Hence $D_F=D_P$ or $D_P-2$. In the first case the negative control difference at a common marker gives $\Re W_1>0$ by the phase test. In the second case the first difference is $-2w$ one site after the earlier F in a negative direction, giving the same sign. We have proved

$$
K_a>K_b\quad\Longrightarrow\quad R_a>R_b .
$$

### Order inside the repeating part

If there are any interior sites their counts have a maximum $M_*$. Before its first occurrence they decrease strictly and each exceeds the sum of those following it before that occurrence. With infinitely many interior sites the counts from the first maximum onward repeat a block

$$
L_0=M_*,L_1,\ldots,L_{r_0-1},\qquad L_j>\sum_{i>j}L_i
$$

where the sum is over the remainder of this block. In particular $r_0\le1+\lfloor\log_2 M_*\rfloor$ and the block contains fewer than $2M_*$ switches. The actual word repeats starting one site **after** the first maximizing marker.

To prove existence and the order assertion compare any two counts $K_a>K_b$. Then $W_1$ points to the positive side. Follow the two successors until the first negative-direction difference $N$ in window $k_*$. At every earlier common marker $i$, the phase comparison is applicable because the sums have nondecreasing moduli and the final $c/w$ terms agree. Here $A_i$ points near the positive direction, so the left phase is strictly less than the right. The left marker must be F since both offsets are nonpositive. The next difference is at least $c/w$ sites away and

$$
|W_i|\le |W_{i+1}|\le Cw|A_i|\rho_0^{c/w}.
$$

Consequently the two offsets differ by $O(\rho_0^{c/w})$ again. This closes the induction without accumulating errors across windows.

At a window with different positions the earlier marker cannot be P. That would give a positive-direction difference at unequal positions before the negative-direction difference, already excluded. An earlier F gives the stopping site immediately after it. Since $\Re W_N>0$ and the products point near the negative axis there, this earlier F is on the left. Two F positions would coincide by the gap argument. The right P therefore lies two sites later, with $2dt\ge\epsilon/2$ by the offset inequality. Its count is maximal on the entire arm. Otherwise the margin inequality and the common post-interior prefix would give $2wt\le Cw\rho_0^{c/w}$. Thus a maximum exists, also trivially when all counts agree. The left word has used only F through window $k_*$. From $b$ the sum of counts before the next maximum is at most $k_*<K_a$.

An increase between consecutive nonmaximal counts is impossible by applying this last inequality with the larger count on the left. Equal consecutive counts have identical successors and cannot have different remaining distances to the next maximum. Every nonmaximum does have a later maximum by comparison with a maximum. Thus the nonmaximal runs strictly decrease and the inequality applied to neighbours gives the stated bound by the remaining sum. With infinitely many interior sites all counts are finite and the maximum recurs. Equal counts determine identical successors, proving periodicity and the inequality for the leading count too. Backwards induction using positive integers gives $M_*\ge 2^{r_0-1}$. This also proves bounded gaps without a uniform estimate as $w$ varies.

### A tail with only full transitions

Take a marker after which all transitions are full. For sufficiently small amplitudes the phase $a=[1-X+d]_2$ must be arbitrarily close to a member of the finite set $2p/q\bmod2$ in lowest terms with $1\le q\le 2/\epsilon$. Otherwise take a sequence tending to zero along which the phase and initial offset converge. For each fixed number of steps the marker recurrence modulo two yields a limiting rotation confined to $[-2+\epsilon,0]$ modulo two. An irrational orbit is dense, and a rational orbit needs mesh at least $\epsilon$ to miss the complementary open arc.

Choose $Q=\lceil2/\epsilon\rceil$ and a phase tolerance $\delta_0$ with $Q\delta_0<\min(\epsilon/4,1/(4Q))$. Summing the recurrence over $q$ steps gives

$$
e_{k+q}-e_k=j_{k+q}-j_k-qX+qd+O(Qw).
$$

Ignoring the error, the right side is within $Q\delta_0$ of an even integer. The left side has modulus at most $2-\epsilon$, so only zero is possible for that integer. The integral differences $j_{k+q}-j_k$ have the same parity and therefore one common value $D_0$. The word beginning just after the initial marker repeats with that period. This proves the theorem also with finitely many or no interior sites.

## Counting exceptional amplitudes and optimizers

After reducing the small-amplitude cutoff if needed, the amplitudes admitting an optimizer with finitely many interior sites form an at most countable set. For every fixed small amplitude the set of optimizers is at most countable. Those with infinitely many interior sites are isolated in the topology of coordinatewise convergence. In particular outside the countable set the number of optimizers is finite.

### Uniform curvature on widely spaced sites

Use the symmetric channel, $\psi_0=1$, $S=\sum\psi_j^2$ and let $R$ be the regular resolvent coefficient at $z$. For bounded real diagonal directions $B,C_1$, differentiation gives

$$
z_B=\psi^{\mathsf T}B\psi/S,\qquad
z_{B,C_1}=2\psi^{\mathsf T}B R C_1\psi/S .
$$

Indeed the projection is $\psi\psi^{\mathsf T}/S$. The complementary part of the eigenvector derivative is $R C_1\psi$ and the parallel part cancels upon differentiating the quotient. This works also for directions changing infinitely many sites. Uniformly $\|\psi-(r^j)_{j\ge0}\|_2=O(w)$ by the geometric bound and telescoping products, so $S=1/(1+s)+O(w)$.

For the interior sites $E$, finite or infinite, we have in operator norm

$$
R_{EE}=-(i/g)I+O(w).
$$

On the full space compare the fixed-contour integrals of $(\lambda-H)^{-1}/(\lambda-z)$ with the free ones. The error is $O(w)$. For $r_\lambda+r_\lambda^{-1}=\lambda$, $|r_\lambda|<1$, the free kernel is the sum of the whole-line kernel and the correction

$$
\frac{i\gamma-r_\lambda}{r_\lambda^{-1}-i\gamma}
\frac{r_\lambda^{i+j}}{r_\lambda^{-1}-r_\lambda}.
$$

This satisfies the boundary equation directly. The regular coefficient is $r^{|i-j|}/(ig)+O(\theta^{i+j})$ with some $\theta<1$. The interior sites start and are spaced at distances at least $c/w$, so both the off-diagonal whole-line part and the boundary correction have exponentially small absolute row and column sums on the compression. This proves the estimate.

For a fixed prefix and repeating word, group the interior sites into disjoint nonempty sets $E_\ell$ sharing a real parameter $u_\ell$, one for each free position in the prefix or period. Let $a_\ell^2=\sum_{i\in E_\ell}|\psi_i|^2$, $A=\operatorname{diag}(a_\ell)$. Since $\psi_i^2/S>0$, write $\psi_i=\sigma_i|\psi_i|\sqrt{S/|S|}$ there with real signs $\sigma_i$. The matrix $U_{i\ell}=\mathbf1_{\{i\in E_\ell\}}\sigma_i|\psi_i|/a_\ell$ has orthonormal columns. For $Y=\Im z$,

$$
A^{-1}Y_{uu}A^{-1}=\frac{2}{|S|}\Im(U^{\mathsf T}R_{EE}U)
=-\frac{2}{g|S|}I+O(w).
$$

Every optimizer for these discrete data is thus an isolated stationary point in finite-dimensional parameter space. Without free sites the data specify the word completely. There are countably many choices of data, and each discrete set in Euclidean space is countable.

### A period with no interior sites

For an optimizer with finitely many interior sites the final full word above has period $D_0=q X+O(q)$ with $q\le Q$. Each of the $q$ alternating segments starts and ends with $-1$ in normalized units. Let $v_j$ be the periodic signs and $m_j^{\rm per}$ their right ratios. The offset increment over one period is constant by exact periodicity of the ratios, and must vanish by boundedness. Hence

$$
F(z,w)=2\sum_{j=1}^{D_0}\Im\log(m_j^{\rm per}(z,w)/r)=q\pi,\qquad
\sum_{j=1}^{D_0}v_j=-q.
$$

Fix these discrete data and let the finitely many actual interior potentials vary independently of $w$. The stationary equations locally solve for $u(w)$ by the scaled Hessian estimate. At the optimizer $\|A^{-1}Y_{uw}\|_2\le C$ by the mixed derivative formula with $C_1=\partial_w H$ of norm at most one, since division by $|\psi_i|$ leaves an entry bounded by $2|(RC_1\psi)_i|/|S|$. Thus $\|Au'\|_2\le C$. The correction $\sum_{i\in E}z_{u_i}u_i'$ is exponentially small by Cauchy–Schwarz and the distance to $E$. The first $c/w$ signs alternate, so along this branch

$$
z'(w)=(1+s)\sum_{j\ge0}(-1)^j r^{2j}+O(w)=c_*+O(w).
$$

The periodic responses have uniformly bounded first and second derivatives near the free energy, independently of the period. Differentiating their recurrence there and using this value of $z'$ gives

$$
\frac{d}{dw}\log(m_j^{\rm per}/r)
=i\sqrt s\sum_{l\ge0}(-s)^l(c_*-v_{j+l})+O(w).
$$

Thus $dF/dw=2\sqrt s(D_0 c_*+q)/(1+s)+O(D_0w)>0$. Only differentiation at the maximizing parameter is needed. The phase equation and stationarity together isolate each parameter point, including when the list of free sites is empty. Projecting the countable set for each choice of data to the amplitude axis proves the assertion.

### Isolation across different words

The oriented optimizer set is compact by the geometric tail bound and continuity of the high root. Fixed-coordinate normalized squares and unwrapped phases are continuous by the same bound. For an optimizer with infinitely many interior sites let $L$ be its maximum count. In a sufficiently small coordinatewise neighbourhood its first $L+2$ interior positions stay interior with their phase indices unchanged. Even allowing extra inserted interior positions, there are at least $L+1$ consecutive counts between these sites, all at most $L$. A larger maximum, even infinity, would force all of these counts to be strictly decreasing, which is impossible. Hence nearby optimizers have maximum at most $L$. Their first interior position is no later than the original first one, say $i_1$. The count order gives uniform bounds on prefix and period, for instance $i_1+L^2(X+C)$, so only finitely many discrete data occur.

A sequence of distinct optimizers converging to this one would have a subsequence with fixed data. Its parameters converge and stationarity persists. Even at a limiting box endpoint the originally free normalized squares remain positive real by continuity and nonvanishing. Spacing also persists. The scaled Hessian is therefore invertible there, ruling out accumulating stationary points by local continuation beyond the box. This proves isolation. A compact space all of whose points are isolated is finite. Reversing orientation preserves these conclusions.

## Frozen slopes distinguish oriented maximizers

In the symmetric channel write $m(w)=M(2w,\gamma)$ and orient by $h_0=w$. Hold $v=h/w$ fixed while differentiating the height with respect to $w$. For all sufficiently small positive amplitudes two distinct oriented maximizers have distinct derivatives in this sense. Their marker positions must first differ at a window with an earlier F and a P two sites later. The earlier F gives the larger derivative.

Consequently $m$ is differentiable exactly where there is one oriented maximizer. The relative closure of the multiple-maximizer set is at most countable. Marker position sequences are lexicographically nonincreasing as amplitude increases, and each finite prefix changes only finitely often on compact subintervals. Off a relatively closed countable set, the oriented maximizing coordinates and the height are locally real analytic.

### Two different energies

Use $L,R$ for two maximizers, each with its own energy and endpoint amplitude one. Thus $\Delta=z_L-z_R$ is real. Let $P_{j,\nu}=\prod_{k=1}^j m_{k,\nu}$ at the corresponding energy, $S_\nu=\sum_{j\ge0}P_{j,\nu}^2$, $A_j=P_{j,L}P_{j,R}$, and

$$
D_j=\sum_{k\ge j}A_k,\quad W_j=\sum_{k\ge j}A_k\Delta h_k,\quad H=\sum_{j\ge1}|W_j|.
$$

With $\Delta h=h_L-h_R$ the recurrence and endpoint equation give

$$
m_{j,L}-m_{j,R}=(W_j-D_j\Delta)/A_{j-1},\qquad W_1=D_0\Delta.
$$

We have $A_0=1$, $0<\rho_-\le|A_j/A_{j-1}|\le\rho_0<1$, $D_0,S_\nu=1/(1+s)+O(w)$, $|D_j|\le C|A_j|$, $|W_j|\le Cw|A_j|$. For different controls $H>0$. The common prefix of length at least $c/w$ gives $H\le C e^{-c/w}$ and $|\Delta|\le C|W_1|\le CwH$, since the tail sums are constant through that prefix.

Put $S=(S_L S_R)^{1/2}$ near the positive axis. In fact $|S_\nu-D_0|\le CH$ and $D_0/S=1+O(H)$. To see this take

$$
l_j=\log(m_{j,L}/m_{j,R})=(r+O(w))(W_j-D_j\Delta)/A_j.
$$

Up to and including the first index at which $\sum_{k\le j}|l_k|$ exceeds one, bound $|P_{j,\nu}^2-A_j|$ by $C|A_j|\sum_{k\le j}|l_k|$. Summing in reverse order costs $O(\sum_k(|W_k|+|A_k\Delta|))=O(H)$. At a first excess the corresponding $|A_j|$ and both squared moduli are $O(H)$, so geometric decay suffices thereafter. In particular

$$
\Theta_{j,L}-\Theta_{j,R}=O(H)+2\Im\sum_{k\le j}l_k,\qquad
\frac{A_j/S}{|A_j/S|}=(-1)^j e^{\mathrm i(\Theta_{j,L}+\Theta_{j,R})/2}.
$$

### Locating a nearly real tail sum

Take the first $i\ge1$ with $|W_i|\ge H|A_i|^{3/4}$. If none exists, sum the smaller of $CwH$ and $H\rho_0^{3j/4}$ through the common prefix, then use the latter alone. This gives $O(w\log(1/w))H=o(H)$, a contradiction. The same argument and the geometric bound on the remaining sum give

$$
\sum_{j<i}|W_j|=O(w\log(1/w))H,\quad |A_i|\ge cH/w.
$$

For $j<i$ the angle difference is at most $CH|A_j|^{-1/4}=o(w)$ since $j|\Delta|$ is absorbed in this bound. A difference of controls must therefore straddle a crossing in the positive direction, the negative direction being separated by $cw$. It can only occur at a shared marker. Otherwise the earlier F produces a negative-direction difference, or the earlier P produces a full difference one site later. In the latter case the ordered window fractions and alternating product signs give $|W_j|\ge cw|A_j|$ already at the first difference in the window, contradicting the threshold even if the following site is $i$.

At each differing $j<i$ the argument of $A_j/S$ is $O(H|A_j|^{-1/4})$ by the straddling. Since $\Im(W_1/S)=O(H|\Delta|)$, telescope $W_i/S=W_1/S-\sum_{j<i}(A_j/S)\Delta h_j$. Through $i-2$ use $|A_j\Delta h_j|\le2H|A_j|^{3/4}$ and sum $CH^2|A_j|^{1/2}$. The last term gives in total

$$
|\Im(W_i/S)|\le CH^2+CH|A_i|^{-1/4}|W_i|=o(w)|W_i|
$$

by the lower bounds for $|W_i|$ and $|A_i|$. Thus $W_i$ lies within angle $O(w)$ of one real direction $\sigma=\pm1$.

### The first unequal marker positions

From $i$ run the previous cone argument. At a difference $l\ge i$ assume nondecreasing moduli from $i$ and direction $\sigma$ to angular error $O(w)$. The final constant segment through $l$ has length at least $c/w$ by the preceding marker comparison, or by the initial prefix. Then

$$
\Theta_{l,L}-\Theta_{l,R}
=\Im\left[(-2\mathrm i/g+O(w))W_l/A_l\right].
$$

Indeed the final segment sums $A_l/A_j$ to $1/(1+s)+O(w)$, and older terms from $i$ on are geometrically smaller. For $j<i$ preceding the final segment use $H|A_j|^{-1/4}\le(|W_l|/|A_l|)\rho_0^{(l-j)/4}$. The initial and energy errors $O(H+l|\Delta|)$ have relative size at most $C(1+l)|A_l|^{1/4}$, exponentially small since $l\ge c/w$.

At a positive-direction difference the signs force $\Delta h_l\Re W_l<0$. The same ordered-window argument forces a common marker, and $W_{l+1}=W_l-A_l\Delta h_l$ increases in modulus in the same cone. There must be a negative-direction stopping difference $n$ since $W_i\ne0$ but $W_j\to0$. Its full difference and long preceding constant segment give

$$
cw|A_n|\le|W_n|\le CwH,\qquad
\sum_{j>n}|W_j|\le C|W_n|.
$$

Thus the interval $[i,n]$ carries $(1+O(w\log(1/w)))H$ in modulus.

The stopping window is the first with different positions. At each earlier shared marker the two offsets differ by $o(1)$, by the preliminary estimate below $i$ or by the displayed phase comparison thereafter. The latter applies even at an unchanged marker, since the long constant segment remains, and $|W_l|\le|W_{l+1}|\le Cw|A_l|\rho_0^{c/w}$ by the distance to the next difference. For the first window start at site zero with offset $\Theta_0/(\alpha w)$ whose difference is $O(H/w)$. The gap relation applies from there since the successor starts with $-w$. Two F gaps cannot differ by two, nor can two P gaps. An earlier P would already give a positive-direction difference followed by a full difference. Hence the earlier marker is F, the later P, with difference exactly two by the gap equation. The earlier word has $-w$ at the stopping site against $+w$. Since $A_n$ points in the negative direction, $\sigma=+1$ precisely when the left word is earlier.

### The sign of the derivative

Dots denote derivatives with both normalized profiles frozen. The identity $W_1=D_0\Delta$ continues as a complex identity. Differentiating the products and exchanging sums gives

$$
D_0(\dot\Delta-\Delta/w)=\sum_{j\ge1} L_j(W_j-D_j\Delta),\qquad
L_j=\partial_w\log(m_{j,L}m_{j,R}).
$$

The common alternating prefix yields $\dot z_\nu=c_*+O(w)$ by the first derivative formula. Differentiating the recurrence gives

$$
L_j=\mathrm i\sqrt s\sum_{h\ge0}(-s)^h(2c_*-v_{j+h,L}-v_{j+h,R})+O(w).
$$

On any segment of length $p$ each profile sums to $O(1+wp)$ by alternation and spacing. The sum of $L_j$ there is therefore $\mathrm i\alpha p+O(1+wp)$. Split $[i,n]$ into constant runs of $W_j$. All except possibly the first have length at least $c/w$, and the first extra cost is at most $C|W_n|$. The omitted parts have total modulus $O(w\log(1/w))H$, and $\sum|D_j\Delta|=O(wH)$. Since $\Delta/w$ is real,

$$
\Im(\dot z_L-\dot z_R)=\sigma\left[(1+s)\alpha+O(w\log(1/w))\right]H .
$$

The sign remains strict regardless of the depth of the first mismatch.

### Consequences for the parameter

The normalized profiles with $v_0=1$ form a compact product space. Frozen curves have uniformly bounded second derivatives by the isolated contour, and their values and slopes are jointly continuous by tail contraction. Difference quotients with a fixed active profile and subsequences of nearby maximizers give the right and left derivatives as the largest and smallest active slopes. The slope comparison proves the differentiability criterion. At a tie choose a rational number $b_0$ between extreme slopes. Then $m(w)-b_0w$ has a strict local minimum there. For each $b_0$ such minima are countable by isolating each as unique minimum in an interval with rational endpoints.

Limits from the right must have the largest current slope, and those from the left the smallest. Thus they have respectively the lexicographically least and greatest marker sequences. A finite prefix is locally constant on the graph of maximizers. Indeed its positions stay bounded near a fixed positive amplitude and two different limits of positions would have opposite saturated values just after the earlier marker. The bound $t\le1-c$ preserves the marker in the limit. Hence each finite prefix takes a single value on each sufficiently short one-sided neighbourhood and decreases weakly from left to right. Finite covers give the claimed local finiteness on compact intervals.

Eventually periodic marker gaps allow only countably many position sequences. The set of parameters realizing each sequence is an interval, possibly a singleton, by monotonicity. Removing their interiors leaves a relatively closed countable set of endpoints containing the closure of all ties.

Finally the countable set admitting a maximizer with finitely many interior sites is relatively closed. At a parameter outside it the argument using the first $L+2$ interior sites persists for nearby amplitudes by continuity, with locally bounded $X$. Compactness and the closed graph give common prefix and period bounds in a neighbourhood. Only finitely many discrete words occur. For each word the limiting stationary parameters form a compact set of isolated points by the scaled Hessian estimate, even when a free coordinate reaches the boundary. Thus finitely many analytic stationary branches cover all nearby optimizers by the implicit function theorem. Feasibility and height comparisons use finitely many analytic inequalities, whose signs can change only at locally isolated zeros unless identically zero. Adjoining these locally finite changes to the two closed exceptional sets proves the analytic assertion.

## A resonance near an odd period

Use $Y(w)=M(2w,\gamma)$ and keep $\gamma>1$ fixed. Put $d=(1-s)/(1+s)$, $b=2s/(1-s^2)$, $b_0=[b]_2$ with residues in $[0,2)$, $B=b-b_0$ and $u_c=2d\sqrt{1+s}/(1+\sqrt{1+s})$. For large odd $m$ restrict to $|m-X+d|<\delta_0$ with a sufficiently small fixed positive tolerance. We treat strict regimes only.

When $0<b_0<u_c$ the first marker is P at $n=m-B$ with fraction $(b_0+m-X+d)/(2d)+o(1)$. When $u_c<b_0<2$ it is F at $n=m-B-2$. Indeed the first-interface functional at odd candidate $m-B$ has phase $b_0+m-X+d$ in a compact strict interval. Strict coordinate signs force saturation and the marker description fixes the position. Call these the interior and endpoint regimes respectively.

After the first marker number the segments from one. Their lengths can only be $m$ or $m+2$. Indeed the offsets lie in $[-2+\epsilon,0]$ and satisfy

$$
e_j-e_{j-1}=D_j-m+(m-X+d)-2dt_j+O(w)
$$

with odd lengths $D_j$. Since $d<1$, after reducing the tolerance the longer length requires P with $t_j\ge c_1>0$ and $e_{j-1}\le-c_1$. The long terminal sites, and also the initial P when present, must all have identical successors. Otherwise the smaller successor real part would force an exponentially small lower margin by the successor comparison.

### Period map and reference root

For fixed energy $z$ put

$$
\begin{gathered}
U(x)=(z+w-x)^{-1},\quad V(x)=(z-w-x)^{-1},
\\
U_t(x)=(z-w(2t-1)-x)^{-1},\quad F=(UV)^{(m-1)/2}U ,
\end{gathered}
$$

using right-to-left composition. A short segment acts by $F(x+2wt)$ and a long one by $FVU_t$. For the attracting fixed point $a=F(a)$ write

$$
F(a+v)=a+\frac{\lambda v}{1-Lv},\quad
\lambda=F'(a),\quad L=-F_{21}/(F_{21}a+F_{22}),\quad C=L/(1-\lambda).
$$

Here $F_{ij}$ are the matrix entries of the fractional linear map. The letters $a,L,C$ are local to the period map. Contraction gives analyticity and $|\lambda|\le\beta=e^{-cm}$ on a fixed disc, with $c$ reducible to absorb constants. At $z=i\tau+O(w)$ we have $L=-i/g+O(w)$. Indeed the denominator coefficient is the last ratio plus its square times the preceding coefficient. At zero potential this gives $r\sum_{j=0}^{m-1}r^{2j}$ and perturbations sum geometrically.

Take the prescribed first marker followed forever by short F segments. In the interior regime optimize its actual potential $v$ near the predicted value. In the endpoint regime fix it at $-w$. Let $z_0,Y_0$ be this reference root and height and $q$ its normalized square at $n$. In the interior regime $q>0$ and the optimizing $v_0$ is unique and real analytic. The first-window derivative changes sign across the predicted interior value and the regular resolvent formula gives $\partial_v\arg q=-2/g+O(w)$ throughout a small neighbourhood. In the endpoint regime $z_0=w+i\gamma+F_n(a)$ with $F_n=(UV)^{(n-1)/2}U$. In both cases the long prefix and derivative estimates give

$$
z_0=i\tau+w/d+O(w^2),\qquad z_0'=1/d+O(w),\qquad
|z-z_A|+|z_0-z_A|=O(we^{-cm})
$$

for any true optimizer $z$. For the optimized first value the derivative correction is exponentially small by the scaled Hessian argument. Define, using small arguments,

$$
h=-\arg\lambda(z_0,w)/(\alpha w),\quad
H=-\arg\lambda(z,w)/(\alpha w),\quad
p=-\arg q/(\alpha w),\quad \rho=|\lambda(z_0,w)|.
$$

In the interior regime $p=0$. In the endpoint regime $-p=b_0-2+(m-X+d)+O(w)$ by the initial phase $\alpha b w+O(w^3)$ and marker increment through $n$. The derivative of the cell map is exactly its squared amplitude multiplier. Summing the angle expansion over the odd cell, whose sign sum is $-1$, gives

$$
\arg\lambda(z_0,w)=\alpha w(m+d)-\pi+O(mw^3),\qquad
(d/dw)\arg\lambda(z_0,w)=\alpha m+O(1).
$$

For the value one may substitute $z_A$ to exponentially small error. For the derivative sum the differentiated periodic ratios at $z_0$ as in the full-tail calculation. Hence $h=X-m-d+O(w)$ and $-h'\sim m/w$. There is a unique zero $w_*>0$ in this band, with $X(w_*)=m+d+O(1/m)$. Write $c_m=-h'(w_*)>0$, $r_m=\rho(w_*)\in(0,1)$. Limits approaching this zero below are taken with $m$ fixed.

### Uniform estimates before a long segment

Let $K$ be the first long segment or infinity. For $0\le j<K$ put

$$
B_j=\sum_{j<l<K}\beta^{l-j}t_l+\beta^{K-j}
$$

omitting the last term for infinity. Then

$$
|H-h|+|e_0+p|\le C_1 B_0,\qquad
e_j-e_{j-1}=-H-(2d+O(w))t_j+O(B_j)\quad(1\le j<K).
$$

Indeed at the true energy write the right response after segment $j$ as $a+u_j$. The long segment shares $m$ sites with F and its different input costs $O(w)$ before contraction. The short map contracts $u_j+2wt_j$ by at most $\beta$ after choosing its exponent sufficiently small. Thus $|u_j|\le C_2wB_j$. Its squared multiplier is $\lambda/(1-L(u_j+2wt_j))^2$. The change of argument is $-(4/g+O(w))wt_j+O(wB_j)$, giving the recurrence.

The response after the first marker differs from $a$ by $O(wB_0)$ also in energy derivative by Cauchy's estimate on a slightly larger disc. At fixed initial potential the shared first segment bounds the root effect by $O(we^{-cm}B_0)$. The change of the first normalized square in argument is $O(wB_0)$ by summing the geometrically decaying log changes backwards, with energy contribution $O(mwe^{-cm}B_0)$ and the same bound for normalization errors after summation. When the first site is P, the nonzero phase derivative thus moves its stationary potential by only $O(wB_0)$, with the same exponentially small total root effect. Finally $\partial_z\log\lambda=O(m)$. This proves the initial estimate without any factor depending on the number of segments.

With $H_-=\max(0,-H)$, $\theta=\sqrt\beta$, each positive $t_j$ requires $e_j=0$ and hence $t_j\le C_3(H_-+B_j)$. This also holds at zero. Backwards induction using $\sum_{l\ge1}(\beta/\theta)^l=o(1)$, or the supremum for infinite $K$, gives

$$
t_j\le C_4(H_-+\theta^{K-j}),\qquad B_0\le C_5(\beta H_-+\theta^K).
$$

If a short P precedes the first long segment, let $l$ be the last such index. Summing over the F segments after $l$ gives $-c_1\ge e_{K-1}=-(K-1-l)H+O(\beta)$, hence $H>0$ and $KH\ge c_1/2$. Summing through $l$ from $e_0\le0$ gives $lH\le C_6\theta^{K-l}$. This contradicts $l/K\ge1/(K-l+1)$. Therefore before a finite $K$ all segments are short F and $H=h+O(\beta^K)$.

### Height produced by a long segment

Evaluate the following at $z_0$. Define

$$
D(t)=VU_t(a)-a,\quad A(t)=D(t)/(1-CD(t)),\qquad
f(w,x,t)=\frac{\Im(e^{-i\alpha wx} A(t))}{2\alpha w^2s^2}.
$$

On a neighbourhood of $0\le x\le2$, $0\le t\le1$,

$$
f(w,x,t)=(2-x)t-dt^2-\frac{1+s}{s}(2-x)+\frac{1-s}{s}+O(w)
$$

also through second derivatives in $x,t$. Indeed $a=UV(a)+O(we^{-cm})$ by the common prefix. Expand

$$
a=r+\frac{2sw}{1-s}+O(w^2),\quad V(a)=r+O(w^2),\quad
U_t(a)=r+2s(1-t)w+O(w^2),
$$

$$
VU_t(a)=r+2s^2(1/(1-s)-(1-t))w+O(w^2).
$$

Use $D(t)=VU_t(a)\,UV(a)[2w-2w(1-t)U_t(a)V(a)]+O(we^{-cm})$ and $A=D+CD^2+O(w^3)$ with $C=-i/g+O(w)$. Uniform analytic denominators give the derivative estimates. Thus $f$ is strictly concave in $t$ and strictly increasing in $x$ with derivative at least $1/(2s)$. The maximum $f_*(w,x)$ over fractions has a unique zero $x_*(w)=2-u_c+O(w)$ and is real analytic near it since the maximizing fraction there is interior, $(2-x)/(2d)+O(w)$. Write $x_m=x_*(w_*)$.

The exact iteration, used below even for unbounded $j$ at fixed $m$, is

$$
F^j(a+v)-a=\frac{\lambda^j v}{1-C(1-\lambda^j)v}.
$$

## Accumulation with a saturated initial marker

Assume $u_c<b_0<2$. Write $z_F=z_0$, $q_F=q$, $Y_F=Y_0$, $p_m=p(w_*)$. Then $p_m=2-b_0+O(1/m)$, $x_m=2-u_c+O(1/m)$, so $0<p_m<x_m<2$. At $w_*$ the unique oriented optimum is the reference, with no interior site. On either side sufficiently close, $Y>Y_F$, and

$$
\lim_{w\uparrow w_*}(w_*-w)\log(Y-Y_F)=\frac{x_m-p_m}{c_m}\log r_m,
$$

$$
\lim_{w\downarrow w_*}(w-w_*)\log(Y-Y_F)=\frac{p_m}{c_m}\log r_m.
$$

On the left the first interior site after the initial marker occurs at the first long segment $K$, with $(w_*-w)K\to(x_m-p_m)/c_m$. On the right all lengths are short and the first P occurs at index $J$ with $(w-w_*)J\to p_m$. Every later marker is P with a common potential.

### The first change

If a long segment occurs, all earlier ones are short F by the uniform estimates. Hence

$$
e_{K-1}=-p-(K-1)h+O(\beta+K\beta^K).
$$

The long-segment conditions keep $p+Kh$ in a compact subinterval of $(0,2)$ after the band is narrowed. If no long segment occurs and $H\ge0$, all fractions vanish, and bounded offsets require $H=h=0$. If $H<0$ and there is no long segment, then $h<0$ and $B_j=O(\beta |H|)$. There must be a first P since the offsets cannot grow without bound. Each subsequent F after P would make the next offset positive, so every later marker is P. Equality of successor counts forces their successors to coincide. Before the first P the sharper bound $B_j=O(\beta^{J-j}|H|)$ gives by summation

$$
J(-H)=p+O(|H|),\qquad |H-h|\le C\beta^J|H|.
$$

Here the first positive fraction is $O(|H|)$ by the short-segment estimate.

### Uniform comparison and the fixed-period limit

For a long segment with fraction $t$ write the subsequent response as $a+v$. Its first $m-O(1)$ sites agree with the short reference, so $v=O(w e^{-c'm})$. A trial continuation with the same prefix is also allowed. With $D_v=VU_t(a+v)-a$ the exact change at the first marker is

$$
\eta=\frac{\lambda^K D_v}{1-C(1-\lambda^K)D_v}.
$$

On an energy disc of radius proportional to $1/(1+mK)$ around $z_F$ we have $|\lambda|^K\le C_1\rho^K$ by the log derivative. The response change is $O(w\rho^K)$ and its derivative $O((1+mK)w\rho^K)$. The isolated root therefore shifts by

$$
q_F\eta(z_F)+O(|q_F|(1+mK)w^2\rho^{2K}).
$$

This follows by the single-site determinant equation, first locating the root in that disc and then substituting the displacement. Put $Q=2|q_F|\alpha w^2s^2$. Replacing $v$ by zero costs $O(e^{-c'm}/w)$ after scaling and dropping $\lambda^K$ in the denominator costs $O(\rho^K)$. Uniformly in $K\ge1$ the candidate height satisfies

$$
(Y_{\rm cand}-Y_F)/(Q\rho^K)=f(w,p+Kh,t)+O(e^{-c''m}).
$$

For $h\le0$ this lies strictly below zero since $p$ stays uniformly below $x_*(w)$. This excludes long segments in that range and proves the centre and right selection. For $h>0$ a long segment is necessary. Comparison with the reference gives $Kh\ge c_2>0$, hence $K\to\infty$ as $h\downarrow0$.

At fixed $m$ the preceding exponential error in $m$ alone does not tend to zero. Instead $H=h+O(\beta^K)>0$ and $H/h\to1$. Restart after the first long P. An infinite short continuation is impossible since it would consist of F with unbounded downward drift. For the next long index $K'$ the same short-segment estimates at the actual energy apply starting with zero offset. They give $K'H\ge c_1/2$ and rule out intervening short P by the last-positive-index argument. Thus $v=O(w\beta^{K'})\to0$. The normalized error is now $o_m(1)$ uniformly for optimizers. For a trial continuing immediately with the reference we have $v=0$ and the error is $O_m((1+K)\rho^K)$.

Reference comparison gives $\liminf(p+Kh)\ge x_m$. If $p+Kh\ge x_m+\varepsilon$ along a subsequence, move the first long segment one step earlier, optimize its fraction for $f$ and continue with the reference. The arguments of $f_*$ differ by $h$ and both values are bounded below by a positive constant. The resulting gain divided by the old upper bound tends to $1/r_m>1$. Hence $p+Kh\to x_m$. The segment count limits now follow on both sides using $h'(w_*)=-c_m$.

### Height and regularity

On the left the gain is at most $C_m\rho^K$. Taking $j=\lceil(x_*(w)-p)/h\rceil+1$ with optimal fraction for the leading function and reference continuation gives at least $c'_m h\rho^j$. On the right set $a_+=-h>0$. Replacing $D_v$ above by $2wt+v$ gives the upper bound $C_m\rho^J$. Take $j=\lceil p/a_+\rceil+1$ and raise only site $n+jm$ of the reference by $y=\delta_m a_+$ for small fixed $\delta_m>0$. Its normalized square is $q_F\lambda^j$ with argument in $[\alpha w a_+,2\alpha w a_+]$. The single-site formula gives displacement $q_F\lambda^j(y+O_m(y^2))$ and a gain at least $c''_m a_+^2\rho^j$. Taking logarithms yields the two limits.

Every left neighbourhood contains a tie. Otherwise each finite marker prefix would be locally constant there by compactness and uniqueness, hence constant on that connected interval. This contradicts the finite first long index at each point and its divergence at the centre. Slope separation makes these ties strict positive first derivative jumps. At the centre the height has the same pointwise Peano expansions to every finite order as $Y_F$ since both limits are strictly negative. No real analytic neighbourhood is possible by strict gain.

For example, the reference equations at $\gamma=3/2$, $m=21$ give approximately $w_*=0.0652179128671$, $p_m=1.00967925$, $x_m=1.45438690$. Such numerical values do not determine the cutoff in the asymptotic theorem.

## Two switching sequences on the left

Continue in the endpoint regime with fixed sufficiently large odd $m$. For $\delta=w_*-w\downarrow0$ write $x=x_m$, $r_*=r_m$, $c=c_m$, $U_0=(x-p_m)/c$, $W_0=x/c$ and $Q=2|q_F|\alpha w^2s^2$. Thus $0<U_0<W_0$. Denote a candidate by $(k,l)$ if the initial marker is followed by $k-1$ short F segments and one long P, then by infinitely repeated blocks of $l-1$ short F segments and one long P. The two long fractions may differ.

All optimizers have this form. Indeed the first long index satisfies $k\delta\to U_0$. From that P the next long segment has only short F predecessors, and the lower margin at each long P forces all such successors to agree. Between repeated sites the reset phase gives $lH$ in a compact subinterval of $(0,2)$ and $H/h\to1$. The least repeating length is $lm+2$ since each block has exactly one interior site.

Use the analytic comparison

$$
B(w,X_0)=f_*(w,X_0)-\rho f_*(w,X_0+h),\qquad
B(w,\xi(w))=0,\qquad \xi(w_*)=x .
$$

At the centre $B_{X_0}=(1-r_*)f_{*,X_0}>0$. Define reference points by

$$
p(a_k)+k h(a_k)=\xi(a_k),\qquad l h(b_l)=\xi(b_l).
$$

These are analytic in $1/k$ and $1/l$ near zero, respectively, with $w_*-a_k=U_0/k+O_m(k^{-2})$ and $w_*-b_l=W_0/l+O_m(l^{-2})$. Their spacings are asymptotic to $U_0/k^2,W_0/l^2$ by analytic expansion.

### Two successive optimizations

With $a$ the short-map fixed point, write the exact equations for the periodic entrance $d_1$ and root as

$$
d_1=F^l VU_v(d_1),\qquad z=w+i\gamma+F_n F^k VU_t(d_1).
$$

Replace $d_1$ by $a$ and optimize the fraction $t$ to obtain $z_k$, height $G_k$ and derivative $q_k>0$ with respect to the actual potential at the first long endpoint. Use the branch with $p+kh$ near $x$. Denote the fully optimized height by $G_{k,l}$. Write $h_k,\rho_k,f_{k,*}$ for the functions evaluated using $z_k$ in place of $z_F$, keeping the phase argument independent. For $l/k$ bounded above and below away from zero, $lh$ in the stated compact interval and $N=k+l+1$,

$$
G_k=Y_F+Q\rho^k[f_*(w,p+kh)+O_m(N^d\rho^k)],
$$

$$
G_{k,l}=G_k+2q_k\alpha w^2s^2\rho_k^l
[f_{k,*}(w,lh_k)+O_m(N^d\rho_k^l)].
$$

Here and below $d$ in polynomial error factors denotes a fixed exponent which may be increased. With both phases near $x$, the optimizing pair is unique and interior, and the bracket errors admit one amplitude derivative at the same exponential rates.

For the first formula, replace $\lambda^k$ by an independent variable $u$ in the exact iteration. The entrance change is $uA(t)+O_m(u^2)$ and the root is $z_F+q_F uA(t)+O_m(u^2)$. Restoring the energy dependence on a disc of radius proportional to $1/k$ costs only polynomial factors in fixed-order derivatives. Taking imaginary parts and using the strict negative curvature after scaling by $\rho^k$ proves the first formula.

For the second, hold $t$ fixed and expand the periodic entrance using the independent power $\lambda^l$. The change is $\lambda^l A(v)+O_m(|\lambda|^{2l})$. It enters as a self-energy at the first long endpoint. The first and second derivatives in that input retain the factor $\lambda^k$ from the preceding iterate. Replacing the energy in the modulus raised to $l$ by the optimized one costs relative $O_m(l\rho^k)$ uniformly in $t$. Thus the objective scaled by $\rho^k$ and its first two parameter derivatives change by $O_m(N^d\rho_k^l)$. The first fraction moves at most this far and substituting it back costs $O_m(\rho^k N^{2d}\rho_k^{2l})$ in height. The linear response at the optimized first fraction uses its real positive $q_k$. The same scaled curvature argument now applies to $v$, and implicit differentiation of the two successive stationary equations gives the derivative claims. This keeps the error at the smaller scale required for changes of the repeating word.

In an optimizer $lh\to x$. A fixed separation below $x$ loses to $G_k$ and a fixed separation above it loses to $l-1$ by a gain ratio tending to $1/r_*$, since $l(h_k-h)=o(1)$. Therefore $l\delta\to W_0$ and $l-k$ grows at least linearly in $k$.

### The effect of the shifted energy

Let $t_*$ maximize the leading fraction objective and use a star for central values. Set

$$
D_0=-q_{F,*}e^{-i\alpha w_*(x-p_m)} A_*(t_*(w_*,x)),\qquad
\beta=\Im(\partial_z\log\lambda)_*,\qquad
\eta=\beta D_0/(\alpha w_*c).
$$

The zero of $f_*$ makes $D_0$ real and differentiation in its phase argument gives $Q_* f_{*,X_0}(w_*,x)=\alpha w_*D_0>0$. Each ratio has log derivative $i/g+O(w)$ and $\lambda$ is the product of the squared ratios, so $\beta=2m/g+O(1)>0$.

For fixed $t$ write $R=q_F\lambda_F^k A(t)$. When $k\delta\to U_0$, expanding the energy-dependent power in the independent-variable equation gives

$$
z(t)=z_F+R+k(\partial_z\log\lambda)_*R^2+
O_m(\rho^{2k}+k^2\rho^{3k}).
$$

In fact the additional Taylor errors in the ratio of powers are $O_m(k\delta |z-z_F|+k^2|z-z_F|^2)$. The expansion holds also in one $t$ derivative by uniform analytic extension. The optimized fraction differs from $t_*$ by $O_m(k\rho^k)$, costing $O_m(k^2\rho^{3k})$ in value. Since $R/\rho^k\to-D_0$ at $t_*$,

$$
G_k-Y_F-Q\rho^k f_*(w,p+kh)=(\beta D_0^2+o_m(1))k\rho^{2k},
\qquad h_k-h=(c\eta+o_m(1))\rho^k .
$$

The real displacement survives at a phase where the leading height term vanishes.

### The two envelopes

At fixed $k$ divide $G_{k,l}-G_{k,l+1}$ by $2q_k\alpha w^2s^2\rho_k^l$. This gives $B_k(w,lh_k)+O_m(N^d\rho_k^l)$, where $B_k$ uses the shifted energy throughout. In a small comparison band its amplitude derivative is $lh'_k B_{k,X_0}+O_m(1)<0$ since $h'_k-h'=O_m(N^d\rho^k)$. Thus adjacent tail indices exchange once at $T_{k,l}$. Extend the band slightly for reference points on its edge. At $b_l$ the change of the function at fixed argument is $O_m(\rho^k)$, while the argument displacement is $l(c\eta+o_m(1))\rho^k$. The mean value theorem gives

$$
T_{k,l}=b_l+(\eta+o_m(1))\rho(b_l)^k
$$

when $k(w_*-b_l)\to U_0$. In particular the crossings increase with $l$ and have spacing asymptotic to $W_0/l^2$. The adjacent signs give the unique winner between successive crossings and exactly the two neighbours at a crossing within that fixed initial index. The comparisons point inward at the boundaries of the band.

Let $M_k$ be this local envelope. Both phase bands can be chosen so $l>(1+\epsilon)k$. Then $M_k-G_k$ and its derivatives on each analytic piece are $O_m(N^d\rho^{k+l})$ for the active $l$. Hence

$$
(M_k-M_{k+1})/(Q\rho^k)=B(w,p+kh)+O_m(k^{d'}\rho^k).
$$

This is continuous with derivative $(p'+kh')B_{X_0}+O_m(1)<0$ on the pieces, locally involving only finitely many tail choices. The endpoint signs give a unique exchange $S_k$. Its distance from $a_k$ is at most polynomial times $\rho(a_k)^k$, first using a slightly larger exponential base and then substituting back. At $a_k$ the refined value of the normalized difference is

$$
[\beta D_0^2(1-r_*^2)/Q_*+o_m(1)]k\rho(a_k)^k .
$$

Both slopes are asymptotic to $-kc(1-r_*)f_{*,X_0}(w_*,x)$, so

$$
S_k=a_k+[(1+r_*)\eta+o_m(1)]\rho(a_k)^k .
$$

These crossings also increase strictly and no large index is skipped. Every true optimizer lies within the two comparison bands and all trial controls are admissible. This gives the actual global envelope.

### Near coincidences

When $b_l-a_k=o(k^{-2})$, the extended tail thresholds satisfy $T_{k+1,l}<T_{k,l}$ by their common base $\rho(b_l)$ and positive coefficient. There cannot be another point of either sequence at this scale. The exact local order as amplitude increases is

| Condition | Successive maximizing indices |
| --- | --- |
| $S_k>T_{k,l}$ | $(k,l)$, $(k,l+1)$, $(k+1,l+1)$ |
| $T_{k+1,l}<S_k<T_{k,l}$ | $(k,l)$, $(k+1,l+1)$ |
| $S_k<T_{k+1,l}$ | $(k,l)$, $(k+1,l)$, $(k+1,l+1)$ |

At equality the corresponding three words tie. Four cannot tie here. With $\epsilon_k=\rho(a_k)^k$ a ratio $(b_l-a_k)/\epsilon_k$ in a compact subinterval of $(r_*\eta,\eta)$ gives a direct merger. Outside the closed interval at a fixed positive distance the two changes are separate. Near its endpoints the exact envelope comparison is needed.

Differentiating the normalized differences at their zeros gives positive jumps asymptotic to

$$
J_k^{(1)}\sim Q_*\rho(S_k)^k kc(1-r_*)f_{*,X_0}(w_*,x),
$$

$$
J_{k,l}^{(2)}\sim 2q_k\alpha w_*^2s^2\rho(T_{k,l})^l
lc(1-r_*)f_{*,X_0}(w_*,x).
$$

The second expression is for an isolated tail change with $q_k$ evaluated there, using $\rho_k^l/\rho^l\to1$. At a merger the first expression still applies since the tail contribution is smaller.

## Variation with coupling

Take a nondegenerate compact coupling interval $I$ strictly within the endpoint regime with $B=b-b_0$ constant. Fix an odd $m$ sufficiently large uniformly on $I$. Except on a set of Hausdorff dimension zero the two changes are eventually separate. Yet couplings giving infinitely many strict direct mergers contain a dense countable intersection of relatively open sets in $I$.

Indeed $p_m=2-b_0+O_I(1/m)$ and $x=2-u_c+O_I(1/m)$ hold in $C^1(I)$. Use variables $\gamma$ and $v=X-m-d$ so $w=\pi/(\alpha(m+d+v))$. On a fixed small complex neighbourhood the free attracting ratio stays uniformly inside the unit circle, the high root stays simple and the maps continue analytically. Extend real and imaginary parts by reflection. Sum the individual log ratios before subtracting the parity constant. The cubic remainder over the cell is $O_I(mw^3)$ and the endpoint errors are $O_I(w^2+e^{-c'm})$. After division by $w$, Cauchy estimates on smaller discs preserve the $O_I(1/m)$ bounds in first derivatives. Since $h=v+O_I(1/m)$ with $h_v=1+O_I(1/m)$, the central $v$ and its first derivative are $O_I(1/m)$. Apply the implicit function theorem at the interior fraction and the simple zero of $f_*$. The same argument works for any prescribed fixed derivative order. For this fixed $m$ the strict signs and curvatures used in the comparisons have uniform margins.

Consequently $R=W_0/U_0=x/(x-p_m)$ has derivative bounded below by a positive constant. In the limit $b$ decreases strictly with negative derivative in $\gamma$ and $u_c$ has positive derivative. Thus $p_m$ increases and $x$ decreases for large $m$. Define

$$
L_k(\gamma)=\xi(a_k)/h(a_k)=kR(\gamma)+D(\gamma)+O_I(k^{-1}).
$$

The expansion holds in $C^1$ since $a_k$ is analytic in $1/k$. Hence $L_k'\asymp_I k$. For any $\max_I r_*<r_1<1$, a merger or triple tie requires $|L_k-l|\le C_I k^2 r_1^k$ by the amplitude displacements and reference derivative. Each level is covered by $O_I(k)$ intervals of length $O_I(kr_1^k)$. All positive powers of these lengths are summable, proving the dimension bound.

Conversely in any open subinterval a sufficiently large $k$ makes $L_k$ pass an integer $l$ with a quarter of a unit on both sides. There $b_l-a_k$ takes both signs with endpoint magnitudes comparable to $k^{-2}$. By continuity it attains $(1+r_*)\eta\rho(a_k)^k/2$, strictly within the merger range with uniform margin after scaling. This persists on an open set. The union over $k$ beyond any threshold is open and dense, giving the claim by the Baire category theorem. No classification of a specified rational coupling follows from this argument.

## Reducing the two sequences to a phase

Retain the compact interval $I$ and the fixed large odd $m$. Put $A=U_0^2/W_0$, $R=W_0/U_0>1$. Since $L_k=k\,\xi(a_k)/(\xi(a_k)-p(a_k))$, the constant shift equals

$$
D=-U_0\,\partial_w\left(\frac{\xi}{\xi-p}\right)_{w=w_*}.
$$

The difference $L_k-kR$ is analytic in $1/k$, with expansion $D+O_I(1/k)$. Also $\log\epsilon_k=k\log r_*+O_I(1)$ where $\epsilon_k=\rho(a_k)^k$. Extend the second reference equation to real index $v$ near infinity. Its solution $b(v)=w_*-W_0/v+O_I(v^{-2})$ has derivative $W_0/v^2+O_I(v^{-3})$. Since $a_k=b(L_k)$, averaging the derivative on the segment to $l$ gives, uniformly for $|l-L_k|$ bounded,

$$
b_l-a_k=\frac{A}{k^2}(l-L_k)(1+O_I(1/k)).
$$

This multiplicative estimate retains exact zeros and signs.

Write $d_k$ for the distance from $S_k$ to the nearest actual change of repeating index, including zero at a simultaneous change. Give it the sign of tail amplitude minus initial amplitude to obtain $\Delta_k$, choosing either sign at a distance tie. For $\max_I r_*<r_1<1$,

$$
d_k=\frac{A}{k^2}\|L_k\|_{\mathbb R/\mathbb Z}(1+O_I(1/k))+O_I(r_1^k).
$$

Indeed the closest tail reference is within $(1/2+o(1))A/k^2$ while the neighbouring initial crossings are about $U_0/k^2>A/k^2$ away. Only the two initial-index continuations near that point are needed. Direct mergers have exponentially small reference separation. If the closest choice changes, minimizing the two distance bounds gives the same error. When $|l-L_k|\le1/4$ the signed formula is

$$
k^2\Delta_k/A=(l-L_k)(1+O_I(1/k))+O_I(k^2r_1^k).
$$

## Critical counts with prescribed index residues

Put $x=R(\gamma)$ and use the inverse coupling map to regard the coefficients as functions of $x$. Denote the nearest repeating switch by its index $l_k$. For almost every coupling, simultaneously for every bounded interval $J$, modulus $q\ge1$ and residues $r,s$, the number of indices from any sufficiently large fixed start through $K$ with

$$
(k,l_k)\equiv(r,s)\pmod q,\qquad k^3\Delta_k/A\in J
$$

is $|J|\log K/q^2+o(\log K)$. The error need not be uniform in these choices.

### Counting on a differentiable curve

For $F$ of class $C^1$ on an open interval, for almost every $x$ the number of pairs $1\le j\le K$, $h\in\mathbb Z$ with $j(h-jx-F(x))\in J$ is $|J|\log K+o(\log K)$ for all bounded intervals. We prove this assertion with its two possible limiting measures. Use column vectors and set

$$
u_x=\begin{pmatrix}1&x\\0&1\end{pmatrix},\qquad
g_t=\operatorname{diag}(e^t,e^{-t}),\qquad
\mathcal A_x=u_x\mathbb Z^2+(F(x),0)^T.
$$

If the parameter set on each rational line in the graph plane is null, Theorem 2.1 of Frączek, Shi and Ulcigrai gives genericity of $g_t\mathcal A_x$ for compactly supported continuous tests, almost everywhere. The law is Haar probability on unimodular lattices with a uniform translation on their tori. Cut the parameter interval at integers and translate each piece into $[0,1]$, preserving the base lattice. Exhaust its interior by compact intervals and extend at either end by a quadratic matching the value and derivative with nonzero quadratic coefficient. This preserves the null intersection condition.

For $F=a+bx$ with $v=(a,b)^T$ rational, $g_tu_x(\mathbb Z^2+v)$ differs from the given orbit only by vertical displacement $be^{-t}$. The stabilizer of $v$ modulo integers in $\mathrm{SL}_2(\mathbb Z)$ has finite index. Diagonal flow on the corresponding lattice cover is ergodic for Haar probability. Indeed an invariant square-integrable function is invariant under both unipotent subgroups by contraction under conjugation in the appropriate time direction and strong continuity. These generate the group. Birkhoff's theorem gives simultaneous genericity for continuous compactly supported tests by separability. In local coordinates $n_y^- g_\tau u_x$ with lower unipotent $n_y^-$, Haar measure is equivalent to Lebesgue measure. Fubini gives suitable $y,\tau$ for almost every $x$. Removing the contracting factor and a fixed time shift preserves averages, as does the vanishing vertical displacement, by uniform continuity under small group translations.

Consequently in this case the limit uses a uniform translation of exact order $d$, the least denominator of $v$, above a Haar base. Indeed primitive columns modulo $d$ form a single orbit. Lift the second component to a nonzero integer and add multiples of $d$ to the first to avoid all primes of the second prime to $d$, using the Chinese remainder theorem. The coprime column can be completed to determinant one.

For a general curve take the countable union of the rational-line intersections and apply the affine result on each, ignoring vertical lines. Exhaust the complement up to a null set by compact sets $K_0$ in the parameter interval. There exists a nonnegative $C^1$ function vanishing exactly on $K_0$. Use products of squared endpoint distances in bounded complementary intervals and squared distances at the two exterior ends. Both the function and derivative tend uniformly to zero on shrinking intervals. Adding a scalar multiple of this function to $F$ preserves the values on $K_0$ and, by Fubini in the scalar, gives null intersections with all rational lines for almost every multiple. Apply the first case and restrict back to $K_0$.

### Height control and conversion to sums

Use the region $1<y\le e$, $-\xi y\in J$ in coordinates $(\xi,y)$. Its area is $|J|$. Torus averaging gives this mean count for uniform shifts. For order $d$, summing counts over all shifts of order dividing $d$ gives the count in $d^{-1}\Lambda$ for base $\Lambda$. Since the region avoids zero, Siegel's mean value theorem gives total mean $d^2|J|$. Induction over divisors gives mean $|J|$ at each exact order, in agreement with the probability normalization of Ghosh, Kelmer and Yu, Theorem 3.2. Both laws give zero mass to points on the boundary.

Write $\alpha=\max(1,1/\rho)$ for shortest base length $\rho$. The count in any translate is at most $C_J\alpha$ by parallel lines spaced $1/\rho$ with point spacing $\rho$ and the absolute upper bound on $\rho$. This planar height is the inverse minimum subgroup covolume including the full lattice. Kleinbock, Shi and Weiss, Theorem 1.3, give convergence of the base averages of $(\alpha-M)_+$ for all positive integers $M$ on a common full measure set. Integrability follows also from $\Pr(\rho<\delta)\le\pi\delta^2$ by Siegel's theorem.

Multiply the count by a continuous cutoff equal to one up to height $M$ and zero from $2M$ upwards. The product is bounded with compact support by the lattice compactness criterion and compact torus fibres. The only possible discontinuities have measure zero. Genericity therefore gives its mean. The omitted part is at most $2C_J(\alpha-M/2)_+$ for even $M$, whose limiting mean tends to zero. The time integral up to $T$ of the full count is thus $T|J|+o(T)$.

The vector $(jx+F(x)-h,j)$ satisfies the height requirement for times $[\log j-1,\log j)$ and its coordinate product is preserved. Integrals to $\log K-1$ and $\log K$ bound the desired count below and above up to finitely many initial terms. Take rational endpoints first, then approximate from both sides to include all bounded intervals with any endpoints.

### Actual switching amplitudes

Analytic expansion of $\xi/(\xi-p)$ along $a_k$ gives

$$
L_k=kx+D(x)+C(x)/k+O_I(k^{-2}).
$$

For $k=qj+r$, $l=qh+s$ with residues between zero and $q-1$, put $F=(rx+D-s)/q$. Then

$$
k(l-kx-D)=q^2(1+r/(qj))j(h-jx-F).
$$

Ignore $j=0$. Boundedness of the left side forces $|l-L_k|=O_I(1/k)$ and the nearest switch is unique. Conversely a bounded scaled actual distance implies this proximity for the chosen $l=l_k$. In either case the signed estimate gives

$$
k^3\Delta_k/A=k(l-kx-D)-C(x)+o(1).
$$

The constant shift matters for individual signs. Translate the interval by $C(x)$, squeeze by arbitrarily small endpoint changes, and use the counting result for all endpoints simultaneously. The cutoff $j\le(K-r)/q$ changes the logarithm by $O(1)$. Countable intersection and the bi-Lipschitz change of parameter prove the assertion.

In particular $0<d_k<a/k^3$ occurs asymptotically $(2a/A)\log K$ times for fixed $a>0$. Conditional on these encounters the sign, residue pair and $k^3d_k/a$ converge jointly to independent uniform laws on their respective spaces, the last on $[0,1]$. This makes no independence assertion across indices. Cutting at $S_k\le w_*-\delta$ replaces $\log K$ by $\log(1/\delta)$ since $w_*-S_k\sim U_0/k$. A shrinking choice of $J$ requires a separate argument.

## Sliding windows and successive gaps

Let $J$ have length $L>0$ and order the hits in the critical count without congruence restrictions by $t_i=\log k_i$. Put $I_0=J+C(x)$ and

$$
\Omega_u=\{(\xi,y):1<y\le e^u,\ -\xi y\in I_0\},\quad
N=\#(\mathcal A\cap\Omega_u),\quad u>0.
$$

For almost every coupling the number of hits in $(t,t+u]$ for $t$ uniform in $[0,T]$ tends in distribution as $T\to\infty$ to $N$. Here $\mathcal A$ has the uniform-shift law if $D(x)\notin\mathbb Q+x\mathbb Q$. Otherwise take the exact-order law of order $q$ given by the common denominator of the rational affine coefficients of $D(x)$, unique off rational $x$.

Indeed the convergence on compactly supported tests is weak convergence since the limiting mass is one. Boundary hits have probability zero, so it applies to each count event. Each discrepancy between approximate and actual hits at large indices requires the approximate value to be arbitrarily close to an endpoint. Each affects at most $u$ units of time. The count through $e^{T+u}$ for these endpoint intervals, followed by shrinking them, gives a vanishing relative discrepancy.

Both laws have mean $Lu$. For the uniform shift, averaging first on the torus and then using Siegel's formula gives, with $f=1_{\Omega_u}$,

$$
\mathbb E[N(N-1)]=
\mathbb E_\Lambda\sum_{0\ne v\in\Lambda}\int f(z)f(z+v)\,dz
=|\Omega_u|^2 .
$$

Thus the limiting variance is $Lu$. This calculation concerns the limiting law. Weak convergence alone would not give convergence of second moments along the curve. For related two-point statistics of directions see El-Baz, Marklof and Vinogradov.

### Large counts

Let $\ell_\theta(b)$ be total intersection length on the line of direction $\theta$ at signed normal displacement $b$. Write $J_2(q)=q^2\prod_{p\mid q}(1-p^{-2})$. For fixed $u$ the uniform-shift tail is

$$
\Pr(N\ge M)\sim\frac{1}{3\zeta(2)M^3}
\int_0^\pi\int_{\mathbb R}\ell_\theta(b)^3\,db\,d\theta .
$$

For order $q$ the answer is

$$
\Pr(N\ge M)\sim\frac{\varphi(q)}{2J_2(q)\zeta(2)M^2}
\int_0^\pi\ell_\theta(0)^2\,d\theta .
$$

Both integrals are positive and finite since the region is bounded with interior. The third moment in the first case and the second moment in the second diverge.

Indeed put the region in a disc of radius $R_0$ about zero. Large counts require a shortest length $\rho<\rho_0<1$ where $1/\rho_0>2(q+1)R_0$, using $q=1$ for the uniform shift. There is only one pair of opposite primitive vectors this short, by the determinant bound. Choosing one angle in $[0,\pi)$ gives unconditional density $\rho\,d\rho\,d\theta/\zeta(2)$ by the primitive Siegel formula, obtained by absolutely convergent Möbius inversion. Only one parallel row can meet the region. Its count is $\ell_\theta(b)/\rho+O(1)$ uniformly, since straight and quadratic boundaries cut a line in a bounded number of intervals, including coincident edges.

For a uniform shift the displacement in the disc has unnormalized law $\rho\,db$, by the spacing $1/\rho$. Integrate up to $\rho=\ell_\theta(b)/(M\pm c)$ with $c$ bounding the count error. For exact order $q$ use the short primitive vector as first basis vector. A nonzero second shift coordinate forces distance at least $1/(q\rho)>R_0$. There are $\varphi(q)$ usable translations among $J_2(q)$, all with $b=0$. The two integrations give the stated powers and constants.

### Empty windows and sampling at hits

Write $V(u)=\Pr(N=0)$ and $V(0)=1$. Summing the portions of successive gaps that can see the next hit gives

$$
T^{-1}\sum_{t_i\le T}\min(t_{i+1}-t_i,u)\longrightarrow 1-V(u).
$$

The two end corrections total at most $O(t_1+u)$. Compare the entry and return relation in Marklof, Proposition 4. The empirical gap laws are tight since $t_i\sim i/L$ bounds their first moments. Every weak limit has right-continuous distribution function $F$ satisfying

$$
\int_0^u F(v)\,dv=u-\frac{1-V(u)}L
=\frac{\mathbb E[(N-1)_+]}{L}.
$$

This determines $F$ uniquely. In particular $1-F(u)=-V'_+(u)/L$.

### Small gaps

As $u\downarrow0$ the uniform shift gives $F(u)\sim Lu/\zeta(2)$. For exact order $q$ the answer is

$$
F(u)\sim\frac{u}{LJ_2(q)\zeta(2)}
\sum_{m\in\mathbb Z}r_q(m)(L-|m|/q)_+,\qquad
r_q(m)=q\prod_{p\mid\gcd(m,q)}(1-1/p).
$$

Here $m$ is a row label. Enclose the region between two rectangles $B_0=I'\times(1,1+h]$ of height $h=e^u-1$ and widths $L+O(h)$ by moving the horizontal endpoints by $O(h)$. In either rectangle all affine lattice points must be collinear, since determinants of two point differences have magnitude below one. Convexity makes the excess count exactly the number of unordered pairs with primitive difference. For uniform shifts the torus calculation restricted to primitive differences gives expectation $|B_0|^2/(2\zeta(2))$.

For exact order take a primitive difference $v=(s,t)$ with $t>0$, ignoring null horizontal directions. Given this vector the second basis column is $w_0+\alpha v$, $\det(v,w_0)=1$, with $\alpha$ uniform modulo one. Indeed $dv\,d\alpha$ is left invariant in these coordinates, since the fibre changes by a translation. The primitive vector formula fixes its factor $1/\zeta(2)$. On row $\det(v,z)=m/q$ possible starts are

$$
z=(j+a/q)v+(m/q)(w_0+\alpha v),
\quad j\in\mathbb Z,\quad 0\le a<q,\quad\gcd(a,m,q)=1.
$$

There are $r_q(m)$ possible $a$. For $m\ne0$ summing and averaging in $\alpha$ gives constant density $r_q(m)$ along the coefficient of $v$. Each nonzero integer Fourier frequency $n$ is killed by the integral when $q\mid nm$ and otherwise by the permutation $a\mapsto a+m$ modulo $q$. With $z=(x',y)$, $s=(m/q+tx')/y$. The coefficient differential is $dy/t$, and at fixed $y,t$ the other Jacobian is $ds=t\,dx'/y$. The contribution apart from $r_q(m)/(J_2(q)\zeta(2))$ is

$$
\int_0^h\int_1^{1+h-t}\int_{I'}
1_{I'}\!\left(x'+\frac{m/q+tx'}{y}\right)
\,dx'\,\frac{dy}{y}\,dt
=\frac{h^2}{2}(L-|m|/q)_++O(h^3).
$$

Only boundedly many labels occur. For $m=0$ put $z=\lambda v$ with $\lambda=j+a/q>1/h$. The Jacobian is $\lambda^{-2}$ and the allowed heights are $1<y\le(1+h)\lambda/(\lambda+1)$. The horizontal overlap is $L+O(h)$. Per unit residue the remaining factor is

$$
\sum_{\lambda>1/h}\frac{h\lambda-1}{\lambda^2(\lambda+1)}
\sim h^2\int_1^\infty(s^{-2}-s^{-3})\,ds=h^2/2
$$

by a Riemann sum dominated in the tail by $s^{-2}$. There are $r_q(0)=\varphi(q)$ residues. Monotonicity squeezes the excess for the actual region. Finally take difference quotients of the integrated law on either side of $u$ with relative increment tending to zero after the small-$u$ limit. This proves the two slopes. For example, if $q=1$ and $L=2$, the two additional rows $m=\pm1$ contribute as well as the central row.

## Selecting the translation law

For every compact nondegenerate coupling interval in the strict endpoint regime with fixed $B$, and all sufficiently large odd $m$, $D_m=D$ is not a real affine function of $R_m=R$. Hence for almost every coupling, simultaneously for such $m$, the law is the uniform-shift law, with cubic count tail and small-gap slope $L/\zeta(2)$. The limits in observation time are taken at fixed $m$.

### Removing the common phase

Use $\epsilon=2w/\tau$, $H_0=(1+s)/(1-s)$, $r=-i/\gamma$. Here $a$ denotes the alternating response, with $z_A=w+i\gamma+a$, $a=U(r)$, $r=V(a)$. Then

$$
1/a-a=i(\gamma+\gamma^{-1})+\tau\epsilon,\qquad
a(0)=r,\qquad v=\log(a/r),\qquad v(0)=0.
$$

The fixed points of $M=UV$ are $a,1/r$ and

$$
\frac{M^j(u)-a}{1-rM^j(u)}=(ar)^{2j}\frac{u-a}{1-ru}.
$$

For odd $j$, $F_j=M^{(j-1)/2}U$. Differentiate the cross ratio using $U(a)/(1-rU(a))=a/(1-a^2)$ to get

$$
F_j'(a)=(ar)^{j-1}a^2
\left(\frac{1-ar}{1-a^2}\right)^2(1+O_I(e^{-c j})).
$$

Here derivatives act on the input. Likewise $F_m''/(2F_m')=a/(1-a^2)+O_I(e^{-cm})$. Differentiating both alternating fixed point equations in energy gives $1-\partial_z a=(1+a^2)/(1-a^2r^2)$.

For $\epsilon\asymp_I 1/m$ near resonance denote exponentially small errors, including first derivatives, by $\mathcal E_m$. The fixed points stay separated and the attracting multiplier stays uniformly inside the unit circle on a fixed small complex neighbourhood. Cross-ratio denominators stay away from zero near the attracting input. For relative accuracy of derivatives first extract the multiplier power, leaving an analytic nonvanishing factor. The actual short fixed point $a_m$ and reference energy $z_F$ differ from the alternating ones by exponentially small errors, by contraction and simplicity. Differentiating powers, changing their arguments by these errors or dividing by fixed powers of $\epsilon$ costs at most polynomial factors absorbed by reducing $c$.

Use $n=m-B-2$, $\lambda=F_m'(a_m)$ and $q_F=F_n'(a_m)/\partial_z(z-w-i\gamma-F_n(a_m(z)))$. Taking the continuous phases near resonance yields

$$
h=\frac{\pi-(m+1)\operatorname{Im}v-2\arg((1-ar)/(1-a^2))}{\epsilon}
+\mathcal E_m,
$$

$$
p-h=P(\epsilon)+\mathcal E_m,\quad
P(\epsilon)=\frac{(B+2)\operatorname{Im}v-\arg((1-a^2r^2)/(1+a^2))}{\epsilon}.
$$

The initial phase $\pi$ comes from the negative derivative at zero potential. The difference in lengths is even. Thus $\epsilon_*=\pi/m+O_I(m^{-2})$ and $h'(\epsilon_*)=-m^2/\pi+O_I(m)$, now differentiating in $\epsilon$.

### The optimized threshold

Set $l=1-t$. Replace the short fixed point by $a$ and $C$ in the period map by $a/(1-a^2)$. The long comparison amplitude becomes

$$
\mathcal A_\infty=\tau\epsilon\,ar(1-a^2)
\frac{1+(s-i(1-s)\epsilon)l}{1+s-i(1-s)\epsilon l}.
$$

Indeed substitute $U_t(a)=(1/r+\tau\epsilon l)^{-1}$ and $v_1=(1/r+a-U_t(a))^{-1}$ into $(v_1-a)(1-a^2)/(1-av_1)$. The leading amplitude is negative real times $\epsilon$. The zero of $\operatorname{Im}(e^{-i\epsilon X}\mathcal A_\infty)$ at bounded $X$ has positive slope. Its earliest value over all fractions is

$$
X(\epsilon)=\frac{\operatorname{Im}v+\arg(1-a^2)}{\epsilon}
-\max_{0\le l\le1}
\frac1\epsilon\arctan\frac{(1-s)s\epsilon l(1-l)}
{(1+s)(1+sl)+(1-s)^2\epsilon^2l^2}.
$$

The leading maximum is strict with negative second derivative at $l_0=1/(1+\sqrt{1+s})$ by $1-2l-sl^2=0$. Its location changes by $O_I(\epsilon^2)$, so evaluation there gives the value through second order. Simplicity of the normalized zero and strict curvature imply $x_*(w)=X(\epsilon)+\mathcal E_m$. The same holds for $\xi(w)$ since $\rho$ and its derivatives are exponentially small.

The equation $\sinh v-H_0(\cosh v-1)=i\epsilon$ gives

$$
v=i\epsilon-H_0\epsilon^2/2+ic_0\epsilon^3+O_I(\epsilon^4),\qquad
c_0=1/6-H_0^2/2.
$$

For $z=d_0/(1+d_0)$ define

$$
J(d_0)=2zc_0-2H_0z(1-z)-4z(1-z)(1-2z)/3 .
$$

Then $\operatorname{Im}\log(1+d_0 e^{2v})=2z\epsilon+J(d_0)\epsilon^3+O_I(\epsilon^5)$ for $d_0=s,-s,-s^2$, by Taylor expansion and conjugation symmetry. Set $G=(1+s)(1+sl_0)$ and $a_0=(1-s)sl_0(1-l_0)/G$. The even expansions of $P,X$ through degree two have coefficients

$$
P_0=B+2-b,\qquad X_0=1+2s/(1+s)-a_0=2-u_c,
$$

$$
P_2=(B+2)c_0-J(-s^2)+J(-s),\qquad
X_2=c_0+J(s)+a_0(1-s)^2l_0^2/G+a_0^3/3.
$$

The remainders are $O_I(\epsilon^4)$ with termwise differentiation by analyticity. In particular $X_0-P_0=b_0-u_c$ has a positive lower bound.

### A nonzero obstruction to affinity

Differentiate $h=u(\xi-p)$ at $u=1/k=0$. At $\epsilon_*$,

$$
R_m=\xi/(\xi-p),\qquad D_m=(R_m p'-(R_m-1)\xi')/h'.
$$

Thus, writing $R_0=X_0/(X_0-P_0)$,

$$
\begin{gathered}
R_m=R_0+O_I(m^{-2}),\qquad
m^3(D_m-R_m)=-2\pi^2 W_B+O_I(m^{-1}),
\\
W_B=R_0P_2-(R_0-1)X_2.
\end{gathered}
$$

Keep the integer $B$ fixed for analytic continuation. Affinity of $W_B$ in $R_0$ would imply on all $0<s<1$, after clearing denominators,

$$
X_0P_2-P_0X_2=A_1(X_0-P_0)+A_2X_0.
$$

As $d'=1-s\downarrow0$ the respective limits of $d'H_0,(d')^2c_0,d'P_0,X_0$ are $2,-2,-1,2$. For $d'z\to-\beta$ the limit of $(d')^3 J$ is $4\beta+4\beta^2+8\beta^3/3$. Use $\beta=1,1/2$ at $-s,-s^2$ and $(d')^2 J(s)\to-2$. Thus $(d')^3P_2\to22/3$ and $(d')^2X_2\to-4$. Multiplying the identity by $(d')^3$ gives $32/3$ on the left and zero on the right. The same continuation precludes constant $R_0>1$.

Choose three couplings where the evaluation matrix of $1,R_0,W_B$ is invertible. The expansion gives invertibility there for $1,R_m,m^3(D_m-R_m)$ for every sufficiently large odd $m$. Each rational affine equality now has at most countably many solutions by analyticity. Take the countable union and then include the separate null exceptions of the orbit theorem. Neither argument certifies a particular decimal coupling or an explicit minimum period.

## Location dependence of short gaps

Write the effective interval $I_0=(a,b)$, $L=b-a$, $R=\max(|a|,|b|)$, $B^2=b_+^2+(-a)_+^2$, and $D(r)=2(\cosh r-1)$. In this section $R,B,D$ denote geometric quantities. For $4R(e^u-1)<1$ and $RD(u)<L$ the exact uniform-shift law is

$$
F(u)=\frac{Lu}{\zeta(2)}+
\frac{B^2}{L\zeta(2)}
\int_0^u D(r)^2\sum_{m=2}^\infty
\frac{m-1}{m^5}\frac{1+D(r)/(2m)}{(1+(m-1)D(r)/m^2)^2}\,dr .
$$

The interval location enters first at degree five. In particular the coefficient at the centred interval is half that at $(0,L)$. The whole short-gap law determines the interval up to reflection for given $L$, since $B^2$ increases strictly with the absolute midpoint, using $B^2=L^2/2+2c^2$ for midpoint $|c|\le L/2$ and $(|c|+L/2)^2$ otherwise.

### Nonprimitive chords

All points in the window are collinear by the bound on determinants in the rectangle of width $2R$ and height $e^u-1$. Horizontal differences are null. Thus the excess count counts adjacent pairs. Write their difference as $m v$ with $v$ primitive and upward. Average the start over the torus and use the primitive mean formula. Changing from $v$ to the endpoint $z'$ gives

$$
L\int_0^u F(s)\,ds=\frac1{\zeta(2)}\sum_{m\ge1}\frac1{m^2}
\int_{z,z'\in\Omega_u,\ y<y'}1_{\{\text{all inner divisions outside}\}}\,dz\,dz'.
$$

Here inner divisions are the $m-1$ equal subdivision points. The first term gives $L^2u^2/(2\zeta(2))$. Use area coordinates $t=-\xi y$, $\lambda=\log y$, with primes at the endpoint. For $r=\lambda'-\lambda$ and $d=e^r-1$ the mark at proportion $p$ is

$$
t(p)=(1+pd)((1-p)t+pt'/(1+d)).
$$

This quadratic can leave the interval on only one side. Its weights sum to $1+Dp(1-p)$, so an upper excursion needs $b>0$, a lower one $a<0$. It suffices to test the two proportions $h=1/m$ and $1-h$, by concavity for an upper excursion and convexity for a lower one.

For the upper edge set $t=b-bDX$, $t'=b-bDY$. In the positive quadrant the two tests are

$$
(1-p)X+pY/(1+d)<p(1-p)/(1+pd),\qquad p=h,1-h.
$$

The intercepts and diagonal vertex are

$$
x_0=h/(1+hd),\qquad y_0=h(1+d)/(1+(1-h)d),\qquad
c_0=h(1-h)/(1+h(1-h)D).
$$

For $m=2$ the vertex lies on the single sloping edge. Neither intercept exceeds one, so the opposite boundary does not clip this polygon. Its area in the original coordinates is

$$
b^2D^2 c_0(x_0+y_0)/2
=b^2D^2 h^2(1-h)\frac{1+hD/2}{(1+h(1-h)D)^2}.
$$

Reflection gives the other side. The available length for $\lambda$ is $u-r$. Include the weight $m^{-2}$, integrate and differentiate on the right. The weighted series converges uniformly by comparison with $m^{-4}$, proving the formula.

### The next two terms

Writing $T_j=\zeta(j)-\zeta(j+1)$, we obtain

$$
F(u)-\frac{Lu}{\zeta(2)}
=\frac{B^2}{L\zeta(2)}
\left(\frac{T_4}{5}u^5+
\frac{T_4/6-3T_5/2+2T_6}{7}u^7+O(u^9)\right).
$$

Indeed $D^2=r^4+r^6/6+O(r^8)$ and the rational factor is $1+(-3/(2m)+2/m^2)D+O(D^2)$ uniformly. The seventh-order correction is strictly negative. Its numerator is a weighted sum with factor $1/6-3/(2m)+2/m^2$. The $m=2$ contribution alone is $-1/384$, the terms for $3\le m\le7$ are negative and the remaining positive part is at most $\int_7^\infty x^{-4}\,dx/6$.

## The density at all positive gaps

For $r>0$ put $q=e^r$, $h=q-1$, $D=h^2/q$ and $Z=L\zeta(2)$. With $m\ge1$, $n,j\in\mathbb Z$ and $0\le\alpha<1$, set

$$
p=(j+n\alpha)/m,\qquad T_{m,n}(p)=(1+hp)((1-p)t+pt'/q+mn/h).
$$

Define $A_m$ as the indicator that $T_{m,n}(p)$ lies outside $(a,b)$ for every pair giving $0<p<1$. Keeping only $n=0$ defines $A_m^\parallel$. The continuous density for $r>0$ is

$$
f(r)=\frac1Z\sum_{m\ge1}\frac1{m^2}
\int_a^b\int_a^b\int_0^1 A_m\,d\alpha\,dt'\,dt .
$$

Write $f_\parallel$ for the analogous upper bound and $F_\parallel$ for its integral from zero. The density error after $M$ terms is at most $L/(\zeta(2)M)$.

Indeed each pair consecutive in height has difference $m v$ for an upward primitive vector $v$. Average the start over torus shifts and integrate the marked lattice in the coordinates $dv\,d\alpha/\zeta(2)$ established above. Rescale diagonally to endpoints $z=(-t,1)$ and $z'=(-t'/q,q)$, keeping $v=(z'-z)/m$ and completing it with $w=(-m/h,0)$. The other points $z+jv+n(w+\alpha v)$ give precisely the test displayed above. The endpoint Jacobian is $m^{-2}$, and for log span $u$ the starting log height ranges over length $u-r$. Thus

$$
\int_0^u F(s)\,ds=\int_0^u(u-r)f(r)\,dr.
$$

For a third point the absolute determinant of the differences is $m|n|$, uniformly bounded on compact span ranges. Hence only finitely many off-line tests are needed. At fixed $m$ all boundary events have measure zero after omitting the fixed endpoints. Dominated convergence and the uniform series tail give continuity. Right differentiation proves the assertion.

### Exact onset of interference

For third height $y=1+hp$ and mark $t''$, the signed determinant is $h(t''/y-(1-p)t-pt'/q)$. Maximizing both signs over the three marks gives the strict cutoff $m|n|<M(h)$ where

$$
M(h)=\max_{0\le p\le1}\frac{h(L+RDp(1-p))}{1+hp}.
$$

It increases strictly from zero and dominates $hL$. Write $M(h_0)=1$, $r_0=\log(1+h_0)$, $q_0=1+h_0$, $D_0=h_0^2/q_0$. Testing positivity of $L-1/h+(RD-1)p-RDp^2$ gives

$$
h_0=1/L\quad(R\le L(L+1)).
$$

Otherwise $h_0<1/L$, $RD_0>1$ and $1/h_0=L+(RD_0-1)^2/(4RD_0)$. Up to $r_0$ the two laws agree. Just above it take $m=1$, $|n|=1$ and an interior proportion with supremum just above one. Move the extreme marks slightly inward to achieve determinant of magnitude one with all three marks interior. The third point then persists on a positive measure set of endpoint marks and shears, with no inner collinear point. Nonnegativity of the density loss gives $F(u)<F_\parallel(u)$ for every $u>r_0$.

The earlier short series is exact even under $h\le h_0$ and $Rh^2/(2+h)\le L$, since both polygon intercepts are bounded by $q/(1+q)$. Clipping by the opposite edge and the appearance of off-line points are distinct events.

### Three onset laws

Let $\tau=u-r_0\downarrow0$, $\lambda=q_0/h_0^2$. For each $c=b,-a$ put

$$
\delta=L-1/h,\quad K=cD,\quad
H_c(p)=\frac{\delta+(K-1)p-Kp^2}{1+hp}.
$$

Near onset $M<2$. For $n=-1$ set $t=b-X,t'=b-Y$. The third mark exceeds $a$ precisely when

$$
(1-p)X+(p/q)Y<H_b(p),\qquad 0<X,Y<L .
$$

Its maximum excess over $a$ stays below $L$ by continuity at onset. Reflection gives the other sign. The possible proportions near onset all lie below $1/2$ by compactness, since equality first occurs at zero or at a unique interior point below $1/2$. The shear ranges $p=\alpha$ and $p=1-\alpha$ are therefore disjoint. Write $I_c$ for the area integrated over $p$. Then $Z(f_\parallel-f)=I_b+I_{-a}$.

For $R<L(L+1)$ let $d_c=1-cD_0>0$. We have $p,X=O(\delta)$ and $\delta=\lambda(r-r_0)+O((r-r_0)^2)$. Setting $p=\delta z$ and integrating first over $X$ gives by bounded support

$$
I_c/\delta^2\longrightarrow\int_0^L\int_0^\infty(1-d_c z-zY/q_0)_+\,dz\,dY
=\frac{q_0}{2}\log(1+L/(q_0d_c)).
$$

Consequently

$$
F_\parallel(u)-F(u)\sim
\frac{q_0\lambda^2}{6Z}\tau^3\sum_{c=b,-a}\log(1+L/(q_0d_c)),
$$

counting each side once even for equal values.

For $R=L(L+1)$ the critical side $c=R$ has $K=1+O(\delta)$, positive root $p_*=\sqrt\delta+O(\delta)$ and $X=O(\delta)$. The part $p<C\delta$ costs $O(\delta^2)$. For large fixed $C$ the remaining area is $q[H_c]_+^2/(2p(1-p))$ since both intercepts fit. On $(C\delta,p_*)$ we have $H_c=\delta+O(\delta p+p^2)$. Replacing its square by $\delta^2$ costs $O(\delta^2)$ after integration against $1/p$. The logarithm of the endpoint ratio is $\frac12\log(1/\delta)+O(1)$. The other side has no logarithm. Hence

$$
F_\parallel(u)-F(u)\sim\frac{q_0\lambda^2}{12Z}\tau^3\log(1/\tau).
$$

For $R>L(L+1)$ only $c=R$ contributes. Put $K_0=RD_0$, $p_0=(K_0-1)/(2K_0)$, $y_0=1+h_0p_0$ and

$$
\mu=\lambda+(1-K_0^{-2})R(q_0-q_0^{-1})/4 .
$$

Complete the square to write the numerator as $\eta-K(p-p_K)^2$, with $p_K=(K-1)/(2K)$ and $\eta=\delta+(K-1)^2/(4K)=\mu(r-r_0)+O((r-r_0)^2)$. The full triangle fits near $p_0$. Set $p=p_K+\sqrt{\eta/K}\,v$, use $\int_{-1}^1(1-v^2)^2\,dv=16/15$ and integrate in $r$ to obtain

$$
F_\parallel(u)-F(u)\sim
\frac{16q_0\mu^{5/2}}{105Zp_0(1-p_0)y_0^2\sqrt{K_0}}\tau^{7/2}.
$$

The intervals $(-1/2,1/2)$, $(1,2)$ and $(25/8,4)$ all have $h_0=1$ and illustrate the three cases in order.

## References

1. [Balázs Hetényi and Balázs Dóra. Localized states and skin effect around non-Hermitian impurities in tight-binding models](https://journals.aps.org/prb/abstract/10.1103/xbj1-hfyf)
2. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
3. [Illya M. Karabash, Olga M. Logachova, Ievgen V. Verbytskyi. Nonlinear bang-bang eigenproblems and optimization of resonances in layered cavities](https://arxiv.org/abs/1508.04706)
4. [Illya M. Karabash, Herbert Koch, Ievgen V. Verbytskyi. Pareto optimization of resonances and minimum-time control](https://arxiv.org/abs/1808.09186)
5. [Krzysztof Frączek, Ronggang Shi, Corinna Ulcigrai. Genericity on curves and applications: pseudo-integrable billiards, Eaton lenses and gap distributions](https://arxiv.org/abs/1508.03946)
6. [Anish Ghosh, Dubi Kelmer, Shucheng Yu. Effective density for inhomogeneous quadratic forms I: generic forms and fixed shifts](https://arxiv.org/abs/1911.04739)
7. [Dmitry Kleinbock, Ronggang Shi, Barak Weiss. Pointwise equidistribution with an error rate and with respect to unbounded functions](https://arxiv.org/abs/1505.06717)
8. [Carl Ludwig Siegel. A Mean Value Theorem in Geometry of Numbers](https://doi.org/10.2307/1969027)
9. [Daniel El-Baz, Jens Marklof, Ilya Vinogradov. The distribution of directions in an affine lattice: two-point correlations and mixed moments](https://arxiv.org/abs/1306.0028)
10. [Jens Marklof. Entry and return times for semi-flows](https://arxiv.org/abs/1605.02715)
