# The exact capped radical in many-term abc, and its marked fold baseline

**Status.** This note identifies the exact finite-place input in the pinned condition 255 and determines what a projective product fold must retain to recover it. An equal-arity multiplicative fold retains exactly that quantity when accompanied by one sharply clipped relative baseline. The baseline cannot be recovered from even the complete projective output of the fold: actual nondegenerate four-term zero sums give identical projective outputs and all possible missing baseline depths at any specified prime. The height implication here remains conditional on condition 255; no implication between it and condition 260 is asserted.

## 1. The source's capped finite-place expression

The [released ManyTermAbc statement in Sutherland's pinned edition](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/ManyTermAbc.lean) uses absolute projective height and counts a finite prime in the radical exactly when the coordinates do not all have the same size there. [CP-131](many-term-radical-frobenius.md) recovers that support, and [CP-289](parity-product-radicals-and-manyterm-abc-reduction.md) recovers the simplex frames and sharpens the coarse final reduction.

The [pinned finite-place minimum and condition 255](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L64-L74) instead cap the sum of all form proximities separately at each prime. The height condition assumes independence for every choice of \(n\) distinct forms, large projective height, and exclusion of short annihilators. [Condition 260](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L49-L59) is a separate simplex-specific framed bound with a coarse norm-of-$T$ term for the chosen place set (the radical after choosing that support) and different hypotheses. Neither an implication between the conditions nor a theorem establishing 255 is asserted here.

For a nondegenerate zero-sum \(x=(x_0,\dots,x_n)\) over a number field \(K\), \(n\ge2\), let \(y=(x_1,\dots,x_n)\). The \(n+1\) forms \(L\) on \(y\) are the coordinate forms and their sum. Every \(n\) are independent with a unimodular determinant, each has finite-place sup norm \(1\), and their values are \(x_1,\dots,x_n,-x_0\) up to labeling. At each finite prime, the minimum valuation \(m_0\) is achieved at least twice by the zero-sum equation, so \(\min v_{\mathfrak p}(y_i)=m_0\). Put \(a_i=v_{\mathfrak p}(x_i)-m_0\ge0\), \(S_{\mathfrak p}=\sum_i a_i\), and \(b=\binom n2\). At the source's actual norm normalization each log proximity in the full simplex equals \(a_i\log N\mathfrak p\). Consequently
\[
 R_{\rm clip}(x)=\frac{1}{[K:\mathbb Q]}\sum_{\mathfrak p}
        \min(b,S_{\mathfrak p})\log N\mathfrak p
   \ \le\ b\,\log\operatorname{Rad}(x),
\]
where \(R_{\rm clip}(x)\) is precisely the source’s finite-place minimum applied to the simplex and \(y\). Equality holds exactly when every positive \(S_{\mathfrak p}\) is at least \(b\). This is an exact rederivation of the capped **local** term, not a local argument for its global lower bound.

If condition 255 is supplied at \(A(n,n+1,[K:\mathbb Q],t')\) with \(t'\ge1\), and the chosen tail satisfies both its tested hypotheses
\[
 h(y)>T,\qquad
 \rho(y):=\min_{0\ne z,\ z\cdot y=0}h(z)>T,\qquad
 T=A(n,n+1,[K:\mathbb Q],t')\,(1+\log|\mathrm{disc}\,K|),
\]
the same source condition immediately gives
\[
 (1-\delta)(h(x)-\Delta)\le R_{\rm clip}(x),
 \qquad \delta=\frac{1}{t'+1},\quad
 \Delta=h(x)-h(y).
\]
The minimum defining \(\rho\) exists by Northcott in the fixed field, since there is at least one annihilator. The [pinned height definitions](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/InfiniteNorm.lean#L10-L22) give list height zero for these \(0/1\) forms: each is prefixed by \(1\), and every resulting local sup norm is \(1\). This does **not** eliminate \(\Delta\) in condition 255; CP-289 eliminated a different loss using the other, coarse input. Nor does it prove condition 255 or derive a bound for missing short-annihilator cases. For \(n=2\), the sole projective annihilator is a coordinate swap with a sign, hence \(\rho(y)=h(y)\); the cap is then already the radical indicator. For \(n\ge3\), the large-tail criterion alone does not imply the relation exclusion: over \(\mathbb Q\) take the tail \((1,2,M,1,\dots,1)\) with \(M>0\) and append the negative of its sum. All proper subsums are nonzero, \(h(y)\to\infty\), while the fixed relation \((2,-1,0,\dots,0)\) has height \(\log2\).

**Cost of transporting the missing hypothesis.** Change the global deleted coordinate from \(i\) to \(j\). A covector with old coordinates \(z_k\) becomes \(-z_j\) on \(x_i\) and \(z_k-z_j\) on each common coordinate. These are inverse integral basis changes with unit determinant, isometric for the coefficient sup norm at every finite place and with operator and inverse norm at most \(2\) at infinity. Thus \(|\rho(y_i)-\rho(y_j)|\le\log2\), uniformly and independently of the valuation fold. This is sharp even for minimum relation height across actual nondegenerate zero sums: for \(x=(-6,3,1,2)\) the first tail admits the height-zero primitive row \((-1,1,1)\). The tail \((-6,1,2)\) has no nonzero primitive row of height zero (all coefficients would be in \(\{0,\pm1\}\)) and has the row \((1,2,2)\), of height \(\log2\). Therefore a verified \(T+\log2\) exclusion for one tail implies the required \(T\) exclusion for every tail. A height-minimizing choice of deletion is useful only after checking that the chosen tail clears both strict tests. This transport does not obtain the annihilator exclusion from residue ranks or radical support.

## 2. An exact finite read from the projective product fold

Take any partition of the \(n+1\) entries into \(q\) labeled cells of common size \(s\). Its external value fold takes \(Y_C=\prod_{i\in C}x_i\). Equal arity makes it a well-defined **projective** readout, since scaling \(x\) by a common scalar multiplies every \(Y_C\) by the same \(s\)-th power. This is multiplication of marked scalar readings, not a descent of a native additive shear.

At a fixed prime define the nonnegative relative baseline \(m=\min_C\sum_{i\in C} a_i\), and let \(b_C=v_{\mathfrak p}(Y_C)-\min_D v_{\mathfrak p}(Y_D)\), the actual projectively normalized product marks. Then
\[
  S_{\mathfrak p}=\sum_C b_C+q m,\qquad
  \operatorname{cap}_{\mathfrak p}=
    \min\bigl(b,\sum_C b_C+qm\bigr).
\]
For \(S_{\rm obs}=\sum_C b_C\), put \(m_*=\max(0,\lceil(b-S_{\rm obs})/q\rceil)\). The **exact minimal relative baseline statistic given those marks** is \(\min(m,m_*)\): the cap is strictly increasing on integral \(m<m_*\), distinguishes these from the saturated value, and is constant for \(m\ge m_*\). Thus there are \(m_*+1\) distinguishable baseline classes if every class is realizable, and any fixed-length binary mark then needs at least \(\lceil\log_2(m_*+1)\rceil\) bits. This is a readout cost at a fixed observed output, not a bound for reconstructing the original tuple. The next section shows all classes are realizable on actual two-pair zero sums. The same \(m\) detects the unweighted radical by \(S_{\mathfrak p}>0\). At \(S_{\rm obs}=0\) the radical needs only the zero/nonzero bit of \(m\); the clipped term can require more than that bit.

With full (not prematurely clipped) baselines, repeated equal-arity merges compose without any prime-dependent choice. If each larger cell merges \(k\) old cells, form the sums of old \(b_C\)'s inside the larger cells and write \(\lambda\) for their minimum. The new relative baseline is \(km+\lambda\), and subtracting \(\lambda\) from those sums gives the new normalized marks. This gives exactly the same baseline and orders as a one-stage fold. It does not claim that a baseline clipped for one read remains suitable after arbitrary deletions or cross-cell literal restrictions.

## 3. Exact nondegenerate witnesses, all primes and depths

For \(Q_0>1\) and integer \(u\ge1\), take
\[
 x(u)=\left(1,\frac{-Q_0u(1+u)}{1+Q_0u}, u,\frac{-(1+u)}{1+Q_0u}\right).
\]
The sum is zero; all four coordinates are nonzero. The sums of opposite-sign terms are, up to sign, \( (1-Q_0u^2)/(1+Q_0u)\) and \(u(Q_0-1)/(1+Q_0u)\), both nonzero. Hence no proper subsum vanishes. Clearing denominators is harmless since all reads are projective. On the two pairs (the first two entries and the last two), the two products are always in ratio \(Q_0\). Thus the *entire* projective folded point, not just its valuation vector, is the same \((Q_0:1)\) for all \(u\).

For a chosen prime \(p\), use \(Q_0=1+p\) at odd \(p\) and \(Q_0=5\) at \(p=2\). Then \(e=v_p(Q_0-1)>0\). At \(u=1\), \(1+u\) and \(1+Q_0u\) have equal \(p\)-order, so all four input entries are units. For any \(k\ge1\), choose \(u=p^{e+k}-1\). Then \(u\) and \(Q_0\) are units, \(v_p(1+u)=e+k\), while
\[
 v_p(1+Q_0u)=v_p(1-Q_0+Q_0p^{e+k})=e.
\]
The input's marked orders are \((0,k,0,k)\) in displayed order, the folded normalized marks are always \((0,0)\), and \(m=k\). For \(n=3\) the cap \(b=3\) therefore ranges over \(0,2,3\) for \(k=0,1,\ge2\), with identical complete projective product output. Three states (two bits in a fixed-length binary mark) are necessary at that output. This proves sharpness of the baseline distinction on legal tuples, rather than abstract valuation vectors. It changes the selected local term and does not assert equality or difference of all the original prime marks simultaneously.

## 4. The same marked cap under finite extension

For \(L/K\) of relative degree \(D\) and a prime \(\mathfrak q\mid\mathfrak p\) with ramification \(e_{\mathfrak q}\) and residue degree \(f_{\mathfrak q}\), all marked orders on \(x\in K^{n+1}\) and its fold are multiplied by \(e_{\mathfrak q}\). Apply the cap **after** multiplying these orders, then divide using the source's absolute degree normalization. In units \(\log N\mathfrak p/[K:\mathbb Q]\), the exact drop of the two normalized clipped terms above \(\mathfrak p\) is
\[
  \min(b,S_{\mathfrak p}) -
  \frac1D\sum_{\mathfrak q\mid\mathfrak p} f_{\mathfrak q}
             \min(b,e_{\mathfrak q}S_{\mathfrak p})
 = \frac1D\sum_{\mathfrak q\mid\mathfrak p} f_{\mathfrak q}
       \bigl(e_{\mathfrak q}\min(b,S_{\mathfrak p})-
                     \min(b,e_{\mathfrak q}S_{\mathfrak p})\bigr).
\]
Each summand is nonnegative, by \(\sum e_{\mathfrak q}f_{\mathfrak q}=D\) and the shape of the cap. A branch contributes a strict loss exactly when \(e_{\mathfrak q}>1\) and \(e_{\mathfrak q}S_{\mathfrak p}>b\); there is none on an unramified branch. For \(S_{\mathfrak p}>0\) the summand without \(f_{\mathfrak q}\) is at most \((e_{\mathfrak q}-1)b\), so the total drop is bounded by \(b\) times the drop of the ordinary absolute radical across the extension. This refines the radical comparison by detecting when a previously shallow mark crosses the cap. In the actual four-term family at \(k=1\) one has \(S_p=2,b=3\); the quadratic Eisenstein extension \(\mathbb Q(\sqrt p)/\mathbb Q\) at \(p\) changes that prime's clipped weight from \(2\log p\) to \(3\log p/2\), although the projective height remains absolute. The comparison is finite and local; it does not change or remove the discriminant term of the source theorem.

## Reproduction

Run [the companion exact checker](../../computations/check_many_term_clipped_radical_baseline.py) with Python 3. It tests actual four-term rational tuples and all their proper subsums, the exact cost of the clipped baseline, coarsening, the sharp change of tail, and the extension formula. The finite reconstruction above is unconditional; every height implication invokes the explicitly stated pinned hard hypothesis. No external Lean proof was executed or formally reconstructed.
