# Contributor face-order series: independent audit and integration

Author: [@artuskg](https://github.com/artuskg), AI-assisted as declared in the proposals. The published series preserves the contributor's paper, Python checker and elementary Lean companion in each case at the exact reviewed revision. The audits below are independent of the contributor's stated execution results. No Lean compilation or formalization of the full theorems is claimed here.

| PR | Exact reviewed head | Published paper | Scope |
|---|---|---|---|
| [#89](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/89) | `058025fe38f38c37165a676119874359bf05f836` | [All face interpolation](all-face-interpolation-and-universal-witt-depths.md) | Integral face Newton frames, including fresh ambient caps; [prior independent audit](pr89-independent-scope-audit.md). |
| [#96](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/96) | `91be333c38030bc2f7f3a2462d15bc6a210a8d10` | [Sharp face composition](sharp-face-composition-and-the-mixed-characteristic-repair.md) | Exact additive composition order and a genuine six-row mixed defect; [prior independent audit](pr96-independent-scope-audit.md). |
| [#98](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/98) | `5027abc3974464bda870dfa89c31bcb1b9a7b7b6` | [Tame composite repair](tame-composite-face-repair-and-algebra-closure.md) | Named tame row ideals at composite widths and actual algebra closure. |
| [#100](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/100) | `66c9385d854e240958c662d0344ab3d1d12b6bf5` | [Wild support and first detection](wild-face-repair-support-and-first-detection.md) | Exact support, generator count, and first detection on every actual specialized DVR cap. |

The #98 and #100 conclusions depend on the exact earlier statements, not on treating an independently resolved abstract quotient as a fresh cap. The previously integrated G2710 and G2760 arguments are prior work. The series is on supplied labelled evaluation charts in the condensed Witt route, not a reconstruction of the native intrinsic overlap, a physical metric, or a Frobenius transport on the original words.

## #98: tame composite widths, not just height-one agreement

The normalized finite matrix comes from the same labelled block difference and the inverse unimodular Newton frame. Cancellation of the factor B/g_i is performed in the integral polynomial ring before specialization; one does not divide by a zero or nonunit value on a cap. In each tame cyclotomic residue component, the prescribed factor p divides every entry of the charged rows; the selected columns form a unit triangular block after exactly those divisions. CRT separates the *whole actual image*, not just its individual row ranks. The integral row ideals then yield the stated relative ambient cap lengths.

Closure of the actual sum P+C needs the separate mixed-local argument. The two orders have the same class-constant reductions there, already realized by native interpolation. After subtracting such interpolants from a product, the remaining cross term belongs to the target order by the squared collision-ideal containment. This proves closure on the tame base, not on a general wild fiber with nonzero defect.

Independent BigInt elimination on the original width-eight ambient rows at depth two over three gave base-three logarithmic image sizes (10,12,14) for C,S,H at q=2 and (5,6,7) at q=4, so the true lengths are two and one. At the exact repeated root q=−1 the sizes are (4,4,4), despite the abstract universal defect. The fresh target here is the **ambient tensor image** of the two independently fresh axis orders, not the set of rectangular tuples passing separate row and column tests. We did not independently run the submitted Python or compile Lean.

## #100: wild support and exact ambient first detection

Two independent proofs checked the charged named blocks directly. The residue Gaussian-binomial generating polynomial is a polynomial in T^r and has a nonzero coefficient at that first positive exponent. In the normalized projection one cancels the exact shared integral factors before reducing, so the selected unit triangular block has precisely the uncharged rows. No wild CRT or simultaneous decomposition of colliding cyclotomic factors is used. At an actual cap, the formal H frame has a diagonal kernel determined by the valuations of its specialized column scalars. Taking the residue of the actual quotient therefore deletes just the inactive charged directions, even at exact collisions.

Two separately implemented exact replays covered ordinary, ramified, equal-characteristic and exact-root cases on the actual named ambient image; these were not runs of the submitted suite. For example at width 20 over Z₂[π] with π²=2 and u=1+π, the numbers of cyclic factors at depths 5,6,8 are 0,4,8, while the actual lengths are 0,4,12. This is why the theorem determines generator counts, not wild lengths. Algebra closure is asserted at a wild prime only where the defect vanishes. The author’s Lean file covers elementary numerical lemmas, not the full matrix or theorem; we did not compile it.

One direct consequence makes the characteristic distinction explicit. In equal characteristic p, put s=v(u^e−1) at a finite residue order e dividing the prime-to-p width. If s is finite, then the j-th charged block first appears at depth p^(a+j−1) s+1, since raising 1+(u^e−1) to a p-power multiplies its valuation exactly. If u^e=1, no such block ever appears on any cap. In mixed characteristic the same finite-cap theorem instead uses the actual valuations; no uniform geometric progression follows there.

## Exact provenance

The four reviewed papers have blobs `8c7a82136e2d569dbf4909e994d339783c8a39bb` (#89), `70c5bca83fe76af332d771e5581460e2fdf3db97` (#96), `283b9a4c17dce189e0940c348055546fec3557e2` (#98), and `da4c38ef17992c3e0308903984221dbefbb3c633` (#100). The original checker and Lean companions travel alongside each paper. The author headings refer to the audit state when proposed; this note supplies the subsequent independent status. Review of these exact revisions does not certify later revisions or a native comparison.
