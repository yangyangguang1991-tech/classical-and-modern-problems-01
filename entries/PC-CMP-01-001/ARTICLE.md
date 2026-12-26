# Secants and rainbow intervals in a Singer cycle

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-001 · First edition

## Abstract

The dual blocking bound gives a count of starting indices for a prescribed step. Trace-zero generators improve the guaranteed length by a logarithmic term at fixed characteristic.

## Setting and related work

Roldán-Pensado, Raggi and Garibay pose the rainbow interval problem. Davydov, Marcugini and Pambianco use dual blocking sets in the theory of saturating sets. The geometric estimates use Blokhuis, Bruen and the trace theorem discussed by Cohen and Prešern.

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

## Disjoint triples at several scales

Let $R$ be the smallest power of $p$ greater than three. For each $r=R^j$, $j\ge0$, the Frobenius image of the cubic relation, multiplied by $\alpha^i$, makes the three indices $i,i+r,i+3r$ collinear. In $[0,m-1]$ this yields $(m-3r)_+$ triples, where $x_+=\max(x,0)$. Their pairs are all distinct. The positive integer gaps $r,2r,3r$ determine the scale and the two positions within the triple. The endpoints then determine its translate. Charging these three pairs to a single line saves at least two even if two triples lie on the same line. Hence
$$
L\le\binom m2-2\sum_{j\ge0}(m-3R^j)_+.
$$

For $q=101$ and $m=19$ the right side is $171-32=139$, whereas $B=153$. There are at least 27 starts for this generator.

For fixed $p$, let $m_0$ be the largest integer with $\binom{m_0}2<B(q)$. The sum is $m\log_R m+O_p(m)$ by the geometric series formula. Increasing $m_0$ by $\lfloor 2\log_R m_0-C_p\rfloor$ increases the binomial term by at most $2m_0\log_R m_0-C_p m_0+O_p(\log^2 m_0)$. Thus a sufficiently large fixed $C_p$ suffices for all large powers of $p$. This is an additive improvement. The growth rate of the true maximum remains open.

## Scope of the result

The argument gives a lower bound and a count of starts. It does not determine the asymptotic maximum length of a consecutive rainbow window.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [Aart Blokhuis. On the size of a blocking set in PG(2,p)](https://doi.org/10.1007/BF01305953)
3. [A. A. Bruen. Blocking Sets in Finite Projective Planes](https://doi.org/10.1137/0121041)
4. [A. A. Davydov, S. Marcugini and F. Pambianco. On saturating sets in projective spaces](https://doi.org/10.1016/S0097-3165(03)00052-9)
5. [Stephen D. Cohen and Mateja Prešern. Primitive finite field elements with prescribed trace](https://researchportal.hw.ac.uk/en/publications/primitive-finite-field-elements-with-prescribed-trace/)
