# AKS36 — The exact conductor-square test for simultaneous marked descent

CP-080 Main/D. Credit Support BT-C1/E1, A41/A232, C34/AP171–172 and E25/RA187 independently for the root-ratio adjoint, actual ordinary conductor and finite/log row comparisons. Use the actual AKS33/AP171 positive-order two-root charts. This theorem concerns derived ordinary module/coherent comparison complexes, with actual source ideals and cup diagrams when they have been identified there. It is not a general excision theorem for prismatic or syntomic cohomology on a nonflat square.

## 1. Actual two-root algebra and the sharp adjoint

Over the actual p-flat monic root base S, put M=p^n, a=the nonunit first-root scaling in the specified row, u=the actual unit. Write

$$
\begin{aligned}
B&=S[Z,W]/(Z^M-a^M u,\ W^M-(1-Z)),\\
B'&=S[V,W]/(V^M-u,\ W^M-(1-aV)).
\end{aligned}
$$

The map i has Z->aV, W->W; a is a nonzerodivisor, and both rings are S-free with the stated power bases. In these bases i is diagonal with entries a^j, each repeated M times. The exact conductor is I=a^(M-1)B', contained in B. For necessity multiply any element of the conductor in the V,W power basis by the V power testing its coefficient of V^(M-1); the wrap is a unit. Sufficiency follows from the same diagonal basis. No flatness of i is asserted.

Let c=a^(M-1). The coefficient-extraction pairings of Support BT-C1 on the first root are perfect: in their bases the Gram matrix is antidiagonal with unit entries. The adjoint sends V^j to a^(M-1-j)Z^j. The two-root adjoint is the scalar-extended same map on the free W bases; the second-root equation is pulled back exactly, and its coefficient-extraction pairing is unchanged. Equivalently it is the unique B-linear map h:B'->B with i h=c id, h i=c id. Its existence and both identities can be checked directly on the displayed monomials. The derivative-normalized *ordinary* traces of the finite free row algebras are compatible with i; this follows from generic equality after inverting a and regularity of a, or from the monic dualizing formulas at each stage. The residue/dualizing trace and the ordinary multiplication trace are not interchangeable. The second-root unit coordinate change scales the orientation by a unit, not an extra nonunit conductor. These agree with A232. At compatible power-root refinements the orientation exponent is p(M-1)+(p-1)=pM-1 by transitivity of coefficient extraction, not a Frobenius-equivariant identification for arbitrary gauges.

The precise multiplicative correction is worth recording:

$$
h(d_1)h(d_2)=c\,h(d_1d_2).
$$

Apply i and cancel its injectivity. More generally the product of r outputs equals c^(r-1) times h of their product. There is a genuine multiplicative graded map from B in degree 0 and B' in positive degrees, with the ordinary graded product, to B[t], taking d t^r to c^(r-1)h(d)t^r for r>=1. Thus a linear adjoint does not act as an unscaled multiplicative comparison. These formulas extend to pulled-back module DGAs with the actual coefficient products by bilinearity, using the *arity* grading for the displayed scaling; this grading is not the Nygaard filtration. No higher coherent multiplicative inverse of i is inferred. Any B-linear reverse map satisfying h_b i=b id necessarily satisfies i h_b=b id (invert a, then use a regular), hence bB' is contained in B. The exact conductor is the obstruction to an unscaled linear inverse even with the projection formula. This is a sharp test for coherent carrying, not a lower bound for all logarithmic transfers.

## 2. A joint cochain descent criterion, with no Tor-unitality assumption

The ordinary conductor square yields the exact sequence of B-modules

$$
0\longrightarrow B\longrightarrow B'\oplus B/I
 \xrightarrow{(x,y)\mapsto \bar x-y}B'/I\longrightarrow0 .
$$

Indeed the fiber product is B, by the definition of the conductor, and B' surjects to B'/I. For **any** complex K of B-modules, derived tensoring the triangle gives

$$
K\simeq
 (K\otimes_B^{\mathbf L}B')\mathbin{\times^h}_{K\otimes_B^{\mathbf L}(B'/I)}
 (K\otimes_B^{\mathbf L}(B/I)).
$$

This is ordinary derived module linear algebra; no assumption of underived tensor exactness, Tor-unitality, or descent of arbitrary categories of perfect gauges is needed. Write K_T for these actual derived base changes. A specified class xi in H^q(K_B') lifts to H^q(K) if and only if

$$
[\xi|_{B'/I}]=0
 \quad\text{in}\quad
 H^q(K_{B'/I})/\operatorname{im}H^q(K_{B/I}).
$$

Proof: exactness of H^q(K) -> H^q(K_B')⊕H^q(K_B/I) -> H^q(K_B'/I). All lifts of the class are a coset of the kernel of the first component; for prescribed representatives use the actual homotopy pullback with its matching cochains. This is a *sufficient and necessary* finite conductor-residue test, provided K_B' is the actual derived base change of K and the required comparisons really lie in K_B'. It is not a claim that two objects with equal generic coefficients are base changes of one another.

Also the cofiber of K->K_B' is K⊗^L_B(B'/B). Multiplication by c is the zero endomorphism of B'/B, hence of this cofiber in the derived category. In particular every obstruction to lifting a **linear** joint cochain class is killed by c. On an evaluated DVR with v_p(t)=d and row index l, a has normalized order dl/M, so this cost has order dl(1-1/M). It can be linear in contact depth. The actual source-ideal cones and the AP172 relative exterior profiles, and RA187's persistent higher ordinary Tor groups, must still be retained; the displayed triangle does not make them pro-zero. Even the annihilation bound need not be affordable in the global problem.

## 3. Apply to the actual simultaneous cup problem, not two independent lifts

Use the cup target shifts of Support BT-E1. Suppose the actual two cup maps on a given ordinary supported coefficient have been specified by a chain map f=(f_1,f_2):C->D_1⊕D_2, with actual original marks fixed. Define F=fib(f); use the explicit differential d(x,y)=(d_Cx,f(x)-d_Dy). A homotopy-coherent comparison u,v with f' u-v f=d K+K d acts by (x,y)->(u x,v y+Kx), as is checked by the differential. The obstruction for an actual boundary class is its connecting class in H^(q+1) of the fiber of this comparison. Finite homotopy limits commute, so this last fiber is the fiber of the corresponding map of the underlying supported-class and two cup-target comparison fibers. This proves BT-E1 with the given shifts and sign. BT-E2's derivative equation follows by expanding the actual deformation d_0+epsilon d_1 and f_0+epsilon f_1; variation of both marks enters f_1, and the next relation jet is retained as in RA178/AP162.

When the raw complexes and cup maps are actual ordinary complexes over B and the saturated ones are identified with their derived base changes, apply section 2 to the **single** K=F. This gives one joint obstruction on the conductor quotient and one scalar c for its entire class, not two independent clearings or a conclusion from the individual two cup images. Likewise if the desired comparison is a map between already defined perfect ordinary raw complexes, its actual derived Hom complex and the finite fibers specifying both cup homotopies can be used as K. Internal Hom of a perfect source commutes with derived base change. For strict full-inverse-image Cartier support, support is the fiber of restriction to the localized complement, and this construction commutes with base change. If the original endpoints have different ideals or if the original object is a gauge not identified with a module/coherent comparison, first construct the ambient and complement diagrams and their actual homotopy. The test only applies when their mapping complexes really satisfy the stated base-change identification. In particular H^q(K_B') and H^q(K_B/I) are not replaceable by arbitrary finite presentations or reductions of cohomology alone; all derived Tor and free parts are retained.

A missing comparison square is itself a mapping-complex obstruction, not automatically a vanishing class in F. A lifted class need not supply multiplicativity for two independently moving factors; the arity scaling of section 1 or the actual specified cup homotopies are required. No claim that all original theta/source ideals or supported FW–Nygaard maps are ordinary strict base changes follows.

**Concrete next step C/E/D.** On AP171's actual p=5,k=4,M=5,25 split gauge/positive row, form the true original non-strict supported mapping complex, its saturated comparison, and the conductor-reduction maps before computing the single marked obstruction. Use AP172's relative exterior grades and RA187's log saturation and ordinary derived overlap to compute its terms. The finite saturated row gauge and strict full-pullback transfer of AP164–166/171 and RA182–188 are inputs; AP170 and AP171's literal-row section obstructions remain binding. If an actual conductor excision theorem for the supported syntomic/gauge diagram is needed, state and prove that theorem on this diagram, not on all derived stacks. The new ordinary triangle supplies an exact target and identifies where to seek a smaller supported obstruction. It is not that theorem itself. Only after a finite diagram works, establish compatible cup homotopies along the actual tower and the normalized sum/reference and transition mixing comparison. Retain all positive costs. No full supported or degree gate passed.

## 4. A42/A236 compatibility and remaining scope

A42 independently supplies the conductor reverse on arbitrary coherent ideal pairs J -> B and JD -> B' (underived extended ideal), with the exact ideal-dependent cost Ann_B(JD/J); a Cartier ideal still has the full conductor cost. This is compatible with section 2, which instead uses actual derived base changes and retains Tor. For a genuine commuting semilinear endpoint comparison phi between two actual charts with conductors c_s,c_t, the exact cross-scaled identity is c_t phi h_s=phi(c_s) h_t phi after applying the target inclusion. Keep the two endpoint factors distinct. The cochain conductor-square criterion still requires identification of the original supported mapping complexes and their base changes. Credit [A236](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/adc4c6d2b8c97064f58e08ff07bff316e123d017/checkpoints/CP-A42-massey-quadratic-artin-and-energy.md) for these complementary ordinary ideal/endpoint formulas.
