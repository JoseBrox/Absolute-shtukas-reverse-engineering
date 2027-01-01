# Arithmetic degree and the Witt action on marked filtrations

**AP-007.34x8j21, 31 December 2026.** [Paper, 49 pages](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.pdf) · [TeX](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex) · [Exact checks](../../computations/support/arithmetic_degree_and_witt_action.py). [Independent edition audit](../../mailbox/AP-007-34x8j21-exact-edition-audit.md). The references to Lean identify the source results used. The new results have not been formalized.

Keep a system of equations over a number field and a condition on its reduction. Retain the names of the variables, the maps, the places and the order in which equations are imposed. The degree of this pair decreases by the weighted length lost at each prime. The same degree measures the subspaces on which the Witt action is constructed.

## An example with all three measurements

Take a primitive integral vector $a$ in two coordinates. At each of finitely many primes $p$, require its multiples to lie on the line of another primitive vector $b_p$ modulo $p^{n_p}$. Write $L$ for the resulting lattice in $\mathbf Q a$. A vector $a$ gives an indicator $P_p$ on a uniform pair of residues, by reading the linear form with coefficients $a$ on that pair. Write $Q_p$ for the indicator given by $b_p$ on the same pair. The distance is that of their filtrations. With the Euclidean metric,

$$
 -\widehat{\deg}(\mathbf Q a,1,L)
 =\log\|a\|_2+\frac12\sum_p d(P_p,Q_p)^2
 =\log\|a\|_2+\sum_p(n_p-\min(n_p,\operatorname{ord}_p\det(a,b_p)))\log p .
$$

[Section 7](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.pdf#page=13) proves the formula for arbitrary ordinary subspaces and scalar conditions over number fields. At a ramified place use multiplication on the valuation ring in a basis over its unramified subring. This gives a matrix of Witt scalars, still acting in the same equations. Neither of the two projections to a coordinate needs to be a unit at every prime.

## General filtrations

- [Sections 1–4](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.pdf#page=3) start with a simultaneous arithmetic determinant over number fields. It gives exactly the degree defined by presentations into a unit box in one row. The cost of ordered equations splits into differences of images, an index inside their intersection and a final kernel term, with a further contribution above the chosen depth. Even two equal images can conceal a nonzero index.
- [Sections 5–7](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.pdf#page=9) lift the residue field action uniquely to the unramified Witt scalars. On the character modules the corresponding graphs come from Harder–Narasimhan fibres. The theorem on scalar equations compares all their kernels, images and intersections. General indicators are measured using changes of the same degree in the residue interval.
- [Sections 8–15](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.pdf#page=16) explain how the comparison returns to the original letters. Adding common uniform noise produces the uniform residues used in the proof. If the upper digit filtration has full norm, one metric projection in each direction identifies all the readings below it. The comparison commutes with the fibre even at an old mark. On the steps it preserves whole systems of linear equations, including ones whose inputs do not admit a common probability law.
- [Sections 16–20](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.pdf#page=29) take the limit in the units used for heights. For a limiting subspace $A$, let $\phi(A)$ be the minimum limiting negative degree per unit among sequences representing $A$. It is lower semicontinuous and submodular. Its integral on the steps is exactly the lower semicontinuous height obtained from the source witnesses. The formula for a change of coordinates holds even for matrices whose entries grow at the height scale. The product formula after this minimization is proved when one factor is an ordinary subspace of finite cost. The unminimized product formula applies to primitive factors on disjoint sets of sites, with an arbitrary modification allowed on one factor.
- [Sections 21–23](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.pdf#page=39) compute a single maximum. Use the reduction $jA$ at the moving prime, a further subspace $B\subseteq jA$, a vertical test flag $x$, a finite sum $T$ of local terms at fixed places and a positive weight $\theta$. The cost of the pair is

$$
 \Psi_{\theta,T}(A,B)=\phi(A)-T(1_A)+\theta(\rho A-\rho B).
$$

It is a limit of normalized negative degrees from actual lattice modifications. At the moving prime one can select a fraction of the branches above the place in finite extensions, with one sequence of selections valid for every fixed subquotient. The cost on all branches is also retained. For $s>0$ maximize

$$
 \langle x,1_B\rangle-s\Psi_{\theta,T}(A,B)-a\rho A+b(\rho A-\rho B).
$$

Write $d=b-s\theta$. The largest maximizing second entry is $jA\cap x_d^*$, with the step taken from below. For $T=0$ and $a<d$ this gives every step of $x$. In the limit $d\to-\infty$ the first entries, as $a$ varies, give a filtration $z_s$. The Lipschitz height with all the prescribed prime terms is exactly

$$
 \inf_{s>0}\left(\frac{\|x\|^2-\|z_s\|^2}{2s}+\frac{s\Lambda^2}{2}\right).
$$

Thus changing which ranks are charged in one maximization gives the two calculations. No choice of a horizontal lift of a moving Witt scalar is required.

## Why keep the residue condition?

[Section 24](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.pdf#page=44) uses one fixed pair of integers uniform in $[0,q^d)$ for a fixed prime $q$. On the uniform residues at an auxiliary prime $P$, read $X+(r+P^\ell u)Y$ to depth $d$ for fixed rational $r$ and $0\le\ell<d$. The comparison takes this flag back to the original letters. For each $P$, an exclusion set of at most $\lfloor\sqrt P\rfloor$ residues works independently of the outer stage. If $u$ avoids these sets at almost all stages in the stated limit, the distance of the resulting flag to the entire horizontal image is exactly

$$
  \sqrt{(d-\ell)(\log q)/2}.
$$

The result allows arbitrary higher digits. It leaves open whether the particular coefficient $P^{d-1}$ gives a horizontal flag by another construction.

[Section 25](print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.pdf#page=47) measures a strictly positive loss of arithmetic degree on the actual tuple of Witt line points and expresses the fixed-prime interchange inequality by maxima on residue subspaces. The latter uses the source theorem. The comparison by itself does not yet explain the full contact in that proof or the passage from a positive rank to polynomial vanishing.
