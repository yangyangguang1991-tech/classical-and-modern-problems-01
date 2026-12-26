# Perfect restricted bases at the repetition length

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-050 · First edition

## Abstract

At size 2s + 1 the only groups with a perfect restricted s-basis are the elementary abelian group of order 2 to the power 2s and the group of the same order with one cyclic factor of order four and all other factors of order two. Each has one automorphism orbit of unordered bases.

## Setting and related work

The constructions are due to Bajnok, Berson and Just, Propositions 8 and 9. The exclusion answers their Question 10, with separate arguments for labelled kernels and unordered bases.

## The two quotient groups

Let $s\ge1$, $n=2s+1$, $G$ a finite abelian group and $A=\{a_1,\ldots,a_n\}\subseteq G$. Write $a(U)=\sum_{i\in U}a_i$. A perfect restricted $s$-basis means that $U\mapsto a(U)$ is a bijection from the subsets of $[n]$ of size at most $s$ to $G$, with the empty set included. Exactly one of every pair of complementary subsets is used. Hence $|G|=2^{2s}$.

**Theorem.** The two possible groups are

$$
\mathbb F_2^{2s},\qquad
\mathbb F_2^{2s-2}\times\mathbb Z/4 .
$$

In each group the unordered bases form one automorphism orbit. The numbers of kernels of the labelled maps $\mathbb Z^n\to G$ are respectively one and $2s+1$.

The two examples are Propositions 8 and 9 of Bajnok, Berson and Just. The exclusion of further groups addresses their Question 10. For $s=1$ both groups of order four work with all their nonzero elements. In the cyclic group the unique involution has three possible positions and negation interchanges the other two. Henceforth $s\ge2$.

### Representations of negatives

Write $S=a([n])$ and take the unique sets $T_i$ with $|T_i|\le s$ and $-a_i=a(T_i)$. If $i\notin T_i$, necessarily $|T_i|=s$, since a shorter representation yields a nonempty zero sum of length at most $s$. The resulting zero-sum sets $T_i\cup\{i\}$ must all coincide. Any two $(s+1)$-sets meet, and cancelling their common part gives equal sums of length at most $s$, forcing equality. Conversely each member of such a zero-sum set has its negative represented by the other $s$ members. Thus $I=\{i:i\in T_i\}$ is all of $[n]$ or has size $s$.

Fix $i\in I$. Choose any $s$-set $H$ disjoint from $T_i$ and let $B=[n]\setminus H$. Represent $a(B)$ as $a(D)$ with $|D|\le s$. If $D$ met $B$, cancellation would give two distinct legal representations, so $D\subseteq H$. Now

$$
a(D)+a_i=a(B\setminus T_i).
$$

The right side uses at most $s$ terms. If $|D|<s$ so would the left, with $i$ present on just one side. Therefore $D=H$ and

$$
2a(H)=S\quad\text{for every }H\subseteq[n]\setminus T_i,\quad |H|=s.
$$

The complement of $T_i$ has at least $s+1$ members. Exchanging one index at a time shows that all $2a_j$ on this complement agree. Any two such complements meet, so there is a common value $d$. Let $N=\{j:2a_j=d\}$, $E=[n]\setminus N$ and $e=|E|$. Then

$$
S=sd,\qquad |N|\ge s+1,\qquad E\subseteq T_i\quad(i\in I).
$$

### Removing the zero-sum alternative

There exists $i\in I\cap N$. Otherwise $s\le |I|\le e\le s$, so $I=E$ and $T_i=E$ for all $i\in I$. At least two distinct elements would have the same negative. For such $i\in I\cap N$ put $R=T_i\setminus\{i\}$. We have $a(R)=-d$, $|R|\le s-1$, $E\subseteq R$.

For $j\in N\setminus R$, the sum over $R\cup\{j\}$ equals $-d+a_j=-a_j$, so $j\in I$. Conversely for each $j\in I\cap N$, uniqueness of the representation of $-d$ gives $T_j\setminus\{j\}=R$, hence $j\notin R$. In particular $[n]\setminus I\subseteq R$. A nonempty complement would have size $s+1$, impossible. Thus $I=[n]$ and $R=E$. It follows that

$$
a(E)=-d,\qquad a(N)=(s+1)d,\qquad(e+1)d=0 .
$$

The last identity follows by doubling the middle one and using $2a(N)=(2s+1-e)d$.

### Bounding the exceptional set

For $i\in E$ write $T_i=E\cup K_i$ with $K_i\subseteq N$. Then $a_i=d-a(K_i)$. The columns indexed by $N$ generate $G$, and $2G=\langle d\rangle$. In $G/2G$ their full sum is zero. Consequently

$$
|G/2G|\le2^{|N|-1}=2^{2s-e},\qquad
2^e\le |2G|=\operatorname{ord}(d)\le e+1 .
$$

This forces $e=0,1$. If $e=0$ then $d=0$ and the sole binary relation is the full sum. This determines the elementary abelian group and one labelled kernel.

If $E=\{l\}$ then $d$ has order two and $a_l=d$. The $2s$ other columns double to $d$ and their only relation modulo $2G$ is the full sum. Omit one of them, $a_j$, and choose $a_r$ among those remaining. Write $f=a_r$ and $v_i=a_i-f$ for $i\in N\setminus\{j,r\}$. Then $f$ has order four, $2v_i=0$ and the relation on $a(N)$ gives

$$
a_l=2f,\qquad a_r=f,\qquad a_i=v_i+f,\qquad
a_j=3f+\sum_{i\in N\setminus\{j,r\}}v_i .
$$

Indeed the sum of the $2s-1$ retained columns is $(2s-1)f+\sum v_i$ and $a(N)=2(s+1)f$. These generators span $G$ and $4\cdot2^{2s-2}=|G|$, so they give the asserted direct product. Matching the same choices of $l,j,r$ in any two bases defines a group isomorphism matching the labelled columns. Changing $l$ changes the position of the order-two column, which no such isomorphism can do. For comparison with Proposition 9 one may take the order-four generator $-f$ and the order-two generators $v_i+2f$.

### Constructions and counts

In the elementary group take a vector space basis and its sum. Subsets with equal sums are identical or complementary. For the second group use the displayed columns. Modulo $\langle2f\rangle$, two subsets of $N$ with equal image are identical or complementary. In the identical case the actual sum decides whether $l$ was used. In the complementary case both must have size $s$ and neither can contain $l$. Their difference is $2a(H)-a(N)=sd-(s+1)d=-d\ne0$. This rules out collisions. The number of subsets gives surjectivity.

Mapping $e_i$ to $a_i$ yields a lattice whose translates of the zero-one ball of weight at most $s$ tile exactly. Conversely each lattice tiling gives this bijection in its quotient. Two kernels agree exactly when a quotient isomorphism matches all the columns. Hence there are $2s+2$ lattices and $(2s+2)2^{2s}$ cosets.

Put $m=2s-2$ and $P_k=\prod_{i=0}^{k-1}(2^k-2^i)$, with $P_0=1$. The numbers of unordered bases on the two fixed groups are

$$
\frac{P_{2s}}{(2s+1)!},\qquad \frac{2^{2m+1}P_m}{(2s)!}.
$$

The pointwise stabilizer is trivial in either case. Every permutation extends in the first group. In the second, every permutation fixing the unique order-two column extends. For the automorphism count there are $2^{m+1}$ possible images of $f$. The subgroup killed by two, modulo $2G$, has $P_m$ ordered bases, and each of their $m$ members has two lifts. Each resulting tuple generates the whole group and defines an automorphism. This proves both counts.

## References

1. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
