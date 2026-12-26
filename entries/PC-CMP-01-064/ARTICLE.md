# All centre sets at the binary Golay length

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-064 · First edition

## Abstract

In dimension 23 all one-sided triple-error tilings arise by restoring a bit of a projected binary Golay code as a function of the integer coordinate sum. We count sets and translation classes subject to any prescribed subgroup of periods.

## Setting and related work

We use the Golay lift of Wei and Schwartz and unrestricted binary uniqueness of Delsarte and Goethals. The polynomial generator and its reciprocal are related by reversing the 23 coordinates. See Bazlov for the generator and Weisstein for the classical Mathieu group order.

## Contents

- [Local structure for one-sided triple errors](#local-structure-for-one-sided-triple-errors)
- [Normal layers and a binary code](#normal-layers-and-a-binary-code)
- [Pointwise rigidity at length 23](#pointwise-rigidity-at-length-23)
- [A direct count of the Golay coordinate group](#a-direct-count-of-the-golay-coordinate-group)
- [All tilings in dimension 23](#all-tilings-in-dimension-23)

## Local structure for one-sided triple errors

Put $k=n+1$, $I=\{0,\ldots,n\}$, $e_0=0$ and let $e_1,\ldots,e_n$ be the standard basis. Write $e_A=\sum_{i\in A}e_i$. The ball $V$ of all binary vectors of weight at most three consists uniquely of singles and triples of distinct labels in $I$. Thus $N=|V|=k+\binom k3$. Suppose $C+V$ covers $\mathbb Z^n$ exactly once and write $f=1_C$. Distinct centres cannot differ by an element of $V-V$. For $P_\pm f(x)=\sum_{v\in V}f(x\pm v)$ we have $P_-f=1$ and $P_+f\le1$. Commutation gives $P_-(1-P_+f)=0$, so $P_+f=1$ since $0\in V$.

For each centre $c$, define $P_i(c),Q_i(c)\subseteq[n]$ of size at most three by

$$
c+2e_i-e_{P_i(c)}\in C,\qquad c-2e_i+e_{Q_i(c)}\in C.
$$

Both are unique by coverage, empty for $i=0$, and exclude $i$ by the difference condition. For the first neighbour $d$ we have $Q_i(d)=P_i(c)$. A direction is **normal** if all its sets are empty, or if for one axis $l$ the sets for $0,l$ are empty and all others equal $\{l\}$. The latter configuration is called a switch.

**Invariant-measure theorem.** For $k\ge17$ both directions are normal at every centre almost surely under any translation-invariant probability on tilings.

Such probabilities exist whenever a tiling exists. Average the point masses at its translates in expanding cubes and take a weak limit along a subsequence. The tiling space is closed in the compact binary product space, and the relative boundary tends to zero. Mix the probability equally with its reflection, which is still supported on tilings by reverse coverage. A null event for the mixture is null for the original probability. Use

$$
[g]=N\,\mathbb E g(0),\qquad \langle g\rangle=[fg].
$$

Since $[f]=1$ the second is conditional expectation at a centre. A finite count of labelled configurations is unchanged if each is counted at its other endpoint. Split by displacement and apply invariance separately. Write $m_H=\#\{i:P_i=H\}$, $p=m_\varnothing$ and $D_h=\langle\sum_{|H|=h}m_H\rangle$. Reflection gives identical statistics for $Q$. For $H\ne\varnothing$ we have $m_H\le k-1-|H|$.

### A directed graph at a lattice point

Let $F(x)=\sum_{i\in I}f(x+e_i)\in\{0,1\}$. A label $i$ is active if $x-e_i+e_{A_i}\in C$ with $A_i$ a pair in $I\setminus\{i\}$. Such a pair is unique by the difference condition. Draw the arrows from $i$ to its pair. Any two active labels $i,j$ have at least one arrow between them, since otherwise the corresponding centres differ by two sums each with at most three distinct labels. They are different centres since the negative coordinate identifies the tail, with no negative coordinate for tail zero. A sole arrow cannot point to zero, since repeating the zero label still gives a forbidden difference. Thus the active count $W$ satisfies $\binom W2\le2W$.

If $x+e_l=c\in C$, only $l\ne0$ can be active, again by forbidden differences. It is active precisely for $|Q_l(c)|=1,2$, adjoining zero to a singleton. Counting labelled incidences gives

$$
[F]=k,\quad [W]=k\binom{k-1}2=3(N-k),\quad [FW]=D_1+D_2.
$$

Let $M$ count ordered mutually adjacent active pairs, and $S$ count unordered active pairs with just one arrow. Use $w(w-1)\ge4w-6$ for integers $w$ where $F=0$, and $W(W-1)=0$ where $F=1$. This gives

$$
[M]+2[S]\ge k(k-1)(k-2)-4(D_1+D_2).
$$

### Mutual arrows

Let $B$ be the conditional mean number of ordered pairs $i\ne j$ missing the centre $y=c+2e_i-2e_j$. Move to $d=c+2e_i-e_{P_i(c)}$. The pair is missing exactly when $Q_j(d)\ne Q_i(d)$. Count at $d$, reflect, and distribute the $p(k-p)$ term to get

$$
B=\left\langle\sum_H m_H(k-m_H)\right\rangle
=\left\langle\sum_{H\ne\varnothing}m_H(k-m_H+p)\right\rangle.
$$

Write $A_i=\{j,a\}$ and $A_j=\{i,b\}$. The first centre is $c=x-e_i+e_j+e_a$ and the other is $y-e_a+e_b$, with $a,b$ outside $\{i,j\}$. If $y$ is a centre exactly the $k-2$ choices $a=b$ work. For missing pairs let $E$ be the conditional mean total number of choices. Then

$$
[M]=(k-2)(k(k-1)-B)+E.
$$

At a missing $y$ represent each centre $y+e_b-e_a$ by $b\to a$. Edges cannot have a common head or a common tail. Each two must join end to end or their difference is forbidden. They cannot join only at zero. Consequently there are at most three edges, with equality possible only for a directed triangle.

A singleton $P_i(c)=\{l\}$ marks two missing pairs $j=0,l$, since $y=d\pm e_l$. Likewise $Q_j(c)=\{r\}$ marks $i=0,r$. Overlap requires $l=j,r=i$ with both indices nonzero, and then the two compensating centres differ by $e_i+e_j$. Thus the marked pairs have mean count $4D_1$.

For $j=l$ the edge $l\to0$ is present, but a permissible extra edge must avoid $l$ and cannot join only at zero. For $j=0$ the edge $0\to l$ is present, leaving at most one extra edge $l\to a$ and requiring $P_l(d)=\{a\}$. Now $Q_i(d)=\{l\}$ forces $i\notin P_l(d)$, since otherwise the two neighbours of $d$ would differ up to sign by $e_i+e_l-e_{P_l(d)\setminus\{i\}}$. Thus a full singleton group of size $k-2$ in $Q$ forces $P_l(d)=\varnothing$, and conversely with the directions exchanged. Put

$$
Z=\left\langle\sum_{|H|=1,\ m_H<k-2}m_H\right\rangle.
$$

Charging extras at $d$ by their index $i$ and using reflection, we get $E\le3(B-4D_1)+2Z$.

### Single arrows

For the sole arrow $i\to j$ put $A_i=\{j,b\}$ and $T=\{i\}\cup A_j$. Thus $j\ne0$, $|T|=3$, $j\notin T$. Write

$$
\begin{aligned}
c&=x-e_i+e_j+e_b,\qquad H=Q_j(c),\qquad d=c-2e_j+e_H,\\
z&=x-e_j+e_{A_j}=d-e_H-e_b+e_T .
\end{aligned}
$$

Given $d,H,j,b$, reverse coverage gives at most one $T$, then $i\in T\setminus\{b\}$. The label zero may occur in $T$ or as $b$, never in $H$.

* For $H=\varnothing$ a single already covers the point, preventing a triple.
* For $H=\{l\}$ a single suffices if $b=0$. If $b\notin\{0,j,l\}$ then $T=\{0,l,b\}$, giving at most two choices. If $b=l$ there are at most three. These require $Q_l(d)\ne\varnothing$ since $d-2e_l+e_T$ is a centre. Hence the group $P_j(d)=\{l\}$ is incomplete.
* For $|H|=2$, if $b\notin H$ we must have $T=H\cup\{b\}$ and there are at most two choices. Each $b\in H$ contributes at most three.
* For $|H|=3$ allow three choices for every $b\ne j$.

Consequently

$$
[S]\le2(k-3)D_1+3Z+2kD_2+3(k-1)D_3.
$$

Combining the incidence estimates, with $a=k-5$, gives

$$
a B\le4aD_1+8Z+(4k+4)D_2+(6k-6)D_3.
$$

Equivalently $\langle G\rangle\le0$ for

$$
G=\sum_{H\ne\varnothing}m_H\{a(k-m_H+p)-w(|H|,m_H)\},
$$

$$
w(1,m)=4a+8\,1_{\{m<k-2\}},\quad
w(2,m)=4a+24,\quad w(3,m)=6a+24.
$$

### Exceptional centres and their neighbours

Normal groups give $G=0$. Call the positive direction exceptional if there is a full singleton group for $l$ but $P_l(c)$ is nonempty. Then $p=1$ and the other nonempty group has size one. Hence

$$
G\ge -a(k-2)+ak-6a-24=-4k-4 .
$$

Call the remaining deviations ordinary. Write $u$ for the conditional probability of an exception and $v$ for the conditional mean of $(k-p)$ restricted by the indicator of an ordinary deviation. The same numbers apply in the opposite direction.

For every exception and every actual $i\ne l$ take $d=c+2e_i-e_l$, so $Q_i(d)=\{l\}$. If that group is incomplete, record $(d,i)$, which determines $c$. Otherwise $P_l(d)=\varnothing$ by compatibility. Record $(b,i)$ at the centre $b=d+2e_l$. Now $b-2e_i=c+e_l$ is not a centre. A singleton $Q_i(b)=\{r\}$ would give the forbidden neighbour $c+e_l+e_r$ for $r\ne l$, or the impossible centre $c+2e_l$ for $r=l$. Thus this record has compensation size two or three, and unique coverage of $b-2e_i$ recovers $c,l$. The record types are disjoint. A normal negative direction receives none, an exceptional one receives at most one and an ordinary deviation receives at most its number of nonempty indices. Therefore

$$
(k-2)u\le v+u .
$$

It suffices to bound $G\ge b_k(k-p)$ on ordinary deviations with $b_k(k-3)>4k+4$. Indeed $b_k(k-3)u\le b_k v\le(4k+4)u$ then forces $u=v=0$. Reflection and the countable intersection over all sites finish the measure argument.

### Large parameters

For $k\ge28$ take $b_k=6$. Let $k-s$ be the largest nonempty group size in an ordinary deviation, so $s\ge3$. For $s\ge8$ each unit contributes at least $3a-24>6$. For $3\le s\le7$ bound the largest group's weight by $ra+24$, taking $r=4$ if $s=3$ and $r=6$ otherwise, since triples have size at most $k-4$. The other nonempty groups have total size $s-p$, bounding each size. Substitution gives

$$
G\ge a\{(k-s)(2s-r)+(s-p)(2p-6)\}-24(k-p).
$$

The braces are at least $2k-20$ by using $-4(s-1)$ for the second term and checking the five values of $s$. Finally

$$
(k-5)(2k-20)-30(k-1)=2(k-28)^2+52(k-28)+18>0 .
$$

This proves the stated bound and $6(k-3)>4k+4$.

### The finite interval from 17 to 27

We sharpen the weights while retaining $\langle G\rangle\le0$. With $s=k-m$, use

$$
\begin{aligned}
w(1,m)&=4a+2\,1_{\{s\ge3\}}+6\,1_{\{s\ge4\}},\\
w(2,m)&=4a+19-12\,1_{\{s=3\}},\\
w(3,m)&=\min(6(k-1),8s).
\end{aligned}
$$

For mutual arrows mark three additional pairs $j=0,l,r$ for each $P_i(c)=H=\{l,r\}$. All are missing since $y=d+e_H-2e_j$ conflicts with $d$. These marks are disjoint from the forward singleton marks. Overlap with a backward singleton would require $j\in H,\ Q_j(c)=\{i\}$, making two centres differ by $e_i+e_j-e_{H\setminus\{j\}}$. For $j=l$ we already have $l\to r$, leaving at most one allowed edge, starting at $r$, since it must avoid $l$. Exchange $r,l$ for the other case. For $j=0$ a permissible edge $b\to a'$ must start in $H$, since otherwise the centre conflicts with $d$. This gives at most two. Thus nine potential extras reduce to four, saving $5D_2$. No further deduction is made for reversed pairs.

For a single arrow set $U=\{t:P_t(d)=H\}$, so $j\in U$ and $|U|=k-s$. For $h=|H|\le2$ with $b\in H$, or $h=3$ with $b\in U$, we have

$$
T\cap(U\cup\{b\})=\varnothing .
$$

Indeed if $b\in T$, the difference $z-d=e_{T\setminus\{b\}}-e_H$ is forbidden and nonzero, since in the first case $H$ contains $b$ and in the second it contains three actual coordinates. If $t\in U\cap T$, the centre $d+2e_t-e_H$ differs from $z$ by $e_t+e_b-e_{T\setminus\{t\}}$, again forbidden and nonzero since $b\notin T$.

For $h\le2$ and $s=3$, there is no triple left for $b\in H$. This removes the three extra choices for a singleton and six for a pair. The single-arrow bound is doubled in the incidence inequality. For $h=3$ fix $d,H,j$. Distinct usable $b,b'\in U$ must have disjoint $T,T'$, since an intersection makes $e_T-e_{T'}-e_b+e_{b'}$ a forbidden nonzero difference. Thus there are at most $s/3$ usable labels inside $U$ and at most $s$ outside it. Each gives at most three choices of $i$. Doubling gives $8s$. This proves all three weight bounds.

The exceptional lower bound and the neighbour argument remain valid. For ordinary deviations all group sizes are at most $k-3$. Put $L_0=0$ and compute

$$
L_d=\min_{\substack{1\le h\le3\\1\le m\le\min(d,k-3,k-1-h)}}
\{L_{d-m}+m(a(k-m)-w(h,m))\}.
$$

Then $G\ge b_k(k-p)$ for $b_k=\min_{1\le p<k}(ap+L_{k-p}/(k-p))$. The recursion permits all group sizes and types independently, hence gives a lower bound even when some partitions cannot occur. The values are

| $k$ | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---:|---:|---:|---:|---:|---:|
| $b_k$ | 47/8 | 133/17 | 88/9 | 223/19 | 137/10 | 47/3 |

| $k$ | 23 | 24 | 25 | 26 | 27 |
|---|---:|---:|---:|---:|---:|
| $b_k$ | 194/11 | 451/23 | 259/12 | 589/25 | 332/13 |

Each satisfies $b_k(k-3)>4k+4$. This completes the invariant-measure theorem. The argument alone gives no information about a deviation that disappears under every translation average.

## Normal layers and a binary code

Suppose a tiling is normal in both directions at every centre. Write $s_l(x)=\sum_{j\ne l}x_j$, summing over actual indices. On a nonconstant parity class $\alpha+2\mathbb Z^n$ there is a step of length two between a centre and a noncentre by connectivity. After reflection if necessary take $c\in C$ with $c+2e_i\notin C$. There is a positive switch along some $l\ne i$, giving

$$
d_j=c+2e_j-e_l\in C\quad(1\le j\le n,\ j\ne l).
$$

Both $P_l(c)$ and $Q_l(c)$ are empty by normality and compatibility. Each $d_j$ has a negative switch along $l$, so also has both compensations at $l$ empty. Hence $c\pm2e_l$ have the same positive switch, using $d_j\pm2e_l$ as their compensated neighbours. Also for actual $j,h\ne l$,

$$
c'=d_j-2e_h+e_l=c+2(e_j-e_h)\in C,\qquad P_h(c')=\{l\}.
$$

These steps generate $2\ker s_l$ in the integer lattice. Thus the entire layer $s_l=s_l(c)$ in this parity class has a positive switch and the layer two higher is empty. For the class $\alpha^l$ obtained by flipping bit $l$, the latter layer has negative switches, and the former is empty. The argument reverses for a negative switch.

There is only one switching axis in a given parity class. For $l\ne r$, changing coordinates $r,l$ by even amounts adjusts $s_l,s_r$ independently to any values of the required parities. Thus a full layer for one axis would meet an empty layer for the other. The indicator in this class depends only on $s_l$. Indeed a change along $2e_l$ is impossible. If the endpoints of a step $2(e_j-e_h)$ differ in value, one of its two constituent steps changes value. The full or empty layer forced at that endpoint contains both endpoints of the original step, a contradiction.

Write the layer values as $g_\alpha(s)$. The partner is nonconstant with the same axis. At most one partner can have value one at a given $s$, by exclusion at distance one. If one has value one, moving up or down two either preserves it or forces the partner to have value one there. Induction gives

$$
g_\alpha(s)+g_{\alpha^l}(s)=1\qquad(s\equiv s_l(\alpha)\pmod2).
$$

### Freezing a layer in every pair

A word occurs if its parity class contains a centre. For a received parity word $\beta$ take all occurring words $\alpha$ at Hamming distance at most three, and write $E(\alpha,\beta)$ for the binary integer vector on their differences. For every $y$ of parity $\beta$,

$$
\sum_{\alpha\ {\rm candidate}} f(y-E(\alpha,\beta))=1.
$$

A full candidate excludes every other one. Two nonconstant candidates with different axes can be made simultaneously occupied by the independent adjustment just described, including the fixed offsets in the formula. Hence the remaining case has one common axis $l$. A candidate differing from $\beta$ in at most two positions off $l$ brings along its partner, exhausting the sum by complementarity. Otherwise all candidates differ in exactly three positions off $l$ and are evaluated at the common parameter $s_l(y)-3$. This parameter ranges through all integers of its parity.

For each $l$ choose one representative of each parity of sums. Keep the full classes and exactly the words whose nonconstant layer function equals one at the appropriate representative. In the partner case exactly one is kept. In the remaining case the common parameter can be set to that representative, again retaining exactly one candidate. This yields a binary perfect code of radius three. There was no assumed bound on the number of candidates.

## Pointwise rigidity at length 23

Now $k=24$ and $N=2048$. Let $D$ indicate centres where at least one direction fails to be normal. Write $Y$ for the space of tilings with $D$ identically zero. **We prove that every tiling belongs to $Y$.** The proof retains the translation differences in the incidence counts, since a translation average alone could miss a sparse set of exceptions.

A local function depends only on a fixed finite neighbourhood of the observation point. Extend centre readings by zero off the centres. Let $S_l,T_l$ indicate normal switches along $l$ in the positive and negative directions respectively, requiring normality only on the indicated side. Set $X^v g(x)=g(x+v)$. Reflection $\mathcal R$ about the observation point interchanges $S_l,T_l$, fixes $f$ and sends $X^v$ to $X^{-v}$ under conjugation.

Let $\mathcal B$ be the translation- and reflection-invariant vector space of local real functions vanishing on $Y$, and $\mathfrak m$ the ideal of real Laurent polynomials vanishing at $\mathbf1$. Use

$$
\mathcal L=\mathfrak m\mathcal B+\mathfrak m f+
\sum_l(\mathfrak m S_l+\mathfrak m T_l).
$$

Write $g\doteq h$ when $g-h\in\mathcal L$, and $g\preceq h$ when $h-g$ is the sum of a nonnegative local function and a member of $\mathcal L$. These relations allow addition, reflection and nonnegative scalar multiplication. We never multiply a relation by an arbitrary local function.

**Rule for moving counts.** If a record indicator restricts on $Y$ to a linear combination of $f,S_l,T_l$, moving it by a fixed vector changes it by an element of $\mathcal L$. Subtract the combination and the residual function is in $\mathcal B$. First split by any labels needed to fix the displacement. In particular a reading of a single complete directional grouping at a centre qualifies. A joint reading of two directions requires separate justification.

### A test tiling for each axis

In $Y$ the propagation argument gives $T_l=X^{-2e_i+e_l}S_l$ for any actual $i\ne l$ and $(X^{2v}-1)S_l=0$ for $v\in\ker s_l$. We also need a member of $Y$ where $S_l$ is nonzero, supported on $s_l=0$, and all other positive switches vanish.

Use the binary Golay code containing zero. For a direct construction take the multiples of

$$
X^{11}+X^9+X^7+X^6+X^5+X+1
$$

of degree below 23 over $\mathbb F_2$, including zero. The polynomial is the reciprocal of the generator given by Bazlov. Enumerating the span of its twelve shifts gives 4096 words with least positive weight seven. The radius-three balls are disjoint and their sizes sum to $2^{23}$. This is the perfect code used in the lift of Wei and Schwartz.

Delete bit $l$ to give a projection $P$ with missing bit function $b$. For $x$ whose projection modulo two is $p\in P$ require

$$
x_l\equiv b(p)+\eta(s_l(x))\pmod2 .
$$

Any binary sequence on the integers works. The projected minimum distance is at least six. For a received projection with a candidate at distance at most two, this candidate is unique within three, and the choice of zero or one error in bit $l$ gives unique coverage. Otherwise complete the received projection with each bit. Binary perfection gives exactly two projections at distance three with opposite restored bits. Both subtract three from the sum, so the same sequence bit modifies both. Exactly one covers.

The directions are normal because a change of two in another coordinate either preserves the required bit or flips it simultaneously for all those coordinates. Moving by two along $l$ preserves it. Choose $\eta(t)=1$ for even $t\ge2$ and zero otherwise. Positive switches occur only at $s_l=0$, including the origin. Periodically extend longer and longer central segments of this sequence with even periods. The resulting tilings have full-rank periods and converge pointwise to the test tiling.

### Eliminating translation differences

**Lemma.** If $E\in\mathcal L$ and $E\ge D$ pointwise, then $D=0$ on every tiling.

Average $E$ and its representation with their reflections, retaining the lower bound. For $A^\vee(X)=A(X^{-1})$ we obtain modulo $\mathfrak m\mathcal B$

$$
E\equiv P f+\sum_l(A_l S_l+A_l^\vee T_l)
\equiv P f+\sum_l p_l S_l,
\qquad p_l=A_l+X^{-2e_i+e_l}A_l^\vee,
$$

where $P,A_l\in\mathfrak m$ and $i\ne l$ can be chosen separately for each $l$. The second substitution is valid since the difference in the switch identity vanishes on $Y$ and its multiplier is in $\mathfrak m$. Each $p_l$ and all its first derivatives vanish at $\mathbf1$. The two derivatives of $A_l$ and its reciprocal cancel, and differentiating the monomial leaves a factor $A_l^\vee(\mathbf1)=0$.

Set $K=\sum_{v\in V}X^v$. Then $Kf=1$ kills the $P f$ term after multiplication by $K$. Every member of $\mathcal L$ sums to zero over any full-rank period cell, being a sum of translation differences. Thus $E\ge0$ vanishes pointwise on each such tiling and by locality on every test tiling. On the test for $l$ only $Kp_l S_l=0$ remains after multiplication.

Quotient the test tiling by $2\ker s_l$. Each fibre of $s_l$ in this quotient has $2^{22}$ elements since the kernel has rank 22 and is a direct summand. Summing over fibres sends translates to shifts in one variable by the substitution $\pi_l(X^v)=z^{s_l(v)}$. It sends $S_l$ to a nonzero mass at zero. Distinct translates of that mass are independent, giving $\pi_l(K)\pi_l(p_l)=0$. Since $\pi_l(K)(1)=2048$, we obtain $\pi_l(p_l)=0$.

An integral basis of $\ker s_l$ is $\mathcal T_l=\{e_l\}\cup\{e_j-e_i:j\notin\{l,i\},\ j\ne0\}$. Adjoin $e_i$ to get an integral basis of the lattice. Set the variables corresponding to the kernel basis successively to one and telescope. The final term is zero by $\pi_l(p_l)=0$. Division by each variable minus one works also for negative powers. Thus

$$
p_l=\sum_{v\in\mathcal T_l}(X^v-1)q_{lv},\qquad q_{lv}\in\mathfrak m.
$$

Indeed the partial derivatives in these new coordinates also vanish at $\mathbf1$, giving $q_{lv}(\mathbf1)=0$ individually. Put $U=\prod_l\prod_{v\in\mathcal T_l}(1+X^v)$. After multiplication by $UK$, each switch term has a factor $(X^{2v}-1)S_l\in\mathcal B$ and retains a factor $q_{lv}\in\mathfrak m$. The coefficients of $UK$ are nonnegative and its constant term is at least one. For finitely many $b_j\in\mathcal B$ and shifts $w_j$ we have

$$
D\le E\le UK E=\sum_j(X^{w_j}-1)b_j .
$$

For each $j$ some $C_j,r_j$ satisfy $|b_j(x)|\le C_j\sum_{\|v\|_1\le r_j}D(x+v)$. Otherwise centre counterexamples at the origin with arbitrarily large deviation-free neighbourhoods. A convergent subsequence gives a tiling in $Y$ with nonzero $b_j$ at the origin, impossible since local functions take finitely many values.

Use $\rho(x)=\exp(-\delta\|x\|_1)$ with $\delta>0$. Sum the inequality with this weight, changing variables in the differences. The sums converge absolutely. With $A=\sum_x\rho(x)D(x)$ we obtain

$$
A\le A\sum_j (e^{\delta\|w_j\|_1}-1)C_j
                  \sum_{\|v\|_1\le r_j}e^{\delta\|v\|_1}.
$$

The multiplier tends to zero as $\delta$ decreases to zero. One sufficiently small positive choice forces $A=0$, proving the lemma.

### Moving the records individually

Use superscripts $+,-$ for the $P,Q$ groupings. Write $d_h^\pm$ for their numbers of labels with compensation size $h$, and $z^\pm$ for the number in singleton groups smaller than 22. Keep $F,W,M,S$ as above. In this section $B$ is the actual missing-pair count at a centre and $B_0$ its total of extra edges, both zero off centres.

The functions $F,W$ are finite sums of translates of $f$. When $F=1$, the product $FW$ can be read at the unique single centre using $Q$ alone. Thus

$$
F\doteq kf,\quad W\doteq3(N-k)f,\quad FW\doteq d_1^-+d_2^-,\quad 1\doteq Nf .
$$

Using $W(W-1)\ge4W-6-4FW+6F$ gives

$$
k(k-1)(k-2)f-4(d_1^-+d_2^-)\preceq M+2S.
$$

For a mutual record at $c$ we must justify the move from $x=c+e_i-e_j-e_a$ for fixed $i,j,a,b$. On $Y$ the missing pairs are precisely the disjoint possibilities

$$
P_i(c)=\{l\},\quad j\in\{0,l\},
\qquad\text{or}\qquad Q_j(c)=\{r\},\quad i\in\{0,r\}.
$$

Sufficiency and disjointness follow from the singleton marks. For necessity, if $P_i(c)=\{l\}$ then $d=c+2e_i-e_l$ switches negatively along $l$, so every $j\notin\{0,l\}$ gives a centre $y$. Otherwise $d=c+2e_i$ and $Q_i(d)=\varnothing$. A missing pair requires $Q_j(d)=\{r\}$ and $i\in\{0,r\}$. If $i=r$, negative switching is unchanged along $2e_r$, and if $i=0$ we already have $d=c$.

There are no extra edges at the marked pairs on $Y$ because such an edge requires an incomplete group. At a present pair exactly $a=b$ works. Each fixed mutual record thus restricts to zero or $f$ minus the corresponding switch indicators. Moving is legitimate and gives

$$
M\doteq(k-2)(k(k-1)f-B)+B_0,\qquad
B\doteq\sum_H m_H^-(k-m_H^-).
$$

For the second relation count at $d=c+2e_i-e_{P_i(c)}$, where $Q_i(d)$ determines $c$ and $Q_i(d)\ne Q_j(d)$ detects absence. This uses just one direction. Reflection fixes $B$ by swapping $i,j$. In arbitrary tilings the two singleton marks are disjoint. Move only the upper bound on their extra edges from the opposite incomplete group, a single-direction reading. Use three edges at every remaining missing pair. Hence

$$
B_0\preceq3B-6(d_1^++d_1^-)+z^++z^- .
$$

For single arrows count at $d$ in the earlier notation for $c,j,H,b,T,z$. On $Y$ the empty group gives none. If $P_j(d)=\{l\}$ precisely $b\notin\{0,j,l\}$, $T=\{0,l,b\}$, $i\in\{0,l\}$ work. Then $z=d$, the other centre is $d+2e_j-e_l$, and the extra case $b=l$ is excluded by fullness. A fixed record therefore restricts to zero or $S_l$. Using the disjointness argument for triples and the saving for full pairs, with $s_H=24-m_H^+$, gives

$$
\begin{aligned}
S\preceq{}&42d_1^++3z^+\\
&+\sum_{|H|=2}m_H^+(48-6\,1_{\{s_H=3\}})\\
&+\sum_{|H|=3}m_H^+\min(69,4s_H).
\end{aligned}
$$

### Strict local margin

For either direction form $G^\pm$ from its own grouping as above with $a=19$ and the following weights. Here we omit the extra saving from marking two-element compensations in the mutual count.

$$
w(1,m)=76+8\,1_{\{m<22\}},\quad
w(2,m)=100-12\,1_{\{m=21\}},\quad
w(3,m)=\min(138,8(24-m)).
$$

Cancelling the common term in the incidence bounds leaves $19B$ bounded in the preorder by $-6(d_1^++d_1^-)+z^++z^-+4(d_1^-+d_2^-)$ plus twice the displayed bound for $S$. Add the reflected inequality, substitute the two grouping expressions for $B$ and distribute the empty-group contribution. This gives $G^++G^-\preceq0$ with exactly the weights above.

Write $U^\pm$ for exception indicators and $V^\pm$ for the number of nonempty indices on ordinary deviations, zero elsewhere. An exception gives at least $-22\cdot19+24\cdot19-138=-100$. On ordinary deviations $G^\pm\ge15V^\pm$. To check this use the preceding group recursion with the present weights, $m\le\min(d,21,23-h)$. The entries $L_1,\ldots,L_{23}$ in order are

$$
\begin{array}{rrrrrrrr}
299&560&783&968&1115&1224&1309&1408\\
1485&1540&1573&1536&1417&1260&1065&832\\
561&252&-95&-480&-651&-352&-91
\end{array}
$$

They give $L_d+19d(24-d)-15d\ge1$. The program independently compares the bounds over 5759 partitions. Put $U_0=U^++U^-$ and $V_0=V^++V^-$. Every outgoing exception record in the neighbour argument vanishes on $Y$, so it may be moved with its labels fixed. Adding the two directions gives

$$
15V_0-100U_0\preceq0,\qquad21U_0-V_0\preceq0.
$$

Adding five times the second inequality to the first gives $D\le10V_0+5U_0\preceq0$. By definition some $E\in\mathcal L$ satisfies $E\ge D$. The lemma now excludes all deviations, including those of zero density.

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

## All tilings in dimension 23

Let $A$ be any translate of a coordinate permutation of the binary Golay code. A hat denotes deletion of coordinate $l$, and a bar denotes reduction modulo two. Write $P=\widehat A$ and $b:P\to\mathbb F_2$ for the missing bit. The complete family is

$$
C(A,l,\eta)=
\{x:\overline{\widehat x}\in P,\quad
\bar x_l=b(\overline{\widehat x})+\eta(s_l(x))\},
\qquad\eta:\mathbb Z\to\mathbb F_2 .
$$

Every sequence works by the coverage argument for the test tiling. A sequence constant separately on even and odd integers gives an ordinary binary lift. In all other cases both $l$ and $P$ are uniquely determined by the centre set.

### A single axis suffices

Pointwise rigidity allows freezing in the given tiling. The resulting perfect code $A$ has 4096 words and minimum distance at least seven. By Delsarte and Goethals it is an affine image of the indicated kind, so $G_0=A-A$ is linear. If a retained word $a$ varies along $l$, the partner $a+\bar e_l$ occurs. For every weight-seven word $u\in G_0$ containing $l$, this partner is at distance six from $a+u$. A received word halfway between the two has both as candidates. Hence $a+u$ also varies along $l$. Iteration reaches the whole coset $a+H_l$ with

$$
H_l=\langle u\in G_0:\operatorname{wt}(u)=7,\ u_l=1\rangle
=\{u\in G_0:\textstyle\sum_{i\ne l}u_i=0\pmod2\}.
$$

Here are finite checks for the equality and the intersection argument. In the polynomial construction enumerate all twelve-bit multiplier masks. For each $l$ there are 77 weight-seven words containing $l$. Their binary rank is eleven and exactly 2048 words of $G_0$ have even weight off $l$. For each of the 253 pairs $l\ne r$ the combined generators have rank twelve. Ranks can be computed by cancelling the largest occupied bit using a previously stored row with that leading bit, storing the remainder if a new leading bit occurs. Coordinate permutations preserve these tests. Thus $H_l+H_r=G_0$ and $|H_l\cap H_r|=1024$. The two corresponding cosets inside $A$ would meet, violating uniqueness of the axis for a varying parity word. If nothing varies the original tiling is already a binary lift.

### Recovery of the sequence

The occurring classes project exactly onto $P$, since freezing retains one member of every varying pair. For every integer $z$ with $\bar z\in P$ the vertical column has precisely one occupied parity of the deleted coordinate. This follows for paired words from complementarity and for a full word from exclusion at distance one. Denote the difference between that bit and $b(\bar z)$ by $h(z)$.

Join two such projections if $z'-z$ consists of three positive units and three negative units. The coordinatewise maximum has projected distance three from each. By binary perfection and minimum projected distance six there are exactly two candidates and their restored bits are opposite. Both use all three errors outside $l$. Integer coverage therefore requires $h(z)=h(z')$.

These edges connect each fixed sum layer. The projected weight-six supports from the 77 generators span the even part of the projected difference code. At a given sum we can first align the two parities using any balanced sign assignments on the required supports. Each pair of retained coordinates lies on five of these supports, checked by counting incidences in the same list. Swapping opposite signs and subtracting the steps realizes $2(e_i-e_j)$ by two legal moves. Such differences generate the remaining even vectors of sum zero. Both parities of sums occur, and even shifts give all sums of each parity. Thus $h(z)=\eta(\sum z_i)$ as required.

A change between $t$ and $t+2$ yields a switch identifying $l$, after which the projected support is determined. If there is no such change, the bit added is $a+ct$ modulo two and gives a binary lift. The occurring words are always contained in $A\cup(A+\bar e_l)$, so every received word has at most two occurring candidates.

### Arbitrary prescribed translations

Let $P_0=P-P$, with $b_0$ the linear part of the restored bit. A direct comparison of the columns gives

$$
v\in\operatorname{Per}(C)
\iff
\overline{\widehat v}\in P_0,\quad
\eta(t+s_l(v))+\eta(t)=\bar v_l+b_0(\overline{\widehat v})\quad(t\in\mathbb Z).
$$

If the sequence has no nonzero period then no nonzero shift can complement it either, since twice that shift would be a period. The period group lies in $\ker s_l$ and contains $2\ker s_l$, so has rank 22. Periodic sequences give rank 23 since twice any positive sequence period times the lattice consists of periods. Both ranks occur. There are continuum many aperiodic sequences for a fixed projection and extension, and every orbit under translations and coordinate permutations is countable.

For the following counts keep coordinates labelled. Let $\Lambda\le\mathbb Z^{23}$ be any subgroup. Denote the family of distinct linear Golay codes by $\mathcal G$, the family of their distinct projections by $\mathcal P_l$, and set $M=\#\{G\in\mathcal G:\bar\Lambda\subseteq G\}$. For each $P_0\in\mathcal P_l$ choose one linear restored bit $b_0$.

Two extensions of the same projected coset have bit functions whose difference is constant on every edge of projected distance six, since each extension requires opposite bits on that edge. The generator test above shows these components are the two weight parities. Adding any affine function of weight parity gives another perfect code by the coverage proof. There are therefore four affine extensions per projected coset and two linear extensions per linear projection, the latter obtained by fixing the bit at zero. In particular $|\mathcal P_l|=|\mathcal G|/2$.

Reject a pair $(l,P_0)$ if $\overline{\widehat\Lambda}\not\subseteq P_0$, or if $\chi(v)=\bar v_l+b_0(\overline{\widehat v})$ is nonzero on $\Lambda\cap\ker s_l$. Put $J=K=0$ for rejected pairs. Otherwise write $s_l(\Lambda)=r\mathbb Z$, $r\ge0$. For $r=0$ put $J=K=2^{\aleph_0}$. For $r>0$ choose $v_*\in\Lambda$ of sum $r$ and put $\epsilon=\chi(v_*)$. The character factors through the sum, so all conditions reduce to

$$
\eta(t+r)=\eta(t)+\epsilon .
$$

The first $r$ bits are arbitrary. Put $a(r,\epsilon)=\#\{c\in\mathbb F_2:cr\equiv\epsilon\bmod2\}$. Subtracting the affine sequences gives $J=2^r-2a(r,\epsilon)$. Changing the chosen extension adds an affine function of the sum to the sequence and preserves the count.

The number of centre sets invariant under $\Lambda$ is

$$
N(\Lambda)=2048M+1024\sum_{l=1}^{23}\sum_{P_0\in\mathcal P_l}J(l,P_0).
$$

Each binary direction has 2048 cosets and each projection has $2^{22-12}=1024$ cosets. Nonaffine sequences specify distinct sets for a fixed extension, with axis and projected coset recoverable. This proves the formula, with cardinal addition when a term is infinite.

### Counting up to translation

Translations preserve the axis of a varying set and the direction of its projection. Translate the projected coset to $P_0$ and use the fixed $b_0$. Translations preserving $P_0$ act by a shift and a constant bit change on the sequence. Every such operation occurs. An even coordinate shift realizes sum two, and an odd projected word adjusted by even shifts realizes sum one. A unit translation along $l$ toggles the bit independently. Translation commutes with all prescribed periods.

For $r>0$ and $\epsilon=0$, let $d_j=\gcd(r,j)$ and set

$$
K=\frac1{2r}\sum_{j=0}^{r-1}2^{d_j}
 (1+1_{\{r/d_j\ {\rm even}\}})-a(r,0).
$$

A rotation by $j$ has $d_j$ cycles with one bit each. A complemented rotation fixes words only for even cycle length. The orbit-counting formula gives the average above, and each compatible affine slope contributes one orbit to remove.

For $\epsilon=1$ the words have length $2r$ with second half the complement of the first. Complementation already acts by rotation through $r$. Put $d_j=\gcd(2r,j)$ and use

$$
K=\frac1{2r}\sum_{\substack{0\le j<2r\\2r/d_j\ {\rm odd}}}2^{d_j/2}-a(r,1).
$$

Indeed a fixed word has period $d_j$, and translation by $r$ modulo $d_j$ must have order two. This holds precisely in the indicated odd case and leaves $d_j/2$ free bits. With $r=0$ each orbit is countable and the stated cardinal follows. Thus the number up to translation, for any prescribed subgroup, is

$$
N_{\rm tr}(\Lambda)=M+\sum_l\sum_{P_0\in\mathcal P_l}K(l,P_0).
$$

### Rectangular tori

For $\Lambda$ generated by $2L_i e_i$, $L_i>0$, set $g_l=\gcd_{i\ne l} L_i$. Then $r=2g_l$ and $\epsilon=0$. The group calculation gives

$$
N(\Lambda)=5\,190\,190\,950\,776\,832\,000
\left(1+\sum_l(4^{g_l-1}-1)\right).
$$

For equal half-periods $L$ the sum reduces to $23(4^{L-1}-1)$. An odd period along one coordinate is impossible. It would give a unit word in a code or projected code of minimum distance at least six, or would flip the restored bit without shifting the sum.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Yuri Bazlov. MATH32031 Coding Theory, Week 10. Golay codes and classification of perfect codes](https://personalpages.manchester.ac.uk/staff/yuri.bazlov/code/notes/lecnotes.pdf#page=102)
3. [P. Delsarte and J. M. Goethals. Unrestricted codes with the Golay parameters are unique](https://doi.org/10.1016/0012-365X(75)90047-3)
4. [Eric W. Weisstein. Mathieu Group M23. MathWorld](https://mathworld.wolfram.com/MathieuGroupM23.html)
