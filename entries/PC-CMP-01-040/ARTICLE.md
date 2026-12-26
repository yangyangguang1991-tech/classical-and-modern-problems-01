# All centre sets in the admissible root lattices

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-040 · First edition

## Abstract

Every perfect code of radius one in the even-sum root lattice is an affine lattice. With coordinates fixed the three admissible dimensions give 10, 104 and 300 different centre sets.

## Setting and related work

The proof includes the existence argument and uses the dilation method of Horak and Kim. For background on Fourier transforms of zero-radius spheres see Iosevich and coauthors. The transform used here is evaluated directly.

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

## Existence with arbitrary centres

**Theorem.** For $n\ge2$ the nearest-neighbour graph of $D_n$ admits a perfect code of radius one exactly when $n=2,3,4$, with no assumption of linearity or periodicity.

The exact covers above give examples. Extend any tiling by $V=V_n$ on $D_n$ to one on $\mathbb Z^n$ by adjoining its translate by $e_1$. Conversely each tile stays in a single parity class. Use $f$ for the extended centre indicator and $\mathbf1$ for the constant function one. Write $T=\{\pm e_i:1\le i\le n\}$, $k=2n$, $c=k-2$ and $N=|V|=1+k(k-2)/2$. Use finite sets as sums of shifts acting by convolution, with subscript $d$ denoting dilation of every shift by $d$.

For $d=2^a3^b$, $a,b\ge0$, we have
$$
 V_df=\mathbf1,\qquad T_d^2f=2\mathbf1+cf+T_{2d}f.
$$
The dilation assertion follows also from the method of Horak and Kim. If $V_df=\mathbf1$ and $p\in\{2,3\}$, then $V_{pd}f\equiv V_d^pf=N^{p-1}\mathbf1\equiv\mathbf1\pmod p$ because $N$ is prime to six. Hence $V_{pd}f-\mathbf1$ is pointwise nonnegative. Applying $V_d$ to it gives zero, and $V_d$ includes the identity. Induction gives all dilations. The second formula counts the terms in $T_d^2=2V_d+cI+T_{2d}$.

### Tripling without periodicity

Write $C$ for the centres. No difference of distinct centres belongs to $d(V-V)$. Differences of any two distinct signed coordinate vectors belong to $V-V$, including $2e_i=(e_i+e_j)-(-e_i+e_j)$ for $j\ne i$. Thus $T_df$ is an indicator and $C$ is disjoint from each $C+2dt$ with $t\in T$.

For $x\in C$ cover $x+2dt$ in the dilated tiling. Its centre is $y=x+d(2t-u-v)$ where $u,v$ lie on distinct coordinate axes in $T$. The zero tile offset was excluded above. If neither uses the axis of $t$, then $2t-u-v=(t-u)+(t-v)\in V-V$, impossible. If one equals $t$, the centre difference is a dilated root, again impossible. Hence one equals $-t$ and $x+3dt\in C+dT$. We obtain $T_{3d}f\le T_df$. Applying $V$ to their nonnegative difference gives zero by commutation and $Vf=\mathbf1$. Therefore $T_{3d}f=T_df$ pointwise.

Modulo three $T_d^4 f\equiv T_dT_{3d}f=T_d^2f$. Using the square identity twice gives
$$
 T_d^4f-T_d^2f
 =2(k^2+c+k)\mathbf1+c^2f+(2c-1)T_{2d}f+T_{4d}f .
$$
The constant is $-c^2$ modulo three. Thus
$$
 T_{4d}f+(2c-1)T_{2d}f\equiv c^2(\mathbf1-f)\pmod3 .
$$
When $k\equiv0$ the two indicators sum to $\mathbf1-f$ over the integers. When $k\equiv1$ we have $T_{4d}f=\mathbf1-f$. Averaging $Vf=\mathbf1$ over growing cubes gives centre density $1/N$ since the boundary fraction tends to zero for fixed shifts. The respective equalities give $2k=N-1$ or $k=N-1$, hence $n=3$ or $n=2$.

### A forced period in the third residue class

For $k\equiv2\pmod3$ the congruence gives $T_{4d}f=T_{2d}f$. In particular $T_2f=T_4f=T_8f=T_6f$, the last equality using tripling. Fix $b\in\{0,1\}^n$ and restrict to $g(z)=f(b+2z)$. The identity $V_2f=\mathbf1$ and the preceding relations give
$$
 Vg=\mathbf1,\qquad Tg=T_2g=T_3g=T_4g .
$$
All four are indicators vanishing at centres of $g$, since $T_2g$ does. For such a centre $x$ and $t\in T$, the common indicator takes value one at $x+2t$ and $x+4t$. Thus there exist $u,v\in T$ with centres $y=x+2t-u$ and $z=x+4t-v$. If $u=\pm t$, the difference $y-x$ is $t$ or $3t$, impossible. If $v$ too were off the axis of $t$, the nonzero difference $z-y=(t+u)+(t-v)$ would belong to $V-V$. Also $v=t$ is excluded by $z-x=3t$. Consequently $v=-t$ and $x+5t$ is a centre. Applying this to both signs gives period five on every coordinate of $g$ and period ten for $f$ since $b$ was arbitrary.

### A divisibility argument on the torus

View $g$ on $\mathbb F_5^n$. Counting gives $N\mid5^n$ and
$$
 (T^2-T-cI)g=2\mathbf1 .
$$
The indicator $g$ is nonconstant since its mean is $1/N$. Every nontrivial character $\chi$ with nonzero Fourier coefficient in $g$ gives an eigenvalue $\theta_\chi=\sum_{t\in T}\chi(t)$ with $\theta_\chi^2-\theta_\chi=c$. Also $T_2g=Tg$ gives $\theta_{\chi^2}=\theta_\chi$. Since two generates the units modulo five, all four Galois conjugates agree. Thus each such eigenvalue is a rational algebraic integer. Put $M=\sqrt{4k-7}$ and $\lambda=(1-M)/2$. Then $M$ is an odd positive integer and the two possible eigenvalues are $\lambda,\lambda+M$.

For $g_0=g-N^{-1}\mathbf1$ we have $(T-\lambda I)g_0=M P g$ where $P$ projects onto the nontrivial characters of eigenvalue $\lambda+M$. The matrix $5^n P$ has integral entries, since these characters group into orbits under nonzero powers, each orbit contributing four or minus one to each unnormalized entry. The densities of centres, noncentres with $Tg=0$ and points with $Tg=1$ are respectively $1/N,(N-k-1)/N,k/N$. All are positive since $k\ge8$. The last two types differ by one in the value of $(T-\lambda I)g_0$. Thus $M\mid5^n$.

Now $M=5^j$ for $j\ge1$ and $N$ is a power of five. Eliminating $k$ gives
$$
 32N=M^4+6M^2+25 .
$$
For $j\ge2$ the right side has five-adic valuation two, forcing $N=25$, incompatible with $M\ge25$. Hence $M=5$, $k=8$ and $n=4$. This proves necessity.

In dimensions two and three the tile size $p=5$ or $13$ is prime. Returning to $D_n$, Frobenius gives $V_p f\equiv V^pf\equiv0\pmod p$ for its original centre indicator. At a centre this sum of $p$ indicators is positive, hence equals $p$. Every signed $p$-multiple of a root preserves centres. The roots generate $D_n$ since the differences $e_i-e_n$ and $2e_n$ do, so $pD_n$ is a period lattice.

## Rigidity and the number of centre sets

Every perfect code of radius one in $D_n$, $n\ge2$, is a coset of a sublattice. With coordinates fixed, distinct centre sets number 10, 104 and 300 respectively in dimensions two, three and four. In each dimension translations, coordinate permutations and sign changes act transitively.

### The prime-size cases

For $n=2,3$ we have the period lattice $pD_n$ for $p=N=5,13$ respectively. Coordinate reduction identifies $D_n/pD_n$ with $\mathbb F_p^n$, since $p$ is odd. Let $f$ denote the indicator there, with mean $\mu=1/p$, and use normalized Fourier coefficients. Put $\zeta=\exp(2\pi i/p)$. Any nonzero frequency $a$ with $\hat f(a)\ne0$ satisfies $\sum_{v\in V_n}\zeta^{a\cdot v}=0$. The prime cyclotomic polynomial forces the $p$ exponents to run through all residues. As $p>3$,
$$
 0=\sum_{v\in V_n}(a\cdot v)^2=4(n-1)\sum_i a_i^2\quad\text{in }\mathbb F_p .
$$
Hence these frequencies lie on the cone $Q(a)=\sum_i a_i^2=0$. Every totally isotropic space $U$ has $U\subseteq U^\perp$ by polarization, so $2\dim U\le n$. Two independent cone vectors cannot have sum on the cone, as this would give a totally isotropic plane.

Group the nonzero frequencies by lines $L$ through zero. Write $f=\mu+\sum_L h_L$, where $h_L$ is real of mean zero and depends only on $a_L\cdot x$ for a generator $a_L$. Projecting $f^2=f$ onto the nonzero frequencies of a line eliminates the products between distinct lines by the preceding observation. Thus
$$
 h_L^2-\mathbb E h_L^2+2\mu h_L=h_L .
$$
Take $h_L\ne0$. The function $u=\mu+h_L$ is the conditional centre density given $a_L\cdot x$, so lies in $[0,1]$. It is nonconstant with $u^2-u$ constant, and therefore takes precisely the values $v,1-v$ with $0\le v<1/2$. Its $p$ layer values sum to one. The larger occurs once, so $(p-2)v=0$. One layer is full and the other layers empty, proving that the centres form an affine hyperplane.

### From period ten to period five in dimension four

Extend the tiling to $\mathbb Z^4$ as before and work modulo ten. Every character is uniquely
$$
 \chi(x)=(-1)^{\eta\cdot x}\zeta^{a\cdot x},\qquad
 \eta\in\mathbb F_2^4,\quad a\in\mathbb F_5^4,\quad\zeta=\exp(2\pi i/5).
$$
Write $S_d=\sum_{t\in T}\chi(dt)$. On nontrivial frequencies in the Fourier support the dilation and square identities imply
$$
 S_1^2=6+S_2,\qquad S_2^2=6+S_2,\qquad S_2=S_4.
$$
Thus $S_2$ is three or minus two. The automorphism $\zeta\mapsto\zeta^2$ interchanges the two distinct cosine sums for the nonzero coordinate classes $\{\pm1\},\{\pm2\}$ of $a$. The equality $S_2=S_4$ implies equal multiplicities $l$ of these classes. Since their cosine sums add to minus one, $S_2=2(4-2l)-l=8-5l$. Hence $l=1$ or two and $Q(a)=0$ modulo five.

For $S_1$ include signs $\sigma_i=(-1)^{\eta_i}$. It is rational since it is $\pm3$ or $\pm2$, so the sign totals in the two nonzero classes agree, say at $z$. Let $z_0$ be the sign total on zero coordinates. Then $S_1=2z_0-z$. When $l=1$ we have $z=\pm1$, $z_0\in\{-2,0,2\}$ and $|S_1|=3$, forcing $z_0=2z$. When $l=2$ we have $z_0=0$ and $|z|=2$. In either case all four signs coincide. Both possible parity factors are identically one on $D_4$. Thus $5D_4$ is a period lattice of the original code and its indicator $g$ modulo five has Fourier support on $Z=\{a:Q(a)=0\}$.

### Recovering the plane

The finite Fourier transform of the cone is
$$
 \sum_{a\in Z}\zeta^{a\cdot y}=125{\bf1}_{y=0}+25{\bf1}_{Q(y)=0}-5 .
$$
Insert $5^{-1}\sum_{j=0}^4\zeta^{jQ(a)}$ for the indicator. The zero term gives $125{\bf1}_{y=0}$. In the others complete squares. Each of the four Gauss sums is $1+2\zeta^j+2\zeta^{-j}=\pm\sqrt5$, with product 25. Summing the phases $\zeta^{-Q(y)/(4j)}$ over nonzero $j$ gives the formula.

Write $E=\{g=1\}$, so $|E|=625/25=25$. Inversion on the Fourier support gives for $x\in E$
$$
 625=125+25\,|\{y\in E:Q(x-y)=0\}|-5\cdot25.
$$
Every difference is therefore isotropic. Translate one centre to zero. Polarization makes all the translated points mutually orthogonal, giving a totally isotropic span of dimension at most two. Its 25 points already belong to $E$ in these translated coordinates. This proves the plane assertion and hence rigidity.

### Counting the cosets

In dimensions two and three the exact-cover representatives give $2^2\,2!$ and $2\cdot2^3\,3!$ quotient maps respectively, since in order thirteen there are two orbits of nonzero points under sign and tripling. Maps with the same kernel differ precisely by a quotient automorphism. The respective kernel counts are $8/4=2$ and $96/12=8$. In dimension four choose two of the six lines in $\mathbb F_5^2$. Each contributes two sign orbits. Dividing $\binom62 2^4\,4!$ maps by $|\operatorname{GL}_2(5)|=24\cdot20$ gives twelve kernels. Multiplication by the respective indices gives 10, 104 and 300 cosets. The exact-cover classification shows that the kernels are equivalent up to coordinate permutations and sign changes. The proof uses the specified root ball at radius one.

## References

1. [Mladen Kovačević. Sidon Sets, Difference Sets, and Codes in $A_n$ Lattices](https://arxiv.org/abs/1409.5276)
2. [Tao Zhang, Yanlu Lian and Gennian Ge. On lattice tilings of the integer lattice by limited magnitude error balls B(n,2,1,1)](https://arxiv.org/abs/2301.05834)
3. [Ka Hin Leung, Yue Zhou. No lattice tiling of $\mathbb{Z}^n$ by Lee Sphere of radius 2](https://arxiv.org/abs/1808.08520)
4. [Peter Horak, Dongryul Kim. 50 Years of the Golomb--Welch Conjecture](https://arxiv.org/abs/1706.03589)
5. [Bocong Chen, Jing Huang, Gaojun Luo. The Golomb--Welch conjecture for arbitrary centre sets](https://arxiv.org/abs/2610.34291)
6. [Alex Iosevich, Doowon Koh, Sujin Lee, Thang Pham, Chun-Yen Shen. On restriction estimates for the zero radius sphere over finite fields](https://arxiv.org/abs/1806.11387)
