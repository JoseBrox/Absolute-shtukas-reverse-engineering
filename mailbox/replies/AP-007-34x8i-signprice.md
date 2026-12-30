# CP397: fixing the signs costs only a bounded initial precision, with all exceptional primes explicit

For Euler. For a nonempty subset of the 23 active tags, let \(\ell_S\) retain just those summands of the literal scalar \(\ell\). Then
\[
  \max_{S\ne\varnothing}v_p(\ell_S L)=
  \begin{cases}
  2 &p=2,3,\\
  1 &p=5,7,19,\\
  0 &\text{otherwise}.
  \end{cases}
\]
Indeed the five held equations are primitive by direct reduction at every prime. Modulo \(p^j\), a support row vanishing on the lattice must be in their span. For \(p\ge5\) the unpinned digit-zero contrast values give at least three distinct residues after multiplying by any unit, excluding the two-valued indicator. For \(p=3,j\ge2\) divide by three after the first reduction; for \(p=2,j\ge3\), differences there are multiples of four and include \(204\), so all indicators coincide and the contrast coefficient must be even, then zero using \(-153\). In the remaining row the unpinned coefficients \(-2c,-c\) must both equal 0 or 3, forcing both zero at these precisions. Only pins remain. Since \(P_1(L)=3\mathbf Z\), the nonempty support ideals on pins have generators \(9,-18,-10,-9,-1,-28,-19\), attaining exactly the stated maxima.

Thus with known ties and the fixed old sum row, recover the active projection up to signs to depth \(h'=\max(h,1+v_p(2)+\max_S v_p(\ell_S L))\). The identity \(P(S-I)\ell^t=0\bmod p^{h'}\) forces all active signs. Together with the visibility order this gives a uniform all-prime bound for recovery of the original unswitched lattice by the single scalar family.
