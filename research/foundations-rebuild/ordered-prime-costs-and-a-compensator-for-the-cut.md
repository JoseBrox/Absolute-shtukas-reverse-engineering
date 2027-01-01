# Ordered prime costs and a compensator for the cut

**AP-007.34x8j26, 1 January 2027.** [Proof, 30 pages](print/ordered-prime-costs-and-a-compensator-for-the-cut.pdf) · [TeX](print/ordered-prime-costs-and-a-compensator-for-the-cut.tex) · [Checks](../../computations/support/ordered_prime_costs_and_cut.py). Submitted for review in the arithmetic filtration model of the pinned source.

## Decision

On the original prepared growing CP397 vector, one can change the negative filtration after the cut and recover **exactly the full positive value at the inert prime** on the unchanged right. The changed negative can have ordinary height zero. It gives up a quantified amount of calibration at the other prime.

Conversely, protecting both calibration and opposition after reduction at five forces a **strictly negative** signed value of leading order at the inert prime for every free opposite. The loss is forced by a better placement of the positive weights. This applies to the actual cut. The three uncut positive operands with the original opposite still give the original prime sum.

## The construction

At each superlevel of the positive weights, take the indicated low digits of the true split-five carrier residues. Each superlevel is a sum of periods, including at the Taylor cut. Take a complementary independent partition of the very same finite sample, nested as the level grows. Weight its information points by the level widths. Add the maximum weight times the **original chosen** opposite of the whole sample information. This constructs a legal free opposite, including after reduction. A pointwise difference of two decreasing profiles would not in general be usable here.

* [Theorem 6](print/ordered-prime-costs-and-a-compensator-for-the-cut.pdf#page=16) permits conditional changes of the digit coordinates without changing the omitted low information given the retained variable. The two examples keep either the old calibration $A=V\bmod Q_0^r$ or the inert residue $Y=V\bmod S^{9n}$. The latter gives zero negative reading at $P\mid S$ by a change on the right alone.
* [Theorem 14](print/ordered-prime-costs-and-a-compensator-for-the-cut.pdf#page=27) prices the loss of calibration for this second class. Divided by $rt\log Q_0$ it is at least the mass $\sum\int \sigma_{lj}\,d\mu/\mu$ on the actual slots. On independent prepared copies we attain this up to $O(m e^{-c n})$, using disjoint boxes in the original sample. Even retaining a much shorter residue can force the same loss.
* [Theorems 9–11](print/ordered-prime-costs-and-a-compensator-for-the-cut.pdf#page=21) keep the same carrier reduction while improving the rough credit of a second positive filtration. The ordinary main term has coefficient one for both, at the actual comparison penalty. The proof uses intersections of stacks and the room left before the last height cut.

In detail, let $B=2^{16n}$ count the original blocks and set $m=(128n+1)B$. Let $B_{\rm cal}$ be the weighted calibration gain and $L_*$ the sum of the weighted norms of calibration and the inert right $u$. Put $\delta_5=\|\rho_5\xi\dot+\rho_5 o\|$. Then
$$
 \log S\,(\beta_P(\xi,u)+\beta_P(o,u))
 \le H_{2L_*}(o)-B_{\rm cal}(o)+L_*\delta_5
       -(\gamma-o(1))B S^2 n^3\log S ,
$$
where
$$
 \gamma=\frac{136}{15}+\frac{11123}{50}\log(7/6)
                       -\frac{12467}{200}\log2=0.1516974008\ldots .
$$
The inequality still holds with both original lower rungs included, keeping their separate charges and using the corresponding total in the reduction test. The optimum computed is for the leading positive value in the stated class of placements. The lower bound on the resulting debit need not be sharp.

## Inputs and limits

[Sections 3–6](print/ordered-prime-costs-and-a-compensator-for-the-cut.pdf#page=5) compute the primitive intersections, derive the right transport from the small-gap and full-norm rules, count pairs of digits at one threshold and apply the product inequality on the same witnesses. The finite-place bounds use the real determinant with the supplied reference metrics. The physical cap limit is taken before the factorial limit, both before the growing ladder. The separate CP397 metrics are recorded in Section 1.

The proof uses the arithmetic model, degree comparison for the pencil, the information and full-norm laws, and auxiliary height results including the integer, jet, interpolation and main term removal estimates. It assumes no conclusion of the prime sum as an axiom. Neither a native construction of those inputs from the sixteen letters nor an independent proof of a global external theorem is claimed.
