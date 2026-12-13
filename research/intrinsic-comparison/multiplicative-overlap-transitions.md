# CP087-O — Multiplicative monic overlap and the essential precision-transition extension

**F0.7b / F0.5c-C,E,D, actual ordinary monic orders.** Main D-007 at a8c4c53b60641be7427f438bde2c82a71be6ca76. Use the actual AP197–199 packet, AP201, RA208–209 and [S11-N4](native-monic-derived.md), including their full original second-root equation. Credit C/E/Support for the periodic resolution, positive Tor formulas and native equivariance. We strengthen these by a multiplicative resolution, its explicit precision-transition maps, a module-homotopy factorization through the first two homology degrees for strict transitions, and a nonzero extension term that cannot be read from the separate Tor maps. No general syntomic or prismatic realization, no target inequality, and no truncation of the complete nonlinear supported diagram are assumed.

## O1. A multiplicative resolution on the actual order

Keep M=5^n, r^M=5, b=r^v with v=d_i ell>0, a the actual signed unit radicand. Work over the actual p-flat coefficient base B (with or without the actual monic unit-root splitting extension). Fix M,b,a throughout the precision transitions in this note. For g dividing M, put L=M/g, Y_g=V^g in D=B[V]/(V^M-a), Z=bV, and

$$
C_g=B[Y_g,Z]/(Y_g^L-a,\ Z^g-b^g Y_g).
$$

Always retain the original second root W^M=1-Z by the monic free base change on C_g and D; in formulas we suppress W only for notation. This is the actual precision-adaptive order, not an arbitrary ring with the same generic rank. Use the compensated grades of S11-N1/RA208: deg r=1, deg V=-v, deg Y_g=-gv, deg Z=deg W=0, with the appropriate unit-splitting grades and full deck action. All operators below are equivariant.

Set P_g=C_g[V']/((V')^g-Y_g). It is free over C_g and its quotient by f=Z-bV' is D. Write

$$
h_g=\sum_{i=0}^{g-1}Z^{g-1-i}(bV')^i,\qquad f h_g=0\text{ in }P_g.
$$

Before the W-extension, P_g is the quotient of the polynomial ring in Z over B[Y_g,V']/ (Y_g^L-a,(V')^g-Y_g) by f h_g. Both factors are monic regular, so kernel and image in the usual alternating multiplication resolution are exact by cancellation in that polynomial ring. The W-extension is flat, retaining the exact resolution. This recovers the S11-N4 periodic resolution including every higher term.

Upgrade it to a differential graded algebra R_g=P_g tensor Exterior(e) tensor Gamma(t), where e has homological degree 1, t has degree 2 with divided powers gamma_j=t^{[j]}, gamma_0=1. Use the product gamma_i gamma_j=binom(i+j,i) gamma_(i+j), e^2=0, and differential

$$
d(e)=f,\qquad
d(\gamma_j)=h_g e\gamma_{j-1}\ (j\ge1),\qquad
d(e\gamma_j)=f\gamma_j .
\tag{O1}
$$

The Pascal identity proves the derivation rule for the divided-power products; all the other checks follow from e^2=0. The differential squares to zero by f h_g=0. All free generators have group grade zero. Its augmentation to D is a quasi-isomorphism by the preceding exactness, with free C_g terms. Thus it is a K-flat multiplicative resolution and D tensor_{C_g} R_g computes the actual derived self-overlap as a D-module, with its product on homology. One can obtain the induced derived multiplication by tensoring the two K-flat DG algebra resolutions and using the augmentation in one factor; this yields the canonical Tor product. We do not assert that this is a cofibrant simplicial commutative algebra model preserving every E-infinity operation at residue characteristic five.

After tensoring with D, set T=V'/V, and let A_g=D[T]/(T^g-1), N_g=1+T+...+T^{g-1}, I_g=ker(epsilon:A_g->D,T->1). Here epsilon denotes only the group-algebra augmentation, not IR18's precision bit. Denote the resulting multiplicative overlap complex by K_g. Its differentials are now

$$
d(e)=Z(1-T),\qquad d(\gamma_j)=Z^{g-1}N_g e\gamma_{j-1}.
\tag{O2}
$$

The group parameter T is invariant, including under the full joint root/deck action; no splitting into geometric points or division by g takes place. Z is regular in D by p-flatness and b=r^v. At g=1 the resolution is acyclic above degree zero and K_1 is quasi-isomorphic to D.

## O2. Exact Tor algebra and its integral block decomposition

For g>1 the homology is exactly the one in S11-N4, in an explicit multiplicative form:

$$
H_0(K_g)=A_g/(Z I_g),\qquad
H_{2j}(K_g)=(I_g/Z I_g)\gamma_j\ (j\ge1),\qquad
H_{2j+1}(K_g)=(D/Z^{g-1}D)N_g e\gamma_j\ (j\ge0).
\tag{O3}
$$

Indeed multiplication by 1-T has kernel D N_g and image I_g, and multiplication by N_g sends x to epsilon(x) N_g. These are coefficient identities in the cyclic group algebra over arbitrary D, even when g is nonunit. The H_0 algebra acts on even positive homology by its group-algebra multiplication, and on odd homology by augmentation. For two positive even classes the product is the actual class of

$$
(u\gamma_i)(w\gamma_j)=\binom{i+j}{i}uw\,\gamma_{i+j},
\qquad u,w\in I_g.
$$

Every odd-odd and positive-even/odd product is zero (respectively e^2=0 and I_g N_g=0). This gives more information than the two alternating lengths; in particular the even positive classes need not have zero products. At wild levels the binomial factors cannot be suppressed. Derived finite reduction must be taken on the actual free complex O2 and retains its products, not by reducing O3 homology alone.

There is also a useful explicit **D-linear**, not algebraic, splitting into elementary two-term complexes. In even degree use A_g=D*1 direct sum I_g (augmentation), in odd degree use A_g=D N_g direct sum J_g, with J_g the span of 1,T,...,T^{g-2}. The latter is a complement since N_g's last coefficient is 1. Multiplication by (1-T) maps J_g isomorphically to I_g with basis 1-T,T-T^2,...,T^{g-2}-T^{g-1}. Thus, in addition to the free D in degree zero, the entire complex splits as a direct sum over j>=0 of

$$
E_{g,j}=[J_g\xrightarrow{\,Z(1-T)\,} I_g]
\quad\text{in degrees }2j+1,2j,
$$

$$
O_{g,j}=[D\xrightarrow{\,Z^{g-1}\,} D N_g]
\quad\text{in degrees }2j+2,2j+1 ,
\tag{O4}
$$

with the displayed identification of the norm basis. All these blocks are equivariant and free before taking finite coefficient reduction. In particular every positive Tor remains nonzero in arbitrarily high degrees for g>1 and v>0 on the actual specializations, as in S11. The decomposition gives no bounded perfect model of an individual K_g. It is not a decomposition into algebra factors.

## O3. Actual transition in output precision at fixed geometric M

For g_1 dividing g_2, let k=g_2/g_1. The actual inclusion C_(g2) -> C_(g1) is Y_(g2)=Y_(g1)^k, Z unchanged. It extends to the pre-overlap free algebras P_(g2)->P_(g1) using the same V'. The polynomials f agree. In P_(g1) the complementary factor h_(g2) maps to k Z^{g_2-g_1} h_(g1), by grouping the geometric sum into k blocks and using Z^{g_1}=(bV')^{g_1}. Consequently the canonical underlying derived comparison K_(g2)->K_(g1) has the following actual multiplicative chain representative:

$$
F(T)=T,\qquad F(e)=e,\qquad F(\gamma_j)=c^j\gamma_j,\qquad
c=k Z^{g_2-g_1}.
\tag{O5}
$$

Here T^g2=1 is mapped to T^g1=1. Before tensoring, use the same maps on the divided-power resolutions and their augmentations; naturality of the free derived tensor construction gives the actual transition induced by the inclusion of orders. Compatibility with O1 is exactly the h-factor identity. Products of divided powers are respected by c^{i+j}, and c multiplies correctly under composition of successive order changes. The W-root is unchanged, so the proof applies after its original flat extension. This is an explicit monic-order transition, not identification with either of the two independently prescribed Frobenius maps.

On homology of the unreduced complex F acts on H_0 by the natural quotient, on H_{2j} by c^j times the map of augmentation ideals, and on H_{2j+1} by k c^j (N_(g2) maps to k N_(g1)). If g2>g1>=2 then g2-g1>=g1, so every map on homology in degrees >=2 is zero. In degree one the map is multiplication by k modulo Z^{g1-1}, which need not be zero. At g1=1 there is only degree-zero homology. No assertion of identical Tor groups across orders is made.

A stronger result holds on the actual underlying derived module, not merely its homology. For g2>g1>=2, the entire transition is chain homotopic to a map through the three-term free subcomplex in each K_g consisting of the free D in degree zero and E_(g,0), O_(g,0). This subcomplex resolves its homological truncation through degree one. In other words it retains degree-zero and degree-one homology and their actual induced extension maps; it has free terms in degrees 0,1,2.

To prove this claim, use the direct decomposition O4. The low blocks map into the low blocks by O5: the free augmentation section goes to itself, the even lower I to I, the odd complement J can have a norm component, and the even scalar upper of O_(g,0) goes to the scalar upper. On each high block with j>=1 all terms of F are divisible by c^j (upper even terms have c^{j+1} where appropriate). After dividing by c^j, the result is still a chain map because that scalar is regular in D, and maps into the corresponding high target blocks. Every target two-term block in O4 has a chain homotopy annihilator Z^{g1-1}: on an even block apply Z^{g1-2}(1-T)^{-1} from its lower to upper term, and on an odd block apply the identity of the norm coordinate to the upper scalar. These homotopies have ds+sd=Z^{g1-1}. Since Z^{g1-1} divides c^j, each high block restriction of F is explicitly nullhomotopic. Equivalently project to the high source summands, divide the high map by Z^{g1-1}, and compose with this target homotopy. At each degree there are finitely many summands, so the full homotopy exists. It is equivariant (the group algebra bases have grade zero), including the original W-extension. For g1=1 use the augmentation contraction onto D. Thus the bounded-transition statement is at the level of modules with explicit chain homotopy, not merely separate cohomology estimates.

This factorization persists under derived finite coefficient reduction because the free models and homotopy can be reduced. In particular use the low *free complex* of degrees 0,1,2, not just H_0 and H_1 modulo the coefficient. It does NOT identify the entire individual overlap with a bounded complex, prove that the low complex is closed under all products or higher coherent operations, or show that the full original marked mapping fiber factors in this way. Root refinement changing M,b and the original source/Frobenius maps is a different operation. Those maps and their homotopies must actually be compared with O5.

## O4. An indispensable low-degree extension class

The preceding bounded-transition result must not be misread as permission to use only the two separate Tor maps. Assume g2>g1>=2, k=g2/g1, so k is a nonunit power of 5 on the actual orders. Write D/Z for D/(Z). Consider the actual kernel class

$$
\omega=1-T^{g_1}\in I_{g_2}/Z I_{g_2}\subset H_0(K_{g_2}).
$$

It is primitive in that free D/Z augmentation-ideal summand (two distinct coefficients 1,-1) and maps to zero in H_0(K_(g1)). The following actual derived lift of the map D/Z->H_0(K_(g2)), 1->omega, uses the two-term free resolution [D --Z--> D] in degrees 1,0:

$$
1\text{ in degree }0\longmapsto 1-T^{g_1},\qquad
1\text{ in degree }1\longmapsto (1+T+\cdots+T^{g_1-1})e.
\tag{O6}
$$

It is a chain map by O2. Its composite with F has zero degree-zero term and degree-one term N_(g1)e. On the odd target block O_(g1,0) this is the class

$$
1\in\operatorname{Ext}^1_D(D/Z,D/Z^{g_1-1})\simeq D/Z .
\tag{O7}
$$

Here the Ext formula follows from the actual free resolution by Z; the upper exponent g1-1>=1. The composite lands in H_1(K_(g1))[1] in the derived category of the homological truncation through degree one. This identification is intrinsic for a map inducing zero H_0: the truncation triangle H_1[1]->tau_(<=1)K->H_0 gives a unique factorization of its derived morphism class through H_1[1], since Hom(D/Z,H_0[-1])=0. Thus O7 is not an artifact of the choice of odd complement in the target.

If we change the lift of the same kernel class to tau_(<=1)K_(g2), the difference factors through H_1(K_(g2))[1] by the same triangle. On H_1 the comparison is multiplication by k, as just proved. Under the Ext description, any change in O7 is therefore a multiple of k in D/Z. Consequently the **residual extension class**

$$
\boxed{1\in D/(Z,k)}
\tag{O8}
$$

is independent of the lift and nonzero: both Z and k belong to a maximal ideal above the wild prime in the actual chart (e.g. at r=0, with V a unit). The assertion is local at that locus, not at a generic point where Z is invertible. This proves that no choice of splittings of the two low truncations in the derived D-module category can make the strict transition simply the block-diagonal maps of H_0 and H_1. Indeed a block-diagonal comparison on a lift of the kernel of H_0 would give zero, contradicting O8. It detects a morphism component invisible on the separate homology maps, even if k annihilates the entire H_1 target.

The explicit witness O6 also remains nonzero after derived mod 5^N reduction for any N>=1: a further derived base change to a residue field above Z and 5 gives zero differentials in the two free complexes used to detect O7, while the actual upper-coordinate map has coefficient 1. If the reduced morphism were zero, its further derived base change would be zero. This statement concerns the actual witness, not a purported equality of all reduced Tor groups with O3.

## O5. Exact relevance to the foundation

This is substantive progress on the native higher comparison. The actual precision-adaptive monic self-overlap is still nonperfect, but for a strict **fixed-M order transition** its underlying comparison admits an explicit equivariant low-degree model, and the nonzero O8 extension is a mandatory component of that model. Thus a proposed comparison using only lists of Smith factors, separate homology maps or generic tensor realizations is insufficient. Conversely infinite positive Tor alone no longer rules out a bounded model of these particular transition morphisms.

Next construct the **actual** two marked cup/endpoint comparison maps on a trace-specific higher replacement and test whether their prescribed homotopies factor through this low model (retaining O8), or exhibit nonvanishing evaluation in the higher tail. Combine with [CP087-P](derived-root-phase.md)'s derived phase detector. This would require an actual comparison of the native filtered/Frobenius gauge with these ordinary derived algebras, plus metric and arithmetic degree control. None of these additional identifications is proved here. Keep the original raw conormal obstruction RA209/AP199 and the independent phase/normalization costs; the low transition is not an inexpensive unscaled return to the original source.

**Exact verification.** The checker [computations/CP-087/check_phase_overlap.js](../../computations/CP-087/check_phase_overlap.js) executes integer cyclic group-algebra arithmetic and divided-power products: 1896 DG/differential and decomposition cases, 5832 Leibniz cases, 24840 multiplicative transition cases, 6210 explicit tail homotopy basis checks, 45 extension witnesses and 3450 composition cases. Executed in ECMAScript with BigInt. The actual monic ring identities and Ext argument are mathematical proofs; the integer models are diagnostic, not a computation of the original syntomic mapping spectra, finite-field model of all actual periods, or Lean verification.
