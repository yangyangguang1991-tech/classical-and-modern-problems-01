# Recovering a tiling from two local choices

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-053 · First edition

## Abstract

If at most two occupied parity classes can serve any received word, one-sided triple-error tilings in dimension at least seven arise at lengths seven and 23 by restoring one bit as a function of the projected integer sum. The result is conditional on the two-candidate hypothesis.

## Setting and related work

Wei and Schwartz give the binary perfect-code lift. We use unrestricted Golay uniqueness due to Delsarte and Goethals and the cyclic presentation in Bazlov. For the classical group order see Weisstein. A separate permutation count is included here.

## A condition on the parity support

For $n\ge7$ let $C\subseteq\mathbb Z^n$ be a set of centres tiling by the zero-one vectors of weight at most three. Let $A=C\bmod2$ consist of the parity words that actually occur. Assume

$$
\max_{\beta\in\mathbb F_2^n}|\{a\in A:d_H(a,\beta)\le3\}|\le2 .
$$

Count each parity word only once. This condition holds when $A$ is contained in the union of two binary perfect codes of radius three.

**Theorem.** Under the stated condition only lengths seven and 23 occur. Take a binary perfect code of radius three, delete a coordinate $j$, call the projection $P$ and denote the deleted bit by $b:P\to\mathbb F_2$. With hats for deletion and $s_j(x)=\sum_{i\ne j}x_i$, the centre sets are exactly

$$
C=\{x:\widehat x\bmod2\in P,\quad
 x_j\equiv b(\widehat x\bmod2)+\eta(s_j(x))\pmod2\}.
$$

At length 23 use any binary sequence indexed by the integers. At length seven only one parity of sums occurs. Unless the set is a direct binary lift the axis is unique.

### Periods common to two candidates

On $A$ join two words whose distances are between one and six. This is exactly when they can both be candidates for some received word. Let $f_a$ be the centre indicator restricted to $a+2\mathbb Z^n$. Let $E(a,\beta)$ be their bitwise difference as a zero-one integer vector. At every integer point $y$ of parity $\beta$,

$$
\sum_{a\in A:\ d_H(a,\beta)\le3} f_a(y-E(a,\beta))=1 .
$$

A unique candidate is full on its entire class. For two candidates the functions are translates of complements of each other. Neither is constant because both words occur. Thus isolated vertices are precisely full classes and every nontrivial connected component has a common group $\Lambda$ of even periods.

For an edge let $D$ be its difference set, of size $d$. Choose the received word by changing $h$ of those bits from the first endpoint, with $\max(0,d-3)\le h\le\min(3,d)$. The translation between endpoints has positive signs on the chosen positions and negative signs on the others, up to reversing orientation. Differences of any two such translations lie in $\Lambda$. Adding one chosen bit or exchanging two bits gives

$$
\begin{aligned}
d<6&\ \Longrightarrow\ 2e_i\in\Lambda\quad(i\in D),\\
d=6&\ \Longrightarrow\ 2(e_i-e_l)\in\Lambda\quad(i,l\in D).
\end{aligned}
$$

### Exactly one coordinate has period two within a component

Write $J=\{i:2e_i\in\Lambda\}$ and $U=[n]\setminus J$. Then $U$ is nonempty since the functions vary. Each six-set lies entirely in one side. On $U$ use the equivalence relation $i\sim l$ when $2(e_i-e_l)\in\Lambda$.

Fix a vertex $a$ in this component. Every received word within three of $a$ must have another candidate since a unique candidate would force fullness. At $\beta=a$ the second word $b_0$ has a difference set $D_0\subseteq J$ of size $d_0=1,2$ or 3. For $i\in U$ choose $3-d_0$ positions outside $D_0\cup\{i\}$ and flip them in $a$. The candidates are $a,b_0$ since the distance to $b_0$ is now three. Flip $i$ as well. The first candidate remains and the second must change. The new candidate differs from $a$ at $i$, since otherwise it would have been present before. Its difference set must therefore have size six and lie in $U$. In particular $|U|\ge6$.

Flip any three positions in $U$ from $a$. A difference confined to $J$ is impossible, so the new candidate differs on a six-set containing the three positions. Thus $U$ is a single equivalence class. Flipping only two positions in $U$ excludes a six-set. The second candidate must differ in at most one position of $J$, giving $d_0=1$ by uniqueness at $\beta=a$. Now also flip any $h\in J$. A six-set in $U$ remains impossible, and a difference in $J$ has distance at most one from $\{h\}$, hence size at most two. Again this must be $D_0$, forcing $J=\{j\}=D_0$.

Thus every vertex of the component has a partner obtained by flipping $j$. The periods just proved generate all even moves preserving $s_j$. Partners are complementary at equal sums. For edges other than the partner edge the words differ in six positions outside $j$, so both candidates subtract three nonaxis coordinates from the received point and again use the same sum.

### Freezing and a common direction

Each component uses one parity of sums. In each nontrivial component fix any eligible sum and keep the vertices occupied at that sum. Retain every isolated vertex. Every two-candidate equation still holds because its two functions are complementary at a common sum. This gives a binary perfect code $A_0$ for every such freezing.

Put $k=n+1\ge8$. The volume $k(k^2-3k+8)/6$ divides $2^n$. Thus $k=2^a$ or $3\cdot2^a$. For $a\ge4$ the second factor has 2-adic valuation three and odd part greater than three. This leaves $8,12,24$ to check, of which only $8,24$ work. At length seven the frozen code is a complementary pair. If either word switches, its partner and the other frozen word are distance six apart, so both lie in the same component and switch together.

At length 23 use unrestricted uniqueness to identify the direction space $G_0=A_0-A_0$ with the linear Golay code up to permutation. For a selected vertex $a$ in a component switching at $j$ and any weight-seven word $u\in G_0$ with $u_j=1$, the selected word $a+u$ lies in the same component since it is distance six from the partner of $a$. Iteration includes a coset of

$$
H_j=\langle u\in G_0:\operatorname{wt}(u)=7,\ u_j=1\rangle
=\{u\in G_0:\textstyle\sum_{i\ne j}u_i=0\bmod2\}.
$$

The generator calculation given below checks 77 such words per coordinate, span size 2048, and intersection size 1024 for each of the 253 pairs of distinct coordinates. The equality also follows from containment and the computed sizes. Thus $H_j+H_l=G_0$ for distinct indices. Their cosets inside $A_0$ meet, impossible for different components. All switches have a common axis.

### Restoring the deleted bit

The projection is exactly that of $A_0$ since every varying pair retains one word. Over each integer column $z$ projecting into $P$, membership depends on the restored bit, with exactly one bit allowed. Compare that bit to $b(z\bmod2)$. A projected received word within distance two of $P$ has a unique candidate and the axis can always be corrected. Otherwise binary perfect coverage for both final bits gives exactly two candidates at distance three with disjoint correction supports and opposite restored bits. Their integer columns differ by three positive and three negative units, and the adjustments to $b$ must agree. Every such pair of columns occurs by taking the coordinatewise maximum.

The graph of these moves has components precisely the level sets of the integer sum. At length 23 the projected weight-six supports from $H_j$ span the even projected subcode, and any pair of coordinates occurs on one such support. The latter follows from the four-set property of the weight-seven blocks proved below, by including $j$ and one more coordinate. Either sign assignment with three positive positions is possible. Exchanging signs at two coordinates produces a difference of steps $2(e_i-e_l)$. For two columns of equal sum, first use the weight-six steps to match parity, then the even zero-sum moves to match coordinates. This also applies to affine projections by taking differences. At length seven the full six-set is the only support needed. The adjustments are therefore exactly the functions $\eta$ in the theorem. Conversely these adjustments give unique coverage by the same candidate test. Their parity support lies in the union of the code and its bit flip, as required.

### Prescribed periods in the conditional family

Let $N_{23}=2048\cdot23!/10\,200\,960$ and $N_7=64$ be the counts of labelled binary perfect codes. Requiring every $2Le_i$ to be a period, $L>0$, gives

$$
F_{23}(L)=N_{23}[1+23(4^{L-1}-1)],\qquad
F_7(L)=64+224(2^L-2).
$$

Indeed at length 23 the projected binary graph of distance-six pairs has two components by the span calculation. Every binary extension must assign opposite bits on each edge. A given extension therefore admits exactly four choices by independently complementing components. They all work by the distance test. Integer sequences have $2L$ free bits before direct lifts are removed, since every integer sum occurs and shifting by $2L$ preserves its parity. Four sequences are constant on each parity separately. The remaining ones reveal the axis and projection. At length seven there is one connected pair of projected words, with two extensions and $L$ sequence bits. These counts allow smaller periods. At length 23 the parity support sizes are 4096, 6144 or 8192 according as zero, one or two sum parities vary.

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

1. [P. Delsarte and J. M. Goethals. Unrestricted codes with the Golay parameters are unique](https://doi.org/10.1016/0012-365X(75)90047-3)
2. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
3. [Yuri Bazlov. MATH32031 Coding Theory, Week 10. Golay codes and classification of perfect codes](https://personalpages.manchester.ac.uk/staff/yuri.bazlov/code/notes/lecnotes.pdf#page=102)
4. [Eric W. Weisstein. Mathieu Group M23. MathWorld](https://mathworld.wolfram.com/MathieuGroupM23.html)
