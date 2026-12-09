# CP-057 / CB58–59 — Weighted cyclotomic abundance and mixed saturation beyond diagonal lattices

**Scope:** D/main, F0.5c. New deductions on the actual local arithmetic inputs of CB47–49, CB53–54, GT24 and AP70, and on A27's actual reference cocycle. The weighted selection is conditional on the cited Coleman and local comparison inputs, as in CP-056. No uniform estimate at every prime, no new global period comparison or independent degree lower bound.

## CB58. Depth-weighted averaging extends the effective cutoff and retains quantitative abundance

Use exactly the actual band [L,2L] of even weights and the cutoff K_* of AP20, with L tending to infinity. Retain the depths d'_p of the given arithmetic fiber; put d'_p=0 at inactive primes. Their sum weighted by log p is <=3h. The prime set below may depend on the fiber through its active depths, but **the selected family of weights is a single common family**.

For odd p, CB53 gives the exact raw bottom order j_{p,k}, including infinity for zero, as the valuation of the alternating-measure moment plus 1+v_p(k) on the trivial tame branch. Let R=max(4,ceil(log_2 L)), N_p=(6R+9)p. CB54's nonzero negative anchor and restricted Weierstrass preparation show that the number of even k in [L,2L] at which the scalar moment has valuation >=N_p (including zero) is at most
\[
 3pL/p^R+3p(p-1).
\]
We use the same estimate, not an independence or randomness assumption for the Bernoulli irregularities. Let W be the set of all even weights of this band, n=|W|=L/2+O(1). The exceptional fraction per prime p is thus O(p^{1-R}+p^2/L), with an absolute constant for large L.

### Weighted rather than simultaneous deletion

Set
\[
 B=\left\lfloor \frac{\sqrt L}{\log L}\right\rfloor
\]
for sufficiently large L. This is larger than the previous L^(1/4) cutoff. For each k in W let
\[
 W_{\rm bad}(k)=
 \sum_{\substack{p\le B,\ p\ {\rm odd,active}\\
                  v_p(F_p(k))\ge N_p}} d'_p\log p .
\]
This deliberately charges every exceptional scalar at its *whole actual depth*, regardless of whether the bottom vanishes. Averaging over W and interchanging finite sums gives
\[
 n^{-1}\sum_{k\in W}W_{\rm bad}(k)
 \ll (3^{1-R}+B^2/L)\sum_{p\le B}d'_p\log p
 \ll h/(\log L)^2 .
\]
Therefore deletion of the weights with W_bad(k)>h/log L discards only O(1/log L) of W, by Markov's inequality. This is the new use of the fiber's weighted depth budget. In contrast with CB54, it does not demand that every retained weight be nonexceptional at every controlled prime.

On a retained weight, the contribution of the bad primes to the truncated raw mass is <=W_bad(k). At the other primes up to B, use the actual Coleman order formula, so that
\[
 \sum_{\substack{p\le B\\v_p(F_p(k))<N_p}}
 j_{p,k}\log p
 \ll R B^2\log(2+B)+B\log(2+B)+\log(2L).
\]
Indeed use N_p for the scalar contribution, B log(2+B) for the trivial-branch indicators, and sum v_p(k) log p<=log k for their remaining valuations. The dyadic raw order is zero. Thus, for the single common subfamily of relative size 1-O(1/log L),
\[
 \boxed{\quad\sum_{p\le B,\ p\ {\rm active}}
      \min(j_{p,k},d'_p)\log p
         \ll L+h/\log L=o(h).\quad}                        \tag{58.1}
\]
The bound uses even the sum over all primes <=B and hence bounds the subset of CB47's residual mass, including the weight-dependent exceptional normalization primes in that subset. For arbitrary B=o(sqrt L) and threshold tau h the same argument gives a deleted fraction O((3^{1-R}+B^2/L)/tau), and retained small-prime raw mass at most tau h+O(R B^2 log(2+B)+B log(2+B)+log(2L)). This states the exact tradeoff. It is effective in finite arithmetic using A143 or CB53's compressed alternating sums at precision N_p; no uniform polynomial-time complexity in h is claimed.

This improves the *per-weight* range of controlled primes, not the original CB54 stronger simultaneous absence of exceptional values at p<=L^(1/4), which remains useful when the **sum over all weights** must be o(h). Summing the h/log L term of (58.1) over O(L) weights does not give o(h). We therefore do not replace CB54 in arguments requiring its stronger summed budget.

## Abundance at a prescribed epsilon-height tolerance

The depth-window choice of CB45 can retain a fixed positive fraction of the original full cutoff when one asks for a prescribed positive error tolerance instead of a single asymptotic o(h) estimate.

Given fixed A>=2 and N>=1 integers, let q=2(A+1) and choose an even L_0 comparable to K_*/(2 q^(N-1)), rounded down so that 2 q^(N-1)L_0<=K_*. For sufficiently large K_*, L_0>=K_*/(4 q^(N-1)). Set L_j=q^j L_0 for 0<=j<N. The middle windows L_j/2<d'_p<A L_j are disjoint, since L_(j+1)/2=(A+1)L_j>A L_j. At least one window has weighted depth mass <=3h/N. Select that single L=L_j and retain the whole even band [L,2L] before applying (58.1).

By the proof of CB47.4 (with these A,N, not requiring their particular earlier slowly varying choice), the active-place inverse budget including the AP70 mixed saturation is at most
\[
 C(h/N+h/A+k^2\log(2+k)+\log(2+h)+\sqrt{1+h})
       +2 {\cal J}_{k,L,A}.
\]
Remove the small-prime contribution to the last mass using (58.1). Consequently for every fixed epsilon>0, by choosing A,N sufficiently large in terms of epsilon and then taking h sufficiently large, there is a common family of at least c_epsilon K_* weights, c_epsilon>0, with
\[
 B^-_{k,\mathrm{act,mix}}\le
       \epsilon h+C_\epsilon+
       2{\cal J}_{k,L,A}(p>B).                              \tag{58.2}
\]
Here the final mass is exactly the still-uncontrolled truncated residual from primes beyond B; C_epsilon absorbs finite small heights if needed, not any unknown remaining mass. The full actual metric of CB46 holds on this family. Its real shortness, determinant comparison, carrying index, and rank refer to those actual retained lines. Thus a proof scheme asking for a fixed positive proportion of the original retained rank need not lose that proportion **at the prescribed epsilon tolerance**, as far as the controlled inverse contributions go. A lower-bound theorem must still apply to this selected family and an independently defined target; no abundance of a global detector is inferred from local estimates.

Alternatively one may want a single family with a genuinely o(h) ordinary inverse term while keeping much more than the sqrt(K_*) worst-case band scale. Take
\[
 A=N=\left\lfloor\sqrt{\log K_*/\log\log K_*}\right\rfloor
\]
for large K_* (increase to 2 if needed), and use the same construction. Then
\[
 L\ \ge\ K_*\exp\{-O(\sqrt{\log K_*\log\log K_*})\},
\]
and the number of selected even weights is asymptotic to L/2. The controlled ordinary inverse error is O(h sqrt(log log K_*/log K_*))+o(h) per weight, plus the remaining residual. This is K_*^(1-o(1)) rank but need not have a fixed positive proportion of the original rank. The distinction matters for AP4.

All these selections preserve possible zero odd-prime bottoms in the unbounded residual, rather than assuming a uniform nonvanishing theorem. They do not prove an estimate beyond nearly sqrt(L), nor a bound on the actual global comparison or its independent real norm. In particular at the logistic benchmark scale sqrt(h)/log h, the displayed ordinary epsilon-height or o(h) bounds need not be smaller than the guaranteed deficit; see CB55–56.

## CB59. Audit and extension of A140: exact mixed saturation when the Kummer and valuation divisibilities match

Pin A27 at ac86eb6ca96ab92289cc2d7e1480fdd0460718cb, [checkpoint](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ac86eb6ca96ab92289cc2d7e1480fdd0460718cb/checkpoints/F0-5c-A27-gauge-traces-mixed-powering.md). A140 uses a pure-power Tate parameter and the high-power diagonal lattice. Its argument for the **additional mixed saturation** does not need diagonalization. We retain all its good-normalization odd-prime hypotheses, the actual AP42a moment decomposition, modern rational AP63/A130 periods and GT24 absolute lifting. In particular p>k+2, k>=4 even, D_k and the scalar factors alpha,beta,psi_0,u are p-units; no statement at the exceptional primes is inferred here. The pure lattice and all local cohomology lattices are the actual ones, not parameter-coordinate cubes.

Let q=t^2, d=v_p(t)>0, a=v_p(d), and suppose
\[
             t\in(\mathbb Q_p^\times)^{p^a}.                \tag{59.1}
\]
Equivalently, writing t=p^d v with v a unit, its principal-unit part has log in p^{a+1}Z_p (for odd p); the Teichmuller unit has a p^a-th root automatically. This is exactly matching Kummer and valuation divisibility. It includes a=0, and all t=p^d at these primes, including d=p well below the previous diagonal regime. It is not implied by a lower bound on contact depth alone.

Use A140's actual reference R with monomial cocycle
\[
 R(g)_j=\binom{k+1}{j+1}2^j c_t(g)^{j+1}/(k+1),
 \qquad 0\le j\le k ,
\]
where c_t is the actual Kummer cocycle of t in the compatible root basis. By (59.1) choose coherent roots giving c_t divisible by p^a as a cocycle. Since p>k+2, R/d is an actual integral cocycle with projected valuation one. Put m_0=R/d. In the actual valuation extension lattice Lambda of CB49, this is a valuation splitting; no diagonalization of its zero-valuation sublattice L is needed.

Write X,Z,H=X-r_p Z for the actual CB39 directions, s=ord_L H and b=ord_{Lquot}(bar Z), with Lquot the quotient by the saturated H-line. Here s,b are nonnegative in the stated good normalization, and the independence of the directions is AP65. AP42a gives
\[
 \eta=R+\beta C_{p,k}+S_{\rm an},\quad
 Z=\psi_0 C_{p,k}+Z_{\rm an}.
\]
Both S_an and Z_an have positive series beginning at t^2, since the odd moving terms cancel in the sums (AP42b). At these good primes all their actual Hodge parameters have valuation >=2d: the leading exponent is at least two and the denominator bound for n^{j+1} in the series is strict for p>k+2. The scalar normalizations are units or integral. Therefore by GT24's **absolute actual cube inclusion** at these primes,
\[
 S_{\rm an},Z_{\rm an}\in p^{2d-(2k+1)} L .
\]
If a>=1, then d>=p^a and p>=k+3, so 2d-(2k+1)>=a. Hence
\[
 \eta_0:=\eta-dm_0\equiv(\beta/\psi_0) Z\pmod{p^a L}.
\]
For a=0, the same statement holds because all of eta, R, Z are integral in the good-normalization range, and the difference has projected valuation zero. No finite order of the bottom C_{p,k} is used here, so zero bottoms and critical cancellation remain allowed.

CB49's actual cyclic enlargement formula now gives, **exactly**,
\[
 \begin{split}
 L^{\rm mix}&=L^{\rm quot}+\mathbb Z_p(\bar Z/d),\\
 e&=\max(0,a-b),\qquad b^{\rm mix}=\max(a,b),\\
 \operatorname{ord}_{\wedge^2\Lambda}(\eta\wedge H)
       &=s+\min(a,b),\\
 \operatorname{ord}_{\wedge^3\Lambda}(\eta\wedge H\wedge Z)
       &=s+a+b .
 \end{split}                                                \tag{59.2}
\]
Indeed the added vector is a unit multiple of bar Z/d modulo the old quotient. To compute the plane order, extend the primitive H/p^s to a basis of L and use the valuation splitting m_0 of Lambda. The other column has valuation component d and projected Lquot component eta_0 of order whose minimum with a is min(a,b). The triple formula follows by expansion along the valuation component d. These are actual image-lattice identities, not mere equality of covolumes.

This verifies the key A140 mixed-order mechanism and extends it to all good-normalization parameters satisfying (59.1), without the high-power diagonal theorem. The exact numerical computation of b in A140's original examples still uses AP66.4 and the proved high-power lattice. At the three anchors p=11,13,37, k=4, t=p^(p^5), CB53 independently gives raw bottom orders 0,0,1. Hence b=1,1,2 by the actual diagonal result and a=5, e=4,4,3, b_mix=5,5,5, agreeing with A140. The finite scalar computations are checks on CB53, not a new local field-splitting computation. When the principal unit does not satisfy (59.1), R/d need not be integral; (59.2) is not asserted and the true A138/CB49 joint test is needed.

### Review of A27's other interfaces

A142's weight-four full marked powering-edge leading-minor argument was checked algebraically on its stated good normalization: after the indicated column subtraction, the nonconstant fifth column begins in degree 4, the two powered columns contribute the unique minimal row pair {3,4}, and the remaining unit ratios 1,2^{-j},2^{-2j} give a nonzero Vandermonde on rows 0,1,2. The two affine-in-bottom determinant orders (7+3m)d+6a and (7+m)d+6a follow as stated; the other two bottom-source terms have strictly larger orders by the displayed inequalities. This yields the at-most-one-critical-power test, not a general all-adjacent-edge theorem. The actual integral cohomology/path statement retains its specified connecting columns and top saturation costs. Nothing here proves a uniform global determinant or real comparison, or extends that rank calculation to all weights.

A139's actual relative-prism middle projector and extraordinary gauge trace are important constructive inputs for C/A/E. Their proof uses the named Kipp and Tang theorem inputs at the specified scopes. No independent full audit of those comparison functors is claimed here; in particular the extraordinary-to-ordinary proper comparison with orientation, the non-strict theta norm chart, and generic-zero support are open. The [2]-isogeny scalar full-marked transfer has the stated factor 2^k (16*2^k via the chosen original-stage positive-bottom traces); neither its bounded factor nor the proper abelian projector is a full integral relative semiabelian filtered comparison. Retain the original augmentation residue and pure Frobenius source ideal.

**Verification and limits:** check_logistic_compensation.js verifies the elementary inequality 2p^a-(2k+1)>=a in the tested good-prime ranges, the anchor residues, the strict leading-order edge inequalities, and depth-window disjointness. These are exact finite checks, not independent computations of the whole local cohomology or comparison theorems. The general radical splitting driver remains unverified unless actually executed. No new uniform larger-prime residual theorem beyond (58.1), no relaxed global Selmer lift, no independent lower bound, AP4 or RAG promotion.
