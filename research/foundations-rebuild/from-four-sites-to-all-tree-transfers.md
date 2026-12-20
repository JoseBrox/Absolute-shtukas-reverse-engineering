# From four sites to all tree transfers

**AP-007.9f.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bac5054d4469a2e41f2114e200502e4ef8b58b9/research/foundations-rebuild/from-four-sites-to-all-tree-transfers.md)); independently reviewed and clarified by Euler’s team. We prove an eventual version of the [signed perimeter obstruction in the Alpöge project](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32970.lean#L9-L32). The contradiction uses **no existence or separation theorem for spectral prices**. One four-site approximation, were it available at arbitrarily large sizes with improving rates and precisions, would give every finite transfer used in [AP-007.9a–e](repeating-the-four-point-reduction-with-both-errors.md#6-consequence-for-the-plane). We derive these transfers by a finite procedure controlling the sum of squares of the still outstanding demands.

There are two distinct uniformities. The given approximations can occur at very sparse sizes and with unrestricted binary denominator exponents. The resulting obstruction holds at every sufficiently large size and every sufficiently high precision, with common thresholds.

## 1. Statement

Let $N=2^n$ and $X_n(i,j,k,l)=\delta_{ik}\delta_{jl}$ on $[N]^4$. A signed perimeter table $P$ is a contraction of four local tables of $0,1,-1$, one at each vertex of the cycle $12,23,34,41$. Each takes the external index at its site and the two incident edge indices. The edges have dimensions $2^p,2^{n-p},2^p,2^{n-p}$ in order, for any integer $0\le p\le n$. This is precisely the numerator in the cited Lean definition, up to labeling the indices. Different summands may choose different $p$.

**Theorem.** There are $\delta>0$ and integers $C_0,n_0\ge1$ such that for **all** $n\ge n_0$ and **all** integers $C\ge C_0$ the relation
$$
     2^{-Cn}X_n=\sum_{j=1}^J 2^{-h_j}P_j+Z+L,\qquad
           Z\text{ integral},\quad |L|\le2^{-2Cn}\ \text{entrywise}       \tag{1}
$$
requires $J>2^{\delta n}$. The $h_j$ can be arbitrary nonnegative integers. In particular this proves [`w026558`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32970.lean#L28-L32) on paper, without using its released proof. In §6 we record the stronger rate supplied by the geometry after this contradiction.

## 2. A finite rule for combining replacements

Use $d$ formal generators with nonnegative integer multiplicities. An elementary instruction has the form
$$
                         p_i\ \longrightarrow\ \{q_{ij}:j\}.
$$
An application consumes $p_i$ and receives an arbitrary member of the convex hull of its alternatives. Scaling the instruction by a positive integer scales both sides. One may add a missing generator as padding. For the wires below, the unused input is restricted to an entry equal to one.

Suppose a proposed instruction $a\longrightarrow\{b_j:j\}$ is valid on every nonnegative linear test valid on the elementary ones. In other words, for $y\ge0$ put
$$
 \begin{split}
       F(y)&=y\cdot a-\max_j y\cdot b_j,\\
       G(y)&=\max\{0,\max_i(y\cdot p_i-\max_j y\cdot q_{ij})\}.
 \end{split}
$$
Assume $G(y)=0$ implies $F(y)\le0$. All lists are finite and each set of alternatives is nonempty. Take the maximum defining $G$ to be zero in the absence of elementary instructions.

**Lemma.** One can process $m$ successive demands $a$, choosing one $b_j$ at each step and using at most one elementary instruction per step scaled by a fixed integer $k$. After removing the parts covered by the chosen $b_j$, the remaining total demand is at most $D\sqrt m$, whatever the responses to the instructions. Both $k,D$ depend only on the finite lists.

First, there is an integer $k\ge1$ with $F\le kG$ everywhere on the orthant. Subdivide the simplex $\sum y_l=1$ into finitely many polytopes on which both functions are linear, by the comparisons defining the maxima. At their vertices with $G>0$ bound the finite list of ratios $F/G$ from above. At the other vertices use the hypothesis. Interpolation and homogeneity prove the claim.

Start with zero remaining vector $y$. Add $a$, and choose $b$ maximizing $y\cdot b$ using the old $y$. If $G(y)>0$, choose the instruction attaining it and write $p=p_i$. Add the padding $u=(kp-y-a)_+$ coordinatewise. Apply the instruction at scale $k$, receiving $kq$ with $q$ in its allowed convex hull. If $G(y)=0$ take $p=q=u=0$. Remove up to the available amount of every coordinate of $b$. The new vector is
$$
               y'=(y+a-b+k(q-p)+u)_+ .
$$
We have $y\cdot(a-b+k(q-p))\le F(y)-kG(y)\le0$. Moreover $y\cdot u\le k^2\|p\|_2^2$, since padding occurs only in a bounded coordinate. The entire increment before taking the positive part is bounded. Squaring gives $\|y'\|_2^2\le\|y\|_2^2+D_0$ for a fixed $D_0$. Thus $\|y\|_1\le\sqrt{dD_0 m}$ as claimed. This argument also applies in units of $l$ elementary copies for any $l$, with responses in multiples of $1/l$ and all padding and removals in those units.

## 3. Application to wire arrays

Use one generator for each unordered pair of distinct sites in a fixed finite set. The generator is a binary equality wire. For a multiplicity vector $v$ write $T(v)$ for the product of its wires with indices grouped at the sites. Say the replacement $a\longrightarrow\{b_j\}$ holds at the two errors if for every $\epsilon>0$ and integer $c\ge1$, for every sufficiently large $n$, there is an expansion of $T(na)$ with these properties.

1. Its main part is a sum of at most $2^{\epsilon n}$ restrictions of
$$
                          T\Big(\sum_j n_j b_j\Big),
                  \qquad n_j\ge0,\quad\sum n_j=n ,
$$
   with integer counts that may vary from term to term. Each restriction uses one dyadic linear map per site, of magnitude and denominator at most $2^{O(n)}$ entrywise.
2. The remaining errors are integral multiples of $2^{cn}$ and entries of magnitude at most $2^{-cn}$.

We need two elementary replacements. A wire $ij$ can be replaced by $ik+kj$ exactly, by summing at $k$. For four distinct sites we require
$$
                ij+kl\ \longrightarrow\
                                \{ik+jl,\ il+jk\}.                  \tag{2}
$$
Suppose (2) holds at the two errors. Its relabelings then hold on every fixed list. The tests $y\ge0$ satisfying these instructions are precisely the finite tree pseudometrics. The first instructions give the triangle inequalities and the others give the four-point condition.

For completeness, identify pairs at distance zero. Insert a new point $x$ in a tree on the preceding points. For at least two old points choose distinct $u,v$ minimizing
$$
                   h=(d(x,u)+d(x,v)-d(u,v))/2.
$$
Place the foot $p$ on $[u,v]$ at distance $d(x,u)-h$ from $u$ and attach a length $h$. For any other old $w$, minimality gives
$$
      d(x,w)+d(u,v)\ge
            \max\{d(x,u)+d(v,w),\ d(x,v)+d(u,w)\}.
$$
The four-point condition gives equality. Substituting $d(x,u)=h+d(p,u)$ and the analogous value at $v$ yields $d(x,w)=h+d(p,w)$ by the tree paths. The case of at most one old point is immediate. Conversely the central path calculation in [AP-007.9d §2](compressing-wires-by-a-four-point-transfer.md#2-two-preliminaries) proves the four-point condition on trees.

**Consequence.** Under (2), any instruction valid on all tree metrics holds at the two errors. Apply §2 to that instruction with $m$ fixed large, processing $l=\lfloor n/m\rfloor$ copies per step. On each branch of the expansion use the integer counts of the chosen term in (2) as the convex response. The actual response $kq$, after scaling by the block length, is integral in individual copies. Each branch retains one product of typed wires with one composed map per site. The supplies already set aside and the future demands are distinct from the current active vector; earlier discarded errors are not branches. Selecting each newly padded wire’s $00$ entry (not summing it freely) justifies padding exactly. Removing a covered demand means setting its wires aside as part of the final supply. Unused portions of the chosen $b$ can be projected away. Future demands may be carried unchanged until their step. At the end, for at most $D\sqrt m\,l$ outstanding wires and the bounded residual $n-ml$, expand by coordinates, extracting an entry from any additional supply needed to reach $n$ choices of $b$. This costs at most $2^{D\sqrt m\,l+O(m)}$ terms. Choose $m$ large enough to use less than half the desired rate for large $n$. Choose the allowance in (2) small enough that the $m$ uses, each of length $kl$, fit the remaining rate.

To justify composition at the two errors, proceed in the order of the replacements. At each step the old maps on any branch have dyadic entries with denominators dividing $2^{O(n)}$ and magnitudes at most $2^{O(n)}$. The other wires are integral. The number of branches and counts of indices are at most exponential in $n$. Choose the accuracy for this step **after** the bounds at previous steps, so its high error stays divisible at level $(c+1)n$ after applying the previous maps, and its total low error after their application and summation is at most $2^{-(c+1)n}$. This is possible since $kl$ is a fixed positive fraction of $n$ up to rounding. Take the maximum requirement over the fixed list of rules. The new composed maps retain the stated exponential bounds, with new constants. At most $m$ changes telescope. None of the earlier errors is expanded. This proves the consequence for all sufficiently large $n$.

## 4. One accurate size can be repeated

We give the useful rate version. Suppose for some $\lambda\ge0$ there is a sequence with $n\to\infty$, $C\to\infty$ in (1), and $J\le 2^{(\lambda+o(1))n}$. Then for every fixed $\epsilon>0,c\ge1$, **every** sufficiently large length $v$ admits the expansion in §3 for (2) with allowance $2^{(\lambda+\epsilon)v}$ and errors at level $cv$. In particular at $\lambda=0$ we obtain (2). For simplicity take $0<\epsilon<1$ and round $c$ up to an integer.

Multiply (1) by $2^{Cn}$. The main terms now have exponents $Cn-h_j$, potentially unbounded in both directions. The absolute value of each entry of a table before its scalar is at most $2^{2n}$. Given fixed positive integers $l_0,h_0$, take $C$ greater than both with slack. Move all main terms of exponent at least $h_0 n$ into the high error. Move those with exponent less than $-(l_0+A)n$ into the low error, for fixed $A>\lambda+6$. For large $n$ on the sequence this gives an equality
$$
                         X_n=Z_n+G_n+L_n                            \tag{3}
$$
where $Z_n$ contains at most $2^{(\lambda+\epsilon/4)n}$ ordinary terms in the exponent window, $G_n$ is divisible at level $h_0n$ and $|L_n|\le 2^{-l_0n}$. Crucially, $L_n=X_n-Z_n-G_n$ has denominator dividing $2^{(l_0+A)n}$, taking $A$ integral. Also $|G_n|\le 2^{(h_0+A)n}$ by (3). Neither statement requires an initial upper bound on $C$ or on $h_j$.

Each of $G_n,L_n$ is a sum of at most $2^{A_1n}$ products of separate signed coordinate vectors with a dyadic scalar. Their respective exponents lie in $[h_0n,(h_0+A)n]$ and $[-(l_0+A)n,-l_0n]$. Indeed there are $2^{4n}$ coordinates and $O((A+1)n)$ possible digit positions per coordinate. Take $A_1$ fixed independently of the precisions. Each such product uses any perimeter supply for $n$ by projecting onto one nonzero entry.

Choose $\alpha>0$ with $2A_1\alpha<\epsilon/4$. Choose $l_0$ so that $\alpha l_0\ge c+5$, then $h_0$ so that $\alpha h_0-l_0-A\ge c+3$. Fix **one** sufficiently large $n$ on the sequence giving (3) and $(\log_2 3)/n<\epsilon/4$. In the product of $t$ copies first remove all subsets of more than $\alpha t$ low corrections, using $Z_n+G_n=X_n-L_n$ together at other locations. This changes every entry by at most
$$
                      2^{2t-\alpha t l_0 n}\le2^{-(c+3)nt}.
$$
Only now expand the surviving factors. Excesses of more than $\alpha t$ high corrections have binary valuation at least $(\alpha h_0-l_0-A)nt$. All remaining terms together number at most
$$
                   3^t 2^{(\lambda+\epsilon/4)nt+2A_1\alpha nt}.
$$
Their exponents are $O(nt)$ for the fixed precisions. Each is a restriction of a perimeter with the sum of the individual $p$ values. Put $v=nt+r$, $0\le r<n$, and tensor with the exact residual $X_r$. This preserves both errors. For large $t$ their levels exceed $cv$. The extra coordinate expansion uses at most $2^{2r}$ copies, absorbed by the remaining rate. This proves the assertion.

## 5. The contradiction before any spectral construction

If the theorem failed, choose in (1) a sequence $n,C\to\infty$ with $\log_2(\max(1,J))/n\to0$. Section 4 gives (2). Section 3 now gives every replacement valid on trees. The two-error expansions give exactly the signed templates of [AP-007.9a §4](two-tree-substitutions-for-wires.md#4-how-the-rules-act-on-integer-arrays), by the following direct conversion.

For a fixed demand and fixed list of supplies, expand each local dyadic map into signed binary matrices with common digit positions across its entries. There are polynomially many digit combinations for fixed rate and accuracy, since the number of sites is fixed. Start with a smaller rate than desired. Every product of signed maps after removing its scalar has entries bounded by $2^{A_2 n}$ for a fixed $A_2$ by counting supply wires. Clip the exponents and expand both corrections as in (3), with the constant $A$ now larger than $A_2+4$ for rates at most one. The resulting signed restriction counts and exponent bounds are uniform in the sense required there. In particular the log number of correction choices per unit can be bounded independently of both requested precisions.

To make the dependencies explicit, we use only these parts of the preceding work.

* The path and chain inequalities of [AP-007.9a §§2–3](two-tree-substitutions-for-wires.md#2-two-rules) are inequalities on trees. Use the preceding conversion in place of its appeal to spectral comparison. [AP-007.9b](routing-tagged-words-with-two-tree-rules.md) then supplies the routing decomposition and **the two end ranks**. The optional estimate for spectral prices is unnecessary. The site lists for the path and chain rules and for the rounded port patterns are fixed before numerical precision; any prescribed coincident roles are realized by local operations after using the fixed-label pattern.
* The four-site inequality (3) and the graph budgets (10) of [AP-007.9d](compressing-wires-by-a-four-point-transfer.md) are also tree tests. Its budget rounding gives finite integral lists. Use the same conversion. [AP-007.9e](repeating-the-four-point-reduction-with-both-errors.md) supplies both compression inputs, including the implementation by exact tags. No appeal to the last geometric conclusion there is made.
* Use [AP-007.9c §§2–6](forcing-the-plane-by-summing-over-rail-orders.md#2-rank-on-a-row-of-cells) starting with those inputs. The cuts in §2 use ordinary matrix rank. Summing over the interval orders then forces a nonzero integer determinant to have a divisor larger than its absolute value.

Thus no such sequence can exist. This proves the eventual assertion in §1. The computation uses the stage subdivision, sort lifting and verification methods identified in the linked proofs. Its logical input in place of all the tree templates is now just the hypothetical approximation (1).

## 6. The rate after obtaining the plane

Separately, [AP-007.9a–e](repeating-the-four-point-reduction-with-both-errors.md#6-consequence-for-the-plane) give a modular plane using comparison and the metric results. For every fixed $0<\lambda<\sqrt2-1$ the conclusion of §1 holds with $\delta=\lambda$. This improves the subsequence conclusion of [AP-007.6c §7](the-plane-and-two-ranks-over-finite-rings.md#7-quantitative-consequence-and-dependency-boundary).

Indeed if this failed, use §4 with $\lambda$ and choose $\epsilon>0$ so that $\lambda+2\epsilon<\sqrt2-1$. Denote the two perimeter pairings of binary wires by $Y_1,Y_2$ and let $D_b$ denote the common diagonal of size $b$ on the four vertices. For each sufficiently large fixed $k$ put $b=\lceil 2^{(\lambda+2\epsilon)k}\rceil$. Section 4 implies the ordinary two-error comparison
$$
             X_k\preceq_{\rm M}
                  D_b\otimes\left(Y_1^k\oplus Y_2^k\right).          \tag{4}
$$
For details, use lengths $v=km$. In each term split its $p$ and $v-p$ into whole multiples of $k$ and residuals. Use pure choices of the two summands in the corresponding whole slots. Any residuals together occupy at most one more slot and can be supplied by at most $2^{2k}$ coordinate restrictions, extracting a nonzero entry at that slot. For large $m$ the $b^m$ values of the common diagonal suffice to select all terms including this fixed overhead. Concatenate the local maps by the common label, setting unused labels to zero. This uses one restriction with the permitted dyadic height and arbitrary prescribed errors at power $m$.

Place the vertices in order around a unit square. Normalize the geometric price in bits so a binary wire costs its Euclidean length. By the [flat width law](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L172) the diagonal costs $2\log_2 b$. The left side of (4) costs $2\sqrt2\,k$, while the right costs at most
$$
                          2\log_2 b+2k+2 .
$$
For large $k$ this contradicts (4). The use of a plane in this section only improves the exponent.

**Status.** Paper proof. We do not claim that $\sqrt2-1$ is the optimal exponent of the signed perimeter, nor an explicit bound for the thresholds. The finite rule in §2 is independent of the particular ring and of the four-site example. The signed lower bound concerns (1) with its indicated target scalar, not the fixed scalar $1/2$ of the distinct Lean test `w856709`.


**Audit.** Independent checks matched the signed alphabets, unrestricted exponents, scaling and cutoff against the pinned Lean source. Exact controls covered 27,648 online frontiers, 82,126 quartet comparisons, 32,256 signed telescoping entries, 36 sparse-block clipping cases, and 2,886 mixed-slot allocations. Dropping the stage-dependent precision or sending an earlier error through a later dyadic map breaks the corresponding hostile controls. The paper’s common eventual thresholds are stronger than the Lean statement, which follows by choosing one qualifying precision; the stronger exponent in §6 uses the plane explicitly.
