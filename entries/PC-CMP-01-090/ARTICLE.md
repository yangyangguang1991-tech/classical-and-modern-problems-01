# Which spectral gap loses reality first?

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-090 · First edition

## Abstract

For the j-th gap near a band edge, the first correction in the log radius is proportional to (j + 1) to the power two thirds times the cube root of the length. The remainder is bounded by a constant depending on the potential width times j + 1. Only the outermost gaps minimize for sufficiently long paths.

## Setting and related work

The proof uses the Jacobi oscillation theorem as in Teschl. Bishop and Wehr and Bishop, Borovyk and Wehr study low energies in Bernoulli potentials. Goldsheid and Sodin study random rings, and Ashbaugh, Harrell and Svirsky discuss extremal self-adjoint gaps. Here a positive solution controls the entire transfer on each selected sign interval.

## The uniform radius for a path

Let $J$ be the real symmetric $N$-site path, $N\ge3$, with nearest-neighbour hopping one and diagonal $v$. Add a real entry $c$ in position $(1,N)$. The uniform radius $\tau_N(W)$ is the largest number such that for every potential of span at most $W$ and every $|c|\le\tau_N(W)$ the spectrum is real, allowing multiple eigenvalues. Overall translation of the potential only translates energy, so take $v\in[0,W]^N$.

Let $P_{[i,j]}$ be the monic characteristic polynomial of the corresponding open subpath, equal to one on an empty subpath. Write $P_N=P_{[1,N]}$. Corner expansion gives $P_N(E)-c$ for the perturbed determinant. Use $F_j(E)=U_j(E/2)$ where $U_j(\cos\theta)=\sin((j+1)\theta)/\sin\theta$. The open roots $\lambda_1<\cdots<\lambda_N$ are simple because a solution of the second-order recurrence with zero left boundary is determined by its first component and $J$ is symmetric.

In each gap between consecutive roots there is exactly one simple critical point by Rolle's theorem and degree. Define $T_j(v)=\max_{\lambda_j\le E\le\lambda_{j+1}}|P_N(E)|$ and $\tau_{N,j}(W)=\min_v T_j(v)$. The radius is $\min_j\tau_{N,j}(W)$ since a horizontal level first loses two real intersections upon passing a maximum or minimum in the appropriate direction. The exterior branches are monotone, and at equality the tangency counts twice. These minima are attained by compactness and continuity.

### A common lower bound

For any zero $\mu$ of $P_{[1,N-1]}$, the recurrence $P_j=(E-v_j)P_{j-1}-P_{j-2}$ and the unit determinant of the transfer matrix give

$$
P_N(\mu)=-P_{[1,N-2]}(\mu),\qquad
P_{[1,N-2]}(\mu)P_{[2,N-1]}(\mu)=1 .
$$

Indeed the transfer matrix of the first $N-1$ sites has columns $(P_{[1,N-1]},P_{[1,N-2]})^{\mathsf T}$ and $-(P_{[2,N-1]},P_{[2,N-2]})^{\mathsf T}$. Interlacing is strict since the recurrence prevents a common root, so there is one such $\mu$ per gap.

The energy $\mu$ lies in $[-2,W+2]$. Choose $v_0\in[0,W]$ with $|\mu-v_0|\le2$. On a subpath of length $l$ expand the determinant in diagonal changes $v_0-v_i$. Each selected site contributes modulus at most $W$. Deleting the selected sites leaves constant-potential intervals of lengths $h$, each contributing modulus at most $h+1$ by the sine formula. The sum of the termwise bounds is exactly $F_l(2+W)$, by the same expansion at energy two with positive diagonal increment $W$. Consequently

$$
\tau_N(W)\ge 1/F_{N-2}(2+W).
$$

We also use a local version. Whenever $|\mu-v_0|\le2$, the same expansion bounds the modulus of a segment determinant by the determinant of $2I-A_{\rm path}+\operatorname{diag}|v_i-v_0|$ on that segment. This comparison matrix is positive definite.

### The two-well identity

For constant end intervals of lengths $k_L,k_R$ and respective potentials $v_L,v_R$ separated by $M$ sites of potential $W$, take $E<W-2$ and $-1<t<0$ satisfying $t+t^{-1}=E-W$. Put

$$
A_i=F_{k_i}(E-v_i)-tF_{k_i-1}(E-v_i),\qquad
B_i=F_{k_i}(E-v_i)-t^{-1}F_{k_i-1}(E-v_i)
$$

for $i=L,R$. Then

$$
P_N(E)=\frac{t^{M+1}B_LB_R-t^{-(M+1)}A_LA_R}{t-t^{-1}}.
$$

To see this, for $D(x)=\left(\begin{smallmatrix}x&-1\\1&0\end{smallmatrix}\right)$ the determinant is the first diagonal entry of $D(E-v_R)^{k_R}D(E-W)^M D(E-v_L)^{k_L}$. The two eigenvectors of the middle factor before taking powers are $(t,1)^{\mathsf T}$ and $(t^{-1},1)^{\mathsf T}$. Expanding in this basis and using the free recurrence gives the identity, valid also by analytic continuation in a neighbourhood of the real interval under consideration.

## The size of the first correction

For fixed $W>0$ write $\kappa(w)=\operatorname{arcosh}(1+w/2)$ and $\kappa=\kappa(W)$. There are constants $c_1,c_2>0$ depending only on $W$ such that for all sufficiently large $N$,

$$
c_1N^{1/3}\le\log\tau_N(W)+\kappa N\le c_2N^{1/3}.
$$

### Two losses in the determinant

Take the interlacing point $\mu$ of a gap and write $Q=P_{[2,N-1]}(\mu)$. We have $T_j\ge1/|Q|$. Put $\epsilon=\mu+2$ and $\epsilon_0=\min(1,W/4)$. First suppose $0<\epsilon\le\epsilon_0$. The diagonal comparison with $v_0=\epsilon$ gives $|Q|\le F_{N-2}(2+W-\epsilon)$. Since $\kappa'(w)=1/(2\sinh\kappa(w))$, the sine formula continued to imaginary arguments gives

$$
\log |Q|\le\kappa N-N\epsilon/(2\sinh\kappa)+O_W(1).
$$

With $v_0=0$ the comparison uses the positive matrix $2I-A_{\rm path}+\operatorname{diag}v$ on the inner path. Its log determinant has derivative in each diagonal entry equal to the corresponding diagonal of the inverse, at least $1/(2+W)$ by the Schur complement. Compared with all entries at potential $W$, every site with $v_i\le W/2$ therefore costs at least $W/(2(2+W))$.

Take a normalized eigenvector of the first $N-1$ sites at $\mu$, reverse the sign on alternate sites and extend by zero at both ends. Then

$$
\sum_i|u_i-u_{i-1}|^2+\sum_i v_i|u_i|^2=\epsilon.
$$

Telescoping squares up to a maximum and using Cauchy–Schwarz gives $\|u\|_\infty^2\le2\sqrt\epsilon$. The mass on $v_i\le W/2$ is at least $1-2\epsilon/W\ge1/2$. There are at least $1/(4\sqrt\epsilon)$ such sites, of which at most one lies outside the inner path. Thus $\log|Q|\le\kappa N-c_W/\sqrt\epsilon+O_W(1)$ with $c_W>0$. The larger of $N\epsilon$ and $1/\sqrt\epsilon$ is at least $N^{1/3}$.

Near the upper edge use $v\mapsto W-v$ and $\mu\mapsto W-\mu$, with alternating signs on the path. In the remaining region choose $v_0$ in the nonempty intersection of $[\epsilon_0,W-\epsilon_0]$ and $[\mu-2,\mu+2]$. The comparison now costs a positive multiple of $N$ in the logarithm. Taking the minimum over all gaps proves the lower bound.

### A symmetric trial potential

Use two end intervals of $k$ zero sites and a middle interval of $N-2k$ sites at $W$, where $k$ has order $N^{1/3}$. Put $\ell=N-2k+1$, $E_0=-2\cos(\pi/(k+1))$ and $I=[-2,E_0]$. For large $N$ we have $E_0<W-2$. On $I$ the signed polynomial $\operatorname{sgn}(t^\ell)P_N$ equals

$$
\frac{|t|^\ell(F_k-t^{-1}F_{k-1})^2-|t|^{-\ell}(F_k-tF_{k-1})^2}{t-t^{-1}}.
$$

The denominator is positive. At the left and right endpoints $|F_k-tF_{k-1}|$ is respectively $1+k(1+t)$ and $|t|$, so both endpoint signs are negative for large $N$. The ratio $F_k/F_{k-1}$ increases from $-(k+1)/k$ to zero by the recurrence, with no pole on $I$. Its intersection with the decreasing $t$ gives a strictly positive value of the signed polynomial. There is therefore an interior positive maximum bounded above by the first term alone.

Write $\kappa_0=\operatorname{arcosh}((W-E_0)/2)$. Since $|F_j|\le j+1$ and $e^{-\kappa}\le |t|\le e^{-\kappa_0}$, this gives

$$
\tau_N\le\frac{(k+1+e^\kappa k)^2e^{-\ell\kappa_0}}{2\sinh\kappa_0}.
$$

Now $\kappa_0=\kappa-\pi^2/(2(k+1)^2\sinh\kappa)+O_W(k^{-4})$. Taking $k\sim(\pi^2N/(2\kappa\sinh\kappa))^{1/3}$ gives

$$
\limsup_{N\to\infty}N^{-1/3}(\log\tau_N+\kappa N)
\le3\left(\frac{\pi^2\kappa^2}{2\sinh\kappa}\right)^{1/3}.
$$

## A uniform edge expansion with bounded error per nodal interval

Fix $W>0$. For $1\le j<N$ put $q=j+1$ and $X=N/q$. As $X\to\infty$,

$$
\log\tau_{N,j}(W)
=-\kappa N+\frac32\left(\frac{\pi^2\kappa^2}{\sinh\kappa}\right)^{1/3}qX^{1/3}
+O_W(q).
$$

The same expansion holds for gap $N-j$. In particular the error is bounded at fixed index. For all sufficiently large $N$ only the two outer gaps can minimize the radius over indices, and

$$
\log\tau_N(W)
=-\kappa N+3\left(\frac{\pi^2\kappa^2}{2\sinh\kappa}\right)^{1/3}N^{1/3}+O_W(1).
$$

The proof first constructs an upper bound for the specified gap. It then estimates the transfer across a whole nodal interval by using its positive solution. In particular the prefactors for the two nearly resonant ends of a long low-potential segment cannot be estimated independently by their maximum values in the band.

### Tuning two wells to a prescribed gap

Choose positive integers $s_L+s_R=q$, for instance $1,j$. Set

$$
z_0=(\pi\kappa\sinh\kappa)^{2/3},\quad
\eta=z_0X^{-2/3},\quad E_*=-2+\eta,\quad
\theta=\arccos(1-\eta/2).
$$

Take $k_i=\lceil s_i\pi/\theta\rceil$, $M=N-k_L-k_R$, $\beta=\kappa(W-\eta)$, $r=\exp(-\beta)$ and $t_*=-r$. Here $k_L+k_R=o(N)$. In well $i$ solve

$$
k_i\theta_i+\arg(e^{i\theta_i}-r)=s_i\pi,\qquad v_i=E_*+2\cos\theta_i .
$$

The continuous argument increases from zero to $\pi$ with derivative $(1-r\cos\theta_i)/|e^{i\theta_i}-r|^2$ bounded uniformly for large $X$. Thus $s_i\pi/(k_i+C_W)\le\theta_i\le\theta$ and $0\le v_i\le\eta$. Put potential $W$ on the barrier.

Change the hopping sign by diagonal conjugation and subtract $E_*I$. The barrier block is positive definite. Its inverse has end diagonal $d=\sinh(M\beta)/\sinh((M+1)\beta)$ and opposite-corner entry $b=\sinh\beta/\sinh((M+1)\beta)$ by the minor formula. The Schur complement consists of the two wells, each with $r$ subtracted at its inner end, plus a matrix on the two inner ends with diagonal $r-d=r^{M+1}b$ and off-diagonal $-b$. This last matrix has one eigenvalue of either sign.

Each modified well has a zero mode with components $\sin(l\theta_i)$ numbered from the outer end. The phase equation has one solution for each integer from one to $k_i$ on its right side in units of $\pi$. These solutions order the eigenvalues of the path with inner diagonal reduced by $r$, so the zero is the $s_i$-th eigenvalue. Its inner component is nonzero. The two kernels map isomorphically onto the two inner traces. Complement their span by the subspace with zero traces. In this decomposition the well form has no kernel cross term and the correction vanishes on the complement and on cross terms. The full negative inertia is $(s_L-1)+(s_R-1)+1=j$, with no zero eigenvalue. Hence $E_*$ lies in the required gap.

In the two-well formula $A_i(E_*)=0$ and $|F_{k_i-1}(E_*-v_i)|=1/|e^{i\theta_i}-r|$ by the phase equation. Both this quantity and its reciprocal are bounded. On $|E-E_*|\le N^{-4}$ the well arguments stay in the band, since their distances to the bottom are at least $c_W N^{-2}$. The polynomial Markov inequality and $|F_l|\le l+1$ there give $|F_l'|=O(l^3)$. Consequently $F_{k_i-1}$ keeps its sign, and $F_{k_i}$ and $B_i$ remain bounded. The derivative of $A_i/F_{k_i-1}$ is at least one since $(F_k/F_{k-1})'\ge1$ by the recurrence and $t'<0$. At the two boundary points $|A_L A_R|\ge c_W N^{-8}$. The exponentially amplified term therefore gives the opposite sign to the centre at both points. The two roots bracketing $E_*$ lie in this interval. Throughout it the two ratios have the same sign, so in the sign of the centre the amplified term only decreases the height. We obtain

$$
T_j(v)\le C_W\exp(-(M+1)\kappa(W-\eta-N^{-4})).
$$

Using $k_L+k_R=\pi q/\sqrt\eta+O(1+q\sqrt\eta)$ gives

$$
\log T_j(v)+\kappa N
\le\frac{N\eta}{2\sinh\kappa}+\frac{\pi\kappa q}{\sqrt\eta}
+O_W(1+q X^{-1/3}).
$$

### Locating the energy

For a minimizing potential let $T=T_j(v)$ and let $\mu$ be the interlacing point of this gap. At its midpoint the endpoint resolvent has modulus $1/|P_N|$ and its norm is at most twice the reciprocal gap length. Hence $\lambda_{j+1}-\lambda_j\le2T$. The upper bound gives $T\le\exp(-\kappa N+o(N))$. The interior determinant loss proved above forces $\mu$ towards a band edge. The upper edge is excluded by $\mu\le W-2\cos(j\pi/N)$ from the min–max principle on the first $N-1$ sites. Thus

$$
2-2\cos(\pi/N)\le\epsilon=\mu+2\to0,\qquad
0<e-\epsilon\le 2T,\qquad e=\lambda_{j+1}+2.
$$

Write $\phi=\arccos(1-e/2)$. In particular $\phi\ge\pi/N$. In the gauge with hopping $-1$, the eigenvector at $\lambda_{j+1}$ has $q$ maximal intervals of constant strict sign by discrete Sturm oscillation. Interior zeros are isolated and have neighbours of opposite signs by the recurrence. Endpoint components are nonzero.

### Transfer across a sign interval

Treat each of these intervals separately. Normalize its absolute maximum to one and choose its sign positive. Extend by the true neighbouring values, with zero at a Dirichlet boundary. In coordinates relative to a maximum $u_0=1$ the equation is

$$
u_{h+1}+u_{h-1}=(2\cos\phi+v_h)u_h .
$$

Both neighbours are at least $1-e$, as neither exceeds one. On each side the free comparison gives

$$
u_{\pm h}\ge\frac{\cos((h+1/2)\phi)}{\cos(\phi/2)}
\qquad (0\le h\le H),\qquad
H=\lfloor\pi/(2\phi)\rfloor-3.
$$

Indeed the right side has first two values $1,1-e$. The initial excess is multiplied by $\sin(h\phi)/\sin\phi$ and each forcing $v_i u_i$ by $\sin((h-i)\phi)/\sin\phi$ on that side. All terms are nonnegative up to $H$, so induction also precludes an earlier end of the sign interval. The free comparison is greater than $\phi$ there for small $\phi$ and is bounded below by $c\phi(H+1-h)$ for an absolute $c>0$.

Take the maximal interval $[a,b]$ containing this core on which $u_i>\phi$ in the sign interval. Write $L=b-a+1=2H+1+D$, $D\ge0$. At the right exit $u_{b+1}\le\phi$ even if the sign changes. For $p=\lfloor1/\phi\rfloor$ the last $p$ internal differences have average at least $-1/p$. Since each successive difference decreases by at most $e$ in one step, $u_{b+1}-u_b\ge-1/p-pe$. The same argument up to either of the preceding two indices bounds their outgoing differences below by $-1/p-pe$ as well. Thus the final three values inside are $O(\phi)$. Reversing the order gives the same bound for the first three. In addition,

$$
\sum_{i=a}^b u_i^{-2}\le C(1+D)\phi^{-2}.
$$

This follows from the convergent sum of inverse squares on both halves of the free core and the cutoff on the extra sites.

Use the trimmed block $[a+1,b-1]$, which lies in the inner path. For any subinterval $[l,h]$ in it, the determinant with diagonal $2-e+v_i$ and hopping $-1$ equals

$$
u_{l-1}u_{h+1}\sum_{i=l-1}^h (u_i u_{i+1})^{-1}.
$$

Indeed the solution with initial values zero at $l-1$ and one at $l$ has constant Wronskian with $u$, and telescoping their ratio gives the formula at $h+1$. It follows that every subdeterminant of a contiguous interval is at most $C(1+D)\phi^{-2}=O(N^3)$ in modulus. For the four intervals obtained by optionally dropping the first and last site of the trimmed block both exterior factors are $O(\phi)$, so the bound improves to $C(1+D)$.

Replacing $e$ by $\epsilon$ changes each of these four determinants by $o(1)$ uniformly. In the diagonal expansion with $p$ changed sites there are at most $\binom Np$ terms each bounded by $(2T)^p(CN^3)^{p+1}$. Summing for $p\ge1$ gives the claim. Up to signs the four determinants are precisely the entries of the transfer matrix across the trimmed block at $\mu$. Its norm is therefore at most $C(1+D)$. This estimate uses only a single sign interval, even if several of them belong to one region of small potential.

### Summing the bounds

On every remaining interval of length $h$ the diagonal comparison bounds the transfer norm by $C_W\exp(h\beta_\epsilon)$ with $\beta_\epsilon=\kappa(W-\epsilon)$. Indeed its four entries are subpath determinants and the hyperbolic sine denominator stays away from zero. There are at most $q+1$ such intervals. Submultiplicativity, $T\ge1/|P_{[2,N-1]}(\mu)|$ and the trimmed lengths $2H-1+D_i$ now give

$$
\log T+\kappa N
\ge N(\kappa-\beta_\epsilon)+\frac{\pi q\beta_\epsilon}{\phi}
+\sum_{i=1}^q\big(\beta_\epsilon D_i-\log(1+D_i)\big)-O_W(q).
$$

Each summand is at least $\kappa D_i/4-C_W$ for small $\epsilon$. Concavity gives $\kappa-\beta_\epsilon\ge\epsilon/(2\sinh\kappa)$. Also $1/\phi=1/\sqrt\epsilon+O(\sqrt\epsilon)+O(T\epsilon^{-3/2})$. It follows that

$$
\log T+\kappa N
\ge\frac{N\epsilon}{2\sinh\kappa}+
\frac{\pi\kappa q}{\sqrt\epsilon}
+\frac\kappa4\sum_i D_i-O_W(q).
$$

The first two terms have their unique minimum at $\epsilon=z_0 X^{-2/3}$. This proves the claimed expansion and $\sum_iD_i=O_W(q)$ for minimizers.

### Edge selection and stability

Reflection of the potential exchanges the gap indices $j$ and $N-j$. For a global minimum the trial bound for $j=1$ forces the interlacing point to an edge. Reflect to place it at the lower edge. If the index were at least two, we could keep just three sign intervals in the transfer argument, treating the rest by the general comparison. This gives the lower coefficient with $q=3$, strictly larger than the upper coefficient with $q=2$. Hence only the first and last gaps qualify. The same argument works when the logarithmic excess over the global minimum is $o(N^{1/3})$.

In this last regime, uniqueness of the scalar minimum and its divergence at zero and infinity give $N^{2/3}\epsilon\to s_*=(2\pi\kappa\sinh\kappa)^{2/3}$. The two chosen cores have lengths $(\pi/\sqrt{s_*}+o(1))N^{1/3}$. Their potentials can be made uniformly at most $e^{1/3}$ by trimming $o(N^{1/3})$ sites at each end. To see this, the comparison sum at $H$ need not be used. Directly sum the recurrence from $-H$ to $H$. The boundary slopes have outward upper bounds $O(\phi)$ because a larger increasing slope would persist for order $1/\phi$ steps by the bound on its decrease, contradicting the cap one. More explicitly, for a positive outgoing slope $d$ the next $p$ differences are at least $d-pe$ until exit, and if $d>pe$ no exit can occur in those steps. Thus $d\le pe+1/p$. Consequently $\sum_{-H}^H v_i u_i=O(\phi)$. Discarding $\lceil\phi^{-3/4}\rceil$ sites on each side leaves $u_i\ge c\phi^{1/4}$, so each retained potential is $O(\phi^{3/4})\le e^{1/3}$ eventually.

Outside the two trimmed blocks the potential deficit $\sum_i(W-v_i)$ is $o(N^{1/3})$. Indeed on a remaining interval each of the four comparison determinants can be increased to the constant diagonal increment $W-\epsilon$. The increment at a site is at least $(1-2\epsilon/W)(W-v_i)$. The log determinant derivative is at least $1/(2+W)$, and dropping up to two endpoints in a transfer entry costs only $O_W(1)$ per interval. Thus the transfer bound gains a fixed positive multiple of that deficit in the lower bound on $\log T$, up to bounded errors. Any deficit of order $N^{1/3}$ contradicts saturation. The extra sites counted by $\sum D_i$ are also $o(N^{1/3})$ by the same lower bound. Trimming the cores as above therefore preserves the exterior deficit claim. No assertion about the distances of these cores from the ends is needed.

### Finite tests

At $W=2$ with four zero sites at each end and a constant barrier, the first loss thresholds for these particular potentials lie between $2^{-b}$ and $2^{1-b}$ for $(N,b)=(21,23),(40,56),(41,58)$. The integer Sturm counts test both signs. At length 29 with six zero sites at each end, the unperturbed count below $-8/5$ is two and that in $(-8/5,-1)$ is two. At the endpoints the determinant is negative. The latter interval contains two roots for positive feedback $2^{-27}$ and none for $2^{-26}$, bracketing the third gap height. Separate leading-minor sign counts at energy two test gap indices $2,3,4,7,11$ on rational potentials.

For an asymmetric numerical example choose $N=35$, $W=2$, $\eta=1/2$ and $(s_L,s_R)=(1,2)$. The lengths are 5 and 9 and the potentials are about 0.26465331 and 0.14533131. Evaluating the two-well determinant at $E_*-N^{-4}, E_*, E_*+N^{-4}$ gives signs $+,-,+$ as expected for the second gap. These examples test the mechanisms without minimizing over potentials.

## References

1. [Ilya Goldsheid, Sasha Sodin. Real eigenvalues in the non-Hermitian Anderson model](https://arxiv.org/abs/1707.02181)
2. [Mark S. Ashbaugh, Evans M. Harrell II and Roman Svirsky. On minimal and maximal eigenvalue gaps and their causes](https://msp.org/pjm/1991/147-1/pjm-v147-n1-p01-s.pdf)
3. [Gerald Teschl. Oscillation Theory and Renormalized Oscillation Theory for Jacobi Operators](https://www.mat.univie.ac.at/~gerald/ftp/articles/OscJac.html)
4. [Michael Bishop, Jan Wehr. Ground State Energy of the One-Dimensional Discrete Random Schrödinger Operator with Bernoulli Potential](https://arxiv.org/abs/1109.4109)
5. [Michael Bishop, Vita Borovyk, Jan Wehr. Lifschitz Tails for Random Schrödinger Operator in Bernoulli Distributed Potentials](https://arxiv.org/abs/1403.5533)
