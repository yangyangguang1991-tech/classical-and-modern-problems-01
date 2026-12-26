# Incidence bounds and larger exact window calculations

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-011 · First edition

## Abstract

Incidence counting excludes subplane covers. Exhaustive calculations give nine exponential maxima through prime 131071 and six projective maxima through order 257.

## Setting and related work

Roldán-Pensado, Raggi and Garibay supply the cyclic setting. Davydov, Marcugini and Pambianco use the secant dual and derive the odd-extension geometric correction. Ball uses blocking classifications for complete arcs. Nagy studies saturating sets. The extra restriction here comes from consecutive powers in a Singer cycle.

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

## Secants and subplanes

If the secants cover the plane, their dual blocking set contains no line when $m\le q+1$, by counting pairs on the lines of a pencil. Suppose $q=s^2$ and the dual set contains a Baer subplane. Each ambient point is on at most $s+1$ of the corresponding $q+s+1$ lines, since a line meets the dual subplane in one or $s+1$ points. Every such secant must contain two points of $W$. Hence
$$
m(s+1)\ge2(q+s+1).
$$
This is impossible for $m\le2\sqrt q$. The argument applies to any $m$ points, including prescribed consecutive powers of a Singer generator.

## Two consequences of blocking-set theorems

For $q=p^2$ with $p$ an odd prime, Szőnyi's Theorem 5.7 implies that a blocking set of size less than $3(q+1)/2$ contains a line or a Baer subplane. Thus $m\le2\sqrt q$ and $m(m-1)<3(q+1)$ suffice for a separating centre. This gives $M_S(p^2)\ge\sqrt{3q}-O(1)$. At $q=9,25,49$ the subplane model gives respectively 13, 31 and 57 ambient points incident with $\sqrt q+1$ subplane lines. Every other point is on just one.

For general $q=p^h$ put $c_2=c_3=2^{-1/3}$ and $c_p=1$ otherwise. Apply Theorem 1.1, parts (1) and (2), of Blokhuis, Lovász, Storme and Szőnyi with multiplicity one. For odd $h$ require $1<(q-c_pq^{2/3})/2$, and for even $h$ require $1<q^{1/4}/2$. A blocking set of size less than $q+1+c_pq^{2/3}$ must then contain a line or, in square order, a Baer subplane. Again take $m\le2\sqrt q$. Solving the strict inequality for the number of pairs gives
$$
M_S(q)\ge\sqrt{2q}+(c_p/\sqrt2)q^{1/6}-O(1).
$$
For fixed characteristic the trace-orbit count further gives
$$
M_S(q)\ge u+(c_p/\sqrt2)q^{1/6}+\tfrac12(\log_p u)^2-O_p(\log q),\quad u=\sqrt{2q}.
$$
Indeed on substituting this expression in $\binom m2-H_p(m)$ the first correction contributes $c_pq^{2/3}$. The logarithmic square cancels the leading discount. The squared corrections and the effect of replacing $m$ by $u$ in that discount are $O_p(u\log q)$, absorbed by a sufficiently large negative multiple of $\log q$ in the length. The proof uses the large-$q$ range, so the exceptional field of order four does not enter.

## The exponential colouring

For an odd prime $p$ identify a period of length $p(p-1)$ with $\mathbb Z/(p-1)\times\mathbb F_p$ by the Chinese remainder theorem. Colour $(j,y)$ by $y-g^j$ for a primitive root $g$. Each class is cyclic Sidon. For a nonzero first difference $d$, the second difference $g^j(g^d-1)$ fixes $j$. A first difference of zero within one class only gives identical points.

An affine run starts at $(j_0,y_0)$ with step $(b,c)$, where $b$ is a unit modulo $p-1$ and $c\ne0$. Translation and rescaling of the colours reduce the run to
$$
i\longmapsto ai-h^i,\qquad h=g^b,\quad a=c/g^{j_0}.
$$
All primitive $h$ and nonzero $a$ occur. Denote the largest injective prefix length, optimized over these parameters, by $M_R(p)$. Repeating a rainbow prefix of length $m$ after one period gives $\mathrm{SR}(p)\ge p(p-1)+m+1$. Indeed an equality of sums fixes the unordered residues in a colour, and at most one residue there repeats. The sum fixes the number of upper lifts. Here $\mathrm{SR}(p)$ is the least interval length not partitionable into $p$ Sidon sets. For $0\le i<j<m\le p$ a collision occurs precisely at slope $(h^j-h^i)/(j-i)$.

## Exact exponential windows at larger primes

Use the equivalent convention $c_{h,a}(i)=i-ah^i$. Multiplication by a nonzero scalar takes this to the earlier formula with reciprocal slope. Each row gives a primitive root, a coefficient attaining length $m$, and the number of inverse pairs of primitive roots examined to exclude length $m+1$.

| Prime | Maximum | Root | Coefficient | Pairs |
|---:|---:|---:|---:|---:|
| 257 | 68 | 217 | 220 | 64 |
| 1009 | 128 | 701 | 834 | 144 |
| 4093 | 299 | 71 | 2257 | 600 |
| 12289 | 553 | 1606 | 4694 | 2048 |
| 16381 | 697 | 15398 | 7216 | 1728 |
| 32749 | 970 | 2527 | 5952 | 5456 |
| 65537 | 1457 | 39842 | 7937 | 16384 |
| 100003 | 1751 | 67708 | 81261 | 14280 |
| 131071 | 2116 | 55390 | 123600 | 16384 |

For each row the program tests primality, primitivity by prime factors of $n=p-1$, and all colours of the proposed run. To exclude $M=m+1$, fix any primitive $g$ and enumerate $h=g^e$ with $\gcd(e,n)=1$. At gap $1\le d<M$ collision forces $a=d/(h^i(h^d-1))$. Thus the forbidden exponents of $a$ form the inclusive cyclic interval
$$
[z-(M-1-d),z],\qquad z=e^{-1}\big(\log_g d-\log_g(h^d-1)\big)\pmod n.
$$
These tables require only enumeration of the successive powers in the given finite colouring. Sort intervals by their reduced left ends, including the wrapped prefixes at the start of the sweep. A gap in coverage would give an admissible coefficient. Every exponent is covered in each test. Since
$$
c_{h^{-1},-ah^{M-1}}(i)=M-1-c_{h,a}(M-1-i),
$$
one representative of each inverse pair suffices. All products before reduction are exact integers below $2^{53}$ and interval encodings are checked to fit unsigned 32-bit storage. For the last row this proves $M_R(131071)=2116$ and $\mathrm{SR}(131071)\ge17179478087$.

## Exact projective windows at larger primes

Take $\alpha^3=\alpha+b$ and let $D$ be the indices with zero coefficient of $\alpha^2$. Give nonzero index $e-d$ the colour $d$ for $d,e\in D$, using the unique difference representation. These colours are lines $D-d$ through the centre. The run is $t+iu$ for $0\le i<m$.

| Order | Constant | Maximum | Step | Start | Representatives |
|---:|---:|---:|---:|---:|---:|
| 67 | 13 | 39 | 386 | 2975 | 420 |
| 101 | 4 | 52 | 328 | 10032 | 1717 |
| 127 | 3 | 61 | 4405 | 9637 | 1806 |
| 193 | 4 | 78 | 8017 | 4810 | 3564 |
| 251 | 3 | 91 | 1045 | 51053 | 10290 |
| 257 | 1 | 97 | 2107 | 8370 | 10860 |

The code checks irreducibility of the cubic by root testing, projective order by the first scalar return, uniqueness of every nonzero difference and validity of each witness. The $q$-th power map fixes the centre and permutes its lines. Multiplying a step by $q$ relabels colours and changing its sign reverses the window. It therefore suffices to enumerate units modulo $v$ up to $\pm\langle q\rangle$. For each representative the scan takes $v+q$ symbols. When a colour repeats the left endpoint advances beyond the previous copy if necessary. Skip the centre and cap the length at $q+1$ so there is an unused colour for it. This maintains the longest admissible suffix, testing all starts and all feasible lengths. The maxima in these tables are exact within their respective constructions.

## Scope of the result

The finite maxima concern the fields and constructions in the tables. The incidence exclusions do not determine the maximum for arbitrary field size.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [Aart Blokhuis. On the size of a blocking set in PG(2,p)](https://doi.org/10.1007/BF01305953)
3. [A. A. Bruen. Blocking Sets in Finite Projective Planes](https://doi.org/10.1137/0121041)
4. [A. A. Davydov, S. Marcugini and F. Pambianco. On saturating sets in projective spaces](https://doi.org/10.1016/S0097-3165(03)00052-9)
5. [Stephen D. Cohen and Mateja Prešern. Primitive finite field elements with prescribed trace](https://researchportal.hw.ac.uk/en/publications/primitive-finite-field-elements-with-prescribed-trace/)
6. [Zoltán Lóránt Nagy. Saturating sets in projective planes and hypergraph covers](https://doi.org/10.1016/j.disc.2018.01.011)
7. [Tamás Szőnyi. Blocking Sets in Desarguesian Affine and Projective Planes](https://www.sciencedirect.com/science/article/pii/S1071579796901768)
8. [A. Blokhuis, L. Lovász, L. Storme and T. Szőnyi. On multiple blocking sets in Galois planes](https://cage.ugent.be/geometry/Files/41/artblokhuislovaszstormeszonyi.pdf)
9. [Simeon Ball. On small complete arcs in a finite plane](https://web.mat.upc.edu/simeon.michael.ball/complete.pdf)
