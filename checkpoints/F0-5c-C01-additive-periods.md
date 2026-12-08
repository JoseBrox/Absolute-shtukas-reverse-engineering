# CP-C01 — Exploratory additive period geometry

**Scope:** F0.5c-C, with F0.6 as a possible extension and F0.8 only a separate prospective connection. [Issue #8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/8); branch `research/F0-5c-C-additive-period-geometry`, based on main `544c95c6a2b47caa61b8602619fb9f3bddf3c7e3`. See the [track README](../research/additive-period-geometry/README.md). Initial proof audit completed; see [AUDIT.md](../research/additive-period-geometry/AUDIT.md). Independent expert review and Lean verification remain pending. This branch is a speculative alternative, not a reconstruction certified by the announcement or a new proof of any announced result.

## Evidence at this checkpoint

- AP1a–b ([proof](../research/additive-period-geometry/01-local-periods.md)): every normalized associative first-order polynomial addition deformation is a coboundary; the ordinary ambient cross-ratio of its deformed positive integers has full-height or larger logarithmic derivative. Restrictions on the law and choice of ambient coordinates are explicit.
- AP2a–b: actual local logarithmic flow maps on a fixed metrized logarithmic cotangent line. For positive primitive triples the joint positive finite cost is $\log\mathrm{rad}(abc)-\mathbf1_{v_2(abc)=1}\log2$; the Archimedean positive log cost is $O(\log(2+\log c))$. Local normalization $1/p$ is chosen, not descended. A channel can be zero at a finite prime.
- AP3a–c: individual scalar globalization is impossible in every channel. Optimizing arbitrary split trivial vector comparisons does not reduce the total log norm below the original height. The exact joint AP2 budget is also impossible by Bright's known infinite exceptional abc sequence; the viable global target requires additional epsilon-dependent loss. Coupling cannot be assumed to provide a bounded rational splitting.
- AP4a–b ([proof](../research/additive-period-geometry/02-architecture-and-higgs.md)): classical Legendre stable Faltings height comparison, exact degree of the inverse different/boundary line and conditional slope reduction. No map satisfying the independent small-norm hypotheses exists in the present record.
- AP5: a classical unipotent logarithm/dilogarithm connection is an actual test object. A compatible period realization, ramification and an independently controlled arithmetic quotient remain open. No new construction of polylogarithmic motives is claimed.

The [bibliography](../references.md#additive-period-geometry-exploratory-route-c) identifies the announced statement fingerprints, Scholze–Stefanich/Aoki/Lahoti–Manam, classical Milnor–Wood/Arakelov and period literature, and arithmetic Kodaira–Spencer precedents. Terminology is not proof evidence. The 41-file statement-only archive was inspected read-only; it is not redistributed. No complete published proof of the new December announcement is relied on.

## Exact checks

Executed in Python 3.13.5 using standard-library integer and Fraction arithmetic:

```sh
python3 research/additive-period-geometry/check_local_periods.py
```

Output:

```text
triples=1547; prime/triple cases=38675; 2-adic depth-one=785; depth>=2=762
```

Range: $1\le a,b\le50$, coprime pairs, all 25 primes up to 100. Tests cover every bad prime in that range and both 2-adic cases; they also verify the exact rational multiplicative j-height bounds for these triples. Code SHA256: `ecf812e4b81b57ed56d5e0f7afbc680486dc6aa25c0a169e9fba2a74caa774bf`. No proof depends on the finite checks. No independent proof review or Lean kernel verification.

## Exact unresolved problem

Construct, independently of any target height inequality, a functorial coupled period object for the three-punctured projective line with actual compatible local realizations and norm control. Show that its nonzero surviving comparison class has the desired arithmetic degree identity. In the Legendre benchmark, this would have to produce a nonzero map $u_m:U_m\to \mathcal B_{\mathbb Q,S}^{\otimes m}\otimes\overline L^{-2m}$ with independently justified minimum quotient slope at least $-A_m$ and total log operator norm at most $B_m$, and $(A_m+B_m)/m\le\eta\log c+C_\eta$ uniformly for every $\eta>0$. No such construction is asserted. AP3c shows that the normalized combined error must in fact exceed a constant multiple of $\sqrt h/\log h$ along an infinite sequence (up to a logarithmic error); an $O(\log(2+h))$ bound cannot hold uniformly. Tensoring a map or tuning a quotient metric to reproduce the unknown height deficit does not establish this lemma.

A route that remains merely a local comparison, or a class with no nonzero metric-controlled global image, fails the stated acceptance test. Record any counterexample or precise obstruction with hypotheses before attempting generalization.
