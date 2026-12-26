# Real levels and critical scaling in a homogeneous chain

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-086 · First edition

## Abstract

For real couplings at both ends of a uniform path we count the limiting nonreal fraction and give the joint weak law of the real parts and scaled imaginary parts. In a one-way critical window the exact eventual count depends on the length modulo four. A further expansion decides the next threshold, including equality.

## Setting and related work

Guo and coauthors and Wang, Jin and Song study secular equations of this type. Wang, Zhang and Song already obtained the fraction in their positive-coupling regime. Hetényi and Dóra examine off-circle translation factors. The distinctions between these counts are specified in the proof.

## End couplings in the uniform path

Take $N\ge3$ sites, zero diagonal, unit nearest-neighbour hopping, and real corner entries $H_{1N}=a$, $H_{N1}=b$. A diagonal similarity can convert reciprocal bulk factors $\exp(\pm g)$ to unit hopping at the expense of changing the corner entries. In our limit it is the transformed entries that are held fixed. Write $P=ab$, $Q=a+b$ and $U_j(\cos\theta)=\sin((j+1)\theta)/\sin\theta$. The open path determinant of length $j$ is $U_j(E/2)$ by the three-term recurrence. Expansion in the corners gives the known secular equation

$$
U_N(E/2)-P U_{N-2}(E/2)-Q=0.
$$

Indeed the two linear terms are minus the respective corner entries and using both removes the two endpoints with negative sign. The angular equation below is a form of the boundary equations studied by Guo and coauthors and by Wang, Jin and Song. For positive couplings the complex fraction in the regime considered by Wang, Zhang and Song already appears in their equations (14) and (57), with the corresponding large-size mode condition in (53).

### Counting with algebraic multiplicity

For $a=b$ the matrix is real symmetric. For $a\ne b$ the limiting fraction of nonreal energies is

$$
1-\frac2\pi\arcsin\left(\min\left(1,\frac{|1-ab|}{|a-b|}\right)\right).
$$

For example, with $(a,b)=(c,0)$ the limiting real fraction is one for $|c|\le1$ and $(2/\pi)\arcsin(1/|c|)$ otherwise.

There is a joint weak limit of the empirical measures of $(\Re E,N\Im E)$. Draw $\theta$ uniformly on $(0,\pi)$ and an independent sign with equal probabilities. For $P\ne1$ define

$$
R(\theta)=\sqrt{(1-P)^2\cot^2\theta+(1+P)^2},\qquad
\eta(\theta)=\operatorname{arcosh}\max(1,|Q|/R(\theta)).
$$

Assign any value at an isolated zero of $R$. The limit is the law of $(2\cos\theta,\pm2\sin\theta\,\eta(\theta))$. For $P=1$ use the constant $\eta=\operatorname{arcosh}(|Q|/2)$.

**Proof.** Substitution of $E=2\cos\theta$ in the open strip $0<\Re\theta<\pi$ gives

$$
(1-P)\cot\theta\sin(N\theta)+(1+P)\cos(N\theta)=Q.
$$

First take $P\ne1$. Remove arbitrarily short neighbourhoods of the endpoints, the equality $R=|Q|$ and any zero of $R$. There are finitely many such exceptional angles. On each remaining closed interval put $x_j=2\pi j/N$, $\theta=x_j+w/N$. Freezing the coefficient at $x_j$ gives a shifted cosine with amplitude $R(x_j)$. Its two roots modulo $2\pi$ are simple and uniformly separated. They are real for $R>|Q|$ and otherwise have imaginary parts $\pm\eta$. Choose continuous bounded branches on the interval.

On bounded sets of $w$ the freezing error is $O(1/N)$, while the derivative at each frozen root has modulus bounded away from zero. On circles of radius $K/N$ about these roots in the $w$ variable, the linear term dominates both its quadratic remainder and the freezing error for fixed large $K$ and large $N$. Rouché's theorem gives exactly one root inside each circle. A real frozen root has a conjugation-invariant circle and therefore gives an exactly real root. Distinct grid cells yield disjoint circles for large $N$. For bounded differences of cell indices use continuity and separation modulo $2\pi$, and for larger differences use boundedness of the branches.

After discarding a bounded number of endpoint cells an interval $I$ contributes $N|I|/\pi+O(1)$ distinct energies since cosine is injective in the strip. Degree $N$ bounds the total fraction missed by the removed angular length divided by $\pi$ in the limit. Taylor expansion and Riemann sums give the weak limit on letting this length go to zero. The conjugation and separation arguments count real roots separately, since weak convergence alone does not decide that count. Finally $R<|Q|$ is equivalent to $|a-b|\sin\theta>|1-ab|$, giving the formula.

For $P=1$ the equation reduces to $2T_N(E/2)=Q$ with $T_N(\cos\theta)=\cos(N\theta)$. Real nonzero reciprocal entries give $|Q|\ge2$. At equality the matrix is symmetric. For $|Q|>2$ put $\eta=\operatorname{arcosh}(|Q|/2)$ and take angles $(2\pi j+\delta+i\eta)/N$, $0\le j<N$, where $\delta=0$ for $Q>0$ and $\pi$ otherwise. The resulting energies are distinct and at most two are real. Folding the angles about $\pi$ yields the asserted two signs. At equality the same list at $\eta=0$ counts multiplicities by continuity.

For comparison, Hetényi and Dóra report a fraction about 0.8447 for translation factors off the unit circle near their Figure 10. With bulk hopping normalized to one their parameters give $a=-3,b=-0.1$. The limiting nonreal energy fraction here is $1-(2/\pi)\arcsin(7/29)$, approximately 0.8448004. A real bound-state energy can have a translation factor off the circle, so the finite counts need not coincide.

### A one-way critical window

Set $b=0$, $m=N+1$, $a=1+A/m^2$ with fixed $A\ge0$, and $\mathcal D_N=-N\pi/2+2\pi\mathbb Z$. Along each fixed residue class modulo four, for all sufficiently large $N$ the exact nonreal count is

$$
2\,\#\{d\in\mathcal D_N:d^2<2A\}.
$$

For each selected $d$ there is a pair

$$
E_\pm=-2d/m\ \pm\ 2i\sqrt{2A-d^2}/m^2+O_A(m^{-3}).
$$

For $N$ divisible by four the first pair appears for $A>0$. For odd $N$ the first threshold is $\pi^2/8$. For $N$ two modulo four two pairs start simultaneously above $\pi^2/2$.

The simple zeros of $U_N(E/2)$ correspond to $\theta=j\pi/m$, $1\le j\le N$. Each inner lobe has one critical point by Rolle's theorem and degree. Raising a positive level through a positive maximum removes two real intersections. At equality the double root still counts twice. The exterior monotone branches extend to infinity and do not change this count.

The midpoint of each positive inner lobe is $\theta_d=\pi/2+d/m$, with $d\in\mathcal D_N$ and $\sin(m\theta_d)=1$. Its height is $\sec(d/m)\ge1+d^2/(2m^2)$, strictly greater for $d\ne0$. Thus only finitely many $d$ can contribute. At $d=A=0$ the centre is a real double root. For a bounded $d$, writing the maximum as $\theta_d+v/m$ gives $\tan v=\tan((d+v)/m)/m$, hence $v=O_A(m^{-2})$ because $|v|<\pi/2$. The height is $1+d^2/(2m^2)+O_A(m^{-4})$. This proves the strict threshold rule including its boundary.

Now use $\theta=\theta_d+w/m^2$. On bounded complex $w$ sets the difference of the two sides multiplied by $m^2$ is $(d^2-2A-w^2)/2+O_A(1/m)$. The two simple roots for a selected $d$ give the stated expansion. The real-root count already accounts for the rest of the degree.

### Resolving a threshold at the next scale

For fixed $d$ one can resolve the narrower window $a=1+d^2/(2m^2)+B/m^4$. Write $u=m^{-2}$. The equation for the maximum is analytic in $(v,u)$ near zero, since $\sqrt u\tan((d+v)\sqrt u)$ has a convergent expansion in $u$. The right side has zero derivative with respect to $v$ at $u=0$, whereas $(\tan v)'=1$ at the origin, so the implicit equation yields $v=du+O_d(u^2)$. The height $\cos v\sec((d+v)/m)$ is

$$
1+\frac{d^2}2u+\left(\frac{d^2}2+\frac{5d^4}{24}\right)u^2+
\left(\frac{d^2}2+\frac{7d^4}{12}+\frac{61d^6}{720}\right)u^3+O_d(u^4).
$$

The unknown coefficient of $u^2$ in $v$ cancels in the displayed cubic term because the first-order location is stationary for the quadratic correction. Thus for fixed $B$ the lobe loses two real roots eventually exactly when $B>d^2/2+5d^4/24$. At equality the cubic term is positive for nonzero $d$, while the central maximum for $d=0$ is exactly one.

### Integer root counts

The program forms $m^2U_N(E/2)-(m^2+A)$ by recurrence. Its Sturm sequence uses negative remainders with positive rescaling, and the difference of sign variations at the two infinities counts real roots. All 60 polynomials are square-free. The entries below count nonreal roots.

| Length | $A=1$ | $2$ | $5$ | $12$ | $20$ |
|---|---:|---:|---:|---:|---:|
| 20 | 2 | 2 | 2 | 2 | 2 |
| 40, 80 | 2 | 2 | 2 | 2 | 6 |
| 21, 23, 41, 43, 81, 83 | 0 | 2 | 2 | 4 | 4 |
| 22, 42, 82 | 0 | 0 | 4 | 4 | 4 |

At $N=20,A=20$ the count is two although the eventual count is six. This shows why the size qualification in the theorem is needed.

## References

1. [Cui-Xian Guo, Chun-Hui Liu, Xiao-Ming Zhao, Yanxia Liu, Shu Chen. Exact solution of non-Hermitian systems with generalized boundary conditions: size-dependent boundary effect and fragility of skin effect](https://arxiv.org/abs/2102.03781)
2. [P. Wang, L. Jin, Z. Song. Non-Hermitian phase transition and eigenstate localization induced by asymmetric coupling](https://arxiv.org/abs/1906.00610)
3. [Balázs Hetényi, Balázs Dóra. Localized states and skin effect around non-Hermitian impurities in tight-binding models](https://arxiv.org/abs/2508.00519)
4. [P. Wang, K. L. Zhang, Z. Song. Semi-localization transition driven by a single asymmetrical tunneling](https://arxiv.org/abs/1909.02888)
