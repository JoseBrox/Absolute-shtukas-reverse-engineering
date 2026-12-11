# RA190 — Actual integral polarized reductions on the Hodge-extension interface

E-034 / H-001, CP-E25. Use AHE0 and the newly published CP-H01 at 6c1892a7bdac304df6973d595988f0a78257e792, in particular AHE1's explicit ordinary semistable lattice, AHE2's metric normalization and AHE3's actual near-CM family. Credit H for the integral Weierstrass lift, certified periods, near-CM obstruction and conditional fixed-field Frey bridge. No independent audit of H01's numerical certificates is claimed here. The following supplies a negative/structural test of the proposed symplectic-reduction route on these genuine arithmetic objects, not a transfer from an artificial self-dual double.

Let L, U, W be the actual dualizing, truncated ordinary and Hodge lattices of the regular proper semistable model over Z of AHE0/1. Write W=Z w, let v lift the dual quotient generator and use the actual congruence r mod N, N the squarefree conductor:

    U=Z w_0 + Z v_0,  w_0=Nw, v_0=v+r w.

The cup pairing on L has Omega(w,v)=1 after a choice of orientation, so Omega(w_0,v_0)=N. This is the actual non-unimodular polarization on U, not a new pairing chosen to make U unimodular. On the real Hodge decomposition write v_0=v_perp+a w_0, a=(alpha+r)/N, and keep the actual orthogonal norms u=||w||, b=||v_perp||. In H's normalization ub=pi; the compatible symplectic metric below rescales the Hodge metric by the fixed constant 1/pi on its squared norms. Equivalently use throughout the compatible normalization ub=1. The factor is independent of the arithmetic fiber and does not change AHE0's size (which uses a ratio of two norms).

## 1. Polarized ordinary odd symmetric powers, with the exact lattice

For odd k>=1, use the actual averaged tensor polarization on S_k=Sym^k U. In the monomial basis u_j=w_0^j v_0^(k-j), 0<=j<=k, the only nonzero entries are

    Omega_avg(u_j,u_(k-j))=(-1)^(k-j) N^k / binomial(k,j).

Indeed pair each tensor word of w_0 and v_0 only with its complementary word; averaging counts precisely the reciprocal binomial coefficient. This is a skew form for odd k, symmetric for even k (RA186). It is not in general integral in its displayed normalization. Set c_k=lcm_j binomial(k,j) and Omega_k=c_k Omega_avg; this makes the pairing integral. On the real tensor metric use the compatible Hodge complex structure J^tensor k (squaring to -1 for odd k); the associated squared metric is c_k times the averaged compatible tensor metric. Its orthogonal monomial basis w_0^j v_perp^(k-j) has norm

    sqrt(c_k) (Nu)^j b^(k-j) / sqrt(binomial(k,j))

with the compatible normalization ub=1. Thus the compatible metric is independently specified by the original polarized Hodge coefficient and the fixed integer c_k. No division by factorial or binomial coefficient is made in an integral lattice; the rational polarization is rescaled by its explicit denominator.

For j>(k/2), the actual Hodge sublattice F^j S_k spanned by u_j,...,u_k is primitive isotropic. Its skew perpendicular in S_k is exactly F^(k-j+1) S_k, because the above skew pairing tests the complementary monomials with nonzero integral factors. Its actual polarized integral reduction is

    A_(k,j)=F^(k-j+1) S_k / F^j S_k.

No determinant is assigned by ignoring the original kernel lattice. In real terms F^j is spanned by the orthogonal monomials of w_0-degree >=j: the change from v_0 to v_perp is unipotent triangular in this filtration. J^tensor k interchanges complementary degrees. The metric on the reduction, obtained by orthogonally removing F^j+J^tensor k F^j, therefore has the central orthogonal monomials of degrees k-j+1,...,j-1. The actual integral monomials in the quotient differ from these by a triangular matrix of determinant 1. Consequently its exact metric covolume is

    vol A_(k,j)
      = product_{r=k-j+1}^{(k-1)/2} c_k N^k / binomial(k,r).

(The empty product for the Lagrangian case is 1.) This equals the absolute integral Pfaffian of the actual induced skew pairing. No integral complement has been assumed or its index erased. The kernel volume itself is

    vol(F^j S_k)
      = product_{r=j}^k sqrt(c_k)(Nu)^r b^(k-r)/sqrt(binomial(k,r)),

again by the triangular orthogonal basis calculation. These identities use ub=1; with H's original fixed normalization the corresponding constant factors are explicit powers of pi.

These are actual integral polarized reductions of a geometric Hodge lattice, not arbitrary doubling of the desired marked line. They nevertheless have a decisive limitation: their volumes and Pfaffians are independent of a=(alpha+r)/N. In particular they cannot detect the actual splitting congruence or its near-isometric splitting defect. The entire odd symmetric-power Hodge-reduction family above is therefore blind to the missing AHE lower-size mechanism. This strengthens the rank-two determinant test of AHE4 and the adjacent-size identity RA186. It is not a negative result about every conceivable genuinely relation-sensitive reduction (a different actual marked subobject may detect a).

In AHE3's genuine near-CM semistable family the larger L has s(L)<=-6 h_F+O(1). The same calculation with N=1 and r=0 makes the polarized reductions unimodular up to the fixed binomial normalization, even along that family. Thus replacing U by L and appealing to polarized reduction would actually discard the conductor-sensitive arithmetic obstruction, as H has warned. We do not extrapolate this near-CM counterexample for L into a counterexample for the true U or to AHE-P1 Milestone 2.

## 2. A restriction on the proposed arithmetic-surface extension

On the actual arithmetic surface X->Spec Z, the ordinary Hodge extension U on the base is an extension of rank-one lattices. Pulling it back as an algebraic extension of the two constant bundles does not give a new generically nontrivial rank-two extension on the curve: the original extension is algebraically split on the arithmetic point (the quotient is projective), and its entire nontrivial size is in the choice of Hermitian splitting. Its pullback metrics are constant along each complex geometric fiber. In particular this elementary pullback has no relative connection variation recording the actual node congruence as a horizontal class.

The usual proposed rank-two slope test involves a genuinely relative negative-degree line L_0 on the generic curve and an extension of its inverse by L_0, with the appropriate arithmetic Hodge line pulled back from the base. One cannot manufacture this extension from the above base extension by tensoring the two separate graded lines with L_0 and L_0^(-1) and retaining the old off-diagonal map: that map requires a morphism O_X->L_0^2. Its generic fiber would be a global section of a negative-degree line on the proper smooth curve, hence is zero. In fact pi_* L_0^2=0 when the line is invertible and the model is flat over Z, since a section vanishing generically is zero. The ordinary algebraic Ext group for this proposed negatively graded sequence thus requires a genuinely relative H^1 contribution, not the arithmetic-point splitting. This is a typed obstruction to the naive pullback/twist construction; it does not exclude other moduli or relative extension mechanisms.

We have not found a new arithmetic-surface bundle with the required generic semistability, independent arithmetic Chern estimate, actual relation-sensitive map and correct real/finite indices. No application of arithmetic Bogomolov–Gieseker, Quillen or Bott–Chern anomaly to an unverified supported model is asserted. Neither the above actual Hodge-lattice reduction nor RA187/188's local log carrying identifies U with CB100's higher compact-support line. H's independent lower-size estimate and D's same-object positivity remain open; the present results do not meet AHE-P1 Milestone 2 or RAG-P1.

### Coordination

The actual H01 inputs at 6c1892a7bdac304df6973d595988f0a78257e792 have been read at the checkpoint and AHE3–5 proof interfaces. H's certified sizes for 11a1 and 37a1, the explicit congruence r_p=-x_p, and the fixed-field Frey bridge are not recomputed here. In particular AHE3's negative result is only for the larger dualizing lattice L, not a counterexample for the true ordinary U. The new polarized reduction formulas above are available as tests for the H/D independent comparison; no H branch edit or milestone promotion is made.
