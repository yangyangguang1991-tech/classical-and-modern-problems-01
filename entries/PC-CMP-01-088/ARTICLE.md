# The subleading scale of the feedback threshold

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-088 · First edition

## Abstract

For a fixed positive potential width the logarithmic correction to the leading exponential rate is of order N to the power one third. The lower bound combines losses from the edge energy and from the number of low sites. A trial potential gives an explicit upper coefficient.

## Setting and related work

Goldsheid and Sodin concern random rings. Ashbaugh, Harrell and Svirsky give related self-adjoint spectral gap problems. The estimate here is deterministic and uniform in the diagonal potential.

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

For $W=2$ the right side is about 5.10981946. Taking the nearest integer to the suggested length, the logarithm of the finite bound after the same shift and normalization is approximately 5.4202, 5.3242, 5.2412 and 5.1860 at $N=10^3,10^4,10^5,10^6$ respectively. The trial potential gives upper bounds only.

## References

1. [Ilya Goldsheid, Sasha Sodin. Real eigenvalues in the non-Hermitian Anderson model](https://arxiv.org/abs/1707.02181)
2. [Mark S. Ashbaugh, Evans M. Harrell II and Roman Svirsky. On minimal and maximal eigenvalue gaps and their causes](https://msp.org/pjm/1991/147-1/pjm-v147-n1-p01-s.pdf)
