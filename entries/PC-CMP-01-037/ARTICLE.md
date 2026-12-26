# Reflected pairs and perfect codes in the root lattice

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-037 · First edition

## Abstract

Signed sums from distinct reflected pairs cover every nonzero element once precisely for two, three and four pairs. This classifies linear perfect codes of radius one in the even-sum root lattice.

## Setting and related work

Kovačević relates perfect codes in the type A root lattice to difference sets. Zhang, Lian and Ge treat a different tile containing signed single steps. Leung and Zhou use a group-ring argument for Lee spheres of radius two. The root ball here consists only of zero and the roots.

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

## References

1. [Mladen Kovačević. Sidon Sets, Difference Sets, and Codes in $A_n$ Lattices](https://arxiv.org/abs/1409.5276)
2. [Tao Zhang, Yanlu Lian and Gennian Ge. On lattice tilings of the integer lattice by limited magnitude error balls B(n,2,1,1)](https://arxiv.org/abs/2301.05834)
3. [Ka Hin Leung, Yue Zhou. No lattice tiling of $\mathbb{Z}^n$ by Lee Sphere of radius 2](https://arxiv.org/abs/1808.08520)
