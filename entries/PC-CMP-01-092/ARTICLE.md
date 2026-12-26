# The maximal fraction of nonreal levels

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-092 · First edition

## Abstract

For every fixed positive potential width the largest nonreal fraction tends to one for every unequal pair of real end couplings, including one-way feedback. The total absolute imaginary part stays bounded. An additional small-threshold limit measures heights on the inverse-length scale.

## Setting and related work

Wang, Zhang and Song and Guo, Wang, Hu and Chen study extensive spectral effects of a single defect. We use the zero-measure theorem and periodic approximation of Avila. Chambrion gives a continuous control context for averaging. The discrete estimate with a growing number of target energies is proved here.

## The corner determinant

Take a path with $N\ge3$ sites, unit interior hopping and real diagonal $v_i\in[0,W]$ with fixed $W>0$. Add real corner entries $H_{1N}=a$, $H_{N1}=b$. Write $p=ab$, $c=a+b$ and let $P_{[i,j]}$ be the monic characteristic polynomial of the indicated open subpath, with value one for the empty path and $P_N=P_{[1,N]}$. Put

$$
A(x)=\begin{pmatrix}x&-1\\1&0\end{pmatrix},\quad
M(E)=A(E-v_N)\cdots A(E-v_1),\quad D=\operatorname{diag}(1,p).
$$

The continuant recurrence gives $M_{11}=P_N$ and $M_{22}=-P_{[2,N-1]}$. Expansion in the two corners therefore gives

$$
\det(EI-H)=Q_p(E)-c,\qquad
Q_p=P_N-pP_{[2,N-1]}=\operatorname{tr}(MD).
$$

All counts use algebraic multiplicity. For every potential,

$$
\sum_j|\Im\lambda_j|\le\|(H-H^*)/(2i)\|_1=|a-b|
$$

where the norm is the trace norm. Indeed in a unitary Schur basis the diagonal of the Hermitian imaginary part consists of $\Im\lambda_j$, and the absolute diagonal sum is at most the trace norm. All roots are uniformly bounded by the row sums in modulus.

We will use the following consequence. Suppose that at fixed parameters a sequence differs from a self-adjoint comparison sequence by uniformly bounded rank and norm, and both sequences have bounded norm. For every fixed power the normalized traces differ by $O(1/N)$ by telescoping. Replacing each eigenvalue by its real part in a normalized moment also costs $O(1/N)$ by the preceding inequality. Polynomial approximation on a fixed compact interval therefore transfers any limiting empirical measure of the comparison sequence to the real parts of the perturbed eigenvalues. This argument requires no interlacing for a nonnormal perturbation.

## A barrier for opposite signs

A preliminary observation supplies the barriers. Let $\nu_h$ be the law of $h+2\cos\theta$ under uniform angle in $(0,\pi)$. Given $\delta>0$ there is a periodic potential in $[0,W]$ with spectrum of $\nu_h$-measure below $\delta$. Use Avila's Theorem 1.1 at coupling one on a Cantor group with a minimal translation, for example the dyadic adding machine. Choose the potential within $W/4$ of $W/2$. Its spectrum is compact of Lebesgue measure zero, hence has arbitrarily small neighbourhoods in the absolutely continuous measure $\nu_h$. Periodic approximants can be taken uniformly close by approximation on finite quotients. The self-adjoint spectral distance is bounded by the uniform norm difference by the resolvent identity. This proves the observation. For one-period transfer $T$, Floquet decomposition gives periodic spectrum $|\operatorname{tr}T|\le2$ on the real line.

Suppose $p<0$. Use $k$ zero sites at each end around a fixed palindrome with transfer $C$. Put $D_0=\operatorname{diag}(1,-1)$, $S=D_0 C$, $F_j=U_j(E/2)$ with $U_j(\cos\theta)=\sin((j+1)\theta)/\sin\theta$. Since $A^{\mathsf T}=D_0AD_0$, $S$ is symmetric of determinant $-1$. Multiplying the free transfers on both sides gives

$$
Q_p=\operatorname{tr}(SR_k),\quad
R_k=yy^{\mathsf T}+|p|zz^{\mathsf T},\quad
y=(F_k,F_{k-1})^{\mathsf T},\quad z=(F_{k-1},F_{k-2})^{\mathsf T}.
$$

The identity $F_{k-1}^2-F_kF_{k-2}=1$ gives $\det R_k=|p|$. On compact subintervals of $(-2,2)$, the sine representation yields $\alpha I\le R_k\le\beta I$ for positive constants independent of $k$. Diagonalizing $S$ gives $|\operatorname{tr}(SR_k)|\ge\alpha\|S\|-\beta/\|S\|$.

Choose the periodic potential above for $h=0$. With $B=T^m$, take these periods followed by their reversal, inserting a single central zero site for odd length. Then $S=B^{\mathsf T}KB$ with $K=D_0$ or $D_0A(E)$. Outside the periodic spectrum the expanding unit vector $u$ of $T$ with multiplier $\rho$ satisfies $|u^{\mathsf T}Su|=|\rho|^{2m}|u^{\mathsf T}Ku|$. Isotropic directions occur at only finitely many exceptional energies. In the even case $(1,\pm1)$ must be an eigenvector, imposing a polynomial equation with leading term from $T_{11}$. In the odd case either $T_{12}=0$ or $(2,E)$ is an eigenvector and

$$
4T_{21}+2E(T_{22}-T_{11})-E^2T_{12}=0.
$$

For period $d$ the latter has leading term $-E^{d+1}$. Remove small neighbourhoods of the exceptions, spectral set and band edges, retaining a finite union of closed intervals of total $\nu_0$-measure greater than $1-2\delta$. There $|\rho|$ is bounded away from one and $|u^{\mathsf T}Ku|$ from zero. A sufficiently large fixed $m$ therefore gives $|Q_p|>|c|$ on the retained intervals for either parity and all $k\ge2$.

With this palindrome fixed the real parts converge in distribution to $\nu_0$ by the trace argument against the free path. The retained intervals have null boundary and no real roots. Hence the limiting lower fraction of nonreal roots is at least $1-2\delta$. Letting $\delta$ decrease in stages and choosing the length threshold at each stage for both parities proves that one can attain a fraction tending to one along all lengths, with the central length even $o(N)$.

## The supremum of the nonreal fraction

If $a=b$ every matrix is self-adjoint. For all other fixed real couplings, the maximum nonreal fraction over the potential cube tends to one as $N\to\infty$. The opposite-sign case was proved by the palindrome construction above. For $p>0$ put $t=\sqrt p$, so $|c|>2t$. For $p=0$ we have $c\ne0$. We shall put a common matching block in front of repeated cells. Its transfer $M_0$ will make $M_0D$ close to $tI$ or to $\operatorname{diag}(\xi,0)$ on many narrow bands, with $\xi>0$ small in the second case.

### Preparing the cells

Fix $0<\delta<1/4$ and let $v_s=W/2$. Apply the periodic approximation above with $h=v_s$ and a smaller error than $\delta$. We obtain one-period transfer $H$ of length $d$ and a finite union $I$ of disjoint closed intervals strictly inside $(v_s-2,v_s+2)$ in its open gaps, of measure $\nu_{v_s}(I)>1-\delta$. On each interval take smooth real diagonalizations $H=S\operatorname{diag}(\rho,\rho^{-1})S^{-1}$ with $|\rho|\ge\rho_0>1$. The matrices, inverses and their first derivatives are bounded, with constants allowed to depend on $\delta,W$.

Use $k$ sites at $v_s$ between two barriers of $m$ periods each. Set

$$
T=H^m A(E-v_s)^k H^m,\qquad d_c=k+2md,\qquad K=S^{-1}A(E-v_s)^k S.
$$

Write $E-v_s=2\cos\theta$. By Cayley–Hamilton, $K_{11}=\cos(k\theta)+b(E)\sin(k\theta)$ for smooth bounded $b$. The phase $k\theta-\arctan b(E)$ is monotone for large $k$ with derivative of magnitude comparable to $k$. Thus $s=k\nu_{v_s}(I)+O(1)$ simple zeros $E_j$ are available, separated by at least a constant times $1/k$, discarding $O(1)$ at the endpoints. On sufficiently small neighbourhoods of radius a constant times $1/k$ the slope keeps its sign and magnitude comparable to $k$. The entries of $K$ are bounded with derivatives $O(k)$.

In the diagonal basis the entries of $T$ in row order are $\rho^{2m}K_{11},K_{12},K_{21},\rho^{-2m}K_{22}$. Take $m=\lceil C_\delta\log k\rceil$. In a neighbourhood of radius $C\rho_0^{-2m}/k$ of each zero, the trace passes monotonically through $[-2,2]$ for sufficiently large fixed $C$. Indeed the relative change in $\rho^{2m}$ tends to zero and the derivative term involving $2m\rho'/\rho$ is smaller than $K_{11}'$ after factoring out $\rho^{2m}$. The trace at the zero tends to zero. On the resulting full bands all four entries are bounded uniformly, since the trace bounds the first one once the fourth is bounded. Choose $C_\delta$ so that the maximal width is $o(k^{-10})$. The bound on $\|T\|$ on the bands is independent of the matching block.

### A real potential that controls the whole family

Choose $v_0$ near $v_s$ so that all $E_j-v_0$ stay uniformly inside $(-2,2)$ and

$$
|v_0-(E_i+E_j)/2|\ge c_0k^{-3}
$$

for every $i,j$, including equality of indices. The excluded total length in a fixed small interval is $O(1/k)$. We can keep $v_0$ uniformly inside $(0,W)$. Put $G_j=A(E_j-v_0)$ and $\omega_j=2\arccos((E_j-v_0)/2)$. Uniformly conditioned real bases transform $G_j$ to rotations of angle $\omega_j/2$. For distinct indices

$$
|\cos\omega_i-\cos\omega_j|
=|(E_i-E_j)(E_i+E_j-2v_0)|/2\ge c_1 k^{-4}.
$$

Hence partial sums of the exponentials at frequencies $\omega_i\pm\omega_j$ are $O(k^4)$, since both sine factors of the cosine difference are bounded away from zero by a constant times $k^{-4}$. At $2\omega_i$ use $|\sin\omega_i|\ge c_2k^{-3}$, and $\omega_i$ itself stays away from zero modulo $2\pi$.

Let $X=e_{12}$ and take site potential $v_0-u_n$. At $E_j$ the transfer step is $(I+u_n X)G_j$. For the product $M_n$ of the first $n$ steps the variable $G_j^{-n}M_n$ advances by left multiplication with $I+u_n\operatorname{Ad}(G_j^{-n})X$. For a pulse aimed at index $i$, use $L=\lceil k^8\rceil$ successive steps with

$$
u_n=A_0\cos(n\omega_i+\varphi)/L .
$$

Use a single clock across pulses. Bounded $A_0$ keeps all potentials admissible. In the rotation basis the traceless algebra is a fixed skew axis plus a rotating symmetric traceless plane. The nilpotent generator has nonzero plane component, uniformly so by compactness and nonvanishing. In the product of the sinusoid and the rotated generator the constant term is zero for $i\ne j$. At $i=j$ phase and amplitude give any prescribed bounded generator in the plane with uniformly bounded amplitude.

For precision, write each increment as $I+(C+R_n)/L$ with $C$ the constant term. All consecutive partial sums of $R_n$ are $O(k^4)$. On each pulse the products and inverses of all subintervals are bounded by $(1+C'/L)^L$ for a fixed $C'$. Telescope the difference from the constant increments. Each $R_n/L$ is flanked by an actual suffix and an ideal prefix, which vary by $O(1/L)$ per step. Summation by parts bounds the difference by $O(k^4/L)$ on every prefix. On the whole pulse the ideal product differs from $\exp C$ by $O(1/L)$.

There is a uniform finite pulse count for targets in a compact subset of $\mathrm{SL}_2(\mathbb R)$. In the plane take $U=\operatorname{diag}(1,-1)$ and $V=e_{12}+e_{21}$. The product

$$
\exp(xU)\exp(yV)\exp(U)\exp(zV)\exp(-U)
$$

has independent tangent vectors $U,V,\operatorname{Ad}(\exp U)V$ at the origin. The inverse function theorem supplies a symmetric identity neighbourhood. Its powers cover the connected group, and a fixed compact set needs only finitely many powers. Zero pulses pad shorter words.

### Lengths and uniformity in energy

Prescribe $Z=\operatorname{diag}(t,t^{-1})$ or $\operatorname{diag}(\xi,\xi^{-1})$ respectively. All targets $G_j^{-h}Z$ for integer $h$ in the rotation bases belong to a fixed compact set, so the bound $B$ on pulses per index is available before the total length is specified. Set $l_0=BsL$. For any sufficiently large $N$ take $r=(N-l_0)\bmod d_c$, use $l_0$ control sites, $r$ sites at $v_0$ and then $\ell=(N-l_0-r)/d_c$ complete cells. For each index in turn aim for $G_j^{-l_0-r}Z$ in the moving coordinates.

At fixed $j$ only its own $B$ ideal pulses are nontrivial. Thus ideal prefixes and inverses are bounded uniformly, including within pulses. Conjugating the actual errors by the ideal prefixes gives total error $O(sk^4/L)\exp(O(sk^4/L))=o(1)$. Multiplication back by the rotations preserves boundedness. In particular every actual prefix and its inverse at $E_j$ are uniformly bounded. Varying the energy by $\Delta E$ and using these prefixes as a moving basis gives relative increments $I+O(|\Delta E|)$ at each site. Over the whole control and padding length $O(k^9)$ their product differs from the identity by at most $Ck^9|\Delta E|\exp(Ck^9|\Delta E|)$. Hence $M_0(E)=Z+o(1)$ uniformly on all selected bands, even if the control centres $E_j$ are slightly offset from the trace zeros.

### Counting levels

Restrict each selected band to $\operatorname{tr}T=2\cos\psi$ with $\delta\le\psi\le\pi-\delta$. There

$$
T^\ell=\cos(\ell\psi)I+
\sin(\ell\psi)(T-\cos\psi\,I)/\sin\psi
$$

has norm at most a fixed $C_5$. For positive product $|\operatorname{tr}(T^\ell M_0D)|\le2t+o(1)<|c|$. For zero product first choose $\xi$ with $C_5\xi<|c|/2$, then take $k$ large. Again there is a strict margin on every selected interval.

For fixed $k$, as $N\to\infty$ compare to a self-adjoint periodic ring of $\ell$ cells with the extra sites in a separate self-adjoint block. The change is bounded in norm and rank for fixed $k$, uniformly over the finitely many remainders. The trace argument transfers its limiting law to the real parts. Discrete Fourier decomposition gives phases $2\pi h/\ell$. Every complete monotone band carries one root per phase except possible endpoint degeneracies of negligible weight, and the retained phase interval has relative weight $1-2\delta/\pi$. Consequently the lower limiting nonreal fraction is at least $(1-2\delta/\pi)s/d_c$. Let $k\to\infty$ and then $\delta\downarrow0$ to obtain one. Every remainder in the division by $d_c$ was allowed.

### A consequence for small thresholds

For any unequal couplings, let $K_N(s)$ be the largest number of roots satisfying $N|\Im E|\ge s$. Then

$$
\lim_{s\downarrow0}\liminf_{N\to\infty}K_N(s)/N=1 .
$$

Indeed in the retained compact intervals at a fixed stage the characteristic equation has a fixed strict margin on the real line. In a strip $|\Im E|\le 1/N$ above and below them the analytic Bloch angles have imaginary part $O(1/N)$, so the trigonometric formula gives a derivative $O(N)$ for the characteristic polynomial. For the opposite-sign construction use the free transfers on each side of the fixed palindrome, whose norms and derivatives in this strip are $O(1)$ and $O(N)$ respectively. A sufficiently small stage-dependent $s>0$ preserves exclusion. The same real-part count now gives the assertion. The threshold can depend on the stage.

## A finite matching example

For $W=1,a=1/4,b=1$ the program builds a 24-site word of transfer $\operatorname{diag}(1/2,2)$ at $E=1/2$, padding by sites at $1/2$. It uses $A(x)A(0)^3$ and $A(0)A(-x)A(0)^2$ for the two unit shears. After scaling energy and potentials by four the Sturm computation gives nonreal counts $4,2,4,8,4,10$ at lengths $30,31,32,33,40,41$. This example tests single-energy matching. The many-band conclusion uses the full construction above.

## References

1. [Artur Avila. On the spectrum and Lyapunov exponent of limit periodic Schrodinger operators](https://arxiv.org/abs/0807.4339)
2. [P. Wang, K. L. Zhang, Z. Song. Semi-localization transition driven by a single asymmetrical tunneling](https://arxiv.org/abs/1909.02888)
3. [Cui-Xian Guo, Xueliang Wang, Haiping Hu and Shu Chen. Accumulation of scale-free localized states induced by local non-Hermiticity](https://doi.org/10.1103/PhysRevB.107.134121)
4. [Thomas Chambrion. Periodic excitations of bilinear quantum systems](https://arxiv.org/abs/1103.1130)
