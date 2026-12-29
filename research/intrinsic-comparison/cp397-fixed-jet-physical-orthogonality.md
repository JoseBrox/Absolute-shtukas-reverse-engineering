# CP397: exact physical metric matching with fixed full odd jets

Consider the three-view chart consisting of the two unchanged CP397 anchors and the new Hermite node \(2\), for example with respective depths \(2,1,1\), on the [fixed menu][menu]. All four odd prime jet residues of the new node are now held **pointwise**, not just the short prefixes used by this legal chart. In this note a permissible change of the third view is a label-preserving permutation of the original signed specimen with those same fixed residues, commuting with the actual sign involution. This preserves the entire marginal law in each old label, but can change the inactive dyadic bits and individual signs of the new representatives. Both literal anchor records and their mutual zero physical cross Gram are unchanged.

Write \(P=7^2 11^2 19^2 23^2=1132255201\), \(Q=P^2=1282001840191550401\), \(M=4Q\). The exact problem is to make the new whole physical raw coordinate pair orthogonal to both original pairs in the inherited metric, in each label. We prove an exact zero for all four same-coordinate crosses, in both labels, by disjoint one-use switches on actual fibres. The two mixed crosses against either anchor vanish by sign equivariance. This is a joint metric and odd-reading result on this particular three-view chart. It is not a simultaneous metric on the whole eight-view menu, preservation of inactive dyadic marks pointwise, or an identity with an arbitrary source cone.

## 1. The actual finite matching problem

Let \((A,B)\bmod Q\) be the prescribed new real and signed imaginary residues in one old label \(\lambda\). For each fixed pattern \((h,k,l,s)\) of the three old bits and actual sign the old low tuple is a bijection of \((u,w)\), and a full Hermite jet is invertible. Hence the input atom has sixteen points, one for each such old pattern. The target atom consists of
\[
  x=A+Qj,\quad j=0,1,2,3,\qquad c=B+Qz,
\]
with \(z=-4,\ldots,3\) for \(B\ne0\), \(z\in\{\pm1,\ldots,\pm4\}\) for \(B=0\), and the original clock condition
\[
  \operatorname{highbit}(x\bmod4)\oplus(c\bmod2)=\lambda.
\]
Use the representatives \(0\le A,B<Q\). There are four \(c\)-options per \(j\), with each \(c\)-option appearing at two \(j\)'s. An actual sign pair takes \(B\) to \(Q-B\) and \(z\) to \(-z-1\) if \(B\ne0\), or preserves \(B=0\) and takes \(z\) to \(-z\) otherwise. Thus on one representative of each nonzero pair of such atoms one can choose any sixteen-point bijection; the matching on the other atom is forced. For \(B=0\) take any bijection of eight sign orbits and any orientations on them. This is both necessary and sufficient. No involution assumption is imposed.

Work on one representative of each original sign orbit in the old label. There are \(m=M^2/2=8Q^2\) of these. Sign changes the \(c\)'s and fixes the \(\kappa\)'s, so mixed \(\kappa,c\) entries are zero exactly and both unmixed products are invariant under the choice of orbit representative. For either anchor there remain two scalar sums, one of centered \(\kappa\) products and one of signed \(c\) products. Individual signs cannot be kept pointwise if we seek exact cancellation against the active \(c\) anchor: all such products would then be positive. Within a nonzero \(B\) atom changing the actual sign means choosing a representative of that *same* \(B\), not naively negating the representative.

## 2. Simultaneous near-orthogonality with no relaxed odd prime

Select the allowed nonzero-atom bijections uniformly and independently across sign-paired blocks; at \(B=0\) take a uniform permutation of orbits and independent fair orientations. The target conditional mean in a fixed atom is \(A+3Q/2\) for \(\kappa\), and \(m_Q(B)\) for \(c\), where \(m_R(0)=0\), \(m_R(b)=b-R/2\) for \(0<b<R\). Its conditional variances for \(B\ne0\) are \(5Q^2/4,21Q^2/4\) respectively, and for \(B=0\) the second is \(15Q^2/2\). These identities follow from the finite lists in §1; there is no conditional independence of the two target coordinates.

The point that controls expected cross products is the **one-scalar** conditional mean of each unchanged anchor. Let \(K_i(A)\in[0,P-1]\) be its lower-depth ordinary CRT residue recovered from the complete new real jet, and let \(C_i(B)\in[0,P-1]\) be its lower-depth signed imaginary CRT residue recovered from the complete new imaginary jet. In either label
\[
 {\bf E}[\kappa_i\mid A]=K_i(A)+\frac{P(4P-1)}2,\qquad
 {\bf E}[c_i\mid B]=m_P(C_i(B)).
\]
Indeed, at fixed bits and sign, the old high half of the \(\kappa_i\) core is the opposite anchor's \(c\) low driver, and conversely for the high half of \(c_i\). The fixed jet is separately invertible on real and imaginary four-digit coordinates. Averaging over the complementary scalar therefore makes each unused high half uniform, and averaging the old bits and sign gives uniform representatives within the fixed low scalar class. **Do not condition on both \(A,B\)** for this argument: the full atom fixes the two low tuples and its means can vary by order \(Q\), not just order \(P\).

The two unchanged whole variances are \(V_\kappa=(16Q^2-1)/12\) and \(V_c=(4Q+1)(8Q+1)/6\), also the variances of the new whole coordinates. Apply Cauchy–Schwarz to the expected correlations, using the two projected means:
\[
 |\mathbf E[r_\kappa]|\le
 \frac{\sqrt{(P^2-1)(Q^2-1)}}{16Q^2-1}<\frac1{16P},
 \qquad
 |\mathbf E[r_c]|\le
 \frac{\sqrt{(P-1)(P-2)(Q-1)(Q-2)}}{2(4Q+1)(8Q+1)}<\frac1{64P}.
\]
For a uniform \(r\)-point permutation, the variance of \(\sum_i a_i b_{\pi(i)}\) is
\(\sum_i(a_i-\bar a)^2\sum_i(b_i-\bar b)^2/(r-1)\); this follows by expanding the variance and using equal off-diagonal covariance of sampled values. For \(\kappa\) the multiplier of the centered row sum of squares is at most \(10Q^2/7\) (use sixteen points off zero, and eight orbits at zero). For \(c\) it is at most \(15Q^2/2\) (at zero, independent orientations eliminate all cross terms). Summing over the independent blocks and dividing by \(m^2V_\kappa^2\) or \(m^2V_c^2\) gives
\[
  \operatorname{Var}(r_\kappa)\le\frac1{7Q^2},\qquad
  \operatorname{Var}(r_c)\le\frac{45}{256Q^2}.
\]
The expectation of the sum of the four squared deviations is at most \(571/(896Q^2)\). Pick a realization in each label with at most this sum. Thus all four correlations differ from their means by at most \(\sqrt{571/896}/Q\), proving the simultaneous stated bounds. The two labels have the same means and variances, so the bounds also hold globally. By the diagonal form of the whole metric this bounds crossed inner products of arbitrary fixed linear raw combinations relative to their inherited norms. No extra copies or release of any of the four odd prime readings was used.

## 3. Exact span versus actual attainable sums

For each label the four uncentered orbit sums change by multiples of \(QP\): the old anchors have fixed lower residues modulo \(P\) in each oriented atom, new representative changes are \(Q\)-multiples, and the sum of target representatives is fixed in each nonzero atom. At \(B=0\) each old \(c\) is zero modulo \(P\) in the oriented atom with new \(c\) residue zero, so free orientations do not affect the invariant. For \(\kappa\) the centered sum has the same difference by the fixed marginals.

Conversely, take a nonzero atom with anchor low residues \((0,0)\), \((0,1)\) (ordinary and signed coordinates). A transposition of two targets changes the normalized vector by
\[
  \big(\Delta j\,D_{\kappa_0},\Delta j\,D_{\kappa_1},
        \Delta z\,D_{c_0},\Delta z\,D_{c_1}\big),
\]
up to sign, where \(D\) is the old row difference divided by \(P\). Same high-bit adjacent \(j\)'s allow the same \(z\), giving pure \(\kappa\) rows. Opposite high-bit \(j\)'s and adjacent \(z\)'s are compatible, so subtracting a multiple of the pure \(\kappa\) row in the lattice gives the pure \(c\) row as well. The [exact CRT replay][replay] recovers the actual unchanged anchor rows in that atom, and in each label the gcd of their two-by-two minors is 1 in each of the two projections. Each projection therefore spans \(\mathbf Z^2\), proving that the change lattice is exactly \(QP\mathbf Z^4\) in orbit sums. In the full signed sums it is twice this lattice.

This is a lattice of differences generated by allowed assignments, not the set of single simultaneous assignments. In particular a Bézout coefficient is not permission to reuse one atom's transposition arbitrarily. The near-orthogonality in §2 and the saturation in §3 address different necessary pieces of the exact four-cross problem.


## 4. The zero target is in the correct congruence class

It suffices to check a baseline completion that preserves the old bits and sign on node 2, using its prescribed odd jet to fill their CRT lifts. The divisibility is by \(QP=P^3\) for sign-orbit sums, equivalently by \(p^6\) for each old odd prime \(p\); working on the full signed label and then dividing by two gives the same odd divisibility. The unsigned product target for the centered \(\kappa\) entry is \(m((M-1)/2)^2\); it is an integer divisible by \(QP\). The signed \(c\) target is zero.

Fix the old bits and sign, and fix \(p\). For each choice of the four local depth-two scalar blocks, let \(X_0,Y_0\) be the old-anchor and new-node scalar lifts on a length-\(4p^4\) signed/dyadic subpacket. The actual scalar lifts differ from these by signed multiples of \(4p^4\). Average over the other-prime states: their number is prime to \(p\), and each scalar quotient separately is uniform over its full progression by CRT. Modulo \(p^6\), the average product is \(X_0Y_0\) plus constant multiples of \(4p^4 X_0,4p^4Y_0\); the quadratic error vanishes. The local marginal sums over all choices of blocks are divisible by \(p^8\), since each runs over a \(p^4\)-term arithmetic progression \(p^4\) times. Hence these linear terms do not contribute.

For the local product fix the two blocks of the scalar being tested. The new scalar \(Y_0\) depends on these two alone. Of the two complementary blocks, one is unused by \(X_0\), and the other runs over all high digits of \(X_0\). Writing \(r\) for the corresponding old low residue modulo \(p^2\), the sum of \(X_0\) over the two complementary blocks is \(p^4r\bmod p^6\): there are \(p^2\) unused repetitions, and the varying representatives form one progression of step \(4p^2\) or \(-4p^2\). The joint uniformity of the two depth-two jets of an anchor and node 2 means that, as the other same-scalar block varies, \(Y_0\bmod p^2\) runs through every residue, conditional on \(r\). Its sum modulo \(p^2\) is zero. This proves divisibility of the baseline by \(p^6\), using no independence of the *pair* of full CRT representative quotients. By §3 all permissible completions have integer errors after normalizing the sign-orbit centered cross sums by \(QP\).

## 5. Gross and fine corrections on separate fibres

Call the anchor which is literal on a given label the origin, and the other the inactive anchor. Write the two low pairs of those anchors as \((A_\kappa,A_c),(B_\kappa,B_c)\), in this order on that label only. Put \(d=2h+k,\ e=2l+2-(h\oplus\lambda)\) and \(d'=2l+(k\oplus h\oplus l),\ e'=2h+2-(l\oplus\lambda)\), with \(s'=(-1)^{k+h}s\). At each \(m_p=p^2\) the two halves of the original quotient cores are determined by
\[
 u_{\rm lo}=(A_\kappa-d)/4,\qquad
 u_{\rm hi}=(s'B_c-e')/4,\qquad
 w_{\rm lo}=(sA_c-e)/4,\qquad
 w_{\rm hi}=(B_\kappa-d')/4\pmod{m_p}.
\]
Thus (origin \(\kappa\), inactive \(c\)) uses just the driver pair \((A_\kappa,B_c)\), and (inactive \(\kappa\), origin \(c\)) uses just \((B_\kappa,A_c)\). This holds for the whole integer representatives after CRT, not merely the low digits.

In the actual signed input atom use the two positive rows \(hkl=000,110\) for the first driver pair, or \(000,001\) for the second. Both literal old signs are positive in these rows. For the appropriate test scalar \(X\) the offsets in the two rows differ by \(\Delta\eta=3\) in the \(\kappa\) case and by \(2\) in the \(c\) case, using \(X=4U+\eta\) for the appropriately ordered core \(U\). At fixed low driver, let the high driver vary freely. In each modulus \(m_p\), if the first row's low core is \(L\), the second is \(L+d_p-m_p\varepsilon_p\), where \(d_p=-\Delta\eta/4\bmod m_p\) in \([0,m_p-1]\) and \(\varepsilon_p\) is the wrap bit. The analogous high core difference is constant modulo \(m_p\) as the high driver varies. Both choices of wrap at each prime have at least \(m_p/4\) low driver choices: \(d_p=3(m_p-1)/4\) or \((m_p-1)/2\). Across primes every wrap chamber therefore has at least \(P/256\) low driver choices.

Set \(D=(X'-X)/P\), an integer. When exactly the \(p\)-wrap is toggled, the change in \(X'-X\bmod p^4\) is \(\pm4p^2\). Consequently the change in \(D\bmod p^2\) is \(\pm4(P/p^2)^{-1}\), not generally \(\pm4\). Other odd residues of \(D\) and its residue modulo 4 are unchanged. Define \(F_p\in[0,P-1]\) by
\[
  F_p \equiv (P/p^2)^{-1} \pmod{p^2},\qquad
  F_p\equiv0\pmod{\ell^2}\quad(\ell\ne p).
\]
The full step is \(\pm4F_p\bmod4P\). The unit factor comes from division by the global \(P\), rather than by \(p^2\).

At fixed wrap chamber the residue \(D_*\in[0,4P)\) is fixed. For any one low tuple of that chamber, as the high driver varies the two lifts are \(D_*\) and \(D_*-4P\), with counts within 1 of \(P-D_*/4\) and \(D_*/4\), respectively. To see the count, \(X\) runs over \(P\) representatives at step \(4P\) of one old signed and dyadic low class, and \(X'\) is the unique lift of \(X+PD_*\) in the same full positive scalar interval (\([0,4Q-1]\) for \(\kappa\), \([1,4Q]\) for \(c\)). At \(p=7\), the two adjacent chambers differ by a nonzero multiple of \(4P/49\) modulo \(4P\). At least one of them has \(D_*\) at distance \(\ge 2P/49\) from both endpoints, giving at least \(P/100\) options of either lift at every one of its low choices. For a fine correction between adjacent chambers use the more numerous lift in each, with at least \(P/2-1\) options.

A pure \(\kappa\) target transposition uses adjacent \(j\)'s with the same high bit and identical \(c\), so its new-coordinate difference is \(Q\); a pure \(c\) transposition keeps \(j\) and uses neighboring allowed \(c\) choices with difference \(2Q\). Apply opposite pure transpositions in two fibres with the *other driver pair fixed*. The second old anchor's same-coordinate response cancels identically since its driver pair stayed fixed. Changes of the mixed-coordinate entries are already zero by sign. Pair both lifts of the same chamber to get a gross switch \(\pm aP\) in one normalized coordinate, where \(a=4\) for \(\kappa\) and \(a=8\) for \(c\). Pair the common lifts of two adjacent chambers at \(p\) to get a fine switch
\[
  a(F_p+z_pP),\qquad |F_p+z_pP|<2P
\]
for the same axis, choosing its order so that the local residue has positive sign. For each type take the untouched driver's \(c\)-residue from \(1,\ldots,(P-1)/2\) and its real residue freely. This gives \(P(P-1)/2\) untouched choices, excludes self-conjugate fibres, and never uses two conjugate fibres. At any fixed untouched choice, each of the two switch sides has at least \((P/256)(P/100)\) eligible choices of the other drivers. Injectively match the two sides. There are thus at least \(P^4/60000\) internally disjoint candidate pairs for each type.

## 6. Remove the finite residue error without reusing a fibre

The gross and fine corrections preserve the residue vector modulo \((4,4,8,8)\) in the order \((\kappa_0,\kappa_1,c_0,c_1)\). Reserve 20 distinct nonconjugate nonzero fibres for finite corrections, before reserving any gross or fine pair. The following construction works in each label, reordering origin and inactive as necessary.

* For either \(c\) direction use old row pairs \(000\) with \(100\) or \(001\), with old input sign \(+\). These have one of the respective \(c\)-parity differences \((1,0),(0,1)\). A combined target transposition can use adjacent \(z\)'s with difference one and two \(j\)'s of opposite high bit, so the normalized \(c\)-changes have the same respective parity patterns. Existence also for the boundary \(j\) classes follows because both high-bit classes occur among the four \(j\)'s and their allowed \(z\) parities are opposite. For each of these two row types take 112 disjoint candidate fibres; for each fibre choose one such oriented transposition. There are only \(4^2=16\) possibilities for its pair of \(c\)-coordinates modulo 8 at fixed parity pattern. Retain seven distinct fibres of one common vector for each type. The two retained vectors form an invertible matrix modulo 8 since its determinant is odd. Using zero to seven of each repairs any \(c\)-residues. Their possible extra \(\kappa\)-changes are handled next.
* For the \(\kappa\) corrections use pure \(\kappa\) target transpositions of step \(Q\), with input rows \(000\) and \(010\), or \(000\) and \(001\), at sign \(+\). The normalized changes on the \(\kappa\)-coordinates modulo 4 are \((1,1)\) and \((0,3)\), since \(P\equiv1\bmod4\) and only the old dyadic offsets matter at this modulus. Three distinct fibres for each row type suffice to repair the remaining \(\kappa\)-residues. These transpositions do not change either \(c\)-cross.

Fix in advance a baseline completion in these 20 fibres giving the stated transpositions their consistent orientation. This is possible since the two specified target records are distinct and legal and we can complete the rest to a bijection. The correction switches will either be used or left unchanged.

## 7. Make all corrections in one actual permutation

For each of four \(\kappa\) axis-and-sign gross types reserve \(1000P^3\) candidate pairs, for each of the four \(c\) gross types reserve \(100P^3\), and for each of sixteen axis-and-prime fine types reserve \(20000P\). Reserve them all with no shared signed-pair fibre and disjoint from §6. Indeed, the total number of consumed fibres, including the 20 finite ones, is less than \(9000P^3\); each individual type has at least \(P^4/60000>18870P^3\) internally disjoint pairs, and each previously used fibre rules out at most one pair in such a list.

In the uniform random baseline of §2, condition by setting the fixed completions just for the twenty finite fibres. Each of the remaining blocks is still independent and uniform. A candidate pair is successful if its two prescribed input row pairs are matched to suitable, correctly oriented target pairs for its two opposite transpositions. For \(\kappa\) there is one chosen ordered step of adjacent \(j\)'s with the same high bit and four shared options for \(c\); on each random sixteen-point matching the probability is at least \(4/(16\cdot15)=1/60\). For \(c\), each of the four choices of \(j\) has three ordered adjacent steps of the required sign within its four allowed \(c\)'s, so the probability is at least \(12/(16\cdot15)=1/20\). Thus independent successes across candidate pairs in a reserved type have probabilities at least \(1/3600\) or \(1/400\). All orders here are fixed before the baseline is chosen; reversing the assignments afterwards incurs the specified change.

For a centered cross error divided by \(QP\), its expectation before fixing the finite fibres is at most \((2/3)P^4\) in absolute value: the unnormalized per-point covariance is at most \(PQ/12\) by the projected means in §2. A single block contributes in absolute value at most \(16M^2/(QP)=256P\); there are fewer than \(P^4\) blocks. Fixing those twenty blocks changes an expectation by at most \(10240P\) and the variance is at most \(2^{16}P^6\). Chebyshev and a union bound show there is a positive-probability baseline with all of the following:
\[
 |\mathrm{error}|\le .7P^4 \text{ on all four axes},\qquad
 \#\mathrm{gross}_\kappa\ge P^3/5,\quad
 \#\mathrm{gross}_{c}\ge P^3/10,\quad
 \#\mathrm{fine}\ge P
 \quad\text{in each reserved type}.
\]
For explicit bounds, each cross fails with probability at most \((7936/P)^2\) since the margin exceeds \(P^4/31\). For success counts use variance at most the number of trials. The four respective \(\kappa\) gross failure bounds are \(1000(90/7)^2/P^3\), the four \(c\) gross bounds \(100(20/3)^2/P^3\), and each of the sixteen fine bounds at most \(20000(9/41)^2/P\) using even the lower \(\kappa\) success probability. Their union is less than \(10^{-3}\) at this \(P\). Independence between the cross-size event and the success events is not assumed.

Fix one such baseline. Make the finite residue corrections in §6; each resulting error is divisible by its \(a=4\) or 8 and has magnitude at most \(.7P^4+10240P\). For the negative of that error, divided by \(a\), write \(v\). At each old prime independently pick \(0\le r_p<p^2\) so that
\[
  r_p F_p\equiv v\pmod{p^2}.
\]
Use that many successful fine switches of this axis-and-prime type (at most 528). Their normalized sum divided by \(a\) is \(\sum_p r_p(F_p+z_pP)\), which is \(v\bmod P\). Its magnitude divided by \(P\) is less than \(2\sum_p(p^2-1)=2112\). The remaining target is an integral multiple of \(P\) in these same units; cancel it with the gross switches of its own sign. This requires at most \(.175P^3+2560+2112<P^3/5\) for \(\kappa\), or \(.0875P^3+1280+2112<P^3/10\) for \(c\). Apply every chosen transposition in its own reserved fibre, mirrored to its sign partner. This construction never repeats a fibre, and not a single full odd jet residue has moved. The original signed conditional law and clock label hold on both old labels separately.

The whole inherited centered linear-field Gram of these three views is therefore block diagonal with the three original diagonal blocks, while the legal odd source-profile tests still hold because the odd inputs used by those tests are pointwise unchanged. For example, take first/right weights \((1,1/2)\) and \((1/2,1/4)\) in the two-digit view, and unit first/right weights in the other two. On the named bands of the fixed menu the matched total at each active prime is \((5/8+1+1)\log(21/20)=21\log(21/20)/8\). The wrong and off-slot values are zero for those designated tests. The untransported check at prime 23 still uses the same reference window, not a separate anchor. The six scalar fields are also jointly primitive over the odd semilocal ring: their one-digit odd residue tuples are jointly uniform across all four primes simultaneously (use CRT and the legal chart), so choose one zero evaluation and six basis evaluations modulo all four primes. Taking differences removes constants and the resulting six-by-six matrix is invertible there. This does not identify any unobserved receiver's entire integral image, or prove that a single physical metric represents all source pairings. It is not a metric for eight mutually orthogonal views, and it does not preserve the new inactive literal dyadic pair pointwise.

**Provenance and verification.** Native-bridge constructed the disjoint gross/fine correction using the actual CRT wrap chambers. Exchange-audit independently checked signed atom matching, capacities, the exact difference lattice and the distinct-fibre finite residues. Callens-audit independently verified the projected means and the variance bound. The exact replay certifies the finite arithmetic inputs on the indexed specimen; the proof uses the counting and independent-choice bounds, not brute-force enumeration of the whole signed packet. No new Lean compilation is claimed.

[menu]: cp397-fixed-hermite-depth-menu.md
[replay]: ../../computations/support/cp397-fixed-jet-metric-lattice.js
