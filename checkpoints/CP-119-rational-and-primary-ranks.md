# CP-119. Rational relations and losses that survive every primary depth

16 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Previous checkpoint](CP-118-small-primes-and-crossings.md) · [Sources](../references.md#cp-119)

Starting main and D head 14327f1ee97eb010c231860e6dd84dca1b041e6c. Serial work by Main/D. Support S-020 CP-S18 at 34ca5f277db074f30787729f53ee217f60adce68, CP-S17 at 4d03c02269da0e02aa0e4bf7deacd87240fb0415, T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. No PR approval or merge. New proofs await independent review. No formal verification.

## 1. What happens on the actual harmonic packet?

Use the three distinct high lines on every plane with common weights $(jH_n)^{-1/2}$ and common threshold $a=F^{-1}(1/3)$ in upper normal tail notation. At a finite stage $b=2^n$ and each input has dimension $d$. A kernel of dimension $(3d-b)_+$ is forced even without any special incidences. Ranks of interest below are dimensions of **relations**. The loss of rank of the addition map from the rational to the binary field is their difference.

| Positions | $d$ | Forced | Rational | Binary | Extra binary |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 87 | 5 | 11 | 14 | 3 |
| 9 | 175 | 13 | 14 | 35 | 21 |
| 10 | 350 | 26 | 39 | 61 | 22 |
| 11 | 697 | 43 | 54 | 125 | 71 |
| 12 | 1393 | 83 | 123 | 236 | 113 |

At twelve positions the rational share of the total binary kernel is $123/236$. **After subtracting the forced dimension**, it is $40/153$. Neither proportion has been extrapolated. The [exact diagonalization](../computations/CP-119/harmonic.txt) gives the whole finite saturation group at twelve positions,
$$
             (\mathbf Z/2)^{63}\oplus(\mathbf Z/6)^{34}
                \oplus(\mathbf Z/12)^{15}\oplus\mathbf Z/36.
$$
Thus the successive extra layer dimensions are $113,16$ at two and $50,1$ at three. They vanish beyond these and at all other primes. These finite computations use the deterministic harmonic weights. Only the limiting comparison transfers to the random absolute weights by sorting.

**The limiting question has become sharper.** [CP119-H](../research/intrinsic-comparison/primary-phases.md) proves convergence at every fixed prime and depth, including repeated cuts and scalar matrices. [CP119-P](../research/intrinsic-comparison/persistent-loss.md) gives, on the harmonic packet, limiting normalized kernel length divided by depth **greater than $0.014$ at two and $3\cdot10^{-21}$ at three, uniformly in the depth** at this balanced point. More generally the positive lower bound of CP118-R survives every depth for all finite thresholds of total input mass at most one. These are bounds before subtracting the rational mass. The rational limiting value itself, including uniqueness, remains open.

In particular if the normalized rational kernel is at most $0.014$ in the chosen limit, the entire ordinary allowance fails already at two, however much entropy is allowed as a finite constant. If the ordinary comparison holds, **more than 1.4% of the ambient dimension must already occur in the rational kernel**. A proof of the characteristic-zero variance conjecture would therefore disqualify the present integral word lattices. It would remain of interest as a rational theorem.

## 2. A complete answer for a closely related model

[CP119-Q](../research/intrinsic-comparison/two-scale-rank.md) computes the exact limit for two weights in ratio two, with any strictly positive variance shares and three equal positive thresholds. Each rational Pascal box is a bivariate interpolation problem at three points. Dividing by explicit fibers and quadratic graphs computes the leading area in every characteristic other than two. At two all the graphs coincide. The fixed-depth phase theorem then compares to the saturated flat model.

At the same balanced threshold, with half the variance in each scale, the following outward bounds are [certified](../computations/CP-119/output.txt). The dimension obstruction tends to zero here.

| Limiting fraction | Lower | Upper |
| --- | ---: | ---: |
| Rational kernel and every fixed odd-primary reading | 0.062426 | 0.062427 |
| Binary kernel at every fixed depth, normalized by depth | 0.098147 | 0.098148 |
| Extra binary loss per layer | 0.035720 | 0.035721 |
| Rational share of the binary kernel | 0.636055 | 0.636056 |

Consequently at two the ordinary cost grows linearly without bound in the allowed depth, while every fixed odd-primary cost is zero. [CP119-P §§3–4](../research/intrinsic-comparison/persistent-loss.md) gives a separate strict rational improvement for every integer ratio via a symmetric power. For any prescribed prime choose two weights in ratio a positive power of that prime. **Three** positive cuts then have infinite ordinary cost at the prescribed prime. The two short unit-entry columns from CP113-T see the obstruction directly. This disproves the extension to arbitrary infinitesimal normalized weights, even when their one-color limiting laws are identical standard Gaussians.

## 3. What the common foundation must preserve

The invariant used in CP119-H is the distribution of $\log_p w$ modulo one with mass $w^2$. It is a point mass for a single progression and uniform for the harmonic packet. A change of basis valid modulo $p$ need not identify the integral cuts. In a tensor product each decrease of score in one factor costs a multiple of $p$. At depth $h$ at most $h-1$ such decreases contribute. This permits many simultaneous local changes even when adding their individual score ranges would diverge. Quantitative matching of the modular summands at adjacent scales makes the resulting errors summable. This is a fixed-depth Frobenius comparison on the original labels. It does not construct an action on arbitrary alphabets or identify this operation with all Witt operations.

Write $r_{p,h}$ for the limiting normalized kernel reading divided by depth and $r_0$ for the rational mass. The price test [CP119-P (2)](../research/intrinsic-comparison/persistent-loss.md) applies to each fixed presentation, including the projected fourth cut after elimination. Finiteness requires
$$
         r_0=\inf_{q,k}r_{q,k}=\lim_{h\to\infty} r_{p,h}
                              \quad\text{for every prime }p .
$$
Different depth limits at two primes would refute finiteness without solving the rational question. If equality holds, the remaining series in CP119-P must still be paid for. This supplies a common arithmetic test on the placed objects even for scalar arrays with different shifts. It leaves the degree, coherent mixed transports, unrestricted planar realization and arithmetic applications dependent on the open comparisons. The counterexamples do not apply to the external programmes without an identification of their integral objects.

## 4. Verification and removal

From the repository root with Python 3.12.16 and the standard library, assertions enabled, run

~~~sh
python3 computations/CP-119/check.py
python3 computations/CP-119/harmonic.py
python3 computations/CP-119/replay.py
~~~

Compare [output](../computations/CP-119/output.txt), [harmonic cases](../computations/CP-119/harmonic.txt) and [second reductions](../computations/CP-119/replay.txt). All three ran. The second program may take minutes. The third reads the recorded second output.

* [check.py](../computations/CP-119/check.py) verifies the character inverse prefix sums through 512 at six primes, and 2,142 box checks in characteristics 3, 5 and 101, including forced factors, emptiness and reduced even orders. It checks the isolated order-two graph exception at two. The finite checks are controls, not proofs of the asymptotics. The Gaussian bounds use rational Taylor bounds with the first omitted sign and Machin's identity for $\pi$. For the area integral set $x=aX,y=aY$. The density gives $16a^6/\pi$ times the integral of $XY(XY C_1)e^{-a^2(X^2+Y^2)}$ on the square of side three. Expand the exponential to degrees 23 and 24 in its nonnegative argument with alternating signs, using the quantile enclosure at the appropriate ends. Integrals of the positive parts reduce by reflection to monomials times $(c-X-Y)^2$ on the lower triangle. Nonnegativity of the area follows from the dimension proof.
* [harmonic.py](../computations/CP-119/harmonic.py) encloses all signed scores for $4\le n\le12$ by integer square roots and uses the certified interval for $a$. It forms the CP113-T strip incidence matrix, takes sparse unit pivots and diagonalizes the remainder by Euclidean integer row and column operations. Once a pivot divides its row and its column is cleared, that row can be cleared without affecting the remaining matrix. No divisibility order on the diagonal is needed. It also checks the binary dimension by bit elimination before any integer elimination.
* [replay.py](../computations/CP-119/replay.py) rebuilds the transpose by a different enumeration and performs successive unit elimination and division by $p$ to depths four, three and one at primes two, three and five. It compares all these layer dimensions with the recorded diagonalization. Its floating-point membership check is secondary to the integer enclosures in the first harmonic program.

The external representation input to CP119-H is the tilting theorem recorded in [references](../references.md#cp-119). Removing it leaves the rational calculation, odd-prime agreement for the ratio-two example, the rational integer-ratio improvement and the finite harmonic checks. It removes the present transfer proof at arbitrary primary depth. No general arithmetic tensor existence theorem or conjectural degree was used.

## 5. Next steps

1. On the balanced harmonic law compare the persistent lower bound at two with a certified upper bound for **any** other primary reading or the rational kernel. Use the actual uniform phase law. A strict separation would settle the negative direction.
2. On the rational side generalize the weighted-order calculation from two variables to more Pascal factors, with error controlled as the number of logarithmic bands increases. The three quadratic graphs in CP119-Q are special to two variables.
3. If all limits agree, bound the nonnegative series in CP119-P (2) against CP113-T (5) and the separate projected allowance. If they differ, change the integral realization and retest the same columns before using it as a degree.
