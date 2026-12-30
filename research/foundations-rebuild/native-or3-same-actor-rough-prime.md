# A nonzero rough-prime term on the same CP397 launch actor

The [unchanged split launch](native-or3-split-launch-same-tape.md) has all of its original profile bands below the cutoff \(Q\); its rough Artin term is zero. This note preserves the *actual* Gaussian actor \(V\), both original tags and their reads, and both records \(E,Z\), but changes the placement of the high digit windows. The resulting rough-prime test uses that very \(V\), not a newly sampled vector.

## Parameters and actual source objects

Retain \(Q=5764817,\ R=7^8,\ r=4608,\ \ell=5,\ n_0=n_1=2\), the two sheets \((\mathrm{id},\mathrm{conj})\), the old entire translation menu through \(2^r\), and the height-ball house bound. Use the inert rational prime
\[
 p=5764903>Q,\qquad p\equiv3\pmod4,
\]
and scales \(s_0=1,\ s_1=p/4\). Take \(w=24\) for the local test only. Its hypotheses hold:
\[
  2\ell s_1=\tfrac52p<2^{24},\qquad
  (n_0+n_1)(w+2)=104\le r,\qquad
  p^{2(n_0+n_1)(w+1)}=p^{200}<2^{4608}.
\]
The last inequality follows from \(p<2^{23}\), so the exact full Gaussian residue law needed for the rough probe is already in the **old** menu. \(V\) still factors through the actual \((E,Z)\). The original split residues, the entire \(Q^r\) translation cap, the old ordered \(7^8\) tape and its two marks are unchanged pointwise.

The original \(W\) has the same two uniform split digit labels \(E\). On the widened profile it is still full-norm: each sheet has the two unaltered ratio-five windows on the first two positions, and positive rescaling of the window endpoints leaves their log widths unchanged. The source full-norm/absorption proof thus still applies to the actual \(V=U+Q^rW\), with the same actual \(E,Z\). The two separately placed digit rays have squared norm \(2\log5\) and vanishing generic cross pairing; their comparison by a single scale to the old \(3I_2\) ray Gram is unchanged. The second digit point itself is not the former scale-10 point.

## Exact ordered rough term

At the unique prime over \(p\) of \(\mathbf Q(i)\), arithmetic Frobenius swaps the two sheets. Its first power sees the ordered high-to-low term. At \(\mu>0\) the low two-step count is
\[
       c(\mu)=\mathbf1_{(1,5]}(\mu)+\mathbf1_{(9/8,45/8]}(\mu).
\]
In this term the scaled high factor reads \(c(p\mu/s_1)=c(4\mu)\). The exact count correlation is
\[
     \int c(\mu)c(4\mu)\,d\mu
        =2(1/8)+4(1/8)+2(5/32)=17/16 .
\]
The corresponding trapezoid correlation is \(1/16+1/8+5/64=17/64\) by integrating its rising ramp on \((1,9/8]\), constant part through \(5/4\), and falling scaled ramp through \(45/32\). Thus the raw ordered Artin summand is \((17/32)\log p\), including \(\log N\mathfrak p=2\log p\); after the source factor \(1/[\mathbf Q(i):\mathbf Q]\) it is \((17/64)\log p\). This is separate from the count-based local lower. Other orders do not contribute at this \(p\), and higher powers of \(p\) are above the bands.

The [local rough-prime lemma](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/HeightLowerBound/Main.lean#L59-L100) takes the actual probe \(u=\zeta(\mathrm{digitStaircase}(\mathrm{count},r),V)\). With the old uniform menu and factorization it gives
\[
    \beta_{\mathfrak p}(y_0,u)+\beta_{\mathfrak p}(y_1^{s_1},u)
    +\beta_{\mathfrak p}(\operatorname{Info}Z,u)
    -\beta_{\mathfrak p}(\operatorname{Info}(E,Z),u)
                  \ \ge\ 17/16 .
\]
The source weight of this inert place is \(\log p\). This verifies a nonzero **local net on the same actor**. A positive numerical overlap without this modulus and same-record dependence would not verify the assertion.

## Both sides of the finite lower-gain roster

The same \(V\) covers **every** nonzero rough term of the displayed ladder, not just the exhibited prime. For any rational \(P>Q\), split Frobenius stays within each sheet, whose support ratio is at most \(45/8\), so produces no term. Inert \(P\) swaps the sheets; only first powers in the high-to-low order survive, and then only for \(Q<P<45p/32<2^{23}\). Each of their required full Gaussian moduli \(P^{200}\) is already in the old menu. Places with zero gain can take the zero probe.

At both places over the boundary prime \(Q\), the [separate boundary lemma](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/HeightLowerBound/Main.lean#L103-L133) uses the **same widened digit points**, the actual \(Q^r\) record factoring through \(Z\), and the actual probe \(r2^{24}\operatorname{Info}(V\bmod Q^r)\) using both coordinates. Each separated profile lies in its own allowed \(Q\)-window. The count coefficient there is \((4606)(17/2)(1+p/4)\), and the two normalized weights sum to \(\log Q\). This is the complete one-fixture roster of local lower gains. It does not use a single combined \(Q\)-window after widening, and does not provide the charged upper.

## Scope

The proof uses the local bound on \(r\), not the separate stronger quadratic condition in the global index theorem. At \(w=24\) that condition would require \(r\ge5000\); the old \(r=4608\) does not satisfy it. The charged near-height upper on this profile is also not supplied. The old coordinates and two-dimensional Gram remain, but the full anchored physical Gram and the prescribed original cross-placement have not been identified with the new source window. There is no global rough-prime comparison, Witt-chain transport, or effective abc result.

The standard upper package cannot be repaired just by increasing these counts while leaving the exact absorbed data in place. The identity \(\zeta(V)\mathbin{\dot+}\operatorname{Info}Z=\operatorname{Info}(E,Z)\) with the same independent \(E,Z\) fixes \(\|\zeta(V)\|^2=H(E)=4\log5\), by the cone distance to a summand and the information pairing. Full norm for ratio-five indicators gives one \(\log5\) per unit window of the count. If both sheets still have counts above one, this forces precisely \((2,2)\). The [standard sufficient upper theorem](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/CastelnuovoSeveri.lean#L35-L46) then requires \(w^2\le z/2\le\log2\), incompatible with the width of the ladder. This is a restriction on preserving the exact existing absorption and then applying that sufficient theorem. It does not rule out a direct near-height estimate or a new refactorization that keeps the original marks. The exact finite launch and held-out packed-cap obstruction are unaffected.

The integer primality and inequalities were independently replayed by trial division through 2401 and exact arithmetic. The profile correlations and source hypotheses received two independent mathematical passes. No Lean compilation.
