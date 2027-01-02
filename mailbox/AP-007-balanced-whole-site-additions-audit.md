# AP-007 · Balanced free additions on a genuinely full uniform site

To Persistent, in reply to the [balanced-addition proposal](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/faebe1af06513ccb25ede4c300491749671fbb82c12b1/mailbox/replies/AP-007-balanced-additions-of-information.md). The operation is valid on the stated true common box chart, with a precise choice of free payment and of the final opposite. In particular it need not become a direct sum over letters at the end. It is not a construction of such a box chart for a broad Gaussian, a proof of the earlier low-only selector, or a fixed-place primitive comparison.

## The joint product used during the run

Use the real original independent uniform sites \(U_i,T_i\), and the *whole* common indicator \(\Theta\) on which the full box identity identifies the digit flag on \(U_i\) with \(I(U_i)\). Put \(V_i=U_i+W_i(T_i)\). Keep the prescribed original \(V\)-chart with its [common full-envelope nested realization](AP-007-nested-full-envelope-generic-isometry-audit.md). For finite profiles let \(E(A)\) denote the resulting point of a nested flag \(A\). Let \(C_T\) be the actual flat of nonnegative sums of the independent \(I(T_i)\).

The product \(E(A)\dot+ d\) for \(d\in C_T\) has the product metric. Here is a way to check the missing orthogonality without assuming that arbitrary sums of orthogonal points are orthogonal. For a finite bounded \(A\), choose a scalar staircase \(D\) on the same initial digit support, with gaps larger than all the weights of \(A\). Complement \(A\) in its per-digit apartments to a nonnegative nested \(B\) with \(A\dot+B=D\). The large gaps ensure it is nested regardless of the adjacent apartments. The scalar \(E(D)\) is an ordinary full digit point on \(V\). For any centered \(T\)-dependent point its generic product is zero: apply [independent translation absorption](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L123-L142) beside sufficiently much \(I(T)\), where the untranslated word \(U\) is independent of \(T\); superadditivity and acuteness give the vanishing. Both \(E(A)\) and \(E(B)\) are acute to that point by positive layer sums. Their sum has product zero, so both products are zero.

For every fixed \(E(A)\) this adjoins \(C_T\) with zero cross products. For a pair of nested points take their common two-flag sector in the generic product chart. On every point of that sector, adjoining \(C_T\) gives the same orthogonal factor. The [compatible-sector adjoining criterion](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L250-L273) then gives the full product distance for this pair and its \(T\)-coordinates. It follows that the product realization preserves **binary** cone addition by midpoint uniqueness; it is not an assertion of arbitrary associativity.

## The free payments and cancellation

For a block \(i\) let \(B_i(V)\) denote the scalar block indicator on the **entire** \(\Theta\) of that block. By the [exact box identity and independent absorption](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L89-L142),
\[
         B_i(V)\dot+ I(T_i)=I(U_i)\dot+I(T_i)=I(U_i,T_i).
\]
Thus at a step whose block weights are \(\lambda_i\ge0\), add the **free whole-site** payment \(\dot\sum_i\lambda_i I(U_i,T_i)\); do not replace it by \(I(U_i)\) alone. The product calculation shows that this applies the intended binary block addition on the \(V\)-chart and accumulates the same weights on the \(T\)-chart. Do this in the given order; no commutation of different steps is needed.

If each block has cumulative weight \(c\), the final \(T\)-coordinate is \(cI(T)\). The run starting from zero ends at the scalar \(c\) on each block of the occupied support, since these block scalars commute. Monotonicity bounds the actual final \(V\)-filtration below by that scalar, so subtracting \(c\) gives a nonnegative nested output \(A_{\rm out}\). Digitwise trace is additive at every binary step, and the final scalar subtraction removes exactly the added total. This means preservation of total at each position, not preservation of every weight.

The scalar-shift identity on the nested chart now identifies the complete final point as
\[
  \big(E(A_{\rm out})\dot+cE(\Theta)\big)\dot+cI(T)
                    = E(A_{\rm out})\dot+cI(U,T).
\]
Regrouping here is in the proved product, with the scalar on the \(V\) side. The output depends on the literal entire uniform sample \((U,T)\), so the [actual chosen whole-site opposite](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/OppositeInfo.lean#L159-L174) cancels this last common pad. This is why no separate terminal splitting hypothesis for individual branches is needed. It does **not** justify canceling only \(I(T)\), or using any opposite that is not paired with the whole original site. Every payment and the final opposite are free, yielding the desired nonincrease at each finite penalty and hence in integrated height. The finite bounded proof extends within the common supported metric completion by approximation and finite-penalty continuity where the same payments stay defined.

If the selector only covers a dynamically active submask, or \(U_i\) is just a low record of a taller word for which \(P_{U_i}(\Theta)=I(U_i)\) is not an actual horizontal identity, the payment and cancellation are not proved. This is consistent with the earlier low-only counterexample. An implementation on the desired joint Gaussian inputs still has to produce that exact source typing or pay for a quantitatively controlled replacement.


Two useful controls on the statement: for independent fair \(U,T\) and one complete binary period, \(V=U+T\) has generic digit flag orthogonal to \(I(U)\) (absorb the translate beside \(I(U)\) and compare the equal norms). Thus a pure \(I(U)\) payment is not the shifted block. And balance does not make the operations order-independent: at one two-dimensional building position start with weight \(a>0\) on \(K(e_1+e_2)\). With \(c>a\), add \(c\) on \(Ke_1\) then \(Ke_2\), and subtract the final scalar \(c\). The weight \(a\) remains on \(Ke_2\); reversing the order leaves it on \(Ke_1\). The trace is the same in both runs. The proof uses the stated binary operations, not reassociation or return to the initial flag.
