# One rational grid for quadratic 5-torsion and cubic 2-torsion

Two bounds for ordinary ideal class groups reduce to the same question.
How many rational points in $(0,1)$ can pass every fifteen-slot test
[defined here](torsion.md#the-grid)? The supremum $b_4$ ranges over
**all finite rational sets**, including sets unrelated to number fields.
The two sufficient upper bounds on $b_4$ remain **unproved**.

This [P1, D6](../../../MASTER_PLAN.md#p1--principal-deductions-and-consistency-checks)
research checkpoint starts at main `d430b32ae6e1bea3933073b8949045a11bb3282b`
and acknowledges [D-019 and S-020](../../../mailbox/CURRENT.md).
[CP-S18-CF, CF2](../serious-embedded-fields.md) deduces torsion estimates
from an upper bound on field counts with prescribed ramification support.
Here the input is a bound on rational points. We make no change to P0,
the shared assignments or the status ledger.

## Consequences of a grid bound

Write $\Delta=|\operatorname{disc} K|$ and $h_\ell(K)=|\mathrm{Cl}(K)[\ell]|$.
Set $T_0(x)=x$, $T_{i+1}(x)=2^{T_i(x)}$ and
$c(d,g)=T_5(2^{7(d+4)^4}(g+1)^6)$.

1. **Y3(b,c) · Conditional.** Given V and Y, both signs of a quadratic
   discriminant give $h_5\le364(1+b_4)\Delta^{1/3}$.
   The sufficient inequality $364(1+b_4)\le c(15,2)$ is **unproved**.
2. **Theorem Q and Q12(b,c) · Conditional.** For cubic fields of either
   signature, Q bounds $h_2$ in terms of $b_j$ for each $j\ge1$.
   The finer count gives $h_2\le(2+1380b_4)\Delta^{1/4}$.
   The sufficient inequality $2+1380b_4\le c(8,3)$ is **unproved**.
   **Q12(a) is held and excluded.** Its quantifier over choices and its
   stronger score are outside the claims here. The quadratic conclusion
   comes separately from Y3. The [weighted cubic estimate](weighted-cubic.md)
   strengthens the fixed-selection exponent to $9/40$ at $j=4$, without
   proving any bound on $b_4$.
3. **Q11 · Conditional.** Finiteness of **every** $b_j$ and the quadratic
   odd-prime torsion input give support estimates for specified solvable
   groups and for embedded quartic fields. The constant depends on the
   group and exponent. See [the hypotheses and proofs](torsion.md).
4. **SI-15 · Proved obstruction.** After removing the specified pair
   equations, every nonzero collective annihilator still has a monomial
   with **all fifteen** exponents at least $D>10^{105}$. Yet the explicit
   additional factors can be avoided for fewer than $10^{98}$ excluded
   values per step, including the pair cost, under the stated neighbour
   bound. A lower bound on degree gives no such lower bound on occupancy.
5. **SI-W · Conditional.** With the two simultaneous selections, the
   single **unproved** estimate $W\le c(8,3)$ on [short windows](slots_and_windows.md#si-w-short-windows)
   suffices for both target torsion bounds directly. No upper bound on
   $b_4$ follows from this implication. The alternative sufficient bound
   $d^W\le c(8,3)-14$ is also **unproved**.

## Evidence and reproduction

The [source review record](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/calibration_review.md#L5-L15)
reports three-way paper review of Y3(b,c) given V and Y, Theorem Q,
the conclusions of Q11 with their quadratic input, Q12(b,c) and its
cubic $g=3$ specialization. The [quadratic review](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/quadratic_review.md#L5-L17)
records the scope of the two signatures. SI-15 and SI-W have two-way
paper review in the source. These counts apply to the specified source
statements. The maintainer audit checked the adaptation, the stated assumptions and the
coefficient/avoidance budgets. The ordinary field selections remain inputs.
No formal verification, peer review or priority claim is made here.

From this directory, use Python 3.10 or later with assertions enabled.
Only the standard library is required.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B -I -S count_slots.py | diff -u count_slots.expected.txt -
```

**Exact computation.** The submitted Python 3.15.3 run and the maintainer rerun reproduced the [full transcript](count_slots.expected.txt)
byte for byte. The [checker](count_slots.py) counts the coefficients
through weight 191, checks the first nine layers by direct enumeration
and compares the degree and exclusion budgets. It gives $D/P_0=60\,466\,176$.
It checks the arithmetic of SI-15. The field selections, polynomial
identities and window cover are paper arguments. The program takes the
two pair counts as inputs and proves no grid upper bound.

## Source and licence

Adapted by [@artuskg](https://github.com/artuskg) in [PR #59](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/59)
from their *Serious Integers* source at commit `ae02e046331905e8a36c846843d247297fe6af96`.

<https://github.com/artuskg/serious-integers-public/tree/ae02e046331905e8a36c846843d247297fe6af96>

The [torsion note](torsion.md) separates the quadratic and cubic
hypotheses. [SI-15 and SI-W](slots_and_windows.md) adapt the first two
sections of the [original proof](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/slots_and_windows.md#L1-L165)
with distinct symbols for discriminant, degree and window occupancy.
The maintainer clarified the automorphism fibre and status language and added
the weighted cubic refinement. The [program](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/count_slots.py) and
[expected output](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/count_slots.expected.txt) are unchanged.
This contribution is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
No endorsement is implied.

## Next steps

1. Bound the size of a bad set inside one SI-W window, uniformly in its
   position and denominator scale. A bound by $c(8,3)$ would suffice.
2. Alternatively, construct a common nonzero polynomial of individual
   degree at most $c(8,3)-14$ on all injective window rows.
3. Review the choice quantifier and score of Q12(a) separately before
   using any stronger version of that assertion.
