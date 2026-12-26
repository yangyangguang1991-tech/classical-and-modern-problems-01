# Two directed end couplings and a real spectrum

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-091 · First edition

## Abstract

At each sufficiently large length all bounded potentials give a real spectrum exactly for equal couplings. At positive product the common horizontal levels form a closed interval with explicit endpoints. A single potential can close several prescribed signs at suitably chosen energies. Opposite signs permit a nonreal fraction tending to one.

## Setting and related work

The single-bond setting is related to Wang, Zhang and Song, to Guo, Wang, Hu and Chen on local non-Hermiticity and to Hasan and coauthors on isospectral rings. The proof for opposite signs uses Theorem 1.1 and Section 2.3 of Avila. The quantifier over the full potential cube is essential.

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

## Closing a gap at either sign

If $a=b$ the matrix is symmetric. For $p=t^2>0$, regard $c$ as an independent horizontal level. For $|c|<2t$ write $c=2t\cos\varphi$ and use Hermitian corner entries $te^{\pm i\varphi}$. The transfer boundary condition gives an eigenline of $\operatorname{diag}(t^{-1},t)M$ for a multiplier $e^{\pm i\varphi}$ with the choice determined by the orientation. Indeed the input vector is $(u_1,a u_N)$ and the output is $(b u_1,u_N)$ for corner entries $a,b$. The second multiplier is distinct, so the eigenspace has dimension one and all roots are real and simple. The endpoints follow by continuity. In particular every local maximum of $Q_p$ is at least $2t$ and every minimum at most $-2t$.

Set $E_0=W/2$, $J=A(0)$ and let $U(s),L(s)$ be upper and lower unit shears with off-diagonal entry $s$. Since $J^4=I$,

$$
A(s)J^3=U(s),\qquad JA(-s)J^2=L(s),\qquad
U(t-1)L(1)U(t^{-1}-1)L(-t)=\operatorname{diag}(t,t^{-1}).
$$

Split the shear parameters into parts of modulus at most $W/2$. Each part costs four sites, read from right to left. Fill the remaining $n$ sites with argument $2\cos(k\pi/n)$, where $k$ is nearest to $n/2$ with prescribed parity. For large $n$ the argument has modulus at most $2\pi/n\le W/2$ and the power is $(-1)^k I$. Thus $M(E_0)=\pm\operatorname{diag}(t,t^{-1})$. For real corners both equal to the corresponding $\pm t$ there is a two-dimensional eigenspace, hence an exactly double root. The positive level is a maximum and the negative one a minimum by the interior-level result. Any level beyond the chosen extremum fails the necessary alternation of critical values for all roots to be real. This proves that the exact common interval is $[-2t,2t]$ for every sufficiently large length. Unequal same-sign corners have $|a+b|>2t$.

For a sufficient length take $m=\max(1,\lceil|\log t|\rceil)$ and implement $m$ copies with factor $t^{1/m}\in[e^{-1},e]$. At most $16m\lceil2e/W\rceil+\lceil4\pi/W\rceil+4$ sites suffice. Conversely at this specific energy each factor has norm at most $\exp(\operatorname{arsinh}(W/4))$ by its singular values. A closure with the specified diagonal matrix requires $N\ge|\log t|/\operatorname{arsinh}(W/4)$.

### Closing several gaps on one path

For any fixed $s$ choose $d=8s+4$, $\theta_l=2\pi l/d$ and $E_l=W/2+2\cos\theta_l$, $1\le l\le s$. Arbitrary choices of the signs of the closures at these energies can be realized simultaneously at every sufficiently large length.

The tuple $G=(A(2\cos\theta_l))_l$ satisfies $G^d=I$. Changing one site argument by $u$ gives the tuple of upper shears after $d-1$ baseline sites. Subdivision permits arbitrary $u$. By conjugating with powers of $G$ we realize $\exp(u X_h)$ for $X_h=\operatorname{Ad}(G^h)(e_{12},\ldots,e_{12})$ in lengths divisible by $d$. In a real rotation basis each adjoint action on traceless matrices has a fixed axis and a rotating plane of frequency $2\theta_l$. The shear generator does not commute with the rotation, so its plane projection is nonzero. The frequencies are distinct even up to conjugacy. Discrete Fourier projection of the $d$ vectors $X_h$ isolates both directions in each single plane. Their bracket spans the axis, as seen by taking the commutator of two independent symmetric traceless matrices in the rotation basis.

Thus the Lie algebra generated is the whole direct sum. For exact reachability let $G_0$ be the subgroup generated by the available one-parameter groups. The span of $\operatorname{Ad}(g)X_h$ for $g\in G_0$ is invariant under those groups and hence under brackets with their generators, by differentiation. It is the whole algebra. Select a basis from these conjugates. The corresponding product map has surjective derivative at zero, giving an identity neighbourhood in $G_0$. Connectedness of $\mathrm{SL}_2(\mathbb R)^s$ proves equality. For each residue $r$ modulo $d$ implement $G^{-r}$ times the target and then append $r$ baseline sites. Padding by multiples of $d$ covers every sufficiently large length. The energies here were chosen as part of the construction.

### Only one direction present

For $p=0$, $c\ne0$, choose $0<\xi<|c|/4$. Implement $Z=\operatorname{diag}(\xi,\xi^{-1})$ by the same fixed shear word at $E_0$. Append $n$ sites at $E_0$. For $E=E_0+2\cos\theta$ near $E_0$, the powers of $A(E-E_0)$ are bounded uniformly in $n$. With $M_0(E)$ the fixed word, $M_0(E)=Z+O(|E-E_0|)$ and hence

$$
P_N(E)=\xi\frac{\sin((n+1)\theta)}{\sin\theta}+O(|E-E_0|).
$$

Choose a fixed small interval around the centre on which $|P_N|<|c|$. The open path has arbitrarily many roots there for large $n$ by comparison to the constant path. Between successive open roots the signs alternate, so some extremum of the required sign fails the level test. This argument also excludes real perturbed roots throughout that interval.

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

### An explicit isolated pair

For another construction put $\gamma=\sqrt{-ab}$ and use $k$ zero sites at both ends, with $M$ sites at $W$ between. Near $E=-2$ choose the analytic solution $t+t^{-1}=E-W$ with $-1<t(-2)<0$. Write $A_j=F_j-tF_{j-1}$, $B_j=F_j-t^{-1}F_{j-1}$. Diagonalizing the middle transfer in the vectors $(t,1)^{\mathsf T},(t^{-1},1)^{\mathsf T}$ gives the characteristic polynomial multiplied by $-(t-t^{-1})t^{M+1}$ as

$$
A_k^2+\gamma^2 A_{k-1}^2-t^{2M+2}(B_k^2+\gamma^2 B_{k-1}^2)
+c(t-t^{-1})t^{M+1}.
$$

For fixed $k$ this tends locally uniformly to $(A_k-i\gamma A_{k-1})(A_k+i\gamma A_{k-1})$. Put $E=-2\cos\theta$ and $d=i\gamma$. The sine formula gives a root of the first factor from $(k-1)\theta+\Phi(\theta)=\pi$ where

$$
\Phi=\frac1{2i}\sum_{u=t(E),d}\log\frac{\exp(i\theta)+u}{\exp(-i\theta)+u},\qquad \Phi(0)=0.
$$

Here $\Phi$ is odd analytic with derivative $1/(1+t(-2))+1/(1+i\gamma)$ at zero. The implicit function theorem gives a simple root $\theta=\pi/(k-1+\Phi'(0))+O(k^{-4})$ and thus $\Im E=2\pi^2\gamma k^{-3}/(1+\gamma^2)+O_{W,\gamma}(k^{-4})>0$. The two factors have no common zero by the free determinant identity. First fix $k$ large, then take $M$ large and apply Rouché's theorem. This proves persistence of a nonreal pair.

### Finite examples

At $W=t=2$, $N=26$ the two words in the program give $(Q,Q',Q'')=(4,0,-1160)$ and $(-4,0,1192)$ at energy one. For $a=1,b=-1$ with 20 zero sites at each end, barriers of height six and lengths two through five give 40 nonreal roots in each case. At height one, lengths four and five give 24 and 28. The counts are from integer Sturm sequences.

## References

1. [Artur Avila. On the spectrum and Lyapunov exponent of limit periodic Schrodinger operators](https://arxiv.org/abs/0807.4339)
2. [P. Wang, K. L. Zhang, Z. Song. Semi-localization transition driven by a single asymmetrical tunneling](https://arxiv.org/abs/1909.02888)
3. [Cui-Xian Guo, Xueliang Wang, Haiping Hu and Shu Chen. Accumulation of scale-free localized states induced by local non-Hermiticity](https://doi.org/10.1103/PhysRevB.107.134121)
4. [Aziz Hasan, Anant Vijay Varma, Namit Anand, Sourin Das. Universality and Dynamical Inequivalence in Isospectral Non-Hermitian Anderson Transitions](https://arxiv.org/abs/2607.07714)
