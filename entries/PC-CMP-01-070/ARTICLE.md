# Counting mutual and directed compensations

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-070 · First edition

## Abstract

At radius at least four, the outer layer of one-sided errors gives an exact incidence identity with a nonnegative quadratic remainder. We bound mutual pairs, directed pairs and the losses on lower layers in terms of compensation groups.

## Setting and related work

Wei and Schwartz study limited-magnitude balls, and Bajnok, Berson and Just formulate the corresponding restricted-basis problems for finite groups. These incidence estimates allow arbitrary centres.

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

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
