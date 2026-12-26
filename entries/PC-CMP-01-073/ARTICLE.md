# All admissible dimensions for one-sided unit errors

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-073 · First edition

## Abstract

For radius one all dimensions admit integer tilings by one-sided unit errors. At larger radii s the possible dimensions are those at most s + 1, the repetition length 2s + 1 and the single Golay case of 23 coordinates at radius three. The centres need not be a lattice.

## Setting and related work

Wei and Schwartz study asymmetric limited-magnitude balls and give the Golay lift. See Bazlov for the generator and Bajnok, Berson and Just for prior constructions and the group problems. The dilation method follows Horak and Kim and Greenfeld and Tao. For binary perfect-code parameters we use the statement on the last page of Best and the survey of Heden.

## Contents

- [Two positive errors](#two-positive-errors)
- [Classification by parity layers](#classification-by-parity-layers)
- [Local structure for one-sided triple errors](#local-structure-for-one-sided-triple-errors)
- [Normal layers and a binary code](#normal-layers-and-a-binary-code)
- [One-sided balls up to the quadratic bound](#one-sided-balls-up-to-the-quadratic-bound)
- [The complete list of dimensions](#the-complete-list-of-dimensions)
- [A prime-power zero for an arbitrary translational tile](#a-prime-power-zero-for-an-arbitrary-translational-tile)
- [A bound on the average deficit](#a-bound-on-the-average-deficit)
- [Refined incidence estimates at general radius](#refined-incidence-estimates-at-general-radius)
- [A criterion forcing normal groups](#a-criterion-forcing-normal-groups)
- [Passing the inequalities and excluding the residue](#passing-the-inequalities-and-excluding-the-residue)
- [Freezing at arbitrary radius](#freezing-at-arbitrary-radius)
- [Existence for all parameters](#existence-for-all-parameters)

## Two positive errors

For $n\ge3$ put $e_0=0$ and take the remaining $e_i$ to be the standard basis. Define

$$
\begin{gathered}
T=\{e_0,e_1,\ldots,e_n\},\qquad
V=\{0\}\cup\{e_i+e_j:0\le i<j\le n\},
\\
k=n+1,\quad M=1+n(n+1)/2 .
\end{gathered}
$$

Thus a permitted error increases at most two distinct coordinates by one. We allow any set $C$ of integer centres. Write $A_df(x)=\sum_{a\in A}f(x+da)$, suppress $d=1$ and denote reflection of the summation set by a star. For $f=1_C$ a tiling means $V^* f=1$. Distinct centres cannot differ by a vector in $V-V$, so $Vf\le1$. Since $V^*(1-Vf)=0$ and $0\in V$, we have $Vf=1$ as well. If $M$ is odd, $V_2 f\equiv V^2f=M\equiv1\pmod2$. The nonnegative slack is killed by $V$, so $V_2f=1$, and likewise in reverse.

**Local theorem.** Every noncentre $x$ has exactly two ordered pairs of distinct indices $(i,j)$ with $x+e_i-e_j\in C$. At a centre there are none. Odd $M$ forces $n=3$. For $n\ge5$ the forward and backward two-step displacements from a centre each obey one of the two rules below.

### The directed graph

Draw $i\to j$ for each such ordered pair. The number of edges is $X=TT^*f-kf$. For two distinct edges $i\to j,l\to m$ one must have $i=m$ or $j=l$. Otherwise the nonzero centre difference $(e_i+e_m)-(e_j+e_l)$ belongs to $V-V$. No two edges share their initial vertex or their terminal vertex. Two edges therefore form a reverse pair or a directed path of length two. A third edge can only close a triangle, and there is no fourth. A path with three distinct vertices cannot have middle vertex zero since the resulting centre difference would be a signed sum of two distinct unit vectors with the same sign.

At a centre $b$ and index $i\ne0$, consider $b-2e_i$. If this is not a centre, adding either one step or two distinct nonzero steps reaches a unique centre by $Vf=1$. Index $i$ cannot occur among the added steps by the difference test. The graph at $b-e_i$ contains $i\to0$. A second edge must be $j\to i$ with $j=0$ allowed. It exists exactly when the original displacement needs zero or one compensating step. Hence two compensating steps correspond to a graph with the single edge $i\to0$.

For each triangle at $x$ and each of its paths $j\to i\to l$, take $b=x+e_i-e_l$. Then

$$
b-2e_i+e_j+e_l=x+e_j-e_i\in C .
$$

All indices are nonzero. This assigns three single-edge positions to the triangle, each at distance one from it. Each assigned position can arise at most twice. Its unique edge recovers $b,i$, and the unordered compensating pair leaves just two choices for $l$.

### A pointwise count

Let $H,U$ indicate three and one edges respectively, and let $W$ indicate a noncentre with no edges. Then

$$
Z=X-2(1-f)=H-U-2W,\qquad VZ=0,
$$

because $VX=k(k-1)=2(M-1)$. For a cube $Q$ denote enlargement by $r$ layers in the maximum norm by $Q^{+r}$. Summing $V(U+2W)=VH$ over $Q^{+2}$ counts every position of $Q^{+1}$ on the left $M$ times, and uses each position of $Q^{+3}$ on the right at most $M$ times. Together with the triangle count,

$$
3\sum_Q H\le2\sum_{Q^{+1}}U\le2\sum_{Q^{+3}}H .
$$

One triangle would force exponential growth in the radius, impossible in fixed dimension. Thus $H=0$ and the nonnegative identity gives $U=W=0$. In particular

$$
TT^* f=2+(k-2)f,\qquad T^2 f=2-2f+T_2 f.
$$

The second formula follows by counting ordered pairs in $T^2$. The argument rules out even a single exceptional position.

If $M$ is odd, the doubled tiling forbids reverse pairs. Every noncentre graph is a directed path with one endpoint zero. Indeed a path on nonzero indices would supply the two-step compensation just ruled out. A path starting at zero has density $n/M$ since each centre gives $n$ such positions and there is no repetition. Paths ending at zero have the same density. These densities follow by counting translates in large cubes, where the boundary fraction tends to zero and the centre density is $1/M$. Thus $M-1=2n$, giving $n=3$.

### The two local choices

Set $Y=T_2f$, $F=Tf$ and $F'=T^*f$. Both $F,F'$ are binary. Computing $T^*T^2 f$ in two ways gives

$$
T^*Y=(k-2)F+2F',\quad TF=2-2f+Y,\quad TF'=2+(k-2)f .
$$

At a noncentre $y$ with $Y(y)>0$, the two-step compensation result applied from a centre $y+2e_i$ gives $y=b-e_j$ for a unique centre $b$ and $j\ne0$. Since $y+2e_j$ cannot be a centre, $Y(y)\le k-2$. If $Y(y)>2$, then $T^*Y(y+e_i)>2$ for every $i$ including zero. Hence $F(y+e_i)=1$ throughout, and the formula for $TF$ gives $Y(y)=k-2$ at noncentres and $Y(y)=k$ at centres. If $1\le Y(y)\le2$ at a noncentre, each $y+e_i$ contributes to $F$ or $F'$ and $b$ contributes to both. Thus $k+1\le TF(y)+TF'(y)=4+Y(y)\le6$.

For $k\ge6$, at a centre $b$ the sum $T^*Y(b)=k$ consists of its own value in $\{1,2,k\}$ and other nonzero terms each equal to $k-2$. Either $Y(b)=k$ or $Y(b)=2$ with just one other term, at $b-e_j$. In the latter case $Y(b-e_j)=k-2$ accounts for every step other than $0,j$. The terms $b+2e_i$ for $i\ne0,j$ are consequently forbidden by a unit difference. This proves the following two alternatives, labelled by $p(b)$.

* For $p(b)=0$, all $b+2e_i$ are centres.
* For $p(b)=j\ne0$, the point $b+2e_j$ is a centre. For $i\ne0,j$ the point $b+2e_i$ is absent and $b+2e_i-e_j$ is a centre.

Reflection gives the backward alternatives with label $q(b)$.

## Classification by parity layers

**Theorem.** For $n\ge3$ the possible dimensions are three and five. In dimension three the centre sets are the fourteen fibres of the two forms $x_1+2x_2+4x_3$ and $x_1+4x_2+2x_3$ modulo seven. In dimension five choose an axis $j$, a four-bit word $a$ of weight $h$ and an arbitrary function $\phi:\mathbb Z\to\mathbb F_2$. Write $\widehat x$ for $x$ with coordinate $j$ removed and $s=\sum_{i\ne j}x_i$. The centres are exactly the points satisfying one of the following rows, with congruences modulo two.

$$
\begin{aligned}
\widehat x&\equiv a,& x_j&\equiv\phi((s-h)/2),\\
\widehat x&\equiv\bar a,& x_j&\equiv1+\phi((s-h)/2).
\end{aligned}
$$

Here $\bar a$ is the bitwise complement. The same $h$ is used in both rows. Either argument is integral. Fixing one representative of each complementary pair removes ambiguity for nonconstant sequences. Constant sequences allow different choices of axis.

### Propagation within a layer

Dimension four is excluded by the odd-volume result. Assume $n\ge5$ and use the labels just proved. All moving indices are now nonzero. If $p(b)=j\ne0$ and $i\ne j$, let $c=b+2e_i-e_j$. Since $c-2e_i=b-e_j$ is absent and the unique recovery is by $e_j$, we have $q(c)=j$. Hence for $l\ne j$

$$
d=c-2e_l+e_j=b+2e_i-2e_l\in C,\qquad p(d)=j.
$$

Indeed $d+2e_l=c+e_j$ is absent and subtracting $e_j$ recovers $c$. Also $b+2e_i-2e_j=c-e_j$ is absent.

Write $x=\alpha+2z$ with $\alpha$ binary. Fix $\alpha$ and $\sum z_i=L$. If a point of this layer has $p=j\ne0$, the moves above fill the entire slice of fixed $z_j$ with such centres. The adjacent slice one lower in $z_j$ is empty. With $q=j$ the adjacent empty slice is one higher. Two distinct nonzero labels in one layer are impossible. A filled slice for one index would meet an empty slice for the other, because the remaining coordinates can realize any prescribed total.

If $p(b)=q(b)=0$, put $d_i=b+2e_i$ and $a_j=b-2e_j$. These are centres. If $b+2e_i-2e_j$ were absent for some $i\ne j$, then $p(a_j)=j$ since $a_j+2e_j=b$. For every $l\ne j$ the point $d_l-2e_j$ would be absent, whereas $d_l-2e_l=b$. Thus $q(d_l)=l$ for several distinct labels in the same layer. This proves that all $b+2e_i-2e_j$ are centres in this case.

A layer containing a centre but no nonzero label is full by these moves. In a full layer the filled and empty slice criterion excludes every nonzero label, so both adjacent layers are full too. An empty layer forces its neighbours empty since each centre has at least one forward and one backward two-step move. Thus either the entire parity class is constant or every layer has a unique nonzero direction. In the latter case a filled slice in direction $j$ moves by $\pm2e_j$ into adjacent layers. Any different direction there would have an empty slice meeting that image. The same direction therefore persists throughout.

### Pairing parity classes

For a nonconstant class the indicator depends only on $s_j(x)=\sum_{i\ne j}x_i$. Indeed moves by $\pm2e_j$ and $2(e_i-e_l)$ for $i,l\ne j$ preserve centres and generate every change at fixed sum and parity. When membership drops from one to zero as the sum increases by two, $p=j$ and the compensation produces a centre with $q=j$ in the partner class obtained by flipping bit $j$. An upward change gives the reversed argument. The partner is therefore also nonconstant and has the same direction. The two cannot both be occupied at one sum since this gives centres a unit apart. Occupancy by either class forces occupancy by one of them at each adjacent admissible sum by the local choices. Induction makes the two functions complementary.

### Synchronized choices give a binary code

For each $j$ and sum parity choose one integer of that parity. Freeze each pair of direction $j$ at the chosen sum of its parity, keeping the occupied class. Keep every full class. We claim the resulting binary set $A$ is a perfect radius-two code for every such choice.

Fix the parity $\beta$ of a received point $x$. In $V^*f(x)=1$, full classes contribute according to Hamming distance. A paired class whose punctured distance from $\beta$ is at most one contributes together with its partner exactly one, since both members use the same sum. Beyond distance two neither is available. At distance two only the member matching bit $j$ is available and its sum is $s_j(x)-2$. Thus

$$
1=c_\beta+\sum_j U_{j,\beta}(s_j(x)-2)
$$

with nonnegative integral contributions, grouped by direction. For any two distinct indices $j,l$, varying $x_l$ by even steps varies the first argument freely without affecting the second, and varying $x_j$ does the reverse. Two of the grouped terms can therefore never be positive, even at different arguments. Either the constant is one or the only active term is identically one. Simultaneous freezing preserves the identity. This proves the claim using only pairwise independence of the two arguments.

Consequently $M\mid2^n$. A nonconstant frequency of $1_A$ of weight $w$ must have $(n+1-2w)^2=n-1$, by the square identity for $T$ on the binary cube. Put $n-1=m^2$ with $m>0$. Then

$$
2M=(m^2-m+2)(m^2+m+2).
$$

Both factors are powers of two. The smaller divides their difference $2m$, so $m\le2$ and $n=5$.

### Recovering the sequences

The binary code now has two complementary words by minimum distance five. With no variable pair this gives the constant case. Otherwise vary the representative for a nonconstant pair so that its occupied member changes. The other codeword must change to the new complement. It must therefore also come from a pair using the same direction and sum parity. Their four-bit projections are complementary, and at every sum the restored bits are opposite. This is exactly the displayed family. The direction of a nonconstant pair can be recovered from its nonzero label, and the projections and sequence then follow from the centres.

Conversely if a received projection is within one bit of a pattern, only that pattern can be used and the error in coordinate $j$ is uniquely determined. In a tie at distance two both corrected sums are the received sum minus two. There is no residual error budget at $j$, and exactly one prescribed bit matches. Every two-sided sequence thus gives a tiling.

### Dimension three

Here $M=7$ and $V_7 f\equiv V^7 f=7^6\equiv0\pmod7$. At a centre one of seven terms is already one, so all are one. The reflected argument supplies the opposite directions, proving periods $7e_i$. On $\mathbb F_7^3$ a nontrivial frequency $(u,v,w)$ present must give seven roots summing to zero. The seventh cyclotomic polynomial forces

$$
0,u,v,w,u+v,u+w,v+w
$$

to run through all residues. Summing gives $u+v+w=0$. Normalize to $u=1$. The other entries must represent the two remaining sign pairs, with sum $-1$, forcing $\{v,w\}=\{2,4\}$. Thus the indicator is a sum of two real functions of independent linear forms. If both varied, their sums would take at least three values. Density $1/7$ now forces one fibre of one form. Each works by the residue test, proving the count.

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

## A prime-power zero for an arbitrary translational tile

For a finite tile $V\subset\mathbb Z^n$ containing zero, let $N=|V|>1$ and write $B(X)=\sum_{v\in V}X^v$. A tiling means $Bf=1$, where $f$ is the centre indicator and $X^vf(x)=f(x-v)$. Write $B_a=B(X^a)$.

**Dilation.** If $B_af=1$ and $p$ is a prime that does not divide $N$, then
$$
 B_{pa}f\equiv B_a^pf=N^{p-1}\equiv1\pmod p.
$$
Thus $B_{pa}f-1$ is nonnegative. Applying $B_a$ gives zero by commutation. The zero shift occurs, so the difference vanishes everywhere. Factoring $a$ proves the formula for all positive $a$ coprime to $N$. This is the dilation argument of Horak and Kim and of Greenfeld and Tao.

**Lemma.** For every prime divisor $p$ of $N$, some character of exact order $p^d$, $d\ge1$, has zero sum on $V$.

**Proof.** Set $M=\prod_{\ell\mid N,\ \ell\ {\rm prime}}\ell$. Take the common zeros in the complex algebraic torus of $B_{1+jM}$ for $0\le j<N$. At such a point $z$, group the terms by $z^{Mv}$. The equations form a Vandermonde system on at most $N$ distinct nodes. Hence each group has sum zero. Within a group with representative $w$, the ratios $z^{v-w}$ are $M$-th roots of unity.

Consequently the common zero set is a finite union of systems $X^{u_i}=\lambda_i$. Enumerate partitions and ratios with zero sum in every group, including the representative's ratio 1. These conditions suffice even when groups merge. If in one consistent system all $\lambda_i$ have $p$-power order, Smith normal form gives a solution of $p$-power order. Indeed the row operations preserve the subgroup of such roots, every positive power map on their union is onto, and the free coordinates can be set to 1. The all-ones point is impossible since $B(1)=N$.

Otherwise choose, from each consistent system, a monomial $X^u$ whose value has order divisible by a prime $\ell\ne p$. Raising it to a suitable power gives a monomial $X^w$ of order $\ell$ there. The product $H$ of the corresponding factors $\sum_{i=0}^{\ell-1}X^{iw}$ vanishes on the common zero set and $p\nmid H(1)$. An empty product is allowed. The Laurent Nullstellensatz gives $H^b=\sum_j Q_j B_{1+jM}$ for an integer $b\ge1$. Apply this identity to $f$ and evaluate it separately at 1. The result
$$
 H^b f=\sum_j Q_j(1)=H(1)^b/N
$$
equates an integer at each site to a rational number with denominator divisible by $p$. This contradiction proves the lemma. No period or invariant measure was assumed.

## A bound on the average deficit

Take $s\ge2$, $n>s$, $k=n+1$, $I=\{0,\ldots,n\}$ and $e_0=0$, with the other $e_i$ the standard basis. Write $e_A=\sum_{i\in A}e_i$. The tile and its volume are

$$
V=\{e_A:A\subseteq[n],\ |A|\le s\},\qquad
N=\sum_{j=s,s-2,\ldots\ge0}\binom{k}{j}.
$$

The formula uses label zero to adjust parity, so each vector has a unique representing subset of $I$ of size at most $s$ congruent to $s$ modulo two. Suppose $C+V$ covers $\mathbb Z^n$ exactly once. At a centre $c$ let $H_i(c)\subseteq[n]$ be the unique set of size at most $s$ with $c+2e_i-e_{H_i(c)}\in C$. Put $m_H=\#\{i:H_i=H\}$ and $m=\max_H m_H$.

**Theorem.** For $s\ge4$ and $k\ge s^2+2s+2$, under any translation-invariant probability on tilings, conditional on a centre at zero,

$$
\mathbb E(k-m\mid0\in C)\ \le\
\frac1k\mathbb E\left(k^2-\sum_Hm_H^2\mid0\in C\right)
\ \le\ \frac{61556}{17745}s\ <\ 3.47s.
$$

In a lattice tiling the groups are independent of the centre and are exactly the classes of equal doubles of the labelled elements in the quotient. Indeed $V$ provides a complete set of representatives. The bound for arbitrary centres is an average.

### The outer layer

Invariant probabilities exist whenever tilings do. Average point masses over translates in expanding cubes and take a convergent subsequence by compactness of the closed set of tilings in the binary product space. Vanishing relative boundary gives invariance. For a lattice one can use the uniform law on its translates.

With $f=1_C$ put $P_\pm f(x)=\sum_{v\in V} f(x\pm v)$. Distinct centres cannot differ by a vector in $V-V$, namely a vector with entries $0,\pm1$ and at most $s$ of each sign. Thus $P_+ f\le1$, while $P_- f=1$ by hypothesis. Commutation gives $P_-(1-P_+f)=0$, so $P_+f=1$ by positivity. Write $[Y]=N\mathbb E Y(0)$ and $\langle Y\rangle=[fY]$. Coverage gives $[f]=1$. For a count with finitely many displacements one may change the observation point by each displacement separately under this average.

Let $L\subset I$ be the parity-adjusted representative with $x+e_L\in C$, and $F$ indicate $|L|\le s-2$. Call $i$ active at $x$ if $x-e_i+e_{A_i}\in C$ for a set $A_i\subset I\setminus\{i\}$ of size $s-1$. Reverse coverage determines the vector uniquely and the fixed size determines the labels. Distinct active indices yield different centres by the negative coordinate, absent for tail zero. If $F=1$, each active label belongs to $L$, since otherwise the two centres would differ by $e_{A_i}-(e_L+e_i)$, a forbidden nonzero difference. For $i=0$ it is nonzero since $A_i$ contains $s-1$ actual coordinates.

Let $W$ be the number active. Put $r=s-2$, $M=\binom{k-2}r$, $U=\sum_{h=r,r-2,\ldots\ge0}h\binom kh$. Counting by translation gives

$$
[1-F]=\binom ks,\qquad [W]=s\binom ks,\qquad [FW]\le U .
$$

Apply $(W-s)(W-s+1)\ge0$ on the outer layer and $W(W-1)\ge0$ elsewhere. Hence

$$
[W(W-1)]\ge k(k-1)M-2(s-1)U.
$$

### Counts with one or two arrows

Draw arrows from $i$ to $A_i$. Between any two active indices at least one arrow is required or the difference of the two centres is forbidden. Let $D$ count ordered mutual pairs and $J$ count unordered pairs with one arrow. Thus $W(W-1)=D+2J$.

For the sole arrow $i\to j$ we must have $j\ne0$, since doubling zero would leave a forbidden difference. Set $a=A_i\setminus\{j\}$ and $T=A_j\cup\{i\}$. Then

$$
c=x-e_i+e_j+e_a\in C,\qquad
c'=c-2e_j-e_a+e_T\in C,\quad |a|=r,\quad |T|=s.
$$

Given $c,j,a$, reverse coverage allows at most one $T$, then at most $s$ choices of $i$, determining $x$. Thus $[J]\le s(k-1)\binom{k-1}r$.

For a mutual pair let $a=A_i\setminus\{j\}, b=A_j\setminus\{i\}$, both of size $r$ and avoiding $i,j$. Keep the first $c$ and put $y=c+2e_i-2e_j$. The other centre is $y-e_a+e_b$. If $y$ is a centre precisely $a=b$ works, giving $M$ choices. Let $B$ be the conditional mean number of ordered pairs missing $y$. Then

$$
B=\left\langle k^2-\sum_H m_H^2\right\rangle\ge k\langle k-m\rangle.
$$

Indeed define $Q_i(d)$ by $d-2e_i+e_{Q_i(d)}\in C$ using actual coordinates and size at most $s$. For fixed $i$ the map $c\mapsto d=c+2e_i-e_{H_i(c)}$ is a bijection, inverted by $Q_i$. At $d$ absence is equivalent to $Q_j(d)\ne Q_i(d)$. This yields the sum of squares for $Q$. Counting instead the same ordered displacements with signs reversed and indices exchanged gives the formula for $H$, without any reflection assumption.

### Charging the missing pairs

For fixed $y\notin C$ and $i,j$ let $a,b$ be admissible. For $r=0$ there are none. Otherwise $a\ne b$ and $b$ is unique for a given $a$. Let $d_a=|a\setminus b|=|b\setminus a|$. Divide a unit charge equally among the $d_a$ sets obtained by deleting one label of $a\setminus b$ from $a$.

At a fixed $(r-1)$-set $R$ the charges come from $a=R\cup\{l\}$, $l\notin b_l$, with centres $y-e_R-e_l+e_{b_l}$. These are distinct by the negative coordinate relative to $y-e_R$. For two contributing labels $l,h$ we have $h\in b_l$ or $l\in b_h$ by the forbidden differences. Each $l$ has at most $|b_l\setminus R|=d_a$ such outgoing arrows. Sort these capacities increasingly as $d_1,\ldots,d_u$. Every prefix satisfies $\sum_{i\le v}d_i\ge\binom v2$, and $1\le d_i\le r$, so $u\le2r+1$. In particular the charge is at most $3+\sum_{v=4}^{2r+1}2/(v-1)=2\mathcal H_{2r}$, where $\mathcal H_m=\sum_{j=1}^m1/j$.

A stronger bound uses the cap on the remaining positions as well. For $0\le v\le u$ put

$$
F_u(v)=\max\left\{v,\binom v2,\binom u2-(u-v)r\right\},\qquad
b_v=F_u(v)-F_u(v-1)\quad(v\ge1).
$$

Then $\sum_{i\le v}d_i\ge F_u(v)$. The differences $b_v$ are nondecreasing by convexity and $F_u(0)=0$. They lie in $[1,r]$ since $F_u(1)\ge1$ and $F_u(u)-F_u(u-1)\le r$ by the last affine bound if $u\ge3$, and directly for smaller $u$. For every real $t$,

$$
\sum_i(t-d_i)_+=\max_{0\le v\le u}\left(vt-\sum_{i\le v}d_i\right)
\le\sum_i(t-b_i)_+.
$$

Integrate against $2t^{-3}$ from one to infinity. For $d\ge1$ the integral of $(t-d)_+$ against this weight is $1/d$. Hence a valid upper bound on the charge is

$$
A_r=\max_{1\le u\le2r+1}\sum_{v=1}^u\frac1{F_u(v)-F_u(v-1)}.
$$

Also $A_r\le3+\sum_{v=4}^{2r+1}1/(v-1)=3/2+\mathcal H_{2r}$. Indeed the nondecreasing differences for $\max(v,\binom v2)$ alone are $1,1,1,3,4,\ldots$ and the same integral comparison applies since $F_u$ dominates that function.

### Uniform constants

Summing over $R$ bounds the number at a missing pair by $A_r\binom{k-2}{r-1}=\rho M$ where $\rho=A_r r/(k-r-1)$. Use $\rho=0$ for $r=0$. Therefore $[D]\le M(k(k-1)-B)+\rho MB$. The bounds on $W$ and $J$ imply

$$
(1-\rho)B/k\le
\frac{2s(k-1)^2}{k(k-r-1)}+\frac{2(s-1)U}{kM}.
$$

For $s\ge4,\ k\ge k_*=s^2+2s+2$ we have $10r\le k$. Each step down one degree in the binomial coefficients below degree $r$ has ratio at most $1/9$. The parity restriction uses two steps. Thus $U\le(81/80)r\binom kr$. The right side is bounded by

$$
b=\frac{2s(k-1)^2}{k(k-r-1)}+
\frac{81(s-1)r(k-1)}{40(k-r)(k-r-1)} .
$$

Both terms decrease with $k$ for $r\ge2$, as does $\rho$. At $k_*$ the values of $A_{s-2}$ for $s=4,\ldots,19$ in order are

$$
\begin{array}{rrrrrrrr}
3&10/3&15/4&4&25/6&13/3&107/24&55/12\\
281/60&287/60&73/15&99/20&703/140&713/140&2887/560&1461/280
\end{array}
$$

Direct substitution gives $\rho<1$ and maximum $b/(s(1-\rho))=61556/17745$ at $s=7$. The finite computation loops over $u=1,\ldots,2r+1$ and sums the reciprocal differences above. The program also maximizes the charge independently by appending each possible next capacity, keeping the greatest score for each prefix length, total and last entry subject to the prefix inequalities.

For $s\ge20$, $\mathcal H_{2s}\le s/4$ by $\mathcal H_{40}<5$ and increments smaller than $1/4$. Thus $\rho<1/4+3/(2s)\le13/40$. Since $\binom kr/M\le(10/9)(9/8)$, also $U\le2rM$. Hence the right side is at most $2s(1+r/(k-r-1))+4(s-1)r/k<2s+6$. This yields $B/(ks)<(23/10)/(27/40)=92/27<61556/17745$ and completes the proof.

The local examples in the program use $n=2s+1$, outside the large-parameter hypothesis, to test the counting identities alone. They record parity off one axis, the sum off that axis modulo six, and the missing bit. On the two complementary projected patterns use opposite restored bits, modified by a cyclic three-bit word evaluated at half the sum. Coverage in both orientations is checked directly.

## Refined incidence estimates at general radius

Assume $s\ge4$ and $k=n+1\ge s^2+2s+2$. Retain the one-sided tile, the averages and the active labels of the deficit bound. Mix the invariant probability with its reflection in equal proportions. This is allowed by reverse coverage. We will use the mixture only to establish a necessary condition for existence.

At a centre $c$ use actual coordinate sets $P_i(c),Q_i(c)$ given by

$$
c+2e_i-e_{P_i(c)}\in C,\qquad c-2e_i+e_{Q_i(c)}\in C .
$$

Both exclude $i$, have size at most $s$ and are empty at zero. Thus $P_i$ is the earlier $H_i$. For the positive direction put $U_H=\{i:P_i=H\}$, $m_H=|U_H|$, $p=m_\varnothing$. In sums over nonempty groups include only those occurring, and write $h=|H|$, $m=m_H$, $t=k-m\ge h+1$. Use the analogous notation in the negative direction. The two sets of statistics agree in expectation by reflection.

With $r=s-2$ and $M=\binom{k-2}r$, set

$$
q=\frac r{k-2},\quad a=\frac r{k-r-1},\quad
g=(r-1)q,\quad L=\frac{2(s-1)a}{1-a}.
$$

Use $\rho=a A_r$ for $2\le r\le44$ with the finite charge maximum already proved, and $\rho=a(3/2+\mathcal H_{2r})$ otherwise. Write $A=1-\rho$. Thus $A>0$ by the finite bounds and large-radius estimates above. We use $\binom{k-3}{r-1}/M=q$ and $\binom{k-2}{r-1}/M=a$.

### The outer-layer remainder

At $x$ denote the parity-adjusted reverse cover by $R$ and put $F=1_{\{|R|<s\}}$. As above $W$ is the active count, $D$ the ordered mutual count and $J$ the unordered single-arrow count. Keep the quadratic remainder when expanding the incidence inequality. Define

$$
\mathcal L=[FW(2s-1-W)],\qquad
\mathcal T=[(1-F)(W-s)(W-s+1)] .
$$

Then $[D]+2[J]=k(k-1)M-\mathcal L+\mathcal T$ with $\mathcal T\ge0$. Write $B$ for the conditional mean number of missing $y=c+2e_i-2e_j$. At each missing pair count admissible $r$-sets $u,v\subset I\setminus\{i,j\}$ with $y-e_u+e_v\in C$, and let $E$ be the conditional mean of the total. The earlier bijection gives

$$
B=\left\langle\sum_{H\ne\varnothing}m_H(t+p)\right\rangle,\qquad
[D]=(k(k-1)-B)M+E .
$$

In particular $BM=E+2[J]+\mathcal L-\mathcal T$. The empty group in the formula for $B$ contributes $p(k-p)$ before redistribution.

### Special mutual pairs

The charge estimate allows $\rho M$ for each missing pair. We reduce this estimate on disjoint labelled subclasses. Put

$$
D_h=\left\langle\sum_{|H|=h}m_H\right\rangle,\qquad
Z=\left\langle\sum_{h=1,\ t>2}m_H\right\rangle .
$$

For a singleton $P_i(c)=\{l\}$ take $d=c+2e_i-e_l$. Both $j=l,0$ are missing since $y=d\pm e_l$. For $j=l$ neither $u$ nor $v$ can contain $l$, making a forbidden difference with $d$, so the count is zero. For $j=0$ a legal pair must have $l\in v\setminus u$ by comparison with $d$. The labels avoid zero here. Given $v$, coverage determines $u$, giving at most $qM$ choices. When $P_l(d)=\varnothing$ comparison with $d+2e_l$ excludes all of them since the remaining difference is $e_{v\setminus\{l\}}-e_u$ with different actual sizes.

If $Q_i(d)=\{l\}$ then $i\notin P_l(d)$, since otherwise two neighbours differ by $e_i+e_l-e_{P_l(d)\setminus\{i\}}$. Thus a full singleton group of size $k-2$ in the negative direction forces $P_l(d)=\varnothing$. Charge the possible contribution by $d,i$ in an incomplete group and reflect. The reversed singleton marks using $Q_j(c)$ and $i=0,l$ are disjoint from the forward ones. An overlap requires $P_i(c)=\{j\},Q_j(c)=\{i\}$, yielding a forbidden difference $e_i+e_j$. In expectation these are $4D_1$ marks with total at most $2qMZ$.

For $P_i(c)=H=\{l,b\}$ take $d=c+2e_i-e_H$. The three choices $j=l,b,0$ are missing. For $j=l$ we have $y=d+e_b-e_l$ and comparison with $d$ requires $b\in v$. Thus the bound is $qM$, and likewise for $j=b$. For $j=0$ the set $v$ must meet $H$, giving $2qM$. Include just the reversed zero mark, $Q_j(c)$ a pair and $i=0$, also with bound $2qM$. These marks are disjoint. The only possible overlap with a singleton would have $j\in H$ and $Q_j(c)=\{i\}$, when two centres differ by $e_i+e_j-e_{H\setminus\{j\}}$. Consequently

$$
E/M\le\rho(B-4D_1-4D_2)+2qZ+6qD_2 .
$$

### Single arrows

For the sole arrow $i\to j$ define $u=A_i\setminus\{j\}$ and $T=A_j\cup\{i\}$. Recall $j\ne0$ and $c=x-e_i+e_j+e_u$. Put $H=Q_j(c)$, $d=c-2e_j+e_H$, $U=U_H(d)$ so $j\in U$. The other centre is

$$
z=d-e_H-e_u+e_T,\qquad
|u|=r,\quad |T|=s,\quad j\notin u\cup T,\quad i\in T\setminus u.
$$

At fixed $d,j,u$ there is at most one $T$ by reverse coverage, with weight at most $|T\setminus u|$. Necessarily $(T\setminus u)\cap U=\varnothing$. For $b$ in this intersection, $d+2e_b-e_H$ differs from $z$ by $e_b+e_u-e_{T\setminus\{b\}}$, forbidden and nonzero since $b$ is an actual fresh coordinate. If $H$ is empty, $d$ already covers with too few terms. We bound contributions per $d,j$ to $2[J]/M$.

For $h=1,2$ with $u\cap H=\varnothing$, the existing cover at $d$ forces $e_T=e_u+e_H$. For a singleton this requires $0\notin u$ and adds the zero label to $T$. For a pair zero is allowed in $u$. Both contribute at most $4\binom{k-3}r/M=4(1-q)$. If $u$ meets $H$, then $u\setminus T$ cannot be empty. Otherwise the two newly added labels would give a difference from $d$ in the forbidden set, nonzero since a repeated actual coordinate of $H$ cannot be added. Hence $|T\setminus u|\ge3$. At least one position outside $U$ is already in $u$, so this case requires $t\ge4$. Generally its contribution is at most $2hta$, by choosing one of the $h$ repeated positions and bounding the weight by $t$.

Suppose $h\ge3$. If $(u\setminus T)\cap U$ is empty then $d_0=|u\setminus T|\ge1$, since two fresh labels alone conflict with $d$. The weight is $2+d_0\le3|u\setminus U|$, summing to at most $3t\binom{k-2}{r-1}$ before normalization. Otherwise choose one $b\in(u\setminus T)\cap U$ and charge $R'=u\setminus\{b\}$. At fixed $R'$ different deleted labels do not occur in each other's $T$, by the fresh-label restriction. The centres are distinct, and any intersection of the two $T$ sets would leave at most $s$ terms on either side of their difference, a contradiction. Thus the sets $T$ are disjoint. Their fresh labels lie outside $U$ so the weights sum to at most $t$ for a given $R'$. The total bound after normalization is $8ta$. Independently the unrestricted bound per index is $2s(1+a)$.

### The lower layers

An active label $j$ in a low layer must belong to $R$ and be nonzero. Indeed at label zero the active vector would use $s-1$ actual coordinates, inconsistent with $|R|\le s-2$. Write $x=c-e_j-e_u$ using actual coordinates $u$ of size at most $r-1$. With $H=Q_j(c)$ and $d=c-2e_j+e_H$ we require

$$
d-e_H-e_u+e_{A_j}\in C,\qquad |A_j|=s-1,\quad j\notin A_j .
$$

The set $A_j$ can contain zero. The empty compensation contributes nothing. Each active incidence costs at most $2(s-1)$, giving the coarse bound $L$ per index after division by $M$, since $\sum_{i=0}^{r-1}\binom{k-2}i/M\le a/(1-a)$.

For $H=\{l\}$ with $l\notin u$, coverage at $d$ forces $|u|=r-1$ and $A_j=u\cup\{0,l\}$. All indices of the same negative group in $R=\{j\}\cup u$ are active by this formula. Averaging over $u$ among the $k-3$ available actual positions, the expected number outside the group is $(r-1)(t-2)/(k-3)$. Hence the loss per index is at most

$$
q\left(s+1+\frac{(r-1)(t-2)}{k-3}\right).
$$

If $l\in u$ and $Q_l(d)=\varnothing$, the centre $d-2e_l$ already covers using too few terms. Therefore charge this case at $d$ to an incomplete positive singleton group. At size $i$ the fraction containing $l$ is $i/(k-2)\le q$, giving at most $qL$ per such index.

For $h=2,t=3$ choose $R$ of size $r$ entirely within the negative group at $c$. Then all $j\in R$ are active using $A_j=(R\setminus\{j\})\cup H$. Compared with the coarse estimate this saves at least $r-1$ for every such incidence. Per index the improvement is

$$
(r-1)\binom{k-4}{r-1}/M=g\left(1-\frac{r-1}{k-3}\right).
$$

These are estimates on actual records at specified endpoints. Reflection equates the distributions in the two directions, without requiring group sizes at opposite ends of a displacement to coincide.

## A criterion forcing normal groups

Call a direction normal if all its groups are empty compensations, or if $P_i=\{l\}$ for every $i\notin\{0,l\}$ and $P_0=P_l=\varnothing$, using $Q$ instead for the reverse direction. Call the second case a switch. A full singleton group with $P_l\ne\varnothing$ gives an exception. Call any other nonnormal direction an ordinary deviation. Let $u_0$ be the conditional probability of a positive exception, and $v_0$ the conditional mean of $(k-p)$ times the indicator of a positive ordinary deviation. Reflection supplies the same statistics for the reverse direction.

### Transfer of exceptions

Every exceptional centre $c$ sends one record for each $i\notin\{0,l\}$ to another centre. Put $d=c+2e_i-e_l$. When the negative group containing $Q_i(d)=\{l\}$ is incomplete, record $(d,i)$. Otherwise compatibility gives $P_l(d)=\varnothing$ and we record $(b,i)$ with $b=d+2e_l$. Here $b-2e_i=c+e_l$ is not a centre. Also $Q_i(b)$ cannot be a singleton. The choice $l$ would give $c+2e_l\in C$, contrary to exceptionality. Another label $h$ would give $c+e_l+e_h\in C$, a forbidden difference.

The record types are distinguished by compensation size. The first recovers $c$ from $d,i,Q_i(d)$ and the second from unique coverage of $b-2e_i$. A normal negative grouping receives none. A negative exception receives at most one and an ordinary deviation receives at most its number of nonempty indices. Thus

$$
(k-2)u_0\le v_0+u_0,\qquad (k-3)u_0\le v_0 .
$$

### A lower bound on the quadratic remainder

At a centre $c$ take a negative singleton group $U$ for $l$ of size $m=k-t$ with $t=2,3$. There is at most one. Put $d_i=c-2e_i+e_l$ for $i\in U$. Call $i$ bad if $Q_l(d_i)\ne\varnothing$, and write $b$ for the bad count and $f_0=b/m$.

For every $r$-subset $R\subset U$ the point $x=c-e_R-e_l$ has outer cover $R\cup\{0,l\}$. Any active label must be in this set. Otherwise comparison with $c$ gives a forbidden difference since the cover has only $s-1$ actual coordinates. For a good $i\in R$ we have $x-e_i=d_i-2e_l-e_{R\setminus\{i\}}$, already covered in reverse by $d_i-2e_l$ using $r-1$ terms. Activity requires at least $r$ actual terms. Thus if $b_R$ labels of $R$ are bad then $W\le2+b_R$, giving an outer contribution at least $(r-b_R)(r-b_R-1)$. Unique reverse coverage and uniqueness of the large group prevent duplication.

Count ordered pairs of good labels in all $R$ and divide by $M$. With no bad labels the result is $m g_t$ for

$$
g_2=g,\qquad g_3=g\left(1-\frac{r-1}{k-3}\right).
$$

With bad labels the fractional loss in this lower bound is

$$
2f_0-\frac{b(b-1)}{m(m-1)}
\le (2-\beta)f_0+\gamma,\qquad
\beta=\frac25,\quad \gamma=\frac14\left(\beta+\frac1{k-4}\right)^2 .
$$

Indeed $b(b-1)/(m(m-1))\ge f_0^2-f_0/(k-4)$ and the estimate follows by completing the square. No constant is needed unless $0<f_0<\beta+1/(k-4)$.

At $d_i$ the index $i$ determines $c$ via $P_i(d_i)=\{l\}$. If that positive group were full then $Q_l(d_i)$ would be empty. Thus the linear loss is at most $(2-\beta)gZ$. For the constant loss, ordinary deviations account for at most $v_0$ labels on average and exceptions at most $(k-2)u_0$.

For a normal switch with $0<f_0<\beta+1/(k-4)$ use $c'=c-2e_l\in C$. Then $Q_i(c')=\{l\}$ exactly when $d_i-2e_l\in C$, so the negative singleton group at $c'$ has size $k-2-b$. It is incomplete and has size greater than $(1-\beta-1/(k-4))(k-2)>(k-1)/2$ for $k\ge26$. Thus $c'$ is an ordinary deviation and its unique large group determines $l,c$. Each such image has more than half as many nonempty labels as the source group has indices. The additional cost therefore accounts for at most $2v_0$ labels. By reflection,

$$
\frac{\mathcal T}{M}\ge
\left\langle\sum_{h=1,\ t\le3} m g_t\right\rangle
-(2-\beta)gZ-g\gamma(3v_0+(k-2)u_0).
$$

### Combining the weights

Use the mutual, single-arrow and low-layer estimates in $BM=E+2[J]+\mathcal L-\mathcal T$. Rearrangement gives

$$
G=\sum_{H\ne\varnothing}m_H\{A(t+p)-w(h,t)\},\qquad
\langle G\rangle\le g\gamma(3v_0+(k-2)u_0).
$$

For $t=2$ only a singleton is possible and $w(1,2)=4A$, since $4(1-q)+(s+1)q-g-4\rho=4A$. At $t=3$ the weights are

$$
\begin{aligned}
w(1,3)&=4A+2q+qL+g(2-\beta+r/(k-3)),\\
w(2,3)&=4A+2q+L-g(1-(r-1)/(k-3)).
\end{aligned}
$$

The term $gr/(k-3)$ combines $g/(k-3)$ from the low layers with $g(r-1)/(k-3)$ from the outer layers. For the pair use $4(1-q)+6q-4\rho=4A+2q$ and the saving in the low layers. For $t\ge4$ use

$$
\begin{aligned}
w(1,t)&=4A+2q+qL+g(3-\beta+(t-2)/(k-3))+2ta,\\
w(2,t)&=4A+2q+L+4ta,\\
w(h,t)&=8ta+L\quad(h\ge3).
\end{aligned}
$$

For $t\ge3$ a further common upper bound is $B_*=2s(1+a)+L+2q+2g$. Indeed the coarse single-arrow estimate holds at each $d,j$. For singletons the low-layer bound with the extra charge received from the opposite endpoint satisfies

$$
(s+1)q+g(t-2)/(k-3)+qL\le2(s-1)q+qL\le L.
$$

Here $t\le k-1$ and $q\le a$. The mutual correction for a pair satisfies $6q-4\rho\le2q$ since the charge bound is at least one and $a\ge q$. This justifies using the smaller bound separately per group.

### Ten strict inequalities

Let $w_t$ be the maximum of the displayed weights at $t$ before imposing the additional upper bound. Set

$$
U_*=\frac{B_*-2A}{k-3}
+g\gamma\left(3+\frac{k-2}{k-3}\right).
$$

**Criterion.** If the following inequalities hold, existence of a tiling implies existence of one with both directions normal at every centre.

$$
2tA-w>\frac{(t-1)B_*+(k-1)U_*}{k-t}
$$

Use this twice at $t=3$, for $w=w(1,3),w(2,3)$, and once for each $4\le t\le9$ with $w=w_t$. The last two inequalities are $11A-w_{10}>U_*$ and $A>8a$.

Normal configurations give $G=0$. At an exception the full group contributes $-A(k-2)$ and the remaining nonempty index at least $Ak-B_*$, so $G\ge2A-B_*$. On an ordinary deviation choose a largest nonempty group, of size $k-t$ with $t\ge3$. If $t\le9$ the other nonempty groups together have size $t-p$, an upper bound on each of their sizes. Expanding and collecting the cross terms gives

$$
\begin{aligned}
G&\ge(k-t)(2tA-w_t)+(t-p)(2pA-B_*)\\
&\ge(k-t)(2tA-w_t)-(t-1)B_* > (k-p)U_* .
\end{aligned}
$$

Here $U_*>0$ and $k-p\le k-1$. If $t\ge10$, every nonempty group has deficit $t'\ge10$. Each weight has slope at most $8a$ since the three slopes are $2a+g/(k-3),4a,8a$. Thus $A(t'+1)-w_{t'}>U_*$, giving the same bound.

If $v_0>0$, these estimates and $u_0\le v_0/(k-3)$ give

$$
\langle G\rangle>U_*v_0-(B_*-2A)u_0
\ge g\gamma(3v_0+(k-2)u_0),
$$

a contradiction. Hence $v_0=u_0=0$. Reflection and the countable intersection over all sites give the assertion.

## Passing the inequalities and excluding the residue

For $s\ge4$ let $k_0=s^2+2s+2$. At fixed $s$ the ten strict inequalities, once true for $k\ge k_0$, remain true for larger $k$. Indeed $A$ increases, while $a,q,g,L,\gamma,B_*,U_*$ decrease. After moving the $4A$ terms to the left, the only non-immediate cost is $L-g+g(r-1)/(k-3)$. Here

$$
L=\frac{2(s-1)r}{k-2r-1},\qquad
g=\frac{(r-1)r}{k-2}.
$$

The first fraction has larger numerator and smaller denominator, so $L-g$ decreases. Also $(k-1)/(k-t)$ decreases for each tested $t$.

### The infinite range

For $s\ge200$ we have $\mathcal H_{2r}+3/2<9s/200$. At 200 use $\mathcal H_{400}<15/2$, and each successive increase is less than $9/200$. Therefore

$$
a,q<1/s,\quad A>0.955,\quad g<1,\quad L<2,\quad
L/g=\frac{2(s-1)(k-2)}{(s-3)(k-2r-1)}<2.05.
$$

The two ratios in the last expression are bounded by $199/197$ and $1+2/s$. Thus $B_*<2s+7$, $\gamma<0.401^2/4$ and $U_*<0.173$, using $k\ge k_0$. For $3\le t\le9$ the right side of the criterion is bounded by

$$
\frac{8(2s+7)}{k_0-9}+0.173\frac{k_0-1}{k_0-9}<0.26 .
$$

The two weights at $t=3$ after subtracting $4A$ are below $1.63$ and $1.07$. Indeed use $qL<0.01$ and $r/(k-3)<1/s$ for the first and $L-g<1.05g$ for the second. For $4\le t\le10$ all weights are below $4A+2.75$, using $2ta<0.1$ for singletons, $4ta<0.2$ for pairs and $8ta<0.4$ for larger groups. These bounds imply all ten tests, including $2A-1.63>0.26$.

### Exact finite range

For $4\le s\le200$ evaluate the ten left sides minus their right sides as rational numbers starting at $k=k_0$, incrementing $k$ until the minimum is positive. Write the resulting $k$ as $k_0+d_s$. The following offsets use the capped charge bound for $r\le44$ and the harmonic bound thereafter.

| Radii in order | Offsets in the same order |
|---|---|
| 4 through 13 | 5, 9, 13, 17, 19, 21, 22, 22, 21, 23 |
| 14 through 23 | 25, 27, 28, 30, 31, 32, 33, 33, 34, 34 |
| 24 through 33 | 34, 34, 34, 33, 33, 32, 31, 29, 28, 26 |
| 34 through 42 | 24, 22, 20, 17, 14, 12, 8, 5, 1 |
| 43 through 200 | All zero |

The remaining 916 pairs have $k_0\le k<k_0+d_s$. We exclude each by a different necessary condition. If $N=|V|$ is odd the dilation lemma applied to $2V$ gives a tiling with the same centres. Consequently $c+2e_i-2e_j$ cannot be a centre for $i\ne j$. This would give $B/k=k-1\ge5s$, contradicting the deficit bound on $B/k$. This settles 129 pairs.

### Power sums at a prime-power zero

Let $p>s$ divide $N$. The prime-power lemma gives a character vanishing on the tile with actual order $p^d$. Express its coordinate values as powers of a primitive $p^d$-th root, and let $z_i$ be the exponents reduced modulo $p$. At least one is nonzero. Write

$$
T_j(n,s)=\sum_{\ell=1}^s(-1)^{\ell-1}\ell^{j-1}
                 \sum_{b=0}^{s-\ell}\binom nb,\qquad
P_j=\sum_{i=1}^n z_i^j.
$$

For $1\le j\le p-2$, if $P_1,\ldots,P_{j-1}$ vanish in $\mathbb F_p$, then $T_j(n,s)P_j=0$. This conclusion only needs the indicated character zero.

Indeed the polynomial counting the subset exponents modulo $p^d$ has degree below $p^d$ and is divisible by $\Phi_{p^d}(X)=\sum_{i=0}^{p-1}X^{ip^{d-1}}$. The quotient has degree below $p^{d-1}$, so every fibre modulo $p^{d-1}$ has equal counts for its $p$ lifts. For $d=1$ the uniform distribution gives zero power sums modulo $p$ through degree $p-2$. For $d>1$ every residue count modulo $p$ is a multiple of $p$, also giving zero power sums.

To evaluate the same sum over the allowed subsets, truncate at $X^j$ and $Y^s$. All required denominators are invertible modulo $p$. Expanding the logarithms in $Y$ gives

$$
\log\left(\prod_i\frac{1+Y\exp(z_iX)}{1+Y}\right)=
\sum_{b=1}^j\frac{X^bP_b}{b!}
\sum_{\ell=1}^s(-1)^{\ell-1}\ell^{b-1}Y^\ell .
$$

Only degree $j$ in $X$ remains by hypothesis. Exponentiate, multiply by $(1+Y)^n$ and add the coefficients of $Y^0,\ldots,Y^s$. The coefficient of $X^j$ multiplied by $j!$ gives the power sum of the subset exponents and equals $T_j(n,s)P_j$, proving the claim.

### A sieve without large-prime tests

A prime $p>k$ dividing $N$ but none of $T_1,\ldots,T_n$ forces all first $n$ power sums to vanish. Newton's identities then give vanishing of all elementary symmetric functions since $n<p$. The polynomial with roots $z_i$ would be $X^n$, impossible.

For each remaining pair remove all prime factors at most $k$ from $N$ by trial division, then every factor sharing a prime divisor with one of the $T_j$. Any integer greater than one that remains has a suitable prime divisor. No primality assertion about that integer is needed.

~~~python
from math import comb, gcd

def residual(n, s):
    z = sum(comb(n, j) for j in range(s+1))
    for b in range(2, n+2):
        while z % b == 0:
            z //= b
    t = [(-1)**(i-1)*sum(comb(n, j) for j in range(s-i+1))
         for i in range(1, s+1)]
    for _ in range(n):
        if z == 1:
            break
        while (d := gcd(z, sum(t))) > 1:
            z //= d
        t = [v*i % z for i, v in enumerate(t, 1)]
    return z
~~~

Each new modulus divides the preceding one, so reduction of the updated terms is valid. This excludes 786 pairs. Only $s=4,k=26$ remains.

### Dimension 25

Here $N=15276=2^2\cdot3\cdot19\cdot67$. With $p=19$ the first seventeen coefficients $T_j$ have residues

$$
7,15,1,10,1,15,2,8,14,18,4,13,3,8,16,3,7.
$$

Thus $P_1,\ldots,P_{17}$ vanish. The counts of the eighteen nonzero residues are constant modulo 19, since the powers from one through seventeen give seventeen independent rows of a Vandermonde matrix on the nonzero elements, with the constant vector in their kernel. There are just 25 labels and at least one nonzero label. Hence there are two cases.

* If each nonzero residue occurs once and seven labels are zero, the counts of subset sums are 858 for zero and 801 for each other residue. Obtain them by enumerating all subsets of size at most four of the stated list, keeping repeated zero positions distinct. The counts are unequal and 858 is not divisible by 19. This contradicts the fibre condition at every order.
* Otherwise one nonzero label occurs nineteen times and six labels are zero. Scale the nonzero value to one. Sums modulo 19 lie between zero and four, excluding $d=1$. For $d>1$ the zero residue consists precisely of sums supported on the six zero labels. Its sum at the original root is separately zero, since it is a union of complete fibres of equal multiplicity. These six coordinates thus give a character zero on the six-dimensional radius-four tile. They cannot all have value one because there are 57 summands. Express them using their actual common order and apply the power-sum result again. For $n=6,s=4$ the first six coefficients modulo 19 are $7,15,1,10,1,15$. Newton's identities now give a contradiction.

This reduction in the second case is necessary because 57 itself is divisible by 19. Together the exclusions show that every possible tiling in the range of the criterion would give a tiling normal at every centre.

## Freezing at arbitrary radius

Return to $s\ge4$ and $k\ge s^2+2s+2$. Suppose a tiling is normal in both directions at every centre. Write $s_l(x)=\sum_{j\ne l}x_j$, summing over actual indices. On a nonconstant parity class $\alpha+2\mathbb Z^n$ there is a step of length two between a centre and a noncentre by connectivity. After reflection if necessary take $c\in C$ with $c+2e_i\notin C$. There is a positive switch along some $l\ne i$, giving

$$
d_j=c+2e_j-e_l\in C\quad(1\le j\le n,\ j\ne l).
$$

Both $P_l(c)$ and $Q_l(c)$ are empty by normality and compatibility. Each $d_j$ has a negative switch along $l$, so also has both compensations at $l$ empty. Hence $c\pm2e_l$ have the same positive switch, using $d_j\pm2e_l$ as their compensated neighbours. Also for actual $j,h\ne l$,

$$
c'=d_j-2e_h+e_l=c+2(e_j-e_h)\in C,\qquad P_h(c')=\{l\}.
$$

These steps generate $2\ker s_l$ in the integer lattice. Thus the entire layer $s_l=s_l(c)$ in this parity class has a positive switch and the layer two higher is empty. For the class $\alpha^l$ obtained by flipping bit $l$, the latter layer has negative switches, and the former is empty. The argument reverses for a negative switch.

There is only one switching axis in a given parity class. For $l\ne r$, changing coordinates $r,l$ by even amounts adjusts $s_l,s_r$ independently to any values of the required parities. Thus a full layer for one axis would meet an empty layer for the other. The indicator in this class depends only on $s_l$. Indeed a change along $2e_l$ is impossible. If the endpoints of a step $2(e_j-e_h)$ differ in value, one of its two constituent steps changes value. The full or empty layer forced at that endpoint contains both endpoints of the original step, a contradiction.

Write the layer values as $g_\alpha(z)$. The partner is nonconstant with the same axis. At most one partner can have value one at a given $z$, by exclusion at distance one. If one has value one, moving up or down two either preserves it or forces the partner to have value one there. Induction gives

$$
g_\alpha(z)+g_{\alpha^l}(z)=1\qquad(z\equiv s_l(\alpha)\pmod2).
$$

### Freezing a layer in every pair

A word occurs if its parity class contains a centre. For a received parity word $\beta$ take all occurring words $\alpha$ at Hamming distance at most $s$, and write $E(\alpha,\beta)$ for the binary integer vector on their differences. For every $y$ of parity $\beta$,

$$
\sum_{\alpha\ {\rm candidate}} f(y-E(\alpha,\beta))=1.
$$

A full candidate excludes every other one. Two nonconstant candidates with different axes can be made simultaneously occupied by the independent adjustment just described, including the fixed offsets in the formula. Hence the remaining case has one common axis $l$. A candidate differing from $\beta$ in at most $s-1$ positions off $l$ brings along its partner, exhausting the sum by complementarity. Otherwise all candidates differ in exactly $s$ positions off $l$ and are evaluated at the common parameter $s_l(y)-s$. This parameter ranges through all integers of its parity.

For each $l$ choose one representative of each parity of sums. Keep the full classes and exactly the words whose nonconstant layer function equals one at the appropriate representative. In the partner case exactly one is kept. In the remaining case the common parameter can be set to that representative, again retaining exactly one candidate. This yields a binary perfect code of radius $s$. There was no assumed bound on the number of candidates.

By the classical binary perfect-code parameter theorem, as stated in Lemma 4 on the last page of Best's report and discussed in Heden's survey, there is no such code for $s\ge4$ and $n>2s+1$. Thus the estimates and the arithmetic exclusions cover every dimension in the indicated range.

## Existence for all parameters

**Theorem.** Let $V(n,s)$ be the set of binary vectors of length $n$ and weight at most $s$, where $n,s$ are positive integers. For $s=1$ every dimension admits a translational tiling of the integer lattice. For $s\ge2$ the exact list is

$$
1\le n\le s+1,\qquad n=2s+1,\qquad (s,n)=(3,23).
$$

For $s=1$ send $e_i$ to $i$ modulo $n+1$. For $n\le s$ take $2\mathbb Z^n$. The binary place-value and repetition constructions cover the next two families, and the Golay quotient covers the exception. Each has a lattice of centres. For necessity at $s=2$ use the positive pair classification, at $s=3$ the triple classification, and at $s\ge4$ the quadratic bound and the remaining cases proved above.

The conclusion concerns existence of a tiling. Some admissible parameters also support centre sets without a full-rank period lattice, as illustrated by the arbitrary binary sequence in the five-dimensional pair classification. The invariant-measure argument used for exclusion does not assert normality at each centre of every original configuration. Other positive or negative magnitudes require separate arguments.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Yuri Bazlov. MATH32031 Coding Theory, Week 10. Golay codes and classification of perfect codes](https://personalpages.manchester.ac.uk/staff/yuri.bazlov/code/notes/lecnotes.pdf#page=102)
3. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
4. [Peter Horak, Dongryul Kim. Algebraic Method in Tilings](https://arxiv.org/abs/1603.00051)
5. [Rachel Greenfeld and Terence Tao. The structure of translational tilings in the integer lattice](https://arxiv.org/abs/2010.03254)
6. [M. R. Best. On the existence of perfect codes. Final page, Lemma 4](https://ir.cwi.nl/pub/7422/7422D.pdf#page=32)
7. [Olof Heden. A survey of perfect codes](https://www.aimsciences.org/article/doi/10.3934/amc.2008.2.223)
