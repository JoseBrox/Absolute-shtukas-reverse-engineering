# CP-IR37 — Two-digit nonvanishing at weight four

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR29](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5cf12f8ca2e6c138cbfa7b4367c18280db05dd19/research/independent/31-overlapping-poles.md), [IR33](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b9e999aecd331e703e1415ff99f7bfa21855ae5c/research/independent/35-many-primitive-weights.md), [CB62](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/18c89df315c243e3d3ef35913f6ee34054b164b7/research/grh-comparison/37-cyclotomic-uniformizer-irregularity.md), [IR26](CP-IR26-prime-order-statistic.md). The [proof](../research/independent/39-weight-four.md) cites the interval and determinant precedents of Bachmann and Matsusaka listed in [references](../references.md).

**BN-06, proved here on the stated Coleman specialization, subject to independent review.** For a set of primes of lower relative density at least $20171/11975040$, the original unsmoothed weight-four class is nonzero modulo $p^2$. The alternatives in (18) distinguish order zero from order one. If order zero has density zero then order one alone gives a positive proportion within fixed relative intervals.

The cubic moment is the variable of a rational matrix pencil. A uniform nullity estimate gives a squarefree determinant after two projections losing nine dimensions. The key identity (8) restores the pole values and all regular contributions through two digits at once. The discriminant accommodates a different translation by the true cubic moment at each prime. The surplus in the product formula is $342907/725760$ in units of $m^3$.

**Verification.** Run `python3 -B computations/CP-IR37/check_weight4.py` from the repository root with Python 3.12.14 and the standard library. The checker uses $m=4,8,12$ and primes $7<p\le47$ for the interval, entry and rank tests, and $m=4,8$ and $7<p\le43$ for the discriminants. Besides the original pencil it checks a pencil with the measured fifth moment restored to test the rank gains without assuming the existence of exceptional primes. It integrates the piecewise bounds over rational breakpoints exactly. The finite computations do not prove the asymptotic statements.

```text
Germ checks 309
{'scaled_entries': 18634, 'isolated_entries': 12221, 'mixed_columns': 99, 'ranks_mod_p': 32, 'ranks_mod_p2': 26, 'atoms_removed': 57, 'translations': 5345, 'moments': 22}
{'pencils': 22, 'discriminant_valuations': 40, 'coefficient_bounds': 340, 'rank_gains': 14}
{'surplus': '342907/725760', 'density': '20171/11975040'}
```

1. Separate the first digit alone at this fixed weight. Infinitude of $p\nmid B_{p-5}$ does not follow yet.
2. Bound simultaneous large orders on the upper end of the weight distribution in IR26. The fixed-weight estimate leaves that uniform problem open.
