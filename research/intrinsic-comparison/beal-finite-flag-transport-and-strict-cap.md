# Exact finite Beal flag transport and a strict non-scalar cut cap

We work on the actual shared column of OpenAI's [*Beal's conjecture and primes of order three*, pinned d8a83e95f2784780115951f4e26343f0de305676](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex). The raw TeX hash is 186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a. In [raw lines 1399–1515](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1399-L1515) the primitive mark is \(P=[\alpha+s\beta]\), the flag coordinates have domains \(T A_{\inf},T^{-1}A_{\inf}\), and the same column supplies the value and conormal readings. The source restricts its **global** positive-weight choices to six flags [raw lines 1113–1119](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1113-L1119). Below, a neighboring integral chart is a valid local test on the same mark, not an added flag in that global inequality. This note supplies exact transport and sharp obstructions on those local modules and strengthens the [partition cap](beal-shared-slot-partition-compression.md) in a specific source family. It is not the global height comparison, the Beal theorem, or transport of arbitrary absolute-shtuka alphabet maps.

## 1. Exact matrix criterion and a full-column obstruction

Write A for \(A_{\inf}\), and fix a bracket T of value \(\tau\ge0\) at \(\theta_0\). At slot j put \(a_j=p^j\tau\). For a finite profile \(r_i\in\{1,2\}\), use \(D=A/(\prod_i\xi_i^{r_i})\) in its injective image in \(\prod_i A/(\xi_i^{r_i})\), further embedded into the product of localized slot rings. The full untruncated column uses A instead of D. The two bases \(B=(\alpha,\beta)\), \(B'=(\alpha',\beta')\) are row bases with
\[
 B'=M B,\qquad M=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathrm{GL}_2(\mathbf Z).
\]
The same statements hold for \(M\in\mathrm{GL}_2(\mathbf Z_p)\) as local operations. In normalized input coordinates \(x_1=T^{-1}\alpha y,\ x_2=T\beta y\), the change is
\[
     \begin{pmatrix}a& bT^{-2}\\ cT^2&d\end{pmatrix}.
\tag{1}
\]
The two weighted column domains in the same receiver module agree **iff** \(bT^{-2}\in D\), or \(bT^{-2}\in A\) in the full model. Necessity follows by applying (1) to \((0,1)\); sufficiency follows because the inverse has the same divisibility condition and the other entries are integral. When \(b=0\) this proves exact independence of the integral complement in the same flagged line. Bracket choices of the same value also give precisely the same weighted domain, because their ratio is a unit in A.

Equality of the weighted domains transports all actual ordered pivot tests of the **same** projective mark. Indeed two primitive local representatives of that mark differ by an algebraic scalar u of valuation zero. Its lift into each \(H_{i,r_i}\) is multiplicative. It preserves all lower zero conditions and scales the first nonzero conormal reading by its zeroth value, a unit. This uses neither integrality of the higher conormal of u nor equality of coefficient charts away from the mark.

In the full A model, if \(\tau>0\) and \(0\ne b\in\mathbf Z_p\), then \(b/T^2\notin A\), however large \(m=v_p(b)\) is. To see this, use the unique expansion \(\sum_{n\ge0}p^n[x_n]\) in Witt vectors over the perfect tilt ring. Multiplication by a bracket \([t]^2\) multiplies each Teichmüller coefficient by \(t^2\). The first nonzero coefficient of the p-adic integer b is a tilt unit (its index is m), whereas a nonunit bracket cannot divide it. Thus merely becoming close in residue flag coordinates does not give exact full shared-Witt transport.

## 2. Restored transport on a finite shared core

There are exact finite criteria and a uniform sufficient one. In each formula \(b\ne0,\tau>0\); when \(b=0\) or \(\tau=0\) there is no obstruction.

**Two order-one slots i<j.** Put \(q=p^{j-i}\) and \(T_k=\theta_k(T)\). The weights are transportable exactly when
\[
                         m\ge2a_j+1.
\tag{2}
\]
Indeed the target ratio tuple is \(R_k=b/T_k^2\). Individual integrality requires \(m\ge2a_j\). The image of A in the two copies of \(\mathcal O_{\mathbf C_p}\) consists exactly of pairs whose second coordinate agrees with the q-th power of the first modulo p. Necessity follows from Witt Frobenius. For sufficiency, choose any lift of the first coordinate; its possible changes lie in \(\xi_i A\), whose \(\theta_j\)-image is exactly the valuation-one ideal by the cross-slot evaluation. Now \(R_j-R_i^q=(b-b^q)/T_j^2\), and \(v(b-b^q)=m\) because \(m>0\). This proves (2). The region \(0\le m-2a_j<1\) is a finite same-column failure despite both isolated value lattices agreeing.

**A narrow bracket on any finite core.** If \(0<2\tau\le p^{-i_{\max}}\), where \(i_{\max}\) is the last retained slot, then transport is equivalent to
\[
                           m\ge \sum_i r_i .
\tag{3}
\]
Write \(Q=\prod_i\xi_i^{r_i}\); the criterion \(b/T^2\in D\) is exactly \(b\in(T^2,Q)\) in A. Each \(\xi_i=p-\varphi^{-i}\langle p\rangle\) is congruent to p modulo \(T^2\) under the stated size bound; thus \(Q\equiv p^{\sum r_i}\). In \(A/T^2A\) multiplication by p is injective (Teichmüller coefficients shift, and divisibility by a bracket is coefficientwise), and p is not a unit because its reduction quotient \(A/(p,T^2)\) is nonzero. Dividing the unit part of b gives (3).

**General finite sufficient criterion.** Let \(d_i=\prod_{j\ne i}\xi_j^{r_j}\), \(\gamma_i=v(\theta_i d_i)\), and \(\ell_i=\max_{j\ne i}v(\theta_i\xi_j)\le1\) (zero if there is no other slot). Then it suffices that
\[
            m\ge 2a_i+\gamma_i+\mathbf 1_{r_i=2}
                  \quad\hbox{for every retained i}.
\tag{4}
\]
For a proof at slot i, align all brackets using \(\theta_i\). Take \(L_i\) to be the product of brackets of \(\theta_i\xi_j\) over the factors of \(d_i\). In \(A/(\xi_i^2)\) write \(d_i=L_i+\xi_i h_i\) in conormal notation. Every factor differs from its aligned bracket by an integral conormal; the product rule gives \(v(h_i)\ge\gamma_i-\ell_i\) if there are factors, and \(h_i=0\) otherwise. Also \(b/T^2=P_i+\xi_i u_i\), where \(P_i\) is the aligned bracket for b divided by \(T^2\); \(v(u_i)\ge m-1-2a_i\). This last assertion follows by writing \(b=p^m b_0\), \(b_0\in\mathbf Z_p^\times\): \(p=P+\xi_i\) for the aligned bracket P, and the unit \(b_0\) has integral conormal coefficient. The first-order expansion of \(p^m\) has order at least \(m-1\).

If \(m-2a_i\ge\gamma_i\), the bracket ratio \(R=P_i/L_i\) is integral. The remaining conormal of \(b/T^2-d_i R\) is \(u_i-\theta_i(R)h_i\), whose two terms have values at least \(m-1-2a_i\) and \(m-2a_i-\ell_i\). For order two (4) makes both at least \(\gamma_i\), so this remaining coefficient is \(d_i\) times an integral conormal. For order one the bracket ratio already suffices. Thus the ratio tuple belongs to \(d_i A/(\xi_i^{r_i})\) at each receiver when realized as a single supported term. Adding the supported lifts gives its membership in D, by the [actual conductor calculation](beal-integral-slots-and-jet-stability.md). This improves the sufficient bracket-root estimate which would unnecessarily double the \(2a_i\) term at order two. It makes no necessity claim outside (2) and (3).

An actual simultaneous integral change of coordinates is simpler than changing only the flag: if \(G\in\mathrm{GL}_2(\mathbf Z)\), replace both the point row and the flag-basis rows by their right products with G and the column by \(G^{-1}y\). This is one common change at every slot and prime and preserves all raw reads and kernels exactly. It is different from moving the flag while holding the physical point fixed as in (1). A flag height charge is additional data and is not claimed invariant under arbitrary G.

## 3. Finite-core transport does not discard changes in the isolated tail

Keep a prefix as one shared block and split the tail into singleton receivers. If (4) holds on the retained prefix, both flags have exactly the same split-prefix pivots. For isolated value-only tail slots put \(d_i=(2a_i-m)_+\); their pivots for the two flags differ by at most \(d_i\): multiply the input by a bracket of value \(d_i\) at receiver i and use (1) over the residue ring, then use the inverse change. For order-two slots one can take
\[
                d_i=\max\{0,\,2a_i-m,\,2a_i-v(\partial b)\},
\tag{5}
\]
with \(\partial b\) taken in the aligned bracket convention. Indeed a bracket multiplier of value \(d_i\) makes both the bracket part and the conormal correction of \(b/T^2\) integral in the single slot, and the same holds for the inverse change. Such a multiplier preserves zero lower layers and adds exactly its value to the present pivot. These are bounds for each isolated pivot (use the relevant actual lower kernels). Hence the difference of total weighted sums after a finite-core flag transport is at most the sum of the isolated-tail bounds \(\sum_i r_i p^{-i}d_i\) plus **one** partition cap from the preceding note: both full-to-split errors lie in the same interval [0, cap]. There is no claim the isolated-tail term vanishes.

Two exact failures show why it must be kept. Choose at p=2 an actual primitive rational \(D\) fibre with measured short flag, \((A,B,C)=(1,2^{4m},1-2^{4m})\). Its slope has \(v(s)=2m+1\) and \(v(\partial s)\ge2m-1\), by the source [raw lines 2242–2258](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2242-L2258). Set \(\alpha'=\alpha+2^m\beta,\ \beta'=\beta\). These are primitive integral neighboring chart flags, and \(P=[\alpha'+(s-2^m)\beta']\) has new contact m.

* **Actual source frequencies, unbounded weight.** Use \(u=3/2\) so the \(D\) profile has orders (2,1) at \(u,2u\); take \(w=2m/3\) so \(\tau=m/2\). At the lower receiver in the old flag the output is exactly the first scalar module, since the scaled slope has both integral bracket part and integral conormal (use the bound \(2m-1\ge m\)). The lower two-pivot total is m. In the new flag its lower total is at most m: the zeroth pivot is \(m/2\), and the pure first column with one \(\xi_0\) witnesses a second pivot at most \(m/2\). At the upper receiver, the isolated value pivot is m in the old flag and 0 in the new, by the source isolated formula. Thus the difference of split weighted sums is at least m/2. The two-slot partition cap is 1, so the difference of actual shared sums is at least \(m/2-1\). It grows despite \(v_2(b)=m\to\infty\). Only the local flags are being compared; the new flag need not be one of the globally chosen six.
* **Fixed weight, widened receiver depth.** Take \(\tau=1/2\), a value receiver j, and \(m=2^{j-1}\) with the same choice of arithmetic point and flags. Then \(a_j=m\), and the old and new isolated pivots are m and 0 respectively. After weighting by \(2^{-j}\) their gap is exactly \(1/2\) for every j. This witnesses failure of a generalized uniform flag comparison as the maximum slot depth grows; it does not contradict the source's short fixed profile.

Thus \(\tau\), retained depth, conormal structure, and the contact of a moving mark cannot be suppressed in a transport assertion. This is a genuine neighboring chart with the same projective row before and after the flag move, not unrelated price functions.

## 4. The measured non-scalar D columns have a strictly smaller partition cost

Return to the **actual source measured flags** at p=2 when B or C is even of order \(m_0\ge4\). Put \(c=1+m_0/2\), \(\delta=v(\partial s)\ge c-2\), and \(\tau=wu/2\). For \(1\le u<5/4\) let \(F_2(\tau)\) be the weighted pivots for the retained pair \(u,2u\), and \(F_3(\tau)\) for the three receivers \(u,2u,4u\). The source uses this interval and weighting [raw lines 1214–1229 and 2265–2277](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1214-L1229). The exact partition effect of keeping the last receiver shared is
\[
                E(\tau)=F_3(\tau)-F_2(\tau)
                           -\tfrac14\min(4\tau,c-4\tau).
\tag{6}
\]
It is nonnegative. The general scalar cap is \(3/4\) on this integrand.

For \(c\ge4\) consider the natural mixed interval \(c/8\le\tau\le c/2-3/4\). Set \(a=(c-2)/4,\ b=(2c-3)/8\), with \(b=a+1/8\). Then the exact answer there is
\[
 E(\tau)=
 \begin{cases}
      0,& c/8\le\tau\le a,\\
      2(\tau-a),& a\le\tau\le b,\\
      1/4,& b\le\tau\le c/2-3/4 .
 \end{cases}
\tag{7}
\]
Use the [actual measured-slot formulas](beal-exact-measured-two-adic-terms.md), where the pair switches here at a from \(1+3\tau\) to \(c/2+\tau\). Its next switch is at least \(c/2-3/4\), using \(K\ge(3c-3)/2\); the last affine line cannot intervene in this interval. The triple switches here at b from \(1+c/4+2\tau\) to \((3c+1)/4\): its early breakpoint \((c-3)/8\) is below the left endpoint, and the negative-conormal line crosses the plateau no earlier than \(\delta/2+3/8\ge c/2-5/8\). The isolated upper pivot on this interval contributes \(c/4-\tau\), giving (7). The zero region also has a direct kernel explanation: after the lower two layers the order of the normalized middle coefficient M is \(c-4\tau\ge2\), so one can select the other middle coefficient N of value 2. After annihilating the middle pivot, the last coefficient from M has order \(c-8\tau\le0\) and strictly dominates its correction in the last slot. Its output is already as small as the isolated second-coordinate output. For \(\tau>c/8\) the high slot alone strictly prefers the second coordinate; at the base slot the first strictly wins since \(\tau\le c/2-3/4\). Thus this zero-loss interval is genuinely mixed, not an instance of a global scalar dominance extremizer.

**Actual optimizing weights.** The same previous source-fibre computation gives exact local maximizing weights after the logarithmic flag fee. On the short flag the maximizing weight uses the triple plateau across this entire triple band. The pair is in its middle piece here: \(\tau\) is above \(b>a\), and the first upper switching frequency exceeds \(5/4\). The isolated high slot is on the second side because \(\tau\ge b\ge c/8\) for \(c\ge3\). Hence \(E=1/4\) on the whole band, so retaining \(4u\) adds **exactly** \(1/20\) raw, or \(1/26\) after division by \(R_D=13/10\), with the same flag charge. This is one third of the universal normalized cap \(3/26\) at these actual optimizers.

For the long flag, the maximizing weight is \(w_L=(c-2)/\sqrt{5\sqrt3}\). On \(1\le u<5/4\), \(\tau=w_Lu/2\) lies between the early triple breakpoint and a: the lower assertion follows from \(4(c-2)\ge(c-3)\sqrt{5\sqrt3}\), the upper from \(\sqrt{5\sqrt3}>5/2\). Thus \(F_2=1+3\tau\) and \(F_3=1+c/4+2\tau\) on the entire band. The exact extra integrand is \((c/4-w_Lu)_+\). In particular its raw integral is zero if \(w_L\ge c/4\), and otherwise, with \(u_*=\min(5/4,c/(4w_L))\), it is
\[
               \frac c4(1-1/u_*)-w_L\log u_* .
\tag{8}
\]
The normalized difference is \(10/13\) times (8). Because \(44/15<\sqrt{5\sqrt3}<3\), on the permitted half-integer contact values this becomes exactly zero for \(c\ge8\), equivalently even-term order \(m_0\ge14\). The optimal long-flag local gain at those orders is therefore already attained by the pair plus an isolated high slot, with no deterioration of the same-column value. These are local comparisons at the actual optimizing weights, not claims that splitting gives the same optimizer in every other chart or that the global Beal inequality is replaced.

The transport statements concern an integral flag-basis change and the actual Beal receivers. Projective recalibration without the bracket weights and conormal grade does not have this guarantee, and no general mixed-prime integral/adelic chart has been constructed.

## 5. A common integral flag for finitely many prescribed cores, with height cost

Fix a finite set S of primes. At each p choose a primitive local flagged basis \(B_p\in\mathrm{SL}_2(\mathbf Z_p)\), a weight bracket, and a finite receiver profile on the same algebraic projective mark. A \(\mathrm{GL}_2(\mathbf Z_p)\) basis can first be changed to determinant one by multiplying its complement by a p-adic unit, without changing its weighted column. Take integers \(m_p\ge1\) sufficient in (4), or use the exact smaller threshold if (2) or (3) applies. Put \(M=\prod_{p\in S}p^{m_p}\). There is one \(B\in\mathrm{SL}_2(\mathbf Z)\), with entries bounded by \((2M+2)^6\), for which the **actual weighted core domains agree** at all prescribed primes with those of \(B_p\). In particular their exact raw pivot tests agree on the common mark. There is no assertion that independently chosen local flags are among the source's six global choices or that the global flag height charge cancels.

For proof, take the coordinatewise CRT of the \(B_p\bmod p^{m_p}\), an element of \(\mathrm{SL}_2(\mathbf Z/M)\). Its first column is unimodular at every p|M. After adding a multiple of the second row to the first, the top left entry is a unit: choose the multiplier mod p to avoid the sole forbidden residue whenever the lower first-column entry is nonzero, then CRT. Now eliminate the lower left and upper right by two elementary row operations; the resulting diagonal \(\operatorname{diag}(u,u^{-1})\) is a product of three elementary unipotents and the fixed quarter-turn:
\[
 E_{12}(u)E_{21}(-u^{-1})E_{12}(u)
       \begin{pmatrix}0&-1\\1&0\end{pmatrix}
        =\operatorname{diag}(u,u^{-1}).
\]
Lift the at most six elementary parameters to integer representatives of size ≤M, and use the same fixed quarter-turn. The bound on entries follows by a product norm estimate. In the local change \(B B_p^{-1}\) its off-diagonal coefficient b is divisible by \(p^{m_p}\), so (4) gives the claimed exact transport. The height of the global flag row is at most \(6\log(2M+2)\); with the source's charge convention this height is genuine data.

There is a matching order-of-growth height cost in general, even for the exact **value-only** regime. For a single value receiver choose a positive weight with \(2a_i=m_p\). Equality of two weighted domains is then exactly equality of the primitive flag modulo \(p^{m_p}\) as a projective line: by (1) at that residue receiver, the wedge of the two primitive rows must be divisible by \(p^{m_p}\). A primitive new row with zero wedge modulo that power is a unit multiple of the old primitive row. Alternatively, a two-value pair can enforce threshold \(m_p\ge2\) exactly by taking \(2a_j=m_p-1\) in (2). These are realizable local chart tests at arbitrary finite sets; the many-prime two-slot case is not the published short Beal profile. There are
\[
           |\mathbf P^1(\mathbf Z/M)|
                     =M\prod_{p\mid M}(1+1/p)\ \ge M
\]
possible congruence flag families. Primitive integer rows with max norm at most R represent at most \((2R+1)^2\) of them. Thus some prescribed local flag families require \(R\ge(\sqrt M-1)/2\), or height at least \(\frac12\log M-O(1)\). This compares faithful integral flag charts, not arbitrary encodings of just local Smith numbers. It shows both a positive finite common alphabet choice and why the accumulated congruence precision cannot generally be treated as a bounded Archimedean cost.

[Exact checker](../../computations/check_beal_flag_transport_and_strict_cap.py).
