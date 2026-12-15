# CP104-A. What the Artin and Schanuel arguments actually require

[CP-104](../../checkpoints/CP-104-artin-periods-and-arbitrary-stars.md) · [Earlier source audit](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md) · [Finite coefficient realization](../../manuscript/65-witt-frobenius.md)

## 1. What can and cannot be inferred

The December releases have different proven or asserted endpoints. The [MIT project-zeros verification](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) reports that the checks pass for the stated Artin holomorphy target. The following Lean source trace uses the [same pinned mirror as CP-096](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src). It is a reading of selected modules, without a new kernel build. For OpenAI use the [pinned preprints](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). We have not verified the full proof chains of the preprints.

- The [OpenAI ERH corollary and explicit limitation](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L111-L122) place zeros **and poles** of Artin functions in the strip on the critical line. [Its Heilbronn argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1720-L1769) uses cyclic restrictions and gives holomorphy at simple Dedekind zeros. The ERH prime criterion near lines 1553–1605 measures a single class on multiplicative bands. An estimate at square-root scale allowing errors of either sign does not control the sign of a resonant coefficient at that scale.
- The [OpenAI Schanuel manuscript](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L151-L209) states the complex conjecture for all tuples. The argument uses arithmetic control of periods at algebraic points and on moving sheets. It does not get the full transcendence assertion just from a height inequality for algebraic points. The pinned Alpöge–Anonymous–Claude target list does not supply an analogous complex Schanuel theorem. We have no impossibility theorem about their methods.

For the purposes of comparison the right question is which additional estimate would allow the other proof to continue. Even a negative example for a particular implication is much weaker than a separation of two entire research programmes.

## 2. Source audit of the Artin mechanism

Within project-zeros the [final statement wrapper](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/Statements/ArtinHolomorphyProved.lean) points to M13623. Here and below a module Mxxxxx means `P/Mxxxxx.lean` in the pinned source directory.

| Proof input | Role verified in the source |
| --- | --- |
| M13623, M86128, M66326, M42831 | Two inputs are visible at the last assembly. The arithmetic-system package includes degree, estimates and change of base. The additional theorem `w314569` supplies `w850815`, a quantified profile and cost estimate specified in M33881. |
| M18124, [M20676](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M20676.lean#L26-L79), M29129 | Induce to a Galois extension of the rationals, use Brauer data and the analytic package, and obtain nonnegative orders using the frequency-by-frequency condition. For a nontrivial irreducible the invariant dimension vanishes. |
| M44806 `w799234` | At unramified primes the weight of $c$ counts residue embeddings intertwining $c$ with the $p$-power map, divided by the degree. It is the probability measure uniform on the arithmetic Frobenius class. |
| M92361, M46108, M36324, M68669, M39771, [M45704](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M45704.lean) | The extra estimate is combined with field and analytic controls to give `w285283`, an upper bound for common families of localized nonnegative packets. The start indices must be separated for packets with the same group label. |
| [M98670](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98670.lean), M41277, M04716 | The spectral datum has a prime-power logarithmic derivative identity. Its order kernel at height $\gamma$ is a linear combination of analytic orders. The required property `w959766` is positive semidefiniteness on arbitrary complex vectors on the group. |
| [M90937](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M90937.lean), [M32764](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32764.lean), M45707, [M71019](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71019.lean) | A negative direction creates the oscillating target, packet approximation with two controlled errors, separation of scales and the final contradiction. |

**Precise reading of the proposed explanation.** Put $G=\mathrm{Gal}(L/\mathbb Q)$, $d=|G|$, $s_p(c)$ the above weight. Write $a=j\log p$. The prime expression of M45704, after M04716's substitution $f_\tau(u)=e^{u/2}F_\tau(u)$, is
$$
 \sum_{K_0<p\le e^T}\sum_{1\le j\le T/\log p}
 \frac{\log p}{p^{j/2}}\sum_{c,\tau}s_p(c)
        \int_0^T F_\tau(u-a) F_{c^j\tau}(u)\,du.
$$
Extend by zero off the interval. M04716 also uses a damping $p^{-j\delta'}$. The main term before comparison is
$$
   \frac1d\left(\sum_\tau\int_0^T e^{-u/2}F_\tau(u)\,du\right)
          \left(\sum_\tau\int_0^T e^{u/2}F_\tau(u)\,du\right).
$$
All scales below concern the **excess over this main term**. For a failed positivity test the ideal target and its mass parameter are
$$
 F_\tau^*(u)=\mathbf1_{[0,T]}(u)
    \frac{u_0}{u_0+u}\big(1+\Re(\psi_\tau e^{i\gamma u})\big),
 \qquad A=u_0\log(1+T/u_0),\qquad |\psi_\tau|\le1.
$$
M90937 gives a spectral upper bound $-\kappa A^2+O(A+u_0)$ with $\kappa>0$ for the target in its sign convention. The explicit formula reverses this sign in the prime excess. M32764 constructs packets $F$ close in controlled Fourier norms whose excess is at most
$$
 C\left[u_0^2\left(C'\log(1+T/u_0)+\delta(1+T/u_0)\right)
                   +(1+C')u_0\right],
 \qquad u_0=2\epsilon T .
$$
Here positive constants may be enlarged. The estimate is existential on arbitrarily large ranges with earlier shape parameters fixed. It is not a bound for every test function. In M71019 the perturbation uses at most a quarter of the negative quadratic term. The condition that the constant mode at zero has vanishing total order is explicitly supplied by M29129, using nonvanishing at $1/2$ of the rational zeta factor. This is separate from the sign of the desired direction at frequency zero.

Normalize by $u_0^2$. The large logarithm is $\log(1+1/(2\epsilon))$. First fix the Fourier approximation controls, choose $\epsilon$ sufficiently small, then $\delta$ sufficiently small and the range sufficiently large, and finally the spectral damping sufficiently small. At fixed $\epsilon$ the logarithm is constant as $T$ grows. Thus the suggested square-versus-linear comparison is right **in this aspect ratio**, with these quantifiers. The relative-order estimate is an actual positivity argument, stronger than location of singularities. The description in terms of two ordinary heights on one auxiliary variety is heuristic. The inspected proof uses a system of comparisons and packet estimates. It also retains classical Hecke, Brauer and analytic input. No automorphy construction is needed by this route. Assigning individual intellectual credit for specific new steps cannot be inferred from these files.

## 3. A smaller exact Artin criterion

Let $\Theta_\gamma=\sum_\chi n_\chi\chi$ be the Heilbronn virtual character at $1/2+i\gamma$, with $n_\chi$ the signed analytic order. In the unramified logarithmic derivative convention of M98670 the corresponding kernel is
$$
                   K_\gamma(c)=\Theta_\gamma(c^{-1})/d .
$$
Indeed pairing the prime-power identity with $\chi(c)$ gives the Artin logarithmic derivative up to the invariant pole and finitely many local factors analytic and nonzero near the point. Pairing its order kernel with $\chi$ gives $n_\chi$ and character orthogonality identifies the central kernel. For an abstract representative one may centralize first. On the nonramified-prime side invariance under conjugation and uniqueness of the logarithmic derivative coefficients force the same class-function symmetry at the level of orders.

For each irreducible character $\chi$ of dimension $r$ the character autocorrelation is
$$
       \sum_{\tau\in G}\chi(c\tau)\overline{\chi(\tau)}
                          =\frac d r\chi(c)
$$
by matrix coefficient orthogonality. Therefore the quadratic form evaluated at $\psi=\chi/r$ is exactly $d n_\chi/r^3$. Such tests obey $|\psi|\le1$. Conversely, if all $n_\chi\ge0$, the regular representation decomposition makes the convolution form nonnegative in every direction. With the opposite Frobenius convention interchange $\chi$ and $\overline\chi$.

**Consequence.** In an adaptation of the last contradiction one needs the packet approximation only for this finite list of directions for each fixed field and each candidate frequency, with constants allowed to depend on the field, direction and frequency. The analytic estimate for a negative direction comes from its strictly negative form, not from optimization over all vectors. This reduction concerns the final positivity test. The packet cost for those directions remains to be constructed by a new method. In particular reducing the number of directions does not automatically simplify the uniform intermediate packet construction.

There is an alternative scalar target, avoiding Fourier conventions. At a fixed frequency take $s_0=1/2+i\gamma$. By meromorphy
$$
        \lim_{a\downarrow0}a\left(-L'/L\right)(s_0+a,\chi)=-n_\chi.
$$
It therefore suffices to bound the real part above by $o(1/a)$ along even one sequence $a\downarrow0$ for each $\chi,\gamma$, once the off-line theorem is supplied. The prime Dirichlet series does **not** converge absolutely there. This is a target for estimates with a justified continuation or smoothing, not permission to insert that series on the critical line.

## 3a. A precise transfer from OpenAI's own explicit formula

Here is a sharper conditional bridge. Assume ERH for the top field, the classical Artin formalism and the analytic input in the [OpenAI ERH explicit formula and its bounds](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1789-L1886). No Artin holomorphy input is needed. The test below needs only one fixed smooth envelope, a finite phase average, an unbounded sequence of scales and a **constant numerical accuracy** for each nontrivial irreducible and frequency. It isolates a sufficient new estimate for an OpenAI-based route, without claiming their upper bound already provides it.

Fix any nonnegative $g\in C_c^\infty((0,1))$ with integral one. Write
$$
      \phi(y)=\int_{\mathbb R}g(x-y)g(x)\,dx,\qquad
      \int_0^\infty\phi(y)\,dy=\tfrac12.
$$
For $\theta=0,\pi/2,\pi,3\pi/2$ use nonnegative profiles
$$
 F_{\theta,\tau}(u)=g(u/T)
       \left(1+\Re(e^{i\theta-i\gamma u}\chi(\tau)/r)\right),
 \qquad F^0_\tau(u)=g(u/T).
$$
Write $P_T$ for the **undamped** prime-power quadratic expression in Section 2, omitting a fixed finite set containing the ramified primes. Evaluate its shifted integrals on $\mathbb R$ by zero extension. Define
$$
       E_T=\tfrac14\sum_{\theta}P_T(F_\theta)-P_T(F^0).
$$
This centers against the same prime sum, not a smoothed asymptotic. The constant profile has the same total at every time as each of the four profiles because $\chi$ is nontrivial. Thus centering can equivalently be done by replacing the class weight by its difference from the uniform distribution at the level of the **power** $c^j$ (subtract the uniform measure on possible group elements there, not the image of a uniform element under powering).

**Claim.** With fixed field, character, frequency, excluded set and envelope,
$$
            E_T=-\frac{d}{4r^3}\, n_\chi T^2+O(T).
$$
Consequently the single bound $\liminf_{T\to\infty} E_T/T^2< d/(4r^3)$ suffices, and is necessary, for $n_\chi\ge0$. The argument uses the actual ordinate, and gives no continuity argument for restricting the test to rational frequencies. One can instead test all candidate strip zero ordinates of the fixed top field, since orders vanish elsewhere under the hypotheses.

**Proof.** The phase average kills the two linear terms and the same-sign frequencies. The character computation in Section 3 gives exactly
$$
 E_T=\frac{dT}{2r^3}\Re\sum_{p,j}
   (\log p)p^{-j(1/2+i\gamma)}\chi(\mathrm{Frob}_p^j)
                \phi(j\log p/T).
$$
In the source explicit formula take translation zero, sum the class identities with coefficients $|C|\chi(C)$ and choose the smooth compactly supported weight
$$
          W_T(x)=\eta(x)e^{(1/2-i\gamma)x}\phi(x/T),
$$
where $\eta$ is zero for $x\le0$ and one for $x\ge\log2$. This gives the indicated prime-power sum to $O(1)$, since the finite excluded set contributes convergent geometric tails. There is no pole term at one, by nontriviality. The combined logarithmic derivative has residues $-n_\chi$ at strip points by character expansion on unramified primes, the ramified corrections being analytic there.

At $\rho=1/2+i\gamma$ the transform at $\rho-1$ is $T/2+O(1)$. At another ordinate $\gamma'$ it is $O_M(|\gamma'-\gamma|^{-M})$ for any integer $M\ge1$, uniformly for $T\ge1$, by integration by parts. Every positive-order derivative of $\eta(x)\phi(x/T)$ has bounded $L^1$ norm uniformly. For fixed $\gamma$ the separated zero sum is $O(1)$ by discreteness and the source zero count with multiplicities. On the two remainder lines the extra exponential decay on $x\ge0$ bounds the needed Fourier seminorms uniformly, giving another $O(1)$. Taking real parts and using integrality of $n_\chi$ proves the claim. ∎

The cost of the simplification is **centering accuracy**. Separate upper estimates for the four positive sums and an uncontrolled baseline are insufficient. Even a uniform bound of order $T^2$ on the centered statistic needs the correct constant. A genuine transfer must use the same arithmetic data for the baseline and all the modulations, or give comparably precise estimates separately. This test is different from the source packet argument and does not assume its profiles can be replaced there. Prime squares have deliberately been retained, especially at frequency zero.

**Unknown constants and primes only.** The two phases $0,\pi/2$ suffice after summing over $\tau$, since the terms linear in $\chi$ then vanish without phase averaging. Even one phase suffices if $\chi$ is not self-dual, by the orthogonality of $\chi$ and $\overline\chi$. For arbitrary smooth nonnegative envelopes supported in $(0,1)$ the main coefficient is multiplied by $(\int g)^2$. Hence a uniform estimate of the following kind would also work, with **any finite constant** $C_{\chi,\gamma}$ independent of the envelope:
$$
           \liminf_{T\to\infty}\frac{E_T(g)}{T^2}
                      \le C_{\chi,\gamma}\int_0^1 xg(x)^2\,dx .
$$
Indeed take a smooth cutoff between zero and one supported in $(\varepsilon,3/4)$, identically one on $[2\varepsilon,1/2]$, times $1/x$. The mass is $\log(1/\varepsilon)+O(1)$ and the weighted square integral at most $\log(1/\varepsilon)$. This reproduces the logarithmic amplification with the analytic error handled at each fixed envelope first. Conversely under the same analytic hypotheses nonnegative order implies this limiting estimate with constant zero. This argument identifies exactly why a uniform bound of this form is powerful, without assuming that one has proved it geometrically.

If working from OpenAI's observations of first powers alone, put $\iota_\chi=d^{-1}\sum_{c\in G}\chi(c^2)$. For the unit-mass envelope the normalized first-power sum satisfies
$$
 \frac1T\Re\sum_{p\ {\rm good}}
    \frac{\log p}{p^{1/2+i\gamma}}\chi(\mathrm{Frob}_p)\phi(\log p/T)
       \longrightarrow
       -\tfrac12 n_\chi-\tfrac14\mathbf1_{\gamma=0}\iota_\chi .
$$
To see this, powers $j\ge3$ are absolutely summable already without the factor $1/T$. For $j=2$ apply the same source explicit formula with class function $\chi(c^2)$ and $W_T(x)=\eta(x)e^{-2i\gamma x}\phi(2x/T)$. The strip terms and remainders are bounded by the extra exponential decay at those lines. The pole at one gives $\iota_\chi$ times the integral of $W_T$, which is $T/4+O(1)$ for $\gamma=0$ and $O(1)$ otherwise by integration by parts. The indicator $\iota_\chi$ is real by inversion. This proves the formula. Thus the square term must be paid even on a putative prime-only route. At zero its sign can differ for different character types.

## 4. A concrete separation of the available order data

On $A_5$ let $V,V'$ be the two three-dimensional rotation characters (the second obtained by an odd conjugation) and $W$ the four-dimensional deleted permutation character. Put
$$
                         \Theta=V'+W-V .
$$
Its degree is four, its trivial multiplicity is zero, its sum of squared multiplicities is three, and it has a negative irreducible coefficient. Nevertheless it restricts to a genuine character on **every proper subgroup**.

Indeed $V,V'$ agree away from the split 5-cycle classes. A proper subgroup containing a 5-cycle has a unique Sylow 5-subgroup. Otherwise it would have six of them and at least 25 elements, forcing order 30 by Lagrange, impossible since the 3-cycles generate and have odd order. The normalizer is dihedral of order ten by the count of six Sylow subgroups. On it $V,V'$ each restrict to the sign line plus one of the distinct two-dimensional dihedral characters, and $W$ restricts to the sum of those two characters. This follows by the eigenvalues on a generator of order five, and trace $-1,-1,0$ on involutions. The restriction of $\Theta$ is twice the second two-dimensional character. On subgroups without elements of order five it is just $W$. The characters used here can also be read from rotations of the icosahedron, with traces $1+2\cos(2\pi/5),1+2\cos(4\pi/5)$ on the two classes. Their norms and orthogonality follow from the class sizes $1,15,20,12,12$.

Thus even all proper-subgroup positivity tests and the usual sum-of-squares bound fail to force full positivity. The character is synthetic. It has not been realized by orders of actual $L$-functions, and this is no logical independence theorem for ERH. It is an obstruction to a particular proposed deduction from the order constraints alone.


## 5. The reverse test, from arithmetic rank to periods

[OpenAI, *Schanuel's conjecture*, lines 167–216 and 479 onwards](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L167-L216) treats the loop $2\pi i$ and paths to the endpoints. After taking a rational basis the dyadic Galois action scales the loop and translates the paths. The complex argument uses at least the following features.

1. For algebraic endpoints the orbit test is on polynomial functions of the affine group. The [fixed line test](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3176-L3196) has a system hypothesis and requires spanning **after every finite extension**. It excludes any nonzero algebraic de Rham vector killed by the original Betti row under inverse comparison.
2. With varying endpoints use approximating packets on selected sheets, [rationality and index of actual orbit spans](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2730-L2744), and [a mean transverse order bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3046-L3065). The index bound is subpower in the scale parameter in the specified low-height setting. The mean-order estimate needs its normalization and independence from the chosen truncation.
3. The [Hodge transport argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L215-L245) compares scaled displacements for a common finite list on a common choice of embeddings, phases and grids, with hypotheses on heights and inertia. In the Schanuel argument one then recovers a subgroup germ and uses a nonzero residue to contradict differential rank deficiency.

**An exact orbit calculation on the new coefficient system.** Take the polynomials of total degree $\le d$ in $r$ affine coordinates. Suppose the orbit contains evaluations on the grid $a+2^m\mathbb Z_2^r$ with $a$ integral. Using the simplex $\{\beta\in\mathbb N^r:|\beta|\le d\}$, the rows at $a+2^m\beta$ already have determinant of order
$$
             \sum_{|\alpha|\le d}
                      \left(m|\alpha|+\sum_j v_2(\alpha_j!)\right).
$$
Replace monomials by the monic products $\prod_j\prod_{0\le l<\alpha_j}(X_j-a_j-2^m l)$. This is an integral unitriangular change. The evaluation matrix is triangular by componentwise order with diagonal $(2^m)^{|\alpha|}\prod_j\alpha_j!$. Moreover the entire grid generates exactly the same lattice, since after dividing columns by those diagonal factors the entries are products of binomial coefficients, integral by density and continuity. This also gives the Smith multiset, and CP103-R recovers it from the dyadic residue image algebra. If the orbit only contains this grid the displayed number is an upper bound on its index exponent. If it contains such a grid with possibly varying $m$ after each finite extension it spans rationally every time. For fixed $d,r$, $m=o(\log k)$ suffices for index $k^{o(1)}$. This is a sufficient open-image test. Proper orbit subgroups and the required uniform Kummer input in moving families remain separate issues.

**Why the period comparison must be supplied.** The rank data and abstract orbit hypothesis alone do not imply the fixed-line conclusion. On the lattice $\mathbb Z^2$ take row $(1,0)$ and dyadic upper unipotent translations. Every open subgroup has full rational orbit span. Keep the same integral ranks, action and metrics. The identity complex comparison kills the algebraic vector $(0,1)$ under that row, whereas a unitary comparison whose first inverse row is proportional to $(1,\xi)$ for a transcendental $\xi$ kills no nonzero algebraic vector. These are formal linear data, not two geometric variations satisfying the period theorem. The example isolates exactly what is lost by forgetting the compatibility of the archimedean comparison with arithmetic transport.

## 6. Consequences for absolute shtukas

The foundations should keep two extra kinds of marked data together. On the spectral side retain the full finite group action on the coefficient lattice, the class probability at each unramified prime, and the same translated profiles on both sides of the correlation. For example $c\mapsto P_c$ on $\mathbb Z[G]$ with $P_c e_\tau=e_{c\tau}$ is an integral action by CP103-U. Its weighted sum $\sum_c s_p(c)P_{c^j}$ gives the exact correlation matrix, using one common denominator dividing $d$. Even though it is an average of permutations, its quadratic form need not be positive. Positivity is required of the **frequency order kernel**, not of each Frobenius matrix.

On the period side keep the integral orbit lattice and its saturation, the complex comparison and the whole transverse filtration of jets in families. A useful common next theorem would control the simultaneous cost of changing a list of these marked operators under both arithmetic specialization and comparison of embeddings. The two concrete acceptance tests are the M32764 packet estimate for the character directions above and the moving-family mean order bound. Merely marking the matrices and calling them operators proves neither test.

This reading establishes different uses of the arithmetic geometry. It does not show that Alpöge's methods exclude a period theory or that OpenAI's methods exclude the Artin packet bound. Nor does the domain of the complex argument automatically contain the separate $p$-adic Schanuel or odd-zeta arguments.
