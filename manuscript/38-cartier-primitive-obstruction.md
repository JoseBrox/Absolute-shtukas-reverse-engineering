# 38 — Cartier detection of the failure of adelic analyticity of primitives

**Status:** an unconditional A-analyticity obstruction for formal primitives of meromorphic differentials, extending the logarithmic example of the independent capacitary branch. No positive net adelic capacity estimate or GP proof is obtained. Track F0.5c-B. Independent review pending. The theorem uses the actual size criterion of Bost–Chambert-Loir, not just radii of convergence.

## CA1. Setting and the uniform Cartier detector

Let $X/K$ be a smooth projective geometrically connected curve of genus $g$, $P\in X(K)$ a rational point, and $\omega$ a nonzero meromorphic differential regular at $P$. Use an algebraic local parameter $t$ at $P$, and consider the formal primitive
$$
\omega=\sum_{j\ge0}a_jt^j\,dt,\qquad
F(t)=\sum_{j\ge0}\frac{a_j}{j+1}t^{j+1},\qquad F(0)=0.
$$
The graph of this germ is a smooth formal curve in $X\times\mathbb A^1$ at $(P,0)$, using the first projection. It is analytic at every place: the rational differential is analytic on a sufficiently small local chart, and formal integration does not destroy a positive radius of convergence (the denominators $j+1$ grow at most subexponentially in each local norm).

After a fixed extension, split the finite pole divisor of $\omega$, including any poles formerly at infinity in a particular coordinate. Write $s$ for the number of its distinct geometric poles and $m$ for their maximum pole order (take $m=0$ if there are no poles). We may make this extension for testing A-analyticity, because of Bost–Chambert-Loir Proposition 3.4 and its consequence after Corollary 3.9 (arXiv:math/0702593v3, p.14): A-analyticity is invariant under finite extension of the number field.

Exclude a fixed finite set of primes so that the curve and the sections have smooth separated reduction, the differential is integral as a meromorphic differential with the specified pole divisor, the parameter is an integral étale local coordinate at the marked section, and the number field is unramified over the rational prime. All of these conditions are obtained by spreading out the fixed algebraic data. In particular every Taylor coefficient $a_j$ is integral at a remaining prime $v$, and reduces to the coefficient of the reduced differential $\bar\omega$ in the same local parameter. We work at residue characteristic $p>m$.

Recall the ordinary Cartier operator on a smooth curve over the perfect residue field, in its $p^{-1}$-linear convention. In a local Laurent expansion it takes the form
$$
\mathcal C\left(\sum_j b_j t^j\,dt\right)
=\sum_k b_{pk+p-1}^{1/p}t^k\,dt.
$$
This is the standard coordinate-independent Cartier operator on meromorphic differentials; it follows from its defining rules $\mathcal C(h^p\eta)=h\mathcal C(\eta)$, $\mathcal C(dt/t)=dt/t$, and $\mathcal C$ vanishing on exact differentials. In particular residues are sent to their $p$-th roots, and where the original pole order is less than $p$ its image has at most a simple pole. Therefore
$$
\mathcal C(\bar\omega)\in H^0(X_v,\omega_{X_v}(D_v)),
$$
where $D_v$ is the reduced pole divisor, of degree $s$. If this Cartier differential is nonzero, its order of vanishing at $P$ is at most $2g-2+s$ (the divisor of a nonzero section of that line bundle is effective of the indicated total degree). In particular $B=2g-1+s$ is positive whenever such a prime exists.

**Theorem CA1.** At every remaining prime of residue characteristic $p>\max(m,B,2)$ for which $\mathcal C(\bar\omega)\ne0$, there is an integer $1\le j_0\le B$ such that the coefficient of $t^{pj_0}$ in $F$ has valuation exactly $-1$ in the local integer valuation.

**Proof.** Choose the first nonzero coefficient of $\mathcal C(\bar\omega)$ at $P$, of index $k\le2g-2+s$. By the local formula the coefficient $a_{pk+p-1}$ of the original differential is a unit. Set $j_0=k+1$. The corresponding primitive coefficient is $a_{pj_0-1}/(pj_0)$; since $1\le j_0\le B<p$ and the place is unramified over $p$, its valuation is exactly $-1$. ∎

This bound uses the degree of the canonical line and the *reduced* pole support, not an arbitrary index at which some coefficient detects Cartier.

## CA2. Necessary A-analyticity condition and residues

We use Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, Proposition 3.5(2), p.11, and Definition 3.7, p.13. For a graph of a convergent series $G(t)=\sum_{i\ge1}c_i t^i$ whose linear coefficient is a unit, its local size is
$$
\min\left(1,\inf_{i\ge2}|c_i|_v^{-1/(i-1)}\right).
$$
A-analyticity requires the sum over good finite places of the negative logarithms of these sizes to be finite. The graph of $F$ may not initially have a unit linear coefficient. At each good place add $\lambda t$ with $\lambda$ integral and chosen so that the new linear coefficient is a unit. This is an integral affine shear, preserving the local size by Proposition 3.1, and affects no coefficient of degree at least two. The coordinate $t$ on $X$ is étale locally a coordinate on $\mathbb A^1$ at the marked point; compatibility of size with étale localization permits use of the plane-graph formula at every remaining good place. No global coordinate on a higher-genus curve is presumed.

At a prime of CA1 the size $S_v$ of the actual formal graph consequently satisfies
$$
-\log S_v\ge\frac{\log Nv}{pj_0-1}\ge\frac{\log Nv}{pB}.
$$
Here $Nv$ is the residue-field cardinality, and the absolute value is the ideal-norm convention. Thus:

**Corollary CA2a.** If the formal primitive graph is A-analytic, then necessarily
$$
\sum_{\substack{v\ {\rm good}\\ \mathcal C(\bar\omega)\ne0}}
\frac{\log Nv}{p(v)}<\infty .
$$
Changing the fixed finite excluded set does not affect the conclusion. In particular a positive-density set of rational primes with at least one such place is incompatible with A-analyticity, since the prime harmonic sum on a positive-Dirichlet-density set diverges. No assertion that this summability condition is sufficient is made.

**Corollary CA2b (nonzero residues).** If $\omega$ has any nonzero residue in characteristic zero, the formal primitive graph is not A-analytic.

**Proof.** After splitting the pole divisor, choose a pole with nonzero residue and exclude the finitely many places where that residue is not a unit. The nonzero residue remains nonzero after Cartier reduction, since Cartier takes its $p$-th root. Thus every sufficiently large good place has nonzero Cartier differential. The necessary sum in CA2a diverges, already by summing $\log p/p$ over rational primes (there is at least one place above each prime and $\log Nv\ge\log p$). ∎

On $\mathbb P^1_K$ this gives a complete test for primitives of rational differentials: the graph is A-analytic if and only if all residues vanish. Indeed when they vanish partial fractions over a splitting extension integrate to a rational function (polynomial parts and poles of order at least two), so the graph is algebraic; algebraicity implies A-analyticity by Corollary 3.9. The converse is CA2b. This generalizes the six-root logarithm obstruction of the parallel B6 checkpoint to every rational differential, and the nonzero-residue implication to arbitrary genus. For residue-free differentials on higher genus the analogous sufficiency is not claimed. A nonzero Cartier differential at many good primes is already an obstruction there.

## CA3. Consequence for the capacitary and additive-defect programmes

A proposed nonalgebraic formal leaf obtained by integrating a meromorphic connection form cannot satisfy the Bost–Chambert-Loir hypotheses merely because residues are small, or because several local descriptions cancel their first few Taylor coefficients. If any actual scalar primitive retains a nonzero residue, the obstruction occurs at almost all good places at an index bounded by $p(2g-1+s)$. In the residue-free case the necessary Cartier summability test still applies. These statements concern primitives with the indicated algebraic differential; they do not apply without proof to all solutions of higher-rank connections or to regularized nonlinear period ratios.

The latest independent [B3 open-tube checkpoint](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ae2fcb513aa83906d4f5a48e2aecb8dbbee477c/checkpoints/F0-5c-B3-open-continuation-tubes.md) constructs nonalgebraic A-analytic hypergeometric germs and actual common open continuations, rather than simply taking a logarithmic primitive. CA2 gives a mandatory test for a new candidate involving logarithmic companions or connection primitives; it does not refute that hypergeometric construction. It also does not produce a new capacity gain or prove that its common meromorphic domains can be enlarged beyond the individual pullbacks. The independent net degree estimate is still the fundamental missing input.

Essential external input: Bost and Chambert-Loir, [arXiv:math/0702593v3](https://arxiv.org/abs/math/0702593), Proposition 3.5(2), Definition 3.7, and invariance after Corollary 3.9; the relevant formulas and hypotheses were checked in the original PDF. The other input is the classical Cartier operator on smooth curves in characteristic $p$ and the canonical-divisor degree. No priority claim is made for the elementary rational partial-fraction argument or the standard theory of Cartier.
