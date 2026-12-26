# Descent in sparse residue classes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-077 · First edition

## Abstract

A congruence for signed coordinate counts, a size inequality and a consecutive block of nonresonant indices allow descent from any prime-power order to the prime case. This excludes tilings under the stated conditions.

## Setting and related work

The error-ball model follows Wei and Schwartz. Zhang, Lian and Ge consider lattice centres for two signed errors. Xiao studies lattice criteria with prime factors of multiplicity one. The arguments here distinguish arbitrary centre sets from lattice centres. The dilation and common-zero methods draw on Horak and Kim and on Greenfeld and Tao.

## A prime-power zero for an arbitrary translational tile

For a finite tile $V\subset\mathbb Z^n$ containing zero, let $N=|V|>1$ and write $B(X)=\sum_{v\in V}X^v$. A tiling means $Bf=1$, where $f$ is the centre indicator and $X^vf(x)=f(x-v)$. Write $B_a=B(X^a)$.

**Dilation.** If $B_af=1$ and $p$ is a prime that does not divide $N$, then
$$
 B_{pa}f\equiv B_a^pf=N^{p-1}\equiv1\pmod p.
$$
Thus $B_{pa}f-1$ is nonnegative. Applying $B_a$ gives zero by commutation. The zero shift occurs, so the difference vanishes everywhere. Factoring $a$ proves the formula for all positive $a$ coprime to $N$. This is the dilation argument of Horak and Kim and of Greenfeld and Tao.

**Lemma.** For every prime divisor $p$ of $N$, some character of exact order $p^d$, $d\ge1$, has zero sum on $V$.

**Proof.** Set $M=\prod_{\ell\mid N,\ \ell\ {\rm prime}}\ell$. Take the common zeros in the complex algebraic torus of $B_{1+jM}$ for $0\le j<N$. At such a point $z$, group the terms by $z^{Mv}$. The equations form a Vandermonde system on at most $N$ distinct nodes. Hence each group has sum zero. Within a group with representative $w$, the ratios $z^{v-w}$ are $M$-th roots of unity.

Consequently the common zero set is a finite union of systems $X^{u_i}=\lambda_i$. Enumerate partitions and ratios with zero sum in every group, including the representative's ratio 1. These conditions suffice even when groups merge. If in one consistent system all $\lambda_i$ have $p$-power order, Smith normal form gives a solution of $p$-power order. Indeed the row operations preserve the subgroup of such roots, every positive power map on their union is onto, and the free coordinates can be set to 1. The all-ones point is impossible since $B(1)=N$.

Otherwise choose, from each consistent system, a monomial $X^u$ whose value has order divisible by a prime $\ell\ne p$. Raising it to a suitable power gives a monomial $X^w$ of order $\ell$ there. The product $H$ of the corresponding factors $\sum_{i=0}^{\ell-1}X^{iw}$ vanishes on the common zero set and $p\nmid H(1)$. An empty product is allowed. The Laurent Nullstellensatz gives $H^b=\sum_j Q_j B_{1+jM}$ for an integer $b\ge1$. Apply this identity to $f$ and evaluate it separately at 1. The result
$$
 H^b f=\sum_j Q_j(1)=H(1)^b/N
$$
equates an integer at each site to a rational number with denominator divisible by $p$. This contradiction proves the lemma. No period or invariant measure was assumed.

## Cyclotomic obstruction and moment support

Take $n\ge5$, $k=2n+1$, $V$ the vectors with at most three nonzero entries, each $\pm1$, and $N=1+2n^2+8\binom n3$. For a prime $p\ge5$ dividing $N$, the prime-power lemma gives a zero with coordinate values $\zeta^{a_i}$ of collective exact order $p^d$, where $\zeta$ is primitive. Write $\tau_u(\zeta)=\zeta^u$ for $p\nmid u$. Expanding $6B$ by elementary symmetric functions, with $P=1+\sum_i(\zeta^{a_i}+\zeta^{-a_i})$, gives
$$
 P^3-3P\tau_2P-(6n-12)P+2\tau_3P-6=0. \qquad (2)
$$
A rational $P$ would be an integer and solve $P^3-3P^2-(6n-14)P-6=0$. Testing the signed divisors of 6 rules this out for all integers $n\ge5$.

Put $C_j=12(n^2+1)-3k\,2^j+2\cdot3^j$. Some $C_j$ with even $2\le j\le p-1$ must be zero modulo $p$. Indeed choose a distinct conjugate $P'$ and write $P-P'=\pi^a U$ with $\pi=1-\zeta$ and $\pi\nmid U$. The valuation is finite since the norm of $\pi$ is $p$. Modulo $\pi$ the field of residues is $\mathbb F_p$, all conjugates reduce to $k$ and $\tau_u(\pi)/\pi$ reduces to $u$. Conjugation fixes the difference, so $a$ is even. Subtract the equations (2), divide by $\pi^a$ and reduce. The linear terms yield $C_a U=0$ since $3k^2-3k-6n+12=12(n^2+1)$. Reduce the index modulo $p-1$, retaining $p-1$ as the representative of zero.

For finer information let $h=(p-1)/2$. Form the set $J$ of integers $1\le i<h$ with $C_{2i}=0$ modulo $p$, and let $I$ consist of all sums of elements of $J$ below $h$, including 0. Repetition is allowed. In the residue field put $S_j=\sum_i(a_i^j+(-a_i)^j)$ for $j>0$. Then
$$
 S_{2i}=0\quad(1\le i<h,\ i\notin I).
$$
To see this, take tile exponents modulo $p^d$. Their distribution polynomial is divisible by $\Phi_{p^d}=\sum_{j=0}^{p-1}X^{jp^{d-1}}$. The quotient has degree below $p^{d-1}$. The lifts of each lower residue are therefore equally frequent. After projection modulo $p$ all counts are equal when $d=1$, and each count is divisible by $p$ when $d>1$. The moments of degrees 1 through $p-2$ vanish in either case. Substitute the truncated exponential into the tile sum, working modulo $X^{p-1}$ in characteristic $p$. The step series has constant $k$ and coefficients $S_j/j!$, and the two powers in (2) replace $X$ by $2X$ and $3X$. At degree $j$, after multiplication by $j!$, the linear term is $C_j S_j$. The other products involve strictly positive indices summing to $j$. Odd moments vanish by symmetry. Induction proves the support statement.

If $p>2n+1$ and all $C_{2i}$ through $i=n$ are nonzero, the first $n$ power sums of the $a_i^2$ vanish. Newton's identities, with $n<p$, force all $a_i$ to vanish modulo $p$, contradicting exact order. This is the large-prime test.

For each nonzero $r$ write $b_r$ for its multiplicity among the signed exponents. Then $b_r=b_{-r}$ and the sum over one representative of each pair is at most $n$. Orthogonality on $\mathbb F_p^\times$ gives
$$
 b_r=-S_{p-1}-\sum_{i\in I\setminus\{0\}}S_{2i}r^{-2i}\pmod p. \qquad (3)
$$
Equivalently these residues are values of a polynomial supported on $I$ on the group of squares of order $h$. A change of variable by a unit $u$ modulo $p-1$ gives degree at most $m=\max_{i\in I}(ui\bmod h)$. If the values are nonconstant, any residue occurs at most $m$ times. Sorting the nonnegative integer counts gives
$$
 n\ge\sum_{i=0}^{h-1}\lfloor i/m\rfloor . \qquad (4)
$$
Thus $m=0$ or failure of (4) forces constant counts modulo $p$. The passage from a congruence to an actual vanishing statement will require a separate argument.

## Descent through sparse residue classes

Suppose the moment argument forces constant residues in (3). Assume also that
$$
 p>4,\qquad (p-4)^2>24n,\qquad C_{p-1}\ne0\pmod p
$$
and that some consecutive $R=2\lfloor n/p\rfloor$ indices modulo $p-1$ have $C_j\ne0$ modulo $p$. This includes odd indices. For $R=0$ the last condition is empty. These conditions rule out a tiling.

Keep $n$ fixed in (2), allowing $P$ to have only $m'\le n$ coordinate pairs with $2m'+1\equiv k\pmod p$. Choose a representation satisfying (2) with $d\ge1$ minimal. In the proof of the support property, use the polynomial
$$
 P(Y)^3-3P(Y)P(Y^2)-(6n-12)P(Y)+2P(Y^3)-6
$$
reduced modulo $Y^{p^d}-1$. The divisibility argument works with signed coefficients. The same linear coefficients $C_j$ occur because the new constant reduces to $k$. Consequently the same tests imply constant residues for these smaller representations.

For $d=1$ let $D$ be the largest absolute value of a conjugate of $P$. The norm gives $D\ge1$. Equation (2) implies $D^2\le3D+6n-10+6/D\le3D+6n-4$, so $D<\sqrt{6n}+2$. Fourier inversion on the cyclic group of order $p$ bounds the difference of two nonzero counts by $2(p-1)D/p<p$, since the common zero-frequency term cancels. The counts are equal as integers. The sum of all nontrivial $p$-th roots is $-1$, making $P$ rational, a contradiction.

For $d>1$ the projected polynomial coefficients all vanish modulo $p$. Constancy of the counts gives $S_j=0$ for $1\le j\le p-2$. Retain the term of degree $p-1$ in the exponential substitution, whose denominator is still invertible. It gives $C_{p-1}S_{p-1}=0$. Equation (3) now forces all nonzero counts to be divisible by $p$. Symmetry leaves at most $R$ occupied nonzero classes.

Set $\eta=\zeta^p$ and $\lambda=1-\eta$. Write $P=\sum_{r=0}^{p-1}\zeta^r U_r$ with $U_r\in\mathbb Z[\eta]$. This decomposition is unique by the relative degree $p$. Here $U_0\equiv k\bmod\lambda$ and all other coefficients vanish modulo $\lambda$. If any other coefficient is nonzero, let $v$ be the smallest of their finite valuations and set $c_r=U_r/\lambda^v\bmod\lambda$ for $r\ne0$. Take the coefficient of $\zeta^r$ in (2) for $r\ne0$, divide by $\lambda^v$ and reduce. Two nonzero-class factors vanish after reduction, carries are powers of $\eta$ reducing to 1, and $\tau_u(\lambda)/\lambda$ reduces to $u$. Thus
$$
 12(n^2+1)c_r-3k\,2^v c_{r/2}+2\cdot3^v c_{r/3}=0 .
$$
Multiplying by $r^j$ and summing gives $C_{v+j}\sum_{r\ne0}c_r r^j=0$. The consecutive block supplies as many consecutive zero moments as there are nonzero $c_r$. A Vandermonde matrix with nonzero distinct nodes, after factoring out their initial powers, is nonsingular. This is a contradiction. Thus every $U_r$ for $r\ne0$ vanishes exactly. Delete these classes in opposite pairs. The number of deleted coordinates is divisible by $p$, so the reduced representation using $\eta$ satisfies all conditions and has smaller $d$. This proves the descent criterion.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Tao Zhang, Yanlu Lian and Gennian Ge. On lattice tilings of the integer lattice by limited magnitude error balls B(n,2,1,1)](https://arxiv.org/abs/2301.05834)
3. [Ang Xiao. On Lattice Tilings by Symmetric Limited Magnitude Error Balls: Q-polynomials and Ideal Characterization](https://arxiv.org/abs/2611.02394)
4. [Peter Horak, Dongryul Kim. Algebraic Method in Tilings](https://arxiv.org/abs/1603.00051)
5. [Rachel Greenfeld and Terence Tao. The structure of translational tilings in the integer lattice](https://arxiv.org/abs/2010.03254)
