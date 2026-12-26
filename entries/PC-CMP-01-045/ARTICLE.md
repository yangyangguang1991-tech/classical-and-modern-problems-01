# Parity layers for two positive errors

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-045 · First edition

## Abstract

For at least three coordinates, two positive unit errors allow precisely dimensions three and five. There are fourteen centre sets in dimension three. In dimension five the freedom is an arbitrary two-sided binary sequence.

## Setting and related work

The dimension statement for lattice centres occurs in Wei and Schwartz. For the admissible groups see Bajnok, Berson and Just. Here we classify all centre sets without assuming a finite quotient.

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

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
2. [Béla Bajnok, Connor Berson and Hoang Anh Just. On Perfect Bases in Finite Abelian Groups](https://arxiv.org/abs/2211.13675)
