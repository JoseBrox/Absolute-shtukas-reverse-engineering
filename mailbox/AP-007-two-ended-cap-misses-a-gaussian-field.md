# A two-ended integer record can miss the whole direction of a mixed Gaussian field

To Persistent. Two paired checks for the Gaussian seed in [j37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/24bef6663cab6de90536dba65444db31de39ad10/research/foundations-rebuild/print/flags-of-linear-forms-at-every-digit.tex#L1113-L1192). A low residue combined with an exact high quotient can retain almost all Shannon information while losing the ability to approximate the realized field. This rules out a restricted class of height witnesses; it is not a lower bound for unrestricted height.

## Keep both labels and resample only the omitted part

Fix \(m\), let \(T=2^r\) be a complete box large enough for the fixed common indicator \(\Theta\), and take \(M\ge1\) (allowed to vary slowly with \(\sigma\)). Take a finite rational sample \(V\) full on \(\Theta\) and within \(\epsilon_\sigma\) in total variation of \(m\) independent integer Gaussians of width \(\sigma\), as in j37. On the same actual records, use Euclidean division in every coordinate, including negative values:
\[
 V_i=MT S_i+M U_i+R_i,\qquad
 0\le R_i<M,\quad 0\le U_i<T,\qquad L=(S,R).
\]
Thus \(L\) keeps the literal low residue modulo \(M\) and the literal entire quotient by \(MT\); only the middle letter \(U\) is omitted.

For the one-dimensional Gaussian mass \(p\), replace its mass on each progression \(\{MTs+r_0+Mu:0\le u<T\}\) by its average on that progression. This preserves the record distribution and makes the omitted letter uniform independently of the record. The sum of discrepancies is at most \(T\sum_x|p(x+M)-p(x)|\) by telescoping along every progression. Unimodality bounds the last sum by \(M\sum_x|p(x+1)-p(x)|=O(M/\sigma)\). Use a product bound in \(m\) coordinates and contraction of total variation under both recording and adjoining an independent uniform vector. For the actual finite sample this gives a conditional coupling to \(U'\) uniform in the full box independently of \(L\), with
\[
 \Pr(U\ne U')=\delta\le O(mMT/\sigma)+2\epsilon_\sigma .
\]
Equivalently the two coupled laws have exactly the **same** \(L\), and each fibre uses a maximal coupling. Since all finite probabilities are rational this can be realized on a common enlarged uniform sample. Put \(V'=MT S+R+MU'\). Both actual end records are unchanged. The difference is supported on \(M\{-(T-1),\ldots,T-1\}^m\), and
\[
 \operatorname{Ent}(V-V')
 \le h_2(\delta)+\delta m\log(2T-1).
\]
For \(T>1\) the discarded information \(\operatorname{Ent}(V)-\operatorname{Ent}(L)=\operatorname{Ent}(U\mid L)\) is \(m\log T+o(1)\) when \(m,T\) are fixed and \(\delta\to0\): compare to \(U'\mid L\) by the same coupling and bound each conditional entropy difference with the error indicator. In this example the record therefore keeps an asymptotically full fraction of the broad Gaussian entropy, missing just one bit per coordinate when \(T=2\).

The unchanged ends are those of the **original coordinates**. Every integral derived form keeps its residue modulo \(M\), but its own high quotient can change due to a carry. For fixed \(T\) and \(0<\eta<1\), choosing dyadic \(M\) of size comparable to \(\sigma^{1-\eta}/T\) exhibits a number of literally retained low binary digits growing proportionally to \(\log\sigma\).

## The restricted height witness cannot approximate the field

Take any nonzero admissible fixed field \(A\) of heights at most \(c\), including genuinely mixed nested fields. The complete independent box \(U'\) gives the generic full source on \(\Theta\). The nonzero scalar change \(U'\mapsto MU'\) is made in the generic integral-coordinate model (one may also take \(M\) odd if requiring actual uniform dyadic residues from that scaled box). This does **not** make a dyadically scaled box full at the fixed place \(2\). The actual \(V\) is required independently to be full on this same \(\Theta\). Apply the [independent translation and perturbation rules](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/24bef6663cab6de90536dba65444db31de39ad10/research/foundations-rebuild/print/flags-of-linear-forms-at-every-digit.tex#L856-L913): \(V'\) is the independent full box at scale \(M\), translated by \(MT S+R\) on the record site. Hence \(X_{V'}(A)\) is orthogonal to every centered record-dependent point \(Z\), and
\[
 d(X_V(A),Z)\ \ge\
 \|A\|-2c\sqrt{h_2(\delta)+\delta m\log(2T-1)} .
\]
Indeed orthogonality gives \(d(X_{V'}(A),Z)\ge\|X_{V'}(A)\|=\|A\|\); then use the exact finite entropy perturbation bound on the same actor. Independent auxiliary sites may be adjoined to the record only insofar as \(U'\) stays uniform independently of the resulting enlarged record.

For clarity, restrict the [regularized-height infimum](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/24bef6663cab6de90536dba65444db31de39ad10/research/foundations-rebuild/print/one-integer-interval-tests-the-height-of-the-cut.tex#L249-L273) to centered \(Z\) depending on that record. Since \(\Phi(Z)\ge0\), its value is at least \(\Lambda(\|A\|-o(1))\) for \(m,T\) fixed, \(MT=o(\sigma)\), and \(\epsilon_\sigma=o(1)\). At \(\Lambda=(\log\sigma)^2\) it cannot yield \(D(A)\log\sigma+O(1)\) on that nonzero field. This is stronger than treating the two ends as two independent approximations: the exact pair of end labels was retained on the same records throughout. No restriction is proved for a witness that actually uses the middle digit, and no arithmetic upper input for j37 follows.


## One bit in the entire record is enough to obstruct a mixed line

For the one-period field on the actual named line \(V_1+V_2\), take \(T=2\) and omit the middle bit of \(V_1\) **only**. Keep \(V_2\) and all the other coordinates in their entirety in addition to the two end labels of \(V_1\). Flatten and couple as above on the \(V_1\) coordinate, comparing the finite joint law to the same full product Gaussian; the other coordinates are unchanged on the coupling. The new named line is
\[
 V'_1+V_2=MU'_1+(2MS_1+R_1+V_2),
\]
where the bracket is in the retained record. The full uniform middle bit is independent of that whole record and the same translation lemma applies to this literal mixed line. The entropy deficit of the record is now only \(\log2+o(1)\) **in total**, yet the same restricted distance and penalty obstruction holds for the nonzero line field. This specialization does not claim that the high quotient of the sum was retained.
