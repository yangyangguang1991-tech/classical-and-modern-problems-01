# A density-one gain for Ruzsa windows

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-005 · First edition

## Abstract

The sufficient length improves by exactly two for primes of relative density one. An integer enumeration gives the distribution of improvements through one million.

## Setting and related work

The elementary window bound is from Roldán-Pensado, Raggi and Garibay. Pappalardi gives the unconditional estimate for the order of a rank-one subgroup.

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

## Strict rounding and a finite count

The two real endpoints in the active range $m>3d$ are
$$
x_0=(1+\sqrt{8p-7})/2,\qquad
x_1=(5+\sqrt{8p+17-48d})/2.
$$
Both inequalities are strict, so the last admissible integers are the ceilings minus one, provided the improved endpoint lies in the active range and the length cap does not bind. The difference $x_0+2-x_1$ is positive and $O(d/\sqrt p)$ there. On the density-one set above it is eventually smaller than $(\log p)^{-2}$. In $[X,2X]$ at most $O(X/\log^2 X+\sqrt X)$ integers have $x_0$ within $(\log X)^{-2}$ of an integer, by squaring the endpoints of each of $O(\sqrt X)$ intervals. Away from these exceptions the two strict integer cutoffs differ by exactly two. Equivalently, a gain of three is impossible in the criterion since at $m=b+3$ the improved left side exceeds $\binom b2$ by at least $b+3$ when active, whereas $\delta\le b$.

For the 78,496 primes from 5 through $10^6$, the improvements of zero, one and two have respective frequencies 544, 3,110 and 74,842. These counts compare two sufficient conditions. They do not enumerate the true maxima.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [Francesco Pappalardi. On the Order of Finitely Generated Subgroups of Q* (mod p) and Divisors of p−1](https://doi.org/10.1006/jnth.1996.0044)
