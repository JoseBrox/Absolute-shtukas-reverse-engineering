# The actual CP-222 parity mark detects noncoprime branch loss

This switches from a scalar test equation to the **named** low-spectator parity line and its coordinate projections in the sixteen-letter split tensor. The marks are those in [CP-222, §1, pinned at 57afd5b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/57afd5b771879663576a6c557e4436dba879fc8d/research/intrinsic-comparison/native-anchor-structural-gate.md#L7-L16). This is a two-direction Cartesian root chart with literal crossed tensor comparisons. The issue is the passage to one generic branch, not the already-proved one-root unit-anchor criterion. Neither closure of all six physical frames under projectors nor a source-weighted Beal theorem is asserted.

## 1. The labeled test and its true branch kernel

Let \(A=\mathbf Z_p\), \(B=A[z]/(z^N-p)\), and
\[
 S=B[x,y]/(x^{dM}-z,y^{dL}-z),\qquad
 d\ge2,\quad (M,L)=1,\quad 0\le a<d.
\]
Write \(X=x^M,\ Y=y^L\), so \(X^d=Y^d=z\). Put
\(Q=dMLN\) and \(T=S/(X-Y)\). The indicated branch is
\[
 T=A[w^L,w^M]\subset\bar T=A[w]/(w^Q-p),\qquad x=w^L,\quad y=w^M.
\]
Indeed the monic presentation of \(S/(X-Y)\), first in \(x\) then in \(y\), is \(A\)-free of rank \(Q\); the image has this rank since its fraction field contains \(w\) by Bézout. The branch is generically a direct factor: over the fraction field of \(B[x]\), the factor \(y^L-X\) is disjoint from its complementary factor in \(y^{dL}-X^d\), which evaluates to \(dX^{d-1}\) there.

In the ordinary labeled bit tensor write \(e_b\) for the word \(b\in\{0,1\}^4\). Take the shared actual native tensor with basis
\[
 u_b=x^{-aM b_1}y^{-aL b_2}e_b.
\]
Each bit has its own actual two-word module, and all crossed product comparisons are the literal multiplication of the four factors. With the root bidegrees \(\deg x=(1,0),\deg y=(0,1)\) modulo \(dM,dL\), the \(e_b\) are invariant. On the zero-center one-particle corner of edge \(12\) and fixed low spectators, CP-222's sum of the *same two labeled invariant words* is
\[
 e_{1000}+e_{0100}=X^a u_{1000}+Y^a u_{0100}.
\]
The actual saturated parity mark \(H\) and its two coordinate projections are therefore
\[
 H=\ker\bigl((Y^a,-X^a):S^2\longrightarrow S\bigr),\qquad
 P_1(s,t)=s,\quad P_2(s,t)=t.
\]
The auxiliary kernel presentation takes values in the existing both-occupied word \(S u_{1100}\), so is degree zero: the row on the ordinary labeled words sends \(e_{1000}\) to \(e_{1100}\) and \(e_{0100}\) to \(-e_{1100}\). This is a presentation of the named parity line, not a new assumed structural isomorphism. The description as kernel is actual: after inverting \(p\) the two monomials are units and give exactly the stated ordinary parity line; the kernel is its intersection with the native chart. The same computation can be made on each of the four spectator words. On the full upper parity block the both-occupied line in each spectator copy is unchanged and contributes no excess.

For \(1\le a<d\), the exact second projected ideal of this kernel is
\[
 P_2 H=(Y^a,X^{d-a})S. \tag{1}
\]
To see this over \(S_0=B[X,Y]/(X^d-z,Y^d-z)\), reduce \(Y\)-multiplication modulo \(X^a\) in the free basis \(1,Y,\ldots,Y^{d-1}\) over \(B[X]/(X^d-z)\). The wrapped terms vanish modulo \(X^a\) and every unwrapped coefficient must vanish. This proves \(\{s:Y^as\in X^aS_0\}=(X^a,Y^{d-a})S_0\); exchange the two variables to obtain (1). The full \(S\) is free over \(S_0\) on \(x^i y^j\), \(0\le i<M,\,0\le j<L\), so the same computation base-changes exactly.

Write \(D=ML\min(a,d-a)\). On the branch, \(X=Y=w^{ML}\); the recomputed saturated parity mark is the entire diagonal \(T(1,1)\), but the image of the original actual mark is just \(w^D T(1,1)\), by (1). Both named coordinate projections detect the *same* entire defect. Equivalently it is the excess in the genuine primitive output test using that one coordinate projector, or constraining the sum of the actual parity line and the other coordinate line to land in the kept coordinate:
\[
 \frac{H_T}{\operatorname{im}(H\otimes_S T\to T^2)}
 \cong T/w^D T
 \cong \operatorname{Tor}_1^S\bigl(S/(X^a,Y^a),T\bigr). \tag{2}
\]
For the Tor identity use the two short exact sequences through \(J=(X^a,Y^a)\): the kernel of \(S^2\otimes T\to J\otimes T\) is precisely the inherited image, and \(\ker(J\otimes T\to T)\) is \(\operatorname{Tor}_1^S(S/J,T)\). Work with the true kernel before any reduction. At \(a=0\) the initial line already has its two unit projections and there is no defect.

This uses the actual CP-222 kernel and both actual coordinate readings, not an arbitrary shifted scalar introduced as a new comparison. Each reading is integral, but the pre-branch maps need not be native split/unit, as CP-222 explicitly distinguishes. If one requires both to be native unit-Smith *before* making this comparison, this example with \(a>0\) is excluded.

## 2. Exact elementary profiles and the sharp price ratio

Use \(a_*= \min(a,d-a)\). The two-generator semigroup \(\langle M,L\rangle\) has conductor \(c=(M-1)(L-1)\) and genus \(g=c/2\), including the normal case \(M=1\) or \(L=1\). For instance the Apéry representatives modulo \(M\) are \(jL\) for \(0\le j<M\) in permuted residue order; their maximal and summed excess gives these two formulas. Thus \(\ell_A(\bar T/T)=g\). Multiplication by \(w^D\) gives \(\ell_A(T/w^D T)=D\), by comparing with \(w^D\bar T\subset\bar T\) and cancelling the two copies of the normalization index. The direct composite quotient \(\bar T/w^D T\) has length \(D+g\).

In all three quotients every nontrivial base Smith entry is exactly \(p\). Indeed \(Q-D\ge c\), since \(d\ge2\), \(a_*\le d/2\) and \(c<ML\). Hence \(p\bar T=w^Q\bar T\subset w^D T\). For an explicit diagonal form, use the least semigroup representatives \(s_j\equiv j\bmod Q\): the old-branch comparison to \(T\) has exponents
\((D+s_j-s_{(j+D)\bmod Q})/Q\), while that to \(\bar T\) has exponents \(\lfloor(D+s_j)/Q\rfloor\). This gives respectively \(D\) and \(D+g\) entries \(p\) in rank \(Q\).

Normalize by the **rank \(Q\) of the actual selected output** and multiply by \(\log p\). The parity/Tor charge \(\tau\) and the selected scalar normalization charge \(\alpha\) are
\[
 \tau=\frac{a_*}{dN}\log p,\qquad
 \alpha=\frac{(1-1/M)(1-1/L)}{2dN}\log p.
\]
If \(a>0\), the sharp uniform inequality is \(\alpha<\tau/2\). The ratio approaches \(1/2\) with \(a=1,\ M=k,\ L=k+1\). There is no reverse bound: \(M=L=1\) gives zero normalization and positive Tor. The local direct composite price is exactly \(\tau+\alpha<3\tau/2\), with optimal constant \(3/2\). These comparisons are for one labeled center corner; four spectator copies multiply the corresponding unnormalized parity lengths by four.

## 3. Literal composable refinements and the joint prime tail

Keep the initial \(B\) at the given prime. Refine the two relative root orders \(m=dM,n=dL\) to multiples \(m'=rm,n'=sn\), with \(x\mapsto x'^{\,r}, y\mapsto y'^{\,s}\). The entire Cartesian order is finite free over the old order by the two respective monic equations, and the displayed native words, row and readings are inherited literally. Thus \(H\) itself base changes exactly at this step, *before* selecting branches. If \(d'=\gcd(m',n')=\delta d\), the inherited exponent is \(a'=\delta a\): \(a'M'=raM\), \(a'L'=saL\). The selected branch maps compose with \(w\mapsto w'^{\,Q'/Q}\), because \(w^L,w^M\) map to the required two monomials. The branch discrepancy scales by
\[
 D'=(Q'/Q)D,\qquad \tau'=\tau.
\]
These statements hold for arbitrary multipliers, not merely when \(d'=d\) or for coprime multipliers. Normalization need not persist: refining both root orders to their lcm leaves \(Q\) fixed but changes \(T\) to \(\bar T\). For \(m=4,n=6,N=1,a=1\), the two lengths \(D,g\) are \(6,1\); on refining to \(m'=n'=12\), they are \(6,0\). The original full Cartesian mark is still inherited exactly. In contrast the selected branch order is enlarged, so this is *not* an example of literal inheritance after branch projection at every mark.

Consequently, in any nested family of prime profiles, assume each prime with nonzero normalization charge has the above actual nonzero parity witness from the time it is first charged, and that subsequent maps are the indicated literal refinements. Primes without a witness and without normalization charge contribute nothing for these two terms. If the summed displayed charges are bounded uniformly over stages, the prime tails of both charges tend uniformly to zero: \(\tau_p\) is persistent on each activated prime, so \(\sum_p\tau_p<\infty\) by taking finite sets and a sufficiently late simultaneous stage; \(\alpha_p<\tau_p/2\). Depth tails vanish identically past layer one by the exact profiles. This is tightness, not a statement that varying \(\alpha_p\) converges locally.

The requirement that a normalization charge be accompanied by the marked witness cannot be discarded. Use \(N=1\) and at every prime the actual equal-shift parity \(a=0\). Initially both roots have order one. At one new prime \(p\) per stage, pass to \((m,n)=(2d_p,3d_p)\), \(d_p=\max(2,\lceil\log p\rceil)\), and at the next stage refine that prime to \((6d_p,6d_p)\). All maps and actual marks are literal, with zero Tor; only the currently active prime has nonzero normalization charge, equal to \(\log p/(6d_p)\). The summed normalization is bounded but its prime tails are not tight. This is an explicit family of local stages, not a construction of a global project object using these charts. Normalizing by the entire Cartesian source rank \(dQ\) instead of the selected rank \(Q\) would divide \(\tau\) by \(d\); the proved persistence is specific to the displayed selected output normalization.

## 4. The unequal-grade adversarial case: positive marked Tor need not price normalization

The equal-grade-on-the-selected-branch assumption in the sharp bound is essential, even when **both** physical grades move and the actual marked Tor is strictly positive. In the same rank-sixteen tensor, take the first two shifts to be \(x\) and \(y\), not \(X^a\) and \(Y^a\). Fix \(M=k,L=k+1,\ k\ge2,\ d\ge2\); put \(G=d k(k+1)\). The labeled parity kernel now has row \((y,-x)\). Over the full Cartesian order the same wrapped-term argument, this time with \(x^m=y^n=z\), gives \(P_2H=(y,x^{m-1})S\). Its branch image is
\[
 I=(w^k,w^{G-k-1})T=w^kT,
\]
since \(G-2k-1\) is at least the conductor \(k(k-1)\). On the tracked branch the recomputed mark has first coordinate \(w\) times the second, so the true second output is \(J_1=T\cap w^{-1}T\). In \(\Sigma=\langle k,k+1\rangle\), write \(v=qk+b,\ 0\le b<k\). Then \(v\in\Sigma\) iff \(q\ge b\). Requiring additionally \(v+1\in\Sigma\) means \(q\ge b+1\) if \(b<k-1\), with no extra condition if \(b=k-1\). Thus
\[
 J_1=(w^k,w^{k^2-1})T.
\]
The second generator differs from the first by the largest gap \(k^2-k-1\). Hence \(J_1/w^kT\) has exactly one base first-layer class: the extra monomial survives, and every positive semigroup increment makes its shifted exponent at least the conductor. In particular the ratio \(\alpha/\tau\) is now exactly \(k(k-1)/2\), unbounded as \(k\) increases. Refining both root orders to \(G\) gives the same generic branch field and ambient rank \(Q=GN\), but normalizes the selected branch. The source exponents on the kept branch are still \(k+1,k\); the true second output is now the entire normal order and the old branch image from the new full Cartesian mark is still \(w^k\bar T\) by the wrapped-term formula. The exact Tor length jumps from \(1\) to \(k\), while \(\alpha\) drops to zero. This is a strict full Cartesian refinement, not a reset of the native parity or its readings.

There is also an honest local prime-tail counterexample if the initial move is a **graded restriction** rather than a strict extension of the old full native scalar module. Enumerate the primes \(p_j\), take \(N=1,\ d_j=\max(2,\lceil\log p_j\rceil)\) and \(k_j=2^j+1\). Start each prime at the invariant order \(A\) with the original marks. Activate \(p_j\) at stage \(j\) using the unequal-grade chart above with \(d_j,k_j\), then at the very next step perform the strict lcm catch-up. The activated Cartesian tensor and its named parity mark restrict in bidegree \((0,0)\) to the initial tensor and actual parity: the unique coefficient monomial of each needed grade is exactly the one recovering its invariant labeled word. Those zero-grade restrictions compose with the subsequent strict refinements because the original bidegrees embed. The primitive coordinate readings commute as well. Every nonzero normalization profile has positive marked Tor, and the normalized Tor mass at this prime is at most \(\log p_j/(d_j(k_j+1))\le 1/(k_j+1)\) over all stages. Its sum is uniformly tight, whereas the sole active normalization charge \((k_j-1)\log p_j/[2d_j(k_j+1)]\) stays bounded away from zero as \(j\to\infty\). No claim is made that the equal initial word grades extend by full flat native base change at the activation step: it is the invariant-coefficient restriction that is literal there.

### A strict Cartesian mixed-prime boundary with persistent, positive Tor

One can avoid the weaker invariant-only activation if one allows all primes initially to carry a summable family of local nontrivial marks. At one prime let \(L=k+1\), and take the following three orders and actual bit shifts, with the same naming of both roots at consecutive charts:
\[
\begin{array}{c|c|c|c}
 & (m,n)&\text{two native positive factors}
     & (\,\ell_A(\text{marked Tor}),\;\ell_A(\bar T/T)\,)\\\hline
\text{initial}&(dk,d)&x,\;y&(1,0)\\
\text{active}&(dk,dL)&x,\;y^L&(L,k(k-1)/2)\\
\text{catch-up}&(dkL,dkL)&x^L,\;y^{kL}&(L,0).
\end{array}
\]
Both comparisons are strict full Cartesian finite-free refinements. The same actual **first** parity projection tests the whole branch defect throughout. In the initial branch \(x=w_0,\ y=w_0^k\), the recomputed first output is \(T_0\) and the inherited first ideal is \(w_0T_0\). In the active branch \(x=w^L,\ y=w^k\), the recomputed first output is still \(T\) because the needed ratio \(w^{(k-1)L}\) belongs to \(T\); the inherited first ideal is \(w^LT\) by
\[
 (x,y^{dL-L})T=(w^L,w^{kL(d-1)})T=w^LT.
\]
The same equality holds in the normalized catch-up branch. Consequently the normalized Tor charge is **persistent and positive** at \(\log p/(dkN)\), but the active normalization charge exceeds it by the unbounded ratio \(k(k-1)/(2(k+1))\).

At every prime use the initial chart in this table to start. As above take \(N=1,\ k_j=2^j+1,\ d_j=\max(2,\lceil\log p_j\rceil)\), and at each stage activate exactly one fresh prime and catch up the immediately previous one. This time all arrows preserve the whole native tensor and parity by strict base change, at all primes. The marked Tor terms are positive and constant along the individual ladders and sum to at most \(\sum_j 1/k_j\). Selected normalization is nevertheless not prime-tight, since at each stage the active prime has charge \((k_j-1)\log p_j/[2d_j(k_j+1)]\). This is a family of local charts with summable initial marked charge, not a claim that the initial Cartesian charts are supported on finitely many primes. For an all-six-mark version, assign the first root shift to sites \(1,3\), the second to sites \(2,4\). With \(d\ge3\) even the largest combined word shift is strictly below the respective root order, so no carry is used. Each same-root edge has unit native projections after cancelling the shared monomial and has no defect. On each of the four cross edges, the shared spectator factor cancels from the two invariant parity summands; this leaves exactly the tested cross row in each spectator corner. Its two ordinary coordinate readings retain the same entire excess as one another, since either reads the generic graph injectively. Both-occupied summands remain unchanged. Therefore the sum over these actual six edge marks and their named coordinate tests is bounded by a fixed multiplicity of the tracked charge, and still cannot control the selected normalization tails. No all-unit ambient complements or physical crossing Gaussian constraints are asserted.

## 5. The discarded-branch conductor is a different price

The isolation ideal of this one branch in the full Cartesian algebra, as an ideal of \(T\), is
\[
 \mathfrak c = d\,w^{(d-1)ML}T.
\]
Indeed over the polynomial ring before dividing by \((Y-X)P(X,Y)=Y^d-X^d\), cancellation gives
\(\operatorname{Ann}_S(Y-X)=(P(X,Y))\), where \(P=\sum_{j=0}^{d-1}X^jY^{d-1-j}\). These are exactly the elements supported on the selected branch, because \(Y-X\) is generically invertible on all other factors. Its value on the selected branch is \(d w^{(d-1)ML}\). Thus the normalized isolation charge is
\[
 \frac{\ell_A(T/\mathfrak c)}{Q}\log p
 = \left(v_p(d)+\frac{d-1}{dN}\right)\log p .
\]
Before the scalar factor \(d\), the conductor quotient to \(T\) is elementary with \((d-1)ML\) nonunit entries; to \(\bar T\) the count is \((d-1)ML+g\). Indeed \(Q-(d-1)ML\ge ML>c\). Multiplication by \(d\) shifts every one of the \(Q\) base exponents by \(v_p(d)\). In particular for \(m=n=d\), refining both orders repeatedly by \(p\) keeps \(\alpha=0\), keeps \(\tau\) fixed, and makes the genuinely wild isolation depth unbounded. The sharp \(\alpha\)-versus-\(\tau\) result has no implication that one marked Tor test prices all discarded generic factors.

**Exact verification.** The accompanying Python/SymPy checker forms the literal two-root multiplication and branch-evaluation matrices over \(\mathbf Z\), computes the kernel-output using column HNF, then computes its Smith form in both the branch order and its normalization. It independently checks composition of scalar branch-evaluation and actual row matrices, plus the isolation Smith and depth. The proof uses these computations as cross-checks, not as evidence for an unrestricted finite search.

[Exact checker](../../computations/cp222_noncoprime_branch_marked_budget.py).
