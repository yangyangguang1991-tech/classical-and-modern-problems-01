# Counting signed double-error tilings

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-043 · First edition

## Abstract

Dimension eleven has 153,001,820,160 centre sets, 147,087,360 translation classes and four classes under translations and signed coordinate permutations. Dimension two admits arbitrary sequences of strip offsets.

## Setting and related work

Zhang, Lian and Ge solve the lattice existence problem. We use the dilation argument of Horak and Kim and ideas from Greenfeld and Tao on common zeros. Hill gives the cyclic construction. The reduction of arbitrary perfect slices to affine Golay codes uses the uniqueness theorem of Delsarte and Goethals.

## Contents

- [The dimension criterion](#the-dimension-criterion)
- [The ternary construction](#the-ternary-construction)
- [Periods for every centre set in dimension eleven](#periods-for-every-centre-set-in-dimension-eleven)
- [Classification and enumeration](#classification-and-enumeration)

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

## Periods for every centre set in dimension eleven

**Theorem.** Every tiling of $\mathbb Z^{11}$ by $V$ has periods $6e_i$ for all eleven coordinates.

We must pass from the support of an invariant measure to an arbitrary tiling. To do this we first obtain a common period without specifying its size. The argument uses simultaneous zeros of dilation multipliers, a method also used in the theory of translational tilings by Greenfeld and Tao.

### Multipliers

View the bounded sequence $f-1/243$ as the Fourier coefficients of a distribution on the eleven-dimensional torus. Pair it with the rapidly decaying Fourier coefficients of a smooth test function, using opposite indices. The series converges absolutely and defines a distribution of finite order by repeated integration by parts. Write

$$
S_j(\theta)=1+\sum_i2\cos(2\pi j\theta_i).
$$

For every positive $j$ prime to three, $V_j f=1$. The pointwise slack argument for $X$ applies at step $j$, since $j,2j,4j$ are admissible and the displacement test is unchanged. It gives $T_jT_{2j}f=2+F_{3j}+F_j-3f$. Both affine identities also hold at the constant $1/243$. Subtracting them at that constant and transforming shows that the distribution is supported on the closed set $\mathcal S$ defined by

$$
S_j^2=20+S_{2j},\qquad S_{3j}=S_j(S_{2j}-1)+3
\quad(3\nmid j).
$$

Indeed one can divide by a nonvanishing multiplier locally. Negative indices follow by symmetry.

### Bounded orbits and the absence of lines

Each such $S_j$ has bounded forward orbit under $P(t)=t^2-20$, since its iterates are $S_{2^a j}$. Any absolute value greater than five escapes. Thus all the iterates lie in

$$
[-5,-\sqrt{15}]\cup[\sqrt{15},5].
$$

The set of starting values with bounded orbit contains no interval of positive length. Every successive image of such an interval would stay in one of the two components and grow in length by a factor at least $2\sqrt{15}$.

If $\theta+t v$ lay in $\mathcal S$ for all real $t$ and some nonzero real vector $v$, each $S_j$ with $3\nmid j$ would therefore be constant along it. The second identity makes $S_l$ constant for every $9\nmid l$. Linear independence of exponentials of distinct real frequencies eliminates all contributions from moving coordinates. With $r$ stationary coordinates, $1-2r\le S_l\le1+2r$ for these indices.

Fix a nonzero speed $a=|v_i|$ and put $z_i=\exp(2\pi\mathrm i\,\operatorname{sgn}(v_i)\theta_i)$ for the indices with this speed. The coefficients of frequency $la$ give

$$
\sum_{|v_i|=a}z_i^l=0\qquad(1\le l\le8).
$$

If this group had $q\le8$ members, Newton's identities would make their product zero. Thus at least nine coordinates move and $r\le2$. The lower bound $1-2r\ge-3$ forces both $S_1,S_2\ge\sqrt{15}$. Consequently $S_3\ge\sqrt{15}(\sqrt{15}-1)+3>5$, contrary to the upper bound.

### Rational points and bounded differences

For each $\theta\in\mathcal S$ every $(1+3q)\theta$ lies in $\mathcal S$ by reindexing the equations. The cyclic subgroups generated by $3\theta$ have uniformly bounded orders. Otherwise, by partitioning the torus into shrinking cubes and subtracting two elements in a common cube, one obtains $\theta_b\in\mathcal S$ and nonzero $u_b\in\langle3\theta_b\rangle$ tending to zero. Pass to a subsequence with $\theta_b\to\theta$ and $u_b/|u_b|\to v$ in small real representatives. For each real $t$ let $q_b$ be a nearest integer to $t/|u_b|$. Then $\theta_b+q_b u_b\to\theta+t v$, a forbidden line by closedness. A common denominator $L$ now exists and $\mathcal S$ is finite.

A distribution of order $h$ on this finite support kills a test function whose derivatives through order $h$ vanish at every support point. To see this, cut off in balls of radius $\delta$ about those points with cutoffs equal to one on the half-radius balls. Derivatives of order $a$ of the cutoffs are $O(\delta^{-a})$. Taylor's formula gives $o(\delta^{h-b})$ for derivatives of order $b\le h$ of the test function. Hence the products tend to zero in the $C^h$ norm, and removing their complement leaves the pairing unchanged. In particular multiplication by $(e^{2\pi\mathrm i L\theta_i}-1)^{h+1}$ annihilates the distribution. Returning to sequences gives

$$
(\tau_{Le_i}-I)^{h+1}f=0,
$$

where $\tau$ denotes translation. Along each progression the sequence is a polynomial of degree at most $h$ by finite differences, hence constant by boundedness. The translation orbit is finite. Its uniform probability has the original tiling in its support. The six-step conclusion of the dimension criterion now applies to it.

## Classification and enumeration

**Theorem.** With coordinates fixed there are $153\,001\,820\,160$ centre sets in dimension eleven. Up to translation there are $147\,087\,360$. Allowing signed coordinate permutations as well gives four classes. In dimension two there are continuum many centre sets.

Write $\epsilon=x\bmod2$, $y=x\bmod3$ and $\pi_i$ for deletion of coordinate $i$. An affine Golay code is an image of $G$ under signed permutations and translations over $\mathbb F_3$. We use the uniqueness theorem of Delsarte and Goethals for unrestricted codes with the Golay parameters. Every permutation of the alphabet of size three is affine, so this theorem gives precisely the equivalence needed here.

Every centre set in dimension eleven is of one of the following forms.

1. Take all $x$ with $y\in A$ for a fixed affine Golay code $A$.
2. Choose $i$ and distinct affine Golay codes $A,B$ with $\pi_i A=\pi_i B$. Take those $x$ for which $y\in A$ when $\sum_{j\ne i}\epsilon_j$ is even and $y\in B$ when it is odd.

### Why at most one coordinate can switch

By the period theorem the centre indicator is a function on $\mathbb F_2^{11}\times\mathbb F_3^{11}$. Each parity slice is a ternary perfect code by $V_2 f=1$. It has 729 words at distance at least five, so is an affine Golay code. At the character $(-1)^{\eta\cdot\epsilon}\exp(2\pi\mathrm i a\cdot y/3)$ let $w,h$ be the weights of $a,\eta$ and $b$ the size of their common support. The multipliers of $T,T_2,T_3$ are

$$
t=23-3w-4h+6b,\qquad t_2=23-3w,\qquad t_3=23-4h .
$$

For each nontrivial frequency present, $t_2^2=20+t_2$, $t^2=20+t_2$ and $t_3=t(t_2-1)+3$. Thus $t_2=5,-4$ and $w=6,9$, respectively. When $t=t_2$ we get $h=0$. Otherwise $t=-t_2$, $t_3=-17$, $h=10$ and $b=w-1$. Let $\eta_i$ have ones except at $i$. Consequently

$$
f(\epsilon,y)=u(y)+\sum_i(-1)^{\eta_i\cdot\epsilon}d_i(y),
\qquad \sum_{y_i\in\mathbb F_3}d_i(y)=0 .
$$

The sum is at fixed remaining coordinates, since all frequencies of $d_i$ have $a_i\ne0$. For fixed $y$ the weight-two coefficients in $f^2=f$ give $2d_i(y)d_j(y)=0$ for $i\ne j$, as each pair has a distinct sum $\eta_i+\eta_j$.

Write $1_A(y)=f(0,y)$. Define $1_{B_i}(y)=1_A(y)-2d_i(y)$. This is binary because at most one term varies at each $y$ and its sign takes both values. There is no need to realize a parity vector flipping just one sign simultaneously at all points. This function has mean $1/243$ and only nonconstant ternary weights six and nine. Since $2V=T^2-20I-T_2$ kills both weights, $V1_{B_i}=1$ on the ternary space. Hence $B_i$ is also an affine Golay code. Its projection agrees with that of $A$ by the zero fibre sum, and each fibre contains at most one codeword.

If $d_i$ is nonzero, then $A,B_i$ are distinct affine six-spaces and $|A\setminus B_i|\ge3^6-3^5=486$. These differences are pairwise disjoint in a set of size 729. Thus only one index can occur globally.

Conversely, the sum and difference of $1_A,1_B$, divided by two, give $u,d_i$. The nonconstant weights are six and nine by perfect coverage, and projection equality removes $a_i=0$ from the difference. All resulting nonconstant frequencies satisfy $t^2=20+t_2$. The constant coefficient is $1/243$, proving $Vf=1$. The first family consists of lattice cosets. A lattice coset in the second would have index 243 and period lattice containing $6\mathbb Z^{11}$. Its quotient exponent would divide both 243 and six, forcing all $3e_j$ to be periods, impossible for a genuine switch.

### Stabilizer and completions

Let $L$ have rows $X^j p$ for $0\le j<6$. The weight-five supports form 66 blocks. Each supports just two opposite words by minimum distance. Two blocks cannot share four points, since one choice of sign cancels at least two of the four common entries, giving weight at most four. As $66\binom54=\binom{11}4$, each four-set $Q$ has a unique fifth point $b(Q)$.

Enumerate ordered images of $0,1,2,3$. The image of $9=b(0123)$ is forced. Choose the image of 4 from the six unused points. The relations

$$
b(0124)=7,\quad b(0134)=8,\quad b(0128)=10,\quad b(0137)=5
$$

then force all images except that of 6, which is the remaining point. Reject collisions and test all 66 blocks. Fix the sign at zero to be positive. For each $j\ne0$ take any block through $0,j$. The ratio of entries of a weight-five word on it and the corresponding ratio on its image determine the sign at $j$. Test the images of the six rows in $G$ and include global negation. Of $47\,520$ candidates, $7\,920$ preserve the blocks and each has two sign lifts. This enumeration also gives transitivity on the eleven coordinates. Counting cosets of each linear image gives

$$
M=243\cdot 2^{11}\cdot11!/15\,840=1\,254\,113\,280 .
$$

Normalize $A$ to $G$ and retain the transformed deletion position. The punctured generator still has rank six. Any affine completion is obtained by inserting $u\cdot v+s$ on the input $u\in\mathbb F_3^6$. Define

$$
K_i=\{u:\operatorname{wt}(\pi_i(uL))=4\},\quad
W_i=\{v:u\cdot v\ne0\text{ for all }u\in K_i\}.
$$

The punctured distance is at least four, so this is exactly the condition for the completion to have distance at least five. Such a completion is perfect by cardinality. Enumerating the $729$ inputs and $729$ possible columns for each $i$ gives

$$
|K_i|=60,\quad W_i=\{\pm L_{\bullet i},\ \pm\mathbf1\},\qquad
\mathbf1=(1,1,1,1,1,1)^{\mathsf T}.
$$

There are twelve choices including the constant and eleven alternatives to $A$. The zero parity slice recovers $A$ and the unique varying coefficient recovers $i,B$. Thus there are $121M=151\,747\,706\,880$ switched sets and $122M$ sets in all.

### Translation orbits and the four symmetry classes

Translations act independently on the ternary coordinates and the parity bit controlling the switch, by the Chinese remainder theorem. For a switched set, write $a=L_{\bullet i}$. If $v=a$ and $s\ne0$, the two layers are parallel cosets. A translation that preserves both has ternary part in $G$. A translation exchanging them would send the displacement of the two cosets to its negative in the quotient, impossible in characteristic three. The orbit size is $2\cdot3^{11}/3^6=486$.

If $v\ne a$, the two direction spaces are different, so no translation can exchange the layers. Their intersection has dimension five, by the single equation $u\cdot(v-a)=0$. The orbit size is $2\cdot3^{11}/3^5=1458$. Translations preserving $A$ can remove $s$, since $u\mapsto u\cdot(a-v)$ is onto. The unswitched orbit size is 243. Summing gives

$$
M/243+22M/486+99M/1458=147\,087\,360 .
$$

For the larger symmetry group we may take $i=0$ by transitivity. Global negation identifies the two parallel choices. The case $v=-a$ is distinguished among nonparallel pairs by the property that reflection of the deleted coordinate takes one direction space onto the other. This property is unchanged on exchanging the two layers or applying any signed coordinate permutation or translation. The two remaining columns $\pm\mathbf1$ are equivalent. An explicit monomial automorphism of $G$ sends coordinate $j$ to $m_j$ with sign $\sigma_j$, where

$$
\begin{aligned}
m&=(0,1,2,4,9,8,10,3,6,7,5),\\
\sigma&=(+,-,+,+,-,+,+,+,-,-,-).
\end{aligned}
$$

It fixes coordinate zero with positive sign. On each generator row the image is in $G$ and its coordinate sum is the negative of the original sum modulo three. Each row of $L$ sums to one, so the map interchanges the two remaining graphs. The program also counts 360 such maps with this sign normalization and the sum reversal property. Thus the unswitched, parallel, reflected and remaining cases form four distinct classes.

### Dimension two

Here $V$ is the full three-by-three square. After possibly exchanging the axes, every centre set has the form

$$
\{(3j+a_k,3k+b):j,k\in\mathbb Z\},\qquad
b,a_k\in\{0,1,2\}.
$$

The three-point intervals covering a horizontal row have centre abscissas in one residue class modulo three. If adjacent rows have different residues, no square crosses their boundary. Every vertical line then has a common cut, forcing all horizontal cuts three rows apart. Each strip can choose its own residue. If all row residues agree, the vertical cuts align and exchanging axes gives the same description. Conversely every such choice tiles. Arbitrary two-sided sequences of offsets give continuum many possibilities.

## References

1. [Tao Zhang, Yanlu Lian and Gennian Ge. On lattice tilings of the integer lattice by limited magnitude error balls B(n,2,1,1)](https://arxiv.org/abs/2301.05834)
2. [Peter Horak, Dongryul Kim. 50 Years of the Golomb--Welch Conjecture](https://arxiv.org/abs/1706.03589)
3. [Raymond Hill. A First Course in Coding Theory, Chapter 12, Theorem 12.21](https://sites.math.rutgers.edu/~zeilberg/akherim/RHcoding.pdf#page=168)
4. [Rachel Greenfeld and Terence Tao. The structure of translational tilings in the integer lattice](https://arxiv.org/abs/2010.03254)
5. [P. Delsarte and J. M. Goethals. Unrestricted codes with the Golay parameters are unique](https://doi.org/10.1016/0012-365X(75)90047-3)
