# First-layer restrictions at two and three

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-059 · First edition

## Abstract

For prime powers at two and three, congruence classes of single labels satisfy separate vanishing rules. In dimension six the complete odd prime-power list consists of orders 3, 7, 9 and 27.

## Setting and related work

The shape is the one-sided limited-magnitude ball studied by Wei and Schwartz. Here the statements concern individual character zeros. The proof uses elementary local cyclotomic expansions.

## Grouping the coordinate labels

For the one-sided zero-one ball of weight at most three in dimension $n$, take $T=\{0,e_1,\ldots,e_n\}$, $k=n+1$. Give its terms labels $\zeta^{a_i}$ with $a_0=0$, $\zeta$ primitive of order $p^e$ and at least one unit exponent. Set $S_j=\sum_i\zeta^{ja_i}$, $S=S_1$, and let $S^{[r]}$ be the part of $S$ with exponents congruent to $r$ modulo $p$. The singles and distinct triples of $T$ describe the ball. Hence a zero of its polynomial is characterized by

$$
S^3-3SS_2+2S_3+6S=0 .
$$

**Theorem.** Suppose $e\ge2$. At $p=2$ with $k$ odd, exactly one of $S^{[0]},S^{[1]}$ vanishes. At $p=3$ with $3\nmid k$ we have $S^{[1]}=S^{[2]}=0$ and $S=S^{[0]}\ne0$. Each vanishing group is a multiset union of full regular $p$-gons, possibly empty. Indeed cyclotomic divisibility gives equal multiplicities at all lifts of each residue modulo $p^{e-1}$.

Take $\pi=\zeta-1$, $y=\zeta^p$, $\delta=y-1$. In $\mathbb Q_p(\zeta)$ normalize $v(\pi)=1$. Translating the cyclotomic polynomial by one gives an Eisenstein polynomial. The residue field is $\mathbb F_p$, $v(p)=p^{e-1}(p-1)$, $v(\delta)=p$, and the values on $K_0=\mathbb Q_p(y)$ are multiples of $p$. The groups are components for the basis $1,\zeta,\ldots,\zeta^{p-1}$ over $K_0$.

### Powers of two

Put $E=S^{[0]}$, $O=S^{[1]}$ and $\sigma_3(\zeta)=\zeta^3$. Here $S_2\in K_0$. If $E,O$ were both nonzero, division of the even and odd equations by $E,O$ respectively and subtraction would give

$$
E^2-O^2=\sigma_3(E)/E-\sigma_3(O)/O .
$$

Both quotients are units with residue one. The left side reduces to $k^2=1$ modulo two, impossible. Since $S$ is a unit they cannot both vanish.

### Powers of three

Write $A=S^{[0]}$, $B=S^{[1]}$, $C=S^{[2]}$, $\sigma(\zeta)=\zeta^2$, $L=A^2-\sigma A+2$. The power sum $S_3$ belongs to $K_0$. The components of indices one and two, divided by three, give

$$
\begin{aligned}
LB-A\sigma C+AC^2+B^2C-C\sigma B&=0,\\
LC-A\sigma B+AB^2+C^2B-B\sigma C&=0 .
\end{aligned}
$$

For residues $a,b,c$, the first equation is $(a^2-a+2)b-ac+ac^2+b^2c-cb=0$, and the second interchanges $b,c$. Of the eighteen triples with nonzero sum only $(1,0,0),(2,0,0)$ work by substitution. Thus $A,L$ are units, and $B,C$ have valuation at least three because $B/\zeta,C/\zeta^2\in K_0$.

Exactly one nonzero term among $B,C$ would leave an uncancelled linear term. If both are nonzero a strict inequality of valuations is likewise impossible. Write $w=v(B)=v(C)\ge3$, a multiple of three. Put $f=A/L$ and

$$
\begin{aligned}
B&=f\sigma C+P,& P&=(C\sigma B-AC^2-B^2C)/L,\\
C&=f\sigma B+Q,& Q&=(B\sigma C-AB^2-C^2B)/L .
\end{aligned}
$$

Then $v(P),v(Q)\ge2w$ and $B-f\sigma(f)\sigma^2 B=P+f\sigma Q$. The right side has valuation at least $w+4$ when $w\ge6$. When $w=3$, note $f\equiv-1\pmod\pi$ in both residue cases. As $\sigma\pi/\pi\equiv-1\pmod\pi$, we have $\sigma B\equiv-B$, $\sigma C\equiv-C\pmod{\pi^4}$ and then $B\equiv C\pmod{\pi^4}$. Thus $P\equiv Q\pmod{\pi^7}$. Also $\sigma Q\equiv Q\pmod{\pi^7}$ since its possible leading term in degree six is even. This gives the extra cancellation $P+f\sigma Q\equiv0\pmod{\pi^7}$. In either case

$$
B/\sigma^2 B\equiv f\sigma(f)\pmod{\pi^4}.
$$

Both sides lie in $K_0$, so the congruence holds modulo $\delta^2$. There $3\equiv0$ and $\sigma\delta\equiv-\delta$, hence $f\sigma(f)\equiv1$ by expansion through the linear term. But $B=\zeta\delta^{w/3}u$ with $u$ a unit of $K_0$. We have

$$
(\sigma^2\delta)/\delta=1+y+y^2+y^3\equiv1\pmod{\delta^2},\qquad
\sigma^2 u\equiv u\pmod{\delta^2}.
$$

Thus $B/\sigma^2 B\equiv y^{-1}\equiv1-\delta\pmod{\delta^2}$, a contradiction.

### The odd prime powers in dimension six

Here $k=7$ and the ball has 42 points. Any prime-power vanishing sum has length divisible by the underlying prime, so the only relevant odd primes are three and seven. The following table gives all representatives up to coordinate permutation and multiplication by a unit. Only the six coordinate labels are listed. The origin has its own zero label.

| Order | Representatives | Labelled zeros |
|---:|---|---:|
| 3 | 0, 1, 1, 1, 1, 2 | 60 |
| 9 | 1, 2, 4, 5, 7, 8 or 1, 3, 4, 6, 6, 7 | 1440 |
| 27 | 1, 10, 15, 19, 21, 24 | 4320 |
| 7 | 1, 2, 3, 4, 5, 6 | 720 |

Suppose $p=3$, $e\ge4$, $m=3^{e-1}$. The labels prime to three form one or two complete triangles $\{r,r+m,r+2m\}$ by the theorem. Divide the remaining labels by three to obtain a list $T_0$ modulo $m$, including zero. In a triangle both the single sum and the pair symmetric sum vanish at the root, while the full product corresponds to $r$ at order $m$. Thus the singles and distinct-index triples of $T_0$, with one representative per triangle adjoined, vanish at a primitive $m$-th root. Projecting modulo $M=m/3\ge9$ makes every count divisible by three. Two triangles would leave just zero and two units in this list, impossible.

With one triangle the singles and triples of $T_0$ are the eight subset sums of three labels besides the origin. Together with $r$ they occupy at most three residues, one of them $r$. At least one of the three labels is a unit. If one label is zero modulo $M$, all subset counts are even, so every occupied residue other than $r$ requires at least six terms. There can be at most two positions. Adding any second nonzero label to the two-element set consisting of zero and the unit would enlarge it since no nonzero translation fixes a two-set in an odd group. The only remaining counts would be four and four, incompatible with the extra term. If all three labels are nonzero, start with the unit. The first two steps give at least three positions. To keep just three, the third translation must stabilize that set, making it a coset of a subgroup of order three. It contains zero and a unit, impossible for $M\ge9$.

At seven the ball counts reduced modulo seven are either equal at order seven or multiples of seven at higher orders. Their first five positive moments vanish in the field. For the labels write $P_j=\sum_i a_i^j$. Taking moments of the singles and triples and multiplying by six gives

$$
0=6P_j+\sum_{a+b+c=j}\binom{j}{a,b,c}P_aP_bP_c
-3\sum_{a+b=j}\binom ja2^aP_aP_b+2\cdot3^jP_j.
$$

As $P_0=0$ in the field, the linear coefficient $6+2\cdot3^j$ vanishes only at four among the first five indices. It follows successively that $P_1,P_2,P_3,P_5$ vanish. Among 924 sorted six-label multisets only all zeros and $1,\ldots,6$ meet these tests. Primitivity excludes all zeros, and the other choice gives six occurrences per ball residue, excluding higher order.

For each remaining order $p^e$ enumerate sorted six-tuples with a unit. Count the 42 labels of singles and triples after adding the origin. Equality of counts under a shift by $p^{e-1}$ is precisely cyclotomic divisibility. Sum the distinct permutation counts and minimize each sorted tuple over the unit action. The numbers tested at orders $3,9,27,7$ are $27,2975,903189,923$ respectively. This proves the table.

### Limits of iteration

The first-layer assertion need not persist one digit deeper. At order 16 take the labels $0,1,9,2,14,7,15$ including the origin. The ball counts are two repetitions of $4,4,3,1,1,1,3,4$, but after cancelling opposite pairs the single labels occupy residues zero and two modulo four. At order 27 take $0,3,6,12,8,17,26$. The counts repeat $1,2,2,1,1,2,1,1,3$ three times, while cancellation of triangles leaves residues zero, three and six modulo nine. These are statements about character zeros. Separate zeros at the different primes are insufficient to establish the existence of a tiling.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
