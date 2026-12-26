# Two-step displacements for triple errors

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-061 · First edition

## Abstract

For one-sided triple errors in dimension at least sixteen, any translation-invariant probability on tilings is supported on configurations with two possible shapes of the compensation groups in each direction.

## Setting and related work

Wei and Schwartz study one-sided limited-magnitude error balls. Here we count at centres and at displaced lattice points without a lattice assumption.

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

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
