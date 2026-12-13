# S07-T — Adaptive, proof-search effective field-tower estimates

**Status and scope.** New conditional deduction, submitted for independent review. This develops [IR60](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/62-fourier-towers.md), [IR67](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/69-mean-height.md), [IR76 §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/78-linear-degree.md#2-paying-for-the-generator-heights-only-once) and the [integrated IR78–79](../independent/81-effective-degree.md) into one effective estimate for supplied towers. All the named intermediate December tensor, Witt-packet and geometric inputs, including the uniform finite local Fourier transport of IR60/67, are retained. The proof does not assume the final Diophantine inequalities, nor the qualitative conclusion of IR60 as an axiom. The quantitative arithmetic schedule is proved in the [transport appendix](tower-transport.md); the [field-class appendix](tower-field-classes.md) gives unconditional arithmetic conversions and conditional consequences. No full independent verification of the external proofs, actual proof-search computation, or Lean certification is asserted.

## 1. Statement

Use the finite geometric input conventions of [IR79](../independent/81-effective-degree.md): a smooth proper integral variety $X/K$ of positive dimension $m$, a reduced geometric normal crossings divisor $D$, a big line bundle $A$, the model, finite omitted places $S$, specified height presentations and a positive rational $\varepsilon$.

For a field $L$ of absolute degree $d$, write

$$
 W_L=1+\log(2d),\qquad \delta_L=\frac{\log|\mathrm{disc}(L)|}{d},
 \qquad E_L=W_L+\delta_L.
$$

A tower presentation $\mathfrak t$ is any finite strict chain

$$
 \mathbb Q=L_0\subsetneq L_1\subsetneq\cdots\subsetneq L_l=L,\qquad
 L_i=L_{i-1}(\theta_i),\quad \theta_i\ne0,\quad r_i=[L_i:L_{i-1}].
$$

Let $h$ denote absolute logarithmic Weil height (no integrality assumption on the generators). Define the **adaptive tower cost**

$$
 \mathcal G(L;\mathfrak t)=
 \left(\sqrt{E_L}+\sum_{i=1}^{l}
                   \sqrt{E_L+r_i h(\theta_i)}\right)^2.             \tag{T1}
$$

The empty tower for $L=\mathbb Q$ has cost $E_L$.

**Theorem S07-T (conditional effective tower comparison).** On the intermediate hypotheses specified in §2 and the transport appendix, there is a proof-search algorithm computing one proper closed $K$-subset $Z\subset X$ containing $D$, and a positive integer $C$, such that for every finite $F/K$, every $x\in(X\setminus Z)(F)$, every finite overfield $L/F$ and every tower presentation $\mathfrak t$ of $L$,

$$
 h_{K_X+D}(x)
 \le N_S^{(1)}(D,x;F)+\varepsilon h_A(x)+C\mathcal G(L;\mathfrak t).
                                                                    \tag{T2}
$$

All heights and counts have the absolute normalization of IR79. Each prime of contact is counted once. The locus and constant are independent of $F,L,\mathfrak t$, the tower length, and the relative degrees. The algorithm is by proof search with fixed finite input data, not a practical explicit estimate for the exceptional equation or the search time. This effectivity statement fixes the height/model/omission presentations; it does not assert the stronger order of those quantifiers in Alpöge's unrestricted target.

The new cost satisfies

$$
 \mathcal G(L;\mathfrak t)
 \le (1+l)^2(E_L+\max_i r_i h(\theta_i)),                            \tag{T3}
$$

the earlier IR76 cost (with the empty maximum interpreted as zero). The improvement can be of order $l^2$ if one expensive adjunction dominates and the other costs are small. The common integer exterior alphabets, unlike the polynomial exterior alphabets of IR77, do not grow with the number of short generators. This is the reason why proof-search effectivity can now be obtained without an iterated-logarithm loss in the cost (T1).

### Consequences at a glance

The [arithmetic appendix](tower-field-classes.md) proves the following reductions to (T2).

* Bounded relative degrees $r_i\le M$ give a field error $O_M(E_F W_F^2)$, i.e. $O_M((1+\delta_F)W_F^3)$, with a computable locus and constant. In particular this upgrades Main's concurrent [CP083-T normal-filtration result](CP083-normal-filtration-towers.md) to effectivity for all its subclasses, including arbitrary intermediate fields of finite composita of fixed-prime bounded-rank division representations, not just the full Galois division fields.
* Normalizing only the cyclic steps in a supplied tower gives the effective mixed cost

$$
 O\left(W_F^3E_F+
        \left(\sum_{i\text{ retained}}\sqrt{r_i h(\theta_i)}\right)^2\right).
                                                                    \tag{T4}
$$

  The retained steps can be arbitrary, including cyclic ones not selected for normalization. The implied arithmetic conversion constant can be absolute. In particular a single large noncyclic step is paid once, rather than at every subsequent cyclic step.
* For **arbitrary fields with solvable normal closure over the fixed base**, the field error is $O(E_F W_F^3)$, hence $O((1+\delta_F)W_F^4)$. This improves IR61's earlier general solvable-normal-closure cost $W_F^6(W_F^2+\delta_F)$, using the classical Pálfy–Wolf order theorem for primitive solvable groups and controlled *relative* normal closures. It is also proof-search effective on the inputs of (T2). The bound extends qualitatively, and with an effectively supplied primitive-group order constant effectively, to fields whose normal closure has nonabelian simple factors of bounded order.
* A new explicit discriminant-control lemma for bounded-index nilpotent radicals gives an auxiliary extension of degree at most the bounded index and log root discriminant $O_M(\delta_F)$. It yields the same effective $W_F^3 E_F$ range with a controlled overfield, uniformly in the primes in the nilpotent radical.

There is still no universal polylogarithmic bound for arbitrary primitive fields. For example (T1) alone may have a linear-in-degree term when all available presentations require a primitive generator of substantial height. The arbitrary-field transport challenge R77-C remains separate. These are inequalities for the specialized logarithmic determinant; transfer to the project's original CB100 marked coefficient still requires an actual geometric comparison.

## 2. Intermediate hypotheses and proof-search convention

Main's concurrent [CP083 external-foundation audit](CP083-external-foundation-audit.md) confirms the scoped residue/convexity interface conditional on ACH A.1, not its full proof. Retain its exact certificate-prime order. Use the [IR79a](../independent/81a-transfer-models.md) finite assertions: the numerical matrix exclusion (A1), sign/polarization, normal forms and packets, elementary-line interpolation, Witt substitution and derivative ideal, the supplied-parameter geometric witness implication, and the degree-eight boundary-lift arithmetic. This is precisely the conditional chain identified there. The strengthened IR78 correction is used at the actual target, not a preselected generic witness outside an additional cut.

In addition use IR60 §§2–5 and IR67 §§2–4 at the level of their **finite local Fourier transport statements**, with the bounds spelled out in [S07-U §1](tower-transport.md): the ordinary full-ring box interpolation, the small integral multiplier and polynomial correction, nonlinear horizontal packet sampling with supplied degree factor, simultaneous Fourier matrices in both directions, and ring change with uniform height, leakage and integral-clearing bounds. The variables in those statements are all finite algebraic/arithmetical data, including the extension degree, number of nodes, packet dimensions and jet multiplicities. In particular the packet estimate for a degree factor that may grow with the relative degree is included; it is not inferred merely from a fixed-degree line lemma. A bound on the final certificate prime can depend on all preceding finite data.

For effectivity these are taken as the quantified, supplied-parameter intermediate assertions in a fixed sufficiently rich recursive proof-search theory, as in [R79-B](../independent/81c-review-and-refinements.md). The elementary finite estimates in S07-U show that the only new tolerance dependence in the local leakage is the factor $1+a_0^{-1}$; no constant is allowed to hide a dependence on the field degree or the inverse saving. If one uses a bound $C_s$ instead of an explicit numerical formula in the fixed Witt length $s$, use the ordinary finite proofs of the elementary bounds in IR60/67 to supply the integer constants for each standard $s$. Equivalently include a fixed recursively enumerable scheme of those local conclusions with integer constants certified by finite proofs of the local estimates from the named intermediate hypotheses. Only the standard instances are used in the model argument; they quantify over **all internal finite parameters**. This convention is an intermediate uniform-local hypothesis of the effective theorem, not an axiom asserting its final height inequality. One can avoid the scheme entirely by supplying explicit elementary bounding functions for the local statements. We have not constructed the actual formal encoder.

For an r.e. extension of the restricted Replacement fragment, the finite-reflection soundness argument of R79-B is unchanged: any individual success proof uses only finitely many of the added true sentences. Reflect that finite subset together with the restricted-Replacement range bound and its fixed partial satisfaction clauses, the remaining individual axioms, and the success formula. The reflected rank suffices for that proof. Completeness, compactness and proof enumeration work for this fixed theory. This is conditional on the truth of the intermediate assertions in ordinary mathematics; there is no truth oracle for arbitrary statements or internal assertion of the soundness of unrestricted ZFC.

## 3. Uniform stability of the cost

The count may be transferred from a point field to any overfield. At good primes the normalized weight of all prolongations of a contact prime is at most the original weight, since $\sum_{w\mid v} f(w/v)\le[L:F]$. Heights are unchanged. The same holds for the fixed model's reduction test, or use the bounded presentation changes specified by the theorem. Thus it suffices to prove (T2) for the actual presented field, and then descend.

A bounded-degree extension $J/L$ with $\delta_J\le\delta_L+C_0$ admits an appended integral primitive generator of log house $O(E_L)$, with constants depending on the degree bound and $C_0$. For completeness, the short independent integer basis of [IR52 §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/54-field-interpolation.md) has house at most $d_J e^{2\delta_J}$; a grid of coefficients between zero and $\binom{d_J}{2}$ avoids every embedding equality simultaneously. The product of embedding-difference forms is a nonzero polynomial of total degree at most that grid bound, and elementary induction proves the grid avoidance. The resulting integer has log house at most $4\log(2d_J)+2\delta_J\le4E_J$. It generates over $\mathbb Q$, hence also relatively. The absolute degree-one case needs no generator. Therefore $E_J=O(E_L)$ and, using the original tower followed by this step,

$$
 \mathcal G(J;\mathfrak t')=O(\mathcal G(L;\mathfrak t)).             \tag{T5}
$$

This applies to a compositum with a fixed base field and to IR48's degree-eight lift of bounded additional log root discriminant. It is a uniform arithmetic statement, not an assumption about the stability of the original residue kernel under ramification. The tensor-plane transfer, if separately invoked, computes that kernel over the actual point field.

## 4. The proof-search counterexample and the two scales

Search over candidates consisting of one proper cut and a positive integer $C$. As in IR79, enumerate equations with algebraic points witnessing properness; include $D$ and, if necessary, the complement of the supplied chart. The success formula now quantifies over *every presented field and its tower*, using the explicit real cost (T1); for the contact term it asks for some finite list of witnessed good contacts sufficient for the inequality. The tower is part of the counterexample, not a new optimum chosen after each candidate. Products of equations and the maximum of the constants give a combining candidate, because the cost is positive. If no proof is found, the proof-search lemma of [V, §2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L795-L942) gives a countably saturated model with **one** internal counterexample to every standard candidate, including its presented number field and tower.

Resolve the projective modification and inverse image boundary as in IR79 §1, and take $H$ the embedding height of its lifted point $y$. All fixed comparison costs and omitted-place losses are bounded. The upper height bound for the logarithmic canonical bundle and the lower bound for the big bundle off standard cuts show that $H/\mathcal G$ is unlimited. Here and below $\mathcal G$ denotes the cost of the supplied tower at this witness; this also implies $E_F=o(H)$. It works even at bounded degree or with unbounded root discriminant. No height-to-degree relation other than $H/\mathcal G$ unlimited is needed.

This is the key change from IR79. Put

$$
 S_0=1+\log(H/\mathcal G),\qquad
 L_0(S_0)=S_0,\quad L_{j+1}(S_0)=1+\log(2+L_j(S_0)).
$$

All these finitely iterated logarithms are unlimited. For $1\le i\le m$ put

$$
 A_0=1,\quad A_i=\exp\sqrt{L_{2(m-i)}(S_0)},\qquad
 u=\left\lceil1+\log L_{2m-1}(S_0)\right\rceil.                     \tag{T6}
$$

Use nested coefficient fields $k_i=\{a\in F:h(a)=o(H/A_i)\}$. For every adjacent interval $A_-=A_i,A_+=A_{i+1}$ and $U=u+\lceil A_-\rceil$, we have

$$
 \begin{split}
 \exp(\exp(U^c))&=o(A_+) &&(c>0\ \hbox{standard}),\\
 \mathcal G A_+^c&=o(H) &&(c>0\ \hbox{standard}).                   \tag{T7}
 \end{split}
$$

Indeed $u^c=o(L_{2m-1}(S_0))$ for each fixed $c$; for $i>0$, $\exp(c\sqrt{L_j})=o(L_{j-1})$ when $j\ge1$. These give $U^c=o(\log\log A_{i+1})$ exactly as in IR79 §3. Also $\log A_m=\sqrt{S_0}$, whereas $\log(H/\mathcal G)=S_0-1$. This proves the second assertion. It is the absence of the extra $d^{1/u}$ cost of IR77 that allows the thresholds to be chosen solely in terms of $H/\mathcal G$, rather than in terms of the field degree itself.

The external transcendence degrees of $y$ over $k_i$ lie in $[1,m]$ and are nondecreasing. As in IR79 §3 the height bound for roots of a polynomial of standard degree makes each $k_i$ relatively algebraically closed in the internal field, and the degree at $k_0$ cannot be zero since $y$ has embedding height $H$. Thus some adjacent pair has equal transcendence degree. Use that interval, write $k_+=k_{i+1}\subset k_-=k_i$, and take the closure of $y$ over $k_+$. It is geometrically integral, and $y$ stays generic on it after base extension to $k_-$. The entire dimension descent is external, using only standard finite presentations; the uniform numerical geometric witness sentence applies internally.

## 5. The rational compact estimate

**Lemma S07-R.** In any model of the above theory, suppose the presented field, $H,A_\pm,U$ satisfy (T7). For a smooth projective rational variety $V/k_+$ of positive standard dimension and a point $t\in V(F)$ generic over $k_-$ of embedding height $O(H)$,

$$
                   h_{K_V}(t)\le o(H).                            \tag{T8}
$$

All geometric data are standard finite presentations. The notation means that the positive part is $o(H)$.

If not, choose a very ample bundle $H_V$ and a standard $d_1$ such that $h_{H_V}-d_1h_{K_V}\le-\gamma H$ for a fixed positive standard $\gamma$. Use IR79a's supplied-parameter geometric witness and the two projective embeddings for its canonical twist. Clear the chart coefficients by the balanced tuple construction of IR79b §2, obtaining

$$
                    H_{\rm ch}=o(H/A_+).
$$

Take the homogeneous-parameter avoidance of IR78 §6 at $\sigma=U^{-2}$, since $\sigma A_-$ is infinitesimal. This gives the actual fixed-degree separation, not an assumption on the nonvanishing of the initial auxiliary section. All geometric constants $s,m_{\rm chart},C,B_0,C_*,\ldots$ are standard (the symbol $m_{\rm chart}$ is the number of chart parameters, distinct from the original dimension). Use the actual target and helpers of IR78, with its low-degree and extra-factor representatives. The saving is $\zeta=\sigma/B_0$ at $H_{\rm obs}=B_0 H$.

Use the numerical choices of [S07-U §§2–4](tower-transport.md), which replace the arbitrary-field transport in IR79b by the adaptive Fourier tower. They satisfy every condition of the numerical exclusion (A1), including the exact common matrix and joint rank, arbitrary large split certificate primes, full simultaneous helper congruences, and all joint height allowances. The calculation uses (T7) in the form $\mathcal G e^{cX}=o(H)$ for every fixed $c$, together with $e^{cX}=o(A_+)$; no bound of the form $d^a$ occurs. The matrix exclusion contradicts the positive degree. This proves (T8).

Notice that only the compact *canonical* estimate on a rational variety is being established at this point. It is not inferred from a Vojta inequality over moving coefficient fields.

## 6. Boundary, toroidal and absolute-differential descent

The rest of the IR79 argument uses the scale interval only through its rational compact estimate and through stability under the degree-eight lift. We detail the interface so that the effectivity does not use a fixed-field theorem at a moving input.

* By (T5), append the degree-eight auxiliary field $J/F$ of IR48, with $\delta_J\le\delta_F+C_*$. The same $H,A_\pm,U$ satisfy (T7) for this new presentation, up to standard constants. The corresponding $k_\pm^J$ are algebraic over $k_\pm$ by the height of coefficients of the relative minimal polynomial of degree at most eight. Genericity of the original point over the larger field persists.
* Use the full nonnegative local boundary height $H_B$ on a rational pair $(T,B)$, not just its good-prime full orders. The principalized sum $\mathcal O(-B)+\mathcal O(-m_0([0]+[\infty]))$ on $T\times\mathbb P^1$ has height the normalized sum of the **local minima**, including at bad primes, by the generating-list identity of IR79 §4. The relative canonical divisor dominates that principalized divisor, by the log volume-form order $v+w-1\ge\min(v,m_0 w)$ for positive orders $v,w$. The degree-eight arithmetic lift supplies $\lambda_0$ with $2h(\lambda_0)\le R_B+H_B/m_0+\delta_J$ and missed full contact at most $2m_0\delta_J+o(H)$.
* The countable small-height avoidance type of R78-B makes a multiplier of $\lambda_0$, of log house at most $\eta H$, transcendental over the required larger coefficient field and the old point. This gives a generic lift to the smooth rational modification. The missed-contact cost is at most $2m_0\eta H$ extra, by the product formula. Apply (T8), not IR60's fixed-tolerance estimate, to this actual rational lift. Divide by $H$ and first let the standard $\eta\downarrow0$, then $m_0\to\infty$, to deduce the logarithmic inequality $h_{K_T+B}\le N^{(1)}(B,t;F)+o(H)$. This retains coefficient one on the reduced count.
* Resolve the closure of $y$ over $k_+$, and apply characteristic-zero weak toroidalization with its boundary prescribed, exactly as in IR79 §5. The target rational pair and lifted generic point meet the hypotheses of (T8) and the preceding logarithmic transfer. The determinant of the log differential matrix of a generically finite toroidal map is nonzero and invertible on the log modules; the extra boundary is subtracted at its height cost. The difference of the two reduced indicators is at most the original indicator even at a crossing.
* When the dimension of that closure is $r<m$, descend its finite data to a finitely generated $k'/K$. The map to the original variety is dominant over $K$ by avoidance of every standard proper cut. The absolute log differential map has generic rank $m$ and relative rank $r$. In the exterior filtration of the base-relative exact sequence project to the last quotient $\bigwedge^{m-r}\Omega^1_{k'/K}\otimes\det\Omega^1_{V_0/k'}(\log B_0)$. This projection is nonzero because one can choose $r$ relative image directions and $m-r$ independent remaining base directions; no global splitting is needed. A nonzero component of the constant base factor gives the actual nonzero line-bundle comparison. Its divisor is effective. This retains the original determinant and the full support, as in IR79.

All maps, charts, generating lists and ideal identities here have standard finite presentations over $k_+$, so the height comparison errors are $o(H)$ and the omitted *truncated* weights are $o(H)$, as proved in IR79 §2. The big-bundle lower bound at the generic point is a fixed positive multiple of $H$ up to a bounded cost. Combining the determinant comparisons yields the same contradiction to the failed success formula as in IR79. Hence the search terminates under the stated inputs.

The algorithm computes $Z,C$ with the explicit adaptive tower cost (T1); no additional iterated-log term in that cost is needed. For the arbitrary-field effective result of IR79 one may take the union of its cut with this cut and use the minimum of the two bounds (with their respective constants), if both sets of intermediate hypotheses hold. A union of two proper closed subsets of the integral variety is still proper. Neither result independently proves the intrinsic absolute-shtuka positivity.

## 7. Remaining verification

The precise new transport calculation is in S07-U, and the field arithmetic in S07-F. The main external dependencies are ACH Theorem A.1, W's adelic tensor and packet comparison, and V's geometric witness and numerical matrix exclusion, as in IR79, together with the local Fourier statements of IR60/67. The local statement must hold with the explicit degree-independent tolerance factors; this is a serious review point. The proof-search finite encoding is specified mathematically, not implemented. Independent review of this new deduction and the external chain is requested. The proof only fixes the field cost for the controlled classes, not the general polylogarithmic field estimate.

[Transport appendix](tower-transport.md) · [Field-class consequences](tower-field-classes.md) · [Checkpoint](../../checkpoints/CP-S07-effective-adaptive-towers.md)

**Concurrent CP084-T refinement.** Main's [short relative generator bound](CP084-short-relative-generators.md) is compatible with (T1): choose each integral generator with $h(\theta_i)\le 2\delta_{L_i}+3\log(2r_i)$, omitting the log term at prime-degree steps. This sharpens the bounded-step effective estimate to $O(W^2[E+M(\delta_L+\log(2M))])$ with explicit arithmetic conversion constants. The adaptive cost also retains the separate local terms instead of their maximum. This combines Main's independent arithmetic improvement with S07-T's conditional effectivity, not a new attribution of the generator bound to Support.
