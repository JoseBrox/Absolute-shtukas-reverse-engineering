# A genuine two-row scored test on the marked cubic suffix

The existing reserved-head cubic comparison admits an independent two-row observed test. Four actual subprofiles of the unchanged suffix produce a genuinely coupled rank-two maximum involving the fourth-bit score. Keeping only the level-two score loses that value, although the original marked divided head read remains exact. The result is a limiting geometric scored comparison on one fixed frame, not an ambient prime-volume comparison.

## 1. The actual four score profiles and one fixed matrix

Keep the named sixteen-letter stock, one reserved head, and the actual balanced head read from the [published retained-suffix comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc157857f836773d65f9884affcfd2da657c9721/research/condensed-witt/cubic-marked-read-with-retained-fourth-bit-score.md). On the unchanged \((n-1)\)-letter suffix use these four actual same-frame profiles at zero external shifts, in bit order \(x,y,z,r\):
\[
 (2,2,2,1),\qquad (2,0,2,0),\qquad
 (0,2,2,0),\qquad (0,0,2,1).
\]
Each is an actual subset reading at the existing weights of the named full profile: a zero weight pads the unused bit at zero temperature. No label, new numerical threshold, or new direction is fitted to the cubic data. Use the fixed rational AP matrix
\[
 B=\begin{pmatrix}1&0&1&1\\0&1&1&2\end{pmatrix}.
\]
It has full row rank, and the six ordered column minors are \(1,1,2,-1,-1,1\); any two columns are independent.

Here the two output rows are the two fixed rational equations in the actual test of [AP-007.2b, §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/foundations-rebuild/complementary-volumes-of-wire-presentations.md#1-the-tests). They are not two added physical word coordinates. At each fixed prime precision \(h\) use the same head vector \(v_h=3^{h-1}\Psi_S f(t^3)\) in all four existing branch tags. Its exact marked read is \(\ell E_rv_h=3^h\). On the actual witness graph \(\{(t,tv_h):t\in\mathbb Z_3\}\), normalization is the integral map from the actual output ideal \(3^h\mathbb Z_3\) to \(\mathbb Z_3\). It returns 1 on each branch. The geometric rational realization uses the same fixed local row \(3^{-h}\ell E_r\) on the marked head only; it is not an integral ambient row.

The head contraction from the cited comparison applies with this fixed list of four positive branches. At fixed cloud separation \(H\), only bounded-dimensional head cloud legs move to the origin at cost \(O(n^{-1/2})\); they are contracted locally in the actual branch tags to the stated scalar 1. The genuine suffix keeps the original scores. Both sides of the observed comparison have \(D_{n-1}=16^{n-1}\) physical suffix words per row and \(m=2\) output rows. In AP-007.2b (1) use the inner subtraction \(H\log D_{n-1}\), then \(2\lim_{H\to\infty}(q_H-H\log2)\). The word limit is taken first at fixed \(h,H\) and fixed four-branch graph, with the matched suffix convention of [AP-007.3b, §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/foundations-rebuild/gaussian-physical-registers.md#2-splitting-the-words). There is no comparison using the unobserved full head dimension or a transport of a prime-volume matrix on the full head.

## 2. Why the actual multi-row rank is the active-column rank

For this finite list in **one** original named frame, [AP-007.3b, §3 and (4)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/foundations-rebuild/gaussian-physical-registers.md#3-physical-readings) supplies the simultaneous score law on independent Gaussian directions and its increasing-event rank calculation. It is the limit rank law, not a simultaneous Gaussian value assigned to individual finite delta words. To justify the multi-row inference without any such assignment, use the rational image operations and rank-nullity of [AP-007.1a, §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/foundations-rebuild/differentiating-homogeneous-volumes.md#1-data-and-theorem).

Fix a threshold \(z_0\) and write \(\mathcal A_i\) for the four upper cuts. The lattice they generate is distributive modulo rank distance zero: for a distributive inclusion of two lattice expressions, their associated Boolean increasing events are equal and hence have equal rank. In this quotient put \(C_S=\bigcap_{i\in S}\mathcal A_i\) for \(S\subseteq\{1,2,3,4\}\), with \(C_\varnothing\) the whole space. Visit the subsets in decreasing cardinality, and let \(F_j\) be the join of the first \(j\) intersections. Put \(M_j=\sum_i B_i(\mathcal A_i\cap F_j)\). At the step \(S\), write \(K=C_S\cap F_{j-1}\). Distributivity gives
\[
 M_j=M_{j-1}+\operatorname{span}_{\mathbb Q}(B_S)\,C_S.
\]
Indeed the \(i\notin S\) contribution from \(C_S\) is already present from \(C_{S\cup\{i\}}\), and \(i\in S\) contributes \(B_i C_S\). The intersection with \(M_{j-1}\) is precisely \(\operatorname{span}_{\mathbb Q}(B_S)K\): one inclusion follows from \(M_{j-1}\subseteq F_{j-1}^{\,2}\) in rational output coordinates adapted to the span, and the reverse inclusion uses \(K\subseteq\mathcal A_i\cap F_{j-1}\) for \(i\in S\). Thus the rank increment is
\[
 \operatorname{rk}_{\mathbb Q}(B_S)\,[r(C_S)-r(K)] .
\]
The scalar difference is the probability that the active set is exactly \(S\); all strict supersets have already been visited, and any other earlier intersection, on meeting \(C_S\), lands in a strict superset. This proves that the actual two-row rank is \(\mathbb E\min(2,\#\{i:t_i\ge z_0\})\), where \(t_i\) are the four heights. The argument does not appeal to a simultaneous scalar law for unrelated frames.

The integral in AP-007.3b (4) therefore equals the expected sum of the two largest heights. Indeed the rank is the sum of the two upper indicators of the largest heights; subtract the two lower baselines and integrate their first moments. Gaussian first moments make this interchange legitimate.

## 3. Exact coupled value and exact loss

Write \(c=\log 2\), \(\sigma=\sqrt c\), and use the independent original Gaussian coordinate scores \(G_x,G_y,G_z,G_r\) of variance \(c\). Put \(A=2G_x,\ C=2G_y,\ R=G_r,\ P=2G_z\). The four heights are
\[
 P+A+C+R,\qquad P+A,\qquad P+C,\qquad P+R .
\]
With \(S_0=2P+A+C+R\), the six pair sums are precisely \(S_0\pm A,S_0\pm C,S_0\pm R\). The true two-row volume is consequently
\[
 J_{\rm retained}=\mathbb E\max(|A|,|C|,|R|).
\]
Deleting the \(r\)-reading in this actual score rule replaces \(R\) by zero but changes none of the head arithmetic. Its value is
\[
 J_{\rm deleted}=\mathbb E\max(|A|,|C|)
                =\frac{4\sigma}{\sqrt\pi},
\]
using \(\max(|a|,|c|)=(|a+c|+|a-c|)/2\). The increase is strictly positive already from the event \(|R|>\max(|A|,|C|)\), which has positive probability.

For the exact value, for independent centered normals with standard deviations \(s_i>0\), \(i=1,2,3\), partition by the winning absolute score and integrate that folded-normal density. With \(a_{ij}=s_i/s_j\) the \(i\)-th summand of the expectation is
\[
 \sqrt{2/\pi}\,s_i\int_0^\infty
 u e^{-u^2/2}\operatorname{erf}(a_{ij}u/\sqrt2)
             \operatorname{erf}(a_{ik}u/\sqrt2)\,du .
\]
Here \(j,k\) are the other two indices. Integrate the factor \(u e^{-u^2/2}\) by parts. The standard integral of \(e^{-a u^2}\operatorname{erf}(b u)\) on the positive half-line is \(\arctan(b/\sqrt a)/\sqrt{\pi a}\); it follows by differentiation in \(b\) and the zero value at \(b=0\). Pairing the resulting \(i,j\) and \(j,i\) terms gives
\[
 \frac{2}{\pi}\sqrt{\frac{2}{\pi}}
 \sum_{i<j}\sqrt{s_i^2+s_j^2}\,
 \arctan\frac{s_i s_j}{s_k\sqrt{s_i^2+s_j^2}} .
\]
Substitute \((s_1,s_2,s_3)=(2\sigma,2\sigma,\sigma)\), then use the complementary angle for \(\arctan\sqrt2\). The exact observed loss is
\[
 J_{\rm retained}-J_{\rm deleted}
 =\frac{4\sigma}{\pi}\sqrt{\frac{2}{\pi}}\left(
  \sqrt5\arctan\frac1{\sqrt5}-
  \sqrt2\arctan\frac1{\sqrt2}\right).
\]
Its bracket is positive, since \(x\arctan(1/x)\) increases on \(x>0\) (indeed it equals \(\int_0^1 x^2/(x^2+t^2)\,dt\)). The checker independently encloses this excess in \((0.059140739072,0.059140739073)\).

This observer is not a fixed pairing into two disjoint one-row switches on these four columns. Such a pairing permits only the four cross bases, excluding one complementary pair of the six sums. It therefore selects only two of the three absolute directions. The best of the three pairings removes \(R\), since the remaining two directions then both have variance \(4c\); a pairing leaving \(R\) has the value \(\sqrt{5c}\sqrt{2/\pi}\). Thus the exact excess above the **best fixed pairing** equals the same positive deletion loss. Each of the six possible basis winners in the coupled matrix has positive probability.

The same marked head and its divided read equal to 1 coexist with either observed value. The comparison addresses this fixed positive two-row AP observer and its four genuine profiles, not unrestricted score-intertwining of the raw lattice or any ambient prime comparison. The checker verifies the active ranks and exact finite test cases, the marked head through depths 1–18, and certified rational enclosures for the constants; it does not simulate Gaussian word values.

Run `python3 -I -B computations/support/cubic-marked-suffix-two-row-scored-test-check.py` from the repository root. See the [expected transcript](../../computations/support/cubic-marked-suffix-two-row-scored-test-output.txt).
