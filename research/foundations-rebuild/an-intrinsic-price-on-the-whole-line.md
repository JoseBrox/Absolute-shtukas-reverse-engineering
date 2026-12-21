# An intrinsic price on the whole line

**AP-007.22q.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f52628a8e8e3a0cee4b86c9f976c545442cb6acb/research/foundations-rebuild/an-intrinsic-price-on-the-whole-line.md)); independently reviewed and clarified by Euler’s team. We construct the price on **arbitrarily many collinear sites**, over any real-valued nonarchimedean field, including trivial valuation. It is the only one with the usual placed-tensor laws: product, integral restriction, and the width direct-sum law on actual tagged supports, with trivial padding ignored. A direct-sum rule imposed only on an entire fixed ambient set is not the uniqueness hypothesis. There are two equal formulas. One minimizes over integral realizations of the intermediate spaces of a chain. The other tests only two-site matrices. They determine the price without assuming a geometric plane, any simultaneous comparison or even existence of a price.

A hidden intermediate index cannot be read or changed by a local operation. In particular one cannot separately select favorable minors at successive steps of a matrix product and expect them to survive multiplication. We use simultaneous rank tests from [22p](three-collinear-sites-from-determinants.md) to prove a stronger statement. At every threshold the largest coordinates of a vector stay above the threshold, in the sense of §5, all the way through the product.

## 1. Chains and the two optimizations

Write $\lambda$ for the valuation on $F$, $O$ for its ring, $k$ for the residue field and $\log|z|=-\lambda(z)$. Place sites $0,\ldots,n$ in increasing order with gaps $d_i>0$ for $1\le i\le n$, of sum $w$. Use
$$
                  L_d(x)=d\log\sum_j \exp(x_j/d).
$$
We treat $n\ge2$ and the discrete or trivial valuation first. Fix a nonzero tensor $T$. Group its entries into matrices from the leftmost to the rightmost index, indexed by the choices of all middle indices. Choose a chain of spaces $V_i$ on the gaps and matrices $T_{i,b}:V_i\to V_{i+1}$ for site $i$ and its index $b$, so that
$$
                   T_{b_1,\ldots,b_{n-1}}
                 =T_{n-1,b_{n-1}}\cdots T_{1,b_1}.                  \tag{1}
$$
Remove unused endpoint coordinates by integral invertibles. Take $V_1,V_n$ to be the remaining input and output spaces. The intermediate spaces can be taken minimal, of dimensions the respective cut ranks. Indeed at each cut use the space spanned by the suffix arrays obtained by fixing the prefix, so fixing the next index gives the transition. Identify the first space by the independent input coordinates. In particular the prefix maps to $V_i$ are jointly surjective, meaning their images span it, and the suffix maps from $V_i$ are jointly injective.

**Upper formula.** Use arbitrary bases on intermediate spaces and integral invertible changes at the two ends. Give each coordinate $x$ on gap $i$ two real scores $\ell_i(x),r_i(x)$, with $\ell_1=r_n=0$. Set $u_i=\ell_i+r_i$. Impose
$$
                \log |(T_{i,b})_{yx}|
                   \le r_i(x)+\ell_{i+1}(y).                       \tag{2}
$$
In these bases the right side is split between the two adjacent gaps. The upper formula is
$$
                  U(T)=\min \sum_{i=1}^n L_{d_i}(u_i).              \tag{3}
$$

**Lower formula.** Supply an auxiliary wire on each gap $i$ with a finite nonempty list of scores $\alpha_i$. At interior site $i$ take any integral matrices $M_{i,b}$ from the $i$th auxiliary space to the next. Form a two-site matrix $Z$ by contracting the middle indices with these matrices and putting the indicated scores on the auxiliary wires. More explicitly write $D_i$ for a diagonal of scalars with log sizes $\alpha_i$. Work in a formal Gauss extension with these log sizes. Set
$$
 Z=\sum_{b_1,\ldots,b_{n-1}}
       T_{b_1,\ldots,b_{n-1}}\otimes
       \big[(D_n M_{n-1,b_{n-1}})\cdots(D_2 M_{1,b_1})D_1\big],         \tag{4}
$$
where there is just one diagonal per gap. For $n=2$ the second factor means $D_2 M_{1,b_1}D_1$. Denote by $s(Z)$ the log Smith values, i.e. the list whose top partial sums are the maximum log sizes of minors of each nonzero order up to the rank. Use
$$
         B(T)=\sup\left\{L_w(s(Z))-\sum_{i=1}^n L_{d_i}(\alpha_i)
                   \right\}.                                     \tag{5}
$$
We allow arbitrary choices of the diagonal entries of the specified sizes in real-valued nonarchimedean extensions, including ones shared between gaps. Equivalently one can always use independent variables with the Gauss valuation. By expansion this maximizes all log absolute minors at fixed scores.

**Theorem.** One has $B(T)=U(T)$. For discrete or trivial valuation the minimum is attained on a minimal chain. With dense values take the infimum in (3). Allowing nonminimal presentations or arbitrary endpoint maps, as specified below, gives the same value. The common value is the intrinsic price and has all the laws asserted above. It is unchanged by any extension of valued fields, in the precise sense of §7.

## 2. Why these are bounds

We may allow any finite chain, with an additional first map from the original input to $V_1$ and last map from $V_n$ to the original output. Bound the log size in each row $x$ of the first by $\ell_1(x)$ and in each column $x$ of the last by $r_n(x)$, now free. Include these maps in (1). The upper bound below still holds.

As in [22p §2](three-collinear-sites-from-determinants.md#2-elementary-bounds), the price on a two-site matrix is forced by diagonalization, and $L_w(s)$ on matrices has the required laws over every valued extension independently of any multisite price. In particular it adds on products and on an ordinary sum is at most the soft maximum at width $w$. We shall use the rank bound
$$
      L_w(s(Z))\le w\log\operatorname{rank}Z+\max_{i,j}\log |Z_{ij}|.
$$

For any price satisfying the stated laws the upper bound follows by taking a power $T^{\otimes N}$ and splitting (1) by the empirical distribution $p_i$ of each gap index in its $N$ positions. At most $\exp(NH(p_i))$ words are needed on gap $i$, with $H$ Shannon entropy. A wire of that size suffices there. At each site apply the corresponding coefficient array, first dividing by a largest entry to make it integral. By (2) the sum of all the resulting log entry costs is at most $N\sum_i p_i u_i$. Thus the price per slot of this part is at most
$$
               \sum_i(d_i H(p_i)+p_i u_i)\le\sum_i L_{d_i}(u_i).
$$
There are polynomially many parts and ordinary sums cost at most the soft maximum at width $w$, by direct sum and restriction. This proves the upper bound in the power limit.

For the other direction split $Z^{\otimes N}$ by distributions $q_i$ on the auxiliary words. For each list of counts the diagonal factors give a common scalar of log size $N\sum_i q_i\alpha_i$. The remaining matrix is a restriction over the ground ring of $T^{\otimes N}$ supplied with the auxiliary word wires. Its two-site value is unchanged by extension. Thus the same polynomial estimate gives the lower bound (5) for any such price. This argument uses no price on multisite tensors over the extension.

Without assuming a price, split (4) in powers by **both** sets of counts using (1). The rank of the resulting matrix part is at most the smallest product of original and auxiliary word counts across a gap, since the maps factor through those coordinate spaces. Its maximal log entry is bounded by the two score totals added, by the nonarchimedean triangle inequality. Bound $w$ times log rank by the sum of $d_i$ times the individual log dimension bounds. The two entropy estimates just given prove $B(T)\le U(T)$, also for the enlarged class of presentations.

## 3. Existence of optimal hidden bases

Use the minimal chain and the endpoint convention of §1. We can add a constant to all $r_i$ on one gap and subtract it from $\ell_{i+1}$ on the next. At unchanged objective this allows the normalization
$$
          \sum_x \exp(u_i(x)/d_i)=D
                    \qquad\text{for every } i .                    \tag{6}
$$
On a bounded objective sublevel, $w\log D$ is bounded above, hence all $u_i$ are bounded above.

Fix initial bases and let $S_i$ give the current basis of $V_i$ in those coordinates. A prefix product ending at row $x$ on gap $i$ has entries of log size at most
$$
                      \ell_i(x)+\sum_{j<i}\max u_j .
$$
The corresponding suffix bound uses $r_i(x)+\sum_{j>i}\max u_j$. Since the fixed joint prefix map onto $V_i$ has a right inverse and the fixed joint suffix map has a left inverse, these imply, with a uniform constant $C$,
$$
       \log\|(S_i^{-1})_{x,*}\|_\infty\le C+\ell_i(x),\qquad
       \log\|(S_i)_{*,x}\|_\infty\le C+r_i(x).
$$
Indeed adjacent basis changes cancel and the endpoint changes preserve maximum norms. The pairing of this row and column is one, giving $u_i(x)\ge-2C$.

For discrete nontrivial valuation multiply each internal basis vector by a scalar of log size $z$, simultaneously replacing $\ell_i(x),r_i(x)$ by $\ell_i(x)-z,r_i(x)+z$. We can put each internal $\ell_i(x)$ in a fixed bounded interval. For trivial valuation both scores already have lower bounds from the row and column inequalities. Thus all scores are bounded, as are all matrix entries in the new bases. Constraints below a fixed log size can be discarded. Only finitely many arrays of truncated log sizes occur. For each realized array we can keep one witnessing chain of bases and minimize over a compact set of scores. This proves attainment.

## 4. Every transition satisfies its own subspace inequalities

At a minimum satisfying (6) take the tight reductions $R_{i,b}$ of (2) over $k$, using the rule of [22p §3](three-collinear-sites-from-determinants.md#3-the-subspace-inequality-at-a-minimum). In gap $i$ use the levels
$$
                           x_i(z)=u_i(z)/d_i .
$$
For a subspace $W$ at the input of transition $i$, weight its successive high-level **intersection** dimensions by $\exp(x_i)$ as in 22p (3), obtaining $\mu_i(W)$. For a subspace $Y$ at its output weight the successive **projection** dimensions by $\exp(x_{i+1})$, obtaining $\nu_{i+1}(Y)$. We claim
$$
              \mu_i(W)\le\nu_{i+1}\left(\sum_b R_{i,b}W\right)
                              \qquad\text{for every }W .             \tag{7}
$$

The distinction from the one-transition case is that a basis change affects another transition. We check its feasibility there. On the input of transition $i$, sort by decreasing $u_i$. Within each class of $r_i$ modulo the value group, use an upper block triangular change on the right, with blocks for equal $u_i$. In position $(z',z)$ lift its residue entry using valuation
$$
                           r_i(z')-r_i(z).
$$
This can be negative at an internal gap. The inverse has the same triangular bounds, by diagonal conjugation within the class. In the **preceding** transition the inverse acts on the left. Condition (2) is preserved because
$$
               r_i(z')-r_i(z)\ge\ell_i(z)-\ell_i(z')
$$
on the allowed entries, exactly the ordering $u_i(z')\ge u_i(z)$. At the first gap $\ell_1=0$ gives integrality in both directions.

On the output, within classes of $-\ell_{i+1}$, use a lower block triangular change on the left, lifting in position $(z,z')$ with valuation $\ell_{i+1}(z')-\ell_{i+1}(z)$. The inequality with $r_{i+1}(z)-r_{i+1}(z')$ likewise preserves (2) in the following transition. At the last gap the operation and its inverse are integral.

These two changes put the input and image subspaces in the required coordinates, with the same pivot multiplicities as in 22p §3. Decrease $r_i$ on the input pivots and increase $\ell_{i+1}$ on the image pivots by the same small amount. **Neither** change of scores enters another transition. Feasibility at this transition follows from the tight reductions, and the derivative is the difference of the right and left sides of (7) divided by $D$. Take subquotients along the matching classes of $r_i,-\ell_{i+1}$ as in 22p §3 for general $W$. This proves (7).

## 5. Passing through all the hidden states

Fix $0<\eta<1$. On gap $i$ for each integer $-N\le l\le N$ take
$$
          m_{i,l}=\left\lceil P\exp(2(i-1)\eta-l\eta)\right\rceil
$$
auxiliary coordinates of score $d_i l\eta$. The combined original and auxiliary coordinate $(z,l)$ on this gap has level
$$
                       b_i(z,l)=\lfloor x_i(z)/\eta\rfloor+l .
$$
Let $E_i(q)$ be the coordinates of level at least $q$. By (7) and [22p §4](three-collinear-sites-from-determinants.md#4-simultaneous-rank-tests), there is a fixed $L$ such that for $N>L$ and sufficiently large $P$ we may choose the $M_{i,b}$ so that
$$
       \operatorname{pr}_{E_{i+1}(q)}
           \left(\sum_b R_{i,b}\otimes\bar M_{i,b}\right)
              \bigg|_{E_i(q)}
           \quad\text{is injective for }-N+L\le q\le N-L .          \tag{8}
$$
Indeed at transition $i$ the large parameter there is $P\exp(2(i-1)\eta)$. Take the maximum of the required margins $L$, also larger than all absolute rounded scores. The choices of coefficient matrices at distinct sites are independent. Lift all matrices integrally. The **wire sizes and lists** depend only on $n,d_i,\eta,N,P$ and can serve any fixed finite family by enlarging the margin and $P$.

For a real list $a$ let $[a]$ denote a diagonal of log sizes $a$. We may take the entries in a common Gauss extension, choosing the same scalars whenever cancellation of diagonal matrices is required. Normalize each original slice to the integral matrix
$$
              \widetilde T_{i,b}=[\ell_{i+1}]^{-1}
                                 T_{i,b}[r_i]^{-1}.
$$
Set $K_i=\sum_b\widetilde T_{i,b}\otimes M_{i,b}$. The maps in (8) remain injective in reduction for $K_i$. Indeed every nonzero witnessing minor in (8) gives a minor of absolute value one after this normalization. All possible tight products carry the same row and column factors, and their ground leading coefficient is the indicated residue minor, exactly as in 22p §5. No field extension of the chosen $M_{i,b}$ is needed.

Now (4) in the endpoint bases factors as
$$
                   Z=(G_n K_{n-1})\cdots(G_2 K_1)G_1,
       \qquad G_i=([r_i][\ell_i])\otimes D_i .                      \tag{9}
$$
Here a bracket for a zero list at an end denotes the identity, and (9) uses one $G_i$ per gap. In particular $G_i$ has log sizes $u_i(z)+d_i l\eta$. The internal original bases have canceled. This factorization of the **matrix for the proof** does not require access to any hidden coordinate in (4).

Fix a threshold $q$ of (8) and a nonzero vector supported on $E_1(q)$. The first diagonal increases its maximum norm by a factor at least $\exp(d_1 q\eta)$, and all its largest coordinates are in $E_1(q)$. If a vector has all its largest coordinates in $E_i(q)$, dividing by a largest entry gives a nonzero residue supported there. By (8) the next $K_i$ preserves the maximum norm, with some largest coordinate in $E_{i+1}(q)$. The next diagonal multiplies the norm by at least $\exp(d_{i+1}q\eta)$ and leaves **all** largest coordinates in $E_{i+1}(q)$, since every multiplier off that set is strictly smaller. Iterating proves
$$
          \|Zx\|_\infty\ge e^{wq\eta}\|x\|_\infty
                          \quad(x\text{ supported on }E_1(q)).
$$
Thus at least $|E_1(q)|$ log Smith values are at least $wq\eta$. Otherwise the given coordinate space would meet the space of smaller Smith directions, including the kernel, nontrivially.

As in 22p §5, retain input levels $b$ from $-N+L$ through $N-L$. Counting at all thresholds gives
$$
 \begin{split}
 \sum_\rho e^{s_\rho(Z)/w}
     &\ge\sum_b e^{b\eta}
                \sum_z m_{1,b-\lfloor x_1(z)/\eta\rfloor}\\
     &\ge (2N-2L+1)P e^{-\eta}D .
 \end{split}
$$
The sum of exponentials on auxiliary wire $i$ divided by $(2N+1)P$ tends to $\exp(2(i-1)\eta)$ at fixed $N$. After $P\to\infty$ and $N\to\infty$, (5) is therefore at least
$$
                   w\log D-w\eta-2\eta\sum_i(i-1)d_i .
$$
Let $\eta\downarrow0$. This gives $B(T)\ge U(T)$ and proves equality, including against arbitrary enlarged presentations by §2.

## 6. The laws and compatibility of site sets

Define $\Pi$ by the common value. For a single gap use the ordinary two-site formula $L_{d_1}(s(T))$. This also equals the enlarged minimum by the same upper bound and Smith diagonalization. For one site use the maximum log size of its entries. Put $\Pi(0)=-\infty$.

* **Integral restriction.** In (5) pull the middle maps back into the matrices $M_{i,b}$, preserving integrality. The two endpoint maps are integral restrictions of the tested matrix. One may keep unused endpoint coordinates throughout (5) by this argument in both directions.
* **Product.** For the upper bound tensor the chains gap by gap, adding the two scores in each coordinate pair. Use the enlarged minimum. For the lower bound tensor both auxiliary systems. Their two-site matrices multiply by tensor product, so their log prices add, as do the auxiliary costs. They can be used in a common Gauss extension with disjoint variables.
* **Direct sum with all sites distinguished.** In the upper bound use the block sum of the chains, including the endpoint maps, normalized by (6) separately on each summand. The sums of exponentials on every gap then add to the same $D_1+D_2$, giving $w\log(D_1+D_2)$. For the reverse bound use the **same auxiliary lists** in §5 for both summands. At each middle site the index includes the summand, so choose the contraction matrices separately. The resulting two-site matrix is a direct sum because the endpoints also distinguish the summands. The diagonal scalars can be shared, since §5 works for every choice of those auxiliary scalars of the given sizes. The costs subtracted are identical. In the limit this gives the full soft maximum. Zero summands may be discarded by mutual restriction.

The one-gap and one-site cases of these laws are elementary. For a gap with no middle site the lower test is just the original matrix tensored with a scored diagonal wire, with its cost subtracted.

Inserting a trivial interior site splits a gap of length $d$ into two. In (3) insert the identity, splitting $u$ in proportion to the lengths. Keep the outside scores $\ell$ on the first new gap and $r$ on the second, and assign the inside scores to get the required totals. Their sum on each identity entry is zero. This preserves the upper cost. In (5) use the identical auxiliary space on the two gaps with identity transition and split its scores in the same proportions, taking the product of the two diagonals equal to the old one. This preserves the lower test.

Adding a trivial outer site costs at most zero by using a new one-dimensional end gap with zero scores and treating the old endpoint map as an interior slice array. Conversely the new first gap in a minimal chain has dimension one. In the upper formula absorb its only score $r_1$ into all $\ell_2$, making the first transition into the old left endpoint map. Condition (2) gives the required row bounds for that map. The enlarged objective on the old sites is unchanged since $L_{d_1}(r_1)=r_1$ in dimension one. The other end is identical, and a one-site vector with a trivial additional site has just its maximum log entry as log Smith value. Thus the price is independent of all padding, and we have the laws on arbitrary finite subsets of the line. In particular a common label on any subset costs its diameter times the log label count.

## 7. Dense values and field extensions

Here is a version for **every** real-valued nonarchimedean field. Read the minimum in (3) as an infimum in the dense case. We prove equality with (5), using just sequences for the additional step.

Take a minimizing sequence on the minimal chain. The bounds of §3 through the normalization of individual internal scores still apply, using integral multiples of any fixed positive value to normalize. The infimum is finite by the lower bound with one nonzero entry detected by a contraction. Pass to a subsequence so all scores converge. The entries of all basis matrices and inverses are uniformly bounded. Include also a finite number of sequences of scalars with log sizes tending to a basis of the additive group generated by the limiting scores $\ell_i,r_i$. Such scalars exist by density and the group is finitely generated free abelian.

Use as constants a countable subfield containing the entries of the original tensor and its fixed minimal presentation. By diagonal subsequence selection, the absolute value of every polynomial in these finitely many sequences over the constants converges. These values are bounded for each polynomial separately. The limit is a multiplicative nonarchimedean seminorm on the polynomial algebra. Quotient by the kernel of this seminorm and take fractions to obtain a valued field $K$. This field need only extend the chosen countable subfield, not the whole original field $F$. Its indicated coordinates are limits in this algebraic construction, with invertible basis matrices and the required integral endpoint changes. The limiting scores are feasible. Every fixed finite list of rational expressions used over $K$ can be evaluated back along the subsequence with convergent absolute values, since the nonzero denominators eventually stay nonzero.

When isolating endpoint support over a dense valuation ring, finite maximal-pivot elimination suffices: the ratios used to clear a row or column are integral. No principal-ideal assumption on the ring is needed.

The resulting presentation is a minimum over $K$ for the given tensor. Indeed if another choice of bases over $K$ strictly improved it, take the evaluating matrices back along the sequence. They are eventually invertible and the inverses have the indicated absolute-value limits. An endpoint change that is only asymptotically integral in both directions needs care. For such a matrix $S$ in the sequence, both $\log\|S\|_\infty$ and $\log\|S^{-1}\|_\infty$ are bounded above by quantities tending to zero. Replace it by an integral invertible endpoint change as follows.

At the left endpoint the input operation appears on the right of the first transition. Merely removing $S$ could mix columns of different $r_1$. Instead factor
$$
                          S=U R
$$
with $U$ integral invertible and $R$ upper triangular in order of increasing $r_1$, using integral row operations to clear each successive column by a largest pivot. Both $R,R^{-1}$ have maximum log entry at most $o(1)$ as upper bounds. To replace $S$ by $U$ we multiply the transition on the right by $R^{-1}$. By the ordering, a column can receive only columns of **no larger** allowed score. At the output end apply the same procedure to the transpose of the acting map, ordered by increasing $\ell_n$. These replacements worsen the bounds by at most $o(1)$. Any remaining small violations in (2) are absorbed by adding a common $o(1)$ to all $r_i$ with $i<n$. This contradicts strict improvement. The same argument applies when the first and last transitions coincide.

We can now apply §§4–5 to this minimum. Instead of powers of a uniformizer, use a multiplicative choice of scalars for the group of the limiting scores, by the basis scalars included at the start. In particular every required tight reduction and every lift of a difference in §4 is available. The subspace argument only needs that the indicated improving basis changes are impossible. The simultaneous rank argument is over the residue field of $K$.

Finally any fixed resulting lower test over $K$ can be transferred back with arbitrarily small error. Lift the finitely many $M_{i,b}$ by evaluation along the subsequence. If necessary multiply all entries at a site by a scalar of log size tending to zero from below so that the matrices are integral, using density. Take independent Gauss variables for the auxiliary scores. Each minor is a polynomial in those variables, and its Gauss absolute value converges by coefficientwise convergence of absolute values. In particular the top partial sums up to the rank of the limiting test converge, giving at least its value in the limit inferior. This proves equality over the original field. The enlarged presentation assertion follows as before, and §6 applies using approximations. For the direct-sum lower bound one uses simultaneous tests on the same lists for the two summands, transferring the finitely many matrices for each separately. For its upper bound (6) holds on each approximating presentation.

If $F$ embeds isometrically in any other such field, upper presentations carry over and lower tests carry over. The two opposite inequalities give identical values on the original tensors. This applies also to completion, ramification, and arbitrary Gauss enlargements.

**Scope.** These are paper proofs. The construction determines the entire line law over valued fields including trivial valuation. It does not determine the noncollinear prices on the plane, or compare the primes with an archimedean norm.
