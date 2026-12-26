# A Fourier obstruction in six residue classes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-075 · First edition

## Abstract

For a signed triple-error tiling in dimension at least four, the dimension must be congruent to 1, 2 or 3 modulo nine.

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

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Tao Zhang, Yanlu Lian and Gennian Ge. On lattice tilings of the integer lattice by limited magnitude error balls B(n,2,1,1)](https://arxiv.org/abs/2301.05834)
3. [Ang Xiao. On Lattice Tilings by Symmetric Limited Magnitude Error Balls: Q-polynomials and Ideal Characterization](https://arxiv.org/abs/2611.02394)
4. [Peter Horak, Dongryul Kim. Algebraic Method in Tilings](https://arxiv.org/abs/1603.00051)
5. [Rachel Greenfeld and Terence Tao. The structure of translational tilings in the integer lattice](https://arxiv.org/abs/2010.03254)
