# Finite Singer and Ruzsa maxima

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-010 · First edition

## Abstract

The maximum in the projective family at order 101 is 52, giving a lower bound of 10356 for the 102-colour interval problem. Tables give exact lengths in two cyclic families.

## Setting and related work

Roldán-Pensado, Raggi and Garibay introduce the affine-window comparison for these constructions. Blokhuis and Bruen supply the blocking bounds used for the fixed-step comparison.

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

## The exponential colouring

For an odd prime $p$ identify a period of length $p(p-1)$ with $\mathbb Z/(p-1)\times\mathbb F_p$ by the Chinese remainder theorem. Colour $(j,y)$ by $y-g^j$ for a primitive root $g$. Each class is cyclic Sidon. For a nonzero first difference $d$, the second difference $g^j(g^d-1)$ fixes $j$. A first difference of zero within one class only gives identical points.

An affine run starts at $(j_0,y_0)$ with step $(b,c)$, where $b$ is a unit modulo $p-1$ and $c\ne0$. Translation and rescaling of the colours reduce the run to
$$
i\longmapsto ai-h^i,\qquad h=g^b,\quad a=c/g^{j_0}.
$$
All primitive $h$ and nonzero $a$ occur. Denote the largest injective prefix length, optimized over these parameters, by $M_R(p)$. Repeating a rainbow prefix of length $m$ after one period gives $\mathrm{SR}(p)\ge p(p-1)+m+1$. Indeed an equality of sums fixes the unordered residues in a colour, and at most one residue there repeats. The sum fixes the number of upper lifts. Here $\mathrm{SR}(p)$ is the least interval length not partitionable into $p$ Sidon sets. For $0\le i<j<m\le p$ a collision occurs precisely at slope $(h^j-h^i)/(j-i)$.

## Exhaustive enumeration in the projective family

Use $\alpha^3=A\alpha+B$ with basis $1,\alpha,\alpha^2$. The orbit starts at $(1,0,0)$ and iterates
$$
(x,y,z)\longmapsto(Bz,x+Az,y).
$$
Check the absence of ground-field roots and the first return to a scalar at exactly $v$. A cubic without a root is irreducible. For $q=81$ the base field is $\mathbb F_3[t]/(t^4+t+2)$, encoded by base-three digits from the constant coefficient upwards. The code constructs addition and multiplication tables and requires every nonzero element to have an inverse.

For $O=[1:0:0]$ the colour of a noncentre point is $[y:z]$. Treat the centre as a new symbol during the scan and cap the length at $q+1$. This is exact because a run containing the centre then has an unused ordinary colour available. Scan the cycle and at least $q$ extra positions for every unit step $d$ with $2d<v$. Reversing the run accounts for the other steps. After reading each symbol advance the left endpoint to at least one position beyond its previous occurrence. Induction gives the longest suffix without a repeat. A second left endpoint excludes the centre. All starts are therefore covered.

Here $m$ is the maximum and the witness uses indices $s+id$ for $0\le i<m$.

~~~text
q     v      A   B    m    d      s
5     31     1   2    6    3      15
7     57     1   2    8    2      34
11    133    1   3    10   3      22
13    183    1   4    12   47     178
19    381    1   4    16   5      241
53    2863   1   8    38   663    2817
59    3541   1   8    39   738    880
61    3783   1   4    39   218    2200
67    4557   1   13   39   386    2975
71    5113   1   1    42   760    2972
73    5403   1   14   42   427    4378
79    6321   1   4    43   571    1307
81    6643   1   4    48   37     2853
83    6973   1   3    47   602    304
89    8011   1   4    51   1457   6256
97    9507   1   5    52   1123   5022
101   10303  1   4    52   328    10032
~~~

Excluding the centre changes the values for $q=13,59,71$ to $11,37,41$. For an alternative labelling let $D$ be the set of indices with $z=0$. Label a nonzero difference $e-d$ of elements of $D$ by $d$, since $D-d$ is a line through index zero. This also gives the displayed witness at $q=13$ and another witness $(d,s)=(227,3143)$ at $q=79$.

### Order 101

With $(A,B)=(1,4)$ all 10,303 projective points are distinct. At step one the first 19 points determine 135 secants. The quantitative blocking bound therefore gives at least 35 starts. The exact number avoiding the centre is 2,189. The longest such run at this step has length 40 and starts at 8,669.

Over all steps the run $(s,d)=(10032,328)$ has 52 distinct colours and avoids the centre. A second scan, now testing the first 53 symbols from scratch at each start and allowing a separate centre symbol, finds no success among $5151\cdot10303=53\,070\,753$ possibilities. A frequency count over both orientations gives twelve length-52 witnesses, none through the centre. Extending one period gives 49 classes of size 101 and 53 of size 102. Checking every class separately gives 530,808 unordered sums with no within-class repetition. Thus $M_S(101)=52$ and $\mathrm{SR}(102)\ge10356$.

## Exhaustive enumeration in the exponential family

For every primitive root and nonzero slope compute successive values of $ai-h^i$ until the first repetition or $p$ symbols. Testing the multiplicative order by cycling from one enumerates precisely the primitive roots. The repeated-colour test is equivalent to marking forbidden slopes by pairs. The following 39 rows give a maximum and a witness for each prime.

~~~text
p     m    h    a
17    8    3    15
19    9    2    9
67    27   2    45
71    32   7    27
73    31   31   31
79    28   39   71
83    33   2    9
89    33   3    66
97    32   17   33
101   35   40   97
103   31   48   54
107   36   59   99
109   37   98   32
113   35   54   93
127   36   7    107
131   38   40   113
137   44   85   1
139   39   111  14
149   41   13   59
151   39   35   85
157   47   85   150
163   43   19   155
167   44   46   118
173   45   147  59
179   49   2    110
181   47   58   164
191   49   123  119
193   56   66   109
197   51   30   111
199   56   153  61
211   48   155  140
223   55   122  122
227   52   55   31
229   56   96   38
233   61   99   198
239   58   219  145
241   50   71   111
251   71   54   164
257   68   39   173
~~~

The last two rows also show why extrapolation by monotonicity would fail. These optima refer to the two specified cyclic families. They give lower bounds for the unrestricted interval problem.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [Aart Blokhuis. On the size of a blocking set in PG(2,p)](https://doi.org/10.1007/BF01305953)
3. [A. A. Bruen. Blocking Sets in Finite Projective Planes](https://doi.org/10.1137/0121041)
