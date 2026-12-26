# Uniform tolerance for real diagonal potentials

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-087 · First edition

## Abstract

For a single directed feedback entry, the uniform real-spectrum radius has exponential rate arcosh(1 + W/2). A periodic potential gives a joint limiting law within the open bands. Even a cyclic change of the site at which the path is cut can change the limiting nonreal fraction.

## Setting and related work

Goldsheid and Sodin treat random rings, and Wang, Wang, You and Zhou study strictly ergodic potentials. Ashbaugh, Harrell and Svirsky consider extremal self-adjoint gaps. Korotyaev and Kutsenko provide periodic Jacobi background. Here the radius is uniform over a full cube of diagonal potentials.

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

## The limiting exponential rate

For fixed $W>0$ put $\kappa=\operatorname{arcosh}(1+W/2)$. Then

$$
\lim_{N\to\infty}-N^{-1}\log\tau_N(W)=\kappa .
$$

The lower bound for the radius and $F_l(2\cosh x)=\sinh((l+1)x)/\sinh x$ give the upper limit for the rate. To attain it put zero potential on $k$ sites at each end and $W$ on the middle $M=N-2k$ sites. Take $k$ large so $E_0=-2\cos(\pi/(k+1))<W-2$. On $[-2,E_0]$, $F_{k-1}$ is nonzero and $F_k/F_{k-1}$ increases from $-(k+1)/k$ to zero. The recurrence for the ratios is $R_j=E-1/R_{j-1}$, giving positive derivative away from poles. Meanwhile $t$ decreases strictly. Their unique intersection $E_*$ is simple and tends to $-2$ as $k$ increases. Thus $-\log|t(E_*)|\to\kappa$.

Fix $0<\beta<\kappa$ and choose such a $k$ with $-\log|t_*|>\beta$, $t_*=t(E_*)$. Put

$$
\epsilon^2=|t_*|^{M+1},\qquad
c_N=\operatorname{sgn}(t_*^{M+1})\exp(-\beta N),\qquad
E=E_*+\epsilon\sqrt{|c_N|}\,w.
$$

Since $\epsilon^2/|c_N|\to0$ and $M\epsilon\sqrt{|c_N|}\to0$, powers $t^{\pm(M+1)}$ divided by the corresponding powers at $E_*$ tend uniformly to one on compact $w$ sets. With $D=(F_k-tF_{k-1})'(E_*)\ne0$, the two-well formula gives

$$
\frac{P_N(E)-c_N}{c_N}\longrightarrow
-1-\frac{D^2 w^2}{t_*-t_*^{-1}} .
$$

The denominator is positive. The two nonreal roots persist by Rouché's theorem, so $\tau_N(W)\le\exp(-\beta N)$ eventually. Letting $\beta$ increase to $\kappa$ proves the claim.

### A closed example and exact finite tests

At both endpoints take $1/2$ and in the interior $5/2$. For odd $N$ set $n=N-1$, $\epsilon=2^{-n/2}$. At energy zero, $t=-1/2$ and $t'=-1/3$. Therefore $(E-1/2-t)'=4/3$ there and $P_N(\epsilon w)=-32w^2/27+O(N\epsilon)$ uniformly on compact sets. For fixed $c>0$ we obtain

$$
E_\pm=\pm i\sqrt{27c/32}\,\epsilon+O_c(N\epsilon^2).
$$

For $0<c_N\le C$ with $c_N/\epsilon^2\to\infty$, rescaling at $\epsilon\sqrt{c_N}$ gives $E_\pm=\pm i\sqrt{27/32}\,\epsilon\sqrt{c_N}(1+o(1))$.

For $W=2$ the integer Sturm calculation tests all binary choices $v_i\in\{0,2\}$ at every site for $3\le N\le9$ and both signs of $1/(2F_{N-2}(4))$. All 2032 polynomials have only simple real roots. With two zero sites at each end, middle potential two and $c=(-1)^{N-1}2^{-\lfloor4N/5\rfloor}$, the eleven lengths $11,15,19,21,22,25,26,31,32,40,41$ each have two nonreal roots. These are examples for specific choices of the potential.

### A criterion for a given path

For arbitrary positive nearest-neighbour hoppings $t_j$ let $u_j$ be real normalized eigenvectors, $\delta$ the smallest gap and $S=\sum_j|u_j(1)u_j(N)|$. The endpoint resolvent satisfies

$$
G_{N1}(z)=\sum_j\frac{u_j(1)u_j(N)}{z-\lambda_j}=\frac{\prod_j t_j}{P_N(z)} .
$$

The first equality is spectral expansion and the second is the cofactor formula. On circles of radius $\delta/2$ about each eigenvalue the modulus is at most $2S/\delta$. Thus $2|c|S<\delta$ implies that the characteristic polynomial $P_N(1-cG_{N1})$ has one zero inside each circle by Rouché's theorem. Conjugation makes every such zero real. In particular $S\le\exp(-\gamma N+o(N))$ and $\delta\ge\exp(-\mu N+o(N))$ suffice for $|c|\le\exp(\beta N)$ with $\beta<\gamma-\mu$ for large $N$.

### Periodic potentials and the position of the cut

Take unit hopping, period $d$ and $N=dL$. Let $M(E)=D(E-v_d)\cdots D(E-v_1)$ and $\Delta=\operatorname{tr} M$. For $0<\theta<\pi$ the equation $\Delta(E)=2\cos\theta$ has $d$ distinct real roots $E_j(\theta)$. Indeed it is the quasiperiodic boundary problem on one period with multiplier $\exp(i\theta)$. The shift with this boundary condition is unitary, and the sum of shift, adjoint shift and real diagonal is Hermitian, also for periods one and two. An eigensolution is determined by an eigenline of the two-dimensional transfer matrix with the prescribed multiplier. The other multiplier is distinct, so each eigenvalue is simple. The monic equation of degree $d$ thus has these $d$ roots, giving analytic branches with disjoint open bands.

Cayley–Hamilton gives $P_N=\cos(L\theta)+h_j\sin(L\theta)$ on each band, with

$$
h_j=(M_{11}(E_j)-\cos\theta)/\sin\theta,\qquad R_j=\sqrt{1+h_j^2}.
$$

For fixed $c$ the limiting nonreal fraction is $\sum_j|\{\theta:R_j<|c|\}|/(d\pi)$. With uniform band index and uniform $\theta\in(0,\pi)$ the limiting law of $(\Re E,L\Im E)$ is

$$
\left(E_j(\theta),\ \pm |E_j'(\theta)|\operatorname{arcosh}\max(1,|c|/R_j)\right)
$$

with the two signs equally likely. For $|c|\ge1$ the possible collision points satisfy $(M_{11}-M_{22})^2=(c^2-1)(4-\Delta^2)$. The difference of sides is a polynomial of degree $2d$ with leading coefficient $c^2$. For $|c|<1$ there are no collisions. Remove short neighbourhoods of band ends and these finitely many points. At $\theta=2\pi r/L+w/L$ freeze $h_j$ at $2\pi r/L$. There are two simple solutions per period, uniformly separated modulo $2\pi$ on each retained compact interval. The analytic error is $O(1/L)$ for bounded $w$. On circles in $w$ of radius $K/L$ about the frozen roots the linear term dominates for large fixed $K$. Rouché's theorem gives one actual root per circle, real if the frozen solution is real by conjugation. Continuous branches and separation prevent double counting. The $L|I|/\pi+O(1)$ roots per band interval $I$ give the claimed limits by Taylor expansion and Riemann sums. Total degree $dL$ controls omitted roots as removed lengths tend to zero. For $|c|<1$ the alternating values at $\theta=r\pi/L$ inside each band give at least $L-2$ real roots there, hence at most $2d$ nonreal roots overall. Continuity of polynomial roots extends the bound to $|c|=1$.

For alternating potentials $u,v$ put $Y=(E-u)(E-v)$. The determinant is $U_L((Y-2)/2)+U_{L-1}((Y-2)/2)$, giving $R_j=\csc(\theta/2)$ in both bands. Define $f(c)=1-(2/\pi)\arcsin(\min(1,1/|c|))$ with $f(0)=0$. The limiting fraction equals $f(c)$.

For period three compare cuts $(0,M,0)$ and $(M,0,0)$, using $M$ now for the high potential. Then $h=(\cos\theta+E-v_2)/\sin\theta$. With $M=10$ and $c=5$ the Hermitian period matrix has two low bands in $[-2,2]$ and one high band in $[8,12]$ by separated Gershgorin clusters. For the first cut the low bands have numerator of modulus at least seven, giving fraction at most $1/3$. For the second they contribute throughout $\sin\theta>3/\sqrt{24}$, giving fraction at least $(2/3)(1-(2/\pi)\arcsin(3/\sqrt{24}))>1/3$.

As $M\to\infty$ the cubic equation $(E-M)(E^2-1)-2E=2\cos\theta$ gives branches approaching $-1,1,M+o(1)$. In the first cut only the high band contributes, with limiting amplitude $\csc\theta$. In the second the two low bands have limiting amplitudes $\csc(\theta/2)$ and $\sec(\theta/2)$. The fractions tend to $f(c)/3$ and $2f(c)/3$ respectively. As a numerical illustration for $M=10,c=2$, among 200000 midpoint angles per band the two counts by increasing energy are $(0,0,132288)$ and $(128376,139356,0)$.

## References

1. [Ilya Goldsheid, Sasha Sodin. Real eigenvalues in the non-Hermitian Anderson model](https://arxiv.org/abs/1707.02181)
2. [Xueyin Wang, Zhenfu Wang, Jiangong You, Qi Zhou. Spectrum of Hatano-Nelson model with strictly ergodic potentials](https://arxiv.org/abs/2311.09899)
3. [Mark S. Ashbaugh, Evans M. Harrell II and Roman Svirsky. On minimal and maximal eigenvalue gaps and their causes](https://msp.org/pjm/1991/147-1/pjm-v147-n1-p01-s.pdf)
4. [Evgeny Korotyaev, Anton Kutsenko. Marchenko-Ostrovski mappings for periodic Jacobi matrices](https://arxiv.org/abs/0710.2833)
