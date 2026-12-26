# Tilings at twice the radius plus one

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-048 · First edition

## Abstract

At length 2s + 1 the one-sided unit ball of radius s admits exactly the tilings obtained from complementary projected words and one arbitrary two-sided binary sequence. A nonconstant sequence determines a unique switching axis.

## Setting and related work

Wei and Schwartz lift binary perfect codes. Propositions 8 and 9 of Bajnok, Berson and Just give the two classical quotient examples at this length. Here the centres are arbitrary.

## The repetition length

Let $s\ge1$, $n=2s+1$, $e_A=\sum_{i\in A}e_i$, and $V=\{e_A:A\subseteq[n],\ |A|\le s\}$. For an axis $l$ let $\widehat x$ omit coordinate $l$ and $S_l(x)=\sum_{i\ne l}x_i$.

**Theorem.** All sets $C$ for which $C+V$ covers $\mathbb Z^n$ exactly once have the following form. Choose $l$, a binary word $a$ of length $2s$ and any two-sided sequence $\phi:\mathbb Z\to\mathbb F_2$. Put $a_0=a$, $a_1=\mathbf1-a$, $h=\operatorname{wt}(a)$. Then

$$
C=\bigcup_{\delta=0,1}
\left\{x:\widehat x\equiv a_\delta\pmod2,\quad
 x_l\equiv\delta+\phi\left(\frac{S_l(x)-h}{2}\right)\pmod2\right\}.
$$

Both rows use the same $h$ because $2s-h\equiv h\pmod2$. Choose one representative of each complementary pair. The axis, pair and sequence are then unique in the nonconstant case. Constant sequences give precisely the integer lifts of pairs of complementary words of length $n$.

### Balanced sections

Let $f=1_C$, $P_\pm f(x)=\sum_{v\in V}f(x\pm v)$. The tiling gives $P_-f=1$. A nonzero vector with entries $0,\pm1$ and at most $s$ entries of each sign belongs to $V-V$ and is a forbidden centre difference. Thus $P_+f\le1$ and $P_-(1-P_+f)=0$, which gives $P_+f=1$ by positivity. Each unit cube has one centre in its lower half and one in its upper half. These halves consist of the vertices at Hamming distance at most $s$ from the bottom and top vertices respectively. In particular

$$
\sum_{A\subseteq[n]}f(x+e_A)=2 .
$$

More generally this holds for boxes of arbitrary positive odd side lengths $d_i$ on replacing the increments $e_i$ by $d_i e_i$. Apply $1-X_i+\cdots+X_i^{d_i-1}$ in each coordinate, where $X_i$ is unit translation. Only unit cubes are needed below.

Fix a centre $c$ and an axis $i$. Partition the other coordinates into $U,W$ of size $s$ each. Define

$$
F_t=\{c+te_i+e_B-e_D:B\subseteq U,\ D\subseteq W\},
\qquad N_t=|F_t\cap C|.
$$

Every point of $F_0$ except $c$ conflicts with $c$, so $N_0=1$. Two consecutive faces form a cube, so $N_t+N_{t+1}=2$ and $N_t=1$ for every integer $t$.

### Two steps require at most one correction

Covering $c+2e_i$ gives a unique $H_i$ with $|H_i|\le s$ and $d_i=c+2e_i-e_{H_i}\in C$. It omits $i$ by the difference test. Suppose $H=H_i$ has size $b\ge2$. This time choose $W$ of size $s+1$ containing $H$ and avoiding $i$, with $U$ of size $s-1$. Consecutive faces still form a cube. If $z=c+e_i+e_J-e_E$ in $F_1$ is a centre, its difference from $c$ has at most $s$ positive entries, so $E=W$. But

$$
z-d_i=-e_i+e_J-e_{W\setminus H}
$$

has at most $s-1$ positive and $s+2-b\le s$ negative entries. Thus $N_1=0$ and $N_2=2$.

Write the second centre of $F_2$ as $q=c+2e_i+e_B-e_D$. If $H\cup D\ne W$, transfer a coordinate of $W\setminus(H\cup D)$ to $U$. Both centres remain, contradicting the balanced count. Hence $H\cup D=W$ and $D\ne\varnothing$. The difference $q-d_i$ has $s+1-b$ negative entries. Its positive count must satisfy

$$
|B|+|H\setminus D|=|B|+s+1-|D|\ge s+1 .
$$

Thus $1\le |D|\le|B|\le s-1$. Transfer $k\in W\setminus D$ to $U$, obtaining balanced $U',W'$. The second face retains $q$. The first has a centre $z'=c+e_i+e_{U'}-e_{E'}$, $E'\subseteq W'$, since all positive positions must occur to avoid a conflict with $c$. Yet

$$
z'-q=-e_i+e_{U'\setminus B}+e_{D\setminus E'}-e_{E'\setminus D}
$$

has at most $s-|B|+|D|\le s$ positive and $1+s-|D|\le s$ negative entries. This contradiction proves the assertion.

### All corrections use the same axis

For each $(s+1)$-set $P$ write the covering centre of $c+e_P$ as $z_P=c+e_P-e_{D(P)}$. Cancellation of a common index would give a forbidden difference from $c$, so $D(P)\cap P=\varnothing$. Suppose $i\in P$ and $H_i=\{l\}$ with $l\notin P$. Then $l\notin D(P)$, since otherwise $z_P-d_i$ has $s$ positive and $|D(P)|$ negative entries. Hence $|D(P)|\le s-1$. Every $j\in P$ must now have $H_j\ne\varnothing$, since $c+2e_j$ conflicts with $z_P$. Varying $P$ shows that all axes other than $l$ require a correction.

If $H_i=\{l\}$ and $H_j=\{r\}$ with $l\ne r$, take an $(s+2)$-set $Q$ containing $i,j,l,r$. This is possible also for $s=1$, since then there are only three coordinates. Put $P=Q\setminus\{l\}$ and $P'=Q\setminus\{r\}$. Both correction sets avoid $Q$. The distinct centres $z_P,z_{P'}$ are vertices of the cube with bottom $c-e_{[n]\setminus Q}$ and top $c+e_Q$. Each lies at distance at most $1+s-1=s$ from its top, impossible.

Thus either all $c+2e_j$ are centres or there is a unique forward switching axis $l$, with

$$
c+2e_l\in C,\qquad c+2e_j-e_l\in C\quad(j\ne l).
$$

The correction for $l$ is empty since it must avoid $l$. Reflection gives the backward rule. If both directions switch they use the same axis. Otherwise, for forward $l$ and backward $r$, the centres $x=c+2e_r-e_l$ and $y=c-2e_l+e_r$ differ by $e_r+e_l$. This is forbidden for $s\ge2$. For $s=1$, the forward correction at $y$ along $l$ is $r$ because $y+2e_l-e_r=c$. Thus $y+2e_r$ is a centre differing from $x$ by $e_r-e_l$, again impossible.

### Propagation on parity classes

For a forward switch at $c$ along $l$ put $d=c+2e_i-e_l$, $i\ne l$. The unique backward correction at $d$ makes it switch along $l$. Moving back at $j\ne l$ gives $c+2e_i-2e_j$, again a centre switching forward along $l$. Both $c,d$ move by either sign of $2e_l$ since any opposite switch has the same axis. The translated pair retains its correction relation. These moves generate $2\ker S_l$. Thus in the parity class of $c$, the layer of sum $S_l(c)$ is full and that of sum $S_l(c)+2$ is empty. In the class with bit $l$ flipped the latter layer is full and the former empty, by the backward switch. Reverse switches give the opposite order.

Two different switching axes in one parity class would give a full layer meeting an empty one. The two sums can be assigned independently by changing the other axis coordinate by an even increment. In a nonconstant class some edge of the step-two grid changes membership, so a switch exists. Let $l$ be its unique axis. Membership is unchanged along $2e_l$. If a move $2(e_i-e_j)$ with $i,j\ne l$ changed membership, one of its two constituent steps would be a switch, making the entire layer of the endpoints constant. Hence the indicator depends just on $S_l$. The partner is also nonconstant with the same axis. They cannot both be full at the same sum by the unit difference test. From any full layer, the two-step rules give a full layer in one of the two classes at each neighbouring admissible sum. Thus they are complementary at every sum.

### The two contributions

A cube has one vertex per parity word. Each full parity class contributes one centre, and each nonconstant pair also contributes one since its two vertices have the same outside sum. There are exactly two contributions. If they are full classes or independently adjustable choices, any two chosen words must be complementary. Otherwise a binary word lies within distance $s$ of both. Use it as the parity of the top vertex, then adjust the top by even vectors to realize the choices. For distinct axes the two sums vary independently, since the corrections from the top are fixed by the chosen projections. The two centres would both cover the top. As a word has only one complement, this rules out a variable choice paired with a fixed one or a variable choice on another axis.

For two pairs on one axis, let the projections be $a,b$. If their distance were at most $2s-1$, a punctured received word between them could have distances at most $s-1,s$ respectively. The first candidate could correct either received axis bit. Select the bit prescribed by the second candidate, whose sum is fixed by the received projection. This gives double coverage. Thus $b=\mathbf1-a$.

At an equal distance of $s$ from these projections both sums are the received outside sum minus $s$. Varying the received coordinates by even amounts realizes every integer sum of parity $h$. The prescribed bits must be opposite on every such layer, giving the formula. Conversely for unequal distances the smaller is at most $s-1$ and the larger exceeds $s$, giving a unique correction including the axis bit. Ties have exactly one matching bit. A nonconstant sequence reveals its axis at any switch, then the projections and sequence are recovered from the centres.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
