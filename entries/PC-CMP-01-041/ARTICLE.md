# Two signed unit errors with arbitrary centres

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-041 · First edition

## Abstract

For arbitrary centre sets the signed double-error ball tiles the integer lattice in dimensions at least two exactly in dimensions two and eleven.

## Setting and related work

Zhang, Lian and Ge treat the lattice version. The proof here uses the dilation method of Horak and Kim, and a contact argument for arbitrary centres. The ternary example is the classical Golay construction as presented by Hill.

## The dimension criterion

Let $n\ge2$, write $E=\{\pm e_i:1\le i\le n\}$ and set

$$
\begin{gathered}
T=\{0\}\cup E,\qquad V=T\cup\{\pm e_i\pm e_j:i<j\},
\\
k=2n+1,\quad c=k-3,\quad N=|V|=2n^2+1.
\end{gathered}
$$

**Theorem.** The integer lattice admits a tiling by translates of $V$ exactly for $n=2,11$. In dimension eleven, the support of every translation-invariant probability on tilings consists of configurations with period six in every coordinate.

Zhang, Lian and Ge prove the dimension criterion for lattice centres when $n\ge3$ in their Theorem 1.1. We retain the idea of squaring a sum of steps and comparing residues modulo three. The local contacts in this proof may depend on the centre.

### Averages and step identities

Write $A_d h(x)=\sum_{a\in A}h(x+da)$, suppress $d=1$ and use products for composition. A tiling has centre indicator $f$ with $Vf=1$ by symmetry. Then

$$
V_df=1\quad(\gcd(d,N)=1),\qquad T_d^2=2V_d+cI+T_{2d}.
$$

For the first identity use the dilation argument of Horak and Kim. If $V_df=1$ and $p$ is prime with $p\nmid N$, commuting shifts give $V_{pd}f\equiv V_d^pf=N^{p-1}\equiv1\pmod p$. The nonnegative difference $V_{pd}f-1$ is killed by $V_d$, which includes the identity. Iterate over prime factors. The second identity counts pairs of steps, with coefficient $2+c+1=k$ at zero.

The tiling space is closed in the compact product of two-point spaces. If nonempty it carries an invariant probability $\mu$. Average translates of one configuration over growing cubes and take a weak limit along a subsequence. The boundary fraction tends to zero. For any such measure and any translation-covariant local quantity write $\langle h\rangle=N\int h(0)\,d\mu$. Thus $\langle1\rangle=N$ and $\langle f\rangle=1$. Symmetric step sums are self-adjoint under this averaging. A nonnegative local quantity of mean zero vanishes everywhere on the support, since positivity defines an open event and the support is invariant. We specify when a conclusion uses this restriction.

Put $F_d=T_df$, $F=F_1$, $R=F_3$ and $X=TT_2 f$. For admissible dilations $f\le F_d\le1$. In particular $F,F_2,F_4$ are binary. At a centre, for $d=1,2$,

$$
T_dT_{2d}f=F_{3d}.
$$

Indeed for $u,v\in T$ and $u\ne v$ the displacement $u+2v$ is a nonzero element of $V-V$. On different axes write it as $(u+v)-(-v)$. The same formula works if either step vanishes or they are opposite. Distinct centres cannot differ by such a vector times $d$.

Write $r=\langle fR\rangle=\langle FF_2\rangle$ and $r_2=\langle fF_6\rangle=\langle F_2F_4\rangle$. Moving step sums from one factor to the other yields

$$
\begin{aligned}
\langle X\rangle&=k^2,\\
\langle XF\rangle&=\langle F_2(2+cf+F_2)\rangle=4k-3,\\
\langle X^2\rangle&=\langle(2+cf+F_2)(2+cf+F_4)\rangle\\
&=4N+k^2+4k-9+r_2 .
\end{aligned}
$$

Cubing $T$ modulo three and keeping the pairs $(v,v),(-v,v)$ in $X$ give

$$
X\equiv R-2k-cF\pmod3,\qquad X\ge R+F-f .
$$

### Dimensions divisible by three

Here $k\equiv1\pmod3$ and $3\nmid N$, so $R,F_6$ are binary and $r=r_2=1$. We have $X\equiv1+R-F\pmod3$ and $X\ge1$. Put $a=k-\langle FR\rangle\le k-1$. The residues zero and two each have mass $a$, and residue one has mass $N-2a$. For positive integers $t$,

$$
(t-1)(t-2)/2\ge 3\lfloor t/3\rfloor-2\,1_{\{t=3\}} .
$$

Check $t=1,\ldots,4$ directly. At five the inequality is strict and the left side then increases by at least four per step. Averaging at $X$, using $2N=k^2-2k+3$ and mean residue mass $N$, gives

$$
N-1\ge k^2-N-2\langle1_{\{X=3\}}\rangle,\quad
k-1\le\langle1_{\{X=3\}}\rangle\le a\le k-1 .
$$

On the support $FR=f$ and all noncentres with $F=1$ have $X=3$. At centres $X=1$. This would give $\langle XF\rangle=3k-2$, contradicting $4k-3$.

### Dimensions congruent to one modulo three

Now $3\mid k,c,N$. Put $Z=TR$. Modulo three,

$$
Z\equiv T^4 f
=2k^2+c(2+cf+F_2)+2k+cF_2+2+cf+F_4
\equiv2+F_4 .
$$

The diagonal terms give $Z\ge F_4$. Hence $A=Z-2-F_4$ is nonnegative. Since $VA=k^2-2N-k=c$, we have $A\le c$ and $\langle A\rangle=c$. Use $(Z-2)^2\le F_4+(c+2)A$ to get

$$
\langle Z^2\rangle\le4N+4(2k-3)+k+(c+2)c=3k^2+k-3 .
$$

But $V_3 f\equiv V^3f=N^2\equiv0\pmod3$ includes $f$, so $V_3f\ge3f$. Also $F_6\ge f$. Move the step sums as above, using $VR=k$, to obtain

$$
\begin{aligned}
\langle R^2\rangle&=\langle f(2V_3 f+cf+F_6)\rangle\ge k+4,\\
\langle Z^2\rangle&=2k^2+c\langle R^2\rangle+
\langle F_2(2V_3f+cf+F_6)\rangle\\
&\ge2k^2+c(k+4)+6+c+1=3k^2+2k-8 .
\end{aligned}
$$

The difference $k-5$ is positive already for $n=4$.

### Dimensions congruent to two modulo three

Assume $n\ge5$, so $k\ge11$ and $k\equiv c\equiv2\pmod3$. Away from centres the residue forces $X\ge2+R+F$, and at centres $X=R$. The nonnegative slack in $X\ge2+R+F-3f$ is killed by $V$ since $k^2-2N-2k+3=0$. Applying $T$ to the resulting identity gives a second one. Both hold in every tiling.

$$
X=2+R+F-3f,\qquad TR=(c-1)F_2+F_4+3F .
$$

Multiply the first by $F$ and average. This gives $\langle RF\rangle=k=\langle R\rangle$. Hence $R=RF$ on the support. At each centre $TR=k$ by the second identity. With $D=k-r$ and $D_2=k-r_2$, comparison of the two expressions for $\langle X^2\rangle$ gives

$$
\langle R(k-R)\rangle=6D+D_2 .
$$

Indeed the square of the first identity has average $4N+11k-9+\langle R^2\rangle-6r$. The deficits $D,D_2$ count missing centres at distances three and six along directed axes from a centre, in the normalized average.

### Contact segments

Work on the support. For a centre $x$, a direction $v\in E$ and $y=x+v$, call the direction a contact if $x+3v$ is a centre. There are $R(x)-1$ contacts. The displacement test for $v+2u$ gives $F_2(y)=1$ precisely for contacts. In $y+T$, the points with $F=1$ are $x,y$ and, for a contact, $y+v$, since $TF(y)=2+F_2(y)$. Thus

$$
\begin{aligned}
R(x)+R(y)&=3+F_4(y)&&\text{without contact},\\
R(x)+R(y)+R(y+v)&=k-1+F_4(y)&&\text{with contact}.
\end{aligned}
$$

Call a noncentre with $F=1$ high if $R=k-3$. This is the largest possible value since $3+R(y)=X(y)\le k$. Equality requires $F_2=1$ throughout $y+T$, hence a contact. During a contact $F_2=1$ at $x,y,y+v$. If $y$ is not high, choose $z\in y+T$ with $F_2(z)=0$. Then $F(z)=0$, so $R(y)\le TR(z)=F_4(z)\le1$. Apply this from both ends of a contact.

A centre with $R(x)<k$ has a missing contact, hence $R(x)\le4$. If $R(x)=1$, every neighbour contributes at least two to $TR(x)$, which is impossible. If $R(x)=2$, there is one contact $v$. The $k-2$ other neighbours contribute at least one each and $x-v$ contributes at least two since $F_4(x-v)=1$. This again exceeds $k$.

For $R(x)=3,4$ a contact must have a high interior point since $4+1+1<k-1$. This rules out four, since $4+k-3>k$. For three, exactly one interior point is high and the other contributes zero. If $R(x)=k$ all neighbours contribute zero. We are left with two kinds of centre with $R(x)=3$.

* In type I one immediate neighbour is high. Every other neighbour has value zero by $TR(x)=k$. The two contact directions are opposite, since a contact $v$ without the reverse contact would force $R(x-v)=1$.
* In type II neither immediate contact neighbour is high. Both have value zero. The other $k-3$ neighbours each have value at most one and their sum is $k-3$, so each contributes one.

### Midpoints and periods

Let $a,b$ be the masses of centres of types I and II. Each point with $F=1$ belongs to exactly one translate of $T$ about a centre. Summing within these translates and using invariance gives

$$
D=(k-3)(a+b),\qquad
\langle R(k-R)\rangle=3D+3(k-3)a+(k-1)(k-3)b .
$$

It follows that $D_2=(k-4)(k-3)b$. Count the directed segments $x,x+3u,x+6u$ with first point a centre and last point a noncentre by their midpoint. A centre midpoint has the reverse contact but misses the forward one. It is of type II and contributes at most two segments. A noncentre midpoint has positive $R$ and cannot be high. Indeed at a high point $y=z+v$ with centre $z$, the positions $y-3v=z-2v$ and $y+3v=z+4v$ are excluded by the original and doubled difference tests. All $k-3$ remaining directions lead to centres and are paired by opposition. Thus a noncentral midpoint has $R=1$ and contributes at most one segment. Such points have mass $(k-3)b$. Translating each count to its midpoint gives

$$
(k-4)(k-3)b=D_2\le2b+(k-3)b=(k-1)b .
$$

Since $k\ge11$, we have $b=D_2=0$. Every centre on the support has a centre six steps away in every signed direction. This proves the period assertion there. It does not yet exclude isolated violations in other configurations.

### The ternary obstruction

Take a configuration on the support and set $g(z)=f(2z)$. Then $Vg=1$ and $g$ has period three. On $\mathbb F_3^n$, $V$ becomes a Hamming ball of radius two. Thus $N\mid3^n$ and $(T^2-T-cI)g=2$. At weight $j$ the multiplier of $T$ is $k-3j$. Some nonconstant Fourier coefficient is nonzero, so $M=\sqrt{4c+1}=\sqrt{8n-7}$ is an odd integer. The two possible nontrivial eigenvalues are $\lambda=(1-M)/2$ and $\lambda+M$. For the projection $P$ onto nontrivial frequencies with the latter eigenvalue,

$$
(T-\lambda I)(g-N^{-1})=M P g .
$$

Conjugate pairs of cubic roots sum to integers, so $3^n P$ has integral entries. The noncentres with $Tg=1,0$ number $(k-1)3^n/N$ and $(N-k)3^n/N$, both positive. Subtract values at one of each and multiply by $3^n$. Hence $M\mid3^n$. Write $M=3^\ell$, with $\ell\ge1$. Substitution gives

$$
32N=M^4+14M^2+81 .
$$

For $\ell\ge3$ the right side has 3-adic valuation four. This forces $N=81$, incompatible with $M\ge27$. The exponents one and two give dimensions two and eleven. Dimension two works with $3\mathbb Z^2$.

## The ternary construction

Number the eleven coordinates from zero to ten. Use the cyclic construction of the ternary Golay code as in Hill, Chapter 12. Over $\mathbb F_3$ take

$$
p(X)=X^5+X^4-X^3+X^2-1,\qquad G=\{p(X)q(X):\deg q<6\}
$$

with zero included. Identify polynomials with their coefficient vectors in increasing degree. The weight enumerator is

$$
1+132z^5+132z^6+330z^8+110z^9+24z^{11}.
$$

To reproduce the count, start with the zero vector and for $j=0,\ldots,5$ take the union of the current list with its two translates by $\pm X^j p$. Leading degrees distinguish all choices. Count nonzero coordinates of each resulting vector. Minimum distance five makes the 243 residues of the ball modulo $p$ distinct. They exhaust the residue space. Thus the preimage of $G$ under reduction modulo three tiles, completing the existence proof.

## References

1. [Tao Zhang, Yanlu Lian and Gennian Ge. On lattice tilings of the integer lattice by limited magnitude error balls B(n,2,1,1)](https://arxiv.org/abs/2301.05834)
2. [Peter Horak, Dongryul Kim. 50 Years of the Golomb--Welch Conjecture](https://arxiv.org/abs/1706.03589)
3. [Raymond Hill. A First Course in Coding Theory, Chapter 12, Theorem 12.21](https://sites.math.rutgers.edu/~zeilberg/akherim/RHcoding.pdf#page=168)
