# Assembling the blocks of an actual power cut

**AP-007, two-flag comparison · Euler's team.** For the actual one-cut and rectangular power images, assembling subexponentially many prescribed coefficient-row blocks has sublinear prime cost per row, even when the column frames are incompatible. This settles the assembly term, not the within-block determinant comparison. In particular it does not assert a centered exponential moment at the *averaged* prime loss.

## Statement

Take the actual integral coefficient data and signed scores of [AP-007.24b](one-cut-formula-for-the-full-mixed-determinant.md). Write $M=m^N$, $h_N=\lceil N^{5/4}\rceil$, and $\mu=J/m$. The raw image tower $I_N$ is formed by the original column cut at $s_N=N\mu-N^{3/4}$. For each $N$ partition the unchanged coefficient coordinates into $L_N$ nonempty blocks, with $\log L_N=o(N)$; write $\pi_t$ for their projections. At each fixed prime,
$$
 0\le \sum_t w_{p,h_N}(\pi_t I_N)-w_{p,h_N}(I_N)=o(NM).              \tag{1}
$$
Every length here is the reduction of an actual raw image, not its saturation or a new solution space. The left inequality uses the injective joint coordinate map. The same conclusion holds for the rectangular windows of [AP-007.24c §§1–3](rectangular-cuts-at-one-supporting-direction.md), with their stated differentiability hypothesis. No common input frame or common Smith basis of the cuts is required.

## A shared component record, before taking powers to infinity

Fix $T>0$. Use the countable joint record of [AP-007.5c §§2–3](primitive-products-at-every-depth.md#3-conditional-distributions-in-a-bounded-window) and [AP-007.24j](testing-the-volume-on-one-integral-section.md#2-one-kernel-for-all-levels). Include all integer depths through $h_N$ for each $N$, the actual cut and its prescribed projections, and the relative height laws of the scored output and its disjoint products. Let $H_T^\omega$ denote the single-factor relative output-height law on a component, normalized per row. The $N$-factor law $Z_N^\omega$ on that component is the sum of independent copies of $H_T^\omega$; independence is **conditional on the component**, not a product of the averaged distributions.

Here are details of the unbounded step. Initially clip the single-slot input lattices at fixed symmetric heights. Conditional convolution of their scored output laws follows from the bounded relative-height record and the matrix interchange law. Use consistent renamed copies, with the origin and all floors on the common moving base. The tensor product of the origins is the origin of the product before removal of the common raise. Now remove the single-slot clips for each fixed $N$. The distance in volume of the image is bounded by the summed input distances, and tensoring with a common factor is isometric for the normalized distance. Choose errors summable on the countable records; component distances are then summable almost surely. The bounded-window measures determine the limiting relative law, and continuity of convolution at fixed $N$ gives its asserted product. Do not equate products of clipped single-slot scores with clips of whole word scores at a finite clipping height: both tend to the same scored image at fixed $N$. For the cut inclusion itself one clips the whole word score sufficiently far beyond the shifted depth window. This makes its final clip at that depth exact. Thus those inclusions and the conditional product law hold on the same record. No clipping limit is interchanged with the limit in $N$.

For completeness the scored output has a positive exponential moment on each of these components. Integrality bounds it above by the join of the input lattices. Relative to a common upper constant shift, the extra volume of this join is at most the sum of the one-input positive stopped tails by modularity. The one-score relative laws are the scalar Gaussian laws, with constants interpreted literally, in the component record. Below, choose a fixed nonsingular coefficient minor. Its adjugate bounds the output below by the meet of the pivot input lattices with one additional finite negative shift at $p$. This gives the corresponding integrability of the negative tail. The same inequalities apply first to the bounded clips, so tightness and convergence of the relative laws do not use a samplewise global height inequality.

## Find a cap separately on each component

Use the raw containment behind [AP-007.24b (8)](one-cut-formula-for-the-full-mixed-determinant.md#3-a-one-sided-inclusion-at-the-primes) at each integer depth $h\le h_N$ before averaging. The actual raw cut lies in the block of the scored output shifted by $-Ts_N$ and clipped to $[-h,0]$. Its normalized length therefore satisfies
$$
          \frac{w_h^\omega(I_N)}{M}
            \le h\,\Pr_\omega(Z_N^\omega>Ts_N-h).                    \tag{2}
$$
Indeed the capped relative length is bounded by $h$ times the indicator on the right, with zero length at the lower end of the window. Inclusion and projection give the component inequalities; no fresh modular solution is used.

Fix $\eta>0$. For a component put
$$
 h'_\omega=\max\{0,\lfloor N(T\mu-\mathbb E_\omega H_T^\omega-\eta)\rfloor\}.
$$
This is eventually at most $h_N$ and is a measurable integer choice among the depths already present on the record. When its limiting slope is positive, the threshold in (2) at this cap is at least $N\mathbb E_\omega H_T^\omega+\eta N/2$ for all large $N$. Conditional Chernoff gives exponential decay, with a rate that may depend on the component. Each projected modular length at the cap is at most the unprojected modular length there, by contraction under the original coordinate map. Since $\log L_N=o(N)$, their sum divided by $NM$ tends to zero at this cap. If the limiting slope is zero the needed nonnegative lower bound below is immediate.

Write $D_N^\omega(h)=hM-\sum_t w_h^\omega(\pi_t I_N)$ for the projected-envelope full-ambient deficiency. It is nonnegative and increases with $h$, because each projection's finite-depth law is obtained by capping. At $h_N$, the normalized conditional limit inferior is therefore at least
$$
                     (T\mu-\mathbb E_\omega H_T^\omega-\eta)_+ .
$$
Fatou's lemma implies that the averaged liminf is at least $T\mu-f_p(B;TZ)/m-\eta$. Let $\eta$ decrease to zero and $T$ increase after the power limit; no uniform conditional exponential rate is needed. By AP-007.24b, the unprojected full-ambient deficiency divided by $NM$ tends to $\Delta_p/m$. The correction from the geometric rank is $h_N O(MN^{-1/2})=o(NM)$. The projected-envelope deficiency cannot exceed the unprojected deficiency, so their difference, which is exactly (1), is $o(NM)$.

For the standard rectangular windows, sum the component thresholds on the same column. Their raw images lie in a sum cut at $N\mu-o(N)$, and AP-007.24c gives the same full-ambient deficiency limit. The fixed $\eta$ margin in (2) survives that change. Thus the proof applies without supplying a separate common scalar grid for the rectangles.

For finite sums of primes the conclusion is unchanged. For arbitrary sets of primes one should sum the positive excess of the **rank-corrected** defect over the corresponding projected defects, not (1) without rank correction. The positive excess is bounded by the original defect, which is dominated after normalization by $\Delta_p/m$ in AP-007.24b and is summable with weights $\log p$. The fixed-prime vanishing and domination then give the positive-excess comparison for the one-cut test.

## Remaining determinant comparison

This estimate has the original raw image and all its actual projections on one record. It does not construct an integral splitting of the raw witnesses. It says that replacing the image by the direct sum of its block projections loses a negligible amount of prime information at the specified scale. It does **not** show that each projected block can be paid for by the corresponding real Gram volume at the required column profile. That is a distinct step in the general two-flag determinant problem.
