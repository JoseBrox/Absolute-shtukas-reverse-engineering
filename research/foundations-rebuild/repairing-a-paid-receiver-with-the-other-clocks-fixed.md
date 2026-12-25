# Repairing the paid receiver without changing the other ordinary clocks

On the same fixed W target and literal-section metric, preserving the paid raw lattice while keeping the receiver's actual map at finitely many prime-to-three clocks has a sharp Hilbert–Schmidt nearest correction in the stipulated integral counting bases. Its discrepancy graph has a rank-sensitive volume lower bound. If a first-3 direction is present, agreeing at every depth of even one other prime is impossible for such a repair. This is the companion to the [literal section and receiver denominator comparison](literal-section-metric-and-receiver-denominators.md), not another choice of W score admission.

## 1. Scope and fixed hypotheses

Use AP27CM §§1–5, on four genuine compensated W readings with a positive earlier paid bar and a true positive late bar. In the fixed finite realization write \(R,T\) for the primitive ordinary product lattices on the two bars, including the same primitive spectator product. The common raw target is \(3R\oplus T\), and the ordinary source witness is \((-k,k,v)\) on the three named complete words for \(3k+v\). This same witness reduces at every ordinary prime and depth, and CM's direct fresh calculation identifies its image there. These arithmetic facts are imported.

Work with the actual earlier receiver projector \(E\) and terminal projector \(F\) restricted to \(R\oplus T\). One has \(E(r,t)=(r+Lt,0)\), \(F(r,t)=(0,t)\), where \(L:T\to R\) is the integral earlier receiving projection of the true late band. When relating a first-3 rank to an Archimedean norm, require the same finite marked ordinary realization, with its specified primitive counting bases on \(R,T\) and with \(L\) at 3 the reduction of this same integral matrix. The independently obtained generic and first-3 inequalities of AP27AV §2 are not an identification of unrelated representatives. No arithmetic or real lower bound below needs to compare singular values entry by entry.

## 2. The metric is a pullback, not a recalibration

Pull the one fixed CM external source norm back by the actual ordinary section and extend it uniquely to the real span. In primitive target coordinates this form is exactly \(\operatorname{diag}((2/9)G_R,G_T)\). The scalar comes from the two literal unit-weight earlier words carrying \(\pm r/3\), and one literal late word carrying \(t\). The diagonal blocks \(G_R,G_T\) are the same original wordwise counting Grams; the primitive integral bar bases used for the formula below are orthonormal in those stipulated counting forms. No physical target inner product is selected to improve either \(E\) or \(F\). In raw paid coordinates \(k\) the earlier block is \(2G_R\); using \(2G_R\) on primitive \(r\) is wrong. The construction is an induced metric on this fixed mixed target, not a proof of a canonical W metric, nor the paid quotient minimizer.

## 3. All integral repairs with pinned away-from-three comparisons

Fix any finite set of ordinary congruence clocks at primes \(p\ne3\). If a prime is listed at multiple depths, keep only the largest. Let \(M\) be the product of the resulting prime powers (\(M=1\) if there are none). Seek integral earlier receiver maps that are the identity on the earlier \(R\), have image there, preserve the actual raw lattice, and whose action agrees with literal \(E\) on the same input/output coordinates at each clock. This is a question about maps, not just sizes of projected images. The mod-\(M\) agreement on ordinary raw inputs is equivalent to agreement on \(T\) because both maps are the identity on \(R\).

Every such earlier map is \((r,t)\mapsto(r+3Bt,0)\) for \(B\in\operatorname{Hom}_{\mathbb Z}(T,R)\). Necessity follows by testing raw vectors \((0,t)\); sufficiency is immediate. Their deviation from \(E\) on late inputs has matrix \(D=L-3B\). Agreement at the other clocks says precisely \(D=MC\) with \(C\equiv M^{-1}L\pmod3\). Conversely every such \(C\) produces an allowed integral \(B=(L-MC)/3\), so there is no hidden feasibility assumption and no substitution of a fresh modular witness. The unique Hilbert–Schmidt nearest correction in the fixed literal section pullback is given entrywise by \(C_{ij}\in\{-1,0,1\}\) representing that residue. Precisely,
\[
 \min\|E-E_{\mathrm{repaired}}\|_{\mathrm{HS}}^2
  =\frac{2M^2}{9}\#\{(i,j):L_{ij}\not\equiv0\pmod3\}.                \tag{1}
\]
Indeed the discrepancy kills \(R\) and maps from the fixed late factor into \(R\) with its earlier metric multiplier \(2/9\). In the stipulated counting bases the entries contribute independently; the centered representative is the unique least absolute representative. This formula depends on the stipulated metric and its counting coordinates; it is not an invariant of arbitrary changes of unimodular basis with those weights reset. Signed permutations of the counting bases do not affect it.

Put \(q=\operatorname{rank}_{\mathbb F_3}(L\bmod3)\) in this joint model. For every allowable correction the graph-volume factor of the discrepancy, measured on the graph of \(t\mapsto(Dt,t)\) against the original late volume in that same fixed pullback, satisfies
\[
  \det(I+(2/9)D^*D)^{1/2}\ \ge\ (1+2M^2/9)^{q/2}.                 \tag{2}
\]
In these orthonormal bases \(C\) has a \(q\times q\) minor invertible mod 3. For each \(k\le q\) and each choice of \(k\) rows in that square there is a \(k\times k\) minor on those rows nonzero mod 3 (row independence). These yield at least \(\binom qk\) distinct integer minors with square at least one. Cauchy–Binet and the principal-minor expansion therefore give
\[
   \det(I+cC^*C)\ \ge\ \sum_{k\le q}\binom qk c^k=(1+c)^q
       \qquad(c\ge0).
\]
Take \(c=2M^2/9\). Equality is possible for the algebraic fixture \(C=I_q\oplus0\), not asserted for the original W maps. This is a graph-of-discrepancy volume, not the full global least source determinant nor an automatic prime cost. It follows that if \(q>0\), no integral raw-preserving alternative can agree with the literal earlier receiver to all depths at even one prime \(p\ne3\): an integer matrix divisible by every \(p^h\) is zero, contradicting \(L\not\equiv0\pmod3\). Thus there is a distinction between all-prime agreement on scalar images and retaining the actual map at all clocks.

For comparison, if one uses the true CM global least-lift form instead of the literal section form, in primitive coordinates the earlier block is \(G_\Theta/9\), with \(G_\Theta\succeq\gamma_NG_R\) by CM and the same orthogonal late block. Monotonicity then gives squared Hilbert–Schmidt lower bound \(\gamma_N M^2\operatorname{nnz}(L\bmod3)/9\) and graph volume at least \((1+\gamma_NM^2/9)^{q/2}\). No nearest-entry identity or exact paid optimum in that generally nondiagonal form follows. The permitted corrections use fixed earlier-range retractions and exact agreement of the alternative on the same marked inputs away from three. Enlarging the target, changing the range, allowing nonlinear corrections or merely comparing unnamed volumes is not covered.

## 4. Sources and exact replay

AP27CM, *Least-real compatibility of a paid and a late original terminal bar*, §§1–5, and AP27BW, *Least real cost with all original coefficient rows retained*, §3, are staged prerequisites; the latter supplies the primitive product-bar counting convention, not a common active metric. The [original W names and score profiles](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles) and [AP27AV §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/raw-crossing-ranks-on-separated-original-score-bands.md#2-at-any-fixed-positive-gap-the-local-rank-is-at-least-quadratic-in-the-widths) are cited at fixed public editions. AV establishes raw first-3 and generic crossing independently and does not specify a real norm.

The exact replay is in `computations/literal-section-metric-and-receiver-denominators`: run `python3 verify-away-clocks.py` and compare with `output-away-clocks.txt`. It tests residue signs, CRT to several away-from-three clocks, uniqueness of the nearest entries and a direct fraction-determinant/Cauchy–Binet equality for 412 finite inputs and deliberate non-minimizing representatives. It proves no original W admission or rank by computation.
