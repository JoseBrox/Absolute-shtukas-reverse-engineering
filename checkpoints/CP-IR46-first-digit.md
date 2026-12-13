# CP-IR46 — First-digit nonvanishing at weight four

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct proof inputs [IR37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1af328332870a1eef0f76f8c145735e46cec3b2b/research/independent/39-weight-four.md) and [IR45](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bd429262ab9c475185cd1f61ef1db48ae73c952d/research/independent/47-archimedean-discriminant.md). The interpretation in the project also uses [CB62](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/18c89df315c243e3d3ef35913f6ee34054b164b7/research/grh-comparison/37-cyclotomic-uniformizer-irregularity.md). [Complete proof](../research/independent/48-first-digit.md)

**BN-06, proved here with a finite integer certificate, pending independent mathematical review.** For $X$ tending to infinity the number of primes in $(4X/147,X]$ with $p\nmid B_{p-5}$, divided by $\pi(X)$, has lower limit greater than $1/9000$. In particular $Z_{\mathcal A}(5)$ and $\zeta_{\mathcal A}(1,4)$ are nonzero. This gives a positive proportion with $j^0_{p,4}=0$. It does not bound the upper tail of the other orders and leaves the growing-weight criterion IR26 open.

The discriminant is nonzero by a rational interpolation and projection argument. At the real place the negative cubic bound is obtained after imposing two short families of prescribed zeros. At finite places the proof uses complete residue classes, exact integral Taylor coefficients and shifted Gauss valuations. The prime number theorem compares the resulting integrals against the product formula. The certificate is a finite part of this proof. No inference from sampling Bernoulli numerators enters the density estimate.

**Reproduction.** From the repository root use Python 3.12.14 and the standard library with assertions enabled.

```sh
python3 -B computations/CP-IR45/check_arch.py
python3 -B computations/CP-IR46/check_first.py
python3 -B computations/CP-IR46/check_local.py
```

The first output is in [CP-IR45](CP-IR45-archimedean-discriminant.md). The other two give

```text
Exact integer and rational certificate
Archimedean lower bound 0.1430686 0.0140811 0.2415248 => 0.3986745
0 to 3/10 -7.6135069
3/10 to 4/5 119 chambers -12.5536736 0.0621547
4/5 to 2 142 chambers -19.4430808 0.1526613
2 to 106/25 228 chambers 2.1477818 0.0000000
106/25 to 147/5 36.8678798
Nonarchimedean lower bound -0.3797835
Total lower bound 0.0188911
Local shapes for elimination and angular determinants 58 127
decompositions 21 shared classes [2] left valuations [-19, -18] minimum error valuation 2
all local moment arrays 143
```

The main certificate computes the rational bounds in §§3, 5–7. Its bivariate polynomial elimination uses a power-of-two encoding with a proved digit bound. It reconstructs the determinants for the shifted valuations by interpolation and separates the roots by pairwise coprime squarefree polynomials. Every displayed strict inequality for the final totals uses the fractions before printing. The supplemental check tests the signed partial-fraction identity at primes $31,37,41,43,47,53,59$ with numerator powers $0,7,18$ and the ten given centers, including class zero. It separately reconstructs all local moment arrays appearing in the proof from the rational jets. These last tests are additional controls.

1. For review check especially the complement minors in §2, the shortened slit in §3, the class-zero contribution and the sign of the deleted poles in §4, and nonnegativity of the coefficients after the flow adjustment in §6.
2. Seek analogous bounds for other individual weights and the order statistics in IR26. Keep the unsmoothed intrinsic order distinct from the original logistic family.
