# Rigidity in dimension seven

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · PC-CMP-01-065 · First edition

## Abstract

A local certificate of 48 integer equations forces all one-sided triple-error tilings of the seven-dimensional integer lattice to come from a pair of complementary projections and a single binary sequence.

## Setting and related work

Wei and Schwartz give the perfect-code construction. This proof imposes no restriction on the number of occurring parity words and checks the local equations at an arbitrary centre.

## A certificate in dimension seven

Write $V=\{e_A:A\subseteq[7],\ |A|\le3\}$ where $e_A=\sum_{i\in A}e_i$. Let $C$ give unique coverage of $\mathbb Z^7$ by $C+V$, and set $f=1_C$. No two centres have a nonzero difference in $V-V$. Hence the sum of $f(x+v)$ over $v\in V$ is at most one. Summing its deficit at $x-v$ gives zero by unique coverage and commutation of shifts. Thus both orientations give exactly one.

Fix any centre $c$. For a displacement $y$ define

$$
U(y)=\frac1{2\cdot7!}\sum_{\pi\in S_7,\ \epsilon=\pm1}f(c+\epsilon\pi y).
$$

We have $U(0)=1$ and $U(y)=0$ on the rest of $V-V$. The two orientations and permutation invariance give $\sum_{v\in V}U(x+v)-1=0$ for every $x$. Combine 48 such equations with the weights below. The letters a, b and c stand respectively for negative one, two and three, a dot denotes zero, and digits are positive entries. The displayed signs of the input vectors matter.

| Vector | Weight | Vector | Weight | Vector | Weight |
|---|---:|---|---:|---|---:|
| `cba...1` | 696112885440 | `baaa...` | 428212410680 | `aaaaa11` | 100713750840 |
| `cb....1` | 358820565120 | `baaa..1` | 1684146009240 | `aaaa..1` | -2126910111120 |
| `caa....` | 195766926570 | `baa....` | -1559222603265 | `aaaa..2` | 1107671738940 |
| `caa...1` | -164623541400 | `baa..11` | 197159887080 | `aaaa.11` | 192544131240 |
| `caa...2` | 493870624200 | `baa.111` | 290203099920 | `aaaa.12` | -696112885440 |
| `caa..11` | -246935312100 | `ba.....` | 1219539729066 | `aaaa111` | 363278440080 |
| `ca....1` | -338651762760 | `ba....1` | 64003570740 | `aaa...1` | -1590021215820 |
| `ca....2` | 246935312100 | `ba....2` | -430368213420 | `aaa...2` | 300262142520 |
| `ca...11` | -164623541400 | `ba...11` | -564672960720 | `aaa..11` | 926436643020 |
| `c.....1` | -118998350964 | `b......` | 2695053069 | `aaa.111` | 63163116360 |
| `c.....2` | 49387062420 | `b.....1` | 67695262380 | `aa....1` | -761377773075 |
| `c....11` | -41155885350 | `b.....2` | -33873504696 | `aa....2` | 80952328260 |
| `bba...1` | -586266566040 | `b....11` | -90811364760 | `aa...11` | -299335668480 |
| `bba...2` | 164623541400 | `b....12` | 22193899560 | `a.....1` | 61434300846 |
| `bb.....` | 49655479410 | `aaaaa.1` | 198621917640 | `a....11` | -49655479410 |
| `bb....2` | 41155885350 | `aaaaa.2` | 164623541400 | `......2` | 31737485329 |

Use the lexicographically smaller of the increasingly sorted vectors $y$ and $-y$ as orbit representative $[y]$. Start the constant at minus the sum of the weights and all orbit coefficients at zero. For each of the $48\cdot64=3072$ terms put $y=x+v$. Add the weight at zero to the constant. Skip every other $y$ with entries $0,\pm1$ and at most three of each sign, which are exactly the remaining forbidden differences. Otherwise add the weight to the coefficient of $[y]$.

The constant cancels, every coefficient is nonnegative and 67 are positive. A second way to do the additions groups equal coordinates of $x$. For a value with multiplicity $a$, increasing $b$ of them has multiplicity $\binom ab$. Multiply across values and keep total increment at most three. In particular the following coefficients are strictly positive.

| Displacement | Coefficient | Displacement | Coefficient |
|---|---:|---|---:|
| `b....11` | 790192998720 | `ba...12` | 790192998720 |
| `b...111` | 790192998720 | `c....12` | 1077127350120 |
| `ba....2` | 2888018579160 | `c.....3` | 790192998720 |

Since the weighted sum of the remaining nonnegative terms is zero, each of these orbits has $U=0$. The original average has only nonnegative summands, so every displacement in each orbit is impossible from every centre.

### The permitted compensations

At a centre $c$, let $H_i$ be the unique subset of size at most three giving $d_i=c+2e_i-e_{H_i}\in C$. It omits $i$ by the original forbidden differences. The first two entries of the left column in the last table exclude sizes two and three. Suppose $H_i=\{l\}$ and $j\notin\{i,l\}$. An empty $H_j$ gives the third left orbit for $d_i-d_j$. A singleton $\{r\}$ with $r\ne l$ gives the first right orbit for $r\ne i$, or the second right orbit for $r=i$. Hence $H_j=\{l\}$ for all such $j$. A singleton $H_l=\{r\}$ would give $3e_i-3e_l$ if $r=i$ and $2e_i-3e_l+e_r$ otherwise, both forbidden.

Thus in the positive direction either all $H_i$ are empty or precisely the indices other than $l$ use $\{l\}$, with $H_l$ empty. Call these the normal cases and the latter a switch along $l$. Reflection gives the negative direction with compensations defined by $c-2e_i+e_{H_i}\in C$. The two directions cannot switch along distinct axes $l,r$, since $c-2e_l+e_r$ and $c+2e_r-e_l$ would differ by $e_l+e_r$. In particular at a switch along $l$ both neighbours $c\pm2e_l$ are centres. These are exactly the normality and compatibility properties needed below.

## Normal layers and a binary code

Suppose a tiling is normal in both directions at every centre. Write $s_l(x)=\sum_{j\ne l}x_j$, summing over actual indices. On a nonconstant parity class $\alpha+2\mathbb Z^n$ there is a step of length two between a centre and a noncentre by connectivity. After reflection if necessary take $c\in C$ with $c+2e_i\notin C$. There is a positive switch along some $l\ne i$, giving

$$
d_j=c+2e_j-e_l\in C\quad(1\le j\le n,\ j\ne l).
$$

Both $P_l(c)$ and $Q_l(c)$ are empty by normality and compatibility. Each $d_j$ has a negative switch along $l$, so also has both compensations at $l$ empty. Hence $c\pm2e_l$ have the same positive switch, using $d_j\pm2e_l$ as their compensated neighbours. Also for actual $j,h\ne l$,

$$
c'=d_j-2e_h+e_l=c+2(e_j-e_h)\in C,\qquad P_h(c')=\{l\}.
$$

These steps generate $2\ker s_l$ in the integer lattice. Thus the entire layer $s_l=s_l(c)$ in this parity class has a positive switch and the layer two higher is empty. For the class $\alpha^l$ obtained by flipping bit $l$, the latter layer has negative switches, and the former is empty. The argument reverses for a negative switch.

There is only one switching axis in a given parity class. For $l\ne r$, changing coordinates $r,l$ by even amounts adjusts $s_l,s_r$ independently to any values of the required parities. Thus a full layer for one axis would meet an empty layer for the other. The indicator in this class depends only on $s_l$. Indeed a change along $2e_l$ is impossible. If the endpoints of a step $2(e_j-e_h)$ differ in value, one of its two constituent steps changes value. The full or empty layer forced at that endpoint contains both endpoints of the original step, a contradiction.

Write the layer values as $g_\alpha(s)$. The partner is nonconstant with the same axis. At most one partner can have value one at a given $s$, by exclusion at distance one. If one has value one, moving up or down two either preserves it or forces the partner to have value one there. Induction gives

$$
g_\alpha(s)+g_{\alpha^l}(s)=1\qquad(s\equiv s_l(\alpha)\pmod2).
$$

### Freezing a layer in every pair

A word occurs if its parity class contains a centre. For a received parity word $\beta$ take all occurring words $\alpha$ at Hamming distance at most three, and write $E(\alpha,\beta)$ for the binary integer vector on their differences. For every $y$ of parity $\beta$,

$$
\sum_{\alpha\ {\rm candidate}} f(y-E(\alpha,\beta))=1.
$$

A full candidate excludes every other one. Two nonconstant candidates with different axes can be made simultaneously occupied by the independent adjustment just described, including the fixed offsets in the formula. Hence the remaining case has one common axis $l$. A candidate differing from $\beta$ in at most two positions off $l$ brings along its partner, exhausting the sum by complementarity. Otherwise all candidates differ in exactly three positions off $l$ and are evaluated at the common parameter $s_l(y)-3$. This parameter ranges through all integers of its parity.

For each $l$ choose one representative of each parity of sums. Keep the full classes and exactly the words whose nonconstant layer function equals one at the appropriate representative. In the partner case exactly one is kept. In the remaining case the common parameter can be set to that representative, again retaining exactly one candidate. This yields a binary perfect code of radius three. There was no assumed bound on the number of candidates.

## Classification at length seven

A frozen code has $2^7/64=2$ words at distance seven, so they are complementary. In a varying pair we can change the chosen representative so the selected word flips in bit $l$. The other selected word must then flip in exactly that bit as well to remain complementary. Thus both pairs use the same axis and parity of sums. There is no third pair since each would contribute a word to every freezing. For each allowed sum the two selected bits are opposite. If both original classes are full we have a direct binary lift.

Choose one representative $a$ of the pair of complementary six-bit projections and write $a_0=a$, $a_1=\mathbf1-a$, $h=\operatorname{wt}(a)$. A hat deletes coordinate $l$. The classification is

$$
C=\bigcup_{\delta=0,1}\left\{x:\widehat x\equiv a_\delta\pmod2,\quad
x_l\equiv\delta+\phi\left(\frac{s_l(x)-h}{2}\right)\pmod2\right\}
$$

for arbitrary $\phi:\mathbb Z\to\mathbb F_2$. The same $h$ works for both projections since $6-h\equiv h\pmod2$. Conversely, a received projection at distance at most two from one projection cannot use the other, and precisely one choice on the missing bit works. Otherwise both projected distances are three, with the same sum subtracted, and opposite restored bits give unique coverage. A nonconstant sequence has a change revealing the axis, hence the pair and, given its representative, the entire sequence. Constant sequences give the direct lifts. The occurring words therefore give at most two candidates for every received word.

## References

1. [Hengjia Wei, Moshe Schwartz. On Tilings of Asymmetric Limited-Magnitude Balls](https://arxiv.org/abs/2006.00198)
