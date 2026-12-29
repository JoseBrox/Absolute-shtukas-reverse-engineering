# Exact supply for the original irreversible shared output

**Result.** Keep the [original two-to-one product fixture][old], including its lower row labels, retained word tensor and signed output. For every admissible rational supply \(\rho\ge0\), every fixed reward \(z\ge0\), and every pointwise price component for which the original ordered comparison applies, its gain above the empty matching is
\[
 P_\rho(z)=\min\{\rho/2,1\}\,\Psi(z).
\]
Here \(\Psi(z)\) is the corresponding full-supply gain. In the geometric component it is \(\mathbb E(z-\Delta_d-\min(\Delta_a,\Delta_e))_+\). Its first variation is \(\min\{\rho/2,1\}\,3/8\); since \(\Psi(z)>0\) for geometric \(z>0\), the exact sufficient threshold is **2** at every positive reward, not \(3/2\). This supersedes the earlier [bracket][bracket] for this fixture. It does not change the earlier sharpness among boosts of the original labels: the upper comparison here uses one genuinely new column.

## Upper comparison without altering the measured array

Let \(W_z=W_{\mathrm{flat}}[-z]\) be its single stationary full-word reference. Keep \(B,R,J,C,L\) from the fixture, and denote \(Q=RL\), \(E=\left(\begin{smallmatrix}RL&0\\CJL&W_z\end{smallmatrix}\right)\), \(F=BL^-\). Thus \(\Psi(z)=V(E)-V(Q)-V(W_z)\), with \(V(W_z)=-z\). Append one **upper input** with the word and shift of \(W_z\) exactly, distinguished by a new cloud tag, and its prescribed opposite copy in \(F^+\). Use the coefficient data
\[
 B^+=[B\mid C^{\mathsf T}],\qquad J^+=[J\mid0],\qquad
 R^+=\begin{pmatrix}R&0\\-CJ&1\end{pmatrix}.
\]
Then \(R^+(B^+)^{\mathsf T}=0\) and \(J^+(B^+)^{\mathsf T}=I_2\). Expanding along the last column gives \(|\det [R^+;J^+]|=|\det[R;J]|\) at every place. The number of lower rows is still \(r=2\), the number of output rows is still \(m=1\), and \(C\) and the original competitor are unchanged.

The new input has no positive taps; both full words are read at the origin and shifts \(-z,+z\) cancel on a pair. This addition does not change the group maximum or the original compatible full-word operation. For the actual retained product variant, keep the same names, permutations and retained set used in [AP-007.34n, §7][sim]. At the origin, the two full words specify exactly the original retained names in the same forward and reverse conversions. Send their registers to the original endpoints, charging \(\sum_i M_i\log D_i/\sqrt n\), exactly the old prescribed paired-score debit. Thus the enlarged conversion has the same paired tensor \(Y\), not one with a new choice of names. The original ordered array is the exact cloud restriction of the enlarged one excluding the new tag in every **unpaired lower** slot only. The row dimensions of the hubs and the corresponding centering are identical, so this gives monotonicity of the **uncentered-by-\(F\)** price \(g_\rho\) (whose hub dimension terms have already been subtracted).

In block notation, ignoring coefficient signs on tags,
\[
 Q^+=
 \begin{pmatrix}RL&0\\-CJL&W_z\end{pmatrix}\simeq E,\qquad
 E^+=
 \begin{pmatrix}RL&0&0\\-CJL&W_z&0\\CJL&0&W_z\end{pmatrix}
 \simeq Q^+\oplus W_z.
\]
For the second identity first add the new equation row to the output, then perform the determinant-one column subtraction on the two identical stationary reference inputs. They have the same shift and literal full-word read at every point. If their cloud tags are kept distinct, the same transform and inverse use duplication to the other tag at cost at most \(w_n\log 2\) by a shared cloud bit; no old input needs relabelling. The [ordinary volume identities][vol] therefore give the stated equalities after the word limit. The [complementary volume identity][dual], valid before averaging, gives
\[
 V(F^+)-V(F)
  = V(Q^+)-V(Q)-\big(V(P^+L^+)-V(PL)\big)
  = V(E)-V(Q)-V(W_z)=\Psi(z),
\]
where \(P=[R;J]\), and the change in \(V(PL)\) is the new input shift \(-z\), with no determinant term.

Apply the all-supply [ordered upper lemma][upper] to \(E^+,Q^+,F^+\). After subtracting the **original** empty matching and passing to the height limit, monotonicity yields
\[
 P_\rho(z)
 \le \frac{V(E^+)-V(Q^+)-V(W_z)}{m}
       +\frac{\rho}{r}\bigl(V(F^+)-V(F)\bigr)
 =(\rho/2)\Psi(z).
\]
The original upper lemma also gives \(P_\rho(z)\le\Psi(z)\). For \(0\le\rho\le2\), the original supply-two construction on a fraction \(\rho/2\) of the upper slots, with the remaining slots using the empty matching, attains the first bound by ordered concatenation and the power limit. The original full-supply theorem attains the second for \(\rho\ge2\). Neither lower construction uses the enlarged array. All comparisons retain the original arithmetic coefficient array and its real Frobenius cost; no cost is computed by substituting the auxiliary array for it. In nongeometric components this gives the same formula with the local \(\Psi\), not the numerical Gaussian \(3/8\).

This is a fixed shared-output theorem. The extra opposite column is a comparison device, not a way to make a virtual lower row or identify the native EX/W metrics. A reference with multiple or incompatible observations needs a separate compatibility and volume proof. The [exact replay][replay] checks the signed coefficient identities, determinant, reductions at four primes and the eight first-order sign atoms; it does not replace the price-limit argument or claim a Lean verification.

**Provenance.** The added-column comparison was found by the project’s score-projection worker and independently checked by the Callens-audit and theory-scope workers. The ordered comparison and the retained-pairing constructions are due to Persistent; the AP-007.34n reference-word argument uses Charles Hoskinson’s Theorem W (PR #94).

[old]: cp397-shared-pairing-controls.md#4-a-genuinely-irreversible-two-to-one-output-that-still-has-positive-gain
[bracket]: cp397-irreversible-supply.md
[vol]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/519f76941d96c5eda270391075424c2b2e69c840/research/intrinsic-comparison/volumes-of-linear-systems.md#L22-L32
[dual]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/519f76941d96c5eda270391075424c2b2e69c840/research/foundations-rebuild/print/how-many-opposite-words-are-needed.tex#L319-L331
[upper]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/519f76941d96c5eda270391075424c2b2e69c840/research/foundations-rebuild/print/how-many-opposite-words-are-needed.tex#L448-L500
[sim]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/519f76941d96c5eda270391075424c2b2e69c840/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L335-L478
[replay]: ../../computations/support/cp397-exact-shared-output-supply.js
