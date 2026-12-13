# NC6 and NC11. Primitive roots and Artin L-functions

**Status:** conditional deductions. NC6 uses published analytic-number-theory theorems with their exact hypotheses checked; NC11 is a direct proof using Artin formalism. Neither is explicitly asserted in the 41-file archive. The primitive-root conjecture is distinct from the announced Artin holomorphy conjecture.

## Input: ERH for every number field

ExtendedRiemannHypothesis.Statement gives, for every number field $F$, an entire $`Z_F(s)`$ equal to $`(s-1)\zeta_F(s)`$ on $`\Re s>1`$ and with all zeros in $`\Re s>0`$ on $\Re s=1/2$. By uniqueness of analytic continuation, this is the usual pole-removed Dedekind zeta function. In particular every nontrivial zero of $`\zeta_F`$ has real part $1/2$. This supplies the Dedekind-zeta GRH hypotheses below even for fields of unbounded degree and discriminant.

## NC6. Artin's primitive-root conjecture, bounded gaps, and least prime

**Importance:** 10/10 for Artin's conjecture; 9/10 for the quantitative refinements.

Let $g$ be an integer with $`|g|>1`$ that is not a square. Let $`\Pi_g(X)`$ count primes $p\le X$ for which the reduction of $g$ generates $`\mathbb F_p^\times`$. Set

```math
K_m=\mathbb Q(\zeta_m,g^{1/m}).
```

This is a finite Galois extension (the splitting field of $x^m-g$, with the necessary roots of unity). For $p\nmid mg$, it splits completely exactly when $p\equiv1\bmod m$ and $g$ is an $m$-th power modulo $p$: these conditions say all roots of unity and all roots of $x^m-g$ are fixed by Frobenius. Conversely complete splitting implies the same conditions by reduction at a prime above $p$.

For a prime $\ell\mid p-1$, in the cyclic group $`\mathbb F_p^\times`$ the failure of $`\mathop{\mathrm{ord}}_p(g)`$ to contain the full $\ell$-part of $p-1$ is equivalent to $g$ being an $\ell$-th power. Thus, ignoring ramified primes, primitivity excludes complete splitting in $`K_\ell`$ for every $\ell$. For a finite set of such $\ell$, inclusion-exclusion and Chebotarev give the density $`\sum_{m}\mu(m)/[K_m:\mathbb Q]`$ over squarefree products of those primes, since the compositum of the $`K_\ell`$ is $`K_m`$ (use Bezout for the radical generators). Passing to the infinite set of primes is nontrivial: this is where the analytic theorems are used.

### Theorem applications

1. **Hooley (1967).** Under GRH for the Dedekind zeta functions of the Kummer fields $`K_m`$, the density exists and
   ```math
   \Pi_g(X)\sim A(g)\pi(X),\qquad A(g)=\sum_{m\ge1}\frac{\mu(m)}{[K_m:\mathbb Q]}>0.
   ```
   ERH in the archive covers each required field. For $g=2$, the degrees for squarefree $m$ give Artin's constant $`\prod_\ell(1-1/(\ell(\ell-1)))`$.

2. **Fan–Pollack (2025), Theorems 1.1 and 1.2.** With the same Dedekind GRH input, uniformly for the indicated class of $g$ and $`X\ge\max(X_0,\log^3(2|g|))`$, with an absolute threshold $`X_0`$,
   ```math
   \Pi_g(X)=A(g)\pi(X)\left(1+O\left(\frac{\log\log X+\log\log(2|g|)}{\log X}\right)\right).
   ```
   In addition the least prime $`p_g`$ having primitive root $g$ satisfies
   ```math
   p_g\ll (\log(2|g|))^{19}.
   ```
   The implied constant in the least-prime bound is absolute. These are applications of their quantitative theorem, not estimates obtained here directly from an absolute-shtuka trace formula.

3. **Pollack (2014), bounded gaps.** Fix an eligible $g$ and an integer $m\ge2$. Under the GRH assumption of his theorem, there are infinitely many blocks of $m$ consecutive primes, each having $g$ as a primitive root, whose total span is bounded by a constant depending only on $m$. The GRH hypothesis is covered by ERH for all number fields. In particular there are bounded gaps between primes having 2 as a primitive root. This is stronger than merely finding arbitrarily many such primes in bounded intervals without requiring consecutiveness among all rational primes.

Thus the single announced ERH statement implies Artin's conjecture with these refinements, independently of whether Artin holomorphy has also been obtained. No twin-prime assertion follows from the bounded-gap result.

### References

- C. Hooley, *On Artin's conjecture*, J. Reine Angew. Math. 225 (1967), 209–220. See also the exposition of Hooley's formula in the next reference.
- K. (S.) Fan and P. Pollack, *Counting primes with a given primitive root, uniformly*, [arXiv:2505.05601v1](https://arxiv.org/abs/2505.05601v1), Theorems 1.1–1.2, [published version DOI](https://doi.org/10.1112/mtk.70055).
- P. Pollack, *Bounded gaps between primes with a given primitive root*, [arXiv:1404.4007](https://arxiv.org/abs/1404.4007), Theorem 1.1. The proof uses a Maynard-style sieve together with the primitive-root distribution problem.

The theorem statements and requisite GRH assumptions are the imported analytic inputs. The deep uniform-sieve and large-prime-tail estimates in those papers are not independently reproved in this note.

## NC11. Critical-strip RH for every finite-image Artin L-function

**Importance:** 9/10. **Additional input:** ArtinHolomorphy (nontrivial irreducible Artin L-functions are entire).

Let $\rho$ be an irreducible complex representation of a finite group $G=\mathop{\mathrm{Gal}}(L/K)$. With the usual local factors including inertia invariants at ramified primes, Artin formalism gives

```math
\zeta_L(s)=\prod_{\tau\in\mathop{\mathrm{Irr}}(G)}L(s,\tau)^{\dim\tau}.
```

For completeness: the regular representation of $G$ is the direct sum of $\dim\tau$ copies of $\tau$ over all irreducibles, and its Artin L-function is $`\zeta_L`$ because the regular representation is induced from the trivial representation of the trivial subgroup. The equality of Euler factors, including ramification, is the permutation-representation identity proved in [AI1](../consequences/announced-implications.md). The factorization holds on $`\Re s>1`$, hence by analytic continuation wherever both sides are meromorphic.

For $`0<\Re s<1`$, the trivial factor $`L(s,1)=\zeta_K(s)`$ has no poles and every other factor is entire by the announced holomorphy. A zero of any one factor in this strip is therefore a zero of $`\zeta_L`$. By the announced ERH for $L$, its real part is $1/2$. An arbitrary finite-image complex representation factors through such a finite Galois group and is semisimple, so the same argument applies to its L-function, a product of the irreducible ones. 

In particular the conclusion includes Dirichlet L-functions, finite-order Hecke characters by class field theory, and all nonabelian finite-image Artin L-functions. It does not assert RH for infinite-image Galois representations, general automorphic or motivic L-functions, or BSD. ERH alone does not justify this particular direct noncancellation argument without Artin holomorphy. Nevertheless the standard Brauer/Heilbronn argument below gives the zero-location conclusion in the open critical strip without that extra hypothesis, and also excludes off-line poles.

**Literature status:** this is a standard implication of Artin formalism. The point is its absence as a separate asserted conclusion in the release and its dependence on two of the announced analytic inputs.

### NC11 analytic clarification: ERH alone and Artin poles

**Known implication, not a new project theorem.** ERH for all number fields suffices to exclude zeros **and poles** of every finite-image Artin L-function off the critical line in the open strip. To see this, for any finite-order Hecke character of a number field K use its finite abelian class field. The Dedekind zeta function of that field factors as the product of the associated Hecke L-functions, all holomorphic in the open critical strip. Its nonvanishing off the line under ERH therefore implies nonvanishing of every factor there. Brauer induction writes each Artin character as an integer linear combination of characters induced from one-dimensional characters of subgroups. Artin induction invariance and class field theory express its L-function as a product of integer powers of the corresponding finite-order Hecke L-functions over intermediate fields. Each is holomorphic and nonzero off the line in the strip, so the same is true of that product. Alternatively use the exact cyclic Heilbronn-character argument in [PL3](../manuscript/61-prime-sum-landau-transfer.md#pl3-transfer-to-every-artin-factor-without-presuming-holomorphy).

Artin holomorphy remains an additional assertion excluding possible poles on the line (and establishing entire continuation of nontrivial irreducible Artin factors). This standard distinction also appears in the [December ERH manuscript, Corollary 1.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L93-L123). Neither ERH nor Artin holomorphy has been proved from the project's intrinsic foundations. No assertion about general infinite-image, automorphic or motivic L-functions follows.
