# A seventh signed mode lowers the primary word-metric minimum

**METRIC38.** Keep the literal word metric and actual receiver used in RECOVERY37. An additional physically available signed scalar mode reduces the squared Hilbert–Schmidt norm of the six-mode minimizer by **exactly four**. In the fixed seven-mode affine family obtained by adjoining just this mode the new integral minimum is unique and still has held signed pair \((0,0)\), with the original \(W\) coefficient \(-1\). This is a counterexample to the six-mode **graph** minimizing in a larger lawful family, not a counterexample to the held zero surviving this enlargement.

## 1. One new mode on the same stock

Work on the same [primary 891287a stock](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a) and [RECOVERY37 metric and six original modes](word-metric-selection-in-six-signed-scalar-modes.md). The common source and target are \(P=P_3\) and \(X=X_2\); \(D=P\cap X\). All graph norms below are the *same* basis-free positive word Hilbert–Schmidt norm, not the physical signed pairing \(\langle\ ,\ \rangle_\pm\).

Fix the existing positive slot \(8\) scalar copy \(e_{39}^{[8]}\), with native labels \(b=6,t=7\). Its true opposite slot is \(10\). Let
\[
  Y=-e_{39}^{[10]},\qquad
  Y_A=e_{32}^{[4]}+e_{33}^{[4]}+e_{34}^{[4]}+e_{35}^{[4]}.
\]
Use the additional raw change
\[
 H(v)=\alpha(v)Y-\gamma(v)Y_A,\qquad
 \alpha(v)=\sum_{j=32}^{35}v^{[0]}_j,\quad
 \gamma(v)=-v^{[8]}_{39}.
\]
The two covectors are the true pairing duals of \(Y_A\) and \(Y\), respectively. Thus this formula includes both opposite signed raw directions; keeping just its forward half fails the pairing test against \(e_{33}^{[0]},e_{39}^{[8]}\) by the unit \(-1\). The complete raw change has eight nonzero entries, four on each direction.

In the actual joint \(q_1/q_4\) basis this is entry \((35,9)\) in the already active group pair \((1,5)\) of the independent UW32 solve, with coefficient \(+1\). No other chart, stock or pair is appended. The entry is a homogeneous direction of every constraint in that pair. The replay verifies the corresponding raw covectors, strictness \(H(X)=0,\ \operatorname{im}H\subset X\), signed mates, both original companions and every compulsory carry. In particular it leaves the 90 \(U\), 162 \(W\), and 40 \(I\) rows unchanged. This specifies the seventh direction by original signed word tags and actual joint basis, with no test of the held value in its definition.

On \(P\), \(\gamma=0\) and \(\alpha\) is exactly the coordinate at \(x=e_{33}^{[0]}\). The original negative scalar \(Y\) belongs to \(D\cap A_4\): the positive scalar at \((8,39)\) has just labels \(6,7\), and the negative copy has the complementary labels. Thus \(Y\) has labels \(2,3,4\). It has \(r(Y)=0\) for the actual receiver \(r(v)=v^{[0]}_{30}\). The only source cuts \(P\cap A_l\) that contain a vector read nontrivially by \(\alpha\) are \(l=3,4\). Hence the rank-one map \(1+tY\alpha\), and its inverse \(1-tY\alpha\), preserve all fifteen literal source cuts, and the receiver. This is stronger than freezing only the named \(U/W/I\) rows. The target mate stays fixed in \(X\).

## 2. Minimize over the fixed seven-mode affine family

Let \(F_d\) denote the six-mode comparison of RECOVERY37, based on the independently reconstructed UW32 alternate \(F_0\). Define the whole new family once and for all by
\[
                  F_{d,t}=F_d+tH|_P,\qquad(d,t)\in R^6\times R
\]
for \(R=\mathbf Z\) or \(\mathbf R\). An integral map in this affine family necessarily has integral parameters: the changed scalar outputs on \(x\) read the six \(-d_j\) at their separate old coordinates and \(-t\) at the distinct coordinate \((10,39)\). The definition does not use a repaired original second head or an original held target. Because every raw head in the family fixes \(X\) pointwise, \(F_dY=Y\), and therefore
\[
                   F_{d,t}=F_d\circ(1+tY\alpha).
\]
The order here matters: the proof uses \(F_dY=Y\), not commutativity of the shears on both determinant branches. Since \(\alpha(Y)=0\), this new shear has determinant one for every \(t\), and changes neither the receiver criterion nor the determinant branches in \(d\). In the RECOVERY37 notation the constraints still read \(\rho\cdot d=0\) and \(\sigma\cdot d=0\) or \(-2\). The new parameter does not change either component of the held pair \((-d_3,d_3)\).

In the positive word metric, \(H|_P\) sends the single scalar unit \(x\) to \(Y\), and has squared Hilbert–Schmidt norm 1. The other six changes on \(x\) are supported only in their old opposite scalar coordinates \(41,43\); they are orthogonal to \(Y\). On the independent \(F_0\), the actual \((10,39)\) scalar coefficient of \(F_0 x\) is \(2\), so \(\langle F_0x,Y\rangle_{\rm word}=-2\). Consequently the exact energy **difference** is
\[
 \Vert F_{d,t}\Vert_{\rm HS}^2-\Vert F_0\Vert_{\rm HS}^2
       = 6(\Vert d-(1,0,0,0,0,1)\Vert_2^2-2) + (t-2)^2-4.
\]
By the exact two-branch integral minimum of RECOVERY37, the first term is minimized under the named receiver uniquely at \(d=0\). The second is minimized uniquely at \(t=2\). In particular this gives an actual smaller determinant-one comparison, still attaining the held zero, not just an unconstrained metric improvement. The additional comparison read goes from \(2\) to \(0\) at \((10,39)\) on \(x\), while the natural head stays fixed; the whole change is invisible modulo \(2\) but not modulo \(4\). Over the reals the decoded optimal \(d\) is unchanged from the nonzero-held optimum of RECOVERY37; the new optimum still takes \(t=2\).

It follows that the old graph \(F_0\) is not a minimizer among the larger lawful set. The seven-mode result does **not** locate a global optimum or its held value if other directions are admitted; nor does it derive the metric rule from AP-007.

## Replay

Run the checker with the pinned [UW32 script](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a76bca00bf1fc7513f5e8ee7e490006047140d8/research/foundations-rebuild/rebuild-joint-uw32.js) followed by its five original pins. It recomputes the signed comparison independently of the original repaired second head, checks 912 raw basis-row covectors, 1,824 first/fourth companion tests, 831,744 mate pairs, 1,455,552 carry pairs, all 15 source cuts and the 292 named maps.

```sh
node primary-metric-family-robustness38.js \
  rebuild-joint-uw32.js \
  sixteen-letter-compatible-outgoing-comparison.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-small-integral-isomorphism.json \
  sixteen-letter-fixed-W-scalar-obstruction.js
```
