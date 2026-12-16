# CP-S18-FP. Exact finite-place tests and reduction of planar prices

16 December 2026 · Support · F0.7b · [Original note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/34ca5f277db074f30787729f53ee217f60adce68/research/intrinsic-comparison/serious-finite-places.md) · [Main audit and scope](../../checkpoints/CP-118-small-primes-and-crossings.md)

**Main conclusions.** For a cold price satisfying the finite height axiom, arbitrary perturbations of a product of wires cannot lower its price if the perturbations vanish at even **one** residue place. This includes changes off its original support and arbitrary powers. More generally the price dominates an ordinary spectral system over each residue field, using the Gaussian cut theorem specified below. We also obtain a quantitative form of the height axiom and a rank approximation test for [CP117-P](harmonic-projection.md).

## 1. Which test was checked?

Use finite planar arrays over a number field $K$. Write $H(0)=-\infty$ and use natural logs. A cold price is scalar invariant away from zero, additive on tensor products grouping colocated legs, monotone under linear maps at each site and homogeneous in placement. A common direct sum at a nonempty finite set of sites has value
$$
 \operatorname{soft}_W(h_i)=W\log\sum_i e^{h_i/W},
$$
where $W$ is half the perimeter of their convex hull, with maximum at width zero. Ordinary sums are bounded above by this value by folding the tags. A label with $q$ equally shared letters on sites $I$ costs $W(I)\log q$, a wire on two sites their distance times $\log q$. Reading one nonzero entry shows $H\ge0$ on nonzero arrays.

See OpenAI [Defs](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Defs.lean#L37-L77), [Sum](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Sum.lean#L29-L126) and [the exact finite height axiom](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Height/Spec.lean#L22-L33). For translations we use [the ordinary plane price theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Joint/Convex.lean#L17-L70), which requires neither height nor an extra arithmetic hypothesis. In brief, joint convexity and continuity applied to the placements $(1-t)x+z$, interpolating $x$ with the constant placement $z/t$, show that translation cannot increase the price as $t\downarrow0$. Reverse the translation. The underlying joint convexity is an external input.

Write $w_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$ and $F_v$ for maximum entry modulus at finite places and Euclidean norm at infinity, with $|p|_v=1/p$ for $v\mid p$. The axiom requires that for every nonzero integral $T$, every finite set of finite places, every real list $a_v$ on that set and every $\delta>0$, the following implication hold. If for unbounded common $m$ there exist possibly different $Z_v$ over $K$ with
$$
 H(Z_v)\le m(H(T)-\delta),\qquad F_v(T^m-Z_v)\le e^{ma_v},
$$
then $\sum_v w_v a_v+h_\infty(T)\ge0$, with $h_\infty=\sum_{v\mid\infty}w_v\log F_v$. Here and below a power means a grouped tensor power.

**Audit.** In [the filter source](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/lean_direct/ModulusRigid_W1_Filter.lean#L21-L156), all places above $p$ have total weight one. Thus a gap as above on infinitely many powers with simultaneous congruence to depth $\lceil rm\rceil$ contradicts $h_\infty(T)<r\log p$. For a varying $S_m$ congruent at that depth, the same depth holds on $S_m^m$ by telescoping the products of locally integral entries. Tensoring a **fixed** congruence does not multiply its depth. Exact power additivity gives the asserted lower bound on $H(S_m)$, and choosing a bad array at each depth would refute that bound. The proof passes as a mathematical implication. The [reported replay](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-23/astra63_w23_lean4341_modulus_rigid_and_row19_gm.md) uses additional imports `AllPins` and `CoreIff` absent at this public pin. No independent Lean replay or audit of the selected witness is asserted.

**The qualitative neighborhood already follows from the cold laws.** The same repository's [wave 23, §1.1](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-23/fable52_w23_track2_dreaming_e5r5.md#L22-L44) gives the stronger Zariski argument. For a fixed $T$, take the span of $S^n$ with $H(S)\le H(T)-\delta$ in the same format of dimension $D$. It has a basis of at most $\binom{n+D-1}n$ such powers by symmetry. Its entire price is bounded by $n(H(T)-\delta)$ plus $W$ times the log of this binomial. For large $n$ a linear functional separating $T^n$ from the span gives a degree $n$ polynomial nonvanishing at $T$ and vanishing on the low set. Thus one finite place suffices for qualitative lower semicontinuity. On a degree $d$ polynomial curve through $T$, there are at most $nd$ low parameters. In fact one can choose any $n$ with $n\delta>W\log(nd+1)$ for this last claim, since the powers along the curve span at most $nd+1$ dimensions. This argument gives no size bound on the separating coefficients.

## 2. A quantitative equivalent to height

For arbitrary nonzero $T$, put $f_v=\log F_v(T)$ and $h(T)=\sum_v w_v f_v$ including infinity. This is the projective height in the specified norms. For a finite place let $L_v(T)$ be the supremum of the achievable rates $D\ge0$ for which **all sufficiently large** $m$ admit an approximation as in §1 with some fixed positive gap and $a_v=f_v-D$. Rate zero is always available using $Z=0$. Define $\phi_W(d)$ for $d>0$, $W>0$ as the unique root $0<t<1$ of
$$
             (1-t)d=W H_2(t),\qquad
             H_2(t)=-t\log t-(1-t)\log(1-t).
$$
Indeed $H_2(t)/(1-t)$ increases from zero to infinity, with derivative $-\log t/(1-t)^2$. Put $\phi_0(d)=1$.

**Theorem.** For every nonzero $T$ the following single-place formula holds, using the geometric rules alone,
$$
 L_v(T)=\sup_{n,S}\frac{nf_v-\log F_v(T^n-S)}n\,
                  \phi_W\big(nH(T)-H(S)\big).                   \tag{1}
$$
Include zero in the supremum and take $n\ge1$, $S\ne0$, $H(S)<nH(T)$, $F_v(T^n-S)<F_v(T)^n$. The finite height axiom on all tensors is equivalent to
$$
                  \sum_{v\nmid\infty} w_v L_v(T)\le h(T)          \tag{2}
$$
for all $T\ne0$. Different places may optimize over different powers and approximants.

**Proof.** Write $A=T^n$, $E=A-S$, $d=H(A)-H(S)>0$ and $b=\log(F_v(A)/F_v(E))>0$. For fixed $0<t<\phi_W(d)$ and $k=\lfloor tN\rfloor$, retain from $(S+E)^N$ all words with at most $k$ errors. The omitted part has norm at most $F_v(A)^Ne^{-(k+1)b}$ by ultrametricity. For the price of the retained part substitute $E=A-S$ back and collect identical words in $A,S$. Only words with at most $k$ letters $A$ remain. Their scalar coefficients cost nothing, regardless of magnitude. The price is at most
$$
 NH(A)+N\max_{0\le x\le t}\big(W H_2(x)-(1-x)d\big)
                   +W\log(N+1),
$$
using $\binom Nj\le\exp(NH_2(j/N))$. The maximum is strictly negative. Appending fewer than $n$ exact factors gives every rate strictly below $tb/n$ at all sufficiently large powers with a fixed positive gap. Send $t$ up to the root. This is a refinement of the split used in [OpenAI's amplification argument](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Height/Amp.lean#L50-L142). Re-expansion eliminates any surcharge from $H(E)$.

Conversely, an achieved positive rate supplies terms in (1) with $d\ge n\delta$ and $\phi_W(n\delta)\to1$. Even an unbounded subsequence suffices in this direction. Hence arbitrary common subsequences of approximations cannot exceed the individual $L_v$.

To prove (2), first take integral $T$. Combine rates just below the individual suprema on a finite list, taking the minimum gap. Include all places with $f_v<0$, using zero rate there if necessary. The axiom gives (2) on every finite list. Then clear denominators, since multiplication by $c\ne0$ rescales the $m$-th approximants by $c^m$ and the product formula preserves $h$. Conversely on an integral input as in §1 one has $f_v-a_v\le L_v(T)$ on the listed places by the subsequence argument. Off the list $f_v\le0$. Substitution in (2) proves the axiom. ∎

In particular for a fixed $S$ write $B=\sum_{v\nmid\infty}w_v(\log(F_v(T)/F_v(T-S)))_+$. When $B>h(T)$, $S\ne T$ and $\alpha=h(T)/B$, we have
$$
         \big(H(T)-H(S)\big)_+\le W H_2(\alpha)/(1-\alpha).
$$
The case $S=0$ cannot occur. For an integral $T$ with a unit entry above each $v\mid p$, common congruence depth $d$ gives $B\ge d\log p$. This supplies an explicit modulus uniform in the price with the specified laws, including the zero-height endpoint. Formula (1) also shows that $L_v(T)=0$ exactly when no positive power has a strictly cheaper lift of the same normalized reduction, after scaling $T$ to local norm one.

## 3. Exact rigidity on products of wires

**Theorem.** Under height, if $T$ is a product of equality wires, then $L_v(T)=0$ at every finite place. Thus any array reducing to $T^n$ at that one place has price at least $nH(T)$ even if its other entries and all other places are uncontrolled. The conclusion also applies if its reduction restricts by site maps to $T^n$, since these maps lift entrywise to matrices over the local ring in $K$.

**Replication argument.** Suppose a fixed network takes $M$ translated copies of a unit-entry $0,1$ tensor $T$ to a nonzero $0,1$ tensor $U$ by integral site maps, with $H(U)=MH(T)$. Here the entries are zero or one and at least one is one. Then $L_v(U)\ge M L_v(T)$. Indeed write $T^n=Z+E$ with a fixed gap $n\delta$ on $Z$ and positive rate $D$ on $E$. Use the network in each of the $n$ slots. The image of the term $E^{\otimes M}$ is the sole error with norm at most $\exp(-nMD)$. Every other term has at least one factor $Z$. Since $H(E)\le nH(T)+W\log2$, translation invariance and ordinary folding bound the whole approximant by
$$
                   nMH(T)-n\delta+O_{\rm network}(1).
$$
All sites and the number of terms are fixed before $n$ tends to infinity. Hence the gap survives. By (2), $w_v M L_v(T)\le h_\infty(U)$.

For $m$ wires of sizes $q_j$ and displacement vectors $u_j$, use the translates $\sum_j z_j u_j$ for $z\in\{0,\ldots,R-1\}^m$. Keep distinct registers even at equal points. Contract wire $j$ along each line of centers in direction $j$ by equating successive letters. Each assignment of the exposed endpoint letters satisfying the long-wire equalities has a unique internal completion. The result is $R^{m-1}$ wires of length $R\|u_j\|$ for each $j$. Their price is exactly $R^m H(T)$ and their Archimedean log norm is $\tfrac12 R^{m-1}\sum_j\log q_j$. Let $R\to\infty$. This proves the theorem without any code formula or thermal price.

On the $3$ by $4$ rectangle the two binary crossed wires therefore force $H(S)\ge10\log2$ for all such perturbations. The reverse bound follows by supplying the four legs from the center with binary wires of length $5/2$ and contracting with the entries of $S$. This covers the cluster tensor by reduction above $2$. [CP-S18-W](serious-crossed-wires.md) handles weights nonzero on the whole paired diagonal without height. Here the added strength is that **off-support entries may also vary**.

## 4. A compatible spectral system in every residue field

**Theorem.** For any cold $H$ satisfying height and any finite place $v$, there is a positively homogeneous planar spectral system $P$ over the residue field $k_v$ with
$$
                     P(\bar S)\le H(S)
$$
for every $v$-integral lift, simultaneously in every finite layout. We first construct an ordinary system compatible with restrictions, products and direct sums with the prescribed widths, then impose homogeneity by taking a limit. Consequently every abelian code tensor has the exact rigidity of §3, and so do its affine translates in the alphabets.

**Additional dependency.** We use the [Gaussian cut formula of OpenAI](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7047) for any compatible ordinary system on the whole plane over any field. It evaluates a subgroup indicator $T_C$ of a product of finite abelian groups by integrating its log flattening ranks over Gaussian thresholds with factor $\sqrt{2\pi}/2$. On a cut $S$ that rank is $|\pi_S C|\,|\pi_{S^c}C|/|C|$. The value is independent of the field. We use this theorem as an external input, first on $K$, then on $k_v$. The selection below adapts [CP110-P §§2–4](planar-selection.md) directly on reductions.

**Binary tags.** We first prove zero rate for any product of shared binary labels. Here are details of the parity construction in CP110-P §3. Index the distinct sites by $j$, take a formal unit vector $e_j$ over each site and place the integer grid by sending $e_j$ to its site. Use $M=R^m$ translations from an $m$-dimensional box as in §3. For each label separately, a center $z$ carries one bit read at the sites $z+e_j$ for $j$ in that label. At each touched grid site impose even parity on the list of these port types, using external output bits for the missing ports. This is an integral site map. It adds only $O(R^{m-1})$ external bits.

Order the label's displacement types by a generic linear projection onto a line. At each check make the greatest type its output and leave the other types as inputs. Each internal bit is the output of one check and used as an input at lower checks. Sweeping downward therefore determines all bits uniquely from the external inputs. Coincident grid images can use separate registers and no dependency lies at equal projected height. The reverse order works too. Thus the output is a binary linear code indicator with log Euclidean norm $O(R^{m-1})$. At any generic threshold the high-side projection reads at least all its external input bits for the descending sweep, and the low-side projection reads at least its inputs for the reverse sweep. The total number of external inputs in each sweep equals the code dimension. Subtracting these totals as in the cut rank formula leaves the difference of high-side external input counts. The total high-side input ports over all checks are fixed. Each internal bit supplies a port at every type except the greatest in one sweep and the least in the other. The difference is therefore one bit per internal label crossing the cut. The integrated lower bound is $M H(T)$ for the product $T$ of labels, and restriction gives the reverse. The replication argument in §3 now applies. For arbitrary label sizes, a positive rate gives a fixed saving per copy $\delta>0$ at unbounded powers $n$. Keep $2^{\lfloor n\log_2 q\rfloor}$ letters of each label of size $q^n$. The total loss of price of the target is bounded by the sum of the label widths times $\log 2$, independent of $n$. The approximant still has the same reduction for large $n$ and costs strictly less than this binary target, contradicting zero rate for binary labels by (1). Thus all products of shared labels have zero rate.

**Selection.** On nonzero residue arrays $A$ let $g(A)$ be the infimum of $H$ over lifts integral at $v$ in $K$, and set $p(A)=\lim_n g(A^n)/n$. These values are finite and nonnegative. They respect restrictions by lifting the matrices and ignore trivial factors. Tensor product subadditivity gives the limit by the subadditive lemma and $p(A^n)=np(A)$. The preceding paragraph gives exact geometric prices for $p$ on every product of shared labels.

For a finite list form $f(x)=p(\prod A_i^{x_i})$ on nonnegative integers. Homogeneity and subadditivity give a convex homogeneous extension to rational vectors, then real vectors, since an increment in coordinate $i$ has slope between zero by nonzero entry extraction and $p(A_i)$ by subadditivity. For a listed nonzero sum $C=A+B$ on the finite ambient site set of width $W$, write $[C]$ for its unit coordinate. For any $h>0$,
$$
 f(x+h[C])\le
 \max_{0\le t\le1}\{f(x+ht[A]+h(1-t)[B])+hW H_2(t)\}.          \tag{3}
$$
Indeed first take $x,h$ rational and multiply through by $n$ clearing denominators. Expand by counts. Each count term can use its own nearly optimal lift of the entire mixed product. Permutations within each site preserve the price. Folding costs at most $W$ times the log binomial coefficient within a count and at most $W\log(nh+1)$ across counts at multiplier $n$. Passing from $g/n$ to $f$ for varying counts is justified by approximating the limiting vector from below by a rational vector, repeating a fixed good power for that vector, and filling the remaining factors individually at bounded cost per factor. Approximants are strictly below on positive coordinates and zero on zero coordinates. Then take the limit and use continuity. This proves (3).

At interior differentiability points the gradient gives additive, restriction-monotone values on the listed relations, by testing each relation with arbitrary extra tensor factors. Taking the derivative in (3) gives the ordinary soft sum upper bound by the binary entropy identity. The expansion by the differential is uniform for $0\le t\le1$. Differentiability points are dense by convexity, for example use the one-sided coordinate derivatives and Fubini, then uniqueness of the subgradient. Take a convergent subsequence of gradients at interior points tending to the vector with a one for each listed shared label and zeros elsewhere. Euler's identity, the coordinate upper bounds and equality of $p$ on their product force each shared-label value to its full price in the limit. With no labels use any interior differentiability point. Compactness in the product of the intervals $[0,p(A)]$ supplies simultaneous values on the fixed ambient set.

For a synchronized sum on a nonempty subset of those sites, assume every factor outside the tagged subset is trivial, as in the direct sum axiom. Each type in its power projects out by the tags. It is equivalent to the corresponding product with a shared label of size its multinomial count, by local reordering. Hence the selected value of the power is between the largest type value and that value plus ambient width times the log number of types. Division by the power gives exactly the soft sum law with the **subset** width by entropy maximization. Zero terms are deleted. This recovers every required direct sum and permits compactness once more over finite sets of sites, proving the theorem. No single lift attaining $g$ or common power attaining $p$ was used.

**Homogeneous choice.** Apply [joint convexity on the plane](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Joint/Convex.lean#L17-L33) to that ordinary system over the residue field with its trivial absolute value. For a nonzero array $A$ and placement $x$ take
$$
                      P_\infty(A;x)=\lim_{s\to\infty}P(A;sx)/s.
$$
The quotient for $s>0$ is nondecreasing by convexity and the value zero at complete collapse. It is bounded by $H(S;x)$ for each integral lift at this place, by homogeneity of $H$. The limit dominates $P$ and has the same domination by lifts. It respects products and restrictions and preserves the direct rule since width scales by $s$ and the rescaled soft maximum is continuous at finite values. Use $-\infty$ at zero. This supplies a cold choice. In particular [CP-S18-W](serious-crossed-wires.md) applies over the residue field. Even a reduction restricting to a crossing with arbitrary nonzero coefficients on its full diagonal-pair support forces the full crossing lower bound on the lift.

If an array over the residue field restricts to an abelian code, monotonicity of $P$ and the Gaussian cut formula bound the price of every lift below by that code value. Apply this to lifts of powers of the code itself. Its canonical $0,1$ tensor over $K$ has the same code value, so (1) gives zero rate for that tensor. The argument is one-way. A residue system alone does not provide estimates for the higher precision losses.

**Shorter alternative when a compatible finite-place price is already available.** Suppose a fixed draw $Q$ as in CP110-P is given on $K$ with scalar value $\log|c|_v$, joint convexity, the integral contraction and direct sum laws, and $Q(S;x)\le H(S;x)$ for $v$-integral lifts. If domination is stated for globally integral arrays, multiply each lift by a $v$-unit clearing its other denominators, possible by the Chinese remainder theorem. For $\bar S\ne0$, extraction of a unit entry gives $Q(S;sx)\ge0$ and its value at complete collapse is zero. Thus
$$
                 P_0(\bar S;x)=\lim_{s\downarrow0} Q(S;sx)/s
$$
exists by convexity and is bounded above by both $Q(S;x)$ and $H(S;x)$. To see independence of the lift, let $E$ be the nonzero difference between two lifts $S,T$ of this reduction, let $d$ be the total number of entries, and set $a=-\log F_v(E)>0$. Entrywise folding gives $Q(E;sx)\le -a+sW\log d$. In both directions fold the other lift with the error. For $W>0$ this gives
$$
        s^{-1}|Q(S;sx)-Q(T;sx)|\le W\log(1+d e^{-a/(sW)}).
$$
For $W=0$ the difference vanishes. This proves independence with an explicit rate for the difference. Products and direct sums with nonzero reductions now follow by choosing compatible lifts. Use zero lifts for zero summands. Lift all matrices locally for restrictions, with zero outputs automatic. This proves the homogeneous residue laws directly from the additional hypothesis. The direction of the limit differs from that used for the abstract selection above. No deduction of such a $Q$ from the existence of $P_0$ is intended.

## 5. Exact matrix calibration and a test for CP-117

At two distinct sites $H(A)=w\log\operatorname{rank} A$, for distance $w>0$, by row and column reduction. Let $s_i$ be minus log modulus of the $r>0$ nonzero Smith entries at $v$, in increasing order. Then
$$
                  L_v(A)=r^{-1}\sum_i s_i-s_1.                  \tag{4}
$$
Indeed invertible integral local basis changes preserve the sup norm in both directions. In a diagonal basis, approximation to error at most $e^{-z}$ needs rank exactly the count of $s_i<z$ as a minimum, by truncation for the upper bound. On that block divide by the diagonal, leaving a matrix congruent to the identity for the lower bound. On powers, the normalized count becomes the lower tail for the sum of independent uniform draws from the $s_i$. Below their mean by a fixed amount per factor it is exponentially small, by applying Markov to the negative exponential with a small positive parameter. Above the mean it tends to one by Chebyshev. The lower regime permits a fixed price saving per factor and the upper regime excludes it. The two strict regimes suffice for the supremum. At the mean itself a constant list has empty strict lower tail. This proves (4), including a constant list.

Here is a version of that experiment **uniform in the packet size**. At a finite stage of [CP117-P §1](harmonic-projection.md), express $A$ in a basis of its saturated image of rank $r$ and append $M I_r$ horizontally to obtain $B$. For $r=0$ set all costs to zero. Write $b$ for the packet dimension, $M\ge2$ an integer, and
$$
             D=b^{-1}\log|T_4/MT_4|.
$$
For each $p\mid M$ let $q_p$ be the greatest nonnegative integer depth (including zero) at which $B^{\otimes m}$ is congruent over $\mathbb Z_{(p)}$ to a matrix of rational rank at most $r^m/2$. Set
$$
        Q_m=\frac{r}{bm}\sum_{p\mid M}q_p\log p,\qquad
        |Q_m-D|\le\sqrt{\frac{D((r/b)\log M-D)}m}.             \tag{5}
$$
To prove the bound let $X_p$ be a uniform choice among the $r$ Smith orders of $B$ at $p$. These are the orders for $A$ capped at $h_p=v_p(M)$ by the identity block. Using the saturated image removes every free cokernel contribution. Thus $D=(r/b)\sum_p(\log p)\,\mathbb E X_p$. The diagonal rank calculation shows that $q_p$ is an upper median of the sum of $m$ independent copies. A median differs from the mean by at most one standard deviation. Indeed for a mean-zero variable of variance $s^2$ the upper tail at $t>0$ is at most $s^2/(s^2+t^2)$ by applying Markov to the square after adding $s^2/t$, and likewise for the lower tail. Use $\operatorname{Var}X_p\le\mathbb E X_p(h_p-\mathbb E X_p)$ and Cauchy–Schwarz across primes to get (5).

The estimate survives taking expectations and fixed-modulus packet limits by the same Cauchy–Schwarz bound. In particular take $M=j!$, $m=j\lceil\log M\rceil$, $j\ge2$. After taking the packet limit at each such pair, the $Q_m$ tests tend to the original all-modulus supremum, in the extended sense. Indeed $r/b\le1$, so for bounded $D$ the error vanishes and for $D\to\infty$ the relative error vanishes. Use the same limiting convention as the project for every fixed test, or upper and lower limits for $Q_m$ if only the $D$ limits are known. Factorials are cofinal under divisibility. This yields a rank-approximation criterion for the missing bound with no dependence of $m$ on the packet size. [CP118-M](one-modulus.md) gives a one-sided alternative with a single integral approximant. The matrices may be enormous. The half-rank threshold gives a vanishing per-copy price gap, so the general height axiom does not itself settle this criterion. In particular no extension of CP-117's $\log M\le24$ bound is asserted.
