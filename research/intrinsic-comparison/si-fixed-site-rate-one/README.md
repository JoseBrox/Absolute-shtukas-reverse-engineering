# Crossed wires at four fixed sites have rate one over characteristic-zero fields

**SI-R1 · Proved here.** For every characteristic-zero field $K$, including
every number field and $\mathbb Q$, the supremum of the normalized
single-block scores is $R_K=1$. The maps act on the original four sites.
No positive finite copy count attains this supremum.

This research note addresses [F0.7b](../README.md) and the crossing test in
[the operative plan](../../../MASTER_PLAN.md#operative-programme-after-cp-121-and-cp-122).
It acknowledges [D-019 and S-020](../../../mailbox/CURRENT.md) at base
`a1f3f5c73c7434c8e8534b1435222e2f887a1ea6`. It makes no change to the
shared assignments or status ledger. No intrinsic arithmetic realization,
marked lattice comparison or integral specialization is claimed.

## The four sites

Let $G_n=\mathbb F_2^n$, $N=2^n$, and order the legs $a,b,c,d$. The input is

$$
 \mathrm{Cl}^{\otimes n}=\sum_{x,y\in G_n}(-1)^{x\cdot y}
 e_x\otimes e_y\otimes e_x\otimes e_y.
$$

For positive $n,A,B$ use four independent local matrices over $K[s,s^{-1}]$
of sizes $A\times N,B\times N,A\times N,B\times N$. A realization means

$$
 \sum_{x,y}(-1)^{x\cdot y} a_{ix} b_{jy} c_{hx} d_{ly}
 \ \in\ \delta_{ih}\delta_{jl}+sK[s]
$$

for every output entry. Negative powers must cancel **after summation**.
The constant tensor is one pair of identity wires $I_A^{ac}\otimes I_B^{bd}$.
There are no auxiliary sites, regroupings across legs or extra summands.
Define $R_K=\sup\{\log_2(AB)/(2n)\}$ over these realizations.

## Results and checks

- **SI-J · Proved here.** [Finite jets](proof.md#2-si-j-finite-jets-over-the-ground-field)
  give $A=B=2^m$ at $n=m+k>0$ whenever $m<2^k$. Take $m=k^2$, $k\ge5$,
  to get scores $k/(k+1)$. The $ab\mid cd$ flattening gives the matching
  upper bound one.
- **Finite non-attainment · Paper corollary.** For one unassisted block,
  [Theorem 1.16 and Corollary 1.17(i)](proof.md#finite-non-attainment)
  give $A+B\le N+1$ and $AB\le N(N+2)/4<N^2$ for $N=2^n$, $n\ge1$.
  Symmetric wires satisfy $A=B\le 2^{n-1}$, so the overhead is at least
  one copy. The optimal sides are $1,2,4$ at $n=1,2,3$ respectively.
  Restricting the three-copy $5\times4$ degeneration gives $4\times4$.
  The general fixed-copy optimum remains open.
- **SI-C · Proved here.** The [Kummer curve](proof.md#3-si-c-rectangles-from-a-multiquadratic-curve)
  gives $A_0=N-e-2g$ by degree and $A_1=N-e-g$ at a general point,
  each when positive, with $B=b=2^m$, $e=mb/2$, $g=1+(m-3)b/4$ and
  $1\le m\le n$. The [elementary formal-series argument](certificates.md)
  recovers $A_1$ without the curve theorems. Moving split fibres and
  truncation give rational maps with no increase in the copy count.
- **SI-F · Exact computation.** The [two interpolation tests](certificates.md#3-two-fixed-interpolation-tests)
  apply to $(n,m,A_1,b)=(8,5,159,32)$ and $(9,6,271,64)$. They certify
  matrix ranks. The fixed nodes use a splitting field. The proof of the
  rational blocks is on paper.
- **SI-P · Conditional.** [Three specified laws](proof.md#4-si-p-the-conditional-price-consequence)
  imply $H(\mathrm{Cl})\ge10\ln2$. They admit a functional with value
  $11\ln2$. We do **not** claim unconditional $H(\mathrm{Cl})=10\ln2$
  or establish the additional plane-price laws.

## Relation to earlier work

[CP-118 §2](../../../checkpoints/CP-118-small-primes-and-crossings.md#2-audit-of-the-serious-integers-proposal)
at [9c82fed](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/9c82fed30142cc2ada20e2505df11d19dace2644)
records the [plane price](../serious-crossed-wires.md) under operations
allowing auxiliary sites. The [quadratic descent](../serious-quadratic-descent.md)
and [integral jets](../serious-integral-jets.md) at
[3a84817](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3a84817687d89930e2ace2f09c296dcb62121db1)
address different finite and arithmetic questions. The $4k+2$ family
with sizes $10^k,7^k$ has limiting score $(\log_2 70)/8<1$. Changing a
fixed overhead leaves that limit unchanged. SI-J instead has
$\log_2(AB)=2n-o(n)$. These earlier results are context only. The proofs
here are independent of those results. No priority claim is made.

A 16 December 2026 overlap check at the recorded base covered 31 branch
heads and 29 pull-request heads (38 distinct tips), including 13 open
requests, 28 issues and 420 discussion comments. No matching theorem
or pair of finite certificates was found in that search. This is a
bounded comparison, with no claim about other forks or later work.

## Sources and verification

Adapted from [*Serious Integers*](https://github.com/artuskg/serious-integers-public/tree/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-24/repro/wires) by **artuskg**.
See [E959–E964](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-20/ACTIVE_ERRATA.md?plain=1#L959-L964)
and the [full claim records](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-20/FIVE_BIN_FRONTIER_FULL.md?plain=1#L5874-L5920)
`CLM-W24-E5R9-001`, `CLM-W24-T53SHARP-001` and `CLM-W24-T53RATE-001`.
This contribution is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The proofs have been reorganized, the field and residue conventions made
explicit and the finite checks independently implemented. No endorsement
is implied.

E964 records the Lean 4.34.1 kernel verification of $R_K=1$ in
[`RateJets.lean`](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-24/repro/wires/RateJets.lean#L711-L787), which imports
[`Frozen.lean`](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-24/repro/wires/Frozen.lean).
The general theorem quantifies over `K : Type` with `Field K` and
`CharZero K`. The public sources have the following SHA-256 digests.

```text
e17314a3f71ff12359985ac623f25b4d24f1f67b33ed6090b1115fc75ab011f8  Frozen.lean
6b92429a77bc7c4924ddd4c0e42df43e4b1f47ff495360f3fec60a122a070ccd  RateJets.lean
```

The exported types, with the namespace on the realization made explicit,
are

```text
Jets.blocks (K : Type) [Field K] [CharZero K] (m k : ℕ)
    (hn : 0 < m + k) (hr : m < 2^k) : Frozen.Realizes K (m + k) (2^m) (2^m)
rate_one_charZero (K : Type) [Field K] [CharZero K] : Frozen.rate K = 1
rate_one (K : Type) [Field K] [NumberField K] : Frozen.rate K = 1
rate_rat : Frozen.rate ℚ = 1
```

**Verification boundary.** The finite computations were run independently
with Python 3.15.3. The kernel check covers SI-J and the supremum SI-R1.
The stronger bound $A+B\le N+1$ and finite non-attainment are paper
results, as are the rectangular constructions and price argument.
No fresh Lean build was performed for this note.

### Reproduction

1. In a clean copy of this directory, verify `SHA256SUMS` and compare the
   checker output using Bash and Python 3.10 or newer with assertions on.

   ```bash
   set -euo pipefail
   shasum -a 256 -c SHA256SUMS
   python3 -IBS check_sharp_jets.py | diff -u sharp_jets_receipt.txt -
   ```

2. The public [replay instructions](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-24/repro/README.md#offline-verification)
   use [`replay.py --run wires`](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-24/repro/replay.py) for the Lean modules
   and [`wires/check_minors.py`](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-24/repro/wires/check_minors.py) for the separate
   rectangular tests. To replay just the rate proof, put the two sources
   matching the hashes above in a clean writable directory. Use Lean
   4.34.1 with Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`
   and set `MATHLIB_LIB` to the prepared import path including its
   dependencies.

   ```bash
   set -euo pipefail
   export LEAN_PATH="$PWD:$MATHLIB_LIB"
   lean --version
   lean -o Frozen.olean Frozen.lean
   lean -o RateJets.olean RateJets.lean
   leanchecker -v --fresh RateJets
   lean --stdin <<'LEAN'
   import RateJets
   #check Jets.blocks
   #check rate_one_charZero
   #check rate_one
   #check rate_rat
   #print axioms rate_one_charZero
   #print axioms rate_one
   #print axioms rate_rat
   LEAN
   ```

3. Confirm the guards and conclusion above and check that the only
   axioms reported are `propext`, `Classical.choice` and `Quot.sound`.

## Next steps

1. Independently review the transition from the extraction identity to
   rational Laurent maps, including the two specializations at zero.
2. Determine whether both wire sizes can be kept above a fixed positive
   fraction of $2^n$ along an unbounded sequence of copy counts.
