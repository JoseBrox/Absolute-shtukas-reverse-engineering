# One pointed cap for the mixed endpoint pairing

**Scope.** On the original 181-reader pencil, one permitted finite local comparison reads the missing mixed pairing of the two rank-16 endpoints. The comparison retains their literal tagged word coordinates. It makes the endpoint inner product recoverable from a scalar prime measurement without supplying the norm of their sum, or a numerical coefficient Gram. It does not derive the pointed words, alter the arithmetic pencil, or recover the full 18-dimensional metric. The scalar norm ambiguity being completed is the one in [METRIC45](one-mixed-pairing-missing-from-the-native-pencil45.md).

## 1. Construct the two inputs using the original word equations

Use the original packed old and repaired matrices \(H_0,H_1\) of [AP-007.12b](the-integral-pencil-of-the-181-readers.md), not the shorter retuned repair. Use the same literal 181 stable readers and the original finite word realization. In each OR1 and OR3 copy, the 64 coordinates are the actual two-word basis. In a K packet the 24 actual four-dimensional frames come from the five-vertex graphs; realize a rooted coordinate \(e_v-e_0\) in its own five-vertex block. Keep distinct physical copy and frame tags even when the numerical word addresses agree. This gives
\[
 3\cdot64+6\cdot64+5\cdot24\cdot5=1176
\]
physical word columns. Let \(D\) be the \(181\times1176\) matrix of the actual stable reader rows in these words. The positive metric is the supplied counting form on these pointed words.

There is an exact rational linear rule for sending a reader covector \(x\) to its dual counted word representative \(Jx\):
\[
                    Dz=x,\qquad z=D^t u
\]
for a witness \(u\). This is an equation construction using the actual word rows and their equality transpose, not a given norm for a new exterior vector. Since \(D\) has full row rank, the equation is unique in \(z\) and gives \(J=D^t(DD^t)^{-1}\). In particular \(J^t J=(DD^t)^{-1}\), the original dual reader metric. Clear the denominators of this local map once. The three packet denominators are \(2400,1260,2\), giving the common minimal integer clearing \(L=50400\). Then \(J_L=LJ\) is an integral map on the original pointed words. The replay verifies \(DJ_L=LI\) on the three non-repeated packet types; repeating the copies adds no new coefficient assumption.

In each endpoint select an ordered independent principal set \(I_i\) of size 16, let \(X_i=H_i[I_i,:]\), and set \(q_i=\operatorname{Pf}(H_i[I_i,I_i])\). The selected sets are certified by pivoting modulo 101 and the exact principal Pfaffians are nonzero. Before using a row list, multiply its first row by \(\operatorname{sgn}q_i\) if necessary, obtaining \(X_i'\). Then
\[
          \bigwedge\nolimits_{j=1}^{16}(X_i')_{j,:}
                    =|q_i|p_i,\qquad p_i=\omega_i^{[8]} .
\]
Indeed both sides are in the same exterior line of the actual row space. In the increasing order on \(I_i\), the \(\bigwedge X_i\) coefficient is \(q_i^2\), while that of \(p_i\) is \(q_i\). These orientation divisors are arithmetic data of \(H_i\) and require no real shape.

The two input row tables for the test are just
\[
                    T_i=X_i'J_L^t\in\mathbb Z^{16\times1176}.
\]
Thus all of their coefficients come from the original marked reader equations, the physical word transpose, and the actual endpoint matrices.

## 2. One integral cap and one scalar read

Form the product of the 16 row vectors of \(T_0\) and the 16 row vectors of \(T_1\) as two parallel ordered tuples at the common pointed reader site. On their grouped indices \(\mathbf u=(u_1,\dots,u_{16})\), \(\mathbf v=(v_1,\dots,v_{16})\), apply the single integral table
\[
                 K(\mathbf u,\mathbf v)
                   = \det\!\big[\mathbf 1_{u_j=v_k}\big]_{j,k=1}^{16}.
\]
Equality means equality of the **entire physical word tag**. This determinant is \(0,+1\) or \(-1\): it vanishes unless both tuples have the same set of distinct words, when it is the sign of their matching. It is an ordinary finite local linear map on the grouped legs, permitted by [AP-007.8d §1](construction-of-the-joint-prime-prices.md#1-what-is-constructed), including at 2. This is the ordered exterior version of the [parallel equality cap](reading-a-finite-word-metric-by-parallel-equality.md). It does not identify the two endpoint maps or pair either with an independently recoded word basis. It is a test at a supplied pointed site; the endpoint *parameters* differ, but the counted word coordinates in the two parallel copies are the same.

Let \(C\) be the scalar result. Expanding the fixed equality determinant and summing the repeated word indices gives exactly
\[
 \begin{split}
 C
  &=\sum_{\sigma\in \mathfrak S_{16}}\operatorname{sgn}(\sigma)
                  \prod_{j=1}^{16}\sum_w T_{0;jw}\,T_{1;\sigma(j)w}\\
  &=\det(T_0T_1^t)
   =|q_0q_1|\,L^{32}\,(p_0,p_1)_{(DD^t)^{-1}} .
 \end{split}
\]
The determinant identity is an efficient replay of one finite table evaluation, not a supplied exterior product norm. No \(16!\) occurs in this normalization: each input is one ordered tensor of rows, and antisymmetry is in the cap alone. It uses no value involving \(p_0+p_1\).

For this actual native orientation \(C>0\). The scalar prime rule at scale \(1/\log p\) therefore returns \(-v_p(C)\), independently of the sample. Only finitely many prime readings can contribute; for example the product of the \(\ell^1\) norms of the 32 input rows is an explicit bound for \(C\), since the cap entries have absolute value at most one. The prime valuations recover the magnitude; in this example the positivity was independently checked with the arithmetic orientation. The same one fixed finite comparison at every prime gives \(\log C=-\sum_p\log p\,\Pi_{p,1/\log p}(C)\); dividing by the known positive clearing factor above recovers the mixed coefficient. Equivalently, on the arithmetic side multiplication by this scalar on the unit tower gives local cokernel length \(v_p(C)\) at sufficiently deep windows. The operation reads the **one** additional scalar needed by METRIC45 for the three-vector exterior Gram. The other coefficients still come from the already stated squared norm profile; the full metric is not claimed to have been measured by this one scalar.

## 3. Exact controls on the original carrier

The actual signed principal Pfaffians are \(1067248\) and \(-62591808608\), so the second row representative is reoriented by one sign. In the cleared scalar the valuations at 2 and 7 are \(171,30\), respectively. After division by \(|q_0q_1|L^{32}\) the replay obtains
\[
       \frac{104127923320775794471363443048708044}{4153612763671875}.
\]
This is computed by the integer raw-word cap, and separately by an exact covariant block solve on the 181 readers. The known published mixed value is a final check, not an input to either calculation. The checker verifies the original rooted \(K\) reader addresses and all 885 entries of the three packet equation checks \(DJ_L=LI\).

Erasing **only** the six OR3 copy tags, while retaining every numerical 64-word address and leaving all OR1 and K tags alone, makes this same count **zero**. After that collapse the two row tables have ranks 11 and 12 instead of 16 and 16. Thus the loss is not numerical cancellation or an orientation convention. As a smaller arithmetic sign control, take the three words with tags \((A,0),(B,0),(A,1)\), and row lists \(\bigl(\begin{smallmatrix}1&1&1\\0&1&-1\end{smallmatrix}\bigr)\) and \(\bigl(\begin{smallmatrix}1&2&-1\\1&0&1\end{smallmatrix}\bigr)\). Summing all 81 terms of the two-row cap gives \(-8\), and identifying just the two tags at numerical letter 0 changes it to \(-12\). The native scalar is positive; the smaller control is signed to test the orientation of the table.

This extends the pointed comparison, not the class of tests which forgets the target word points. In particular nothing here reconstructs those points from the terminal scalar volume profile or contradicts the alternative positive metrics of METRIC45: the cap is extra data on the actual native word realization.

## Replay

From the rebuild directory run `node check-marked-mixed-endpoint-cap46.js ../intrinsic-comparison`. The checker reads the original packed repair source at commit `c0f393b98f966e9a48aa042d21852684ad008264` (blob `984bad3db25c0fa9158bcd861f72a9f73ff74a09`), which verifies its seven dependencies before evaluation. As in the original AP12b replay, only the final report is instrumented to record the verified old and repaired matrices and the actual raw reader rows. There is no dependence on the short routing, a repair-energy rule, or a metric supplied by a fitted tape.
