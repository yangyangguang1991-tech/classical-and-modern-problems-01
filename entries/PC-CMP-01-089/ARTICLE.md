# Thresholds at fixed chain length

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-089 · First edition

## Abstract

The exact three-site radius and all minimizing potentials are determined. Alternation is optimal for sufficiently weak potentials on every fixed odd path. At fixed length the strong-potential limit has leading coefficient one.

## Setting and related work

Ashbaugh, Harrell and Svirsky study extremal eigenvalue gaps in self-adjoint problems. Here the optimization concerns the two signs of a directed corner entry.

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

## The three-site minimum

For every $W\ge0$ put $b=2/(W+\sqrt{W^2+6})$. Then

$$
\tau_3(W)=b+b^3/2 .
$$

For $W>0$ only $(0,W,0)$ and its complement attain the minimum, up to translation. Indeed, after shifting by the mean of the endpoints, reversing the path and if necessary negating all potentials, write the triple as $(-d,t,d)$ with $d,t\ge0$, $t\le W$. The polynomial is $(E^2-d^2)(E-t)-2E$. Setting $E=z+t/3$ gives absolute heights $K+q$ and $K-q$, where

$$
K=\frac{2(t^2+6+3d^2)^{3/2}}{27},\qquad
q=\frac{2t(d^2-1)}3-\frac{2t^3}{27}.
$$

The derivative of $K+q$ in $d^2$ is $(\sqrt{t^2+6+3d^2}+2t)/3>0$. At $d=0$ this height at the negative critical energy decreases strictly with $t$, since its derivative is $-E_{\rm crit}^2$. The corresponding derivative of $K-q$ in $d^2$ is $(\sqrt{t^2+6+3d^2}-2t)/3$. For $t\le\sqrt2$ the minimum occurs at zero and is at least $K(0,0)$. For $t\ge\sqrt2$ the minimum over all $d^2\ge0$ occurs at $d^2=t^2-2$ and equals $2t$. Thus the minimizing height is the first one at $d=0,t=W$. Its critical energy is $-b$, giving the formula. At $W=5/2$ this yields $19/54$.

## Weak potentials on an odd path

Fix $N=2m+1\ge3$. Let $s$ be the smallest positive root of $F_N'$. For all sufficiently small $W>0$, depending on $N$, the only worst potentials up to translation are the two alternating choices of zero and $W$. For the choice with $W$ on odd sites, evaluate

$$
P_N(E)=(E-W)U_m(((E-W)E-2)/2)
$$

at the critical point continued from $s$. Its absolute value equals $\tau_N(W)$ and

$$
\tau_N(W)=\tau_N(0)(1-W/(2s))+O_N(W^2).
$$

Indeed, moving one lobe of $F_N(2\cos\theta)$ outward from the middle by $\pi/(N+1)$ preserves the numerator in modulus and decreases the denominator. Thus only the two critical points $\pm s$ give the smallest height. All critical points remain simple and the other heights stay separated for small potentials. With $\sigma=\operatorname{sgn} F_N(s)$ the gradient of this height at zero has entries $-\sigma F_{i-1}(s)F_{N-i}(s)$ by cofactor expansion and stationarity.

Write $s=2\sin x$, $0<x<\pi/(N+1)$, and $(N+1)x=\pi/2+\delta$. The critical equation is $\tan\delta=\tan x/(N+1)$, so $0<\delta<x$ and $Nx<\pi/2$. In $\sin(h(\pi/2-x))$ the sign for odd $h$ is $(-1)^{(h-1)/2}$ and for even $h$ it is $(-1)^{h/2+1}$ when $1\le h\le N$. Substituting $h=i,N+1-i$ and $\sigma=(-1)^m$ gives a strictly negative derivative on odd sites and a strictly positive one on even sites. These signs persist on a small cube. The other height is related by reflection of the energy and complementation of the potential. This proves the assertion on the continuous cube. The determinant formula follows by the recurrence in pairs of sites. Substituting $E=z+W/2$ leaves the Chebyshev argument even in $W$, which gives the stated linear term at stationarity.

At $W=0.05$ numerical isolation of critical points at the 2728 binary vertices for lengths $3,5,7,9,11$ gives minima about 1.056, 0.9892146054, 0.9583127270, 0.9367353604 and 0.9188375027. These finite examples do not specify the largest interval of validity.

## Strong potentials at fixed length

For each fixed $N\ge3$,

$$
\lim_{W\to\infty} W^{N-2}\tau_N(W)=1 .
$$

The common lower bound has this leading term by monicity. For the upper bound take $k_L=k_R=1$, both end potentials zero and $M=N-2$. On $[-2,0]$ we have $|t|=W^{-1}(1+O(1/W))$ and $t-t^{-1}, |E-t^{-1}|=W(1+O(1/W))$. The polynomial multiplied by $\operatorname{sgn}(t^{N-1})$ is nonpositive at both ends for large $W$. At zero this follows from $|t|^{N-3}\le |t|^{3-N}$, with equality for $N=3$. At $E=-1/W$ we have $E=t$ and hence a positive value. The interior peak is bounded by the positive term of the two-well identity, at most $W^{2-N}(1+O_N(1/W))$.

## References

1. [Mark S. Ashbaugh, Evans M. Harrell II and Roman Svirsky. On minimal and maximal eigenvalue gaps and their causes](https://msp.org/pjm/1991/147-1/pjm-v147-n1-p01-s.pdf)
