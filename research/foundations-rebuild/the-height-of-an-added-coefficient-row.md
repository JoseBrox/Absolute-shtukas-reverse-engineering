# The height of an added coefficient row

**AP-007.34x8j26a, 1 January 2027.** [Proof, 23 pages](print/the-height-of-an-added-coefficient-row.pdf) · [TeX](print/the-height-of-an-added-coefficient-row.tex) · [Checks](../../computations/support/height_of_an_added_coefficient_row.py). Submitted for review.

## Which maps survive?

The positive filtration $b$ stays in the first block $A$ as $b\oplus0$. Extend a specified negative $o$ to a filtration $N$ on $A\oplus B$. Above height zero its steps project isomorphically to the corresponding steps of $o$. Below zero they intersect $A$ in the old steps and surject onto the extra rows $B$. In particular opposition is retained when $o$ opposes $b$. On the right give $A$ its actual modified lattice $E_v$ at each tested place $v$. All rows use the same sample.

1. **Keep the inclusion and projection on the right.** This forces $M_v=E_v\oplus F_v$. Write $G_z(M)$ for the ordered gain of the left flag $z$ on the right lattice $M$. If $o$ is tight, nonzero and of finite height, the minimum ordinary height of an extension giving $G_N(M_v)\ge a_v$ is
   $$
    \Phi(o)+\sum_v w_v (a_v-G_o(E_v))_+ .
   $$
   [Theorems 1 and 2](print/the-height-of-an-added-coefficient-row.pdf#page=3) include the finite penalty bound. The lower bound works even for a single prescribed test, with no common reference frame for the filtrations. A short element of an ideal in the number field gives the upper bound. One extra copy with a test-dependent $F_v$ suffices.
2. **Also keep the projection ranks of the negative at the first residue level of the tested prime.** No improvement is possible, regardless of height. More precisely let $\rho$ be actual first primitive specialization there and put $q^2=\|(\rho N)_+\cap B\|^2+\|(p_B\rho N)_-\|^2$. The increase is at most $\sqrt 2\,d(M,L_0)q$, sharply. [Theorem 9](print/the-height-of-an-added-coefficient-row.pdf#page=14) works with full physical lengths. [Section 7](print/the-height-of-an-added-coefficient-row.pdf#page=17) prices simultaneous protection at other places.
3. **Keep only the inclusion on the right.** The answer changes. The increase at no additional height is computed by relative primitive intersections at $E$ when the first projection can expand along the indicated nonnegative step by a given width. [Theorem 5](print/the-height-of-an-added-coefficient-row.pdf#page=10) gives the formula including atoms. The original positive reading stays unchanged cut by cut.

## Decision on the original sample

Use the [actual post-cut filtration and free negative retaining calibration](ordered-prime-costs-and-a-compensator-for-the-cut.md) at the inert prime $P$ above $S$, with the entire old right. Write $c$ for the positive reading and $g$ for that of this negative. We have $c>0$ and $c+g<0$. Keeping both arrows, the exact cost of breaking even is $-(c+g)\log S$. Removing the negative charge altogether costs $-g\log S$. Both have leading size, and [Theorem 14](print/the-height-of-an-added-coefficient-row.pdf#page=20) gives the same minima at the original penalty with the stated total distance bound. The split-five carrier and the calibration can both be protected. The first residue condition at $P$ cannot.

With only the inclusion, a specified common shift of the two opposite heights permits recovery of a positive fraction of the deficit at zero additional height. Even the literal shifted negative can agree with its old steps on every fixed cap eventually. The tested lattice projection has changed. Without shifting we get an exact intersection formula and make no claim of leading recovery. [Section 9](print/the-height-of-an-added-coefficient-row.pdf#page=22) keeps the coefficient-one height estimate and the full moving-place error on the same witnesses.

The height uses the supplied simultaneous arithmetic model and its orthogonal sum on coefficient rows. It does not replace the original physical metric. The result gives no identification of these extensions with a single old row.
