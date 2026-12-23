# One-word incidence after separate window generation

On the original cyclic orbit, the intersection of two separately generated supporting-window images has nearly full generic rank. This rank cannot be recovered by matching admissible original words on a common output, even if the two names in a match are allowed to differ. The obstruction is specific to lifts from individual original words; it is not an obstruction to combining several words in a lift.

## 1. The original readings and the incidence relation

Use the original coefficient array and scores from [nested aperture subdivisions and simultaneous cuts](nested-aperture-subdivisions-and-simultaneous-cuts.md). In pairwise plus/minus order its six right columns have plus directions \((1,2,0)^t,(1,1,1)^t,(1,0,3)^t\) and minus directions \(e_1,e_2,e_3\). On each right name \(r\) the four left columns are \(e_1,e_2,e_1+e_2,e_1+q_re_2\), with \(q=(2,7,7,2,2,7)\). The right scores and two outer left apertures stay fixed. For three readings vary only the pair-2 middle aperture, with Gaussian quantiles
\[
 a_A=404/480,\qquad a_C=405/480,\qquad a_B=406/480.
\]
Use the original uncentered scores of each reading and its own true supporting mean. The two outer choices \(A,B\) are the original two readings in the cited calculation, and \(C\) is a strict intermediate one.

Work on the original full \(N\)-slot target of rank \(M=6^N\), without padding. For each reading \(s\) let \(I_s\) be its separately generated image: apply that reading's two supporting cuts to each original word before taking the sum of images. Write \(D_{s,\mathbf i}\) for the actual admitted input of an original word \(\mathbf i\), and \(U_{s,\mathbf i}=C_{\mathbf i}D_{s,\mathbf i}\) for its output, where \(C_{\mathbf i}\) is its literal tensor coefficient column. The notation includes all admissible vectors in that word, not just decomposable physical vectors. An output has a *one-word lift* in reading \(s\) if it belongs to \(U_{s,\mathbf i}\) for at least one original word.

For \(s\ne t\) consider the common-output edges
\[
 E_{st}(\mathbf i,\mathbf j)
   = U_{s,\mathbf i}\cap U_{t,\mathbf j}.
\]
An incidence allocation accounting for both original word names and their prices, one word per side per output, can use only these edges. It need not initially require \(\mathbf i=\mathbf j\). Its possible rank is at most the rank of the sum of the edges. This necessary condition is independent of the prices or fractional weights used in the allocation.

## 2. Distinct word directions force the same marked input

The 24 original coefficient columns are pairwise nonparallel over \(\mathbb Q\): the six right directions are distinct, and for each right name its four left directions are distinct since \(q_r\) is 2 or 7. The corresponding \(N\)-slot tensor lines are also distinct. In fact, if two nonzero pure tensor columns are parallel, flatten at each factor, or contract all other factors by functionals nonzero on the two tensors, to see that their corresponding factors are parallel. Each word column has a literal entry 1, so its physical-row map is split injective.

If \(\mathbf i\ne\mathbf j\), choose two coefficient coordinates that give a nonsingular scalar two-by-two matrix on the two word columns. A vector common to their full physical coefficient directions then has zero physical coefficient on each side. Thus the generic common-output edge is zero, and so is the edge in the ordinary torsion-free carrier. This does **not** assert nonparallelism after reduction modulo a prime or after projection onto a smaller set of coefficient rows.

For the same word, split injectivity gives
\[
 E_{st}(\mathbf i,\mathbf i)
   = C_{\mathbf i}(D_{s,\mathbf i}\cap D_{t,\mathbf i}).
\]
The two domains here use the same word's actual marked paths. Consequently the sum of all the allowed edges, even when different names were permitted, is exactly the image \(J_{st}\) of the simultaneous same-word input conditions. This sum is not the intersection \(I_s\cap I_t\) of the two already generated images.

The pairwise displacement of left quantiles is at least \(1/480\). For any of the three pairs, the strict common one-slot rank is \(6-(a_t-a_s)\) in increasing aperture order, by the pair-2 band calculation in the cited note. Choose \(\tau=\sigma/46080\), with \(\sigma\) the common normal scale. The bound \(48\tau/\sigma\) for widening the strict cuts gives widened rank fraction at most \(1-1/5760\). The right bump \(\gamma=1/10\) is permitted in all three readings. In the cited exponential-rank argument, take \(\kappa=10^{-6}\): each exceptional output with many bad slots in one reading lies in that reading's single exponentially small bumped upper tail. For the other inputs the entropy exponent is at most
\[
 \mathfrak h(2\kappa)+(1-2\kappa)\log(1-1/5760)<-1/8000 .
\]
This proves \(r(J_{st})=O(M e^{-cN})\) for one positive constant \(c\) and all three pairs, even without imposing counts. In contrast, the separate section estimates from that note give \(r(I_s)\ge M-O(M e^{-c_1N\eta_N^2})\) at the common AP24c tolerance; modularity gives the same estimate, up to a fixed factor in the error, for the pair and triple intersections. Thus a rank-bearing incidence allocation using one word in each reading has exponentially small possible rank even though the actual common-output relation has nearly full rank.

In particular, in any faithful finite real realization, a Gram assembled only from **actual common output vectors** retained by such a one-word allocation has rank at most \(r(J_{st})\) for any finite positive prices on the retained vectors. It is singular on the full output carrier. This is not a rank assertion about the bare score-free coefficient Gram, which has not been restricted to the common retained output directions.

## 3. What needs a multiword lift

For a list of \(R\) independent common-output directions, choose any actual lifts in each reading, now allowing more than one word. An item supplied by one word on two sides belongs to the corresponding \(J_{st}\). Consequently all but \(O(M e^{-cN})\) of the items need at least two words on at least one of two sides, and at least two words on at least two of three sides. The total support occurrences across the chosen lifts are at least \(3R-O(M e^{-cN})\) or \(5R-O(M e^{-cN})\), respectively. These count the number of word occurrences **per lifted direction**. They do not measure independent generators in an exterior determinant, and generators may be shared across directions.

Even one crossed strict pair-2 band shows why that distinction matters. In its common quotient grade the lower aperture has the original pair \((e_2,w)\), and the higher the pair \((e_1,w)\), where \(w=e_1+e_2\); the lower \(e_2\) uses the original transverse graph lift. Their sole common atomic direction in the grade is \(w\). But the common basis \((e_1,w)\) can be supplied below by \((w-e_2,w)\) and above by its two original columns. The mixed change on the lower side is unimodular. An increase of support for an individual lift therefore does not, by itself, lower bound the extra weighted exterior cost. This local quotient example illustrates the distinction; it is not used in place of the actual window proof.

The result obstructs an atomic matching of the original price incidences, not every possible weighted construction with mixed lifts. Nor does it give a lower bound for the intrinsic relative prime cap when an intermediate **generated** image is imposed between the two outer ones. That is [a different comparison on the common output](an-interior-aperture-in-separately-generated-supporting-images.md).
