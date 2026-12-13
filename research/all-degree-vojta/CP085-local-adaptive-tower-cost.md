# CP085-T — Adaptive transport charged at intermediate field costs

BN-11/F0.5d/F0.6. Strengthens Support's [S07-T](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d39ac0a589535681dd117daefca7a4d997e4a9c/research/all-degree-vojta/controlled-towers.md) and [S07-U](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d39ac0a589535681dd117daefca7a4d997e4a9c/research/all-degree-vojta/tower-transport.md). This is a conditional scheduling/transfer refinement on exactly S07's supplied-parameter local Fourier assertions and IR79a's intermediate geometric/packet, numerical-exclusion and proof-search hypotheses. Neither the final December inequalities nor S07's final Vojta-type conclusion are premises. No full independent proof-chain or proof-search implementation is asserted.

## 1. Refined field budget

For a presented tower Q=L_0 ⊊ ... ⊊ L_l=L, L_i=L_{i-1}(theta_i), r_i=[L_i:L_{i-1}], write e_i=1+log(2[L_i:Q])+delta_{L_i}, E=e_l, r_* = max(2,r_1,...,r_l). Put B_c=1+log(2+l)+log(2+r_*), and use absolute logarithmic Weil height in

$$
\boxed{\mathcal G_{\mathrm{loc}}=
\left(\sqrt E+\sum_{i=1}^l\sqrt{e_i+B_c+r_i h(\theta_i)}\right)^2.}\tag{L1}
$$

The empty tower has cost E. The additional B_c pays for the common cyclotomic startup and aperture floor. It is O(E) since l<=log_2[L:Q] and r_*<=max(2,[L:Q]). Thus this cost is O(S07's global-E adaptive cost), but need not repeat the final large discriminant at every early field. In the case where E is much larger than the prior e_i and generator terms, the saving can grow with l. All constants in this comparison are absolute.

**Conditional result.** The conclusion of the controlled-tower transfer, with one proof-search effective exceptional cut and constant for every supplied tower at fixed geometric/model/height/omitted-place presentations and rational tolerance, holds with error C G_loc(L;t) in place of C G(L;t). As in S07, an overfield L of the point field is permitted and the inequality descends with the original normalized truncated count. This is not the unrestricted polylogarithmic theorem.

## 2. Local schedule proof

Keep S07-U's numerical parameters U,B,X,D0=U^4 B and c=exp(-D0) and the original integer P_0, first common quotient, tolerance and helper hypotheses. Set

$$
Z_i=e_i+B_c+D_0+r_i h(\theta_i),\quad
S'=\sqrt{E+D_0}+\sum_i\sqrt{Z_i},
\quad
\alpha_i=\frac c4\left(\frac1{1+l}+\frac{\sqrt{Z_i}}{S'}\right).
$$

As in U5–U6, sum alpha_i<=c/2, alpha_i>=c/(4(1+l)), and sum Z_i/alpha_i<=4(S')^2/c; (S')^2<=(1+D0)G_loc because each unshifted positive term is at least one. Choose N0 power of two from S07-U §3 using the same aperture floor, r_* and l. Its log is O_s(B_c+D0). The actual enlarged intermediate field L_i(mu_{N0}) has field complexity O_s(e_i+B_c+D0): relative degree at most N0 and added log root discriminant at most log N0. The latter follows from the cyclotomic derivative/different divisibility used in IR60 and S07. The relative degree of the ith original adjunction only decreases after this base change; its Weil height does not change. The local hypothesis U2 therefore holds at scales a sufficiently large constant times Z_i. Also log(2/alpha_i)=O(D0+log(1+l)).

Modify S07-U §§3.1–3.2 as follows. Use its accelerated cyclotomic startup, but stop at baseline L_base,0 equal to the first point on its ordinary geometric scale grid >=C(e_0+B_c+D0). This exceeds the final startup scale O_s(log N0+D0) with large enough standard C. Its joint row height is O_s(q(1+D0)^3(B_c+D0)/c) and leakage bounded by the U10 estimate. The proof of U10 applies with this smaller final scale: the early additive stages and accelerated cyclotomic levels are unchanged, and the last ordinary expansion uses U8 to reach the new baseline. In particular it need not reach E+D0 before processing the tower.

Define L_base,i on the same grid at C(e_i+B_c+D0). These scales are nondecreasing by the relative different identity and degree monotonicity. At step i expand from L_base,i-1 to the first grid point L_peak,i>=max(L_base,i,C'Z_i). Perform the local field change and its one ordinary reverse step at that peak, then return to L_base,i in the new ring. For a trivial adjunction after cyclotomic base change do only the ordinary expansion if needed. On the excursions use exactly U11 with L_peak,i and alpha_i. The geometric sum bounds are O_s(q Z_i/alpha_i) in height and O_s((1+a_0^{-1})(e^{-c2 L_base,0}+alpha_i)) in leakage, using S07-U's ordinary local assertion on the actual intermediate rings. Since L_base,0 includes D0 and log(2+l), the constant C may be chosen so l exp(-c2 L_base,0)<=c. There is no factor multiplying a late high-discriminant step by the number of earlier cheap steps.

Sum the costs and include the startup, P_0, and their translated reverses. They fit the same U13 bound with G_loc instead of G (enlarge the fixed constants): row height <=q G_loc exp(B^2/2), leakage after P_0 <=exp(-(kappa+10)B). Here B_c=O(E), D0=o(B^2), and the polynomial factors of 1+D0 are absorbed. All stages have the same literal common indexed refinements across labels. The cleared field-change matrices are integral at every simulation prime as in U2; no multiplier is inverted there. Ordinary node counts are polynomially bounded in H_obs since alpha_i has the same floor, all local peak scales are O((1+D0)G_loc), and l,log r_* <=O(E)<=O(G_loc). Root-of-unity Fourier denominators are supported at 2. All data other than multiplicities and final entries are fixed before T is chosen. The final baseline L_base,l=O(E+B_c+D0), so S07-U §4 proceeds from this actual **unscaled** final ring with the same skeleton, buffer, corrected matrices, exact inverse permutation repairs and decoder. In U14 and U15 replace G by G_loc; no other parameter depends on the previously used uniform-E baseline.

## 3. Effectivity interface and bounded-degree stability

Run the supplied-parameter proof-search argument of S07-T with this explicit new cost in the success formula. If no success proof exists, H/G_loc is unlimited in the corresponding counterexample model. Its two-scale construction uses only that quotient, and G_loc>=E, hence all T7 and U4/U14 comparisons still hold. The tower now has additional finite data e_i, computable from its actual intermediate fields; the uniform-local hypotheses quantify over these parameters as well. This does not require the degree or length to be standard. The fixed-fragment/finite-reflection convention and recursive encoding assumptions are exactly those of S07-T, still conditional.

If J/L has bounded degree and delta_J<=delta_L+C, append a short integral relative generator as in CP084-T. Earlier e_i are unchanged; B_c grows by O(1), E_J=O(E), the appended term is O(E). Therefore the new G_loc is O(old G_loc). This verifies the stability needed for S07-T's degree-eight lift and compositum with a fixed base; the latter also requires the usual actual bounded relative discriminant cost. All contact, toroidal and absolute-differential descent is as in that proof, with its named intermediate hypotheses retained. The final field cost is measured in the presented field, not by an uncharged Galois closure.

## 4. Scoped S07 review and consequences

S07's original optimized aperture inequality follows directly from Cauchy-Schwarz, with the explicit floor ensuring cyclotomic node inclusion; the accelerated startup doubles the logarithmic scale geometrically, not the degree at every step. The U14/U15 comparisons require the field cost times exp(cX)=o(H), obtained from the two-scale choice. These arithmetic schedule interfaces are consistent on inspection, and the above proof modifies them without changing the last-prime numerical exclusion. The variable-degree horizontal packet input and the complete logical/geometric chain are not independently certified end to end. We record S07's results as conditional on its stronger uniform finite local Fourier interface; do not present its proof-search effectivity as unconditional or as already implemented. Support's exact checker is reported executed on its branch, not rerun here.

The bounded-step consequence (including CP083-T and CP084-T) is O(R²[E+M(delta_L+log(2M))]) on S07 inputs. On A258's actual fixed-S 2-primary coefficient fields, delta_F=O_S(R), M=2 in the actual subfield tower. It gives the **conditional proof-search effective** cost O_S(R³), without charging a full auxiliary normal closure. This is a specialized logarithmic determinant estimate, not the original marked degree. Support S07-F's mixed cyclic, solvable and bounded-index radical refinements remain on their pinned arithmetic inputs; the relative-closure and actual auxiliary different budgets cannot be removed by calling a field a division field. The unrestricted large primitive-field problem remains, as CP085-M's separate obstructions make precise.
