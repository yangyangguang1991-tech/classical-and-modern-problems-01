# Displacements between a fixed pair of centres

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-081 · First edition

## Abstract

At most three distinct tripled steps lead between two prescribed distinct centres in a quotient without residual periods. Equality forces congruence modulo three.

## Setting and related work

The error-ball model follows Wei and Schwartz. Zhang, Lian and Ge consider lattice centres for two signed errors. Xiao studies lattice criteria with prime factors of multiplicity one. The arguments here distinguish arbitrary centre sets from lattice centres. The dilation and common-zero methods draw on Horak and Kim and on Greenfeld and Tao.

## Contents

- [A prime-power zero for an arbitrary translational tile](#a-prime-power-zero-for-an-arbitrary-translational-tile)
- [Three-unit moves in a signed ball](#three-unit-moves-in-a-signed-ball)
- [A necessary divisibility condition for three signed errors](#a-necessary-divisibility-condition-for-three-signed-errors)
- [Cyclotomic obstruction and moment support](#cyclotomic-obstruction-and-moment-support)
- [The lattice case and equidistribution](#the-lattice-case-and-equidistribution)
- [Counting tripled displacements](#counting-tripled-displacements)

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

## Counting tripled displacements

Among all tilings with full-rank periods choose a quotient minimizing $m$. Then $D$ has no nonzero period. Also each prime divisor $p$ of $|G|$ divides $N$. Otherwise $D\oplus pV=G$ by dilation. Restrict to $pG$ and pull the tiling back by $x\mapsto px\bmod\Lambda$. The new cell has $|D\cap pG|=m/[G:pG]<m$ centres. This argument may change the tiling. In particular a minimizing quotient has odd order.

For any quotient in which $D$ has no nonzero period, each $h\in3T$ gives a permutation of $D$ by
$$
 x+h=y+u,\qquad x,y\in D,\quad u\in T .
$$
Existence follows from the local rule, uniqueness from the tiling and inversion from replacing $h$ by $-h$. It has a fixed point exactly when $h\in T$.

Fix $x\ne y$ and write $b=y-x$. The possible $h=b+u$ number at most three, and three require $b\in3G$. Indeed choose $z\in D$ with $z+b\notin D$. For each such $h$, the centre at $z+h$ is $z+b+\Delta_u$ with $\Delta_u=u-u'\ne0$ and $u'\in T$. Compare integer representatives. Two different differences of maximum norm one would differ by a nonzero element of $V-V$, which is forbidden even when their images coincide, by injectivity. At most one such difference occurs and it has at most two ordered representations. Two distinct doubled steps are forbidden together by dilation by two. A doubled step $2a$ has a unique representation. If both kinds occur, the first must have component $-1$ along $a$ to avoid a forbidden difference. With three choices, $u$ therefore includes both $a$ and $-a$. Then $b\pm a\in3G$ implies $b\in3G$.

Summing from a fixed $x$ using equidistribution yields $|3T\setminus T|\le2(m-1)+(m/q-1)$. For odd $|G|$ a fibre of $T\to3T$ of size $l$ gives at least $2(l-1)$ ordered distinct pairs whose difference is a tile point. Opposite steps can coalesce only in the zero fibre, where pairs with zero suffice. Each nonzero difference occurs at most twice and lies in the kernel of tripling, of order $q$. Thus $k-|3T|\le q-1$ and
$$
 b_0=|T\setminus3T|\le 2m+m/q+q-4 .
$$

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Tao Zhang, Yanlu Lian and Gennian Ge. On lattice tilings of the integer lattice by limited magnitude error balls B(n,2,1,1)](https://arxiv.org/abs/2301.05834)
3. [Ang Xiao. On Lattice Tilings by Symmetric Limited Magnitude Error Balls: Q-polynomials and Ideal Characterization](https://arxiv.org/abs/2611.02394)
4. [Peter Horak, Dongryul Kim. Algebraic Method in Tilings](https://arxiv.org/abs/1603.00051)
5. [Rachel Greenfeld and Terence Tao. The structure of translational tilings in the integer lattice](https://arxiv.org/abs/2010.03254)
