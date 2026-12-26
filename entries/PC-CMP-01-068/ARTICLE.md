# Restricted bases beyond the repetition length

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-068 · First edition

## Abstract

Among perfect restricted bases of order s at least two with more than 2s + 1 elements, only the 23-element basis of order three in the elementary abelian group of order 2048 is possible.

## Setting and related work

For the questions and constructions see Bajnok, Berson and Just and Conjecture 22 of Bajnok. Wei and Schwartz give the Golay example and the trureturing note points out its application here. Bazlov gives the binary generator. For the classical binary perfect-code parameter theorem see the last page of Best and the survey by Heden.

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

## Restricted bases above the repetition length

**Theorem.** Suppose $s\ge2$, $n\ge2s+2$ and a finite abelian group $G$ has a perfect restricted $s$-basis of size $n$. Then $(s,n)=(3,23)$ and $G\cong\mathbb F_2^{11}$. This case occurs.

Here every group element must occur exactly once as an unordered sum of at most $s$ distinct basis elements, including the empty sum. Bajnok, Berson and Just ask about existence in this range in Question 11. The binary Golay example is already implicit in Example 3 of Wei and Schwartz and is given in the trureturing discussion of Conjecture 22 of Bajnok. The issue addressed here is exhaustion.

Map $e_i$ to the basis elements $a_i$ and set $a_0=0$. Then $V$ maps bijectively onto $G$, so the kernel tiles and $|G|=N$. The quadratic bound leaves only $k=n+1\ge s^2+2s+2$.

### Doubles and the two-part of the order

The compensation groups are the equal-double classes. Their sizes $m_H$ give $B=k^2-\sum_Hm_H^2$ without averaging and $k-m\le B/k$. For $s=2$ the counting inequality has $r=0$, $U=\rho=0$, so $B/k\le4(k-1)/k<4$. For $s=3$ use $r=1$, $U=k$, $M=k-2$, $\rho=3/(k-2)$. Hence

$$
B/k\le\frac{6(k-1)^2+4k}{k(k-5)}<8\qquad(k\ge17),
$$

where the last inequality is $2k^2-32k-6>0$. In all cases $B/k<7s/2$.

Write $G[2]=\{a:2a=0\}$ and let $N_2$ be the largest power of two dividing $N$. Sums of $s$ distinct labelled members of one maximal class all have the same double. They lie in one coset of $G[2]$ and are distinct, since removing the optional zero leaves a unique subset of size $s$ or $s-1$. Consequently

$$
\binom ms\le |G[2]|\le N_2 .
$$

For $k<13s$ only $2\le s\le10$ remain. The following exact calculation uses integer arithmetic. The bit operation extracts the largest dividing power of two.

~~~python
from math import comb
left = []
tested = 0
for s in range(2, 11):
    loss = {2: 3, 3: 7}.get(s, (61556*s)//17745)
    for k in range(s*s + 2*s + 2, 13*s):
        tested += 1
        N = sum(comb(k, j) for j in range(s, -1, -2))
        if comb(k-loss, s) <= (N & -N):
            left.append((s, k-1, N))
assert tested == 192 and left == [(3, 23, 2048)]
~~~

For $s\ge4$ the least ratio of the binomial lower bound to $N_2$ is $715/4$, attained at $s=4,k=26$. The program also gives a redundant check over the larger range $k<21s$ using the weaker bound $k-m\le5s$ for $s\ge4$. This tests 1088 parameter pairs with the same survivor.

### A character with large first power sum

Assume $k\ge13s$ and $G/G[2]$ nontrivial. A nontrivial complex character of this quotient exists by cyclic decomposition. Lift it to $G$ as $\chi$, put $z_i=\chi(a_i)$ and $p_j=\sum_{i\in I}z_i^j$. A class of equal doubles has constant character value. Since $m>k-7s/2>k/2$, the other classes have total size $k-m$ and

$$
k^2-B=\sum_Hm_H^2\le m^2+(k-m)^2,\qquad
|p_1|\ge 2m-k\ge\sqrt{k^2-2B}.
$$

This second-moment estimate shortens the finite range. Indeed

$$
\sqrt{k(k-7s)}>k-\frac92s>s+2\sqrt{s(k+2)}.
$$

The first inequality follows by squaring and using $8k>81s$. For the second, at $k=13s$ one has $225s^2>16s(13s+2)$ for $s\ge2$, and the difference $(2k-11s)^2-16s(k+2)$ increases thereafter.

Define

$$
\sum_{u\ge0}E_u z^u
=\frac{\prod_{i\in I}(1+z_i z)}{1-z^2}
=\frac{\prod_{i=1}^n(1+z_i z)}{1-z}.
$$

Then $E_s=\sum_{g\in G}\chi(g)=0$. Logarithmic differentiation yields

$$
uE_u=p_1E_{u-1}+\sum_{j=2}^u
\left((-1)^{j-1}p_j+2\,1_{\{2\mid j\}}\right)E_{u-j}.
$$

Set $R=1+\sqrt{(k+2)/s}$. Starting with $E_0=1$, assume $|E_h|>R|E_{h-1}|$ through $h=u-1$. Use $|p_j|\le k$ and bound the tail by the geometric series to obtain

$$
u|E_u|\ge\left(|p_1|-\frac{k+2}{R-1}\right)|E_{u-1}|
>sR|E_{u-1}|.
$$

Thus the induction holds through $u=s$, a contradiction. It follows that $G=G[2]$. In this case the kernel of the binary map $\mathbb F_2^n\to G$ is a linear perfect code of radius $s$. By the classical binary parameter theorem, recorded in Lemma 4 on the final page of Best's report and surveyed by Heden, only the Golay parameters remain for nontrivial perfect binary codes correcting at least two errors. The one-word and repetition cases are outside our range. The Golay parameters have $k=24<13s$, excluding the entire large range.

### The surviving case

At $s=3,n=23$ use the binary Golay code. Explicitly, take $X^i$ for $0\le i<23$ reduced over $\mathbb F_2$ modulo $X^{11}+X^9+X^7+X^6+X^5+X+1$, the reciprocal of the generator given by Bazlov. Starting at one, multiply by $X$ at each step and cancel the leading degree-eleven term when present. The sums of zero through three distinct residues give the 2048 eleven-bit vectors once each.

Conversely $m\ge17$ at this parameter. Any nontrivial $G/G[2]$ would be a two-group and admit a character of order two. For its lift $p_2=24$, $p_3=p_1$ and the recursion gives $0=6E_3=p_1(p_1^2-64)$. This contradicts $|p_1|\ge2m-24\ge10$. Thus the group is elementary abelian of order $2^{11}$. The use of the quotient and its characters in this theorem requires a lattice of centres.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Yuri Bazlov. MATH32031 Coding Theory, Week 10. Golay codes and classification of perfect codes](https://personalpages.manchester.ac.uk/staff/yuri.bazlov/code/notes/lecnotes.pdf#page=102)
3. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
4. [trureturing. A Golay quotient and the perfect restricted basis classification](https://www.trureturing.org/research/bajnok-2022-perfect-restricted-bases-conjecture-22-golay/)
5. [Béla Bajnok. A Walk Through Some Newer Parts of Additive Combinatorics](https://arxiv.org/abs/2211.01893)
6. [M. R. Best. On the existence of perfect codes. Final page, Lemma 4](https://ir.cwi.nl/pub/7422/7422D.pdf#page=32)
7. [Olof Heden. A survey of perfect codes](https://www.aimsciences.org/article/doi/10.3934/amc.2008.2.223)
