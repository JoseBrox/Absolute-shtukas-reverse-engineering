# CP-IR76 — Linear degrees for division points and unequal powers

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9acfe0d67e2711ce7b89da2e9d44a4420f169bf/research/independent/49-logarithmic-lines.md), [IR53](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8eafcc4e3d5ad75ef9f1d581daef5d4396bb5ce4/research/independent/55-uniform-obstruction.md), [IR58](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3b5ce7ab0eca3781d19004a0b92bdab876ee5054/research/independent/60-residue-tensors.md), [IR59](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f2a642f018d8b3c916ba91585ea2d6c4b683a7f1/research/independent/61-recurrences.md) for the geometric argument only, [IR60](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9cd78fcaefcd2ed0652d168cb38aa45c50b454f/research/independent/62-fourier-towers.md) and [IR67](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1466e8e37618bf9b817e03c47460681a7c5e824e/research/independent/69-mean-height.md). [Main proof](../research/independent/78-linear-degree.md) · [Elementary height estimates](../research/independent/78a-weak-pair-height.md) · [Checks](../computations/CP-IR76/check_division.py)

**BN-01, BN-02, BN-09. Conditional.** For nonzero algebraic $x,y$ with $x^m+y^n=1$, unless both coordinates are torsion,

$$
        \min(m,n)\ll[\mathbf Q(x,y):\mathbf Q].
$$

For $m=n$ the order is optimal by $x=y=2^{-1/n}$. For a fixed closed subvariety of a torus, any $N$-th root of a point off the contained torsion cosets has degree $\gg_V N$. The field input is (4) of IR76, with one exceptional set over all fields and cost $(1+l)^2(1+\log(2d)+\delta_F+\max r_i h(\theta_i))$ for $l$ generators. A geometric growth schedule for the exponents of the auxiliary cyclotomic levels removes the old factor involving the largest relative degree.

**Unconditional part.** If the two coordinates are multiplicatively dependent modulo roots of unity and are not both torsion, the first inequality holds with constant **one**. The elementary argument factors a trinomial over the cyclotomic coefficient field and treats repeated exponents by a norm bound. The common-power assertion in multiplicative rank one and both height estimates of IR76a are also unconditional.

**Inputs and limits.** The relevant versions of the external adelic comparison, abc packet calculations and Vojta geometric witnesses are recorded in [CP-IR53](CP-IR53-uniform-obstruction.md) at the [IR51 pins](CP-IR51-december-audit.md). These include the hypotheses of IR53 §§1, 7, 9. We require no final Diophantine inequality as a hypothesis. [§7 of the proof](../research/independent/78-linear-degree.md#7-what-the-bounded-degree-theorem-gives-directly) isolates the unknown additive constant in a direct application of the bounded-degree theorem. The marked line accounts for the two finite deductions. The scalar proof can be stated in ordinary heights and still relies on the global tensor comparison. The bounds have no claimed algorithm, Lean verification or independent proof certification. A priority literature review would be needed before making a novelty claim.

**Checks.** With Python 3.12.14 and SymPy 1.14.0 run `python3 -B computations/CP-IR76/check_division.py` at the root.

```text
12480 cyclotomic schedules, 51363 Fourier changes
All strict extrapolation and degree margins verified
1716 Gaussian trinomials, 1682 nontorsion factors, 218 torsion factors, 517 signed factors of degree >= j
```

The exact integer test for (5) uses $b=2,\ldots,1024$ and $10^4,10^5,\ldots,10^{20}$, $c=2^{-h}$ for $h=4,12,31,512$ and node factors $1,15,1234$. The exponent check takes the strict margins in the extrapolation and Bézout argument of IR76a. Factor the trinomials in §6 over $\mathbf Q(i)$ with $2\le L\le22$, $0<j<L$, and both coefficients among the fourth roots of unity through degree twelve and among the two signs above that. Verify that every common root with the conjugate reciprocal has order dividing $24\gcd(L,j)$ and test the factor lower bounds, including the sign cases of the last paragraph. These checks cover arithmetic examples only. They do not prove the uniform comparison.

**Next.** Review the external comparison and IR53–IR67 transfer and seek a short presentation of arbitrary fields with controlled relative generator heights. The all-field bound polynomial in the logarithm of the degree, linear in $1+\delta_F$, and the independent shtuka positivity problem remain open.
