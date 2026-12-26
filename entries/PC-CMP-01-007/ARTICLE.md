# A tail estimate for a random slope

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-007 · First edition

## Abstract

For any fixed primitive root, the mean length before a collision over nonzero slopes is at most a constant times p to the power 7/8.

## Setting and related work

The exponential windows follow Roldán-Pensado, Raggi and Garibay. The moment bound uses Weil’s estimate in the form stated by Bayer, Mészáros, Rónyai and Szabó.

## The exponential colouring

For an odd prime $p$ identify a period of length $p(p-1)$ with $\mathbb Z/(p-1)\times\mathbb F_p$ by the Chinese remainder theorem. Colour $(j,y)$ by $y-g^j$ for a primitive root $g$. Each class is cyclic Sidon. For a nonzero first difference $d$, the second difference $g^j(g^d-1)$ fixes $j$. A first difference of zero within one class only gives identical points.

An affine run starts at $(j_0,y_0)$ with step $(b,c)$, where $b$ is a unit modulo $p-1$ and $c\ne0$. Translation and rescaling of the colours reduce the run to
$$
i\longmapsto ai-h^i,\qquad h=g^b,\quad a=c/g^{j_0}.
$$
All primitive $h$ and nonzero $a$ occur. Denote the largest injective prefix length, optimized over these parameters, by $M_R(p)$. Repeating a rainbow prefix of length $m$ after one period gives $\mathrm{SR}(p)\ge p(p-1)+m+1$. Indeed an equality of sums fixes the unordered residues in a colour, and at most one residue there repeats. The sum fixes the number of upper lifts. Here $\mathrm{SR}(p)$ is the least interval length not partitionable into $p$ Sidon sets. For $0\le i<j<m\le p$ a collision occurs precisely at slope $(h^j-h^i)/(j-i)$.

## Detecting collisions by triangular weights

Write $n=p-1$, choose $m\le p$, and put $H=\lfloor m/4\rfloor$, $L=\lfloor m/(4K)\rfloor$. We use positive integers $K$ with $4L<n$, $2K<p$ and $L\ge1$, and assume $H\ge1$. For $K<k\le2K$ and $1\le\ell\le L$ consider only gaps $d=k\ell\le m/2<n$. A collision at $i,i+d$ is equivalent to $h^i(h^d-1)=ad$, with a unique exponent
$$
s=s(k,\ell,a)=\log_h(ad/(h^d-1))\pmod n.
$$
For $1\le B<n/2$ define
$$
F_B(t)=B^{-1}\#\{0\le u,v<B:u-v\equiv t\pmod n\}.
$$
In the Fourier expansion on $\mathbb Z/n$ its coefficients are $|\sum_{u<B}\exp(2\pi iju/n)|^2/(Bn)$ for $0\le j<n$. They are nonnegative with sum one, since $F_B(0)=1$. The mean is $B/n$. The average
$$
Z(a)=\frac1{KL}\sum_{k,\ell}F_H(s-(H-1))
$$
can be positive only if some exponent has a representative $0\le i\le2H-2$. This gives $i+d\le m-2$, a collision in the prefix. The converse is unnecessary.

The constant frequency contributes $\mu=H/n$. Each other frequency gives a multiplicative character $\chi$ of $\mathbb F_p^\times$ and, apart from phases and its Fourier coefficient, contributes $T_\chi/(KL)$ with
$$
T_\chi=\sum_{k,\ell}\chi(k\ell)\overline{\chi}(h^{k\ell}-1).
$$
Extend characters by zero at zero. Set $B_\chi(x)=\sum_k\chi(k)\overline\chi(x^k-1)$. By Cauchy–Schwarz and $2F_{2L}(\ell)\ge1$ on $[1,L]$,
$$
|T_\chi|^2\le L\sum_{t\bmod n}2F_{2L}(t)|B_\chi(h^t)|^2.
$$
The diagonal in the sum after the factor $L$ contributes at most $4LK$. For distinct $j,k$ the Fourier coefficients of the weight have total absolute value two. It remains to bound
$$
\sum_{x\in\mathbb F_p^\times}\psi(x)\chi(x^j-1)\overline\chi(x^k-1)
$$
uniformly in the twist $\psi$, including the trivial one.

Let $\theta$ be a character of order $n$, write $\psi=\theta^b,\chi=\theta^c$ with $0\le b<n$ and $1\le c<n$, and take
$$
P(X)=X^b(X^j-1)^c(X^k-1)^{n-c}.
$$
The summand equals $\theta(P(x))$ on nonzero inputs, including common roots. A primitive $j$-th root in the algebraic closure is not a $k$-th root since neither of the distinct integers in $(K,2K]$ divides the other. Its multiplicity is exactly $c$ since $j<p$. This excludes a constant times an $n$-th power. There are at most $1+4K$ distinct roots. The multiplicative Weil bound in the form of Theorem A.1 of Bayer, Mészáros, Rónyai and Szabó gives at most $4K\sqrt p$ over the full field. Omitting zero costs at most one, giving $5K\sqrt p$. Thus
$$
\frac{|T_\chi|^2}{(KL)^2}\le
\frac{L(4KL+10K^3\sqrt p)}{(KL)^2}
=\frac4K+\frac{10K\sqrt p}{L}.
$$

## Averages over slopes

Fix $h$ and let $M(a,h)$ be the length before the first repeated value of $ai-h^i$, starting with $i=0$. For uniform $a\in\mathbb F_p^\times$ and $1\le m\le p$,
$$
\Pr(M(a,h)\ge m)\ll\min(1,p^{7/6}m^{-4/3}),
\qquad \mathbb E M(a,h)\ll p^{7/8}.
$$
The implicit constants are absolute. For $m$ at most a sufficiently large constant times $\sqrt p$ use the trivial probability bound. Otherwise take $K=\lfloor(m/\sqrt p)^{1/3}\rfloor$, so $K\ge2$ and the hypotheses for the moment estimate hold for all sufficiently large $p$. Bounded primes can be absorbed in the constant.

In $a=h^u$ coordinates the score is a convolution with a translated triangular weight, up to reflection. Every nonconstant normalized frequency of the location distribution has squared modulus at most
$$
4/K+10K\sqrt p/L\ll(\sqrt p/m)^{1/3}.
$$
Parseval and $0\le F_H\le1$ give $\sum_j|\widehat F_H(j)|^2\le H/n=\mu$. Applying Parseval to $Z-\mu$ now yields
$$
\mathbb E|Z-\mu|^2\ll\mu(\sqrt p/m)^{1/3}.
$$
A rainbow prefix forces $Z=0$, so division by $\mu^2$ proves the tail bound. Summing with a split at $p^{7/8}$ proves the expectation bound. In particular the fraction of successful slopes tends to zero when $m/p^{7/8}\to\infty$. This conclusion allows exceptional individual slopes.

At $p=101,h=2,K=3,L=8,H=12$, put $w_a=HKLZ(a)$. The range is 18 to 57 and $\sum_a w_a=3456$. The integer sum $\sum_a(100w_a-3456)^2$ is $73\,646\,400$. A numerical Fourier calculation agrees to absolute tolerance $0.01$.

## References

1. [Edgardo Roldán-Pensado, Miguel Raggi, Tania Garibay. Bounds for Sidon-Ramsey and van der Waerden numbers](https://arxiv.org/abs/2611.41715)
2. [André Weil. On Some Exponential Sums](https://doi.org/10.1073/pnas.34.5.204)
3. [Tomas Bayer, Tamás Mészáros, Lajos Rónyai and Tibor Szabó. Subgraphs of the projective norm graph](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/subgraphs-of-the-projective-norm-graph/0E40F7783A6A1E41E4D7285DCEDB6DDB)
