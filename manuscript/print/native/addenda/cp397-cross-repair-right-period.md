---
title: "Finite cross repair and right-period data on CP397"
subtitle: "Sharp parity depth on the old chart and a seven-point same-tape obstruction"
author: "Absolute Shtukas project"
date: "29 December 2026"
lang: en
---

**Original marked geometry.** On the same signed CP397 specimen one can cancel the conditional cross of two records without preserving their old shallow dyadic diagram. This distinction also matters on the source side: even the entire tested depth-three tape of a right actor, together with its right-local functionals for a fixed profile, does not determine its generic digit point. We use the literal split chart and its inherited metric throughout. This standalone addendum does not identify a degree in the separate equation-first manuscript.

## 1. The old phase and what a finite repair preserves

Put $N=7\cdot11\cdot19\cdot23=33649$, $Q=N^4$, and let $\sigma$ exchange the two base-$p^2$ blocks in each old $\mathbf Z/p^4$ coordinate, combined by CRT. The integral section is $S(\kappa,c)=\kappa U+cV$, with the actual retained $\kappa=X_0$, $c=Y_{01}$, $d=4c-7\kappa$ and $\rho=7\kappa$. Work in one fixed old label $\lambda$ and phase $\ell=k\oplus l$. Here $u,w$ run uniformly and independently through $[0,Q)$, $h,k,l$ are the old bits (subject to the phase), and $s$ is the sign. The [old Walsh records][walsh] are
$$
\begin{aligned}
 A&=(4u+2h+k,\ s(4w+2l+2-(h\oplus\lambda))),\\
 B&=(4\sigma(w)+2l+(k\oplus h\oplus l),\
     (-1)^{h+k}s(4\sigma(u)+2h+2-(l\oplus\lambda))).
\end{aligned}
$$
The involution changes $s$ and hence negates both signed coordinates. In each phase the unchanged records have centered diagonal cross entries $(-1)^\ell$ and $5(-1)^\ell/4$; the mixed entries vanish by sign. More generally the whole active signed marginal and independence from the full old active odd cap leave an odd number $Q^2$ of odd signed products in each nontrivial half-phase. A zero cross cannot be inferred from separate marginals.

[G2720] instead keeps $A$ literal and re-completes $B$. For a given signed odd pair $(a,b)=B\bmod Q$, each output bit pair $(H,K)$ and orientation gives one representative. The phase fixes the remaining bit $L=K\oplus\ell$. The map permutes these representatives in the stratum, respecting sign, and fixes the old odd residues pointwise. One proof starts at $(H,K,L)=(h,1-k,1-l)$ and keeps the old orientation. The centered $\kappa$ cross is $3/4$ and the signed cross is zero. On the sign quotient, divide product numerators by $Q$: a swap changes a numerator by $-\Delta A\,\Delta B^*/Q$. At fixed $h$ the certified $\kappa$ pulses, one gross and one per CRT factor together with a base pulse, cancel the first numerator $3Q$; they change the signed numerator by multiples of four. Fresh orientation exchanges with the bit pair fixed cancel that residual without changing $\kappa$. The [G2720 certificate][c2720] checks the exact pulse values and fibre supply. Sign equivariance cancels the mixed entries. This yields a zero conditioned cross for the two fixed physical linear embeddings, not an equality of arbitrary joint Grams.

**Three cap assertions.** Pointwise retention of the signed $p^4$ residues at the tested primes is a statement about the finite rearrangement; extending it at all depths would force the integer outputs to agree. A bound on the depth read by a *parity selector* controls just $(H,K)$, not the orientation or the reconstructed output. A *same-depth map* must descend through the old raw reductions themselves. G2720 also extends on each individually labelled composite class by a piecewise integral-affine map, but those labelled refinements are not compatibility across the old cap classes.

## 2. Nine active dyadic digits: construction and sharpness

For [G2740], put $k_*=1\oplus\lambda\oplus\ell$. Index the baseline output offsets $2H+K$ by $2h+k$, using $F_0=(2,0,1,3)$ or $F_1=(0,2,3,1)$ according to $k_*$. Each signed odd fibre gets its eight outputs, using the old orientation at baseline. Only in the two cells $k=k_*$, pair $(h,r)=(0,r)$ with $(1,-r)$, where $r$ is old inactive orientation. The two cores are $u,Q-1-u$. Exchange the two complete outputs when the first row's $u\bmod128$ is in $\{0,49,64,112\}$. In the second row use the reflected set modulo $128$, since $Q-1\equiv64\bmod128$. Thus the two output bits read only $\kappa_A\bmod512$ and the labels.

Write $Q=128n+65$. The selected cores number $4n+3$, have sum $256n^2+353n+113$, and satisfy
$$
 \sum_{\mathrm{selected}\ u}(8u-4Q+2)=2Q .
$$
The baseline $\kappa$ cross $1/2$ is therefore canceled by the swap contribution $-1/2$. The signed numerator on the sign quotient is now even: the number of odd products is $Q^2+(4n+3)Q$. Orientations within fixed output-offset pairs can be reassigned without changing the bits or the whole signed odd law. In the proof, alternating signs on a reserved odd cell and balancing the remaining deviations put the divided signed numerator $Z$ within $12Q^2+32Q$ of zero. One specified odd-target swap corrects $Z\bmod4$ if needed. The reserve then supplies steps $\pm(4w+e_A)$ in $Z/4$, with $e_A=1$ or $3$, enough capacity for the coarse correction and unit combinations for the last residue. This is a deterministic argument with exact counts; the [G2740 checker][c2740] checks its finite arithmetic, not an enumeration of all output assignments.

For sharpness restrict the numerical input to active $\kappa_A\bmod2^t$, with $3\le t\le8$. Write $T=2^{t-2}$ and $Q=Tn+1$. Over a signed inactive odd residue $b$, a fixed target-offset indicator must count exactly twice among the eight choices of $e_B\in\{1,2,3,4\}$ and $r=\pm1$ with $u=\sigma((rb-e_B)/4)$. On the $4T$ indicator columns the certified rational rank lower bounds are $4,9,19,39,79,159$ as $t$ increases (obtained modulo $1009$). Complementing $u$ pairs the odd-$e_B$ rows and negates $u\bmod T$. The exhaustive affine solution of these count equations forces both even rows to have fixed targets; the remaining two targets may be swapped only using a set $E$ of core residues and its reflection. For $\epsilon=\mathbf 1_{0\in E}$ the switch moment is $nC-2\epsilon$ with $|C|+2T\le4T^2+4T<Q$. Zero $\kappa$ cross requires divisibility of that moment by $Q$, so it is $-2\epsilon Q$: exactly the effect of never or always switching. The equivalent constant permutation must exchange the two bit characters with opposite signs. The partial swaps cannot change its output high bit, so the signed cross still sums an odd number $Q^2$ of odd terms. This rules out depths at most eight, including smaller depths by projection.

In contrast, [G2730] tests the *joint* old cap. The signed mod-$8$ orbit spaces have $56,64$ chambers by label and the whole-law equations leave six rational parameters. Complement symmetry reduces the last covariance to a four-cell permutation, with the same signed obstruction. Mod $16$ is ruled out there only if the old inactive orientation is fixed pointwise. The [G2730 checker][c2730] certifies the chamber ranks and the additional fixed-orientation cutoff. The joint-record minimum with free orientation remains open; nine is sharp for the active-only bit selector, not for the whole repaired map.

## 3. The right period is not a map of the old metric caps

The source [right-period theorem][move] concerns a Frobenius orbit, uniformity modulo $p^{2n}$ and admissible slopes bounded by their scale coordinate. It identifies *pairing functionals* for the prescribed $n$-digit orbit polygons. It does not impose an automorphism of a native raw cap, or an isometry of a marked real block.

On the [old relative clock][grid], compare the two fixed second scores $1/2$ and $1/4$ at $p=7$, on the same spectator, with equal-norm padding and lower clock order $m$. The lower raw difference has exact order $m$ in the literal score coordinate, the upper one order $m+H$ after scaling the whole displacement by $7^H$ (up to a unit and a prescribed sign). Thus for $m<h\le m+H$ a pair equal at the high depth-$h$ cap would have distinct inverses at the low depth-$h$ cap. On each score axis the forward kernel has length $\min\{H,(h-m)_+\}$. Trading $(h,h)$ for $(h,h+H)$ restores the image-quotient isomorphism, not an unchanged cap. More generally an exact $p^H$ similarity on a fixed positive real block of rank $r$ has $v_p(\det)=Hr$, so cannot be a same-lattice $p$-local automorphism.

[G2750] separates two further geometric implementations. On the old slope line $\mathbf P^1$ the sheet exchange is $t\mapsto-t$ and the normal to the diagonal has degree two. A first transverse term of degree $p>1$ over that exchange would be a global section of $\mathcal O(2-2p)$, hence zero. A degree-$p$ **base** map exchanging and totally ramifying at the two sheets instead becomes $z\mapsto a z^{-p}$ in the Cayley coordinate $z=(t-i)/(t+i)$. It loses one digit on the original norm-one slope caps at depths at least two: the residue group has order $p+1$, while raising a principal unit to $p$ increases the valuation of its difference from $1$ by one. The semilinear sheet exchange is still legitimate and has degree one. Even its angular norm ratio in the old lift is $q_G(t)/q_G(-t)$, where $q_G(t)=G_{00}+2G_{01}t+G_{11}t^2$ and $G_{01}=-960$.

There is an independent obstruction on the [fixed calibrated lower][lower]. Order-two contact at seven fixes the literal proportionality to one and implies $S_j-T_j\in49L_{(7)}$. The two stipulated generic crosses force each diagonal cross $\langle T_j,S_j\rangle$ to vanish. For lower diagonal $(F_{00},F_{11})$ and upper shape $G_{jj}=\tau/w_j$, the squared difference gives $F_{jj}+\tau/w_j\equiv0\bmod2401$. Here $(F_{00},F_{11})\equiv(882,441)$ and $(w_0,w_1)\equiv(-1,2)$ modulo $2401$. The two equations give $\tau\equiv882,1519\bmod2401$, respectively. Repricing cannot restore that contact; changing the lower or the shape is a different test.

**The finite port metric is a positive control, not that real witness.** On the original separate port pairs **0213/2/{0,1}** and **0231/2/{0,1}**, the first two uniform Teichmüller digits have balanced coordinates $(A_j,B_j)$ of common variance $v=(p^2-1)/12$. Conjugation changes $B_j$ to $-B_j$. Opposite-sheet mean pairing is $\mathbf E(A_j^2-B_j^2)=0$, same-sheet mean pairing is $2v$. The ports are left unscaled while the separate clock uses the original ports **3012/1/{1,0}**. At a fixed cell, supplied weights independent of the digit actor therefore give the ordered dot product after division by $2v$. The supplied band test integrates to $3/56$ or $27/560$ for the two choices of right order. It does not derive those weights, retain the full old clock similarity, or identify the normalized port metric with the original real lift or the source's local volume. The [G2750 checker][c2750] checks the slope cap counts, the incompatible prices, and the balanced-digit moment.

## 4. Seven actors with one marked depth-three tape

Let $R=N^3$ and decompose an actual old core as $u=u_0+Ri$, with $0\le u_0<R$ and $0\le i<N$. Use the auxiliary prime $31$ and $m=31^2=961$. In each complete consecutive block of length $mN$ for $u_0$, write the internal coordinate $ma+b$ with $0\le a<N$, $0\le b<m$. Replace the high index by $i+a\bmod N$, fix $u_0$, and keep the possible tail fixed. Do this independently to both old cores. This actual permutation $\tau$ fixes the bits, sign and phase. With $\mathcal V=\kappa_A+i c_A$ (now $i=\sqrt{-1}$), set $\mathcal V_j=\mathcal V\circ\tau^j$ for $0\le j\le6$.

[G2770] compares these seven actors for the same fixed right profile in either of the two allowed orders. At each tested $p$, the actors agree pointwise through $p^3$ in the signed split read and in the fixed integral named reads, including $(d,\rho)$. They have the same original full one-record law. Hence each individually remains uniform modulo the tested $p^4$, but the $p^4$ read is **not** fixed pointwise: the core $u_0=961$ with high index zero changes $\kappa_A$ by $4R$ under $\tau$. The two-digit taps, declared clock and ordered score profile in the finite-port test are unchanged. This is the tape of one actor and its conjugate, not the joint tape of both Walsh anchors, since the block swap in the other anchor exposes the upper old digit blocks.

Fix any pair $j\ne k$ in the seven. On a complete low block the two high indices $i+ja,i+ka\bmod N$ are independent uniform after averaging over $a,i$: the determinant $k-j$ is a unit modulo $N$. The independent remainder $b$ is uniform mod $m$. Consequently, after a fixed translation, the pair of cores mod $m$ has the form $(b+Ri_j,b+Ri_k)$, with the first coordinate uniform and independent of the difference. Write the law of $Ri_j\bmod m$ as the uniform law plus $\delta$. Since $N\bmod m=14$, $\|\delta\|_1\le28/N$; the difference law deviates by $\delta*\check\delta$ and its total variation is at most $392/N^2$. The tail has mass $196/N^2$ in either core. The two core errors add at fixed old bits and sign, giving
$$
 \operatorname{TV}\bigl((\mathcal V_j,\mathcal V_k)\bmod31^2,\,
       U_{(\mathbb Z[i]/31^2)^2}\bigr)
 \ \le\ \epsilon=\frac{1176}{N^2}<\frac1{900000}.
$$
This is pairwise, after averaging the low cores, not conditional on an exact old tape fibre or joint sevenfold independence. The additional site used next is for a proof comparison only; the seven actors themselves are on the unchanged specimen.

## 5. Same local functionals, distinct generic points

Take one fixed profile $a$ on $(20,21]$: first weight 1 on the chosen sheet and second weights $1/2,1/4$ on the two equal logarithmic halves, in either fixed order. Its squared norm is $(37/32)\log(21/20)$. At $p=7,11,19$ its support lies in $(p,p^2]$, and at $23$ in $(1,23]$. In each case it satisfies the [one-window staircase bound][periodic] $a(j,\mu)\le(2-j)\mu$ for the two digits. Frobenius exchanges the two actual sheets; each actor is uniform modulo $p^2$; differences are finitely dependent and divisible by $p^2$ pointwise. These are the hypotheses giving equality of the local right pairing functionals at the four observed primes for this **same** profile. Nothing here compares the two orders to one another or asserts equality at $31$.

For generic separation, the [source sample space][sample] allows a fresh finite uniform site. A rational maximal coupling at $31^2$ compares a chosen pair to exactly uniform product-ring residues, keeping the old variables on matched atoms and translating the two coordinates of each on mismatches. For either corrected actor the error entropy is at most $h_2(\epsilon)+2\epsilon\log961<1/30000$, where $h_2$ is binary entropy in natural logs. Taking the two conjugate images does not increase that entropy. By the source [digit-point Lipschitz bound][entropy], each old point is within $2/\sqrt{30000}$ of its comparison.

Apply the source [full norm][norm] and [profile inner product][inner] to the product-ring variable, now exactly jointly uniform modulo $31^2$, with the two usual splitting coordinates per factor and the $31$-period envelopes for two digits. The supports lie in $(1,31]$ and below the envelope. Profiles in different product slots are orthogonal, each with squared norm $\|a\|^2$. Thus the two comparison points are at distance $\sqrt 2\|a\|$ and the original pair satisfies
$$
   d\bigl(\zeta(a,\mathcal V_j),\zeta(a,\mathcal V_k)\bigr)
       >\sqrt{2(37/32)\log(21/20)}-\frac4{\sqrt{30000}}>0.30 .
$$
This holds for every pair. The [G2770 checker][c2770] checks the residue counts and strict numerical bounds. Seven is the exhibited size, not an upper bound for the fibre. The obstruction is to reading the generic point from this finite tape and these local functionals, not to retaining the full raw actor or to the source periodicity theorem.

**Proof record.** The pinned native papers [G2720], [G2730], [G2740], [G2750] and [G2770] give the full proofs and exact controls. [G2760] is a separate supplied-coordinate Laurent face calculation, not a premise for this CP397 comparison. In particular no common original-marked source map, all-place comparison, or new Lean formalization is claimed here.

**Later scoped checks.** [G2820] computes the Riesz probes of the fixed CP397 receiver. Among the five tested primes, integral held metric probes need one extra digit only at $11$; one external anchor releasing just the strict fifth removes that delay. For those exact named readouts the canonical dual Gram is the unattained semilocal infimum; global no-delay ambient probes leave the pinned $A=0$ setting. Neither is a source-height witness. Separately, [G2850] gives two admissible Gaussian log-volume families with equal normalized variance and different fourth moments on the same named fair coin. The distance from the coin filtration to its truncation at the fixed radius $1/2$ distinguishes the choices in the generic models and in every corresponding special fibre over the fixed field. This distinguishes admissible interface choices. [G2860] then proves that a suitably chosen normalized mixture cannot arise from the unchanged rank construction over the fixed field. Neither identifies source heights, digit profiles or original CP397 marks.

[G2770]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6facba095e91b8d52c78917501f200bd54d3c1cc/research/intrinsic-comparison/cp397-depth-three-tape-counterexample.md
[c2770]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6facba095e91b8d52c78917501f200bd54d3c1cc/computations/support/cp397-depth-three-tape-counterexample.js
[G2750]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c6b656dbef4c8650454f066e5a80b026aa32805a/research/intrinsic-comparison/cp397-marked-right-period-gates.md
[c2750]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c6b656dbef4c8650454f066e5a80b026aa32805a/computations/support/cp397-marked-right-period-gates.js
[G2760]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fc95bdc186838df0208dbb44fd45f0679b577fb5/research/condensed-witt/composite-width-four-face-repair.md
[G2740]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f8293a4b0b66aee8610de0e1e3d04712f3959f40/research/intrinsic-comparison/cp397-nine-digit-parity-selector.md
[c2740]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f8293a4b0b66aee8610de0e1e3d04712f3959f40/computations/support/cp397-nine-digit-parity-selector.js
[G2730]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/55341f04932949c8f7caa9d0c75264e0079de6c4/research/intrinsic-comparison/cp397-three-digit-selector-obstruction.md
[c2730]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/55341f04932949c8f7caa9d0c75264e0079de6c4/computations/support/cp397-three-digit-selector-obstruction.js
[G2720]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b1884bbec4dd2d6b9a4f905ea21c5ab1bd2a746/research/intrinsic-comparison/cp397-finite-cross-recompletion.md
[c2720]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b1884bbec4dd2d6b9a4f905ea21c5ab1bd2a746/computations/support/cp397-finite-cross-recompletion.js
[walsh]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6facba095e91b8d52c78917501f200bd54d3c1cc/research/intrinsic-comparison/cp397-phase-conditioned-walsh-gram.md
[grid]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6facba095e91b8d52c78917501f200bd54d3c1cc/research/intrinsic-comparison/cp397-native-relative-log-grid.md
[lower]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6facba095e91b8d52c78917501f200bd54d3c1cc/research/intrinsic-comparison/cp397-preassigned-lower-tags-and-transport.md
[move]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/MoveDigits.lean#L209-L227
[periodic]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L174
[sample]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Probability/SampleSpace.lean#L13-L48
[entropy]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L150-L161
[norm]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L385-L400
[inner]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L465-L469
[G2820]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/312513213298af333677a3e0ce7e4717aad5d966/research/intrinsic-comparison/cp397-integral-riesz-anchors.md
[G2850]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/49ca8f4f714abce3ea664c87df5343ebab2590b9/research/intrinsic-comparison/gaussian-normalized-mixture.md
[G2860]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/271ba823dc39e6148cfe9f5f09190c4d71dd8776/research/intrinsic-comparison/gaussian-rank-tail-calibration.md
