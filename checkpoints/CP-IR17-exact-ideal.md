# CP-IR17 — Exact two-zero ideal on the marked AT-1 fiber

Independent all-lines experiment, BN-05 / F0.5c-A, branch `research/independent-all-bottlenecks`, scope issue #20. Use the actual $E_{96/215}$ at weight four and coefficient prime two, with $S=\{2,3,5,7,17,43,\infty\}$ and the original marked Tate pairings. Main pin `a26553bc902baaeecc984869e18ca43cecc0be38`. The direct inputs are the integral lifting theorem of IR15 at `7c6db06a911a2e2a73a34dd58c7f7e52254fcffe` and the projected modulo-sixteen reference of IR16 at `c1f533ad73416ab7078748f0f92f315f0ea1efa0`. Use the scalar and ideal conventions of A211 and CB93. [Issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20) · [AT-1](../research/benchmarks/marked-comparison-atlas.md) · [CP-IR15](CP-IR15-strict-119.md) · [CP-IR16](CP-IR16-projected-lift.md) · [A211 at `2a815ce`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-finite-filtration-and-two-zero-test.md) · [CB93](../research/grh-comparison/79-exact-stable-rank-and-coupled-tail.md#cb93-audit-and-incorporation-of-a36s-exact-arithmetic-result)

## The marked readout

On the pinned inputs, the next bit of the primitive kernel scalar is $b/4=1\bmod 2$. In particular $b\in4+8\mathbf Z_2$, so $v_2(b)=2$. In A211's notation, if $y_0$ is a primitive generator of the $\eta$-kernel in the integral free quotient, $H'(y_0)=8b$. The exact original two-zero ideal is therefore $(0)$ in $\mathbf Z_2$. Indeed, an integral class with both first marks zero has free part $t y_0$. Its second mark vanishes only if $8bt=0$, so $t=0$. All normalized pairings kill the torsion, and the original scale on the third mark gives the same zero ideal. [Dyadic evaluation](../research/independent/18-dyadic-next-digit.md) · [Odd and real evaluation](../research/independent/19-odd-next-digit.md)

IR15 gives a genuine integral lift of the prescribed reference $y_8^*$ and identifies $b/4$ with $(H'-\eta)(Y_8)/32\bmod 2$ for a lift at modulus $256$. IR16 gives the five projected reference primitives used for the next-digit comparison. The fixed dyadic moment and reference corrections each contribute $1$ modulo two. They cancel, leaving the additive Hilbert functional $(\alpha_0,-10)_2+(\alpha_\Sigma,-5)_2+(\delta_1,10)_2$ of the global binary projection differences. The odd and real calculations determine that functional using the actual local lifting constraints. The Weil pairing pairs the labels at $5$ and $7$ as $(7,9)$ or $(15,1)$, modulo $16$. Their bits cancel in either case, and the remaining places give total $1$.

## The integral image of the normalized marks

Choose $y_1,y_0$ in the torsion-free integral quotient as in CB93/A211, with $\eta(y_1)=4$ and $y_0$ a primitive generator of the kernel of $\eta$. On this basis, CB93's normalized congruences, IR3 and the new bit give

$$
\eta=(4,0),\qquad H'=(4+8a,32u),\qquad Z'=(8c,32v),
\qquad a,c,v\in\mathbf Z_2,\quad u=b/4\in\mathbf Z_2^\times,\quad v=d/4 .
$$

Subtracting $(1+2a)\eta$ from $H'$ and scaling the second row by $u^{-1}$ gives the exact Smith factors $(4,32)$ of the normalized pair. The determinant has valuation $7$, and the image in $\mathbf Z_2^2$ has index $128$. Moreover,

$$
Z'=\frac{v}{u} H'+\left(2c-(1+2a)\frac{v}{u}\right)\eta
$$

as functionals on the integral quotient, with both coefficients in $\mathbf Z_2$. Thus the full three-mark image in $\mathbf Z_2^3$ has rank two and the same two nonzero Smith factors. By A211, adding any finite set of good auxiliary primes leaves the integral cohomology and these readouts unchanged. The Smith factors refer to the displayed normalized marks. [CB93](../research/grh-comparison/79-exact-stable-rank-and-coupled-tail.md#exact-remaining-scalar-and-new-compensation-bound)

## Reproducible checks

Run the following commands from the repository root with Python 3.12.14 and the standard library.

- `python3 -B computations/CP-IR17/check_dyadic.py` checks the root phase certificates in both marked dyadic scales, verifies the norm and correction values, and checks 11,520 moment coefficient identities. [Dyadic checker](../computations/CP-IR17/check_dyadic.py)
- `python3 -B computations/CP-IR17/check_odd.py` checks all 35 Hilbert mask columns and invariance under the simultaneous norm-sign change at all six odd and real places. It replays the marked $E[16]$ phase table and the 32,768 vertices and 163,840 edges of the mod-eight projected reference, tests the local lifts and their homogeneous variations, and gives Hilbert functional $1$ for each common Weil label $7$ and $15$. [Odd and real checker](../computations/CP-IR17/check_odd.py)

## Scope and next steps

This settles the exact original two-zero ideal on the pinned AT-1 fiber. The full values of $b,d$, the next $d$ bit and integral liftability of IR16's particular modulo-sixteen reference remain open. The experiment is ready for independent review of the marked normalizations, the local phase calculations and the passage to the integral ideal. The fixed-fiber result leaves the uniform arithmetic comparison and all promotion gates open.
