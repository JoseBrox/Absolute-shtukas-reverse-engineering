# What a height witness must retain on the unchanged rough-prime actor

Work on the [same widened actor](native-or3-same-actor-rough-prime.md) obtained from the [original split launch](native-or3-split-launch-same-tape.md), with both literal \(3012,2013\) tags, the same \(7^8\) tape, and unchanged actual random variables \(V,E,Z\). Write \(Q=5764817,\ R=7^8,\ p=5764903,\ q=Q^{4608},\ B_*=2^{4608}\). The actual digit points below are those of the widened two-window profiles; their squared norms are \(2\log5\). The source radius sought for the direct charged upper is
\[
  \rho=\frac{4\sqrt{2z}}{8^{24}z^2},\qquad z=4609\log Q+2\log5.
\]

## A tested class of records is insufficient, at any price

Let \(L=R p^{200}Q^3\) and \(M=25L\), an actual box modulus of the original translation array. Indeed \(p^2<2^{45}, R,Q<2^{23},25<2^5\), so \(M<2^{4597}<B_*\). Since \(M\ne R\), this selects an ordinary completed coordinate of that product law, not the held triangular coordinate. Split the least integral coordinates of the Gaussian box \(U_M\) into
\[
 U_M=b+LC,\qquad b\in[0,L-1]^2,\quad C\in[0,24]^2
\]
using coordinate-wise division. The two parts are independent. Freeze the record \(J=(E,\{U_m:m\ne M\},b)\). This keeps the original ordered \(7^8\) tape, the full Gaussian residue \(V\bmod p^{200}\), the boundary residue through \(Q^3\), and the original split labels of \(W\). The Gaussian residue of \(V\) modulo 25 and its full boundary residue modulo \(q\) are not retained.

On that same sample space, \(V=V_J+LC\), with \(V_J\) a function of \(J\). The independent \(LC\) has full norm at either widened window profile: \(L\) is a unit modulo 25, and the maps \((a,b)\mapsto(a+7b,a-7b)\) are jointly invertible modulo 25. Thus [the source inner-product rule](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L146-L156) gives \(\langle\xi,y_i(V)\rangle\le0\) for every cone point \(\xi\) depending on \(J\). In particular
\[
                 d(\xi,y_i(V))^2\ge 2\log5+\|\xi\|^2 .
\]
The best possible radius from this entire record is exactly \(\sqrt{2\log5}\), with equality at zero, even if the height prices offered for the witnesses are arbitrary. It is far too large to certify the requested near-height radius. The obstruction applies to a witness depending on this frozen record, not to an arbitrary witness on the full actor.

The limitation is sharp in its type: adding *both* the actual full boundary residue \(V\bmod q\) and the actual rough residue \(V\bmod p^{200}\) while retaining \(E\) determines the literal \(V\). Subtract \(qW(E)\); both coordinates of the translation sum \(U\) lie in \([0,2q)\), and a pair of residues at the two coprime moduli determines them in that interval. Alternatively the two actual split-sheet outputs of \(V\) modulo 25 and the full boundary residue already give uniqueness by the same argument. Information sufficiency does not give a near-height witness or a cost.

## The record can keep almost the entire boundary depth

The same test can retain boundary depth \(4400\) instead of \(3\), with a negligible relaxation of the obstruction. Use \(L'=R p^{200}Q^{4400}\), \(M'=25L'\). In each coordinate of the **original** \(q\)-box, divide its least representatives into complete length-\(M'\) blocks and the final remainder. On a complete block keep the block number and the residue modulo \(L'\), leaving an independent quotient digit uniform modulo 25. On the final remainder keep the old coordinate in the record and take an independent uniform auxiliary quotient digit. Freeze all these data, \(E\), and all other original boxes. Conditional on the resulting record, both quotient digits are independent uniform mod 25. Its actual residues modulo \(R,p^{200},Q^{4400}\) are retained.

Construct the comparison actor by using the independent quotient digits as translation noise \(L'C\). On complete blocks this is the original actor; on the remainder add that noise to the original frozen coordinate. The two actors agree modulo \(L'\) on every sample. The probability of any remainder is at most \(2M'/q<100/Q^7<2^{-147}\), using \(R<Q\) and \((p/Q)^{200}<2\). The difference has at most \(49^2\) possible values, including zero, so its entropy is at most \(h(\varepsilon)+\varepsilon\log(2400)<2^{-140}\). The digit-point distance is less than \(2^{-68}\) by the same source bound. Exact orthogonality for the auxiliary actor, then the triangle inequality, show that any witness on this more informative record is still at distance at least \(\sqrt{2\log5}-2^{-68}\) from the **original** charged point. The auxiliary actor is only a comparison for this lower bound, not a replacement in the height problem; the error here is not claimed smaller than the target radius.

## An ordinary metric simplification is not a marked replacement

Write \(U=U_q+T\) where \(T\) sums the small boxes \(m\le B_*\), so its two coordinates are nonnegative and at most \(S=B_*(B_*+1)/2\ll q\). The least Gaussian residue \(A_Q=V\bmod q\) is independent of \(T,E\) since \(U_q\) is independent uniform and the completed boxes have their full product law. On the same probability space
\[
     V=A_Q+q(W+C'),\qquad
     C'_j=\mathbf1_{T_j>(A_Q)_j}\quad (j=1,2).
\]
Thus \(V_0=A_Q+qW\) has an independent two-factor description and differs only through two rare carry bits. With \(\delta=S/q\), their entropy is at most \(2h(\delta)\) where \(h\) is binary entropy, so the [digit-point metric bound](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/DigitPoint/Basic.lean#L80-L100) gives
\[
           d\big(y_i(V),y_i(V_0)\big)
                   \le 4\sqrt{2h(\delta)}\ll\rho .
\]
Indeed \(\delta<(4/Q)^{4608}<2^{-92160}\), hence \(h(\delta)<2^{-92160+17}\) and this distance is less than \(2^{-46069}\), whereas \(z<2^{17}\) gives \(\rho>2^{-104}\). This is an ordinary metric comparison, not preservation of raw maps. An ordinary defining witness for the proxy at a slightly reduced radius would transfer by the triangle inequality. No such useful witness or price is obtained here.

In contrast, fixing \(E\) and real boundary residue zero, choices with real \(T=0\) and \(T=1\) differ by one real carry. They give a difference \(q\), already nonzero on the old real tape modulo 7. Consequently no sample representative using only \(A_Q,E\) can preserve the original tape. Adding the real carry bit recovers it; adding both gives the literal old \(V\). Removing those bits is legitimate for the stated metric estimate, not for the marked comparison.

In fact the exact information reconstruction needs only the full boundary residue together with the rough residue **at depth one**, even without supplying \(E\). Subtract \(A_Q\) and divide by \(q\) modulo \(p\); the result is \(W+C'\bmod p\). Each coordinate has the form \(Ra+c\), with \(-12\le a\le12\) and \(c\in\{0,1\}\). Since \(R=p-102\), two such possibilities can coincide modulo \(p\) only if \(-102\Delta a+\Delta c=0\) (its absolute value is at most 2449), hence only if both differences vanish. This recovers \(W,C'\), then \(V\) and the old tape. It does not reconstruct the full boxed record \(Z\).

Two independent source/fixture checks were performed. This result identifies a failed witness class and a safe ordinary metric reduction; it is not the charged height upper, a global prime-sum estimate, or a Witt-chain transfer. No Lean compilation.

## The two exact residues delimit the ordinary witness search

Let \(J_{\mathrm{full}}=(A_Q,V\bmod p)\), with both Gaussian coordinates of both residues. The exact reconstruction above makes each \(y_i(V)\) depend on \(J_{\mathrm{full}}\). Conditional projection onto this record is [nonexpansive](https://github.com/constantterm/gln/blob/2e2c0bfd/GaussianModel/AbcAndZeta/Model/Gaussian/Model/ConditionalProjection.lean#L83-L89) and contracts the [ordinary, uncharged Lipschitz height](https://github.com/constantterm/gln/blob/2e2c0bfd/GaussianModel/AbcAndZeta/Lift/Height/Lipschitz.lean#L193-L203) (zero functional). Thus, for the ordinary metric/height search, projecting a candidate point there increases neither its error from the target nor its ordinary Lipschitz height. This does not assert preservation of the candidate's defining range or its exact bounded representative.

This smaller record cannot replace the translation record \(Z\) in the absorption law. Since it determines \(E\), \(\operatorname{Info}(E,J_{\rm full})=\operatorname{Info}(J_{\rm full})\). Absorption with that record would force \(\zeta(V)\mathbin{\dot+}\operatorname{Info}(J_{\rm full})=\operatorname{Info}(J_{\rm full})\), contrary to \(\operatorname{dist}(x\mathbin{\dot+}f,f)=\|x\|\) and the nonzero full norm. So the ordinary search can be localized, while the actual two information operands of the charged identity still matter.
