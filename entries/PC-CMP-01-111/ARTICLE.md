# A branch exchange at the first tie

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-111 · First edition

## Abstract

Near the first limiting tie exactly one exchange of the two initial interfaces occurs. A mixed choice incurs a strictly positive loss. We compute the drift, derivative jump and second displacement, and give a sufficient condition for exactly two oriented maximizers at the exchange.

## Setting and related work

Hetényi and Dóra study non-Hermitian hopping defects. Arlinskii and Tsekanovskii give the free half-line model. Karabash, Logachova and Verbytskyi use squared eigenfunctions in a related continuum resonance problem. The optimization and lattice estimates here concern real bounded diagonal controls. Karabash, Koch and Verbytskyi relate resonances of continuous media to time-optimal control.

## Contents

- [Reduction to two half-lines](#reduction-to-two-half-lines)
- [Supercritical perturbation](#supercritical-perturbation)
- [A reference state and its variations](#a-reference-state-and-its-variations)
- [The first departure](#the-first-departure)
- [Comparing two arms](#comparing-two-arms)
- [The lattice coefficient](#the-lattice-coefficient)
- [Infinitely many transitions](#infinitely-many-transitions)
- [Accuracy of one interface](#accuracy-of-one-interface)
- [Successive interfaces](#successive-interfaces)
- [From finite itineraries to a periodic optimum](#from-finite-itineraries-to-a-periodic-optimum)
- [The first tie](#the-first-tie)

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

## Accuracy of one interface

Restrict $u$ to a compact subinterval of either $(0,u_c)$ or $(u_c,2)$. Use the winning odd index $j$ and let $Y_1$ be the best identical-arm height with $x_n=0$ before $j$, $x_j=t\in[0,1]$ and $x_n=1$ afterwards. Then for either maximum

$$
cw^2D_w^2\le M_\bullet(2w,\gamma)-Y_1\le C' w^2D_w^2 .
$$

The single-interface maximizer is unique. In the first region $t=u/(2d)+O(w)$ and in the second $t=0$ exactly.

For a two-period tail starting at $j+1$ with actual potential $h=\pm w$ the response is

$$
m_{j+1}(z)=\tfrac12(z+h)\left(1-\sqrt{1-4/(z^2-w^2)}\right)
$$

by the two consecutive recurrences, with the branch specified by $m\sim1/z$. Propagate back to $m_1$ and solve $z-w-i\gamma-m_1(z)=0$ near $i\tau$ to compute the objective.

**Rigidity.** For finitely many fixed relative sites the normalized quadratic approximation holds with the same $O(w)$ error in derivatives through order two. Enlarge the coordinate intervals to fixed small complex neighbourhoods. The perturbation norm remains $O(w)$, the simple branch persists and the Neumann and root displacement remainders have the same bounds. Continue the height by $(Z(x)-\overline{Z(\bar x)})/(2i)$. The coefficient errors in the retained polynomial terms remain absolutely summable with geometric weights. Cauchy's estimates prove the derivative claim, with a factor of one half in each arm for independent controls.

At the partial winner $H_j=0$, $H_{j-1}=-2(1-s)(1-t)<0$, $H_{j+1}=2>0$. At the full winner $H_j=u-2<0$ and $H_{j+1}=u>0$. Monotonicity gives strict signs elsewhere. By compactness and convergence to the unique limiting profile the corresponding finite set of real sites must be exactly saturated except possibly the partial site. Cover the entire first transition window with this set. The spacing result then forces agreement with a single interface up to $J_2-1$, where $J_2=\lfloor2X\rfloor-B$ with $B$ fixed and sufficiently large. The two partial values may initially be different.

For two independent single interfaces the leading normalized Hessian is diagonal with both entries $-d s^{j-X}$ in the normalization of $\mathcal F_X$. Its perturbation is uniformly $O(w)$ on the full square. Strict concavity and interchange symmetry give a unique equal pair. The first derivatives give the asserted interior value or strict endpoint test.

**Remainder.** Interpolate from an optimizer to the single-interface extensions beyond the common prefix of length $J_2$. The phase at $J_2$ is $2\pi+O(w)$ by the segment estimate and changes by $O(w)$ along the interpolation by the prefix estimate. Summing the derivatives as at the first departure gives an upper bound $Cw^2 r_w^{2J_2}=O(w^2D_w^2)$ for the height change. The extended pair has height at most $Y_1$.

Conversely any segment of the optimal single-interface profile has bounded potential sum in normalized units. The same phase summation now gives $\Theta_n=\alpha wn+O(w+nw^2)$. Take the first even $n\ge\lceil2X\rceil+B'$ with large fixed $B'$. During a simultaneous change from $-w$ to $+w$ there, the common prefix estimate keeps the phase between $2\pi+c_1w$ and $2\pi+C_1w$. The normalized squared amplitude has modulus at least $c_2(\sqrt s-Cw)^{2n}\ge c_3D_w^2$. Integration proves the lower bound.

## Successive interfaces

Use the coefficient and choice $(j(Z),t(Z))$ of the lattice calculation with $X$ replaced by $Z$, so $u(Z)=[1-Z+C]_2$ with residues in $[0,2)$. Define

$$
H_0=0,\quad Z_k=kX-(k-1)-H_{k-1},\quad
u_k=u(Z_k),\quad \ell_k=j(Z_k)+k-1,
$$

$$
t_k=t(Z_k),\qquad H_k=H_{k-1}+d(1-2t_k).
$$

Here $H_k$ denotes cumulative phase shift, separate from the coordinate derivatives used in the variational calculation. If the first phase stays in a compact subinterval of either strict region, put $h=d(1-2t_1)$. Then

$$
M_\bullet(2w,\gamma)-Y_1=w^2D_w^2
 \left[s^{-h}\mathcal C_\gamma(2X-1-h)+O(w)\right].
$$

No separation of the second phase from its tie is needed for the value. For each fixed $K$, when the first $K$ phases stay a positive distance from the seam and tie, every optimum has the indicated first $K$ interfaces. Each is at $\ell_k$, with fraction $t_k+O_K(w)$ for a partial switch, or exactly zero followed by full reversal for the other case. Signs between the interfaces are exactly saturated. The potentially partial site has parity $k$.

### Accumulated angle

Put $r=-i\sqrt s$. The reference root satisfies $z_A(-w)=-\overline{z_A(w)}$. At this energy and with a fixed real normalized profile, the same reflection of the Jacobi recurrence gives an odd argument and an even log modulus for $m_i/r$. Uniform analyticity in a disc independent of the profile and the true root displacement $O(wD_w)$ give

$$
\delta_i=\sqrt s\,w\sum_{l\ge0}(-s)^l(c_*-v_{i+l})+O(w^3+wD_w),
\qquad \log|m_i/r|=O(w^2+wD_w).
$$

The bounds apply also to profiles depending on $w$ since the expansion is uniform. Over $O_K(1/w)$ sites the argument error is $O_K(w^2)$ and the modulus correction is $1+O_K(w)$.

For a switch at odd $j$ with fraction $t$ followed by full reversal, interchange the sums. The change of $2\sum_{i=1}^n\delta_i$ for $n\ge j$ to first order, up to a boundary error $O(ws^j)$, is

$$
\frac{4\sqrt s\,w}{1+s}
\left[-t+\mathbf1_{\{n\ {\rm even}\}}+(-1)^n\frac{s}{1-s}\right]
 =\alpha w[d(1-2t)+(-1)^n].
$$

The bracket comes from summing the signed changes through $n$ and their geometric continuation beyond it. This replaces $p_n$ by $1-p_n$ and adds the constant shift. For every subsequent switch translate the coordinate so that the reference sign is again the usual one. The boundary argument stays $\alpha b w+O(w^2)$ since the first prefix is long. For the unchanged continuation after $k-1$ switches the squared amplitude argument with $(-1)^n$ removed is therefore

$$
 k\pi+\alpha w(n-kX+p_{n-k+1}+b+H_{k-1})+
 O_k(w^2(1+|n-kX|)).
$$

An $O_k(w)$ error in a previous fraction costs only $O_k(w^2)$ here.

### Local optimization

Change the tail from $J=\lfloor kX\rfloor-B$ for large fixed $B$, holding earlier choices fixed. The same Neumann expansion now has exterior norm product $O_k(s^J)$ and error $O_k(w^3s^J+wD_w^{2k})$ by the prefix estimate. In the quadratic term the free kernel again suffices and the exterior vectors can be replaced by $i^k r^n$ at relative norm cost $O_k(w)$ by the last angle and modulus estimates with geometric weights. For $q=n-(k-1)$ the actual change at $n$ is $-2w(-1)^q y_n$. In the linear term the factor $(-1)^k$ from expanding the sine at $k\pi$ cancels the extra signs. The quadratic phase changes by $(-1)^{k-1}$ relative to the first calculation, replacing the parity by that of $q$ there as well. Since $s^{n-kX}=s^{-H_{k-1}}s^{q-Z_k}$, the height gain divided by $2(1+s)\alpha w^2 D_w^k$ is

$$
s^{-H_{k-1}}\mathcal F_{Z_k}((y_{q+k-1})_q)+O_k(w).
$$

The functional starts at the translated cutoff. For two independent arms the answer is the average, since the endpoint weights differ exponentially little from equal weights and products of the new boundary shifts are $O_k(w^2D_w^{2k})$. Thus adding the prescribed common switch to the unchanged earlier choices gives increment $w^2D_w^k[s^{-H_{k-1}}\mathcal C_\gamma(Z_k)+O_k(w)]$.

For a true optimum the spacing bound locates each fixed window at $kX+O_k(1)$. Conditional on earlier choices all later controls are free. The compactness and derivative estimates of the first window apply to the translated functional. At a unique limiting winner the strict signs force the endpoints throughout this window. The next unknown region is $X-O_k(1)$ sites away and contributes only a geometric error to its derivatives. At the partial coordinate stationarity gives $v-2dt+O_k(w)=0$ with $v=j(Z_k)-Z_k+C$. This proves the assertion by induction for fixed $K$.

To obtain the formula relative to $Y_1$, extend the first interfaces of an optimizer without further switches. Their height is at most $Y_1$ by strict concavity for two first fractions. The second functional bounds the remaining gain from above. Conversely start with the exact common maximizer for $Y_1$ and insert a maximizing second layer. In both estimates the first fractions differ from $t_1$ by $O(w)$, already allowed in the angle bound. The value is continuous even at the second tie.

## From finite itineraries to a periodic optimum

Write $a=[1-X+d]_2$ so $u_1=[a+b]_2$. The recursion simplifies to

$$
u_{k+1}=[u_k+a-2dt_k]_2=
\begin{cases}
a,&0<u_k<u_c,\\
[u_k+a]_2,&u_c<u_k<2.
\end{cases}
$$

Start once at $u_1$ and once at $a$. Assume that each itinerary reaches $(0,u_c)$ after finitely many steps without touching $0$ or $u_c$. Fix the phase or take a compact set with these itineraries fixed and separated from the boundaries. Then for all sufficiently small $w$ the oriented global maximizer is unique, the two arms agree and $M=M_{\rm eq}$. From the first interior site onward the gaps between interior sites are a single integer $P$, the saturated words between them are identical and the interior potentials after the first all coincide. A finite prefix and a single repeating cell determine the exact height.

For irrational $a/2$ both forward rotations are dense. A forbidden contact requires $[ka]_2$ or $[ka+b]_2$ to equal $0$ or $u_c$ for some positive $k$. Together with rational rotations these exclude at most countably many fixed phases. The admissible set is open. Cover proportion $1-\epsilon$ of the circle by finitely many closed intervals of strict itineraries. These admit a common small-amplitude cutoff. In the variable $X$ the length weight is proportional to $X^{-2}$. On two-unit periods beyond $L$ its oscillation ratio is at most $(1+2/L)^2$ and the first incomplete period has relative mass $O(1/L)$. Letting $L\to\infty$ and then $\epsilon\to0$ gives Lebesgue density one at $w=0^+$.

### Restart at an interior site

The finite-layer result gives the first interior site. At any interior site $a_0$ reached in the prescribed way, $q=\psi_{a_0}^2/D$ is real by stationarity, nonzero by the ratio bounds, and positive because the unwrapped angle is the corresponding integer multiple of $\pi$ and the parity matches that integer. Use the full operator for independent arms, the symmetric channel for identical arms.

Consider a change beginning $J=jX+O_j(1)$ sites to its right, with fixed positive $j$. Denote the change of the right response at $a_0+1$ by $\eta(\lambda)$. On $|\lambda-z|\le w$ it is $O_j(wD_w^j)$ by the shared intervening sites, with derivative $O_j(D_w^j)$ on the half disc. At the starting site the original resolvent entry is $q/(\lambda-z)+B(\lambda)$. Both $B$ near the pole and $q$ are uniformly bounded by a fixed contour integral, independently of depth. Eliminating the right half-line adds the diagonal term $\eta$ at the starting site. The scalar determinant identity after cancellation of the pole yields

$$
z'-z=\frac{q\eta(z')}{1-B(z')\eta(z')},\qquad
\Im(z'-z)=q\left[\Im\eta(z)+O_j(wD_w^{2j})\right].
$$

Indeed the prefix bound puts $z'$ in the half disc for small $w$. The identity extends across coincidence of the roots. Crucially the error retains the factor $q$, even when $q$ is arbitrarily small.

Use relative coordinates beginning at this site. Immediately after it the saturated sequence starts with $-w,+w,\ldots$ by parity and the strict signs. The first old window and the spacing bound fix this word until the new window. For the alternating continuation the product of the first $n$ ratios at $z_A$ is exactly the reference amplitude. Moving to $z$ costs $O(wD_w)$ per log ratio. The local objective after division by $q$ is the imaginary part of the right response at fixed energy. Its derivatives are the squared products of ratios. Thus there is no boundary phase $b$ from $1/S_A$. Start the local recursion at $H_0=-b$ so the first effective argument is $X+b$ and the phase is $a$. In the translated quadratic functional only the positive normalization changes. Comparing any two continuations by subtracting their changes from the actual one costs $O_j(D_w^j/w)$ after scaling. The strict derivative signs hold directly at the actual profile by the positive factor $q$.

There are only finitely many steps to the next interior site. Their spacing, phase and compactness estimates depend on that number and the coupling, uniformly in $a_0$. Otherwise translate a sequence of failing windows at amplitudes tending to zero to their own interior origins. The same limiting functional has a unique winner with strict endpoint derivatives and an interior fraction bounded away from the endpoints, a contradiction. This gives one cutoff for every restart, including the fixed saturated sites immediately after the new interior coordinate. Induction at **fixed** amplitude gives the common integer gap and identical intervening words.

### Exact repetition of the values

On one arm rotate all interior amplitudes by a common phase to obtain nonzero real numbers $\xi_k$ at $a_0+kP$ tending to zero. Let $T$ be the fixed real Jacobi matrix between two successive interior sites. Write $A,C_0$ for the first and last diagonal entries of $(z-T)^{-1}$ and $B_0=1/\det(z-T)$ for the opposite corner. Eliminating the intervening sites gives, for $k\ge1$ and actual potential $h_k$,

$$
B_0(\xi_{k-1}+\xi_{k+1})=(z-A-C_0-h_k)\xi_k.
$$

Since $\Im(z-A-C_0)>0$, we have $\Im B_0\ne0$. Taking imaginary parts gives a constant real recurrence with coefficient $T_*=\Im(z-A-C_0)/\Im B_0$. Decay of a nonzero solution requires $|T_*|>2$ and $\xi_k=\xi_0\lambda^k$, where $\lambda+\lambda^{-1}=T_*$ and $0<|\lambda|<1$. Hence $h_k=z-A-C_0-B_0T_*$ for every $k\ge1$. Both arms share this value and the same prefix except possibly at the first interior site.

### Uniqueness

For actual site potentials the second derivatives are

$$
\partial_{h_i}\partial_{h_j} z=
 2\psi_i\psi_j R^{\rm reg}_{ij}(z)/D ,
$$

where $R^{\rm reg}$ is the constant Laurent coefficient of $(\zeta-H)^{-1}$. This follows by inserting two diagonal variations in the resolvent identity and taking the simple-pole coefficient for the eigenprojection. A fixed contour and the resolvent identity compare the regular coefficient to the zero-potential one in norm with error $O(w)$, including the change of the pole location in the Cauchy kernel. At remote sites its diagonal tends to $1/(ig)$ and its entries between distant sites tend to zero in this limit. Indeed the free kernel has a factor $r^{|i-j|}$ and the endpoint correction has a factor $r^{i+j}$ with at most an additional linear factor in $i+j$ on taking a regular part.

Vary the first interior value on each arm over its full interval with the common remainder fixed. At this site $n=kX+O_k(1)$ the normalized square has real part at least $c s^n$ and imaginary part $O(ws^n)$ throughout. The phase estimate and parity give the signs since varying one site or its future contributes $O(w)$ to the accumulated phase by geometric convolution. The height Hessian thus has diagonal entries at most $-cs^n$ and mixed entry $o(s^n)$. Strict concavity and exchange symmetry force equality of the two values.

In the symmetric channel vary the first value and the common repeated value jointly. Put $m=n+P$, $A_i=|\psi_i|$ with the endpoint amplitude one. The same phase bounds hold at both $n,m$ on the full box. Only two changed sites occur through $m$, and all later ratios are bounded by a fixed $\rho_0<1$. Thus $|\psi_{m+jP}|\le A_m\rho_0^{jP}$. Sum the Hessian formula absolutely over repeated sites. The diagonal entries are at most $-c A_n^2,-c A_m^2$, since terms beyond the first repeated site cost $O(\rho_0^P A_m^2)$ in its diagonal. The mixed entry is $o(A_n A_m)$ by separation. The Hessian is negative definite throughout. This proves uniqueness, and the implicit function theorem gives real analytic dependence locally while the word stays fixed.

For computation take the decaying fixed point of the cell transfer, propagate through the prefix and impose $z-w-i\gamma-m_1(z)=0$. The two derivatives of the root are $q_0$ and $q_0\lambda^2/(1-\lambda^2)$ at the stationary profile, by summing its normalized squares. Here $q_0$ is the first interior derivative. The stationary branch has $q_0>0$ and real $\lambda$ of modulus less than one. The box restrictions remain essential.

## The first tie

Fix $\gamma>1$ and vary $u$ near $u_c$ for a large odd $m$ with $X=m+C-u$. Put $t_c=u_c/(2d)$, $a_c=[u_c-b]_2$. Call full reversal from $m-1$ branch $F$, and a partial switch at $m$ followed by reversal branch $P$. These designations refer only to the first window. There is exactly one exchange of the first branch at $u_m$ in a sufficiently small fixed neighbourhood. Both arms select $P$ on the left and $F$ on the right. At the tie both choices attain the maximum, but a mixed pair cannot attain it. With $w_m=\pi/(\alpha(m+C-u_m))$, $D_m=s^{m+C-u_m}$,

$$
u_m=u_c+\pi\alpha(1/(2d^2)-1/6)w_m+O(w_m^2).
$$

Put $J_\gamma=2(1+s)\alpha s^{u_c-C}((1+s)/s-t_c)>0$. The right derivative minus the left derivative of $w\mapsto M(2w,\gamma)$ is $D_m[(\pi/\alpha)J_\gamma+O(w_m)]$. For the oriented maximizers the difference of real parts, full minus partial, is

$$
2(1+s)w_m s^{m-1}[1+s(1-t_c)+O(w_m)] .
$$

### Excluding mixed pairs

At the limiting tie the two profiles are the only maximizers of the first quadratic functional. Each saturated derivative is strict on its branch. Compactness, derivative convergence and the uniform spacing result thus restrict each maximizing arm to one of these words up to $2m-B-1$ with fixed sufficiently large $B$. The partial fraction lies near $t_c$ and satisfies $t=u/(2d)+O(w)$. Allow a fixed small closed interval of fractions containing these values in its interior and all tails from $2m-B$. These compact sets of normalized controls are independent of $u$. The root and phase derivatives are continuous in the controls by geometric propagation and Cauchy estimates.

Use $z_0=z_A$ and $f_i=1/m_{0,i}$ with index zero for the reference profile. For a branch of the logarithm near zero put

$$
\Phi_i=\log(f_i/(i\gamma)),\quad p=\Phi_0'(z_0),\quad Q=\Phi_0''(z_0),
\qquad A_i=-(\Phi_i-\Phi_0)/p .
$$

On a disc of radius proportional to $w$ the prefix bound gives $A_i=O(wD_w)$, so $A_i'=O(D_w)$ and $A_i''=O(D_w/w)$ at the centre. The duplicated root solves $\Phi_i=0$ and the mixed root solves $(\Phi_1+\Phi_2)/2=0$. Expansion gives $z_i=z_0+A_i+A_i'A_i-QA_i^2/(2p)+O(wD_w^3)$ with all quantities evaluated at $z_0$. Averaging the functions before solving therefore gives

$$
z_{12}-(z_1+z_2)/2=-\tfrac14\Delta A'\Delta A+
 \tfrac{Q}{8p}(\Delta A)^2+O(wD_w^3),
$$

where $\Delta$ means full minus partial. Put $W_*=2(1+s)w s^{m-1}(1+s(1-t))$. Then

$$
\Delta A=W_*+O(w^2D_w),\qquad
\Delta A'=(2im/g)\Delta A+O(wD_w).
$$

Indeed at $m-1,m$ the actual differences are $-2w,2w(1-t)$ and the reference squares are $-s^{m-1},s^m$ up to relative $O(w)$. The inverse normalization is $1+s+O(w)$, second-order terms cost $O(w^2 D_w)$ and the distant tails cost $O(w D_w^2)$. For the derivative, factor the common Riccati products through $m-O(1)$ sites. Each ratio has logarithmic energy derivative $i/g+O(w)$ by the free recurrence and analytic perturbation. The remaining local difference and its derivative are $O(w)$. It follows that

$$
(\Im z_1+\Im z_2)/2-\Im z_{12}=\frac{m}{2g}W_*^2(1+O(w))>0.
$$

This excludes a mixed maximizer and proves the real-part separation using the duplicated-root average estimate also within each branch.

### Locating the crossing

Let $l=m-3$ and $L=\log(\rho/(-s))$ on the local branch. Substitution of the alternating responses $m_{1,A}=z_0-w-i\gamma$, $m_{2,A}=1/(i\gamma)$ gives

$$
\begin{gathered}
e^{-L}+s e^L=1+s-2i\sqrt s\,w,
\\
L=i\alpha w-\alpha^2w^2/(2d)+i\kappa w^3+O(w^4),
\qquad \kappa=\alpha^3(1/6-1/(2d^2)).
\end{gathered}
$$

First continue each branch with a permanently reversed tail and duplicate it. Let $R_i$ denote the response from $l+1$ at $z_0$, and $R_0,R_\infty$ the attracting and repelling fixed points of the alternating two-site map. These are distinct and analytic for small $w$. The cross ratio is multiplied by $\rho^l$ in $l/2$ iterations, so

$$
z_i-z_0=\rho^l H_i+O(wD_w^2),\qquad
H_i=\frac{(R_0-R_\infty)(R_i-R_0)}{(R_i-R_\infty)f_0'(z_0)} .
$$

Indeed inversion of the cross ratio incurs a factor $1+O(wD_w)$ and root reevaluation costs $O(wD_w^2)$. The local factor has bounded word length and $H_i(-w)=-\overline{H_i(w)}$, $H_i(0)=0$. Normalize by $N_m=2(1+s)\alpha w^2s^m e^{l\Re L}$. Then

$$
\frac{\Im z_i-Y_A}{N_m}=G_i+\frac{\pi\kappa}{\alpha^2}w\,\partial_uG_i+O(w^2),
$$

$$
G_P=\frac{s}{1-s}(u+1+b)+ut-dt^2,\qquad
G_F=\frac{u-1+b}{s(1-s)}.
$$

Indeed $l\Im L=\pi+\alpha w(u-C-3)+(\pi\kappa/\alpha)w^2+O(w^3)$. The second-order height coefficient is the fixed-interface quadratic already computed. The odd coefficients of $H_i$ are real and the even ones imaginary, so the only third-order imaginary correction after removing the common modulus comes from the cubic phase drift. This translates the affine dependence on $u$ by $\pi\kappa w/\alpha^2$.

The expansion holds in first derivatives in $u,t$. The finite analytic factors have uniform neighbourhoods and $dw/du=O(w^2)$. For arbitrary later tails or a pair of arms within the same branch, average the two leading expressions and add $O(D_w/w)$ after normalization. This error bound persists in first derivatives by Cauchy's estimate on fixed complex parameter discs. There $w$ changes by $O(w^2)$ for complex $u$, and the first or second common prefix still has the uniform geometric product bound. Continue real and imaginary parts by reflection, using $(L(w)+L(-w))/2$ for the real part.

Maximize the normalized gains in the two compact families to obtain $v_P,v_F$. Strict curvature allows replacement of the partial fractions by $u/(2d)$ at cost $O(w^2)$ in the value. Thus

$$
v_P-v_F=B(u)+(\pi\kappa/\alpha^2)wB'(u)+O(w^2),\quad
B(u)=u^2/(4d)-(1+s)u/s+(1-s)/s .
$$

The difference changes sign since $B(u_c)=0$ and $B'(u_c)<0$. Every partial candidate has smaller normalized slope than every full candidate, by a difference $(t_L+t_R)/2-(1+s)/s+O(w)$ uniformly negative. Comparing increments and taking maxima proves strict decrease even in the presence of deeper ties. This proves the unique exchange and its displacement.

At a tie the right derivative of the maximum is the largest active derivative and the left derivative the smallest. This follows by taking difference quotients of active functions and convergent subsequences of nearby maximizers. Since the active fractions equal $t_c+O(w_m)$ the derivatives of the common baseline and normalization cancel in the difference. Substitution of $du/dw=\pi/(\alpha w^2)$ and $s^m=D_m s^{u_m-C}$ gives the stated jump. There are infinitely many such corners accumulating at zero.

### Periodicity and the next displacement

If the rotations starting at $a_c$ and $[u_c+a_c]_2$ with step $a_c$ both reach $(0,u_c)$ in finitely many steps without boundary contacts, the two candidate words each give a unique oriented optimum whenever active, with identical arms and periodic tails. Indeed after the first choice the strict finite-window argument applies conditionally to its successors. At the first interior site the restart, elimination and strict concavity arguments apply unchanged. Thus exactly two oriented maximizers occur at the tie and one elsewhere in this neighbourhood. These strict itinerary conditions fail for at most countably many couplings. Irrational rotations suffice except for boundary hits. The exceptions are contained in countably many level sets of $A u_c-kb$ with integer $A$ and positive $k$, since rationality of $u_c-b$ is covered too. Each such analytic function diverges as $\gamma\downarrow1$ and hence has discrete level sets.

Let $\widehat u_m$ denote the tie with just one interface on each duplicated profile, optimizing the partial fraction. Put $h_F=d$, $h_P=d-u_c$ and

$$
K_i=s^{-h_i}\mathcal C_\gamma(2(m+C-u_c)-1-h_i).
$$

These coefficients are independent of the odd index. At the true tie the local second-layer comparison gives each branch an excess $w_m^2D_m^2(K_i+O(w_m))$ over its optimized one-interface height. For the upper bound extend the actual first layers and apply strict concavity within the partial branch. For the lower bound insert a winning second layer after the one-interface optimizer. This argument needs only the bounded first-fraction error, so it applies at the first tie. The strictly separated normalized slopes first yield $|u_m-\widehat u_m|=O(D_m)$. On this scale the common factor has relative change $O(D_m)$. The mean value theorem for the single-interface values gives

$$
u_m-\widehat u_m=D_m[(K_P-K_F)/J_\gamma+O(w_m)] .
$$

### Example at coupling two

Here $u_c\approx0.6334368540$ and $a_c\approx0.1001035207$. The partial branch has its first interior site at $m$ and immediately returns to an interior phase. The full branch has fourteenth phase $u_c+13a_c\approx1.93478262$ and fifteenth phase $u_c+14a_c-2\approx0.03488614$. The index rule gives first interior site $15m-2$ and repeat gap $m$ for that branch, with the same gap for the partial branch. These are asymptotic statements for sufficiently large odd $m$.

The predicted drift $(u_m-u_c)/w_m$ tends to $5.11963247$ and the derivative jump divided by $D_m$ tends to $70.2380667$. For the optimized single-interface model the direct recurrence gives the following values. The loss is the mean of the duplicated heights less the mixed height, divided by $mW_*^2/(2g)$.

| Index | Tie phase | Fraction | Drift | Loss ratio | Scaled jump |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 51 | 0.873062931 | 0.528032428 | 5.213193 | 0.714828 | 42.462516 |
| 101 | 0.753839849 | 0.527907116 | 5.180555 | 0.844570 | 54.653271 |
| 201 | 0.693718500 | 0.527874956 | 5.153697 | 0.918769 | 61.976814 |
| 401 | 0.663588856 | 0.527866792 | 5.137571 | 0.958464 | 65.984413 |
| 801 | 0.648514518 | 0.527864734 | 5.128829 | 0.978997 | 68.079744 |

For a separate test fix $u=u_c$ and $t=t_c$. On the full branch restore alternation at $2m-1$. On the partial branch take fraction $a_c/(2d)$ at $2m$ and restore alternation from the next site. Divide each extra height by $w^2D_w^2$. For $m=51$ the two values in full and partial order are approximately $-10.34763,3.38592$, while at $1601$ they are $17.71797,7.15560$. The limiting values are $K_F\approx18.972240$, $K_P\approx7.313291$, with $(K_P-K_F)/J_\gamma\approx-0.39110916$. Even the order can reverse at finite index. These computations test fixed profiles and single-interface ties. They do not resolve the exponentially small separation of two global switching curves numerically.

## References

1. [Balázs Hetényi, Balázs Dóra. Localized states and skin effect around non-Hermitian impurities in tight-binding models](https://arxiv.org/abs/2508.00519)
2. [Yury Arlinskii, Eduard Tsekanovskii. Non-self-adjoint Jacobi matrices with rank one imaginary part](https://arxiv.org/abs/math/0602033)
3. [Illya M. Karabash, Olga M. Logachova, Ievgen V. Verbytskyi. Nonlinear bang-bang eigenproblems and optimization of resonances in layered cavities](https://arxiv.org/abs/1508.04706)
4. [Illya M. Karabash, Herbert Koch, Ievgen V. Verbytskyi. Pareto optimization of resonances and minimum-time control](https://arxiv.org/abs/1808.09186)
