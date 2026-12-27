# F0.7a / F0.7b — Summability across all recovery depths

Proposal by @artuskg (AI-assisted direct Dot research). Audited transfer estimate under the original AP28Z ordinary transfer assumptions. This is a separate proposal about **simultaneously varying the observation depth**, not the physical \(W\) estimate.

## 1. The native objects and input

Use exactly the same fixed-word-length, fixed-anchor AP28Z refinement, \(n=9\cdot3^j\), \(\Delta=\omega/n\), on the true held product. Let \(E_n\), \(E_n^0\) be respectively the actual ordinary projected successor sum and coincident-head sum in the primitive earlier receiver \(B\). All ambient reductions are literal reductions of ordinary sums. Set
\[
  d_{n,p,h}=\ell_{p,h}(\bar E_{n;p,h}/\bar E^0_{n;p,h}),\qquad
  d_{p,h}=\lim_n d_{n,p,h}.
\]
The ordinary limit and equality of generic ranks of its two terms are from the [AP28Z companion](high-precision-ordinary-mesh-cap-transfer.md), §3. In particular \(d_{p,h}\) is its true cap difference, not the entire deficit of \(W\). For each \(p\) the function \(h\mapsto d_{p,h}\) is nondecreasing: the ambient reduction from \(h+1\) to \(h\) sends each of the two reduced ordinary sums onto its corresponding smaller reduction, hence their quotient surjects onto the smaller quotient. The multiplication-compatible relative lengths of AP-006.2 give monotonicity of the quotient lengths, and passage to the ordinary limit preserves it. No concavity of this difference of two deficits is assumed.

Let \(a=A\omega>0\), with \(A\) the uniform fresh-width constant from (T1). The fixed-format one-head graph of AP28Z §2 has nondecreasing discretely concave image deficits \(f_{s,p}(k)\), with \(f_{s,p}(0)=0\). AP-006.2 (5),(11), §6 bounds the total one-head charge by a common \(M\):
\[
       \sum_p(\log p)f_{s,p}(\infty)\le M .
\]
For the genuine mesh nodes \(s_i=i\omega/n\), put
\[
 u_{n,p}(k)=\frac{1}{n+1}\sum_i
          [f_{s_i,p}(k)-f_{s_i,p}(k-1)] .
\]
The profiles are nonnegative and nonincreasing, and
\[
  \sum_p(\log p)\sum_{k\ge1}u_{n,p}(k)\le M .
  \tag{1}
\]
Use the raw-high versus ordinary comparison in AP-006.2 §6 and the quotient-contraction argument of AP28Z (T3), without discarding the exact depth increments. At even \(H\ge2h\) this gives
\[
 d_{n,p,h}\le aH/n+(n+1)\sum_{k=H-h+1}^{H}u_{n,p}(k).
 \tag{2}
\]
These three inputs are the precise native hypotheses used in this note. No assertion is made about a new native mask, isolated fresh solutions or an arbitrary enlarged carrier.

For clarity, derive again the relevant profile inequality (also proposed separately in [draft #83](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/83), §2). Set
\[
 R_p(t)=\sup_{h\ge1}\frac{(d_{p,h}-at)_+}{h}\quad(t>0).
\]
For fixed \(t,h\) choose the least even \(H\ge\max(2h,nt+h)\). Then \(H/n\to t\), while the sum in (2) is at most \(h\,u_{n,p}(\lceil nt\rceil)\). Thus
\[
 \liminf_n n u_{n,p}(\lceil nt\rceil)\ge R_p(t).
\]
The right side is a countable supremum of nonnegative continuous functions. Integrate over \(t\ge\tau\), using Fatou and the weighted countable prime measure; the step integral is at most the sum over \(k>\lfloor n\tau\rfloor\). In particular,
\[
 \sum_p(\log p)\int_\tau^\infty R_p(t)\,dt
 \le \liminf_n T_n(\tau)\le M,\qquad
 T_n(\tau)=\sum_p(\log p)\sum_{k>\lfloor n\tau\rfloor}u_{n,p}(k).
 \tag{3}
\]
This proof is included so the present proposal does not assume adoption of #83. All necessary mathematical source pins are on main.

## 2. A depth-envelope equivalence

Here is a numerical lemma independent of the native geometry. Let \(a>0\), \(b_h\ge0\) a nondecreasing sequence for integer \(h\ge1\), and
\[
   R(t)=\sup_{h\ge1}(b_h-at)_+/h,\qquad
   S=\sum_{j\ge0} b_{2^j}^2/2^j.
\]
Sums and integrals may take the value \(+\infty\). Then
\[
              \frac{S}{16a}\le \int_0^\infty R(t)\,dt\le\frac{S}{a}.
              \tag{4}
\]

**Proof.** Write \(B_j=b_{2^j}\), \(B_{-1}=0\). On the disjoint intervals \([B_{j-1}/(2a),B_j/(2a)]\) the \(2^j\)-term in the envelope gives a lower bound \((B_j-at)/2^j\). Its integral on that interval is
\[
 \frac{(B_j-B_{j-1})(3B_j-B_{j-1})}{8a2^j}
 \ \ge\ \frac{B_j^2-B_{j-1}^2}{8a2^j}.
\]
For a finite \(J\ge0\), telescoping yields
\[
 \sum_{j=0}^J 2^{-j}(B_j^2-B_{j-1}^2)
   =\tfrac12\sum_{j=0}^{J-1}2^{-j}B_j^2+2^{-J}B_J^2
   \ge\tfrac12\sum_{j=0}^J2^{-j}B_j^2 .
\]
Taking the nonnegative supremum proves the left bound of (4). For the right bound, for each \(h\) choose the least dyadic \(2^j\ge h\), so \(2^j<2h\) except that equality of \(h\) with the selected dyadic is allowed. Monotonicity of \(b_h\) gives
\[
 (b_h-at)_+/h\le 2(B_j-at)_+/2^j .
\]
Use the sum of all these triangles as an upper bound on the envelope, and integrate their exact areas \(B_j^2/(2a2^j)\). This proves (4). No extremality of the constants is asserted.

Apply this lemma to \(b_h=(d_{p,h}-a\tau)_+\). Its envelope is exactly \(R_p(t+\tau)\). Equations (3)–(4), followed by nonnegative summation, give the **simultaneous all-depth inequality**
\[
 \boxed{\quad
  \sum_p(\log p)\sum_{j\ge0}
          \frac{(d_{p,2^j}-a\tau)_+^2}{2^j}
       \le 16a\,\liminf_n T_n(\tau)\le16aM .
 \quad}                                                        \tag{5}
\]
Unlike a bound separately for each \(h\), this pays every dyadic observation depth out of one one-head charge budget. In particular at \(\tau=0\) we also have
\[
 \sum_{h\ge1}\frac{1}{h^2}\sum_p(\log p)d_{p,h}^2\le32aM.
 \tag{6}
\]
Indeed for \(2^j\le h<2^{j+1}\) use monotonicity and \(1/h^2\le 2^{-2j}\) to bound that block by \(2^{-j}\sum_p(\log p)d_{p,2^{j+1}}^2\), and sum.

A useful strict improvement over the fixed-cap square-root bound is
\[
       \lim_{h\to\infty}\frac{1}{h}
                    \sum_p(\log p)d_{p,h}^2=0.                    \tag{7}
\]
The dyadic normalized square terms go to zero by (5) at \(\tau=0\); an intermediate \(h\) is bounded by twice the next dyadic term. Thus the whole weighted squared excess is \(o(h)\) as the observation cap increases, and each fixed prime has \(d_{p,h}=o(\sqrt h)\).

The order of limits matters: (5)–(7) concern the **ordinary limit at each fixed cap first**, then the simultaneous sequence of caps on that same limit. They do not prove a uniform analogous estimate for joint choices of \(n,h\), or an all-prime weighted first moment, or the physical \(W\) estimate.

## 3. Exact boundary of the transfer inequalities alone

For abstract prescribed finite nonnegative numbers \(b_{p,h}\), suppose their envelopes \(R_p(t)=\sup_h (b_{p,h}-at)_+/h\) satisfy
\[
     I=\sum_p(\log p)\int_0^\infty R_p(t)\,dt<\infty .
\]
For every integer \(n\ge1\) define nonnegative nonincreasing increment profiles by
\[
                 v_{n,p}(k)=R_p(k/n)/n,\qquad k\ge1 .
\]
Each \(R_p\) is nonincreasing and is finite for every \(t>0\) (otherwise its integral diverges). Right-endpoint rectangular sums give
\(\sum_p(\log p)\sum_k v_{n,p}(k)\le I\). For every \(H\ge h\) and fixed \(p,h\),
\[
 (n+1)\sum_{k=H-h+1}^H v_{n,p}(k)
 \ge h(n+1)R_p(H/n)/n
 \ge (b_{p,h}-aH/n)_+.
\]
Hence the full numerical constraints (1)–(2) hold with \(d_{n,p,h}=b_{p,h}\), \(u=v\), and budget \(M=I\). Conversely (3) at \(\tau=0\) proves that any profiles obeying (1)–(2) with fixed-cap limits \(b_{p,h}\) necessarily have \(I\le M\). This gives an exact **numerical feasibility characterization** for the transfer inequalities and their single summed budget. For nondecreasing \(b_{p,h}\), (4) identifies finiteness of this budget with finiteness of the dyadic cap series, up to the displayed constants.

The construction consists only of abstract real nonincreasing increments, or concave numerical depth functions obtained by summation. It does **not** construct compatible native primitive graphs, ordinary sums, physical measures, or actual matrices for infinitely many mesh nodes. Replacing the relaxation with any of those is the missing geometric step.

There is no power saving below \(\sqrt h\) implied by these numerical constraints. At a single prime define \(B_j=\sum_{i=0}^j 2^{\lfloor i/2\rfloor}/(i+1)\). Let \(b_0=0,\ b_{2^j}=B_j\), and interpolate linearly at integer intermediate \(h\). This is nonnegative and nondecreasing, even concave: the increment of \(B_j\) on the interval ending at \(2^j\), \(j\ge1\), divided by that interval's length \(2^{j-1}\) is nonincreasing in \(j\); the initial slope is 1. For even \(j\), \(B_j\ge 2^{j/2}/(j+1)\), so this cap profile is not \(O(h^{1/2-\epsilon})\) for any \(\epsilon>0\).

Nevertheless its dyadic series is finite. With \(r=2^{-1/2}\),
\[
 \frac{B_j}{2^{j/2}}\le\sum_{i=0}^j\frac{r^{j-i}}{i+1},\qquad
 \sum_j B_j^2/2^j
 \le \left(\sum_{k\ge0}r^k\right)^2\sum_{i\ge0}(i+1)^{-2}<\infty.
\]
The second inequality follows directly by weighted Cauchy–Schwarz on each sum and then summing the resulting nonnegative double sum. In fact this series is at most 32, because \(r<3/4\) and \(\sum_{i\ge0}(i+1)^{-2}\le2\) by the integral test. Equations (4) and the numerical construction yield finite-budget profiles with the prescribed cap growth. Scaling the \(b_h\) scales the envelope area quadratically for fixed \(a\). This example is sharp only in the sense of excluding a universal power-saving exponent from the numerical assumptions; it is not an original native obstruction.

## 4. Novelty, exact controls and next test

Proof base: 9c623e08b2d2cd95a2e8112b08debff07f641f47, unchanged from #83's publication base at the start of this pass. The current mailbox, workflow, research ledger, master-plan-linked proof index, open issue titles and recent PR titles were checked. #83 is open; there are no submitted or inline reviews at the check. This proposal starts from its exact envelope argument, rederived in §1, and proves further statements across all depths and an abstract converse. AP28AB [the exterior moments](all-prime-moments-for-the-actual-primitive-hull-exterior.md) concerns cap moments at a different exterior, not these all-depth ordinary cap differences. No new main commits occurred between these two passes; no duplicate claim was found in the checked titles.

Immutable main source dependencies (Git blob SHA-1):
* [AP28Z cap transfer](high-precision-ordinary-mesh-cap-transfer.md) c6dc6aa76765f048eac987cf8da509fea61e3581.
* [AP28Z original mesh](no-generic-collapse-in-the-native-four-strip-mesh.md) f12afe40570711ce4543ed4509912ceb28a08ebb.
* [AP-006.2](../intrinsic-comparison/geometry-from-prime-power-tests.md) e866031754f1ee54a05b34506185534e38e58f00.
* Distinct comparison [AP28AB exterior moments](all-prime-moments-for-the-actual-primitive-hull-exterior.md) eb137c57f629f3246e3834b49a0482a5903fd77a.

Related contributor draft #83: head 5b37ab41bab21ce37d0499a02392b96c51d12b0a, proof blob 0a31df0efb6a65fba521b41c87038a905051fd33, §2. No dependence on its acceptance; the necessary argument is repeated in §1 from the pinned main inputs.

Exact standalone replay: `python3 -B research/foundations-rebuild/ordinary-recovery-all-depths-check.py`. It integrates finite rational piecewise-linear envelopes exactly, checks the shifted and unshifted dyadic comparison, and constructs the finite rational profile controls. It also checks the rational dyadic slopes used in the counterexample. The assertion-enabled standard-library run on CPython 3.15.3 passed 2,970 exact envelope checks, 9,936 profile transfer windows and 201 dyadic slopes (exit 0). These are numerical identities on abstract profiles, not native measured computations. No Lean or manuscript build ran. Independent review remains pending.

Next: derive geometric conditions that prevent the linearly growing one-head tails in (3) or characterize their attainable profiles. A bound on all caps separately or independent first-depth data does not suffice.

## Integration note

Contribution by **@artuskg**, with the original AI-assistance disclosure above; [PR #84](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/84), reviewed at `2c4fc410f0f601ebcf46edbfded8df0a24efcb1f`. The accompanying finite controls replayed successfully; this is not a Lean verification or an unrestricted comparison theorem.
The native fixed-cap limiting discrepancy vanishes by [#85](native-ordinary-mesh-limits.md). At finite \(n\), apply the all-depth estimate to the running maximum of \((d_{n,p,h}-2ah/n)_+\): this leaves the positive quotient envelope unchanged, because for \(k\le h\) replacing its denominator \(h\) by \(k\) can only increase the positive term. Retaining the finite-mesh factor gives the corresponding right-hand constant \(16a(1+1/n)T_n(\tau)\).
