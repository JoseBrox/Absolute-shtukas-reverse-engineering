# IR51 — Four December preprints and the remaining arithmetic estimates

**First-pass audit, 12 December 2026.** [OpenAI’s release](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026) is pinned at `0a7d702ba75db81ba09de7600adeefcd637588c1`. The comparisons below concern the text of the four preprints and [Alpöge’s public statements](https://alpo.ge/statements_only.tar.gz). None of the four external proofs has been certified here. The detailed checks found no decisive contradiction in the parts examined. The most consequential outstanding input is [*Adelic comparison for tensors and Hodge filtrations*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf), Theorem A.1. A failure there could affect several arguments. The [checkpoint](../../checkpoints/CP-IR51-december-audit.md) gives the source hashes, audit coverage and unresolved dependencies.

## What changes for Vojta

Let $d=[F:\mathbf Q]$, $\delta_F=\log|\operatorname{disc} F|/d$, and set

$$
\Delta(P)=h_{K_X+D}(P)-N^{(1)}_S(D,P;F)-\varepsilon h_A(P).
$$

The three relevant quantifiers in `VojtaConjecture.lean` deserve separate treatment.

* **Bounded degree, lines 350–354.** Fix a relative degree bound $r$. Off a proper locus one asks for $\Delta(P)\le\delta_F+C$. [OpenAI Theorem A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L245-L295) supplies an algorithm for the locus and constant with specified inputs, if its proof holds. One may first fix a standard model and omissions. Changing omissions or Weil functions costs a bounded amount. Extending the minimal point field cannot decrease count plus different by [IR47](49-logarithmic-lines.md).
* **Every number field, lines 355–359.** Alpöge also asks for a **single** proper locus and integer $B$, with

$$
\Delta(P)\le C\log^B(2d)(1+\delta_F)
$$

for every field over the base. The locus and $B$ precede even the choice of omitted places and heights. This is precisely the qualitative unbounded-degree goal here. It goes beyond the stated OpenAI result. Computing a new exceptional locus and constant for each $r$ gives neither a common proper locus nor the required growth. A countable union of proper loci can be dense.
* **Explicit form, lines 334–345 and 376–386.** The extra conjunct specifies complexity, exceptional equations, a modulus and numerical functions of the inputs. Even a proof of both qualitative inequalities would leave these requirements.

### A second proof route with a short dependency list

The preprint’s main effective argument uses an obstruction for **one** point. Auxiliary labels match it at simulation primes. A separate set of primes tests polynomial identities on Witt jets. The resulting local savings are incompatible with an adelic tensor inequality. The compact argument can dispense with the one-point step at the cost of effectivity.

**Conditional deduction.** Assume the finite obstruction [abc Theorem 2.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L762-L835) with its supporting jet lemmas, and the geometric and arithmetic transfer argument of [Vojta §§12–13](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6382-L6406) and Appendices B–C. Then the rational Jacobian estimate of [IR49](51-jacobian-minors.md) follows without assuming Theorem A. Indeed [Proposition 13.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6544-L6569) gives $h_{K_Y}\le\eta h_H+O(1)$ on rational points of a smooth projective rational variety off a proper locus. Resolve the map given by $n+2$ forms $G$ in $n+1$ variables to such a $Y$. The maximal minors of the first principal parts are sections of $K_Y\otimes L^{n+1}$ for the pulled-back hyperplane line $L$. Euler’s identity identifies their projective values with $W_G$. Thus

$$
h(W_G(x))-(n+1)h(G(x))\le h_{K_Y}(y)+O(1)
                                  \le \varepsilon h(x)+O(1).
$$

Here $h_H(y)\ll h(x)+1$ on the birational open, so choose $\eta$ accordingly. [IR48](50-one-coordinate.md) and [IR49](51-jacobian-minors.md) restore the boundary and [IR50](52-degree-descent.md) restores bounded-degree points with the sharp different. The reduction in IR50 was developed before consultation of these papers and finalized afterward. See the [compact proof audit](../../checkpoints/CP-IR51/vojta/01-compact.md).

**Where the degree enters.** IR50 uses symmetric products of dimension growing with $d$. In the alternative arithmetic route, the printed number-field digits in abc §14.6 already use at least $d$ integer inputs. Substituting these into [Vojta Theorem 3.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1332-L1418) requires $n\ge Q^2,\ Q\ge d$. The sufficient height threshold in [§5](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2788-L2815) exceeds $2^{(nB)^2}$, where $B$ is the paper’s alphabet parameter. These sufficient conditions are far too costly. This observation gives no impossibility theorem for different parameters or a new construction.

### What the shtuka comparison gains

Our local object [IR47](49-logarithmic-lines.md) charges one different and at most one reduced mark at every finite place. The preprint’s [Euler functional](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5215-L5289) keeps finer information about which cotangent directions really see that cost. At good tame places its value on a branch $\pi^a u$ in logarithmic coordinates is $a/e+(\pi/e)u'/u\bmod p$ after unramified extension and $\pi^e=p$. At crossings these values combine into **one functional**.

Write $E=\Omega_X^1(\log D)|_P$, of rank $a>0$, and modify its good lattices by $E_w^\theta=\ker(E_w\to\mathcal O_w/p)$ using that functional. Conditional on the preprint’s Theorem 11.5, the [tensor proof](../../checkpoints/CP-IR51/vojta/03-euler-tensors.md) gives, simultaneously for every $m\ge1$ and algebraic $t$-plane $W\subset E^{\otimes m}$,

$$
\widehat{\deg} W\le
 \mathcal E_m(P,W)+c_t(E^{\otimes m})(\varepsilon h_A(P)+C)
                      +\tfrac{tm}{2}\log a .
$$

Here $\mathcal E_m$ is the actual normalized length lost on intersecting $W$ with the modified tensor lattice. The coefficient $c_t$ sums the $t$ largest exponents for scaling a single coordinate. The proof also gives the corresponding coefficient for stable subrepresentations. One exceptional locus works for all $m,t,W$ at the chosen point-degree bound. The constants in the displayed bound still scale with $m,t$. This refines the scalar height statement in a different direction. The public Bombieri–Lang files use powers of the top exterior line. No priority claim or assertion about unpublished proofs is intended.

## The other three comparisons

**abc.** [Theorem A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L121-L154) at $\varepsilon=1/(n+1)$ gives a sufficient multiplier $T_6(10^{15}(n+2))$, with $T_j$ denoting $j$ iterated powers of two. Alpöge asks for $T_3(12n+90)$. Computing the optimal multiplier separately for each $n$ does not bound the whole sequence by the proposed formula. The independent proof in Theorem D bounds the number of bad intervals. Their positions require the single-point argument. The dependency is acyclic at this step since the Vojta specialization imports a dimension estimate from abc, not its effective theorem. See [specific checks](../../checkpoints/CP-IR51/abc/audit.md), [the three Lean comparisons](../../checkpoints/CP-IR51/abc/lean.md) and [a coset balancing improvement](../../checkpoints/CP-IR51/abc/PRIORITY.md). The adelic argument constrains a height. It supplies no direct sign theorem for our original marked cup.

**Zilber–Pink.** [Theorems 1.1–1.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex#L224-L267) concern optimal subvarieties in a fixed embedded complex mixed Shimura variety. They give a recursive bound on the sum of degrees, with listing on specified algebraic congruence models. The Lean files also ask for uniform complexity in Lie data, bounds in automorphic weights and prescribed models, and a field-sensitive estimate. The methods combine period comparison, jets and rank bounds. The [descent argument](../../checkpoints/CP-IR51/zp/AUDIT.md) converts a finite degree sum $F_0$ on a fixed canonical model into a field-defined union of degree at most $F_0 B^{F_0}$ containing each chosen optimum as a component, with a bound $B$ on reflex degrees. It does not settle the numerical targets.

**ERH.** [Theorem 1.1 and Corollary 1.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L93-L123) give the location of zeros for Dedekind zeta functions. Together with classical nonvanishing on the line of real part one, the Euler product and the nonzero residue at one, $Z(s)=(s-1)\zeta_F(s)$ gives exactly the analytic assertion in the Lean file. The paper uses filtered tensors and prime coefficients. For Artin functions, locating zeros **and poles** leaves their signed orders on the critical line unresolved. The [prime recovery calculation](../../checkpoints/CP-IR51/erh/01-analytic-and-transfer.md) isolates those orders. Nonnegativity for genuine irreducible characters is a further problem.

The strongest immediate transfer to this project is the compact Jacobian deduction. The decisive additional arithmetic estimate remains [IR49 (2)](51-jacobian-minors.md), with one exceptional set over all fields.
