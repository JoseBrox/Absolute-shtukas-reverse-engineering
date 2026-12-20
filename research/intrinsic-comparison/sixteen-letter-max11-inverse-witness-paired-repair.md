# A marked paired step reduces the published inverse witness

**Result (F0.7a/F0.7b).** Keep the exact original signed marks, frozen companions and endpoint bases of the [max-11 marked isomorphism](sixteen-letter-eight-donor-complementary-transpose.md). A single additional paired strict correction preserves complementary transpose, both unit fourth-sector determinants, and the bound of 11 on raw entries. In the [root metric used for the published distortion certificate](sixteen-letter-eight-donor-actual-root-conditioning.md), it reduces the squared norm of the **same** inverse witness (target scalar row 127, normalized node 6, raw \(+e_{31}\)) at every positive scale. At the balanced scale the new squared norm is between 0.725 and 0.726 of the old one. This reduces one actual witness, not a certified global inverse operator norm or condition number.

## Exact paired step

Take the second and final pencil of the pinned complementary-transpose certificate, keeping its normalized source covector at node 0, raw coordinate 41. Form the target of an additional pencil from its original target vectors at zero-based indices \(1,3,4\), with multipliers \(-2,2,1\) respectively, **replacing** those entries' stored weights for this new step. As in the original construction subtract the true complementary adjoint of the resulting outer product. The existing two steps and their order remain unchanged. The determinant sensitivities on these three terms are \(-1307,-3420,4226\), and their indicated combination is zero, with the mixed terms zero. Independently the literal verifier recomputes the final two rank-90 fourth-sector determinants as \((1,1)\). It checks all 664,574 original marked pairings on 166 nonzero directed raw blocks. The actual change has 35 nonzero entries in the primitive endpoint bases, all of absolute value at most two, and rank at most two by its paired outer-product construction. No basis is changed.

## Exact witness quotient

For the squared norm of the original and modified inverse image of row 127, multiply by \(5\) and list coefficients in order \(a^{-1},1,a\):

| | \(a^{-1}\) | \(1\) | \(a\) |
| --- | ---: | ---: | ---: |
| Original | 992669956084572504688101450556182688162191246 | 1489844623614296995113340063232778921222789790 | 150196330854573756096805022102042099858975150 |
| Modified | 867321690493121155891049567586203975250104302 | 883733350149063793047373863909198314843660830 | 51303688044964927372349727963618137010640590 |

Eight times each new coefficient is less than seven times the corresponding old coefficient, so the squared ratio is \(<7/8\) for all \(a>0\) in the same reciprocal metric family. At \(a=10^{-1/5}\), the exact rational bracket \(6309/10000<a<6310/10000\) gives the sharper interval \((725/1000,726/1000)\). Equivalently the norm drops by about 15 percent on this scalar.

Run the [same deterministic conditioning replay](sixteen-letter-eight-donor-actual-root-conditioning.js) with `--paired-witness-step` inserted before the five pinned inputs. It checks the original hashes, adds the step in memory, verifies both determinant trails and the unchanged endpoint bases, reconstructs the new inverse with both integer products checked, and certifies the displayed ratio bounds. No new normalization or inverse witness is chosen.
