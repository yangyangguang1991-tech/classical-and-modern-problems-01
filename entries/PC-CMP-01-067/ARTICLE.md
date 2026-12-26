# A two-step estimate at general radius

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-067 · First edition

## Abstract

For radius s at least four and dimension at least s squared plus twice s plus one, the conditional mean deficit of the largest compensation group is bounded by 61556s/17745. The proof also bounds the second moment of the group sizes.

## Setting and related work

The tile is the one-sided error ball of Wei and Schwartz. Bajnok, Berson and Just give the restricted-basis formulation for finite groups. The counting argument here works under any translation-invariant probability on tilings.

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

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
