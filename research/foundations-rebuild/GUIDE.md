# A short guide to the equation-first foundations

The [original route](../../GUIDE.md) starts with named four-bit words and asks how their actual maps fit together. **AP-007** starts with a different object: the numerical value of a system of equations. It recovers ranks from those values, then asks what arithmetic and original named geometry the same construction can support.

## Why call it geometry?

A **test point** is a place where operations can act on its own part of the array. A **wire** between two points shares a bit: it allows $00$ and $11$, not $01$ or $10$. Put wires from A to B and B to C, require the middle bits to agree, and forget the middle bit. You get a wire from A to C. Separate wires’ prices add, and acting at B cannot raise the price. This is the [triangle inequality](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3284-L3293). A **starting plane** gives consistent prices for configurations of points, including sharing one bit among three points. Pairwise distances alone do not determine those prices.

## 1. Start with equations, not with a space

Given $x+y=0$, read out only $x$. Over the rationals, every value of $x$ is possible: $y=-x$ is a **witness**, an input you choose to satisfy the equations but do not keep in the output. Add $y=0$ and the readout is forced to zero.

In the rebuild, a **score** $J$ assigns a number to a matrix with named input columns and chosen reference levels. This is not a count of solutions or ordinary Euclidean volume. If $A$ lists the equations and $B$ the outputs, the score for the constrained readout is the score of the stacked rows $[A;B]$ minus that of $A$ alone, in the stated class of presentations. The score laws, including additivity for separate systems and rules for changing rows and restrictions, are essential.

## 2. Turn a change in score into a rank

A **cut** keeps the directions still visible at a given threshold. The **rank** counts independent directions. To read it, add one reference copy of each output direction and move all the reference levels together. When an original direction already supplies the output, the reference contributes nothing at that level.

For one direction of height $t$, the model score with reference at $s$ is $\max(t,s)$. Its left slope is $0$ for $s\le t$ and $1$ for $s>t$. Thus one minus the slope detects presence at the cut. In the [rank-recovery theorem](differentiating-homogeneous-volumes.md), with $m$ output directions, the rank is $m$ minus the left slope after adding the reference columns. A **window** is a finite interval of reference levels. The theorem uses scaling and restriction laws to compare the resulting ranks across windows in the stated realization.

## 3. Read the arithmetic on the same labels

At depth $h$ at prime $p$, reduce modulo $p^h$. Unlike rational rank, this sees divisibility: multiplication by $2$ has rank one over the rationals but image $\{0,2\}$ modulo $4$. The **raw image** is what the actual inputs produce, before adjoining any vectors just because a multiple of them is already in the image. When two outputs share a witness, the raw image must be computed with that witness shared.

[One labelled array can supply scalar measurements at all primes](prime-volumes-on-the-full-word-space.md). The real **determinant** measures volume change; **prime loss** measures the deficit found by the corresponding local lattice tests. The mixed determinant problem asks whether one real budget pays for those losses with all the cuts and shared inputs kept together.

## 4. What’s proved, and what would move the project forward?

| Proved within scope | What is not yet proved |
| --- | --- |
| [Finite replacements and a disk limit](a-disk-from-four-arithmetic-prices.md) construct the starting plane without invoking the released plane theorem. They use the stated arithmetic comparison rules, coefficient identity and metric inputs. | Construction alone does not identify the original marked objects. |
| [The original rank-456 comparison](an-independent-determinant-one-comparison-fixing-u-w-and-i.md) matches three sets of named outputs by an integer-invertible map from supplied labels and companion maps. [A different marked bridge](a-labelled-bridge-at-two-and-seven.md) reproduces the separate effects at $2$ and $7$ on its own carrier. | Derive the labels and maps from the rebuilt geometry and make the comparison on the same objects across all the original frames. |
| [The one-cut reduction](one-cut-formula-for-the-full-mixed-determinant.md) gives one finite image test for the general bound; [paired cuts](rectangular-cuts-at-one-supporting-direction.md) narrow the family it must cover. [The endpoint entropy theorem](paying-for-the-information-at-each-end.md) proves the sharp bound in any rank when one endpoint leaves at least $\log m$ of uncertainty about the chosen column in rank $m$, using the probabilities specified by the supporting weights. This is the uncertainty of a uniform choice among $m$ alternatives. | The unrestricted bound is open when both ends can distinguish nearly every column sequence. Proving it would not, on its own, identify the native maps. |
| [The worst-case vector test](the-full-vector-cost-at-prescribed-counts.md) shows that the geometric charge for copying vectors can stay large even when all column labels are equally frequent. | This rules out one shortcut, not the desired inequality. The actual supporting weights and joint prime losses have not been shown to incur that charge. |
| [The auxiliary-equality test](the-exact-cost-of-the-auxiliary-equalities.md) adds equations to force the two ends to use the same inputs. Those extra equations cancel exactly at the primes, but still cost volume in this real calculation. | A different presentation or a sharper real bound is needed. This is a limit of the calculation, not a counterexample to the arithmetic inequality. |
| [A marked scalar test](zero-isolation-for-marked-scalar-graphs.md) shows that a bound on the actual input index forces the real and local readings of one marked scalar to come from one integer. | Derive that bound, or an equivalent way to rule out escaping denominators, from the definition. Merely agreeing on deeper finite tests and a real limit does not give it. |

**The next design question.** What must the definition keep, even when it forgets the presentation? The current examples point to the named input and the actual witnesses that pass from one operation to the next. [Two projections can disagree at every depth despite zero index loss](typed-reversal-in-a-zero-index-gauge.md). These are tests of a possible definition, not an assertion that the final definition is known.

Read the [AP-007 foundations PDF](../../manuscript/print/rebuild/manuscript.pdf) for full proofs, the [Markdown companion](../../manuscript/foundations-rebuild.md) for the modular research record, the [longer guided examples](GUIDE_DETAILS.md) for extra intuition, or the [roadmap](PLAN.md) and [proof index](README.md) for dependencies and open steps.
