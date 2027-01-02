# Two exact j38 tests on the original two-digit observer

**AP-007, 2 January 2027.** Independently checked on the actual finite sample of independent \(E,F\), each uniform on \(0,\ldots,24\). These are restrictions on particular marked variation constructions, not on all first-variation applications or on unrestricted height.

Write \(A=I(E)\), \(D_0=I(F)\), \(B=I(E,F)\), \(L=\log5\), and \(P=\zeta_{w_2}(E+25F)\). The original absorptions are \(P\dotplus A=P\dotplus D_0=B\); \(P\) is orthogonal to \(A,D_0\). Use only the original old observer \(T=(E,F)\).

## The old low mark cannot be made adequate by changing its free complement

Suppose the moved mark is \(x=rA\), \(r>0\). Any centered free complement \(x^*\) on the same observer satisfying the [j38 complement identity and tests](../research/foundations-rebuild/print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.tex#L277-L287) has
\[
  x\dotplus x^*=\lambda B,\qquad
  \langle x,y\rangle+\langle x^*,y\rangle=\lambda\langle B,y\rangle
\]
for each allowed centered direction \(y\). Choose a whole uniform-record opposite \(B^-\), and put \(o=(x^*\dotplus\lambda B^-)/r\). The whole-record splitting rule applies to the actual old flags. Pairing \(x\dotplus x^*=\lambda B\) with \(B^-\) gives equality of the products needed for exact regrouping \(x\dotplus(x^*\dotplus\lambda B^-)=0\). Thus \(o\) is a free opposite of \(A\). Superadditivity of the product with \(y\) gives \(\langle o,y\rangle\ge-\langle A,y\rangle\), by the complement equation and whole-record opposition. The opposite upper bound gives equality. Every admissible direction splits this pair; their positive cone sums do too. This argument does not assert that \(B^-\) itself is a flag measurable with respect to the old record.

Consequently any such target \(Y\) is fixed by the contraction \(T_o(Y)=(Y\dotplus A)\dotplus o\). On the actual desired target \(T_o(P)=B\dotplus o\), which is free. For any fixed eligible \(\Lambda_0>0\) at which the [original scalar has positive \(H_{\Lambda_0}\)](../research/foundations-rebuild/print/one-integer-interval-tests-the-height-of-the-cut.tex#L1056-L1084), it follows that
\[
 d(P,Y)\ \ge\ \tfrac12 d(P,\{\text{free points}\})\
       \ge\ \frac{H_{\Lambda_0}(P)}{2\Lambda_0}>0 .
\]
This stays positive even if the free complement, \(r,\lambda\) and set of directions depend on the requested penalty. It excludes repairing the \(x=rI(E)\) construction by changing only its free complement on the same centered record.

For the literal product complement \(x^*=rD_0\) this lower bound sharpens. Put
\[
 J(Y)=\langle B,Y\rangle-\langle A,Y\rangle-\langle D_0,Y\rangle\ge0 .
\]
Use the old-product opposite \(A^-=D_0\dotplus B^-\). The opposition defect \(-\langle A,Y\rangle-\langle A^-,Y\rangle\) is at most \(J(Y)\), by superadditivity and whole-record splitting. The [cone distance inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/CatZero/Associativity.lean#L39-L42), with opposition giving \(\langle A^-,Y\dotplus A\rangle\le-\langle A,Y\rangle-\|A\|^2\), gives \(d(Y,T_A Y)^2\le2J(Y)\). Here \(T_A=(\,\cdot\,\dotplus A)\dotplus A^-\). Since \(T_A(P)=D_0\) and \(d(P,D_0)=2\sqrt L\),
\[
 d(P,Y)\ge\sqrt L-\sqrt{J(Y)/2}.
\]
In particular at exact splitting the distance is at least \(\sqrt L\), attained at \(B/2\). Approximate splitting cannot approach \(P\) with defect tending to zero.

## An exact variation deficit even when the complement test is automatic

There is a different failure on the same literal harmonic marks. Put \(x=rB\) at \(0\) (the actual record of \(S=E+25F\)); put \(rB\) at \(\infty\), \(rA\) at \(+1\), and \(rD_0\) at \(-1\). These are all centered free flags. The complement \(x^*=0\) with whole axis \(rB\) satisfies the complement equation for every centered direction on the record. The original fibre is \(3rB\), by the independent \(E,F\) groups and the [exact axis-shift identity](../research/foundations-rebuild/print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.tex#L1415-L1474).

Write \(m(w)=\langle B,w\rangle\), \(s=\operatorname{Ent}(T)=4L\), \(Q(w)=\|w\|^2-m(w)^2/s\). After removing each mark's information coordinate, the original fibre is zero. In a variation by \(t y\) at the old mark, the corresponding centered fibre has norm at most \(t\sqrt{Q(y)}\) by contraction. Restoring the axis makes the uncentered half-energy increase at most
\[
    3rt\,m(y)+\tfrac12t^2\|y\|^2 .
\]
Therefore each admissible lower variation used by j38 has \(m_j\le3r\,m(y_j)\), and the ratio after subtracting the quadratic term tends to \(3r\,m(y_j)\) as \(t\downarrow0\). For any finite tested positive decomposition of the **same target** \(P\), additivity of \(m\) on this observer gives the projected deficit at least \(Q(P)=L\), since \(\|P\|^2=2L\) and \(m(P)=2L\). The bound is approached already by the single direction \(P\) as the step tends to zero. At \(r=1/2\) the extra harmonic square vanishes, and the exact quadratic bill is \(3L/2\) instead of the common-trial bill \(2L\). The rebate is genuine, but the error at the requested penalty still contains at least \(\Lambda\sqrt L\) in this construction. Refining tests at this fixed baseline cannot give the polynomial attainment necessary for an upper bound.

Neither example assumes additivity of height across paid inputs. They distinguish an incompatible complement from a compatible complement with inadequate variation. Changing the moving mark or the actual baseline, or constructing another observer with an exact mark-preserving comparison, is outside these two necessary tests.
