# Counting translated trace lines without double counting

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-003 · First edition

## Abstract

Counting negative translates, the scalar point in characteristic three and disjoint triples in larger characteristics improves the trace-line bound. Two further comparisons use different blocking hypotheses.

## Setting and related work

The cyclic setting is due to Roldán-Pensado, Raggi and Garibay. Blokhuis and Bruen give the basic bounds. Cohen and Prešern discuss the trace theorem. The published results of Sziklai, Polverino and Storme, and De Beule and Van de Voorde are separated from the additional preprint hypothesis.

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

## A combined discount

Assume $q\ne4$. Let $P$ contain all nonnegative powers of $p$ up to $2m$, together with zero only if $p=3$. Count ordinary integer indices and set $r_t=|(t+P)\cap[0,m-1]|$. With $f(r)=\max(0,\binom r2-1)$,
$$
L\le\binom m2-\sum_{t=-m}^{m-1}f(r_t)
-2\mathbf1_{p\ge5}\sum_{j\ge0}(m-3p^j)_+.
$$

The trace-zero line includes $[1]$ in characteristic three. Its $2m$ translates here are distinct because $2m<v$. Each gives the indicated discount for the pairs it contains. For $p\ge5$ the cubic relation gives collinear triples $i,i+p^j,i+3p^j$. Each positive gap $p^j,2p^j,3p^j$ fixes both the scale and the type of pair, and the endpoints fix the translate. A pair charged to a trace orbit has gap $p^a(p^b-1)$ with $b\ge1$. Its part coprime to $p$ is at least four. Thus the two charges have disjoint pairs. Even on the same line, disjoint groups of $u_i$ pairs save at least $\sum_i(u_i-1)$. In characteristic two the triples already arise by translating three consecutive powers of two.

For fixed $p$, the translates $t<-1$ add $\Theta_p(m)$ to $H_p(m)$ in the discount. Group them by the first power $p^j$ entering the interval. There are $O(p^j)$ shifts in the group and each contributes $O_p((1+\log(1+m/p^j))^2)$. Summing by geometric scales up to $2m$ gives the upper estimate. For the lower estimate take the largest $p^j\le m/(2p^2)$ and $p^{j-1}<-t\le p^j$. Three consecutive powers then enter for each of $\Omega_p(m)$ shifts. In characteristic three the zero exponent adds $m\log_3 m+O(m)$ through nonnegative translates, by summing the previous sizes whenever these are at least two. For $p\ge5$ the separate triple sum saves $2m\log_p m+O_p(m)$.

Let $m_0$ be the largest length guaranteed by the trace-orbit bound with threshold $B(q)$. An additional position increases its secant estimate by $m+O_p(\log^2 m)$. Inserting the preceding extra savings therefore gives at least $m_0+\log_3m_0-O(1)$ positions for $p=3$, and $m_0+2\log_pm_0-O_p(1)$ for $p\ge5$. Rounding costs at most one increment. The following are sufficient lengths.

| Order | Orbit | Combined | Upper bound on secants | Threshold |
|---:|---:|---:|---:|---:|
| 4096 | 107 | 108 | 4146 | 4161 |
| 65536 | 390 | 391 | 65756 | 65793 |
| 729 | 42 | 46 | 753 | 757 |
| 59049 | 354 | 359 | 58987 | 59293 |
| 531441 | 1046 | 1052 | 531229 | 532171 |
| 15625 | 180 | 185 | 15583 | 15751 |
| 390625 | 890 | 897 | 390399 | 391251 |
| 117649 | 488 | 494 | 117789 | 117993 |

A direct construction of the cubic field and enumeration of its translated trace lines gives 160 checks over all primes from 2 to 31 and all $2\le m\le p+1$.

## Secants and subplanes

If the secants cover the plane, their dual blocking set contains no line when $m\le q+1$, by counting pairs on the lines of a pencil. Suppose $q=s^2$ and the dual set contains a Baer subplane. Each ambient point is on at most $s+1$ of the corresponding $q+s+1$ lines, since a line meets the dual subplane in one or $s+1$ points. Every such secant must contain two points of $W$. Hence
$$
m(s+1)\ge2(q+s+1).
$$
This is impossible for $m\le2\sqrt q$. The argument applies to any $m$ points, including prescribed consecutive powers of a Singer generator.

## The published exponent intervals

Suppose $q=p^h>64$, $h\ge4$, and either $p\ge7$ or $3\nmid h$. Let $r$ be the least divisor of $h$ that is at least four and put
$$
\beta=q+1+\frac{q}{q^{1/r}+2}.
$$
If $m\le2\sqrt q$ and $L<\beta$, there is a separating centre.

Indeed a cover would give a minimal blocking subset $B$ of the dual secants. It contains no line or Baer subplane, and $|B|<3(q+1)/2$. Use the size intervals of Sziklai, Corollary 5.1. Their index $e$ divides $h$. In the nontrivial case $e<h$, and for $s=p^e$ the interval gives in particular $|B|\ge q+1+q/(s+2)$. When $e=h/2$ the upper endpoint is $q+\sqrt q+1$, so Bruen's equality case forces a Baer subplane.

For $e=h/3$, the assumptions give $p\ge7$. The intersection congruence of the same corollary applies since $s\ne4$. The cubic extension classification of Polverino and Storme leaves, after the subplane case, a projection of a subgeometry of vector rank four over $\mathbb F_s$. Here is why this gives too many collinear points. The four generating vectors in $\mathbb F_{s^3}^3$ span the ambient space over $\mathbb F_{s^3}$. In a nonzero relation over that field the four coefficients lie in a space of dimension three over $\mathbb F_s$. An $\mathbb F_s$-hyperplane in the coordinate space of dimension four therefore contains the relation vector after scalar extension. Its image spans an ambient line and has rank three over $\mathbb F_s$. In this rank-three image at most one point has weight at least two, because distinct points have disjoint vector fibres away from zero. Its weight is at most two. Counting one-dimensional subspaces gives at least $s^2+1$ points on the line. This exceeds $2\sqrt q-1$, whereas no dual line meets more than $m-1$ secants in the dual point set. The same exclusion at $h=3$, $p\ge7$ rules out every proper exponent for a nontrivial small minimal blocking set. In that case $L<3(q+1)/2$ and $m\le2\sqrt q$ suffice.

Every remaining $e$ has $e\le h/r$. The lower endpoint bound is then at least $\beta$, a contradiction. Taking $L\le\binom m2$ yields
$$
M_S(q)\ge\sqrt{2q}+(1/\sqrt2-o(1))q^{1/4}.
$$
For fixed $p\ge7$ and prime $h>3$ tending to infinity, $r=h$ and the lower limit of $M_S(q)/\sqrt q$ is at least $\sqrt{2+2/(p+2)}$. These arguments use no classification of cubic extensions in characteristics two, three or five.

## A conditional strengthening

The next statement assumes the size and representation theorems in Sziklai's preprint on the linearity conjecture, Part I, Theorems 1.1 and 1.2, and Part II, Theorem 1.1. We state the inputs explicitly. For a nontrivial small minimal blocking set of exact intersection exponent $e$, set $s=p^e$, $q=s^n$. Its size $b$ is at least $q+q/s+1$, with $b=3q/2+1$ for $s=2$. When $s\ge5$ it has the form $L(U)$, the projective points represented by nonzero vectors of a subspace $U$ of dimension $n+1$ over $\mathbb F_s$.

Under these assumptions a separating centre exists whenever $m<1.904\sqrt q$ and $L$ is strictly below the threshold in the table. The final column follows by taking $m$ to be the floor of the stated constant times $\sqrt q$.

| Orders | Threshold | Lower bound for the limit inferior of the normalized maximum |
|---|---:|---:|
| $p\ge5$, or $p=2$ and odd $h$ | $3q/2$ | $\sqrt3$ |
| $p=3$ | $4q/3$ | $\sqrt{8/3}$ |
| $p=2$ and even $h$ | $5q/4$ | $\sqrt{5/2}$ |

A cover again gives a minimal blocking set $B$ with no line. The size bound rules out $s=2,3,4$ in the respective cases. For $s\ge5$ count the $R=(sq-1)/(s-1)$ one-dimensional $\mathbb F_s$-subspaces of $U$. At a point of weight one exactly one such subspace occurs. At any other point there are at least $s+1$. The set $O_1$ of points of weight one thus satisfies
$$
|O_1|\ge(1+1/s)b-R/s.
$$
On an ambient line through such a point let $d$ be the dimension over $\mathbb F_s$ of its vector intersection with $U$. Then $1\le d\le n$ by nontriviality. For $d\ge2$, Theorem 3.7 of De Beule and Van de Voorde gives at least $s^{d-1}+1$ points of $B$ on the line. If $d\ge\lfloor n/2\rfloor+2$ this exceeds $m-1$, which is impossible. Hence the number of weight-one points on any line is at most
$$
\frac{s^{\lfloor n/2\rfloor+1}-1}{s-1}\le\frac{s\sqrt q}{s-1}.
$$
Every point of $O_1$ is dual to a secant and lies on at least two of the $m$ lines dual to $W$. Therefore
$$
\frac{ms\sqrt q}{s-1}\ge2|O_1|,\qquad
m\ge2(1-s^{-2}-s^{-3})\sqrt q\ge1.904\sqrt q.
$$
This contradicts the assumed length. Only lines through a weight-one point needed the linear-set size theorem.

## Combining the two estimates

The next table uses only orders satisfying the hypotheses of the published exponent-interval estimate. In each pair the first number uses the trace orbit alone and the second uses the combined discount. The last column additionally assumes the stated preprint theorems.

| Order | Published threshold | Conditional threshold |
|---:|---:|---:|
| 390625 | 906 to 913 | 1089 to 1096 |
| 117649 | 514 to 520 | 597 to 603 |
| 59049 | 369 to 374 | 407 to 413 |
| 65536 | 399 to 400 | 432 to 434 |

The bounds in the first table are independent of this extra assumption.

## Scope of the result

The savings come from specified configurations. Further collinearities may improve the bound, and there is no matching upper estimate here for the optimal window.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [Aart Blokhuis. On the size of a blocking set in PG(2,p)](https://doi.org/10.1007/BF01305953)
3. [A. A. Bruen. Blocking Sets in Finite Projective Planes](https://doi.org/10.1137/0121041)
4. [Stephen D. Cohen and Mateja Prešern. Primitive finite field elements with prescribed trace](https://researchportal.hw.ac.uk/en/publications/primitive-finite-field-elements-with-prescribed-trace/)
5. [Péter Sziklai. On small blocking sets and their linearity](https://doi.org/10.1016/j.jcta.2008.01.006)
6. [O. Polverino and L. Storme. Small minimal blocking sets in PG(2, q cubed)](https://biblio.ugent.be/publication/161790)
7. [Péter Sziklai. The linearity conjecture](https://arxiv.org/abs/2610.30503v1)
8. [J. De Beule and G. Van de Voorde. The minimum size of a linear set](https://doi.org/10.1016/j.jcta.2018.12.008)
