# Poisson limits for inequivalent Singer designs

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-009 · First edition

## Abstract

For a shared uniform sample, the number of successful design and centre pairs converges to a Poisson variable in the critical window. The first-order critical length is the square root of eight times q times log q.

## Setting and related work

The deterministic cyclic construction follows Roldán-Pensado, Raggi and Garibay. The multiplier group used to count inequivalent Singer designs is given by the classical difference-set theory of Halberstam and Laxton.

## Sampling convention

All positions are sampled uniformly without replacement from one period and the same sample is tested for every parameter. A successful colouring takes distinct values on the sample. The order of the sample is irrelevant. The strong dependencies along a consecutive arithmetic progression are absent here, so none of the random thresholds implies an interval bound. Logarithms are natural. Write $(x)_r=x(x-1)\cdots(x-r+1)$.

## Relative error for rare collisions

Take $m=O(\sqrt{Q\log Q})$ independent draws with replacement. For a fixed list of $r$ maps let $I_{ij}$ mean that draws $i,j$ agree under at least one map and put $w=\Pr(I_{ij})$. Suppose that conditional on any fixed value of either endpoint the collision probability is at most $C_r/Q$. Then
$$
\Pr(\text{no collision})=
\exp\left(-\binom m2 w+O_r(m^3/Q^2)\right).
$$

Events with disjoint index sets are independent as families. Two edges sharing an endpoint have joint probability at most $C_r^2/Q^2$ by conditioning on that endpoint. For an edge $I$ split any set of other edges to be avoided into nonneighbours $A$ and at most $2m$ neighbours $B$. Write $\bar A$ for avoidance of all of $A$. Inductively all such conditional probabilities of a single event are at most $2w$. Indeed if $B$ is empty the answer is $w$. Otherwise $\Pr(\bar B\mid\bar A)\ge(1-2w)^{2m}\ge1/2$ by exposing the constraints in $B$ in turn, each with fewer preceding conditions. This proves the upper bound $w(1-2w)^{-2m}$. For a lower bound subtract from $w$ the sum over $J\in B$ of $\Pr(I\cap J\mid\bar A)$. Removing from $A$ the at most $2m$ neighbours of $J$ leaves a family jointly independent of $I\cap J$. Restoring them increases the bound by at most $(1-2w)^{-2m}$. Thus every conditional collision probability is $w+O_r(m/Q^2)$. Multiply the avoidance probabilities and expand the logarithm.

In the applications the population has size of order $Q^2$. No collision forces distinct draws. Division by the probability of distinctness, $1-O(m^2/Q^2)$, gives the result for sampling without replacement with relative error $1+o(1)$. Excluding finitely many prescribed centres first likewise costs a factor $1+o(1)$ when avoidance is required for success.

## A large subfamily of projective designs

Use the points $[x]$ of $\mathbb F_{q^3}$ modulo nonzero scalars and the group of order $v=q^2+q+1$ acting on them by multiplication. A generator orders the points. A change of generator pulls the lines back by $[x]\mapsto[x^d]$ with $d$ a unit modulo $v$. A centre colours the other points by its pencil of lines. In the index set, all translations are already included by varying the centre.

Fix $a_0\ge2$ and put $D_0=\lfloor\sqrt q/(\log q)^{a_0}\rfloor$. Use exponents $d=A+Bq$ with $D_0/2<B\le D_0$ prime, $1\le A<D_0/2$ and $\gcd(d,v)=1$. They form a set $I$ of size $q^{1-o(1)}$. Indeed they are distinct, and inclusion-exclusion for each $B$ gives $(D_0/2)\varphi(v)/v+O(2^{\omega(v)})$ choices of $A$. Here $\omega$ counts distinct prime factors. Use $2^{\omega(v)}=v^{o(1)}$, $\varphi(v)/v=v^{-o(1)}$ and the prime number theorem.

In the three conjugate coordinates $X,Y,Z$ of the cubic extension, the pullback of a trace line has equation
$$
aX^AY^B+a^qY^AZ^B+a^{q^2}Z^AX^B=0,\qquad a\ne0.
$$
These coordinates are related to ground-field basis coordinates by an invertible linear transformation over the algebraic closure, by separability. The displayed homogeneous polynomial is absolutely irreducible. Its Newton triangle has three primitive edges since $\gcd(A,B)=1$. The Newton polygon of a product is the Minkowski sum of the polygons of the factors, as follows by multiplying their extreme forms in each direction. A segment summand would give opposite parallel edges. Two two-dimensional summands would both need the three edge directions and split each primitive lattice length into positive integers, which is impossible. No common coordinate factor occurs. Distinct exponents here have distinct supports. Bézout's theorem bounds the intersection of lines pulled back by two distinct exponents in $I$ by $4D_0^2$.

At $a_0=2$ take all $T_0=v|I|$ choices of exponent and centre. For a fixed ordered tuple of $r$ distinct parameters condition on avoiding the centres. The single-map pair probability is $1/q+O_r(q^{-2})$ since each ray off its centre has $q$ points before exclusions. For two different exponents the double-collision probability is at most $4D_0^2/(v-r)$ by fixing the first endpoint. For equal exponents with distinct centres, a shared ray must be the line through the centres. Its total contribution is $O(q^{-2})$. Otherwise the two rays share only the given endpoint. Thus $w=r/q+O_r((1+D_0^2)/q^2)$. The rare-collision estimate gives joint survival $(1+o(1))e^{-r\lambda}$ for $\lambda=\binom m2/q=\log T_0+O(1)$ since $D_0^2\log q/q=o(1)$. If $\lambda-\log T_0\to c$ the factorial moments again give $\operatorname{Poisson}(e^{-c})$. The expected additional successes from allowing a sampled centre a spare colour are bounded by $T_0(m/v)\exp(-\binom{m-1}2/q+o(1))=o(1)$.

It follows by monotonicity that below $(\sqrt6-\delta)\sqrt{q\log q}$ some parameter succeeds with probability tending to one, for every fixed $0<\delta<\sqrt6$. For all generator choices there are at most $v^2$ parameters. The single-map estimate, including the same internal-centre correction, gives failure with probability tending to one above $(\sqrt8+\delta)\sqrt{q\log q}$ for any $\delta>0$.

## Full projective family

Write $q=p^f$ and $v=q^2+q+1$. Two choices of multiplier differing by a power of $p$ induce the same design. The numerical multiplier theorem for a Singer difference set, as in Halberstam and Laxton, gives exactly this subgroup. Counting one copy per design and one choice per centre gives
$$
T=v\varphi(v)/\operatorname{ord}_v(p).
$$
For $\lambda=\binom m2/q$ with $\lambda-\log T\to c$, the number $Z$ of successful parameters converges in distribution to $\operatorname{Poisson}(e^{-c})$. The probability of at least one success tends to $1-\exp(-e^{-c})$. In particular the first-order critical length for random positions is $\sqrt{8q\log q}$, since $\operatorname{ord}_v(p)\le3f$, $\varphi(v)=v^{1-o(1)}$ and success is monotone in the sample size. We first require the centre to lie outside the sample.

### The degree of a power map

In cyclic coordinates let $D$ be the index set of one line. All lines are its translates and every nonzero ordered difference occurs once. For a unit $d$ outside $\langle p\rangle$ we prove, uniformly,
$$
\max_t|dD\cap(D+t)|\le0.9q+O(1)
$$
for all sufficiently large $q$.

Represent $d$ by $a+bq$ modulo $v$. The kernel lattice has basis $(q,-1),(1,q+1)$ by the determinant. In the conjugate coordinates $X,Y,Z$ the normalized exponent vector is $(a-s,b-s,-s)$ with $s=\min(0,a,b)$, and the other two components of the map use cyclic permutations. Its degree is
$$
F(a,b)=\max(a+b,b-2a,a-2b).
$$
Write $H(d)$ for the minimum over representatives. A ground-field line in these coordinates has three nonzero conjugate coefficients. It meets the coordinate axes at three distinct marked points, none a coordinate vertex. The normalized map has no base point on that line, because each variable is absent from at least one monomial. The power $u=q+2$ acts on representative pairs by $(a,b)\mapsto(2a-b,a+b)$ modulo the lattice.

First work at unit scale, minimizing $F$ modulo $\mathbb Z^2$ to obtain $f_0$. For $0\le a\le b\le1$, three representatives give the upper bounds
$$
s_0=a+b,\quad t=a-2b+2,\quad w=b-2a+1.
$$
They come from $(a,b),(a,b-1),(a-1,b-1)$ respectively. If $f_0>0.9$, the deviations $S=s_0-1,T_1=t-1,U=w-1$ sum to zero and are each greater than $-0.1$. Their range is at most $0.3$. The transformed pair is congruent to $(-U,S)$, for which $F$ is the maximum of $S-U,U-T_1,T_1-S$. For $0\le b\le a\le1$ interchange $a,b$ in the three bounds. The transformed pair is then congruent to $(-T_1,S)$ and the range estimate still applies. Hence $\min(f_0(a,b),3f_0(2a-b,a+b))\le0.9$. At scale $q$ the fundamental parallelogram differs from the square by bounded distances. Only boundedly many translates were used. Replacing each scaled integer translation by its actual lattice translation changes coordinates by $O(1)$, and $F$ is Lipschitz. We obtain
$$
\min(H(d),3H(ud))\le0.9q+O(1).
$$

### Coincident images

Compare the image of a source line under $d$ with a target line, or apply the further power $u=q+2$ to both sets of rational points. The latter transformation uses $X^2Y,Y^2Z,Z^2X$ and sends the three marked points of the target line to the three coordinate vertices. Its image is not a line. A base-point-free map of degree three from a line has image degree times parametrization degree equal to three, so this curve is cubic with birational parametrization. For the first comparison take $u=1$ and the identity parametrization. If the image curves differ, pulling back the target equation bounds the number of source points by $H(d)$ or $3H(ud)$ respectively. Use the smaller bound. The further power need not be injective since we only seek an upper bound.

Suppose the images coincide for the chosen comparison. The source map of normalized exponent $ud$ then factors through the normalization of the target image, giving a nonconstant map $\psi$ between the two original lines. It is defined over $\mathbb F_q$ by birationality and extends everywhere on the smooth source line. The exponent vector is nonconstant because $ud\not\equiv0\pmod v$. The inverse image of the coordinate triangle on either line consists precisely of its three marked points. Thus $\psi$ permutes the marks and each target mark has a single geometric preimage, since $\psi$ is surjective. Move corresponding marks to $0,\infty,1$. The first two fibres force $\psi(t)=ct^k$, and the third forces $c=1$ and $k=p^j$ for some $j\ge0$. The ground-field Frobenius permutes both triples in the same cyclic order. Rationality therefore makes the permutation a cyclic shift.

At a source mark on $X=0$, the order of the ratio of two consecutive coordinates equals the difference between the corresponding exponents of $X$. The other marks give cyclic differences. Under $\psi$ each order is multiplied by $p^j$. The kernel of the three differences consists of constant triples, which represent the zero exponent modulo $1+q+q^2$. Hence
$$
ud\equiv p^jq^i u\pmod v
$$
for some $i$. This forces $d\in\langle p\rangle$ unless $\gcd(q+2,v)=3$, the only other possibility since $v=(q+2)(q-1)+3$. In that case $d=h+\ell v/3$ for $h\in\langle p\rangle$ and $\ell=1$ or 2. For every nontrivial character the squared absolute sum on $D$ equals $q$ by the difference property. The three residue classes modulo three therefore have sizes $(q+1)/3+O(\sqrt q)$. Their images lie on three distinct translates of $hD$, at most one equal to the target and the others meeting it once. This gives $q/3+O(\sqrt q)$, completing the bound.

### Simultaneous collisions

Take the designs with lines translated from $D$ and $E=dD$, and respective centres $0,s$. Set $z_g=|D\cap(E+g)|$. With the centres allowed as endpoints, the number of ordered distinct pairs collinear with both respective centres in the two designs is
$$
\sum_g z_{g-s}z_g(z_g-1).
$$
Indeed the first pencil uses translates $D-x$ for $x\in D$ and the second uses $E+s-y$ for $y\in E$. The relative shift $g=s+x-y$ has $z_{g-s}$ representations. Each pair of lines then shares $z_g$ points. Two distinct endpoints determine their line uniquely in each design. Changing to independent draws outside a fixed bounded number of centres alters the count by $O_r(v)$ including repeated endpoints. Thus the simultaneous collision probability multiplied by $q$ is
$$
H_s=q^{-3}\sum_g z_{g-s}z_g(z_g-1)+O_r(q^{-1}).
$$
The difference property gives $\sum_g z_g(z_g-1)=q(q+1)$ and $\sum_g z_g z_{g-s}=v+2q+q^2\mathbf1_{s=0}$ by convolution of the two difference multiplicity functions $1+q\mathbf1_{0}$.

Let $\eta=(\log q)^{-4}$ and $R=\{g:z_g>\eta q\}$. Then $|R|=O(\eta^{-2})$, and $\sum_{g\in R}z_g\le q+1+\binom{|R|}2$ because distinct translates meet just once. Terms with $g-s$ outside $R$ contribute $O(\eta)$ to $H_s$ by the first identity. Terms with $g$ outside $R$ obey the same bound by the second. Call two distinct parameters adjacent if the leading sum divided by $q^3$ exceeds $(\log q)^{-2}$. This definition is independent of any other centres subsequently excluded. Adjacency requires $s\in R-R$ for large $q$. Each parameter has at most $D_o=q^{2+o(1)}$ neighbours with another centre, by counting the designs and possible shifts.

For $s\ne0$, two heavy indices are distinct and $z_g z_{g-s}\le(\sum_R z)^2/4$. Summing the remaining factor gives $H_s\le1/4+o(1)$. For $s=0$ and different designs, each peak is at most $0.905q$ for large $q$ by the degree estimate. Convexity, the cap and the total heavy mass give $H_0\le0.905^3+0.095^3+o(1)<0.743$.

For the same centre a sharper degree count is needed. Use the set $I$ above with $a_0=10$. In every translate $hI^{-1}$ in the unit group, lines of different designs intersect in at most $4q/(\log q)^{20}$ points by the polynomial argument. If $k$ of these multipliers each supply a line meeting $D$ in more than $\eta q$ points, Cauchy–Schwarz for the incidence counts on $D$ gives
$$
k^2\eta^2q^2\le(q+1)\big(k(q+1)+4k^2q/(\log q)^{20}\big).
$$
Hence $k=O(\eta^{-2})$. Summing over $h$, each multiplier occurs $|I|$ times. Even before quotienting out the true multipliers the number of possible same-centre neighbours is at most $D_s=O(\varphi(v)\eta^{-2}/|I|)=q^{1+o(1)}$.

### Factorial moments after removing adjacent successes

For an ordered tuple of $r$ distinct parameters without an internal edge, condition on avoiding the centres. The pair collision rate $w$ satisfies $qw=r+O_r((\log q)^{-2})$ by the first two inclusion-exclusion bounds. The rare-collision estimate gives joint success $(1+o(1))e^{-r\lambda}$ uniformly. There are $(1+o(1))T^r$ such tuples.

Let $Y$ count successful parameters having no successful neighbour. The expected number of ordered successful adjacent pairs at the same centre is at most
$$
O(TD_s T^{-2+0.743+o(1)})=q^{-3+4(0.743)+o(1)}=o(1).
$$
For distinct centres use $D_o$ and $0.251$ instead, again giving $o(1)$. Thus $Y=Z$ with probability tending to one. To compute moments of $Y$, bound the successful internally nonadjacent tuples meeting an additional successful neighbour. Let this outside parameter be adjacent to exactly $k=k_1+k_2$ members, of which $k_1$ share its centre. The number of choices is at most
$$
O_r(T^{r+1-k}D_s^{k_1}D_o^{k_2}).
$$
For $k\ge3$ the tuple alone gives success probability $T^{-r+o(1)}$, leaving $q^{4-2k+o(1)}$ at most. If $k=2$ and $k_1\ge1$, this same computation gives $q^{-1+o(1)}$ at most. For two neighbours with other centres, the enlarged tuple has $qw\ge r+1-2(0.251)-o(1)$ and the extra power of $T$ again suffices. For $k=1$ the additional weak interactions cost $T^{o(1)}$ and the two adjacent-pair bounds apply. Therefore the factorial moments of $Y$ tend to $e^{-rc}$ for every fixed $r$. The Poisson law follows for $Y$ and then for $Z$.

Allowing an internal centre to take a spare colour adds at most $T(m/v)\exp(-\binom{m-1}2/q+o(1))=o(1)$ in expectation. Both conventions have the same limit.

### Finite examples

The ordered-pair identity agrees with direct enumeration in 156 cases at $q=3$ and 930 at $q=5$. For the scaled height inequality a grid of $3000^2$ points has maximum $2700/3000$. The geometric proof above applies on the entire square.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [H. Halberstam and R. R. Laxton. Perfect difference sets](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DD7FE75C88D6A8DA24DF43CBEACEC4F8/S2040618500034985a.pdf/perfect-difference-sets.pdf)
