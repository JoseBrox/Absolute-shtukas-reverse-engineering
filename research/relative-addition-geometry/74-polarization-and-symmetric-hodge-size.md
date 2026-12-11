# RA186 — Typed polarization obstruction and symmetric Hodge-extension size

Late CP-E24 interface: Main CP-079 e353c6a06c867f7e7451ac40b36685d44b08ae02, E-034 / AT-16, R2/R4/R7/R8, H-001. Credit Main's conditional integral symplectic-reduction test and AHE0. The calculations here test actual specified objects. Neither an unproved positivity principle nor an identification of the new Hodge extension with CB100 is made.

## 1. The original higher Tate coefficient is not a self-dual symplectic coefficient

At a matching active Tate prime use the original actual three-channel local coefficient, with common bottom as in RA176/AP161. Its pure ordinary weight-k coefficient and the retained mixed-monomial subobjects have a filtration with Tate weights j=1,...,k+1 (the final twist (1) is included). The original AP70 marked extensions add trivial top directions of weight zero; in particular this remains a representation whose graded Tate weights are nonnegative, with nonzero grades of weight >=2. This statement concerns the actual Tate domain, not the potentially good dyadic field.

There is no nondegenerate Galois-equivariant pairing of such a coefficient with itself into Q_p(1). Indeed choose an element of the local cyclotomic image with infinite-order character chi (for example 25 at two). Its eigenvalues on the coefficient, including on the marked extensions, are among chi^j with j>=0, with actual multiplicities from the filtration. On an equivariant pairing into the target of eigenvalue chi, a generalized eigenspace of eigenvalue chi^j can pair only with the generalized eigenspace of chi^(1-j): this follows from the intertwining identity for the map to the Tate dual, or from the primary decomposition of the operator. The eigenvalues chi^(1-j) for j>=2 are absent. Thus all those generalized eigenspaces lie in the radical of every such pairing. This holds irrespective of the nonsplit marks, not only after declaring them split. In particular the original positive-weight coefficient cannot be made into the desired nondegenerate integral symplectic coefficient by changing an ordinary free lattice or by choosing a new compatible real norm.

The natural pure tensor polarization is of a different type: the elliptic Weil pairing takes values in Q_p(1), so its k-th symmetric tensor pairing, with the two final twists, takes values in Q_p(k+2). It is symmetric for even k. There is no equivariant nonzero scalar identification Q_p(k+2) -> Q_p(1). Actual local Tate duality instead pairs the cohomology of the coefficient with the cohomology of its true Tate dual. Combining these into a hyperbolic self-dual object is possible but pairs the marked determinant with its inverse; its full volume cannot control the marked rank-one quotient. The latter is Main R2's explicitly excluded shortcut. Similarly AP109's genuine exterior perfect pairing on the compactified semiabelian cohomology is of degrees 1 and 2, whereas the two marked global classes of AP70 are extension classes. They are not yet a primitive integral isotropic pair in that exterior lattice. An actual comparison of these different types would be needed to use its orientation for the required symplectic reduction. This local weight obstruction does not rule out a self-dual *larger geometric complex* with actual dualizing twists and a genuinely new relation-sensitive reduction.

## 2. AHE0's actual ordinary semistable lattice in symmetric powers

Use AHE0, on its stated regular semistable elliptic curve over Q, not on an unverified Weierstrass lattice and not automatically on AT-1 at the bad dyadic place. Let L be the dualizing de Rham lattice and U the ordinary truncated de Rham lattice, with actual inclusion. AHE0 gives a primitive Hodge generator w of L, a lift v of the quotient generator, and U=Z Nw+Z(v+r w), where N is the squarefree conductor and r is the actual splitting congruence modulo N. Write the Hodge orthogonal decomposition

    v = v_perp + alpha w,
    w_0 = Nw,    v_0 = v+r w = v_perp + a w_0,    a=(alpha+r)/N.

Use the actual Hodge metric on the real space (and its real structure). Put u=||w|| and b=||v_perp||. Give its ordinary symmetric powers the Hilbert quotient norm from the tensor-power metric; equivalently embed into the symmetric tensor subspace by the characteristic-zero averaging map. The averaging here specifies the **real metric only**, never an integral division by k! at a coefficient prime. This is a fixed, coefficient-defined metric, not a norm optimized using the desired marked height.

In degree k the lattice inclusion Sym^k U -> Sym^k L has exact Smith factors

    1,N,N^2,...,N^k,

because (w,v+r w) is a unimodular basis of L, and the two U generators in that frame are Nw,v+r w. Thus its index is N^(k(k+1)/2). The ordered monomials in w_0 and v_perp are orthogonal with norms

    || w_0^j v_perp^(k-j) ||
       = (Nu)^j b^(k-j) / sqrt(binomial(k,j)).

The formula follows by counting the binomial number of orthogonal tensor words in the symmetrization. Passing from this orthogonal basis to the actual integral monomials in w_0,v_0 is unipotent triangular. Therefore the exact real covolume of Sym^k U is

    ((Nu)b)^(k(k+1)/2)  product_(j=0)^k binomial(k,j)^(-1/2).

It contains no information about the splitting congruence r or alpha separately, as expected from the determinant of the triangular change of basis. The corresponding covolume for L has u instead of Nu. This verifies that the full polarized symmetric determinant and the ordinary/dualizing lattice index do not detect the actual splitting defect.

There is, however, an explicit adjacent extension that does detect it. Let F^j be the Hodge sublattice of Sym^k U spanned by the integral monomials of w_0-degree >=j (the filtration on the real space is the corresponding geometric Hodge filtration). For 0<=j<k take F^j/F^(j+2), with its actual subquotient metric. It is the arithmetic extension

    0 -> F^(j+1)/F^(j+2) -> F^j/F^(j+2)
         -> F^j/F^(j+1) -> 0.

Its two successive graded norms are those of the displayed orthogonal monomials at j+1 and j. In this two-dimensional quotient the integral lift of the j-th generator has orthogonal splitting error exactly (k-j)a times the (j+1)-st orthogonal monomial, by the binomial expansion of v_0. Every other integral lift adds an integer multiple of that latter generator. In the Bost–Kunnemann logarithmic size convention used by AHE0 we therefore obtain

    s_(k,j) = log(Nu/b)
              + (1/2) log((j+1)/(k-j))
              + log dist((k-j)a, Z).                         (186.1)

This is the actual adjacent extension size of the specified symmetric lattice and metric. In particular for the last adjacent extension j=k-1,

    s_(k,k-1) = s(U) + (1/2) log k,

including s=-infinity in the zero-size case. For all j, dist(m a,Z)<=m dist(a,Z) gives

    s_(k,j) <= s(U) + (1/2) log((j+1)(k-j)).

One must not use a converse to this inequality: if a has a nonzero rational fractional part whose denominator divides k-j, the adjacent size may be -infinity even when the original size is finite. Thus taking higher symmetric powers or an adjacent Hodge extension of this actual ordinary semistable lattice does not produce an independent lower bound on s(U) or on the conductor-height slope. In the last adjacent position its lower-size problem is exactly the original one with the stated known scalar correction. These are geometric-size identities, not an arithmetic comparison with the original AP70 compact-support marked determinant.

For the rational bilinear pairing induced from the alternating polarization on rank two, one also has an exact tensor-coordinate warning. In a symplectic basis with pairing one, the symmetric tensor pairing of w^j v^(k-j) with w^(k-j) v^j, under the averaging convention, is (-1)^(k-j)/binomial(k,j); other entries vanish. The proof counts only the tensor words paired with their complementary words, with the corresponding sign. In even degree the pairing is symmetric, and at primes dividing the binomial coefficients the ordinary monomial lattice is not an integral self-dual lattice for this averaging normalization. The integral divided-power dual is a different lattice. This is another reason to retain the actual ordinary symmetric coefficients and their determinant factors rather than assume that a normalized polarization on them is unimodular.

## 3. What remains

The original log higher weight-four AP70/FL19 coefficient and the new AHE0 semistable lattice are different, actual objects. The formulas of §2 can be used as explicit checks in cooperation with H-001 when its actual integral bases and periods have been computed. They do not compare the two by fiat. A genuine regular supported self-dual complex with both marks, its independent real norm, and an affordable morphism to/from the CB100 line has still to be constructed. In particular no application of an arithmetic Bogomolov–Gieseker theorem to the present derived stacks, no Quillen/Bott–Chern anomaly estimate on a verified regular supported model, and no independent lower bound on the actual full size or marked degree is claimed. The weight obstruction and exact adjacent-size identity are scoped negative/structural tests for E-034, not a no-go theorem for the new H route. RAG-P1 remains unmet.
