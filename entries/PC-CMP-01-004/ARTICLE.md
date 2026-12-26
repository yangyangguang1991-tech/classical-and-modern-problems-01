# Weight-one points in dual blocking sets

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-004 · First edition

## Abstract

Exponent intervals rule out several kinds of dual covers. Under additional size and linearity hypotheses, weight-one incidence counts yield leading constants depending on the characteristic.

## Setting and related work

The setting follows Roldán-Pensado, Raggi and Garibay. The published argument uses Bruen, Sziklai, and Polverino and Storme. De Beule and Van de Voorde give the rank bound used together with the separately stated hypothesis from Sziklai’s preprint.

## The cyclic construction

Let $q=p^h$ be a prime power, $v=q^2+q+1$ and $K=\mathbb F_{q^3}$. Use the one-dimensional $\mathbb F_q$-subspaces $[x]$ of $K$ as the points of the projective plane. A generator $[\alpha]$ of $K^\times/\mathbb F_q^\times$ orders the points cyclically by $P_i=[\alpha^i]$. This group acts regularly on lines as well. Indeed a nonscalar stabilizing a two-dimensional subspace would have degree at most two over the ground field, impossible in a cubic extension.

Fix a centre $O$ and give $P_i\ne O$ the colour of the line $OP_i$. Give $O$ any one of these $q+1$ colours. Write $M_S(q)$ for the greatest length of a run of distinct colours with arbitrary unit step modulo $v$, starting index and choice of the centre colour. The choice of centre itself is immaterial by translation. Varying the unit step is equivalent to varying the generator.

The indices on any one line form a cyclic Sidon set. Each nonzero ordered difference occurs once since a line and a nonidentity translate meet in exactly one point. This implies uniqueness of unordered sums, including doubles, and passes to subsets and affine images with unit multiplier.

Write $\mathrm{SR}(k)$ for the first positive length of an interval that cannot be partitioned into $k$ Sidon classes, allowing empty classes. Start a period with a rainbow run of length $m$ and append that run after the period. An equality of two sums in one colour first gives the same unordered residue pair. Only one residue of that colour can have two lifts. Equality then fixes the number of upper lifts and the unordered pair itself. Consequently
$$
\mathrm{SR}(q+1)\ge v+m+1.
$$

For $2\le m\le q+1$, take a window $W$ of $m$ points before translation. A centre outside every line joining two of its points separates all of them. Translating that centre to $O$ gives a run avoiding $O$, whatever its colour. Conversely every translated run avoiding $O$ arises this way.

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

## A finite incidence model

In $K=\mathbb F_5[z]/(z^3+z+1)$ take
$$
U=\{(x,\operatorname{Tr}_{K/\mathbb F_5}(x),t):x\in K,\ t\in\mathbb F_5\}.
$$
A basis consists of $(1,3,0),(z,0,0),(z^2,3,0),(0,0,1)$. Of the 151 image points, 150 have weight one and one has weight two. Among all 15,751 lines, 15,120 meet the image once, 625 meet it six times and six meet it 26 times. Lines meeting it at most 19 times have at most six weight-one points. The program constructs the example from both the trace description and the four vectors. This example does not establish the classification assumption.

## Scope of the result

The stronger weight-one estimate uses the stated linearity hypothesis. The unconditional conclusion is confined to the ranges where the cited blocking-set results apply.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [A. A. Bruen. Blocking Sets in Finite Projective Planes](https://doi.org/10.1137/0121041)
3. [Péter Sziklai. On small blocking sets and their linearity](https://doi.org/10.1016/j.jcta.2008.01.006)
4. [O. Polverino and L. Storme. Small minimal blocking sets in PG(2, q cubed)](https://biblio.ugent.be/publication/161790)
5. [Péter Sziklai. The linearity conjecture](https://arxiv.org/abs/2610.30503v1)
6. [J. De Beule and G. Van de Voorde. The minimum size of a linear set](https://doi.org/10.1016/j.jcta.2018.12.008)
