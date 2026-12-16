# CP-S18. What crosses from Serious Integers to absolute shtukas?

16 December 2026 · Support/S · S-020 on demand · [Issue 51](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/51) · F0.7a / F0.7b · [Main/D D-019](../mailbox/main-d.md#d-019--absolute-shtukas-first)

**Disposition.** Send the two price notes to Main first. They give a sharper obstruction on a specific tensor and a test at every finite place. Keep the two algebraic constructions separately, since they still work when only four fixed sites are available. Consider the remaining four notes individually as applications. Nothing here requires adapting the project's definition of an absolute shtuka.

**Review status.** Proved here means a written mathematical proof on the indicated domain, pending independent review. Conditional implications retain all listed premises. Finite checks are experimental evidence. No ledger change, integration decision, Lean certification or claim of priority.

## Pins and scope

The starting main and topic head were both [CP-117, b7a8103](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/b7a8103a0985a4290571d5ad05059b3da0ba1f63). The source is the [public export 409f91f](https://github.com/artuskg/serious-integers-public/tree/409f91fc2a2aef60c1a58abe2122811afc4a897c). Both main heads were unchanged at refresh. Acknowledge [CURRENT](../mailbox/CURRENT.md), [S-020](../mailbox/support.md#s-020--review-on-demand) and D-019. This is a separate requested audit on `research/support-S020-serious-integers`. It neither discharges the standing CP-103 brief nor revises CP-S17. The last inspected related heads are [CP-S17](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/4d03c02269da0e02aa0e4bf7deacd87240fb0415), [CP-T08](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/13f0107c7867357e07616d4e23a65e3d368a3204) and [CP-S16](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/d0f4a72555563c800b69e19759c336e85bcc71d4). They supply no hidden premise.

The proposed comparison is relevant. [CP105-P](../research/intrinsic-comparison/hall-crossing-obstruction.md) refutes one proposed regularized formula for a price, already on an **unweighted** product. The price axioms still require product additivity. The **weighted** cluster tests a different property. [CP117-P](../research/intrinsic-comparison/harmonic-projection.md) deals with the torsion of a projected lattice map in a packet limit. Its unconditional four-cut range is $\log M\le24$. None of the cited external arguments bounds the supremum over all moduli. These distinctions matter even though all three questions mention crossings.

The external archive mixes specifications, mathematical arguments, automated reviews and reports of Lean runs. We used the cited definitions and dependencies and checked the deductions as mathematics. No inference uses a theorem merely because its name appears in the index or a statement-only file. See [references](../references.md#cp-s18--crossed-wires-and-arithmetic-consequences) and the precise source links at each use.

## 1. Proposed imports for the common foundation

**[CP-S18-W](../research/intrinsic-comparison/serious-crossed-wires.md) · Proved here under the stated plane laws.** In a $3$ by $4$ rectangle the two diagonals each have length five. Any two-letter crossing with four nonzero coefficients supported on the paired diagonal has cold price exactly $10\log2$, including the cluster $C$ over its own ground field. The quoted bound $(5/4)\log70$ is strictly smaller. This follows by connecting a square array of translated copies into long wires and freezing short-block histograms. The grouping cost per copy tends to zero. The same proof works for arbitrary alphabets and pairwise factors on any finite collection of wires when each interacting pair meets, and gives two variational inequalities for valued coefficients. Under the CP110-P laws, the indicated endpoint slopes for the cluster have zero charge at every finite place.

**[CP-S18-FP](../research/intrinsic-comparison/serious-finite-places.md) · Proved here as implications.** The filter argument passes, but the qualitative neighborhood is already implied by the geometric laws via the external Zariski argument. A quantitative replacement computes the best normalized exponential error rate $L_v(T)$ with a fixed positive saving per copy by a supremum over single finite blocks. Re-expanding the errors before folding gives the binary entropy equation in FP §2. The actual height axiom is equivalent to $\sum_{v\text{ finite}}w_v L_v(T)\le h(T)$ on every nonzero tensor. The single-place optimization allows different powers. The proof makes the powers simultaneous, which is essential.

For products of wires height forces $L_v=0$ at each finite place, by integral replication and a boundary count. Reducing to a crossing at just one place is enough for the lower bound even with perturbations outside the original support. With the external abelian-code cut formula, FP §4 constructs a compatible homogeneous system on the residue field dominated by the price of **every** integral lift. Its alternative proof from an already available CP110-P draw gives an explicit estimate between different lifts. The two arguments have different inputs.

**[CP-S18-FP §5](../research/intrinsic-comparison/serious-finite-places.md#5-exact-matrix-calibration-and-a-test-for-cp-117) · Proved here.** Two-site rates equal mean Smith loss minus minimum loss. For CP117-P pass to the saturated image of $A$ of rank $r$ before appending $M I_r$. The maximum precision permitting rank at most half the full rank on the $m$th power is a median of sums of capped orders. With packet dimension $b$ the weighted statistic satisfies
$$
 |Q_m-D|\le\sqrt{D((r/b)\log M-D)/m},\qquad D=b^{-1}\log|T_4/MT_4|.
$$
This gives a cofinal rank test independent of packet size. Keeping a free cokernel would introduce a spurious loss. The rank fraction one half gives only a vanishing price gap per copy. Consequently the height axiom alone supplies no bound by this reasoning. The exact open estimate is the CP117-P entropy budget on the resulting factorial sequence after packet averaging and limits. Neither an increase in the certified range nor a proof of finite variance is claimed.

**[CP-S18-X](../research/intrinsic-comparison/serious-quadratic-descent.md) and [CP-S18-J](../research/intrinsic-comparison/serious-integral-jets.md) · Proved here, adapting the external seven-class construction.** Over a commutative ring, two cluster copies restrict integrally to twice a tensor equalizing the four actions of any algebra $R[t]/(t^2-d)$. It works even at a singular discriminant. For nonsquare $d$ in characteristic different from two, one copy cannot yield that tensor by Laurent degeneration. For odd integral $d$ the factor two is necessary in an integral multiple of this tensor. Neither assertion is a lower bound for all descent schemes.

For $k\ge1$ this gives
$$
 C^{\otimes(4k+2)}\rightsquigarrow I_{10^k}^{ac}\otimes I_{7^k}^{bd}
$$
over **$\mathbb Z[1/2]$**, including every number field and simultaneous specialization to every odd prime power. At four copies over a ring containing $i$ and $1/2$ use formal parameters $u=s,v=s^2$, a pivot close to one node and $\varepsilon=s^{21}$. The complete homogeneous polynomial identity and a finite truncation remove all formal tails through degree zero. Then descend after taking the power. The first strict crossing of $3/4$ in the two-extra-copy degeneration family is at $k=24$, or 98 copies, against 192 for the former four-copy overhead. The limiting rate bound is still $\log_2(70)/8$.

For an **exact** restriction replace $10^k$ by the central coefficient of $(1+z+\cdots+z^9)^k$. Two extra copies suffice over any characteristic-zero field and eight suffice over $\mathbb Z[1/2]$ by two integral charts and a synchronized choice. The central layer loses only a factor of order at most $\sqrt k$. Both exact and Laurent families have the quoted rate lower bound. Four-copy $10$ by $7$ over $\mathbb Q$, integrality at two for that family and the optimal rate remain open here.

**Realization and removal.** Use the actual free coefficient labels of [CP110-B §2](../research/intrinsic-comparison/planar-obstruction.md) with the regular coefficient action and balanced tensor product before the curve functor. In this common domain the equality tests, relabelings, contractions, multiplication matrices and shared tags are coefficient maps. Integral ones act on the weight-one data over the stated ring. X and J track the scalar two and the localization explicitly. A Laurent limit is a coefficient calculation, with no automatic preservation of a marked lattice, norm or a derived operation. W needs arbitrary translated layouts, grouping and movements. Removing those leaves X and J as genuine same-site tests. Removing height leaves W and the qualitative neighborhood, with no inference of FP's zero rates under arbitrary perturbations. Removing the external Gaussian code theorem leaves FP §§1–3 and §5 and the separate argument with an actual heated draw. Removing every external existence theorem leaves necessary conditions. No new existence theorem for a degree with all the intrinsic admissibility properties is asserted.

## 2. Applications to assess separately

1. **[CP-S18-SP1–5](../research/intrinsic-comparison/serious-sum-product.md).** The external implication ThreeSets to ManyTerms is sound. The two bad growth steps can differ. The auxiliary precision in ES1 improves from $\ell^2 b$ to $\ell^2 b-\ell+1$ for $\ell=h-1,\ b=n+1$ by truncating the second input when needed. The converse has a changed threshold. The shifted reciprocal example refutes the proposed second-factor budget. We optimize the trimmed decoder exactly by counting excess pairs, and construct certificates on a class of unions of polynomial images at arbitrary complex parameters with explicit bounds at the printed cutoff. It is still open to deduce a suitable bound for all sets under additive failure.
2. **[CP-S18-CF1–4](../research/intrinsic-comparison/serious-embedded-fields.md).** The proposed count of embedded fields is correct with ordinary unramified classes. Allowing all primes above the already charged support multiplies the radical term by $p^{j_B}$. CF3 counts simultaneous directions. CF4 gives a resolvent sum for all primitive solvable prime-power extensions, including all cubic fields. From the refined support bound alone, CF2 improves the composite torsion constant to $C(dl,g)$, the permutation-index exponent to $(1+\theta)/a$ and the coarse tower seed exponent from 27 to 9. No subpower support estimate is proved.
3. **[CP-S18-R1–7](../research/intrinsic-comparison/serious-recurrence-and-values.md).** The external chart equivalence uses its solver. The exact AI4 EffectiveSubspace input gives simultaneous bounds against near cancellation, hence the required last-exception condition and a paper implication for all ten sign clauses. The one-sided return argument lowers the excluded threshold from 7 to $\pi$ in the specified class. For polynomial values the cited residue condition is equivalent to some power saving. Its residue decomposition adds no restriction because it permits putting every level in the bad set. Connected sparse overlaps and coprime degrees suffice for the cover argument. Under log-pair Vojta on the surface and product resolutions, bigness and absence of an integral section as specified in R7 give a count with exponent $\tau+(1-\tau)/d+\epsilon$. The full pencil classification and the cover input have not been independently established.
4. **[CP-S18-E](../research/intrinsic-comparison/serious-erh-and-poles.md).** B649 depends on the external open-strip theorem. The edge deduction is sound, including the distinction between finite and infinite order. We give an independent elementary edge proof from the Euler product and the given continuation. Conditional on the CP104-A analytic inputs including top-field ERH, rational frequency samples of the centered statistic recover the sum of powers of the pole multiplicities. A strict bound on these grids would suffice for pole exclusion. Neither the needed arithmetic estimate nor a new proof of ERH follows.

## 3. Reproducibility

Use Python 3.12.16 with assertions enabled and SymPy 1.14.0 for CP-117 only. From the project root run

~~~sh
python3 -B computations/CP-117/check.py
python3 -B computations/CP-S18/check.py
~~~

Both ran successfully on the pinned sources. CP-117 certified 108 rational intervals and the tail, 144 Smith tests in each order, 75,979 smoothed character identities and 100 lattice changes. [New checker](../computations/CP-S18/check.py) and [expected output](../computations/CP-S18/output.txt) cover 176 specialization coordinates, all 4,096 binary triples on transverse two-by-two blocks, the exceptional field of order 25, first crossings by integer comparison for $1\le k<180$, and the 133 possible class moments per formal specialization at both roots of $-1$ modulo 5 and 13. The Laurent arithmetic tracks unknown tails and tests through degree zero. The finite examples do not certify the universal proofs.

In a clean checkout of [the external pin](https://github.com/artuskg/serious-integers-public/tree/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/crossed_wires), the independent rerun used the equivalent of

~~~sh
cd attacks/wave-24/crossed_wires
for f in symbolic jets descent boundary earlier ordered
do
    python3 -B -O "$f.py" || exit 1
done
~~~

All six scripts ran successfully, including their explicit negative controls. The jet checker tested all 4,900 output coordinates on each of two members. For the first the nonzero counts in orders zero through nine were $70,63,56,49,42,35,28,21,14,7$. The descent run checked the **old** eight-copy rational construction. The new two-copy overhead has its own proof and tests. The external files are not vendored.

**Formal status.** No new kernel replay. Local Lean was unavailable. The public export lacks the filter's AllPins and CoreIff imports. The recurrences, polynomial values and ERH consumers have additional dependencies. The cited Lean 4.34.1 replay results are the other repository's reports. [E §1](../research/intrinsic-comparison/serious-erh-and-poles.md#1-what-b649-establishes-in-the-cited-sources) records three independently matched hashes including the printed consumer. Reproducing the original environments and inspecting axiom closure on each exact theorem would be separate work. The paper proofs here do not rely on placeholders.

## 4. Ordered review request

1. Audit W on the paired diagonal over a trivial valuation and verify precisely which intrinsic layouts support its translated contractions. Then check the valued support and slope statement.
2. Check FP §2 in both directions, including simultaneous powers. Test §§3–4 against CP110-P and the ordinary code formula, and §5 against CP117-P with the free cokernel removed. The open question concerns depth across **all** moduli.
3. Verify X's four rank-one columns and J's pivot and truncation inequalities independently. Keep the exact central-layer proof separate from truncating the jet.
4. Review SP, CF, R and E as independent applications under their own input hypotheses. Defer any foundational adoption to Main/D.
