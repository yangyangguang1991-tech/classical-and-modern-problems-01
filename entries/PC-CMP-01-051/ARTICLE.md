# Restricted sums of at most three terms

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-051 · First edition

## Abstract

For at least four basis elements the perfect restricted triple bases occur only at sizes four, seven and 23. There are respectively six, eight and 2,534,272,925,184,000 labelled kernels. The proof combines character moments with small quotient enumerations.

## Setting and related work

Bajnok, Berson and Just give the small constructions. Wei and Schwartz use the binary Golay code for tilings. The trureturing project describes the Golay quotient in connection with the restricted basis conjecture. Here we prove exhaustiveness at order three. We use the uniqueness theorem of Delsarte and Goethals and the cyclic generator in Bazlov. The known Mathieu group order recorded by Weisstein is also computed directly.

## Perfect restricted triple sums

Let $A$ be a subset of a finite abelian group $G$. We require the subsets of $A$ of size at most three, including the empty subset, to sum bijectively onto $G$. Write

$$
n=|A|,\qquad k=n+1,\qquad N=|G|=\sum_{i=0}^3\binom ni=\frac{k(k^2-3k+8)}6.
$$

**Theorem.** For $n\ge4$ the following list is exhaustive. A kernel is the kernel of the map from $\mathbb Z^n$ sending each labelled unit vector to the corresponding element of $A$. Translates are counted only once by specifying the kernel itself.

| $n$ | $N$ | Cyclic factor orders | Kernels |
|---:|---:|---|---:|
| 4 | 15 | 15 | 6 |
| 7 | 64 | 2, 2, 2, 2, 2, 2 | 1 |
| 7 | 64 | 4, 2, 2, 2, 2 | 7 |
| 23 | 2048 | eleven factors of order 2 | $23!/10\,200\,960$ |

A bijection on the allowed subsets is equivalent to the associated zero-one error ball giving one representative per coset. This classifies lattice tilings. For $n\le3$ every group of order $2^n$ works, by choosing binary place values separately in its cyclic factors.

### Character bounds

The set $T=A\cup\{0\}$ has size $k$, since $0\notin A$. Its singleton sums and sums of three distinct elements together give each group element once. For a nontrivial character $\chi$ write $S_j=\sum_{a\in T}\chi(a)^j$ and $S=S_1$. The elementary symmetric polynomial of degree three gives

$$
S^3-3SS_2+2S_3+6S=0 .
$$

At order two either $S=0$ or $S^2=3k-8$. If $N$ is even and $k$ odd, the first option is impossible by parity. In particular this excludes $k=7,15,23$. Orthogonality gives the second and fourth absolute moments over nontrivial characters,

$$
X=kN-k^2,\qquad Y_0\ge Y=(2k^2-k)N-k^4 .
$$

The lower bound counts just the two permutations in the ordered solutions of $a+b=c+d$, correcting the $k$ cases with all entries equal and removing the trivial character.

### All lengths with $k\ge25$

Put $D=\sqrt{3k-8}$ and let $M$ be the maximum nontrivial modulus. At a maximizing character of order two, $M\le D$. At order three, $M^2\le3M+6+2k/M$, and for all higher orders $M^2\le3M+8$. These imply $M\le D$. Indeed $D^2>3D+6+2k/D$ at 25 and thereafter by dividing by $k$ and comparing monotone functions. The difference $x^2-3x-6-2k/x$ increases for $x\ge D$, and $D^2>3D+8$ there as well. For a character of order greater than two and $x=|S|>0$,

$$
x^2\le3D+6+2k/x,\qquad x^2<8k/5 .
$$

For the strict bound substitute $x\ge\sqrt{8k/5}$ into the first inequality. After division by $k$ the right side decreases and is already below $8/5$ at 25.

Let $q$ be the odd part of $N$. Removing factors of two from the displayed integer volume for $25\le k<936$ gives minimum 39 at $k=32$. For $k\ge936$ with $16\nmid k$, the odd part of $k$ is at least $k/8$, so $q\ge k/24$. When $16\mid k$ the other factor $k^2-3k+8$ has 2-adic valuation three, giving $q\ge(k^2-3k+8)/24$. Thus fewer than $N/39$ characters have order two.

In $5Y_0-8kX$ every higher order contributes at most zero and each order-two term is bounded by $(3k-8)(7k-40)$. However

$$
\frac{5Y-8kX}{Nk^2}
=2-\frac5k-\frac{30k-48}{k^2-3k+8}
\ge\frac95-\frac{702}{558}>\frac{21}{39}.
$$

The fraction being subtracted decreases for $k\ge25$. This exceeds the normalized total upper bound and gives a contradiction.

### A strict small-length bound

Consider $k=14,16,17,18,20,21,22,24$. Except at 24, any order-two sum must be zero because $3k-8$ is nonsquare. At order three let $a,b,c$ count the values $1,\omega,\omega^2$ with $\omega=e^{2\pi\mathrm i/3}$. Then $a\ge1$ and

$$
S^3-3|S|^2+2k+6S=0,\qquad
S=(3a-k+\mathrm i\sqrt3(b-c))/2 .
$$

For the cases divisible by three, and also $k=9$, enumerate $1\le a\le k$, $0\le b\le k-a$, $c=k-a-b$. Arithmetic in the basis $1,\omega$ gives the following up to exchanging $b,c$.

| $k$ | Multiplicities | Squared modulus |
|---:|---|---:|
| 9 | none | — |
| 14 | 5, 6, 3 | 7 |
| 16 | 4, 6, 6 | 4 |
| 18 | none | — |

For order four, let $b$ count imaginary entries and $j,l$ count $-1,-\mathrm i$. We have $S=k-b-2j+\mathrm i(b-2l)$, $S_2=k-2b$, $S_3=\bar S$. For $k=24$, test $b=8,12,16$ using the order-two condition, $0\le j<k-b$ and $0\le l\le b$. The triples are

$$
(8,6,4),(8,8,4),(8,10,4),(12,6,5),(12,6,6),(12,6,7),(16,4,8).
$$

All have modulus at most four. For $k=11$ neither $b=3$ nor $b=8$ gives a solution.

**Lemma.** For the eight specified lengths every character of order greater than two has $|S|^2<41/2$.

If there are such characters, let $M_0$ be their largest modulus. A maximum exceeding four is neither an order-three case nor an order-four case at 24. Its $S_2,S_3$ have modulus at most $M_0$. In particular a sixth-order character can have an order-two cube only where that sum is zero, since at 24 the group is a 2-group. Hence $M_0^2\le3M_0+8$ when $M_0>4$, giving $M_0<4.71$ in all cases.

Suppose $x=|S|\ge\sqrt{41/2}>4.52$. The same exceptions are excluded, so

$$
(x^2-6)^2+24(\operatorname{Re}S)^2
=|S^2+6|^2\le(3\cdot4.71+9.42/x)^2 .
$$

As $x^2-6\ge14.5$, we obtain $|\operatorname{Re}S|<1.49$. Using $3S_2=S^2+6+2S_3/S$ gives

$$
|S_2|\ge(14.5-9.42/4.52)/3>4.13,\qquad
\operatorname{Re}S_2\le(2\cdot1.49^2-14.5+9.42/4.52)/3<-2.63 .
$$

The squared character has order greater than two and avoids the same exceptions. Apply the previous modulus inequality to it. The left side exceeds $(4.13^2-6)^2+24\cdot2.63^2>288$ and the right side is below $(3\cdot4.71+9.42/4.13)^2<270$. This proves the lemma. All terminating decimals are rational bounds.

For the first seven lengths the ratios $Y/X$ are $41/2,172/7,133/5,229/8,98/3,659/19,367/10$, respectively. These contradict the strict lemma and vanishing of the order-two sums.

### The binary quotient at length 23

For $k=24$ put $Q=|2G|$ and $h=N/Q$. There are $h$ characters trivial on $2G$. Each nonzero $d\in2G$ has at most two ordered representations $x-y$ in $T$. Disjoint endpoint pairs would give distinct equal pair sums. Adding the same fifth element contradicts triple uniqueness. Draw each representation as $y\to x$. Every vertex has indegree and outdegree at most one, and the edges meet pairwise. Three edges would form a triangle, requiring $3d=0$ in a 2-group.

For multiplicities $t_v$ on $G/2G$ it follows that $\sum t_v^2\le24+2(Q-1)$. If $Q>1$, orthogonality gives

$$
\frac{\sum_{\chi^2\ne1}|S|^2}{N-h}
=\frac{24N-h\sum_v t_v^2}{N-h}\ge22 ,
$$

contrary to the lemma. Thus $Q=1$. The map from $\mathbb F_2^{23}$ has a kernel of size 4096 and minimum distance at least seven. A shorter nonempty zero sum could be split into two subsets of size at most three. By the uniqueness theorem of Delsarte and Goethals this kernel is the binary Golay code up to permutation. The translation in a Hamming equivalence can be absorbed since the kernel contains zero. Perfection gives the converse.

### The last two even orders requiring a character argument

For $k=11$ the order is 176. Since there are no characters of order four, the Sylow 2-subgroup is elementary and $|G/2G|=16$. Each nontrivial character of that quotient has sum $\pm5$. Fourier inversion gives $16t_v\equiv11\pmod5$, requiring all sixteen classes to be nonempty although $k=11$.

For $k=19$ the order is 988. There is no order-three character and at most three characters of order two, of modulus seven. The maximum nontrivial modulus is at most seven since a larger one would satisfy $M^2\le3M+8$. For orders above two, $x^2\ge30$ implies $x^2\le27+14/x<30$. But $X=18411$ and $Y=564243>30X+3\cdot49^2$, a contradiction. The remaining values of $k$ are $5,6,8,10,12,13$. The next calculations decide each and count the kernels.

## Prime projections and small quotients

For a perfect restricted triple basis $A$, the set $T=A\cup\{0\}$ has size $k=|A|+1$. The singleton sums and distinct triple sums in $T$ give the whole group exactly once. Its order is $N=k(k^2-3k+8)/6$.

For each odd prime $p\mid N$ take a surjection onto the additive group of $\mathbb F_p$. The images $u_i$ of the elements of $T$ include zero and at least one nonzero element since the basis generates the group. Write $P_j=\sum_i u_i^j$ with $P_0=k$. The singleton and triple sums are uniform. Summing their powers for $1\le j<p-1$ and excluding repeated indices gives

$$
\begin{aligned}
0={}&6P_j+\sum_{a+b+c=j}\binom{j}{a,b,c}P_aP_bP_c\\
&-3\sum_{a+b=j}\binom ja2^aP_aP_b+2\cdot3^jP_j .
\end{aligned}
$$

The coefficient of $P_j$ is $C_j=3k^2-3k+6-3k\cdot2^j+2\cdot3^j$. Every other term contains lower positive powers. For the following rows $k<p-1$ and all $C_1,\ldots,C_k$ are nonzero modulo $p$.

| $k$ | $N$ | $p$ | Coefficients |
|---:|---:|---:|---|
| 6 | 26 | 13 | 1, 3, 6, 9, 6, 12 |
| 10 | 130 | 13 | 1, 5, 12, 10, 10, 9, 4, 11, 11, 8 |
| 12 | 232 | 29 | 17, 15, 23, 17, 26, 20, 23, 16, 21, 1, 16, 8 |

Induction forces $P_1,\ldots,P_k$ to vanish. Newton's identities then give only zero roots, impossible.

### Order 299

Here $k=13$ and the group is the product of the two additive fields of orders 13 and 23. Modulo 13 the coefficients through index eleven repeat $12,11,8$. Thus $P_0,\ldots,P_{11}$ vanish in that field. The multiplicity vector is orthogonal to the first twelve power vectors. Their rank is twelve by Vandermonde and their common orthogonal space consists of constants. If the common residue is zero, all thirteen entries of the projection have to be zero because zero occurs. Otherwise total size thirteen forces each field element once.

Modulo 23 the coefficients are

$$
11,14,9,12,11,11,17,1,0,22,0,11,14 .
$$

Among the first thirteen positive powers only $P_9,P_{11}$ may survive, since a product of at least two lower surviving powers has degree at least eighteen. Newton's identities therefore give $\prod_i(X-u_i)=X^{13}+aX^4+bX^2$. For all $23^2$ pairs divide out each linear factor as often as possible. The only complete splittings are $(0,0)$ with all roots zero, $(0,1)$ with two zeros and the negatives of the nonzero squares, and $(0,-1)$ with two zeros and all the nonzero squares $R$. The first fails generation and the others are exchanged by negation.

Write $T$ as the graph of $f$ on the first factor. Rescale its argument to place the other zero at 1. Rescale the values by the square $f(2)^{-1}$. We have $f(0)=f(1)=0$, $f(2)=1$, and the unused values are $R\setminus\{1\}$. Appending a point $a$ requires its singleton and all $a+x+y$ for distinct old points to be mutually different and absent among previous sums. This is necessary for every prefix of a solution. The forward enumeration uses residues modulo 299. The reverse enumeration reconstructs every sum from coordinate pairs at each node.

| Points fixed | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Increasing arguments | 1 | 10 | 86 | 601 | 2008 | 2027 | 83 | 0 |
| Decreasing free arguments | 1 | 10 | 86 | 556 | 2113 | 2365 | 54 | 0 |

Neither order reaches ten points. Thus no solution exists.

### Order 64

In the elementary group a binary kernel has dimension one. Its nonzero word must have weight seven, yielding exactly the repetition code. In each other group list the cyclic factors in decreasing order. A generating set has an element with odd first coordinate. Scaling that coordinate by a unit and subtracting multiples of it from the others sends this element to $e_1$ by an automorphism, since each remaining order divides the first.

Start with $B=\{e_1\}$. List all other nonzero elements in lexicographic order. Write $U_j(B)$ for all sums of at most $j$ distinct members, including the empty sum. To append $x$ from the unused suffix, require $(x+U_2(B))\cap U_3(B)=\varnothing$ and at least $6-|B|$ later elements. Continue with the strict suffix after $x$. The new sums are distinct among themselves because $U_2(B)$ already has unique representations. This tests every possible completion once. The counts at depth six include only prefixes that leave at least one later element available.

| Factor orders | Six columns | Seven columns |
|---|---:|---:|
| 64 | 3480 | 0 |
| 32, 2 | 7645 | 0 |
| 16, 4 | 14162 | 0 |
| 16, 2, 2 | 23844 | 0 |
| 8, 8 | 22080 | 0 |
| 8, 4, 2 | 50500 | 0 |
| 8, 2, 2, 2 | 100800 | 0 |
| 4, 4, 4 | 128960 | 0 |
| 4, 4, 2, 2 | 228936 | 0 |
| 4, 2, 2, 2, 2 | 540288 | 2688 |

In the last row each successful set has six elements of order four. The 32 such group elements are equivalent under automorphisms by the normalization. For each image of the first generator, the remaining generators induce an ordered basis of the involution subgroup modulo $2G$, with 20160 choices and two lifts per vector. Two surjections give the same kernel precisely when they differ by a target automorphism. Thus the number of kernels is

$$
\frac{2688\cdot32}{6}\cdot\frac{7!}{32\cdot20160\cdot16}=7.
$$

For an order-four generator $f$ and the four remaining generators $v_i$, use $2f,3f$, the four $v_i+f$ and $\sum v_i+f$ as in Proposition 9 of Bajnok, Berson and Just. The unique order-two column can occupy any of seven positions, distinguishing the seven kernels.

### Order 15

This group is cyclic. Testing the 1001 four-subsets of its fourteen nonzero residues by the singleton and triple criterion leaves $\{1,2,4,8\}$ and its negative. Dividing the ordered count by the eight automorphisms gives six kernels.

## A direct count of the Golay coordinate group

Use the binary polynomial from Bazlov's notes,

$$
g(X)=X^{11}+X^{10}+X^6+X^5+X^4+X^2+1 .
$$

Take the span $G_0$ of the twelve shifts $X^jg$ for $0\le j<12$ using coefficients in degrees zero through 22. Form the words recursively by starting at zero and adjoining the translates of the current set by each generator in turn. This gives 4096 words with minimum nonzero weight seven. Since $4096(1+23+\binom{23}2+\binom{23}3)=2^{23}$ the code is perfect.

For completeness we compute the classical group order $10\,200\,960$ directly. The 253 supports of weight seven form blocks. Every four-set lies in exactly one block. Indeed two such blocks sharing four positions would give a nonzero sum of weight at most six, and $253\binom74=\binom{23}4$. Let $B$ be the first block in increasing order of the integer encoded with bit $i$ in position $i$ and let $p$ be the first outside point. For $x$ outside $B\cup\{p\}$ record the triples $T\subset B$ such that the block through $T\cup\{p\}$ contains $x$.

A proposed map on $B$ together with the image of $p$ forces the remaining fifteen images. In detail, form the same records for the target block and target point. The program checks that these records are distinct, each with seven triples. Transport each source record by the proposed block map. Failure to find a matching target record rules out an extension. With all images determined, test membership of the images of the twelve generator rows in $G_0$. As the map is a coordinate permutation this is necessary and sufficient.

For the fixed pair $(B,p)$, testing all $7!$ maps on $B$ finds 2520 successful extensions. For each of the $253\cdot16=4048$ target pairs, the increasing bijection between blocks or the one interchanging its first two images gives an extension, as checked individually. The latter step establishes the whole orbit by witnesses and uses no assumption about transitivity. The group order is therefore $2520\cdot4048=10\,200\,960$, in agreement with the order of the Mathieu group $M_{23}$.

The number of linear images under coordinate permutations is $23!/10\,200\,960=2\,534\,272\,925\,184\,000$. Each has 2048 distinct cosets, and cosets of distinct direction spaces are different. By the unrestricted uniqueness theorem of Delsarte and Goethals these account for all binary perfect codes of length 23 and radius three.

## References

1. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
2. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
3. [trureturing. A Golay quotient and the perfect restricted basis classification](https://www.trureturing.org/research/bajnok-2022-perfect-restricted-bases-conjecture-22-golay/)
4. [P. Delsarte and J. M. Goethals. Unrestricted codes with the Golay parameters are unique](https://doi.org/10.1016/0012-365X(75)90047-3)
5. [Yuri Bazlov. MATH32031 Coding Theory, Week 10. Golay codes and classification of perfect codes](https://personalpages.manchester.ac.uk/staff/yuri.bazlov/code/notes/lecnotes.pdf#page=102)
6. [Eric W. Weisstein. Mathieu Group M23. MathWorld](https://mathworld.wolfram.com/MathieuGroupM23.html)
