# The deficit of an incomplete cover

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-038 · First edition

## Abstract

For n at least five and group order coprime to six, a packing of signed cross-orbit sums leaves at least (n − 1)/5 nonzero elements uncovered. The proof counts overlap separately in the two families of translates.

## Setting and related work

The proof uses the group ring for the root ball, in the spirit of the arguments for related shapes by Zhang, Lian and Ge and by Leung and Zhou. The connection with linear perfect codes is included here.

## Exact coverage by signed sums

In an abelian group of odd order take $n\ge2$ disjoint pairs $\{\pm x_i\}$ of nonzero points. Say they give an exact cover if
$$
 \epsilon x_i+\delta x_j,\qquad i<j,\qquad \epsilon,\delta\in\{-1,1\},
$$
run once through all nonzero elements. Distinctness of these sums is equivalent to the assertion that every selection of at most one point per pair is Sidon, with doubles included. Indeed the four sums for any given index pair are distinct by odd order. Coincidence for disjoint index pairs gives an immediate equality on a transversal. For a shared index cancellation would identify distinct pairs, so moving terms to one side gives a double equal to the sum from the other two pairs. Conversely a violation involving four distinct points gives a coincidence directly, and $2x=y+z$ gives $x-y=z-x$.

**Theorem.** Up to reordering, changing signs and group isomorphisms, the following list is complete.

| Number of pairs | Group | Representatives |
|---:|---|---|
| 2 | Cyclic of order 5 | 1, 2 |
| 3 | Cyclic of order 13 | 1, 3, 4 |
| 4 | Two-dimensional vector space over the field of order 5 | $e_1,2e_1,e_2,2e_2$ |

### Tripling

Let $A=\{\pm x_i\}$, $k=2n$, $c=k-2$. Use sets also for their group-ring sums, $I$ for the mass at zero and $J$ for the full group sum. Products denote convolution and $A_d=\sum_{x\in A}[dx]$. Exact coverage gives
$$
 N=|G|=1+k(k-2)/2,\qquad A^2=2J+cI+A_2.
$$
There are $k$ ordered representations of zero. Every cross-orbit sum occurs twice and diagonal terms contribute $A_2$. Since $2N=(k-1)^2+1$, the order is prime to six. Doubling and tripling are automorphisms.

For $x\in A$ the cross-orbit representation $2x=y+z$ must involve the orbit of $x$. Otherwise $x-y=z-x$ uses distinct index pairs. A term $x$ would force both terms to equal $x$. Thus one term is $-x$ and the other $3x$, proving $A_3=A$.

In $\mathbb F_3[G]$ reduce modulo the ideal of multiples of $J$. Frobenius gives $A^3=A_3=A$, so $A^4-A^2=0$. Substitute $cI+A_2$ for $A^2$, apply the inverse doubling automorphism and use the square identity again. This gives
$$
 0=A^2+(2c-1)A+(c^2-c)I=A_2+(2c-1)A+c^2 I\pmod{J,3}.
$$
Before taking the quotient the final expression is constant modulo three, since every translate of $J$ equals $J$. At zero the constant is $c^2$. Hence for $g\ne0$,
$$
 {\bf1}_{A_2}(g)+(2c-1){\bf1}_A(g)\equiv c^2\pmod3.
$$
For $k\equiv0\pmod3$ the two sets partition the nonzero elements, giving $2k=N-1$ and $k=6$. For $k\equiv1\pmod3$, $A_2$ is the whole nonzero part, giving $k=N-1$ and $k=4$. For $k\equiv2\pmod3$ we have $A_2=A$.

### The remaining case

Suppose $A_2=A$. If $x,2x,3x$ were in three distinct orbits the equality $2(2x)=x+3x$ would contradict the double representation rule above. The first point cannot share an orbit with either of the others, since $N$ is prime to six. Therefore $3x=-2x$ and $5x=0$ for all $x\in A$. The set generates the group by coverage. Thus $G$ is a vector space over $\mathbb F_5$ and $A$ is a union of punctured lines, because doubling generates the nonzero scalars.

For every nontrivial character $\chi$ the integer $u=\chi(A)$ is a sum of contributions four or minus one from those lines. Hence
$$
 u^2=u+k-2,\qquad u\in\{\lambda,\lambda+M\},\quad
 M=\sqrt{4k-7}\in\mathbb Z_{>0},\quad \lambda=(1-M)/2.
$$
Here $k\ge8$ and there is a nonzero element outside $A$. Write $\mathcal C$ for the nontrivial characters giving the larger root. At $g\ne0$ Fourier inversion gives
$$
 N{\bf1}_A(g)=k-\lambda+M\sum_{\chi\in\mathcal C}\overline{\chi(g)}.
$$
The sum is a rational algebraic integer, thus integral. Taking $g$ outside $A$ gives $M\mid k-\lambda$. Since $4(k-\lambda)=M^2+2M+5$, we have $M\mid5$, forcing $M=5$, $k=8$ and $N=25$. The two punctured lines span the plane.

At $k=4$ take all nonzero elements. At $k=6$ closure under signs and tripling gives $\{\pm x,\pm3x,\pm9x\}$ modulo thirteen. Scaling gives the stated representatives, whose sums modulo sign have representatives $2,4$ then $3,5$ then $1,6$. In the plane the two pairs on each axis give its four nonzero points, and cross-axis choices give all sixteen points off the axes. These checks prove existence and uniqueness in the stated sense, excluding the cyclic group of order 25.

### Perfect codes in the root lattice

Let
$$
 D_n=\{z\in\mathbb Z^n:\sum_i z_i\equiv0\pmod2\},\qquad
 V_n=\{0\}\cup\{\pm e_i\pm e_j:i<j\}.
$$
Use the graph whose edges have the indicated nonzero root displacements. A perfect code is a centre set whose translates of the closed radius-one ball $V_n$ partition $D_n$. If the centres form a sublattice $L$, the projection $\pi$ onto $G=D_n/L$ is bijective on $V_n$. Its order is odd, so define $x_i=\pi(2e_i)/2$ in $G$. This is well-defined even though $e_i$ itself lies outside $D_n$. The roots then project to the signed sums. A zero representative or two equal sign orbits would contradict bijectivity. Conversely given an exact cover use the restriction of $\pi(z)=\sum z_i x_i$ to $D_n$. It is bijective on $V_n$, so its kernel gives a tiling. Thus linear perfect codes exist precisely in dimensions two, three and four.

## A lower bound on the deficit

Suppose $n\ge5$, the group order $N$ is coprime to six and all signed sums from distinct pairs are different and nonzero. Put $k=2n$ and let $H$ consist of the uncovered nonzero points. We prove
$$
 h=|H|=N-1-k(k-2)/2,\qquad k\le10h+2 .
$$
In particular $h\ge(n-1)/5>n/12$ and
$$
 n\le\frac9{20}+\sqrt{\frac{N-1+1/5}{2}+\left(\frac9{20}\right)^2}.
$$
The same necessary condition applies to an index-$N$ sublattice packing of the root ball by projecting into its quotient. Injectivity on the ball suffices for a packing. The deficit estimate is linear in dimension and still allows a vanishing relative deficit.

### The correction to the group-ring identity

The exact classification implies $h>0$, and symmetry makes it even, so $h\ge2$. Suppose to the contrary that $k\ge10h+4$. Write $B=A_2$ and $c=k-2$. We have
$$
 A^2=2J+cI+B-2H .
$$
For $x\in A$ the argument for a double in the exact case gives $2x\notin H$ if and only if $3x\in A$. In the reverse direction the required representation uses $3x$ and $-x$, necessarily in different orbits. Thus
$$
 P=A_3\setminus A,\quad Q=A\setminus A_3,\qquad
 |P|=|Q|=v=|B\cap H|\le h .
$$
The equality of sizes uses invertibility of both doubling and tripling.

In $\mathbb F_3[G]$ expand $A^4-A^2=A(P-Q)$ using $A^2=-J+cI+B+H$ and its doubled version. We obtain
$$
\begin{aligned}
 A(P-Q)&=KJ+c^2I+(2c-1)(B+H)+A_4+H_2+H^2-BH,\\
 K&=N-2(c+k+h)\equiv-c^2-h\pmod3.
\end{aligned}
$$
Outside the constant part all the terms on both sides together have support size at most $(3h+2)k+h^2+2h+1$. The difference between $N$ and this bound equals $k^2/2-(3h+3)k-h^2-h$, increasing for $k\ge10h+4$. At $10h+4$ it is $19h^2-3h-4>0$. Evaluating away from these supports gives $K\equiv0$. If $k\equiv0\pmod3$ then $c\equiv1$, $h\equiv2$ and $N\equiv0$, which is impossible.

For the remaining two cases the following nonnegative integer sums have congruent coefficients modulo three.

| Residue of c | Left side | Right side |
|---:|---|---|
| 0 | $B(I+H)+AP$ | $A_4+AQ+H_2+H^2+2H$ |
| 2 | $BH+AP$ | $A_4+AQ+H_2+H^2+I$ |

### Counting overlaps within each family

The left side consists of translates of $B$ by $H\cup\{0\}$ or $H$, and translates of $A$ by $P$. Let the two multiplicities at $g$ be $p_g,q_g$. If their sum is at most two, the right coefficient is at least that sum. For integers $p+q\ge3$ we have $p+q\le3(\binom p2+\binom q2)$ since the right side is at least $3(p+q-2)$. Thus at every point the left coefficient is at most the right coefficient plus $3(\binom{p_g}2+\binom{q_g}2)$.

Two distinct translates of $A$ meet in at most three points by the nonzero difference bound from its square identity and symmetry. The same is true of $B$ by doubling. If there are $m$ translates in the first family, the total error is therefore at most $9(\binom m2+\binom v2)$. No intersections between different families need to be bounded.

For $c\equiv0$ take $m=h+1$. Comparing total masses gives
$$
 (h+1+v)k\le(1+v)k+h^2+3h+9h^2,
$$
so $k\le10h+3$, a contradiction. For $c\equiv2$ take $m=h$. The error now falls to at most $9h(h-1)$, giving
$$
 (h-1)k\le h^2+h+1+9h(h-1),\qquad
 k\le10h+2+\frac3{h-1}.
$$
For even $h\ge4$ this also contradicts the assumption. If $h=2$, it forces $24\le k\le25$. The only even possibility is 24 and this has $c\equiv1\pmod3$. This completes the proof. The argument imposes no cyclicity hypothesis. It leaves unresolved whether the relative deficit can approach zero.

## Scope of the result

The deficit bound applies under the stated coprimality condition. It is compatible with a sequence of packings in which the uncovered proportion tends to zero.

## References

1. [Mladen Kovačević. Sidon Sets, Difference Sets, and Codes in $A_n$ Lattices](https://arxiv.org/abs/1409.5276)
2. [Tao Zhang, Yanlu Lian and Gennian Ge. On lattice tilings of the integer lattice by limited magnitude error balls B(n,2,1,1)](https://arxiv.org/abs/2301.05834)
3. [Ka Hin Leung, Yue Zhou. No lattice tiling of $\mathbb{Z}^n$ by Lee Sphere of radius 2](https://arxiv.org/abs/1808.08520)
