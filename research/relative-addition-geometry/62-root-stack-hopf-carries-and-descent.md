# RA173 — Actual unit-sensitive Kummer coefficients on root stacks: tensor descent and a sharp Hopf obstruction

**Track and scope.** E21 / E-029, coordinated with C-031. Use AKS18–19, AKS22–23, AP143–147 and the two genuine endpoints of FL4. This is a finite pre-dlog construction of the actual local Kummer modules and their multiplication laws; it is not an identification of their entire higher supported FW–Nygaard realizations. It explains a new multiplicative obstruction behind replacing the literal ramified tensor nerve by coarse invariants.

## Unit-sensitive extension of the root-stack coefficient

Let A be a DVR, uniformizer pi, fraction field of characteristic zero, and let the actual local periods q_i be pi^(e_i)u_i with u_i in A^×. On the active Tate charts use the genuine squared half-nomes, in particular the two original Frobenius endpoints separately (not a modification of one). The following construction works with arbitrary integral e_i, and positive e_i on the actual Tate domains. For M>=1 set B=A[z]/(z^M-pi). Use the actual root stack
\[
 {\cal R}_M=[\operatorname{Spec}B/\mu_M].
\]
The usual root-stack quotient presentation is as in AKS18; the following finite group scheme and equivariance are given by explicit equations and require no abstract comparison theorem.

On B, for every v=(v_i) in (Z/M)^l take the representative 0<=v_i<M and the finite free unit-root component
\[
 \operatorname{Spec}B[w_v]/(w_v^M-\textstyle\prod_i u_i^{v_i}).
\]
On the component indexed by a pair v,w define addition into the component v+w mod M with root coordinate
\[
 w_v w_w \prod_i u_i^{-\lfloor(v_i+w_i)/M\rfloor}.
\]
The group law is associative by the carry identity for the representatives modulo M; it has the usual zero component mu_M and constant top (Z/M)^l. These maps are ring maps between the displayed finite free algebras even at residue characteristic dividing M. The diagonalizable root action on this group scheme is
\[
 z\longmapsto g z,\qquad
 w_v\longmapsto g^{-\sum_i e_i v_i} w_v,\qquad g\in\mu_M.
\]
It respects both the root equations and all multiplication laws, since changes of the representative exponent under a wrap are multiples of M. This gives a finite flat group scheme over the stack, by descent along its actual atlas, with the displayed bottom and top. No choice of a root of a unit in the base field is made.

Over the generic field the product z^(sum e_i v_i) w_v is invariant under the action and has Mth power prod q_i^(v_i); the wrap factors are exactly prod q_i^(-carry_i). Hence the generic finite group is the actual Kummer group of [Z^l→G_m], e_i(top)↦q_i, not just its valuation extension. Taking the two Tate endpoint parameters separately preserves their actual nonmatching unit phases (AKS22). On split Tate charts the one-period realization is precisely the finite Tate module system; on the actual even symmetric charts the generic quadratic splitting twist cancels as in GT7. We do not infer integral descent of the unsplit elliptic curve over the unmodified DVR from this construction.

For M|M' with z_M=z_(M')^(M'/M), the powers of the unit roots, with the representative-wrap unit factors, give the usual transitions on the finite Kummer system. Explicitly for a v'-component put v=v' mod M, c_i=(v'_i-v_i)/M; send w_(v') to w_(v')^(M'/M) prod u_i^(-c_i). Its Mth power is prod u_i^(v_i), and it respects multiplication and equivariance (under the indicated power map on the root group). These transitions compose. The generic maps on actual endpoint parameters are exactly the original Kummer transitions; the moment-unit torsors on the generic charts and their cochain operations of RA169 continue to use those same units.

### Literal ramified tensor nerve

All equations, group-scheme laws and actions base-change to any finite faithfully flat extension of A and to every tensor power of that extension over A. The original descent datum is the one on the **literal** tensor nerve, not the normalized product of its field factors. The equations therefore provide actual effective fppf descent of the finite pre-dlog Kummer group and of its unit-root torsors on this stack. The construction is natural in morphisms of the marked period/root data that preserve the relations; all genuine maps so obtained, and their cochain maps on the generic etale site, obey base change. This gives more than scalar residue agreement: the unit-valued coefficients, both original endpoint root systems and their laws are carried by the same diagram.

The original higher supported coefficient has additional requirements. In particular a generic symmetric power and its degree-one moment extension are not thereby identified with a finite free filtered prismatic complex over A. There is no assertion here of a new weighted trace along a nonetale division cover, descent of the actual theta ideal, an equivariant grading of the raw prismatic endpoint, or an isomorphism between the two distinct Frobenius maps. AP143's wild inertia obstruction and C-031's actual higher-evaluation hypotheses remain. The good-field cofinal pointed comparison of AP138–139/FL17/RA166 retains its established scope, and is not extended to arbitrary wild charts by the elementary finite group construction alone.

## Sharp coarse tensor carries

In the B-coordinate algebra of the above group, the component v has free basis w_v^j for 0<=j<M. Put E(v)=sum e_i v_i and s(v,j)=[E(v)j]_M (least nonnegative residue). These generators have root grades -E(v)j modulo M, so the invariant A-lattice in this component has the exact basis
\[
 f_{v,j}=z^{s(v,j)} w_v^j.
\]
AKS19 gives a one-pi bound for the underlying linear comparison from the coarse invariant lattice to the root-stack lattice. But its multiplicativity is a separate issue. The product f_(v,j)f_(v,j') in a fixed component is f_(v,j+j' mod M) times the unit wrap factor prod u_i^(v_i floor((j+j')/M)) and pi raised to the carry
\[
 \left\lfloor\frac{s(v,j)+s(v,j')}{M}\right\rfloor .
\]
Distinct components multiply to zero. On the component pair v,w the coproduct of f_(v+w mod M,j) in the rational generic algebra is
\[
 \pi^{-c}\, \prod_i u_i^{-j\lfloor(v_i+w_i)/M\rfloor}
          f_{v,j}\otimes f_{w,j},
 \qquad
 c=\left\lfloor\frac{s(v,j)+s(w,j)}{M}\right\rfloor.
\]
This follows from the actual multiplication law, the chosen grades, and z^M=pi, not from a comparison of abstract group algebras. In particular one pi denominator suffices for this coproduct, and is necessary if any e_i is nonzero modulo M: take the corresponding v=unit basis vector, w=-v, j=1. The two residues then sum to M. The unit factors never affect that valuation. Therefore coarse invariants in general are **not a Hopf algebra with the original generic coproduct**, even though the linear one-pi inverse exists. Exact linear descent is insufficient to identify the cup operations of the higher supported coefficient. This failure occurs before taking dlog, and in particular cannot be tested by only the scalar residue of the original endpoint.

For arbitrary free graded B-modules with homogeneous bases of grades a and b, choose invariant basis z^s times the homogeneous basis vector, where s=[-a]_M. The map from the tensor product of the coarse invariant lattices to the invariants of the tensor product has exact diagonal factor pi^floor((s+t)/M). For r tensor factors it has pi^floor((sum s_i)/M). Thus on this actual graded diagram the ordered tensor carry is at most r-1 layers and is attained for M>=r with all s_i=M-1. Associativity and compatibility of the carry along all bracketings is the integer identity obtained by Euclidean division of the sum by M. This gives a uniform finite bound for genuine graded tensor comparisons, independent of increasing the root order. It is not a bound for ungraded objects on an actual ramified Čech nerve. For an already-defined graded bounded complex with grade-preserving differential and maps, the same invariant bases, or the grading projections, give termwise natural tensor comparisons with those bounded carries. One must still verify that the specific supported complexes have these gradings and that their Frobenius comparison maps, connecting maps and theta ideal maps respect the full descended diagram. No such verification is supplied here.

This exact obstruction answers part of the original ramified comparison task negatively: using coarse invariants as if they were a multiplicative inverse of the genuine root-stack descent can erase an actual cup defect. The positive finite flat model and the ordered comparison bounds are a concrete target for C-031's graded higher realization. They preserve the Kummer unit phase and both original endpoint periods, but the filtered higher supported realization remains an open step.

## Determinant consequence and limitation

On the frozen-unit formal boundary RA170's new finite correction has zero signed Euler length; this eliminates that particular signed correction on the *whole finite complex* without changing the original pure lattice. Together with RA171 it replaces the previous unnecessary pure-enlargement cost and allows mark-preserving rational compression. None of these calculations gives an independently metrized common arithmetic line at all finite places and infinity. The degree-one carry can still be linear; a torsion-only finite correction cannot itself yield a nonzero rational marked comparison to the independently positive base cotangent of AKS18. The latter is rationally acyclic, and no new transfer of the marked degree to the geometric Milnor–Wood benchmark follows. For actual use of the product formula, the missing step remains a nonzero common rational comparison, an independent archimedean norm and all the remaining finite terms (including the ordered tensor carries where incurred, the original global marked obstructions and any new auxiliary support). Conditional on these further comparisons, RA170 identifies one finite term whose full signed contribution is zero. This is a real improvement in the finite accounting, not an unconditional bound of the original log covolume.

**Verification.** check_e21_pre_dlog.js independently verifies all 44,099 associativity-carry cases for M=2,...,20 and all 722,665 component-pair wrap/grade cases in that range. The group-scheme assertions follow from the explicit equations and the carry identity, rather than the finite enumeration. The actual higher supported FW–Nygaard comparison has not been computed.
