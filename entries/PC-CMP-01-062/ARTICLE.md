# From switching layers to binary perfect codes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-062 · First edition

## Abstract

A translational tiling by binary vectors of weight at most three exists precisely in dimensions 1, 2, 3, 4, 7 and 23. Freezing layers in one normal tiling produces a perfect binary code in the large-dimensional case.

## Setting and related work

Wei and Schwartz give the Golay construction in Example 3. Bazlov gives the binary generator. The complementary and cyclic constructions are also described by Bajnok, Berson and Just. We treat arbitrary sets of integer centres.

## Contents

- [Local structure for one-sided triple errors](#local-structure-for-one-sided-triple-errors)
- [Normal layers and a binary code](#normal-layers-and-a-binary-code)
- [One-sided balls up to the quadratic bound](#one-sided-balls-up-to-the-quadratic-bound)
- [The complete list of dimensions](#the-complete-list-of-dimensions)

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

## One-sided balls up to the quadratic bound

**Theorem.** Let $t\ge2$ and $t<n\le t^2+2t$. Write $e_A=\sum_{i\in A}e_i$ and $V=\{e_A:A\subseteq[n],\ |A|\le t\}$. Arbitrary integer translates of $V$ tile $\mathbb Z^n$ with unique coverage exactly when $n=t+1$ or $n=2t+1$.

A perfect restricted $t$-basis of size $n$ represents each element of a finite abelian group uniquely by a subset of at most $t$ distinct basis elements, including the empty sum. Mapping the unit vectors to the basis gives a homomorphism bijective on $V$, so its kernel yields a tiling. Conversely a lattice tiling gives such a basis in the quotient. This proves the same existence criterion for some abelian group in this range. In particular the intermediate interval in Question 7 of Bajnok, Berson and Just is impossible.

At $n=t+1$, use binary place values modulo $2^n-1$, yielding exactly the integers from zero through $2^n-2$. At $n=2t+1$, use $\mathbb F_2^n/\langle\mathbf1\rangle$, since exactly one of any two complementary subsets has size at most $t$. These constructions are classical and appear in the discussion before Question 6 and in Proposition 8 of Bajnok, Berson and Just. The range matters. The binary Golay example at $t=3,n=23$ in Wei and Schwartz lies beyond it.

### The interval between the two constructions

Assume $t+2\le n\le2t$ and a tiling with centre indicator $f$ and a centre at zero. Put $P_\pm f(x)=\sum_{v\in V}f(x\pm v)$. The exclusion of nonzero centre differences in $V-V$ gives $P_+f\le1$. Since $P_- f=1$ and $P_-(1-P_+f)=0$, nonnegativity and $0\in V$ imply $P_+f=1$.

For each $(t+1)$-set $A$, covering $e_A$ gives a centre $b=e_A-e_H$ with $|H|\le t$. An intersection of $H$ with $A$ would make $b$ a nonzero member of $V-V$, so $H$ is disjoint and $|H|\le n-t-1\le t-1$. For each $i$ use reverse coverage to find a centre $d=e_i+e_T$ with $|T|\le t$. If $i\in T$ choose $A$ containing $T$. Then

$$
d-b=(e_i+e_H)-e_{A\setminus T}\in V-V
$$

has entry one at $i$, impossible. Therefore $i\notin T$ and $|T|=t$ since $d$ cannot lie in $V$. Every coordinate belongs to a $(t+1)$-set $U$ with $e_U$ a centre. Two such sets differ on at most $n-t-1$ coordinates in either direction, so they must be equal. A single such set cannot cover all coordinates.

### The upper interval

Assume $2t+2\le n\le t^2+2t$ and write

$$
r=n-t-1=t+u,\qquad1\le u\le t^2-1 .
$$

Again place a centre at zero. Average $f$ over the finite group of coordinate permutations and global reflection to obtain $F$. Both orientations cover, so $P_+F=1$. Also $F\ge0$, $F(0)=1$ and $F$ vanishes on $(V-V)\setminus\{0\}$.

Denote the equation at $a$ negative units and $b$ positive units by $E_{a,b}$. Write $x_h$ for $F$ at $t+1$ negative units and $h$ positive units, with remaining entries zero. In $E_{t+1,0}$ every term increasing a negative coordinate falls in the forbidden region. In $E_{t+2,0}$ and $E_{t+2,1}$ keep only terms increasing exactly one negative coordinate and leaving the positive coordinates unchanged. Finally in $E_{h,1}$ increase $t$ zero coordinates and reflect. These choices give

$$
\begin{aligned}
1&=\sum_{h=0}^t\binom rh x_h,\\
1&\ge(t+2)\sum_{h=0}^{t-1}\binom{r-1}h x_h,\\
1&\ge(t+2)\sum_{h=1}^t\binom{r-2}{h-1}x_h,\\
0&\le x_h\le\binom{r+t-h}t^{-1}.
\end{aligned}
$$

Give the first and second inequalities the respective weights

$$
\mu=\max\left(0,\frac{r(u-t+1)}{t(t+2)u(u+1)}\right),\qquad
\nu=\frac{r(r-1)}{t(t+2)u}.
$$

Subtract the weighted sums from the equality and add back their upper bounds. The $h=t$ term cancels since $\binom{r-2}{h-1}/\binom rh=h(r-h)/(r(r-1))$. Bound only positive residual coefficients, using $[a]_+=\max(a,0)$. We obtain $1\le\nu+\mu+S$ with

$$
S=\sum_{h=0}^{t-1}A_h
\left[\frac{(t-h)(u-h)}{tu}-\mu(t+2)\frac{r-h}{r}\right]_+,
\qquad A_h=\frac{t!\,r!}{h!(r+t-h)!}.
$$

### Two geometric bounds

We have $A_{h-1}/A_h=h/(r+t-h+1)$. For $u\ge t-1$ put $j=t-h$. The bracket before truncation becomes $(j-1)(u-t+j+t/(u+1))/(tu)$. Only $j\ge2$ contributes. Starting at $A_{t-2}=t(t-1)/((r+1)(r+2))$, each successive ratio is at most $q=(t-2)/(r+3)$. Sum the geometric majorant, using $\sum_{m\ge0}(m+1)q^m=(1-q)^{-2}$ and its derivative. This gives

$$
S\le B_1=\frac{t-1}{u(r+1)(r+2)}
\frac{u-t+2+t/(u+1)+2q/(1-q)}{(1-q)^2}.
$$

For $1\le u\le t-2$ we have $\mu=0$. Use $j=u-h\ge1$ on the positive terms. The bracket is $j(t-u+j)/(tu)$. Dropping intermediate factors each smaller than one gives

$$
A_{u-1}=\frac{t(t-1)\cdots u}{(r+1)(r+2)\cdots(2t+1)}
\le\frac{t(t-1)u}{(r+1)(r+2)(2t+1)}.
$$

Each following ratio is at most $q=(u-1)/(2t+2)$. Summation now gives

$$
S\le B_2=\frac{t-1}{(r+1)(r+2)(2t+1)}
\frac{(t-u+1)+(1-t+u)q}{(1-q)^3}.
$$

### A finite coefficient proof of strictness

Multiply $1-\nu-\mu-B_i$ by the corresponding positive denominator

$$
\begin{aligned}
D_1&=t(t+2)u(u+1)(r+1)(r+2)(u+5)^3,\\
D_2&=t(t+2)u(r+1)(r+2)(2t+1)(2t+3-u)^3 .
\end{aligned}
$$

With $A=t(t+2)u-r(r-1)$ and $B=(r+1)(r+2)$ the products are

$$
\begin{aligned}
P_1&=(A(u+1)-r(u-t+1))B(u+5)^3\\
&\quad-t(t+2)(t-1)(r+3)^2\\
&\qquad\cdot\big(((u-t+2)(u+1)+t)(u+5)+2(t-2)(u+1)\big).
\end{aligned}
$$

$$
\begin{aligned}
P_2&=AB(2t+1)(2t+3-u)^3\\
&\quad-t(t+2)u(t-1)(2t+2)^2\\
&\qquad\cdot\big((t-u+1)(2t+2)+(1-t+u)(u-1)\big).
\end{aligned}
$$

Substitute $r=t+u$ first. For $T=2+X$ expand

$$
Q_1=(1+Y)^8 P_1\left(T,\frac{T-1+(T^2-1)Y}{1+Y}\right),
\qquad Q_2=P_2(3+X+Y,1+Y).
$$

| Polynomial | Nonzero terms | Least nonzero coefficient | Constant | Largest |
|---|---:|---:|---:|---:|
| $Q_1$ | 120 | 1 | 10368 | 131023078 |
| $Q_2$ | 53 | 8 | 276480 | 3555612 |

For each monomial $a_{ij}t^i u^j$ of $P_1$ add $a_{ij}T^i(T-1+(T^2-1)Y)^j(1+Y)^{8-j}$. The highest $u$ degree is eight. For $P_2$ substitute directly. Multiply terms by adding the two exponent pairs and accumulating coefficient products at that pair. This is a fixed integer computation independent of the parameters. The program outputs every coefficient.

Both polynomials are strictly positive on the nonnegative quadrant. For the first region take $X=t-2$ and $Y=(u-t+1)/(t^2-1-u)$ below the upper endpoint. At $u=t^2-1$ use the coefficient of $Y^8$ in $Q_1$. It has nonnegative coefficients in $X$ and constant term 71680. For the second region take $Y=u-1$ and $X=t-u-2$. Thus $\nu+\mu+S<1$ in both regions. This contradicts the local inequalities and completes the proof.

## The complete list of dimensions

**Theorem.** For one-sided errors of weight at most three there exists a translational tiling of the integer lattice precisely in dimensions $1,2,3,4,7,23$.

For $n\ge16$, the invariant-measure theorem supplies at least one normal tiling if any tiling exists. Freezing implies

$$
N=k(k^2-3k+8)/6\mid 2^n.
$$

Therefore $k=2^a$ or $3\cdot2^a$. For $k\ge28$ we have $a\ge4$, so $k^2-3k+8$ is eight modulo sixteen. Its odd part is greater than three, which the denominator cannot cancel. For $17\le k\le27$ only $24$ is possible, giving $N=2048$. The quadratic bound at $t=3$ settles $4\le n\le15$, leaving just four and seven.

In dimensions one through three take $2\mathbb Z^n$. In four use the kernel of the map with weights $1,2,4,8$ modulo 15, and in seven the lift of the binary repetition code. In dimension 23 take the binary Golay construction of Wei and Schwartz, Example 3. Explicitly send the unit vectors to $X^i$, $0\le i<23$, modulo two and

$$
g(X)=X^{11}+X^9+X^7+X^6+X^5+X+1 .
$$

This is the reciprocal of the binary generator in Bazlov's notes. Starting from each integer mask with at most three bits, repeatedly cancel its highest set bit of index at least eleven by exclusive-or with the corresponding shift of the mask of $g$. The remainders give $0,\ldots,2047$ once each. Thus the homomorphism is bijective on the ball and its kernel tiles. The existence proof does not require a description of every original tiling.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
3. [Yuri Bazlov. MATH32031 Coding Theory, Week 10. Golay codes and classification of perfect codes](https://personalpages.manchester.ac.uk/staff/yuri.bazlov/code/notes/lecnotes.pdf#page=102)
