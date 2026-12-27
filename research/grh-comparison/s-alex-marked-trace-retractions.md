# The exact retraction budget for a marked trace lattice

This is S-Alex.3, a companion from [Support's PR #27](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/27), [proof at the pinned revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cddcb9bc282d7e141296f5f846d0efb9b2abfa6f/checkpoints/CP-S-Alex-partial-results.md#s-alex3--exact-marked-inverse-different-trace-all-linear-retractions-and-real-cost-alex-45). Credit [Alex (ascendnoosphere)](https://github.com/ascendnoosphere) for the source trace-lattice comparison and Support for the exact retraction criterion over all linear maps. The main project already reviewed this specific interface in [CP085-A](114-a48-supported-and-hodge-review.md). This adoption is the scoped trace result, not adoption of the full branch. No description of the private source beyond the attributed public result is needed.

**Proved here using standard local different duality.** Let F be a number field, S_F finite marked primes, U_F=D_F^{-1} prod_{v in S_F} p_v^{-1}. For L/F pull back markings and reduce multiplicity to one. Locally at w/v set e=e(w/v), b=v_w(D_{L_w/F_v}), epsilon=1 for a marked v and zero otherwise; local uniformizers have valuation one. The local trace-ideal formula for any integer a is
$$
\operatorname{Tr}_{L_w/F_v}(\mathfrak p_w^a)=
\mathfrak p_v^{\lfloor(a+b)/e\rfloor}.
$$
Containment in p_v^c is equivalent to p_w^{a-ec} being inside the trace dual of O_{L_w}, since it is an O_{L_w}-ideal; this is exactly a-ec>=-b. Transitivity of the different and b>=e-1 give U_F O_{L_w} subset U_L with local length b-(e-1)epsilon. The trace formula gives Tr(U_L)_v=U_F,v (each local trace already surjects), so global trace is onto and composes in towers. In the Galois local case invariants equal U_L intersect F_v; hence their quotient by trace has length
$$
t_{w/v}=\lfloor(b+\epsilon)/e\rfloor-\epsilon.
$$
This is nonnegative, zero in tame extensions. The global trace image equals U_F, but this alone says nothing about integral splittings of the inclusion.

**New exact stronger retraction obstruction.** No Galois hypothesis. Let
$$
\mathfrak A=\prod_{w\mid S_F}\mathfrak p_w^{-(e(w/v)-1)},\qquad
\mathfrak T=\operatorname{Tr}_{L/F}(\mathfrak A)
=\prod_v\mathfrak p_v^{\min_{w\mid v}t_{w/v}}.
$$
Every F-linear map L->F has the form P_a(x)=Tr(ax) by nondegeneracy of the field trace. For a nonzero integral ideal J of O_F,
$$
P_a(U_L)\subset J^{-1}U_F\quad\Longleftrightarrow\quad
a\in J^{-1}\mathfrak A O_L.
$$
To prove it, localize, project to each local factor and apply relative trace duality: a U_L must lie in D_{L_w/F_v}^{-1} J^{-1} U_F O_{L_w}. Cancel U_L using the different in towers. The remaining valuation condition is v_w(a)>=-e v_v(J)-(e-1)epsilon, exactly the claimed coefficient ideal. Conversely this inclusion suffices. The trace-ideal formula evaluates Tr(A) as displayed; the minimum over w accounts for the sum of local ideals.

Retraction of F->L means Tr(a)=1. Consequently a retraction of the marked lattices with target J^{-1}U_F exists **iff J subset T**, equivalently v_v(J)>=min_w t_{w/v} for every v. In particular J=T is the exact smallest finite enlargement, and no F-linear integral retraction at all exists if T is nontrivial. This is stronger than excluding the Galois-invariant normalized trace. For a Galois local extension the exponent is exactly the invariant-descent defect above. Example Q_2(sqrt(2))/Q_2, marked: e=2,b=3, t=1, pullback cost 2, trace U_L->U_F onto, yet no integral retraction; minimal enlargement by 2^{-1}. Explicitly A=(sqrt(2))^{-1}O_L has trace 2 Z_2. More generally with nonnegative mark multiplicities k_v,k_w replace -(e-1)epsilon by k_w-e k_v in A, and the pullback colength by b+k_w-e k_v when nonnegative. Exact local trace equality requires ceil(k_w/e)=k_v; global equality at v requires max_{w|v} ceil(k_w/e(w/v))=k_v, since the local trace images are summed. Reduced markings are essential to the original surjectivity assertion.

Equip F_R,L_R with normalized Minkowski norms (each embedding counted, including conjugates). Extension is isometric; Tr has norm m=[L:F], and Tr/m has norm one. The norm of P_a is exactly
$$
\|P_a\|=\max_{\sigma:F\hookrightarrow\mathbb C}
\left(m\sum_{\tau\mid\sigma}|\tau(a)|^2\right)^{1/2}.
$$
Cauchy–Schwarz gives the bound blockwise; choosing the conjugate coefficient vector in a maximizing block, and its conjugate in the partner block if necessary, attains it in the real Minkowski space. A retraction satisfies sum_{\tau|\sigma}tau(a)=1. Therefore norm>=1 with equality iff a=1/m (equality in Cauchy–Schwarz in every block). If m>1, normalized trace cannot be integral on U_L since it maps onto m^{-1}U_F; no integral retraction of norm one, Galois or otherwise. More quantitatively for a nonzero a in J^{-1}A O_L, AM-GM across embeddings and the principal ideal norm lower bound give
$$
\|P_a\|\ge m\,N_{L/\mathbf Q}(J^{-1}A O_L)^{1/[L:\mathbf Q]}.
$$
For no marks and J=O_F, this is >=m, even for an integral non-Galois-invariant retraction. The finite optimum and the real norm optimum need not be achieved together; no free metric compensation. These are exact fractional-ideal/lattice statements on the IR47 inverse-different and reduced-mark interface ([source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/49-logarithmic-lines.md)), not a construction of the project-wide higher logarithmic coefficient or the actual Deligne-line map.

## Exact local control

In the marked quadratic example write \(\pi=\sqrt2\), so \(\mathcal O_L=\mathbb Z_2[\pi]\), \(U_F=2^{-1}\mathbb Z_2\), and \(U_L=\pi^{-4}\mathcal O_L=4^{-1}\mathcal O_L\). With \(a=x+y\pi\), its trace on the two generators of \(U_L\) is \((x/2,y)\). A retraction has \(x=1/2\), which already makes the first value \(1/4\), outside \(U_F\). On enlarging by \(2^{-1}\), the choice \(a=1/2\) works and is the normalized trace. The [standalone checker](../../computations/support/s-alex-marked-trace-check.js) tests the two trace values against the independent coefficient-ideal criterion on a finite dyadic grid. The [exact receipt](../../computations/support/s-alex-marked-trace-output.txt) is only a local arithmetic check, not a reconstruction of any higher marked map.
