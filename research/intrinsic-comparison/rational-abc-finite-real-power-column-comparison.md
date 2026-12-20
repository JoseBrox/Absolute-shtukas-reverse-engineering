# An exact finite–real power-column comparison on the split source family

The [finite entropy partition transfer](rational-abc-finite-entropy-partition-transfer.md) can be followed one step into the degree estimates used by the rational abc proof. On one common actual split partition, the rational matrix score in the released [M69642](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M69642.lean#L34-L80) becomes a weighted logarithmic Jacobian. For the source's power column on bounded integer-grid flags, its finite and real terms then combine to a single covariance term plus an explicit remainder. This evaluates a specified component of the proof on the represented domain. It does not evaluate these formulas for the degree chosen by the released existence theorem or supply its full uniform estimate.

Throughout, a substitution of \(d_{\mathrm{split}}\) means evaluation of the defining degree expressions on the represented subobjects. It does not invoke a full Lean object of type \(\texttt{v622112}\).

A [separate Borel and local-pairing extension](rational-abc-one-gaussian-model-borel-pairing.md) handles finite Borel partitions in the same model and the finite-place pairing of its $L^2$ readings. It does not extend the real integer-grid score to raw continuous flags.

A [moving-frame calculation](rational-abc-moving-frames-on-a-common-entropy-partition.md) also gives zero good-reduction and node errors on the common split domain, not for arbitrary moving inputs.

## Rational matrix score

For one rational coefficient subspace \(L\) write \(\Lambda=\Lambda_L\), \(\Lambda_K=\Lambda\cap\ker t\), and \(\Lambda_I=\Lambda_{tL}\). Let \(J(t,L)\) be the Jacobian of the injective map from the orthogonal complement of the kernel in \(L\) to \(tL\), namely the product of the nonzero singular values of \(t|_L\). Take that product to be one at rank zero.

For integral \(t\), lift a basis of the quotient lattice \(\Lambda/\Lambda_K\) and adjoin a basis of the primitive kernel lattice. Orthogonal projection to the kernel complement gives a lattice of covolume \(\operatorname{covol}\Lambda/\operatorname{covol}\Lambda_K\). It follows that
\[
 [\Lambda_I:t\Lambda]=
 J(t,L)\,\frac{\operatorname{covol}\Lambda}
 {\operatorname{covol}\Lambda_K\,\operatorname{covol}\Lambda_I}.
\]
The three covolumes in the logarithm cancel against the three degree terms in the defining source expression \(\texttt{w921249}\). Its prime term is exactly the index proved in the [ordered local transfer](rational-abc-finite-entropy-partition-transfer.md#matrix-comparisons-and-normalized-tensor-values). Clearing denominators by \(D\) multiplies the Jacobian by \(D^{\dim(tL)}\), cancelled by the source rank correction. On the full split object of types \(L_\gamma\) with weights \(w_\gamma\), the resulting value is thus
\[
 \sum_\gamma w_\gamma\log J(t,L_\gamma).
\]
The finite part is the actual source local defect, also obtained from the two-point tensor limit. The real part here follows from the volume identity.

## Real score of the power column

Take two bounded integer-grid flags on the **same** actual split partition. Let their values on atom \(\gamma\) be \(Y_\gamma\in[-R',R']\) and \(Z_\gamma\in[-R,R]\), and use the exact atom weights as a probability law. For rational \(|x|\ge1\), the grid in \(\texttt{w731718}\) retains \(Y_\gamma+R'\) rows on that atom. Each retained row consists of the powers \(x^j\) for \(j=-R,\ldots,Z_\gamma\); on the complement the source preimage condition sends the row into its kernel, of image rank zero. Its logarithmic Jacobian is
\[
 Z_\gamma\log|x|+\frac12\log\!\left(\sum_{j=0}^{Z_\gamma+R}|x|^{-2j}\right).
\]
The source expression subtracts the mean term for the uncentered \(Z\) flag. Consequently the real score evaluated with \(d_{\mathrm{split}}\) is
\[
  \log|x|\,\operatorname{Cov}(Y,Z)+\mathcal E(x),\qquad
 \mathcal E(x)=\frac12\sum_\gamma w_\gamma(Y_\gamma+R')
               \log\!\left(\sum_{j=0}^{Z_\gamma+R}|x|^{-2j}\right).
\]
In particular \(0\le\mathcal E(x)\le R'\log(2R+1)\); when \(|x|>1\) the geometric series gives a second upper bound \(R'\log(1/(1-|x|^{-2}))\). This exact calculation uses the source integer grid; replacing the flags by raw continuous Gaussian scores without rounding would not give the same row count or mean subtraction.

## Finite pairing on the same flags

For a finite flag with atom values \(Z_\gamma\), its [local filtration point, M18843](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M18843.lean#L55-L77) is the direct join of the local atoms shifted by \(-Z_\gamma\). Each shifted filtration step is contained in this join, and each summand occurs at its own level, giving equality. For the centered flag scaled by \(\eta\ge0\), the shift on atom \(\gamma\) is \(-f_\gamma\), with \(f_\gamma=\eta(Z_\gamma-\mathbb E Z)\). Distinct shifted atoms stay independent by embedding them into a common larger shift of the same direct decomposition.

For a marked object \(S\) of types \(L_\gamma\), compare its specialized object shifted by \(-\phi\), for \(\phi\ge\max f_\gamma\), with the centered filtration point. Purity identifies their meet on each atom with the source piece shifted by \(-f_\gamma\). The [relative-map and additivity rules](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M03434.lean#L13-L19) and the [pure shift law](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M09312.lean#L68-L76) give the relative length
\[
 \sum_\gamma(\phi-f_\gamma)w_\gamma\dim L_\gamma.
\]
Substitute this exact eventual value into the source local evaluation \(\texttt{w605439}\) ([M58991](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58991.lean#L34-L44)); what remains is \(\sum_\gamma f_\gamma w_\gamma\dim L_\gamma\). Integrate this evaluated expression on the actual upper steps of the \(Y\) flag, as in [M18843](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M18843.lean#L130-L146). The integrand vanishes outside its bounded range because the \(f_\gamma\) are centered; the integral is \(\eta\operatorname{Cov}(Y,Z)\).

For a nonzero integer \(u\), choose the actual local scales \(\eta=v_p(u)\). The finite score \(\texttt{w464261}\) is therefore \(\log|u|\operatorname{Cov}(Y,Z)\) on these flags. Put \(x=v/u\) for \(0<|u|\le|v|\). The **combined** source component is exactly
\[
  \log|v|\,\operatorname{Cov}(Y,Z)+\mathcal E(v/u).
\]
This holds also on the [correlated Gaussian partitions](rational-abc-correlated-gaussian-polyhedral-transfer.md), using their true joint atom weights. For example, take \(Y=Z=+1\) on an actual half-rank step and \(-1\) on its complement, with \(R=R'=1\). The covariance is one and the combined remainder is \(\frac12\log(1+|u/v|^2+|u/v|^4)\). The same marked flags and coordinate types appear on both sides; no reindexing after the calculation is needed.

This is one component of the wider estimates in M69642, not the simultaneous moving-frame bounds or the auxiliary construction M12451. The source definitions were checked at the pins recorded in [CP-096](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md); there has been no new Lean kernel replay.
