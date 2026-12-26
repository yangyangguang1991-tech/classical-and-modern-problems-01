# A period census for one-sided triple errors

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-066 · First edition

## Abstract

We count all centre sets for one-sided triple-error balls with arbitrary prescribed rectangular periods in every dimension. In dimension three the count includes nonlayered tilings whose supports need not fill their projection rectangles.

## Setting and related work

Łysakowska treats layered and nonlayered real cube tilings. The four-dimensional exhaustion uses Schmerl as described by Kolountzakis. We use the constructions of Wei and Schwartz and of Bajnok, Berson and Just. Bazlov gives the cyclic binary generator, Delsarte and Goethals the unrestricted Golay uniqueness theorem, and Weisstein the group order.

## Contents

- [Local structure for one-sided triple errors](#local-structure-for-one-sided-triple-errors)
- [Normal layers and a binary code](#normal-layers-and-a-binary-code)
- [One-sided balls up to the quadratic bound](#one-sided-balls-up-to-the-quadratic-bound)
- [The complete list of dimensions](#the-complete-list-of-dimensions)
- [Pointwise rigidity at length 23](#pointwise-rigidity-at-length-23)
- [A direct count of the Golay coordinate group](#a-direct-count-of-the-golay-coordinate-group)
- [All tilings in dimension 23](#all-tilings-in-dimension-23)
- [A certificate in dimension seven](#a-certificate-in-dimension-seven)
- [Classification at length seven](#classification-at-length-seven)
- [A census on rectangular tori](#a-census-on-rectangular-tori)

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

## A certificate in dimension seven

Write $V=\{e_A:A\subseteq[7],\ |A|\le3\}$ where $e_A=\sum_{i\in A}e_i$. Let $C$ give unique coverage of $\mathbb Z^7$ by $C+V$, and set $f=1_C$. No two centres have a nonzero difference in $V-V$. Hence the sum of $f(x+v)$ over $v\in V$ is at most one. Summing its deficit at $x-v$ gives zero by unique coverage and commutation of shifts. Thus both orientations give exactly one.

Fix any centre $c$. For a displacement $y$ define

$$
U(y)=\frac1{2\cdot7!}\sum_{\pi\in S_7,\ \epsilon=\pm1}f(c+\epsilon\pi y).
$$

We have $U(0)=1$ and $U(y)=0$ on the rest of $V-V$. The two orientations and permutation invariance give $\sum_{v\in V}U(x+v)-1=0$ for every $x$. Combine 48 such equations with the weights below. The letters a, b and c stand respectively for negative one, two and three, a dot denotes zero, and digits are positive entries. The displayed signs of the input vectors matter.

| Vector | Weight | Vector | Weight | Vector | Weight |
|---|---:|---|---:|---|---:|
| `cba...1` | 696112885440 | `baaa...` | 428212410680 | `aaaaa11` | 100713750840 |
| `cb....1` | 358820565120 | `baaa..1` | 1684146009240 | `aaaa..1` | -2126910111120 |
| `caa....` | 195766926570 | `baa....` | -1559222603265 | `aaaa..2` | 1107671738940 |
| `caa...1` | -164623541400 | `baa..11` | 197159887080 | `aaaa.11` | 192544131240 |
| `caa...2` | 493870624200 | `baa.111` | 290203099920 | `aaaa.12` | -696112885440 |
| `caa..11` | -246935312100 | `ba.....` | 1219539729066 | `aaaa111` | 363278440080 |
| `ca....1` | -338651762760 | `ba....1` | 64003570740 | `aaa...1` | -1590021215820 |
| `ca....2` | 246935312100 | `ba....2` | -430368213420 | `aaa...2` | 300262142520 |
| `ca...11` | -164623541400 | `ba...11` | -564672960720 | `aaa..11` | 926436643020 |
| `c.....1` | -118998350964 | `b......` | 2695053069 | `aaa.111` | 63163116360 |
| `c.....2` | 49387062420 | `b.....1` | 67695262380 | `aa....1` | -761377773075 |
| `c....11` | -41155885350 | `b.....2` | -33873504696 | `aa....2` | 80952328260 |
| `bba...1` | -586266566040 | `b....11` | -90811364760 | `aa...11` | -299335668480 |
| `bba...2` | 164623541400 | `b....12` | 22193899560 | `a.....1` | 61434300846 |
| `bb.....` | 49655479410 | `aaaaa.1` | 198621917640 | `a....11` | -49655479410 |
| `bb....2` | 41155885350 | `aaaaa.2` | 164623541400 | `......2` | 31737485329 |

Use the lexicographically smaller of the increasingly sorted vectors $y$ and $-y$ as orbit representative $[y]$. Start the constant at minus the sum of the weights and all orbit coefficients at zero. For each of the $48\cdot64=3072$ terms put $y=x+v$. Add the weight at zero to the constant. Skip every other $y$ with entries $0,\pm1$ and at most three of each sign, which are exactly the remaining forbidden differences. Otherwise add the weight to the coefficient of $[y]$.

The constant cancels, every coefficient is nonnegative and 67 are positive. A second way to do the additions groups equal coordinates of $x$. For a value with multiplicity $a$, increasing $b$ of them has multiplicity $\binom ab$. Multiply across values and keep total increment at most three. In particular the following coefficients are strictly positive.

| Displacement | Coefficient | Displacement | Coefficient |
|---|---:|---|---:|
| `b....11` | 790192998720 | `ba...12` | 790192998720 |
| `b...111` | 790192998720 | `c....12` | 1077127350120 |
| `ba....2` | 2888018579160 | `c.....3` | 790192998720 |

Since the weighted sum of the remaining nonnegative terms is zero, each of these orbits has $U=0$. The original average has only nonnegative summands, so every displacement in each orbit is impossible from every centre.

### The permitted compensations

At a centre $c$, let $H_i$ be the unique subset of size at most three giving $d_i=c+2e_i-e_{H_i}\in C$. It omits $i$ by the original forbidden differences. The first two entries of the left column in the last table exclude sizes two and three. Suppose $H_i=\{l\}$ and $j\notin\{i,l\}$. An empty $H_j$ gives the third left orbit for $d_i-d_j$. A singleton $\{r\}$ with $r\ne l$ gives the first right orbit for $r\ne i$, or the second right orbit for $r=i$. Hence $H_j=\{l\}$ for all such $j$. A singleton $H_l=\{r\}$ would give $3e_i-3e_l$ if $r=i$ and $2e_i-3e_l+e_r$ otherwise, both forbidden.

Thus in the positive direction either all $H_i$ are empty or precisely the indices other than $l$ use $\{l\}$, with $H_l$ empty. Call these the normal cases and the latter a switch along $l$. Reflection gives the negative direction with compensations defined by $c-2e_i+e_{H_i}\in C$. The two directions cannot switch along distinct axes $l,r$, since $c-2e_l+e_r$ and $c+2e_r-e_l$ would differ by $e_l+e_r$. In particular at a switch along $l$ both neighbours $c\pm2e_l$ are centres. These are exactly the normality and compatibility properties needed below.

## Classification at length seven

A frozen code has $2^7/64=2$ words at distance seven, so they are complementary. In a varying pair we can change the chosen representative so the selected word flips in bit $l$. The other selected word must then flip in exactly that bit as well to remain complementary. Thus both pairs use the same axis and parity of sums. There is no third pair since each would contribute a word to every freezing. For each allowed sum the two selected bits are opposite. If both original classes are full we have a direct binary lift.

Choose one representative $a$ of the pair of complementary six-bit projections and write $a_0=a$, $a_1=\mathbf1-a$, $h=\operatorname{wt}(a)$. A hat deletes coordinate $l$. The classification is

$$
C=\bigcup_{\delta=0,1}\left\{x:\widehat x\equiv a_\delta\pmod2,\quad
x_l\equiv\delta+\phi\left(\frac{s_l(x)-h}{2}\right)\pmod2\right\}
$$

for arbitrary $\phi:\mathbb Z\to\mathbb F_2$. The same $h$ works for both projections since $6-h\equiv h\pmod2$. Conversely, a received projection at distance at most two from one projection cannot use the other, and precisely one choice on the missing bit works. Otherwise both projected distances are three, with the same sum subtracted, and opposite restored bits give unique coverage. A nonconstant sequence has a change revealing the axis, hence the pair and, given its representative, the entire sequence. Constant sequences give the direct lifts. The occurring words therefore give at most two candidates for every received word.

## A census on rectangular tori

For $V(n,3)$ the binary integer vectors of weight at most three, count centre sets giving unique coverage of $\mathbb Z^n$ and admitting every period $m_i e_i$ with positive $m_i$. Coordinates are labelled and distinct translates count separately. Periods need not be minimal. The classification arguments above settle the dimension list and the structure at length 23. We include the remaining cases to make the census explicit.

### Full cubes

At lengths one through three the tile is the whole binary cube. Intersecting a line parallel to any axis with the tiles gives a partition into consecutive pairs. Thus every prescribed axis period must be even. Write $m_i=2L_i$.

Each $2u+\{0,1\}^n$ contains a unique centre $c(u)=2u+F(u)$, with $F_i(u)\in\{0,1\}$. Indeed the centres covering an upper vertex are the centres in that cube. The condition on this coding is

$$
u\ne v\ \Longrightarrow\ \exists i:\quad u_i\ne v_i,\quad F_i(u)=F_i(v).
$$

To see necessity, let $X_i$ be the coordinate shift. The equation $\prod_i(1+X_i)1_C=1$ remains valid with $X_i$ replaced by $X_i^{d_i}$ for positive odd $d_i$, by applying the alternating geometric sums to both sides. Thus every axis box with odd sides has exactly one centre among its vertices. Failure of the condition would give two centres whose coordinate differences are all zero or odd, so they could both be vertices of such a box. In particular $F_i$ is independent of $u_i$.

Conversely consider the unit cube with lower corner $2b+\epsilon$, where $\epsilon$ is binary with support $D$. Its candidate indices are $b+w$ with binary $w$ supported on $D$. Membership requires $w_i+F_i(b+w)=1\bmod2$ for $i\in D$. The map from $w$ to those sums is injective by the condition applied to two inputs. Thus it is bijective and exactly one centre occurs. Period $2L_i e_i$ is equivalent to periodicity of every function with period $L_i$ in the $i$-th argument.

In dimension one there are two choices. In two dimensions the functions $F_1(u_2)$ and $F_2(u_1)$ cannot both vary, since both values could then be changed simultaneously. Either may be constant and the other arbitrary, giving

$$
B_2(p,q)=2(2^p+2^q)-4.
$$

This is the integer setting of the layered structure studied for real cube tilings by Łysakowska.

### Nonlayered cubes in dimension three

If $F_i$ is constant, choose an independent two-dimensional tiling on each slice of fixed $u_i$. Suppose now no component is constant. Each must depend on both other variables. For instance if $F_1$ depends only on $u_2$, freezing $u_3$ forces $F_2$ to depend only on $u_3$ by the two-dimensional argument. Then $F_3$ depends only on $u_1$. Independent changes of all three values contradict the condition.

At any fixed $u_k$, at least one of the slices of $F_i,F_j$ is constant. As each depends on both variables, each has a constant row and a constant column, forced by a varying slice of a different function. Their intersections give a common bit $b_i$ for all constant rows and columns of $F_i$. It follows that

$$
F_i(u)=b_i+1_{S_i}(u_j,u_k)\pmod2,\qquad
S_i\ne\varnothing,\qquad
\operatorname{pr}_k S_i\cap\operatorname{pr}_k S_j=\varnothing
$$

for distinct $i,j,k$. The last condition follows from the slice restriction. Conversely it ensures the required property for changes in two variables. For three changes each input triggers at most one indicator, so at most two readings change. A single change is immediate. The representation is unique since both sets using each coordinate are nonempty and have disjoint projections, ensuring constant rows and columns.

For finite periods use argument domains of sizes $L_j$. Let $p_{ij}=|\operatorname{pr}_j S_i|>0$ and $r_j=L_j-\sum_{i\ne j}p_{ij}\ge0$. Given the disjoint projections the number of binary matrices with no empty row or column is

$$
H(p,q)=\sum_{d=0}^p(-1)^d\binom pd(2^{p-d}-1)^q,
$$

by exclusion of empty rows after requiring nonempty columns. The nonlayered and total counts are

$$
U=8\sum_{(p_{ij})}
\prod_j\frac{L_j!}{r_j!\prod_{i\ne j}p_{ij}!}
\prod_i H(p_{ij},p_{ik}),
$$

$$
B_3(L_1,L_2,L_3)=U+8+
\sum_i\left(2 B_2(L_j,L_k)^{L_i}-4\cdot2^{L_j L_k}\right).
$$

Here $j,k$ in each factor indexed by $i$ are the remaining indices. The last line uses inclusion and exclusion for constant components, adding back the eight constant vectors. Unused coordinate values are allowed and a support need not fill its projection rectangle. For example $B_3(2,2,2)=744$ with 64 nonlayered, and $B_3(2,2,3)=4872$, $B_3(2,3,3)=34184$. Direct search branches over all translates covering the first uncovered point, discarding any overlap.

### The notched cube in dimension four

Thicken every integer point by its half-open unit cube. The tile becomes $[0,2)^4\setminus[1,2)^4$. Schmerl's classification of translational tilings by notched cubes, also described in Section 2 of Kolountzakis, supplies the exhaustion here. Up to translation the lattices are generated by $2e_i-e_{\sigma(i)}$ for four-cycles $\sigma$. A translate contained in the integer lattice has integer translation vector. Put $h_1=1$ and $h_{\sigma(i)}=2h_i\bmod15$. The generators lie in the corresponding kernel and their determinant has absolute value 15, so the sets are precisely

$$
C=\{x:h\cdot x=b\bmod15\},\qquad
(h_2,h_3,h_4)\in\operatorname{Perm}(2,4,8),\quad b\in\mathbb Z/15.
$$

Subset sums of size at most three give residues zero through fourteen, verifying the constructions. Equal kernels would induce a quotient automorphism between the forms, which fixes one by normalization. Hence six kernels give 90 cosets. All weights are units, so the count is 90 if every period is divisible by 15 and zero otherwise.

### Seven coordinates

For the complementary-pair representation put $s=s_l$. A translation $v$ preserves the set precisely if for some bit $\delta$,

$$
\overline{\widehat v}=\delta\mathbf1,\qquad
\phi(t+s(v)/2)+\phi(t)=\bar v_l+\delta\quad(t\in\mathbb Z).
$$

The first condition makes $s(v)$ even. The second follows by comparing restored bits in the two rows. A nonperiodic sequence gives period rank six since a complementing shift squares to a period and $2\ker s$ consists of periods. A periodic sequence gives rank seven.

For prescribed full-rank periods $\Lambda$ reject $l$ if the first test ever fails, or if $\chi_l(v)=\bar v_l+\delta(v)$ is nonzero somewhere on $\Lambda\cap\ker s$. Set $J_l=0$ in that case. Otherwise $s(\Lambda)/2=d_l\mathbb Z$ with $d_l>0$. Choose $v_*\in\Lambda$ with $s(v_*)=2d_l$ and put $\epsilon_l=\chi_l(v_*)$. The character factors through the sum, so the sequence repeats or flips after $d_l$ steps and its first $d_l$ bits are free. Removing constants gives

$$
J_l=2^{d_l}-2\,1_{\{\epsilon_l=0\}},\qquad
N_7=64\,1_{\{\bar\Lambda\subseteq\{0,\mathbf1\}\}}+32\sum_l J_l .
$$

The first term counts the 64 binary lifts when compatible. A varying sequence determines the axis and there are 32 projected pairs per axis. No individual axis can have an odd period. Even periods give $d_l=g_l=\gcd_{i\ne l}L_i$ and $\epsilon_l=0$.

For a lattice coset every centre difference is a period. Choose a pair of centres whose projections differ by $2e_i$, $i\ne l$. The criterion forces $\phi(t+1)+\phi(t)$ constant, so the sequence is constant or alternating. Conversely all centre differences satisfy the period criterion for either kind. The constant family gives one lattice and the alternating family one per axis, since projected translations and a change of the restored bit reach all choices on a given axis. These eight lattices have 512 cosets in all, exactly the sets with all periods four.

### Summary for rectangular periods

Except in dimension four, any odd axis period gives zero. For even periods $m_i=2L_i$ the results are as follows, with $g_l=\gcd_{i\ne l}L_i$ in the last two nonzero cases.

| Dimension | Number of centre sets |
|---|---|
| 1 | $2$ |
| 2 | $B_2(L_1,L_2)$ |
| 3 | $B_3(L_1,L_2,L_3)$ |
| 4 | $90$ if every $m_i$ is divisible by 15, zero otherwise |
| 7 | $64+32\sum_l(2^{g_l}-2)$ |
| 23 | $5\,190\,190\,950\,776\,832\,000(1+\sum_l(4^{g_l-1}-1))$ |
| All other positive dimensions | $0$ |

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Yuri Bazlov. MATH32031 Coding Theory, Week 10. Golay codes and classification of perfect codes](https://personalpages.manchester.ac.uk/staff/yuri.bazlov/code/notes/lecnotes.pdf#page=102)
3. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
4. [P. Delsarte and J. M. Goethals. Unrestricted codes with the Golay parameters are unique](https://doi.org/10.1016/0012-365X(75)90047-3)
5. [Eric W. Weisstein. Mathieu Group M23. MathWorld](https://mathworld.wolfram.com/MathieuGroupM23.html)
6. [Magdalena Łysakowska. The structure of cube tilings](https://ajc.maths.uq.edu.au/pdf/81/ajc_v81_p283.pdf)
7. [James H. Schmerl. Tiling space with notched cubes](https://dblp.org/rec/journals/dm/Schmerl94)
8. [Mihalis N. Kolountzakis. Lattice Tilings by Cubes: Whole, Notched and Extended](https://eigen-space.org/mk/ps/notch.pdf#page=9)
