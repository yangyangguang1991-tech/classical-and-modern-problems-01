# Frobenius orbits and collinear triples

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-002 · First edition

## Abstract

An orbit of a trace-zero generator gives a squared logarithmic correction to the projective bound. In the exponential family a repeated slope saves two positions for almost all primes.

## Setting and related work

The two cyclic constructions and the window question follow Roldán-Pensado, Raggi and Garibay. Golomb discusses the exponential array construction. The estimates use Blokhuis, Bruen, the prescribed-trace result and Pappalardi’s order theorem.

## The cyclic construction

Let $q=p^h$ be a prime power, $v=q^2+q+1$ and $K=\mathbb F_{q^3}$. Use the one-dimensional $\mathbb F_q$-subspaces $[x]$ of $K$ as the points of the projective plane. A generator $[\alpha]$ of $K^\times/\mathbb F_q^\times$ orders the points cyclically by $P_i=[\alpha^i]$. This group acts regularly on lines as well. Indeed a nonscalar stabilizing a two-dimensional subspace would have degree at most two over the ground field, impossible in a cubic extension.

Fix a centre $O$ and give $P_i\ne O$ the colour of the line $OP_i$. Give $O$ any one of these $q+1$ colours. Write $M_S(q)$ for the greatest length of a run of distinct colours with arbitrary unit step modulo $v$, starting index and choice of the centre colour. The choice of centre itself is immaterial by translation. Varying the unit step is equivalent to varying the generator.

The indices on any one line form a cyclic Sidon set. Each nonzero ordered difference occurs once since a line and a nonidentity translate meet in exactly one point. This implies uniqueness of unordered sums, including doubles, and passes to subsets and affine images with unit multiplier.

Write $\mathrm{SR}(k)$ for the first positive length of an interval that cannot be partitioned into $k$ Sidon classes, allowing empty classes. Start a period with a rainbow run of length $m$ and append that run after the period. An equality of two sums in one colour first gives the same unordered residue pair. Only one residue of that colour can have two lifts. Equality then fixes the number of upper lifts and the unordered pair itself. Consequently
$$
\mathrm{SR}(q+1)\ge v+m+1.
$$

For $2\le m\le q+1$, take a window $W$ of $m$ points before translation. A centre outside every line joining two of its points separates all of them. Translating that centre to $O$ gives a run avoiding $O$, whatever its colour. Conversely every translated run avoiding $O$ arises this way.

## A bound with multiplicity of starts

Put
$$
B(q)=\begin{cases}3(q+1)/2& q\text{ an odd prime},\\
q+\sqrt q+1&\text{otherwise}.\end{cases}
$$
Let $L$ count distinct secants of $W$. If they cover the plane, their dual points meet every line, so form a blocking set. At most $m-1$ secants pass through any point of $W$. At any other point the count is at most $\lfloor m/2\rfloor$, since each such line consumes two different points. Thus no full pencil occurs. The dual blocking set contains no line. The theorems of Blokhuis for prime order and Bruen in general imply $L\ge B(q)$.

In particular $L<B(q)$ suffices for a separating centre, even for a prescribed unit step. Taking $L\le\binom m2$ gives $M_S(q)\ge\sqrt{3q}-O(1)$ at odd primes. More precisely let $d=\min(\lceil B(q)\rceil-L,q-m+2)$. If $d\ge1$, at least $2d-1$ starting indices work. Otherwise pair up the at most $2d-2$ uncovered points, adding their joining lines and one line for a possible singleton. These at most $d-1$ extra lines complete a cover with fewer than $B(q)$ lines. Every point is still on at most $m+d-2\le q$ lines. This contradicts the same blocking bound. Distinct uncovered points give distinct translations and hence distinct starts.

## Trace-zero generators

For $q\ne4$ the prescribed-trace theorem of Cohen, as discussed by Cohen and Prešern, gives a primitive element $\alpha$ of $K$ with zero trace to $\mathbb F_q$. Its cubic relation is $\alpha^3=A\alpha+B$ with both coefficients nonzero. Indeed $B=0$ contradicts irreducibility and $A=0$ would give projective order at most three. The basic secant bound needs no trace assumption and still applies at $q=4$.

## Counting a trace orbit

The projective trace-zero line $D$ contains $[\alpha^{p^j}]$ for every $j\ge0$ by compatibility of trace with Frobenius. On $\alpha^i D$ for $-1\le i\le m-2$ count just the indices $i+p^j\le m-1$ with $j\ge0$. These are nonnegative and number $1+\lfloor\log_p(m-1-i)\rfloor$. Distinct translates here give distinct lines and cannot share a pair. Set $f(r)=\max(0,\binom r2-1)$. Then
$$
H_p(m)=\sum_{k=1}^{m} f(1+\lfloor\log_p k\rfloor),\qquad
L\le\binom m2-H_p(m).
$$
In fixed characteristic, integral comparison for $\sum_{k\le m}\log^2 k$ and the rounding error give $H_p(m)=\tfrac12 m(\log_p m)^2+O_p(m\log m)$. Put $u=\sqrt{2q}$. Substituting $m=\lfloor u+\tfrac12(\log_p u)^2-C_p\log u\rfloor$ cancels the terms of order $u\log^2 u$. For $C_p$ sufficiently large the remaining linear logarithmic term makes the upper bound strictly below $B(q)$. Hence
$$
M_S(q)\ge u+\tfrac12(\log_p u)^2-O_p(\log q).
$$

For $q=64,4096,65536$ one can take $m=17,107,390$. The respective discounts are $66,1520,10101$, leaving at most $70,4151,65754$ secants against thresholds $73,4161,65793$. Adding savings from different constructions requires disjointness of the charged pairs.

## The exponential colouring

For an odd prime $p$ identify a period of length $p(p-1)$ with $\mathbb Z/(p-1)\times\mathbb F_p$ by the Chinese remainder theorem. Colour $(j,y)$ by $y-g^j$ for a primitive root $g$. Each class is cyclic Sidon. For a nonzero first difference $d$, the second difference $g^j(g^d-1)$ fixes $j$. A first difference of zero within one class only gives identical points.

An affine run starts at $(j_0,y_0)$ with step $(b,c)$, where $b$ is a unit modulo $p-1$ and $c\ne0$. Translation and rescaling of the colours reduce the run to
$$
i\longmapsto ai-h^i,\qquad h=g^b,\quad a=c/g^{j_0}.
$$
All primitive $h$ and nonzero $a$ occur. Denote the largest injective prefix length, optimized over these parameters, by $M_R(p)$. Repeating a rainbow prefix of length $m$ after one period gives $\mathrm{SR}(p)\ge p(p-1)+m+1$. Indeed an equality of sums fixes the unordered residues in a colour, and at most one residue there repeats. The sum fixes the number of upper lifts. Here $\mathrm{SR}(p)$ is the least interval length not partitionable into $p$ Sidon sets. For $0\le i<j<m\le p$ a collision occurs precisely at slope $(h^j-h^i)/(j-i)$.

## A family of repeated slopes

Let $p>3$ and $d=(p-1)/\operatorname{ord}_p(-2)$. A primitive root $h$ can be chosen with $h^d=-2$. Write $-2=g^{dt}$ with $t$ coprime to $(p-1)/d$. Alter $t$ by a multiple of $(p-1)/d$ so that it is nonzero modulo every prime dividing $d$ but not $(p-1)/d$, using the Chinese remainder theorem. Then take $h=g^t$.

For $m\le p-1$ the ordinates at $i,i+d,i+3d$ are $h^i$ times $1,-2,-8$. These points have common slope $-3h^i/d$. The three gaps are distinct and a pair with one of these gaps determines the translate. Hence a sufficient condition for $M_R(p)\ge m$ is
$$
\binom m2-2(m-3d)_+<p-1.
$$
At $p=67$ take $(d,h,a,m)=(2,20,2,13)$, and at $p=101$ take $(1,99,1,16)$. The elementary guarantee from the binomial term alone is 11 and 14 respectively.

## The random extremum

Retain the points of $[M]$ independently with a fixed probability $0<p\le1$, obtaining $R_p$. Set $q=1-p$ and
$$
 B(p)=\max_{r\ge1}\frac{1-q^r}{\sqrt r},
$$
where $r$ ranges over integers. The maximum is attained because the first term is positive and the terms tend to zero. For any fixed $\epsilon>0$ and all sufficiently large $M$,
$$
 \Pr\big\{|s(R_p)/D-B(p)|>\epsilon\big\}\le \exp(-cD)
$$
for some $c=c(p,\epsilon)>0$. The conclusion also holds for a uniform sample of $\lfloor pM\rfloor$ points.

For $0<\epsilon<1$ use the block lemma with $\delta=\epsilon^2/100$. In each fixed family the number $Y$ of blocks hit is a sum of at most $(1+\delta)D$ independent indicators and
$$
 \mathbb EY=\sum_i(1-q^{|V_i|})\le B(p)(1+\delta)D.
$$
The probability of exceeding this mean by $\epsilon D/2$ is at most $\exp(-\epsilon^2D/(2(1+\delta)))$ by Hoeffding's inequality, with the empty family immediate. The union bound over all families is still exponentially small. Every Sidon subset of the sample has size at most $Y+\delta D$ for its family. This proves the upper estimate since $B(p)\le1$. For the lower estimate use the complementary construction for a maximizing $r$. The number of blocks hit has distribution $\operatorname{Bin}(l-1,1-q^r)$, with mean $(B(p)+o(1))D$. Use one point per hit block and apply the lower tail bound. For $0<p<1$, Stirling's formula gives probability $\Theta_p(M^{-1/2})$ for the specified sample size. Conditioning preserves exponential decay. The case $p=1$ is deterministic.

### The universal extraction problem

For fixed $p$ take $M=\lceil N/p\rceil$, so $\lfloor pM\rfloor=N$. The fixed-size estimate gives $\limsup_N\ell(N)/\sqrt N\le B(p)/\sqrt p$. With $a=-\log(1-p)$,
$$
 \frac{B(p)}{\sqrt p}
 =\sqrt{a/p}\max_{r\ge1}\frac{1-e^{-ar}}{\sqrt{ar}}
 \longrightarrow c_0:=\max_{x>0}\frac{1-e^{-x}}{\sqrt x}
 =0.6381726863\ldots
$$
as $p\downarrow0$. Indeed $a/p\to1$ and the grid approximates every fixed positive $x$. This order of limits requires no uniformity in $p$. The positive maximizer $x_*=1.2564312086\ldots$ is the unique positive root of $e^x=1+2x$ by differentiation and strict convexity. Consequently
$$
 \limsup_N\ell(N)/\sqrt N\le c_0,\quad
 c_0^{-1}=1.5669739890\ldots,\quad c_0^{-2}=2.4554074822\ldots .
$$
For a direct certificate bisect $[1,2]$ using the exponential series through degree 39 with positive remainder bounded by $x^{40}/(40!(1-x/41))$, then use $c_0=2\sqrt{x_*}/(1+2x_*)$.

There exist $N$-point examples needing at least $(c_0^{-1}-o(1))\sqrt N$ Sidon sets for a cover. For fixed $0<\lambda<c_0^{-2}$ take $I=\lfloor\lambda J\rfloor$ and $N=IJ$. For all sufficiently large $J$ such examples have no $J$-point Sidon subset. Hence any eventual threshold for universal partitions into $I$ classes of length $J$ has lower limit after division by $J$ at least $c_0^{-2}$. This is a necessary condition for arbitrary sets. It does not give the same lower bound for intervals.

## Scope of the result

The orbit count gives an additive improvement in the projective construction. Neither it nor the repeated-slope test gives a matching upper bound for the best length.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [Aart Blokhuis. On the size of a blocking set in PG(2,p)](https://doi.org/10.1007/BF01305953)
3. [A. A. Bruen. Blocking Sets in Finite Projective Planes](https://doi.org/10.1137/0121041)
4. [Stephen D. Cohen and Mateja Prešern. Primitive finite field elements with prescribed trace](https://researchportal.hw.ac.uk/en/publications/primitive-finite-field-elements-with-prescribed-trace/)
5. [Solomon W. Golomb. Algebraic constructions for Costas arrays](https://doi.org/10.1016/0097-3165(84)90015-3)
6. [Francesco Pappalardi. On the Order of Finitely Generated Subgroups of Q* (mod p) and Divisors of p−1](https://doi.org/10.1006/jnth.1996.0044)
