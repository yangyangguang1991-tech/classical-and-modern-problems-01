# Rainbow thresholds under sampling without replacement

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-008 · First edition

## Abstract

Sampling positions without replacement gives a Poisson limit for undercovered centres and for successful exponential parameters. A large subfamily of projective designs has a separate threshold.

## Setting and related work

The underlying cyclic colourings follow Roldán-Pensado, Raggi and Garibay. Bartoli and coauthors and Nagy study saturating sets. The random samples considered here share their positions across parameters.

## Sampling convention

All positions are sampled uniformly without replacement from one period and the same sample is tested for every parameter. A successful colouring takes distinct values on the sample. The order of the sample is irrelevant. The strong dependencies along a consecutive arithmetic progression are absent here, so none of the random thresholds implies an interval bound. Logarithms are natural. Write $(x)_r=x(x-1)\cdots(x-r+1)$.

## External centres and multiple coverage

In any projective plane of order $q$ choose $m$ points from the $v=q^2+q+1$ points. Each line through an external centre containing $j$ selected points contributes $\binom j2$ to its coverage. Let $Z$ count the external centres of coverage less than a fixed positive integer $\mu$. Put $K=\mu-1$ and $\lambda=\binom m2/q$. If
$$
\lambda=2\log q+K\log(2\log q)-\log(K!)+c+o(1),
$$
then $Z$ converges in distribution to a Poisson variable of mean $e^{-c}$. In particular the probability of saturation for $\mu=1$ tends to $\exp(-e^{-c})$. Under sampling in random order this also gives the distribution function for the first saturation time in the displayed scale, by monotonicity.

Fix $r$ distinct proposed external centres. After $t$ draws with all coverages still zero, each has $t$ occupied rays. The only possible duplicate rays for two centres are their joining lines. The union size is $rt(q+1)+O_r(q+t^2)$ by counting pairwise intersections. Avoiding the centres and accounting for the points already drawn, the next conditional survival probability is
$$
1-rt/q+O_r(1/q+t^2/q^2).
$$
The bound is uniform in the history. Multiplication gives $\exp(-r\lambda+O_r(m/q+m^3/q^2))$, proving the assertion for $K=0$ on multiplying by $(v)_r$ and using factorial moments. For a sampled centre allowed to take a spare colour, the expected number of extra successes at this threshold is bounded by $m\exp(-\binom{m-1}2/q+o(1))=o(1)$.

For general $K$, as long as the counts are at most $K$, the occupied rays and the rays containing exactly one selected point at each centre both number $t-O_K(1)$. Put $\epsilon_t=1/q+t^2/q^2$. A draw hitting a centre kills the path. By the same union estimate, a surviving step with no increment has probability $1-rt/q+O_{r,K}(\epsilon_t)$. A single increment at one specified centre and no others has probability $t/q+O_{r,K}(\epsilon_t)$ before imposing the upper cutoff on its new count. All remaining nonzero increment types together have probability $O_{r,K}(\epsilon_t)$.

There are at most $rK$ positive steps on any surviving path. Fix their times and types. Uniform upper and lower transition bounds can be multiplied by conditioning successively, truncating a negative lower bound at zero. The product for zero steps is uniformly $\exp(-r\lambda+o(1))$, since deleting finitely many factors costs $1+o(1)$. For each specified single increment the sum of step weights is $\lambda+o(1)$, while the sum for multiple increments is $o(1)$. Choosing $K$ single increments per centre with distinct times therefore gives a total weight $(1+o(1))\lambda^{rK}/(K!)^r$. Repeated times have negligible weight since the largest weight tends to zero. Every other admissible path type has fewer single increments and contributes lower order. The joint probability is consequently
$$
(1+o(1))e^{-r\lambda}(\lambda^K/K!)^r.
$$
Multiplication by $(v)_r$ gives the limiting factorial moments $e^{-rc}$, which determine this Poisson law.

## Relative error for rare collisions

Take $m=O(\sqrt{Q\log Q})$ independent draws with replacement. For a fixed list of $r$ maps let $I_{ij}$ mean that draws $i,j$ agree under at least one map and put $w=\Pr(I_{ij})$. Suppose that conditional on any fixed value of either endpoint the collision probability is at most $C_r/Q$. Then
$$
\Pr(\text{no collision})=
\exp\left(-\binom m2 w+O_r(m^3/Q^2)\right).
$$

Events with disjoint index sets are independent as families. Two edges sharing an endpoint have joint probability at most $C_r^2/Q^2$ by conditioning on that endpoint. For an edge $I$ split any set of other edges to be avoided into nonneighbours $A$ and at most $2m$ neighbours $B$. Write $\bar A$ for avoidance of all of $A$. Inductively all such conditional probabilities of a single event are at most $2w$. Indeed if $B$ is empty the answer is $w$. Otherwise $\Pr(\bar B\mid\bar A)\ge(1-2w)^{2m}\ge1/2$ by exposing the constraints in $B$ in turn, each with fewer preceding conditions. This proves the upper bound $w(1-2w)^{-2m}$. For a lower bound subtract from $w$ the sum over $J\in B$ of $\Pr(I\cap J\mid\bar A)$. Removing from $A$ the at most $2m$ neighbours of $J$ leaves a family jointly independent of $I\cap J$. Restoring them increases the bound by at most $(1-2w)^{-2m}$. Thus every conditional collision probability is $w+O_r(m/Q^2)$. Multiply the avoidance probabilities and expand the logarithm.

In the applications the population has size of order $Q^2$. No collision forces distinct draws. Division by the probability of distinctness, $1-O(m^2/Q^2)$, gives the result for sampling without replacement with relative error $1+o(1)$. Excluding finitely many prescribed centres first likewise costs a factor $1+o(1)$ when avoidance is required for success.

## Exponential designs on the same sample

For $n=p-1$ write each position as $(x,y)\in\mathbb F_p^\times\times\mathbb F_p$ with $x=g^j$. The allowed affine maps of the cyclic construction, up to relabelling, give $f_{a,d}(x,y)=y-ax^d$, where $a\ne0$ and $d$ is a unit modulo $n$. Indeed affine changes of $j$ give an exponent unit and a factor, and affine changes of $y$ allow any nonzero rescaling. There are $T=n\varphi(n)$ parameters. If $\lambda=\binom m2/p$ and $\lambda-\log T\to c$, the number of successful parameters converges to $\operatorname{Poisson}(e^{-c})$. With one fixed exponent the same holds for $T=n$, giving a threshold of first order $\sqrt{2p\log p}$.

For two parameters let $H$ be the probability over independent uniform $x,x'$ that
$$
a(x^d-x'^d)=b(x^e-x'^e).
$$
The simultaneous collision probability is $H/p$. If $d=e$ and $a\ne b$ then $H=1/n$. Otherwise for $d\ne e$ condition on $t=x'/x$. For $t\ne1$, the equation $x^{d-e}=(b/a)(1-t^e)/(1-t^d)$ has at most $\gcd(d-e,n)$ solutions. Thus $H\le1/n+\gcd(d-e,n)/n\le1/2+1/n$. For fixed $(a,d)$ and $e$, summing $H$ over $b$ gives at most two since $t\ne1$ fixes $b$.

Join distinct parameters when $H>u=(\log p)^{-2}$. In this case the additive order of $d-e$ modulo $n$ is at most $2/u$ for large $p$. There are $O(u^{-2})$ such exponents by summing the numbers of elements of each possible order, and $O(u^{-1})$ coefficients per exponent. The maximum degree is $O(\log^6 p)$.

For fixed $r$ there are $(1+o(1))T^r$ ordered distinct tuples without an edge. The first two inclusion-exclusion bounds give $pw=r+O_r(u)$. The rare-collision estimate applies because for fixed $x'$ each constraint fixes $y'$. These tuples contribute $e^{-rc}+o(1)$ to the factorial moment. A tuple with $l<r$ components can be counted using a spanning forest in $O_r(T^l(\log p)^{6(r-l)})$ ways. Choose one vertex per component and one additional vertex from a nonsingleton component. The selected same-component pair has $H\le1/2+1/n$. All others have $H\le u$. Thus $pw\ge l+1/2-O_r(u+1/n)$, so survival costs at most $T^{-l-1/2+o(1)}$. This makes the exceptional contribution negligible. For one exponent there are no edges for large $p$. The factorial moments prove both statements.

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

## Small incidence counts

At $q=3,m=4$ the 715 four-subsets give respectively 234, 468 and 13 samples with zero, two and nine free external centres. With multiplicity two these same frequencies correspond to six, eight and nine undercovered centres. At $p=5,m=4$ the numbers of samples with $0,1,2,3,4,8$ successful exponential parameters are $360,960,2200,520,780,25$. The computations test finite identities. The limits use the preceding uniform estimates.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [Daniele Bartoli, Alexander A. Davydov, Massimo Giulietti, Stefano Marcugini, Fernanda Pambianco. On upper bounds on the smallest size of a saturating set in a projective plane](https://arxiv.org/abs/1505.01426)
3. [Zoltán Lóránt Nagy. Saturating sets in projective planes and hypergraph covers](https://doi.org/10.1016/j.disc.2018.01.011)
