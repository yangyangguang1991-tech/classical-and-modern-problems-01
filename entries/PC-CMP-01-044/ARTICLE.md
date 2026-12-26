# Difference counts for two positive errors

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-044 · First edition

## Abstract

In a tiling by at most two positive unit errors each noncentre has exactly two directed differences leading to centres. Odd volume forces dimension three. From dimension five onward every centre has only two types of forward displacement.

## Setting and related work

Wei and Schwartz treat lattice tilings and ask about other centres. Bajnok, Berson and Just classify the related finite abelian groups. The directed graph argument applies directly to the original tiling.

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

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
