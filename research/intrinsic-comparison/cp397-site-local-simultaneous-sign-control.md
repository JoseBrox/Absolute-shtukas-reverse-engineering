# CP397: identical simultaneous tensor values can hide a named seven-adic digit

The [December 14 simultaneous comparison][openai] applies to integral placed tensors on the original CP397 site-local incidence placement. However, the comparison's geometric and local values, even taken together with its exact Frobenius height, do not determine the old named cap reading. Two pairs of integral witnesses demonstrate the loss on the complementary \(A\) and \(C\) cuts, preserving each cut's short readings and **both** original sets of five holds. The cuts are witnessed separately: holding both complete short pairs at once would already hold all four outputs. The statement concerns the information in the undecorated values, not the truth of the comparison.

## The four physical witnesses

Use the [original site-local placement][placement] of all 168 axes and the [pinned five-hold constructions][holds]. Let \(E\) embed a raw vector with its original tied copies, and write \(Y=(Y_{01},Y_{12},Y_{23},Y_{30})\) for the actual readout. For either cut choose \(T_\pm=E(U\pm tK)\) for any nonzero integer \(t\). The source-tag coefficients are listed below; all omitted coefficients are zero. Only the two free coordinates \(z_1=\texttt{0123/2/0}\) and \(z_2=\texttt{0123/2/1}\) are used.

| Cut and vector | Nonzero source-tag coefficients | \((z_1,z_2)\) |
|---|---|---|
| \(A\), \(U\) | \(1023:3,\ 1032:63,\ 1203:54,\ 2013:-6,\ 2031:21,\ 3012:-5,\ 3021:-135,\ 3210:110\) | \((0,0)\) |
| \(A\), \(K\) | \(0231:1,\ 1320:-2,\ 2103:4,\ 3102:51,\ 3120:-59\) | \((28,-28)\) |
| \(C\), \(U\) | \(0321:2040,\ 1023:42,\ 1032:876,\ 1203:867,\ 2013:-84,\ 2031:84,\ 3012:-70,\ 3021:29870,\ 3210:-31840\) | \((-5865,5865)\) |
| \(C\), \(K\) | \(0231:1,\ 1320:-2,\ 2103:4,\ 3102:23,\ 3120:-24\) | \((0,0)\) |

All these vectors have zero values on the ten pinned hold rows (the first four are common). Summing the source blocks gives
\[
\begin{array}{c|c|c}
  &Y(U)&Y(K)\\ \hline
 A&(120,255,0,-30)&(0,0,0,-7)\\
 C&(5865,3570,-2040,0)&(0,0,7,0).
\end{array}
\]
Thus \(A=(Y_{12},Y_{23})\) is fixed at \((255,0)\) in its pair, and \(C=(Y_{01},Y_{30})\) at \((5865,0)\) in its pair. The baseline outputs lie on the two original marked rays. On the first pair only the original hidden \(Y_{30}\) varies; on the second only \(Y_{23}\) does. In either case the difference of the two indicated hidden readings is \(\pm14t\). It is divisible by \(2^{h+1}\) and \(7^{j+1}\), but not by \(7^{j+2}\), when \(t=2^h7^j\) and \(h,j\ge0\). Centering by any fixed short section does not alter this difference. The named distinction can therefore lie one digit beyond any prescribed common seven-depth, while dyadic agreement is independently as deep as desired. This does not claim that the real least representatives of the two lifts are equal.

For a reproducible check, the first four pins in either hold set constrain the actual tags \(\texttt{0123},\texttt{1023},\texttt{2013},\texttt{3012}\) in the published combinations. The final expanded hold is \(r\cdot z-17(Y_{01}+4Y_{30})\), \(r=(93,110,111,117)\). The final strict hold is the original source-tag row. Evaluating these published rows and the four literal outputs gives the displayed table. The [exact replay][checker] also constructs all 168 individual tensor coefficients, checks the signed transport, and tests both pairs at 12 dyadic and 36 mixed depth choices.

## Why the values cannot recover the readings

In each pair flip the outgoing source-tag basis symbols for exactly the origins supporting \(E(K)\), including the origin of its free ports. On the \(A\) pair this set of tags is \(\{0123,0231,1320,2103,3102,3120\}\); on the \(C\) pair remove \(0123\). All original tied and free monomials with one of those outgoing tags acquire the same sign, regardless of the incoming site. No nonzero coefficient of \(E(U)\) uses these outgoing symbols in the relevant pair. The local diagonal sign changes therefore fix \(E(U)\), negate \(E(K)\), and send \(T_+\) to \(T_-\).

These are site-local integer isomorphisms with integer inverses, at every place. The source's integral-map monotonicity in both directions gives **equal** \(H\) and equal \(P_\lambda\) for each prime, realization, scale and common placement of the four sites. It is not just agreement of the averages in the theorem. Orthogonality gives equal Frobenius heights as well; the squared norms are \(120534+19898t^2\) for the \(A\) pair and \(5809604814+3399t^2\) for the \(C\) pair. Since these tensors are integral and placed, both sides are legitimate inputs to the simultaneous theorem. What fails is any decoder of the named hidden digit from those scalar values, even when supplied the fixed short and extra readings and the common lower-depth reductions. The sign change need not preserve the *marked covectors*, precisely the missing information.

The named covectors themselves are available in this placement. For the edge \(\{i,j\}\), contract all other sites against vacuum. At \(i\) sum the outgoing-tag states and the incoming ports whose origin is \(j\), killing vacuum and other ports; at \(j\) use the symmetric integral covector. Only the old tied axes on that edge contribute, so the resulting scalar is exactly \(Y_{ij}\), over the integers and on every reduction. Thus the obstruction does not rule out a comparison that retains these named contractions as extra data and explains their joint behavior. It rules out recovering them from the undecorated comparison values alone.

[openai]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L174-L238
[placement]: cp397-site-local-shared-index-obstruction.md
[holds]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/23ca4cb0f08438560fa3fe8de5e3748e52ddf770/research/intrinsic-comparison/cp397-common-holds-for-complementary-observers.md
[checker]: ../../computations/support/cp397-site-local-simultaneous-sign-control.js
