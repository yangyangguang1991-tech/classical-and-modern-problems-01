# Power sums and a reduction modulo nineteen

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-072 · First edition

## Abstract

For general radius s at least four and dimension at least s squared plus twice s plus one, a tiling implies the existence of an everywhere normal tiling. Arithmetic tests eliminate all 916 parameter pairs outside the range of the ten inequalities.

## Setting and related work

Wei and Schwartz give the tiling model, and Bajnok, Berson and Just the restricted-basis context. The arithmetic proof uses the dilation method of Horak and Kim and Greenfeld and Tao. The prime-power reduction is included.

## Contents

- [A prime-power zero for an arbitrary translational tile](#a-prime-power-zero-for-an-arbitrary-translational-tile)
- [A bound on the average deficit](#a-bound-on-the-average-deficit)
- [Refined incidence estimates at general radius](#refined-incidence-estimates-at-general-radius)
- [A criterion forcing normal groups](#a-criterion-forcing-normal-groups)
- [Passing the inequalities and excluding the residue](#passing-the-inequalities-and-excluding-the-residue)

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

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
3. [Peter Horak, Dongryul Kim. Algebraic Method in Tilings](https://arxiv.org/abs/1603.00051)
4. [Rachel Greenfeld and Terence Tao. The structure of translational tilings in the integer lattice](https://arxiv.org/abs/2010.03254)
