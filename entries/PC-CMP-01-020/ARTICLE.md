# The threshold near the complete graph

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-020 · First edition

## Abstract

When the mean missing degree tends to zero, the first loss of uniqueness occurs at missing-edge probability of order n to the power minus 20/19. A pair of rooted trees produces the critical exchange.

## Setting and related work

Hagos uses the two polynomial decks of a graph and its complement. Lv, Wang and Zhang study the relation between polynomial differences. The input here is just one ordinary deck.

## Information supplied by the deck

Let $A$ be the adjacency matrix of a simple undirected graph on $n\ge3$ vertices, $F=\det(xI-A)$ and $g_i=\det(xI-A_{-i})$, where the subscript deletes row and column $i$. The ordinary polynomial deck is the unordered multiset of the $g_i$. Equal decks can be aligned by giving matching cards the same index. We have $F'=\sum_i g_i$. Thus all coefficients except the constant are determined. In particular the power sums of the eigenvalues through degree $n-1$ are known by Newton's identities. The coefficient of $x^{n-3}$ in $g_i$ is minus the number of edges remaining. Summing those counts and dividing by $n-2$ gives the edge count and then each degree $d_i$. For $n\ge4$ the cubic trace of a card is six times its triangle count. Each original triangle survives on $n-3$ cards. Thus the number of triangles through each vertex is also known.

## What a single complementary deck determines

Let $H$ be the missing-edge graph of $G$, write $A=A(H)$, let $e$ be the all-ones column, and set $B=A-ee^\top=-I-A(G)$. Each card for $B$ is obtained from a card for $G$ by the change $x\mapsto-1-x$ and the appropriate leading sign. Assume that the components of $H$ have order at most a fixed $K$ and $n$ is sufficiently large. Competing complements have no assumed order bound.

The finite list of possible component eigenvalues forces an eigenvalue of $A$ with multiplicity at least four for large $n$. Rank one leaves multiplicity at least three in $B$ and at least two on every card. Interlacing forces this eigenvalue in every competing $B$. Integrating the sum of the cards therefore recovers $F_B=\det(zI-B)$. Degrees in $G$ give degrees in $H$, so all missing-edge graphs have maximum degree at most $\Delta=K-1$.

Write $R=(zI-A)^{-1}$, $r_i=R_{ii}$, $h_i=(Re)_i$ and $c=e^\top Re$. The known diagonal resolvent of $B$ is
$$
S_i=r_i-h_i^2/(1+c).
$$
On $|z|=L=4(\Delta+1)$ the Neumann series gives $|h_i|\le1/(L-\Delta)$ and $|c-n/z|\le n\Delta/(L(L-\Delta))$. For $n\ge3L$ it follows that $|1+c|\ge n/(3L)$ and $|r_i-S_i|\le6/(nL)$. The contour integral of $z^k S_i$ divided by $2\pi i$ is within $6L^k/n$ of the integer $(A^k)_{ii}$. For $0\le k\le2K$ these integers are recovered by rounding for large $n$, uniformly for all competitors.

The true diagonal spectral measure has at most $K$ atoms. For the monic polynomial $q_i$ vanishing on these atoms, every matching measure has integral zero against $q_i^2$ by the identical moments. Positivity forces its support into the same set. Vandermonde inversion fixes all weights and hence $r_i$. We now have
$$
\sum_i(r_i-S_i)=-c'/(1+c),\qquad c(\infty)=0.
$$
These determine $c$. The identities $h_i^2=(r_i-S_i)(1+c)$ and $h_i\sim1/z$ determine the paired row sums. The logarithmic derivative $\sum_i r_i$ determines the monic $F_A$. Conversely the pairs determine $c=\sum_i h_i$, $F_B=F_A(1+c)$ and all cards $F_B S_i$. This converse applies for arbitrary component sizes, also after adding the same disjoint components to both missing-edge graphs.

In the forest criterion below the relevant ratios are the recovered $r_i$ of $H$. The argument only needs these ratios and the missing-edge count.

## Certifying a forest from diagonal resolvents

When $F$ is known the ratios $r_i=g_i/F$ are the diagonal entries of $(xI-A)^{-1}$. They are sums of nonnegative spectral weights divided by $x$ minus the corresponding eigenvalue. The largest pole seen at each vertex is its component's Perron root and the residue is the squared coordinate of the unit positive Perron vector on that component. For an isolated vertex it is one. Summing these individual residues over the vertices gives the component count $k$, even when components have equal radii. Therefore the cycle rank $|E|-n+k$ is determined. If the original graph is a forest every competitor is a forest as well.

## The threshold for a sparse complement

Let $G\sim G(n,1-\epsilon)$ with $d=(n-1)\epsilon\to0$. For the ordinary deck of $G$, uniqueness among all simple graphs has probability tending to one if $\epsilon/n^{-20/19}\to0$ and to zero if that ratio tends to infinity. If $\epsilon\sim c_0 n^{-20/19}$ for $0<c_0<\infty$, the limiting probability is $e^{-\lambda}(1+\lambda)$ with $\lambda=c_0^{19}/4$.

### An exchange preserving both resolvent data

A matched pair of parentheses encodes a root with the successive child codes inside it. Take the two rooted trees
~~~text
D  (((()()))(()((()))))
E  (((())(()))((((())))))
~~~
of orders ten and eleven. They have identical root $r,h$. For verification, the program compares the closed and total walks from the root through order 22 by integer matrix multiplication. The two rational functions in either comparison have denominator degrees at most ten and eleven, respectively. Clearing both denominators makes the agreement of these coefficients at infinity sufficient for identity.

Identify roots, writing $T=D\odot E$, $A_0=D\odot D$ and $B_0=E\odot E$ of orders 20, 19 and 21. The contribution of a half to the root is determined by the intrinsic values of its children through $1/r=z-\sum u_j$ and $h/r=1+\sum b_j$. Eliminating the opposite half gives the same root correction for a diagonal source at a retained vertex and the same forcing for an all-ones source. The root itself is counted once. Thus replacing two copies of $T$ by $A_0\sqcup B_0$ preserves the complete multiset of pairs. Component sizes distinguish the two forests. The automorphism order of $T$ is four, obtained by multiplying child automorphism counts by factorials of equal branch multiplicities and then by the size of the root orbit. The direct card calculation checks both ordinary and complementary decks of order 40. In contrast, the analogous order-eleven exchange using a leaf and a fork against two paths changes the total walk count at length six from 2408 to 2416.

### Finite closure with unrestricted competing tree sizes

If every true component has order at most 19, the paired data determine the forest. At bound 20 a nonisomorphic competitor exists exactly when at least two components are copies of $T$. The following exhaustive computation is part of this assertion.

The program uses the pairs $(K,p,x)=(19,16777213,53)$ and $(20,33554393,71)$, where $p$ is prime and $x$ is the evaluation point. Generate all rooted trees through size $K$ as multisets of branches. The count $a_1=1$ and
$$
(n-1)a_n=\sum_{j=1}^{n-1}\left(\sum_{d\mid j}d a_d\right)a_{n-j}
$$
follow by logarithmic differentiation of $\sum a_n t^n=t\prod_{j\ge1}(1-t^j)^{-a_j}$. The program checks each generated count. It appends the largest branch to a tree with a smaller or equal last branch, allowing each multiset once. Arrays record the two values and the predecessor and last branch of each shape. The stored hash slots are resolved by comparing both coordinates, retaining every shape at a repeated value. All true rooted values are finite with nonzero first coordinate.

For a cut branch with intrinsic pair $(u,b)$, full pair $(r,h)$ and full parent pair $(r',h')$, the block inverse gives
$$
r=u+u^2r',\qquad h=b+uh',\qquad
u=1/(x-\sum u_j),\quad b=u(1+\sum b_j).
$$
Work first as rational functions over the finite field. Integer equalities of the original resolvents reduce by cross multiplication since all graph determinants are monic. At a zero denominator for $u$ the finite nonzero $r'$ gives a pole of higher order in $u^2r'$ than in $u$, contradicting finiteness of $r$. A whole-tree pole is excluded directly. Starting from the leaves, absence of a pole and the reciprocal formula also give nonzero $u$ and finite $b$.

Group possible branches by the pair required at the parent. Seed each group by all children of the enumerated rooted trees of that type. For each degree $d$ available at $(r,h)$ choose $d-1$ branches with repetition from its group. Send the new branch to
$$
(r',h')=((r-u)/u^2,(h-b)/u)
$$
if this pair occurs among the inputs. For a whole root use $d$ children and require $(u,b)=(r,h)$. The table is monotone. When a group grows, reprocess its parent type until the queue is empty. A queue limit triggers an error, never a successful certificate. Induction on the height includes every actual competitor. A collision caused by field evaluation only enlarges the possibilities.

For each unrooted candidate form a column counting its evaluated pairs over the vertices. Any row appearing in just one column forces that column's coefficient in a rational relation to vanish. A rooted shape at a unique evaluated pair automatically gives such a row unless another shape from an extra tree has the pair. The implementation reroots the extra trees first and checks these coincidences before eliminating any columns. It then examines trees with ambiguous rootings, removes further singleton rows iteratively and computes the residual rank modulo $p$. The products of reduced residues fit in exact binary64 integers. Modular rank gives a lower bound for rational rank.

| Bound | Rooted shapes | Extra whole trees | Orders after elimination | Nullity modulo the prime |
|---:|---:|---|---|---:|
| 19 | 7421146 | None | None | 0 |
| 20 | 20247374 | One of order 21 | 19, 20, 21 | 1 |

The exact exchange gives the primitive relation $2T-A_0-B_0$, so the second rational nullspace is exactly one-dimensional. No 21-vertex tree occurs in the input. An integer change of the component counts must therefore consume at least two copies of $T$.

### Critical probability

For $d\to0$ the expected number of cycles is $o(1)$ by the geometric sum $\sum_{j\ge3}(n\epsilon)^j/(2j)$. Any component of size at least $k$ contains a tree of size $k$, so the probability of such a component is $O_k(n(n\epsilon)^{k-1})$ by counting embeddings. Take $k=20$ below the threshold and $k=21$ in the critical window. The expected number of isolated copies of $T$ equals
$$
(n)_{20}\epsilon^{19}(1-\epsilon)^{20(n-20)+171}/4,
$$
where $(n)_j$ is the falling factorial. Distinct copies must be disjoint. For fixed $j$ the ratio of the factorial moment to the $j$-th power of the mean tends to one, since the correction for duplicated missing cross edges is $(1-\epsilon)^{-400\binom j2}$ and the vertex-choice ratio tends to one. The critical count tends to $\operatorname{Poisson}(\lambda)$, giving the stated zero-or-one probability. Above the threshold the second moment guarantees at least two copies with high probability. The same obstruction works for $d=O(\log n)$ and $nd^{19}e^{-20d}\to\infty$ by adding arbitrary common components to the two forests.

## References

1. [Lv, Wang and Zhang. Nearly Cospectral Graphs and the Polynomial Reconstruction Problem](https://doi.org/10.37236/14650)
2. [Elias M. Hagos. The characteristic polynomial of a graph is reconstructible from the characteristic polynomials of its vertex-deleted subgraphs and their complements](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r12)
