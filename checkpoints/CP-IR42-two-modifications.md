# CP-IR42 — Fractional modifications and a height inequality

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). The starting comparison for the arithmetic application is [IR10.3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0339a0a02a1b21a85df4b5b7068d8426c701a0d1/research/independent/11-localized-height-bound.md). The new proof uses [Moriwaki, Main Theorem and Lemma 7.1](https://arxiv.org/pdf/alg-geom/9305005v1) and standard surface resolution, independently of the IR10 determinant. [Theorem and proof](../research/independent/44-two-modifications.md)

**BN-01/07, proved here, pending independent mathematical review.** On the auxiliary arithmetic surface, a first quotient imposes a common residue and a second measures the weighted evaluation. The source is initially a trivial Hermitian lattice on a Kummer cover. Both kernels are taken on the whole indicated integral Cartier divisors. The second image is a number-field fractional ideal with all finite valuations computed explicitly. Geometric generic semistability follows from the spacing $(\alpha+\beta)/d$ on the intermediate Kummer line. Symmetric induced metrics cancel the degree-two secondary forms. The normalized self-intersections have limits $0,-\log c$ and the mixed term is $\log c$. Corollary IR42.2 has a logarithmic cost per dimension in the first quotient. This gives an independent inequality for rational products, with no assumed arithmetic comparison in BN-01 and no use of a conjectural height estimate.

**Verification.** Run `python3 -B computations/CP-IR42/check_heights.py` with Python 3.12.14 and the standard library. The checker uses integer powers and rational arithmetic throughout. It tests (3) at $\alpha=1/q$, $\beta=1/(dq)$. The power family consists of $(a,b)=(A^n,B^n)$ with $1\le A\le7,\ 1\le B\le11,\ (A,B)=1,\ n=3,5,7,9,\ 2\le d\le n$, slopes $i/n$, $0\le i<d$, and coordinates $(-A/B)^i$ with factors $1$ or $-7c/30$. It uses both $q=2n$ and the least $q$ allowed by the spacing. The computed finite product raised to $q$ is checked against the scalar factor to power $q$ times $\gcd(c,(A+B)^q)$. For all coprime $1\le a,b\le30$ it also checks the two slopes $0,1/3$ at $q=6$ with three specified rational rows, using a certified lower approximation to $(b/a)^{2/3}$.

```text
power tests 4320 strictly negative heights 1762
mixed tests 1665
```

The finite tests check signs, repeated and nonprimitive coordinates, symmetry of the minimum and small specializations. The uniform geometric proof, including the Bott–Chern step, is symbolic. For review check especially the strict section in (5), vertical components in §3, the eigensection argument in §4 and the simultaneous induced metrics in §5.

1. Apply the estimate to rounded products using the published product-of-valuations bound. Keep the error from low exponents and the cost of the residue search explicit.
2. Seek higher-rank quotients or differently weighted lattices that reduce the remaining square-root loss. No conclusion yet for the original CB100 line or AHE Milestone 2.
