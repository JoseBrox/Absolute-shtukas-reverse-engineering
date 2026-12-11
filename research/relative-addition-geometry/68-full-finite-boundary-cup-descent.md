# RA179 — Finite boundary comparison with the full lisse cup diagram

Status: theorem on the characteristic-zero boundary of RA175. It strengthens the constant-coefficient determinant computation and AKS29's finite-type witness. No perfection of the entire analytic fraction field is asserted.

## 1. Common finite covers

Put K=Q_p, A=K[u^{+/-1}], and let

$$
X=\operatorname{Spec}A[t^{+/-1}],\qquad
Y=\operatorname{Spec}A[[t]][1/t].
$$

Use the actual map Y -> X. All unit and half-nome labels here are those of RA175, and the map from the arithmetic series antecedent to Y is unchanged. The pullback functor on finite étale covers of X is an equivalence with finite étale covers of Y.

Proof. The pair (A[[t]],(t)) is henselian, and the divisor is regular. All residue fields have characteristic zero. Given a finite étale cover of the punctured spectrum, Abhyankar's lemma for a regular divisor (Stacks Project, Lemma 58.31.5, Tag 0EYG) gives the étale-local standard ramified models. After a common root t=s^N with N divisible by their ramification indices, the pullback extends across s=0 as a finite étale cover of A[[s]]. One can take a common N by the degree bound on the indices; the extensions glue uniquely by normality, since the finite étale algebras are the integral closures in their generic algebras. Henselian invariance of finite étale algebras (Stacks, Lemma 15.13.2, Tag 09ZL) identifies it with a finite étale cover pulled back from A.

The same standard ramification argument for X inside P^1_A applies at t=0 and t=infinity. A sufficiently divisible root of t makes the cover extend as finite étale over P^1_A. The proper homotopy exact sequence (Stacks, Proposition 58.15.2, Tag 0COJ) for this projective-line family, whose geometric fibers are simply connected by Riemann–Hurwitz, shows that this cover comes from A. For the one-variable torus Spec A, the identical argument at u=0 and infinity over K shows that its finite étale covers become split after adjoining an appropriate root of u and a finite extension K'/K. Thus on both X and Y every finite étale cover is dominated by a common cover of the form

$$
K'[v^{+/-1},s^{+/-1}]\quad\hbox{or}\quad
K'[v^{+/-1}][[s]][1/s],\qquad u=v^N,\quad t=s^N .
$$

Enlarge K'/K to a finite Galois extension containing mu_N. These are connected Galois covers with identical groups and compatible actions; the formal one is the base change of the algebraic one (group powers of s modulo N, and use the finite free coefficient extension). Finite Galois descent gives the asserted equivalence, including morphisms, by taking a common such cover for any finite list of objects. The argument does not identify a fraction field with the tube.

## 2. Cohomology and all specified lisse operations

For every finite locally constant abelian p-primary sheaf L on X, the actual pullback map

$$
R\Gamma(X,L)\longrightarrow R\Gamma(Y,L|_Y)
$$

is an equivalence. Indeed choose a common Galois cover as above trivializing L. Each term of its Čech nerve is a disjoint union of copies of the same cover. On these terms the map for constant finite coefficients is an equivalence by RA175: the henselian rigidity and regular-divisor localization sequence split by the actual Kummer class of the puncture, and the unit torus cohomology by the actual class of its coordinate. This works over each finite constant extension and in the root coordinates v,s. The comparison used there is pullback, not a choice of an abstract isomorphism of groups. Étale descent gives the cochain equivalence upon totalizing the two Čech diagrams. The same proof works for arbitrary bounded complexes of finite locally constant modules, by devissage.

This equivalence preserves coefficients, tensor products (derived when necessary), and the cup maps in their original directions: the comparison is induced by the symmetric monoidal pullback functor. For bounded complexes of finite locally free Z/p^n local systems, their derived mapping spaces are computed by the cochains of the internal dual-tensor complexes. The preceding equivalence therefore gives full faithfulness on these mapping spaces, not merely on H^0 of an underlying representation. In particular every finite list of such objects, with specified extension classes, maps, cup homotopies, and relations among those homotopies, can be transported from Y to X. The coefficient objects themselves descend by part 1, and the derived maps and all specified coherences transport by full faithfulness. This assertion for diagrams is also valid for an inverse system at finite precision: choose the transported objects in the equivalent diagram categories with their actual transition maps. No interchange of infinite totalization with tensor product is used.

Apply this on Y to the actual finite lisse boundary systems of RA157–170 and RA175: the three endpoint Tate coefficient systems, the two marked mixed extension columns with the fixed normalization, the node and affine relations, and the secondary and cup data of their characteristic-zero restrictions. Whenever a higher cup or nullhomotopy is given in that lisse cochain diagram, its restriction factors through X together with its original homotopies. This is stronger than factoring only its cohomology class or choosing a fresh cup on the torus. The unit root factor trivializations of RA175 are unchanged, and the nonzero relative-unit connecting term of RA158 descends through the actual coordinate u. At finite levels where a rational normalization was used, this statement is applied to the actual integral complexes after that normalization's clearing. It does not erase the clearing.

This establishes the boundary part of the secondary/cup comparison on the genuine varying-unit formal tube, not on the full mixed-characteristic integral support. In particular one cannot infer that an as-yet-unconstructed integral higher cup homotopy exists simply because its generic boundary class factors through X. The comparison does not transport a constructible sheaf with singularities on an arbitrary theta divisor as though it were a finite lisse sheaf.

## 3. Signed Euler length for nonconstant boundary coefficients

For any finite p-primary local system L on X, not necessarily constant, RΓ(X,L) is perfect over Z_p with finite cohomology and Euler length zero. The same holds for Y by the preceding equivalence.

Here is a group-cohomological proof. The cofinal covers in part 1 identify the arithmetic fundamental group of the torus with the split extension of G_K by \hat Z(1)^2, split using the point (1,1); the action is the cyclotomic action on the two root coordinates. For the use of group cohomology, the universal system of these finite covers kills positive-degree cohomology of every finite lisse coefficient: first trivialize the coefficient and then apply the constant-coefficient splitting of RA175 on the common covers. A further power cover kills the positive-degree Kummer factors, and a finite extension kills any given positive-degree constant Galois cohomology class. For the latter, finite-coefficient continuous cochains factor through finite quotients. The Cartan–Leray spectral sequence for this system therefore computes the étale cochains by continuous group cohomology. This also supplies the K(pi,1) assertion needed here without assuming one for the entire formal fraction field.

The geometric normal subgroup is a product of two procyclic groups. Prime-to-p invariants on finite p-primary modules are exact. For the pro-p cyclic factor the groups in degrees 0 and 1 are kernel and cokernel of generator-minus-identity on the finite module, hence have the same finite order; higher groups vanish. Iterating this calculation (or using the two-generator Koszul complex) gives bounded finite geometric cohomology of Euler length zero, with its actual G_K action retained. The arithmetic Hochschild–Serre sequence and the local Euler characteristic

$$
\chi_{\rm len}(G_K,M)=-[K:Q_p]\operatorname{length}_{Z_p}(M)
$$

for finite p-primary Galois modules prove the result. A bounded complex with finite cohomology over the DVR Z_p is perfect, so this is a genuine signed determinant computation. By the spectral sequence for bounded complexes it also applies to every bounded finite lisse complex. In particular it applies if the actual finite marked-boundary correction is assembled with nontrivial local monodromy rather than the single constant cyclic group of RA175. The hypotheses on lissity and boundedness matter.

## 4. What this does not cancel

The positive marked-line charge p^{n-1} of RA175 under its stated good-normalization and nonzero cyclotomic-boundary hypotheses is unchanged. Euler cancellation of a complete finite complex is not the vanishing of the index of its H^1 image on that line. Nor does the cochain equivalence supply the missing real norm or perfection of all R_form cochains. In particular Y must not be replaced by Frac(Q_p<u>)((t)), whose cohomology obstruction was proved in RA175. For the integral supported FW–Nygaard problem one still has to construct the actual source-ideal and two-endpoint comparison before restriction to the characteristic-zero boundary. This theorem only makes the latter lisse finite witness, including its higher maps and products, precise.
