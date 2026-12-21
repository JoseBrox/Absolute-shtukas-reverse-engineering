# The first nonconstant cut on the same native Alpöge column chain

This is a nonconstant **source comparison with an exact one-carrier obstruction**, not a recovered nonconstant real metric on the native words. We use exactly the published [CHAIN45](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a7fbbf632c3bba25f33c612c535ecc971883da22/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md) matrix, original identity-row coordinates and literal column order, including its raw dyadic testers and old signed prime-seven pair. No coefficient Gram, fitted threshold, curve or native positive-model comparison is assumed.

## 1. One canonical nonconstant source cut

All Lean paths below are under `Arithmetic/project-zeros/src/P/` in [Deicyde/alpoge-dec14, e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). Let \(I=\{(0,0)\}\), a binary source site in `v642603` (the first coordinate plus 2 is the site size), \(Y=\texttt{w253013}(I)\) the equivalence relation of reading its bit and \(x=\texttt{w142571.F}(Y)\) (M64137, blob 0cb00b3aa1cc7ce201ddf8e3220deb3d2763b80e, lines 24–35, 57–76). In the site version of the native word chart this bit can be named as bit \(2\) of the first word: the two classes are the two fibres of that genuine binary read, not a split inferred from a determinant. This names the common tested partition only; it is not a map from the source geometric step to a finite native submodule.

In the cut-admissibility definition `w892331`, \(x(t)=\bot,Y,\top\) on \(t\le0,0<t\le1,t>1\), respectively. Monotonicity, the one-sided continuity and the finiteness conditions are immediate; the positive piece contains \(Y\) and for \(t\le0\), \(Y\wedge\texttt{v187697}(I)=\bot\) because together the inside and outside readings determine the word. Each class on \(I\) has density \(1/2\), so the projected entropy is \(\log2\) through \(t=1\) and is zero for \(t>1\). The source quantile `v538031` is therefore 1 for \(0<h\le\log 2\). The exceptional endpoint \(h=0\) does not affect the integral. The source norm is \(\sqrt{\log2}>0\) by [M92063.v118927](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M92063.lean#L125-L136), blob 47add005c1739dc102170e01395716a8fde602cf. For every supplied \(Z:\texttt{v359527}\), its real representation `Z.w554418` uses that same \(Z.F\) (M58573, blob 58d737219b829e6edc2594f18b57e0304cecaf30, lines 45–56), and [M35644.w818045](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35644.lean#L110-L116), blob b134bc56c458f9adc6e2f08bbd3f8a2ecc9991ab, gives
\[
 \mu(b)=\operatorname{deg}( (Z.Fx).\operatorname{step}(b))
       =\Pr[\sqrt{\log2}\,G\ge b],\qquad G\sim N(0,1).
\]
Thus \(U=(Z.Fx).\operatorname{step}(0)\) has normalized mass \(c=1/2\), exactly at the source's centered threshold. No numerical matching chooses this threshold. For the input \(U_j\) of [M52081.w909562](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52081.lean#L17-L40) (blob bc1e7a01994b136135905dfa98fae989a8902b15), only the specified original identity row \(r\) receives this \(U\). Every other row uses the source zero score at threshold 1, hence bottom (M35644.w440099 or M44585.w767154 with the zero-score theorem).

## 2. A rank-one formula in the unchanged ordered integral matrix

Use zero-based indices throughout. Let \(v_i=d_i f_i\) be the actual CHAIN45 columns; \(f\) is its auxiliary integral unimodular frame, not a new presentation or new choice of physical coordinates. The original identity row column \(e_r\) has a unique integral decomposition \(e_r=\sum_i a_i f_i\). Put \(t=\max\{i:a_i\ne0\}\) and \(g_i=\gcd(a_i,\ldots,a_t)>0\) for \(i\le t\). Since \(e_r\) is primitive, \(g_0=1\). Put \(S_0=e_r U\), \(S_{i+1}=S_i+v_i\top\); \(S_n=\top\) because \(v\) is invertible over \(\mathbb Q\). The notation denotes images and joins in the source. It is the original identity-plus-\(v\) presentation in M52081, with just one different \(U_j\). With \(c=\deg U\), the real degrees before and after the crossing are \(i+c\) for \(i\le t\) and \(i\) for \(i>t\). Hence the appended-column marginal is 1 except at \(t\), where it is \(1-c\); the only nonzero identity-column marginal is \(c\) at \(r\).

For every prime \(p\) and every supplied local model \(D_p\) in the source, the actual relative term of M52081, before its \(\log p\) factor, is
\[
 \lambda_{p,i}=
 \begin{cases}
  v_p(d_i)+c\,v_p(g_{i+1}/g_i), & i<t,\\
  (1-c)v_p(d_t),& i=t,\\
  v_p(d_i),& i>t.
 \end{cases} \tag{1}
\]
To see this without approximating the cut, write \(C=D_p(U)\) for the comparison map applied to \(U\). M53721.w820058 identifies it with the very same local step \(R.\texttt{w617739}(x,0)\) (blob b6bb234cb70cef8f6b88c7198f9355387dbe7629, lines 18–24). It is pure of mass \(c\) by M12628.w530795.pure. The same structure gives exact direct sums and covariant equality for an integral unimodular map by applying its `map` in both directions. Its comap axiom gives \(C\cap\ker(m)=0\) for each nonzero integer \(m\): rational multiplication by \(m\) has trivial kernel, and the same axiom sends that intersection to \(C\) intersected with the inverse image of local bottom (M12628, blob e6878da3885fecce8d747f4474a373eee8da18d6, lines 17–24 and 79–84). Thus no bare injectivity of multiplication modulo finite depth is being assumed.

For \(i<t\), project away the previously adjoined coordinate lines, which lie in both objects. In the remaining tail the primitive coordinate vector for \(U\) before step \(i\) is \((a_i,\ldots,a_t)/g_i\), and the later tail vector \((a_{i+1},\ldots,a_t)/g_{i+1}\) is primitive. It can be made its own integral basis vector, with all other unused coordinates zero. Rationally all nonzero common factors on \(U\) can be removed already on this line. On the two nonzero coordinates the next object and the actual local join in the denominator of the comparison are
\[
 A=o_p\oplus C,\quad B=(d_i o_p,0)+\{(b u,m u):u\in C\},\quad
 b=a_i/g_i,\quad m=g_{i+1}/g_i .
\]
This change of calculation basis does not alter any raw equations or move a named output. Put \(A_1=o_p\oplus m C\). The \(y\)-projection maps \(A_1,B\) onto the same \(mC\), and their intersections with its kernel are \(o_p,d_i o_p\) by the exact injectivity just proved. M87874.w865360 reduces \(\operatorname{rel}(A_1,B)\) to the one-unit relative length, giving \(v_p(d_i)\); M87874.w004905 separates the other direct-sum contribution. The scalar prime rule M53721.w391798 (lines 49–50) identifies multiplication by a nonzero integer with the corresponding valuation shift. Then M35296.w407204 gives \(\operatorname{rel}(C,mC)=c\,v_p(m)\); its w695196 does the same for the unit (blob 918e0757b4de627256cbb6d3f9e7195c04564dba, lines 20–23 and 190–196). Additivity of relative length along \(B\subset A_1\subset A\) proves the first line. Projection away from the earlier summands uses M87874.w729207, and the calculation is invariant under the split integral basis via its w101176 (blob cc422e0783f048087413d6960e59969ad7110ce2).

At \(t\) the last primitive tail is the entire coordinate direction. With \(A=o_p\), \(B=C+d_t o_p\), relative additivity gives
\[
 \operatorname{rel}(o_p,C+d_t o_p)
 =\operatorname{rel}(o_p,d_t o_p)-\operatorname{rel}(C,d_t o_p).
\]
Here M87874.w899563 justifies replacing the second numerator by \(C\), and M35296.w158477 and w407204 give the subtracted term \(c\,v_p(d_t)\) by purity. After \(t\) there is no \(U\)-tail. This proves (1).

## 3. The actual row and its named finite opposition

On the original pole-8 chart \(F=(8,9,4,2)\), the native horizontal alphabet is \((0,\ldots,7)\). Select receiver 0, raw word row 47, the pair \((5,7)\), which is original coordinate \(r=85+47=132\). The checked exact expansion, on the full 469 row coordinates, is
\[
 e_{132}=-f_0+f_2+f_{12}-f_{14}+f_{37}+f_{363}+f_{372}-2f_{374}.
\]
Thus \(t=374,d_t=1\), the only nontrivial consecutive tail ratio is \(g_{373}/g_{372}=2\), and its column \(372\) is a unit column. Formula (1) keeps all twelve original dyadic length-one steps and both original signed 7 length-one steps, and contributes an additional isolated **one-half** at prime 2 in step 372. Therefore the source left side is \((25/2)\log2+2\log7\). No other prime contributes. These are ordered source-relative lengths; they do not assert literal equality of an augmented terminal congruence kernel.

In any single unramified finite integral implementation with these literal labeled maps and one fixed native receiver witness, a relative index length at step 372 over \(\mathbb Z/2^h\) is an integer: the relevant finite quotient has order \(2^k\) for an integer \(k\). Likewise its integral DVR length is integral whenever finite. Neither can give \(1/2\) in the old unit-depth normalization. This also bars reproducing the primary global sum by combining finitely many integer prime lengths, by unique prime factorization after doubling. The physical mechanism is visible: since the original tester \(Z_{0,1}\) has \(f_0=P_{0,1}\) evaluate to \(-1\) and every other frame coordinate vanish, \(e_{132}(Z_{0,1})=1\). Pairings with the other eleven dyadic testers and both old signed 7 detector directions vanish. Keeping \(v\) and adding \(e_{132}\) as a literal full equation kills precisely that original tester's top bit in every \(\mathbb Z/2^h\): the kernel has \(2^{11}\) points rather than \(2^{12}\). The original signed 7 kernel has all \(7^2\) points in either case. Merely choosing the full or empty native cut, or reporting the 7 length alone, cannot supply the source half-step while retaining a literal single-copy marked witness. Separate tags and averaging, a ramified change of the depth unit, or a limiting normalized family lie outside this obstruction.

A separate hostile control for the same law shows why even the aggregate 7 length is not enough. For receiver 3 word 42 = \((5,2)\), original \(r=319\), the exact support is \(156,162,301,302,303\). Here \(a_{301}=1\), \(\gcd(a_{302},a_{303})=7\), \(a_{303}\equiv35\pmod{49}\), and \(d_{302}=d_{303}=7,d_{301}=1\). In this *separate* one-row experiment at 7, steps \(301,302,303\) have lengths \((1/2,1,1/2)\), not \((0,1,1)\); the total remains two. Both actual old 7 detector bits survive the added full row at every depth because its evaluations on those two axes are divisible by 7. We make no factorization or claim on other primes for this control.

## 4. A supported source comparison witness, without a native star

Let \(v'\) replace column \(t\) of \(v\) by the literal \(e_r\). By determinant multilinearity \(\det v'=(a_t/d_t)\det v\), so it too is invertible. Telescoping the \(g_i\) in (1) and applying the product formula for the two nonzero integer determinants shows that the total relative sum is
\[
 (1-c)\log|\det v|+c\log|\det v'|.
\]
For an invertible integer matrix \(A\), put probability on its permutations proportional to \(\prod_j |A_{j,\sigma(j)}|\). Its marginals are supported on the nonzero entries with unit row and column sums. Entropy subadditivity and the determinant expansion bound the M64137.w082968 charge of these marginals from below by \(\log\operatorname{per}|A|\ge\log|\det A|\). Extend the marginals of \(v\) by zero on the identity block; route the replaced column of \(v'\) to the original identity column \(r\) and put zero in the old slot \(t\). The convex mixture with weights \(1-c,c\) has exactly the source row and column constraints above, preserves support, and its charge is at least the displayed relative sum by concavity of \(-w\log w\). In the primary example this explicitly witnesses the terminal inequality for the original \([I\mid v]\), so it does not depend on assuming a native analogue of `star`.

The same marginals are a true subgradient for one auxiliary source `J` presentation: put score \(x\) on identity column \(r\), zero score on every other column, and all nominal shifts zero. These shifts are distinct from the original \(U_j\) thresholds. Project onto frame coordinate \(t\) after quotienting by the span of other \(v_i\); the projection of \(e_r\) is nonzero. Using the exact projection/degree split in [M96269.w361357 and w008455](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M96269.lean#L49-L53), the source rank integral M17294.w445076 (blob ae1f91def638e6825adf84fe9857673336e51378, lines 26–33) thus gives at arbitrary shifts
\[
 J(\beta)\ge \sum_{i\ne t}\beta_{v_i}+\beta_{v_t}
         +\int_{\beta_{v_t}-\beta_{e_r}}^\infty \mu(s)\,ds.
\]
At each height the other active \(v_i\) give the specified full line masses in the projection kernel; the projected mass is full when \(v_t\) is active, otherwise at least the threshold mass on \(e_r\). Equality holds at zero shifts: below zero the \(v\)-basis is full and above zero the sole active column is \(e_r\). The last integral as a function of its lower limit is convex and differentiable at zero with derivative \(-c\). Its supporting tangent proves the stated subgradient. This is a scalar comparison, not a construction or uniqueness assertion for a native real word metric, nor an extension of the source theorem to arbitrary source data.

## Replay

The wrapper uses the exact published CHAIN45 checker whose ROBUST42, ASSIGN41 and native stock pins are unchanged.

- Blob: `79fe6dd44bd95446fdd2ab689bd83a3f70f4c369`
- SHA-256: `16e98a7fb71fc767f8671518f37f790e3073266e1f40648d1fc12a4526b8f9dc`

Run:

    node check-or3-nonconstant-source-cut46.js check-or3-source-column-chain45.js rebuild-or3-repair-robustness42.js rebuild-or3-routing41.js ../intrinsic-comparison

The retained exact native matrix—not an isolated toy frame—checks both physical row expansions and the coefficients against the original testers. The finite checks separately enumerate the genuine named terminal torsion witnesses through depth 6, including the actual added literal equation. The auxiliary quotient controls enumerate 336 two-coordinate finite test cases, including 122 genuinely clipped cases, checking the difference between full DVR relative length and finite-depth length. These are exact checks of the asserted finite inputs, not an execution of the pinned Lean proof.
