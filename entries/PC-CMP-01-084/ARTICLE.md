# A common period and a finite decision problem

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-084 · First edition

## Abstract

Every signed triple-error tiling above dimension three would admit a common explicit period. Existence in any fixed dimension reduces to a finite exact-cover problem.

## Setting and related work

The error-ball model follows Wei and Schwartz. Zhang, Lian and Ge consider lattice centres for two signed errors. Xiao studies lattice criteria with prime factors of multiplicity one. The arguments here distinguish arbitrary centre sets from lattice centres. The dilation and common-zero methods draw on Horak and Kim and on Greenfeld and Tao. Herva and Kari provide background on periodic decompositions. A bounded-function version is proved here.

## Contents

- [A prime-power zero for an arbitrary translational tile](#a-prime-power-zero-for-an-arbitrary-translational-tile)
- [Three-unit moves in a signed ball](#three-unit-moves-in-a-signed-ball)
- [A necessary divisibility condition for three signed errors](#a-necessary-divisibility-condition-for-three-signed-errors)
- [Cyclotomic obstruction and moment support](#cyclotomic-obstruction-and-moment-support)
- [Descent through sparse residue classes](#descent-through-sparse-residue-classes)
- [A complete finite exclusion through dimension 250,000](#a-complete-finite-exclusion-through-dimension-250000)
- [The lattice case and equidistribution](#the-lattice-case-and-equidistribution)
- [Projecting the centre differences](#projecting-the-centre-differences)
- [Common zeros and the unit-step sum](#common-zeros-and-the-unit-step-sum)
- [A period for every centre set](#a-period-for-every-centre-set)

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

## Three-unit moves in a signed ball

Let $E=\{\pm e_i:1\le i\le n\}$, $T=\{0\}\cup E$ and
$$
 V_s=\{v\in\{-1,0,1\}^n:|\operatorname{supp}v|\le s\},\qquad
 N=\sum_{j=0}^s2^j\binom nj .
$$
Assume $s\ge2$, $n>s$ and $C\oplus V_s=\mathbb Z^n$. The direct sum means unique representation. The difference body consists exactly of the integer vectors with maximum norm at most two and sum norm at most $2s$. Split each coordinate of magnitude two between both summands and allocate the unit coordinates to the remaining slots. Thus no two distinct centres differ by a vector in this body. Dilation also forbids any coprime multiple of such a nonzero difference.

**Local rule.** For $c\in C$ and $i\in E$, the centre covering $c+2i$ has the form
$$
 d_i=c+3i+u,\qquad u\in T,\quad u\perp i.
$$
Indeed any displacement with component less than three along $i$ is a forbidden difference, using $s+2\le2s$. Initially $u$ can have $h\le s-1$ nonzero coordinates. If $h\ge2$, choose a signed vector $v$ of weight $s-h$ away from $i$ and the support of $u$. The centre covering $c+2i+v$ has sum displacement at most $2+s-h+s\le2s$ from $c$ and must again have component three along $i$. Its difference from $d_i$ has maximum norm at most two by disjointness, and sum norm at most $s-h+s-1+h=2s-1$. The two centres must coincide. But $i+u-v$ has weight $s+1$. This proves the rule.

**Coprime case.** Suppose $3\nmid N$. The displacement $3i$ itself and differences $3(i-j)$ are forbidden by dilation. Thus $u=\sigma_c(i)$ is a permutation of $E$ without axial fixed points. The return edge gives $\sigma_{d_i}(-i)=-\sigma_c(i)$ because $c$ covers $d_i-2i$.

Write $a=\sigma_c(i)$ and choose $j$ with $\sigma_c(j)=-a$. If $j\ne-i$, the directions are on different axes. Put $b=\sigma_{d_i}(j)$ and $d=\sigma_{d_j}(i)$. Then $b\ne-a$ and $d\ne a$. The two endpoints reached in opposite orders differ by $2a+b-d$, a nonzero vector of sum norm at most four. To avoid the difference body we need $b=a$ or $d=-a$. In the first case the first endpoint differs from $d_j$ by $3(i+a)$, and in the second the other differs from $d_i$ by $3(j-a)$. Dilation forbids both. Hence $\sigma_c(-i)=-\sigma_c(i)$ everywhere.

Now choose any two different axes and put $a'=\sigma_c(j)$. The return edge and sign symmetry imply $b\ne\pm a$ and $d\ne\pm a'$. Hence $a+b-a'-d$ has maximum norm at most two and sum norm at most four. It must vanish. Comparing coordinates gives $b=a'$ and $d=a$. Together with the return edge this makes the permutation constant along every move. Each centre therefore brings the entire coset
$$
 c+(3I+\sigma_c)\mathbb Z^n
$$
with the same signed permutation. Intersecting cosets coincide.

On a cycle of length $j$ and sign product $\epsilon$, the relation $\sigma_c=-3I$ in the quotient gives a period $(3^j-(-1)^j\epsilon)e_i$ for that coset along each axis of the cycle. Thus a common period in all directions is
$$
 L=\operatorname{lcm}_{2\le j\le n}(3^j-1,3^j+1),\qquad N\mid L^n .
$$
The divisibility follows by counting on the torus. A cycle of length $j\le s$ cannot contribute $3^j-1$. It would admit a signed vector $v$ on that cycle with $\sigma_c v=-v$, obtained by reversing the sign along each signed arrow. Then $(3I+\sigma_c)v=2v$ is a forbidden difference. This argument allows different cosets to carry different permutations.

## A necessary divisibility condition for three signed errors

From now on $V=V_3$, $n\ge4$, $k=2n+1$ and
$$
 N=1+2n^2+8\binom n3=(4n^3-6n^2+8n+3)/3 .
$$
For a character with values $z_i$ on the coordinate vectors put $P_a=1+\sum_i(z_i^a+z_i^{-a})$ and $P=P_1$. Expanding elementary symmetric functions of $z_i+z_i^{-1}$ gives
$$
 6B=P^3-3PP_2-(3k-15)P+2P_3-6. \qquad (1)
$$
For example the sums of squares and cubes of those $n$ terms are $P_2-1+2n$ and $P_3-1+3(P-1)$.

**Proposition.** A tiling requires $3\mid N$, equivalently $n\equiv1,2,3\pmod9$ by direct reduction of the volume polynomial.

Assume the contrary and use the common torus of side $L$. Take the Fourier transform of $f=1_C$ with uniform probability normalization. A nonzero Fourier coefficient implies that the character is trivial on at least one of the coset subgroups above, by summing over the disjoint cosets. Thus cubing permutes the multiset of values on $T$ and $P_3=P$ for every power of this character. For a nontrivial support character, dilation by powers of two gives zero tile sum at every such iterate. In particular no iterate becomes trivial. Equation (1) yields
$$
 P(P^2-3P_2-3k+17)=6 .
$$
For $k\ge101$, let $D$ be the largest absolute step sum on the doubling orbit. If $D\ge1$, then $D^2\le3D+3k-11$, so $D<2\sqrt k$. When $|P|\ge1$ this gives $P^2\ge3k-23-6\sqrt k>2k$. Otherwise $0<|P|\le6/(3k-18-6\sqrt k)<3/k$. All these bounds apply to every conjugate. If at most half had absolute value at least one, the absolute norm of the nonzero algebraic integer would be at most $(6/\sqrt k)^{d/2}<1$ for orbit size $d$. Hence the equal-weight mean of $P^2$ over conjugates exceeds $k$.

For every unit $a$ modulo $L$, dilation is allowed since $N\mid L^n$. The translates indexed by $aT$ are disjoint. Parseval gives
$$
 \sum_\chi |\widehat f(\chi)|^2 P_a(\chi)^2=k/N,\qquad
 \sum_\chi |\widehat f(\chi)|^2=1/N .
$$
Average the first identity over $a$, keeping each Fourier weight fixed. The multiplier visits all conjugates equally often. The trivial character contributes multiplier $k^2$, and all other support characters have mean greater than $k$, a contradiction.

For $4\le n<50$, testing $N\mid L^n$ and $3\nmid N$ leaves 4 and 14. In dimension four the only cycle lengths possible are two and four. Their factors omit 13, which divides 65. In dimension fourteen $N=5\cdot661$. A nontrivial support character of 5-power order exists, since otherwise the sums of $f$ over the prime-to-five factor of the torus would be constant and equal to its order divided by $N$, a noninteger. The order of 3 modulo $5^a$ is $4\cdot5^{a-1}$ by the binomial theorem starting with $3^4-1=80$. Thus $P_3=P$ implies $P_2=P$ and $P$ is an integer. It must satisfy $P^3-3P^2-70P-6=0$, which fails for every signed divisor of six.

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

## A complete finite exclusion through dimension 250,000

**Theorem.** Let the tile consist of the integer vectors with at most three nonzero coordinates, each equal to $1$ or $-1$. Among positive dimensions at most 250,000 the admissible dimensions for arbitrary translational tilings are precisely 1, 2 and 3. In these dimensions use the full cube with centres $3\mathbb Z^n$.

The arithmetic tests above leave two cases where (4) is too weak. In both cases we show that the values in (3) must be constant. The proof uses only the bound on their total and applies without change to reduced representations in the descent argument.

### A cubic on a group of order 129

For $n=184143$, take $p=13159$. Here $h=6579$ and $I=\{0,2040,4080,6120\}$. The map $x\mapsto x^{2040}$ on the squares has kernel size 51. The residue polynomial is a cubic $F(y)$ on the group of order 129. The least nonnegative representatives of its values sum to at most $\lfloor n/51\rfloor=3610$. If its degree is one or two, the original total is at least $51\sum_{i=0}^{128}\lfloor i/2\rfloor=208896$, which is impossible.

Suppose its leading coefficient $a_3$ is nonzero. Sum the values on each coset of the subgroup of order three. The linear and quadratic terms disappear. The 43 nonnegative coset sums $s_z$ have total at most 3610 and satisfy
$$
 s_z\equiv3a_0+3a_3 z\pmod p,\qquad z^{43}=1.
$$
Multiplication by 479 permutes these indices and has order 43. The least absolute residues of the differences $s_{479z}-s_z$ have sum at most 7220. But their residues are $Az$, where $A=3a_3(479-1)\ne0$. Direct minimization over $1\le A<p$ gives
$$
 \min_A\sum_{i=0}^{42}\min\{[A479^i]_p,[-A479^i]_p\}=109623 ,
$$
where brackets denote the least nonnegative residue. The accompanying program evaluates all 13,158 choices. This excludes a cubic as well.

### Two quadratic restrictions

For $n=207226$, take $p=528289$. Then $h=264144$ and $I=\{0,j,2j,j+h/2\}$ with $j=117673$ coprime to $h$. On the squares, make the bijective substitution $y=x^j$. Since $j$ is odd, $x^{h/2}=y^{h/2}$. On each half $y^{h/2}=\pm1$ the polynomial becomes
$$
 a_0+(a_1\pm a_3)y+a_2y^2 .
$$
A nonconstant half alone would contribute at least $\sum_{i=0}^{132071}\lfloor i/2\rfloor=4360687260>n$. Both halves are constant and have the same constant term. This supplies the missing congruence.

### Exhaustiveness

For every integer from 4 through 250000 the program computes the volume. The six residue classes with $3\nmid N$ use the Fourier proposition. For the other dimensions it removes all powers of three, then tests each prime divisor $5\le p\le 2n+1$ for absence of any even resonance through $p-1$. If no such obstruction occurs, the cofactor contains only primes greater than $2n+1$. At each $1\le i\le n$, remove all common prime factors with $C_{2i}$ by repeated gcd. Every prime left satisfies the large-prime test. The computation uses unsigned 64-bit arithmetic. The volume is below $2.1\cdot10^{16}$ throughout, and the largest recurrence multiplier is 9. The prime sieve uses indices below 500002. Testing divisibility only after the residue-class test ensures $n\ge5$ in the moment arguments.

Exactly 150 dimensions require descent. The verifier compares this ordered list to the supplied triples $(n,p,u)$, proves each $p$ prime by trial division, tests the volume factor, the size condition, $C_{p-1}$ and indices $0,\ldots,R-1$, and reconstructs the additive closure by unbounded subset sums. For 148 triples a degree bound suffices. The remaining two use the preceding calculations. There is no inference from a finite screen to larger dimensions.

## The lattice case and equidistribution

For any tiling in dimension $n\ge4$ the tile has no zero of order three. Indeed write $t=k-3w$ if $w$ coordinate values are nontrivial cube roots. Then $P=P_2=t$ and $P_3=k$, so (1) gives
$$
 t^3-3t^2+15t-6=(3t-2)k .
$$
Multiplying the numerator by 27 and reducing modulo $3t-2$ gives 80. Enumerating signed divisors of 80 congruent to one modulo three gives the following complete table.

| $t$ | 1 | 0 | 2 | $-1$ | $-2$ | 4 | 6 | $-6$ | 14 | $-26$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $k$ | 7 | 3 | 5 | 5 | 7 | 7 | 12 | 21 | 59 | 250 |

Only dimensions 10 and 29 survive oddness and the lower bound on $k$. For 10, the factor 43 of 1161 gives residues $32,22,14,12,16,11,17,17,16,3$ for $C_{2i}$ through $i=10$. For 29 the factor 5 of 30915 gives residues 4 and 4 for the two even indices. The large-prime and conjugate-difference tests exclude these dimensions respectively.

Take a full-rank period lattice $\Lambda$ and set $G=\mathbb Z^n/\Lambda$. Write $D$ for the centre image, $m=|D|$. Uniqueness implies that the tile injects and $D\oplus V=G$, so $|G|=Nm$. Every nontrivial character of $G/3G$ sums to zero on $D$ by the preceding exclusion. Inversion gives exactly $m/q$ centres in each class, where $q=|G/3G|=3^r$ and $r\ge1$ since $3\mid N$. Hence $q\mid m$. A lattice or its coset would give $m=1$ in its own period quotient. This proves that lattice tilings occur precisely in dimensions one through three. For a coordinate period $L$, one gets $n v_3(L)\ge n+v_3(N)$ and in particular $9\mid L$.

Without assuming periodicity the count in each residue class modulo three in a translated box of side $R\ge1$ is $R^n/(3^n N)+O_n(R^{n-1})$. Multiply the covering identity by each character of the residue group and sum over the box. A bounded shift costs only a boundary layer. Divide by the nonzero tile sum and invert. The estimate is uniform in the translation.

Higher orders genuinely differ. If $n=9l+1$ with $l\ge1$, use a primitive ninth root with exponents $0,3,1,2,4$ repeated $l,2l+1,2l,2l,2l$ times. The primitive ninth roots sum to zero, giving $P=P_2=0$, $P_3=3$ and zero tile sum by (1). A zero alone does not construct a tiling.

## Projecting the centre differences

In a period quotient $G$ translate $D$ to contain 0 and remove all its translation periods by a further quotient. Let $F=\langle D-D\rangle$, $H=G/F$, $\pi:G\to H$ and $\ell=|F|/m$. Each fibre contains exactly $\ell$ tile points by unique decomposition. In particular $\ell\mid N$. Equidistribution gives $F+3G=G$ and $3\nmid |H|$. Write $s=v_3(m)$.

For each $t\in T$ and $d\in D$ the local rule gives $d+3t+u\in D$ for some $u\in T$. Thus multiplication by $-3$ permutes $\pi(T)$. If the target fibre contains just one step, $3t+u$ is a period, hence zero in $G$. Let $R$ denote the fibres containing multiple steps. Every step in such a fibre has a partner in it whose difference is a nonzero tile point. In the opposite-pair case the image must be zero since $H$ has odd order, so one can pair with zero. Each such difference has at most two ordered representations by steps, as seen on the integer lattice and then by tile injectivity. Thus at most $2(\ell-1)$ steps project into $R$. Exclude these fibres and their next $d-1$ images under $-3$. New fibres outside $R$ are singletons. All remaining steps have $d$ successive unique backward lifts, so
$$
 |T\setminus3^dG|\le2d(\ell-1).
$$

The dual 3-primary group has a subgroup of size $3^{s+1}$ because $3\mid N$. Some nontrivial member has nonzero sum on $D$, since inversion otherwise gives $3^{s+1}\mid m$. Its order $3^d$ satisfies $2\le d\le s+1$ by equidistribution. It vanishes on the tile.

**A bound for step sums.** Here and below the finite exclusion yields $k\ge500003$. If all doubling iterates of a character vanish on the tile, let $M$ be the maximum absolute step sum on them. By (1), for $M>0$,
$$
 M^2\le3M+3k-15+(2k+6)/M .
$$
At $M=7\sqrt k/4$ the left side exceeds the right side, and the difference increases thereafter. Thus $M<7\sqrt k/4$. The chosen character satisfies this hypothesis by conjugacy. It is trivial on $3^d G$, giving $k-4d(\ell-1)\le P<2\sqrt k$. Hence
$$
 \ell>1+\frac{k-2\sqrt k}{4(s+1)} .
$$
Quotienting out translation periods divides $|F|$ and $m$ by the same number and can only lower $s$. The weaker inequality with the original $s$ therefore holds as well.

## Common zeros and the unit-step sum

Put $M=\prod_{p\mid N,\ p\ {\rm prime}}p$ and
$$
 U=M\operatorname{lcm}(1,2,\ldots,\lfloor12^{n/2}\rfloor).
$$
Consider the common zeros of $B_{1+jM}$ for $0\le j<N$. The binomial systems in the prime-power lemma have exponents $v-w$ of Euclidean norm at most $2\sqrt3$. If the rank is $r$, the product of the nonzero Smith invariants divides every nonzero minor of order $r$, so each invariant is at most $12^{n/2}$ by Hadamard's inequality. After a unimodular monomial change of variables and extraction of roots, each nonempty system splits into finitely many parts of the form
$$
 X_i=\rho_i Y^{b_i},\quad \rho_i^U=1,\quad b_i\in\mathbb Z^l,\quad Y\in(\mathbb C^\times)^l .
$$
The defining equations of each part fix monomials whose exponents extend to an integer basis. On each part $B_a=0$ for every $(a,N)=1$ because raising the group ratios to the power $a$ preserves their vanishing sums.

On the unit torus the step sums $P_a$ are real. Write $z=\sqrt k$. For every admissible index, (1) gives
$$
 P_a^3-(3k-15)P_a=3P_aP_{2a}-2P_{3a}+6 .
$$
The scalar bound on doubling orbits applies to the supremum as well, by taking a maximizing sequence, so $|P_a|<7z/4$ for all admissible $a$. The bound on $P_{3a}$ used here is only $k$. For $|P_a|\ge1$,
$$
 |P_a^2-3k|\le15+21z/4+(2k+6)/|P_a|.
$$
First $|P_a|>0.97z$, then substitution gives $|P_a^2-3k|\le8z$ and $\big||P_a|-\sqrt3 z\big|<4$. Connectedness forces the range of a fixed $P_a$ into one of three disjoint intervals, the middle one being $(-1,1)$. Its diameter is at most eight, also for $P_{2a}$.

For values $x,y$ on one part, the factor $|x^2+xy+y^2-3k+15|$ is at least $3k-18$ in each interval. Subtraction and the preceding diameter bounds give
$$
 (3k-18)|x-y|\le84z+4k<2(3k-18).
$$
Hence the diameter is strictly below two. Each nonconstant Laurent coefficient, indexed by a nonzero exponent $ab$, is a sum of the corresponding $\rho^{at}$ for steps $t$. Subtract the midpoint of the range before Fourier integration. Its magnitude is strictly less than one. All conjugates satisfy the same estimate by replacing $a$ with $au$ for units $u$ modulo $U$. A nonzero algebraic integer cannot have this property. Thus only the constant term survives. This finite Fourier identity extends to the whole complex torus. In particular $P_{a+U}=P_a$ there, and the cubic equation gives the same property for $P_{3a}$.

These parts may be positive dimensional. In dimension $9l+1$ use $l$ blocks $(Y_j\zeta^i)_{0\le i<9}$ and one coordinate $\zeta^3$ for a primitive ninth root $\zeta$. Since $3\mid N$, every admissible index gives $P_a=P_{2a}=0$ and $P_{3a}=3$ by geometric summation. The tile equations therefore hold for freely varying nonzero $Y_j$.

## A period for every centre set

**Bounded-function lemma.** Suppose finitely many Laurent polynomials annihilate a bounded function $g$ on $\mathbb Z^n$ by translation. Suppose their common zeros in the complex algebraic torus are a finite union of parts cut out by $L_{it}=X^{v_{it}}-\lambda_{it}$ with unit-modulus constants and exponents extending to a basis within each part. Every Laurent polynomial vanishing on this union annihilates $g$.

Choose one equation from each part. Their product vanishes on the common zeros. By the Laurent Nullstellensatz a power of the product annihilates $g$. If $(X^v-\lambda)^b h=0$ with $h$ bounded, the sequence $\lambda^{-j}h(x-jv)$ has zero $b$-th difference and is bounded, hence constant. Commutation and boundedness allow all powers to be removed one at a time. This works for every choice. For an empty union the ideal contains 1. A part equal to the whole torus makes the vanishing polynomial zero identically.

For the first part apply the product over $t$ of
$$
 R^{-1}\sum_{j=0}^{R-1}(\lambda_{1t}^{-1}X^{v_{1t}})^j .
$$
Denote this product by $A_R$. The outputs are uniformly bounded, so along a common subsequence they converge pointwise on the countable lattice to $g_1$. End cancellation shows $L_{1t}g_1=0$ for each $t$. For every product $D$ of one equation from each remaining part, $Dg$ is killed by all first-part equations. Therefore $DA_Rg=A_RDg=Dg$. Passing to the limit gives $D(g-g_1)=0$. Induction decomposes $g$ into bounded functions killed by the corresponding systems. In basis coordinates any polynomial vanishing on one part becomes the zero polynomial after substitution of its fixed variables. Its action on the corresponding function performs exactly this substitution. Summing proves the lemma.

**Theorem.** Every tiling by the signed triple-error ball in dimension $n\ge4$ has $U\mathbb Z^n$ as a period lattice. Indeed the finite exclusion permits the size estimates just used. Set $g=f-1/N$. Dilation shows $B_{1+jM}g=0$ throughout the required range. Apply the lemma to $P_{U+1}-P_1$ and $P_{U-1}-P_1$. The second also vanishes since the constant terms depend periodically on the index and the step set is symmetric. Both differences kill constants, so $P_{U\pm1}f=P_1 f$ pointwise.

For a centre $c$ and signed direction $e$, set $y=c+Ue$. Evaluate the two identities at $y+e$ and $y-e$. The left sums contain $f(c)$, so there are centres $y+e+a,y-e+b$ for $a,b\in T$. If equal they must both be $y$. Otherwise their difference $2e+a-b$ has sum norm at most four and must have maximum norm at least three. Hence $a=e$ or $b=-e$. The centre $y+2e$ or $y-2e$ would differ from $c$ by a unit step times $U+2$ or $U-2$. Both are coprime to the odd volume because $M\mid U$. Dilation forbids this. Thus $y$ is a centre, and both directions give the period.

For existence it suffices to solve the finite equations $\sum_{v\in V}f(x-v)=1$ with binary values modulo $U$ in every coordinate. Conversely a solution extends periodically. For a smaller existence test let $p$ divide the side $L$ of a period cube with $p\nmid N$. Dilation gives a tiling by $pV$ on $G=(\mathbb Z/L)^n$ with the original centres. Restrict to $pG$. Only centres in this subgroup contribute, and division by $p$ identifies the tiling with one by $V$ on $(\mathbb Z/(L/p))^n$. Iterate until every prime factor of the side divides $N$. One may use side
$$
 \prod_{p\mid N,\ p\ {\rm prime}}p^{1+\lfloor\log_p\lfloor12^{n/2}\rfloor\rfloor}.
$$
This last reduction may change the tiling. It decides each fixed dimension in principle and gives no uniform cutoff on possible dimensions.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Tao Zhang, Yanlu Lian and Gennian Ge. On lattice tilings of the integer lattice by limited magnitude error balls B(n,2,1,1)](https://arxiv.org/abs/2301.05834)
3. [Ang Xiao. On Lattice Tilings by Symmetric Limited Magnitude Error Balls: Q-polynomials and Ideal Characterization](https://arxiv.org/abs/2611.02394)
4. [Peter Horak, Dongryul Kim. Algebraic Method in Tilings](https://arxiv.org/abs/1603.00051)
5. [Rachel Greenfeld and Terence Tao. The structure of translational tilings in the integer lattice](https://arxiv.org/abs/2010.03254)
6. [Pyry Herva, Jarkko Kari. On the periodic decompositions of multidimensional configurations](https://arxiv.org/abs/2409.14948)
