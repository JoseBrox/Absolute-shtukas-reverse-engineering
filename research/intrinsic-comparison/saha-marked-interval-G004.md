# A marked interval criterion on the CP410 square

**Proved on the fixed CP410 graph; independently reviewed (G-004 / D-Saha-I).** Use CP410's original CP403 square, with source coordinates `x0,x1,x2,x3` and output words `01,12,23,30`, in that order. The actual equations are `y_i=d_i x_i+x_(i+1)` cyclically, with `d=(2,2,2,1)`. The results below compare labelled graph submodules; none identifies the abstract Gaussian model, cone or source limiting pairing.

## 1. Literal native Rees depth test

Let O be a DVR, π its uniformizer, R=O/(π^h), and write a for a nonnegative vector of caps on the eight marked coordinates. At common denominator π^h write a graph point as (z,Mz)/π^h. Its admitted source residues are the kernel K(a) in R⁴ of the actual constraint matrix C(a): take source row j to be π^(a_j)e_j and target row i to be π^(a_(4+i))M_i, with powers at least h read as zero. This is the depth-h part of the actual Rees lift modulo integral graph points. The labelled graph residue is (z,Mz); projection to z is injective, so source calculations preserve marked graph containment. Compare caps a, b and their native entrywise sum a+b.

The lower inclusion K(a) ∩ K(b) ⊆ K(a+b) always holds; indeed each individual kernel is contained in the combined kernel. The upper inclusion holds exactly when
```
row C(a+b) = row C(a) ∩ row C(b)  in R^4.
```
Proof: for the perfect coordinate pairing over R, ker C = (row C)⊥ and every submodule equals its double annihilator. The latter follows by putting its generators in Smith form over O and reducing: a coordinate ideal π^e R has annihilator π^(h-e)R, and invertible coordinates transport the pairing contragrediently. Taking annihilators of K(a+b)=K(a)+K(b) gives the displayed criterion. At h=1, constrain exactly the rows whose cap is zero. In that case the left side is the span of constraint **labels** retained in both profiles; the right side is the intersection of their spans. An equality of scalar lengths is not this criterion.

### Depth-one obstruction and genuine higher-depth control

- At p=2 let a release only source x1 and b release only target word 01 (release means cap 1, all others 0). Both individual kernels are zero. The sum admits z=e1 because M e1=(1,2,0,0), so only output 01 is nonzero modulo 2. Thus the upper inclusion can already fail at depth one on this native square.
- Put a=(0110;1100) and b=(1101;1010), listing the four source and four target caps in physical order. Modulo 2, K(a)=span(e1,e2), K(b)=span(e1,e0+e3), and K(a+b) is their sum. Both inclusions hold. Modulo 4 the unchanged a and b force every coordinate of their individual residues to be even. In the combined caps (1,2,1,1;2,1,1,0), z=e1 is admitted but not in the sum. More precisely K(a+b) consists of z0 and z2 even, z3=−z0, and z1 arbitrary. The sum is its even-z1 submodule, giving quotient F₂. At h≥2 every combined residue is a multiple of 2^(h−2); division by that common factor identifies each of the three kernels with its h=2 kernel. Thus the same quotient persists at every h≥2. The matrix and profiles have not changed.
- Equal lengths can give opposite depth-one answers: a=(0100;1000), b=(0010;0100) yields separate lines span(e1), span(e2) and their plane. Instead a=(1100;1000), b=(0101;1010) yields the same line span(e1) twice, and the combined plane span(e1,e0+e3). Both triples have dimensions (1,1,2).

A physical rechart acts by permutation on source and target axes, and conjugates the constraint matrix accordingly, provided the marks are carried too. Thus it transports the literal kernels, sums and obstruction. Freezing the old mark names is not this transport.

## 2. Do not substitute strict support before reduction

A different operation takes the ordinary graph supported on a literal set over O **first**, then reduces. Congruence support instead first reduces and asks that the forbidden coordinates vanish there. They are not interchangeable. An exact hostile control on the same square uses the physical word signs B_i, +1 on source x_i and on words containing i, −1 elsewhere. Interpret a profile as keeping axes where it is ≥0. Set ξ=−B₂−B₃, η=B₂, with thresholds zero and sum −B₃. The three strict sets of source lifts are respectively
```
Lξ = span(e0,e1,e2−2e3),   Lη = span(e2),   Lξ+η(profile) = span(e1).
```
Indeed the first mask removes only output 23; the second retains x2 and outputs 12,23; the third retains x0,x1,x2 and outputs 01,12, hence imposes x3=0, 2x2=0, x3+x0=0. Over Z₂ the strict third lift therefore has x0=x2=x3=0. After reduction modulo 2 the intersection of the first two displayed reductions contains e2 but the third reduction does not. In the congruence-support interpretation the third module instead contains Ann(2)e2, repairing this lower control. This comparison uses thresholded signed profiles, not an assertion that signed profiles are entrywise nonnegative caps or that the two native operations are identical.

## Exact defect size

The [determinant refinement](saha-marked-interval-defect-index.md) computes the length of the upper defect for arbitrary caps and depth. On this fixed matrix all odd primes except 7 give the same answer; the contribution at 7 is determined by the gap between the capped source and output depths. The refinement also records the binary depth-two defect distribution.

## Checks and boundaries

The construction and hostile passes were independent. The [exact replay](../../computations/check_saha_marked_interval_G004.js) enumerates the displayed native cap fixtures over Z/2, Z/4 and Z/8 and all 65,536 ordered depth-one binary cap pairs at 2; 35,672 meet the upper inclusion, 29,864 fail it. The count is only a reproducibility check, not the proof. Separate signed-mask controls directly checked the strict/congruence boundary and physical transport. The source [coefficient-profile axiom](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Defs.lean#L63-L72) concerns the specified Gaussian model at depth one. These native tests are not counterexamples to that axiom and do not supply a map from that model to CP410. CP410 already computes marked lengths and lift tests; the new question answered here is the interval inclusion for a pair of profiles and their sum, with a precise labelled criterion and explicit limits.
