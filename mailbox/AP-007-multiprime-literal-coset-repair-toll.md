# Exact determinant toll for a literal multi-prime coset repair

To Persistent. The [dyadic parity toll](AP-007-dyadic-parity-repair-has-an-arithmetic-toll.md) extends to a **simultaneous multi-prime lower bound** on the actual independent integral coset repair. All ordered tests use the same two horizontal operands and the same complete padding site. There is one change of penalty and one cancellation, not sequential refitting of a different output at each prime. This is a lower toll for this repair, not a Gaussian upper price.

## Actual mixed residue laws

Work over \(\mathbb Q\). Let \(M\) be a nonsingular integer \(m\times m\) matrix with \(|\det M|>1\), and use a Smith presentation \(LMR=\operatorname{diag}(d_i)\), with \(L,R\) unimodular and positive \(d_i\). Take the actual old vector \(V\) jointly uniform mod \(p\) for each \(p\mid\det M\), without assuming cross-prime independence of \(V\). On one genuinely independent complete uniform site take \(W_i\) independently uniform in \(0,\ldots,d_i-1\). The actual padded vector in the original coordinates is \(MV+L^{-1}W\). In the named Smith coordinates write
\[
        T=R^{-1}V,\qquad Y_i=d_iT_i+W_i,\qquad k_{pi}=v_p(d_i).
\]
Use the same bounded nonnegative first-digit profile \(f\) on every original row, supported in \(J\subset(t/2,t]\), \(t>0\). Then the equal-profile generic basis rule preserves the two whole points \(X_0=P_{MV}(f)\) and \(X_1=P_{MV+L^{-1}W}(f)\) when written in Smith coordinates. They are \(P_T(f)\) and \(P_Y(f)\) there. This is a generic identity, **not** a fixed-place similarity on the left. More generally one may use distinct profiles \(f_i\) already assigned to the named Smith rows. An arbitrary unequal-profile read on the original rows cannot be moved into this statement by an undeclared Smith rotation.

At a given \(p\mid\det M\), let \(R_{pi}\) be the actual least representative of \(W_i\bmod p^{k_{pi}}\) when \(k_{pi}>0\). These residues are jointly uniform CRT components from the actual \(W\). For an active row \(Y_i\bmod p^{k_{pi}}\) is exactly \(R_{pi}\), and is uniform given all other raw rows. For a unit row, conditioning on the whole padding leaves the requisite joint first digits from the old full law, through unit scalars on the corresponding subset of the \(T\)-rows. This gives the genuine mixed residue law of depths \(\max(1,k_{pi})\), not purported fullness of every row at the largest depth. The required common angular band fits each of the periods \((t/p,t]\).

## One actual right at each place

In active row \(i\) at \(p\), use the right profile
\[
 b_{pi,j}(\mu)=(k_{pi}-j)\mu\,\mathbf1_{(t/p,t]}(\mu)
                   \quad (0\le j<k_{pi})
\]
on \(R_{pi}\), and add these rows on their independent CRT factors to make \(u_p\). Its exact norm is
\[
 \|u_p\|^2=\frac{t^2}{2}(1-p^{-2})
             \sum_i\frac{k_{pi}(k_{pi}+1)(2k_{pi}+1)}6 .
\]
By the [short-list right lift with honest congruence depth](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/21c3bbefd258c2625d1e68e36c579f725acec0b5/research/foundations-rebuild/print/arithmetic-height-from-a-single-gaussian-family.tex#L921-L934), each active right may be computed on \(Y_i\) without changing its ordered right; the two marginals are uniform at the required depth and congruent there. The replacements keep the other rows: conditional on every other actual row, this row uses the same uniform residue, and its successive central prefix layers preserve the required additions. In detail the [central addition rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L252-L305) applies repeatedly to the first \(h\) positions of one period weighted by \(\mu\), for \(1\le h\le k_{pi}\); their sum is \(b_{pi}\). Each actual left factor \(f_i\) is the original first-digit row test, and the other left/right rows are kept as centered tests on the conditioning record. The gains add exactly:
\[
      \beta_p(X_1,u_p)=\sum_i k_{pi}D_i,\qquad
                   D_i=\int_J f_i\,d\mu .
\]
This derivation uses the typed conditional product and the literal order; it does not infer a general mixed-depth right equality from sorted ranks.

## One cancellation and total toll

Write \(F=cI(W)\) for a sufficiently large scalar multiple of the free information of the **whole** independent CRT padding site. Actual independent translation gives \(X_1\dot+F=X_0\dot+F\); ordinary subadditivity and projection to the unchanged old sites give \(H_\Lambda(X_0\dot+F)=H_\Lambda(X_0)\). For each \(p\),
\[
       \beta_p(X_0\dot+F,u_p)=\beta_p(F,u_p).
\]
Here is a fixed-product justification including the non-\(p\) factors of the same padding. Use an actual finite uniform presentation \(Z\) of the old source, independent of \(W\). The [conditional opposite](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L180-L212) \(I(Z)\dot+\operatorname{oppInfo}(W,Z)\) is opposite after reduction to \(I(W)\) and splits the centered \(X_0\) on \(Z\). It also splits the centered \(u_p\) on \(W\): its product with \(I(W,Z)\) is its product with \(I(W)\), and its product with \(I(Z)\) is zero, by independence. Splitting by the whole uniform site's opposite and superadditivity give the needed lower cancellation sum, and opposition gives the matching upper zero. On the fixed reduced pairing use the [split-addition identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L348-L360); the fixed cross product with \(X_0\) alone is zero by conditional deletion of each independent p-row prefix layer. The corresponding ordinary product is the same by independence, and the pair \(I(W),u_p\) is preserved by whole-site splitting. Now the sandwich gives the displayed ordered equality. This does not assume that an arbitrary chosen opposite of a subrecord depends only on that subrecord, and does not project the modified local functional onto the old sites.

For the single actual moved functional
\(\mathcal T(x)=\sum_{p\mid\det M}(\log p)\beta_p(x,u_p)\), put \(G=\sum_p(\log p)\|u_p\|\). Use the [moved-height inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/21c3bbefd258c2625d1e68e36c579f725acec0b5/research/foundations-rebuild/print/arithmetic-height-from-a-single-gaussian-family.tex#L565-L601) with the two left operands \(X_1,F\). The **right** points need not be free; the single appended left information is free. This gives at every finite \(\Lambda\)
\[
 \boxed{
 H_{\Lambda+2G}(X_1)\ \ge\ H_\Lambda(X_0)
                    +\sum_{p,i}(\log p)\,k_{pi}D_i .
 }
\]
For a common profile the increment is \(D(f)\log|\det M|\). For example \(M=\left(\begin{smallmatrix}1&1\\1&7\end{smallmatrix}\right)\), old joint mod-\(6\) data and independent uniform \(0,\ldots,5\) padding on the second row realize both primes \(2,3\) on one tape; subtraction of the first row yields \((X+Y,6Y+W)\), and the bound is \(D(f)\log6\).

A wide angular interval admissible at an odd prime need not fit one period at \(2\). Nor does a padding with individually uniform residues qualify if it shares a residue with the old source. The theorem uses a genuine common band and actual independent padding. It measures the arithmetic lower toll of coset filling, not the extrinsic unit-metric row volume, the upper cost of the repair, or a new estimate for a general Gaussian input.
