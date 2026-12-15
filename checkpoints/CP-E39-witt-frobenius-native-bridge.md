# CP-E39 — Released Witt/Frobenius operations and exact native precision comparison

Assignment **E-049**, 15 December 2026. Start main CP097 c3d9cb0018d18d7d152a397ba505eadb15a26a94, starting E38 20c6382730916f85a5c6bd999737b6d1acd3440a. Scope issue #11 comment 7717968303. The CP096 strategic pivot supersedes E-048; old marked elliptic results retained independently, not obligatory gates of the released theory.

[Full source audit and proofs RA236–240](../research/relative-addition-geometry/102-released-witt-frobenius-native-bridge.md) · [Exact checker](../research/relative-addition-geometry/check_e39_witt_bridge.py) · [Executed output](../research/relative-addition-geometry/output_e39_witt_bridge.json).

## Dependencies and provenance

- [Official archive index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html); actual Lean text fetched from [pinned unofficial mirror e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic). CP096's manifest comparison retained. No independent unpacked archive authentication, complete dependency audit or Lean kernel replay in this session. No third-party source redistribution.
- Main CP096/097, operative master plan/mailbox and workflow read. C51 60e3871f4672cdc74dfb9677a310105dda2a0f1b (from C50), actual AP227–229 checked at the Witt/finite-rank interface; T08 13f0107c7867357e07616d4e23a65e3d368a3204 (from T07), new reply checked; H17 5a6782f1bb6a7ad990a58e5fae8afdfd4ecbb262 (reply checked). CP097's finite rank/defect bridge and T08's noncommuting entropy construction complement, rather than imply, the new local proofs. Other specialist conclusions retained at their recorded scopes. No main modifications or merge.

## Results

### RA236 — Source-based decoding, distinct from the original monic chart

Read the actual assigned project-11 M41697, M65465, M35199 and project-zeros M22030, M65951, M19709, M21443, and defining imports. M36453 defines the polynomial ring in Witt **coordinates**, normalized weights p^(j+1-d_l), evaluation, Witt-additive Hasse coefficient operators and translated high-weight spaces. M58801 gives the depth map by iterated actual Witt Frobenius and its characteristic-p power formula. M65465/M81211 give the label-renaming compatibility. M71008 evaluates integer lifts, not Teichmuller representatives. M56484's bounded relation span and null recursion are not an unrestricted ideal construction.

M32461/M22030 define residue maps to algebraic closures of prime fields. M83735/M88240/M17221 give the base-change/regular-representation proof of the Frobenius matrix-rank law on base-reduced subobjects. M19709/M21443 and their checked supporting modules give the real-profile digit/precision law, including its min(j,j') Gram factor and shear condition j<=j'+i. The theorem in M21443 assumes p>=7; our old native example p=5 is not a direct application. The special project-11 coefficient alias w080701.w702044 and the exact measure definition underlying the full profile construction were not independently traced to their defining files; no identification with another source coefficient is asserted.

### RA237 — Integral multigraded depth transport with exact derivative ideals

For depths d_l<=D_l and H_l=p^(D_l-d_l), use the integral Witt-Frobenius coordinate substitution Phi from P_d to P_D. In every multihomogeneous degree the explicit monomial complement with shared-digit exponents <H_l and unrestricted new digits is a basis over Phi(P_d) after localization at p. The matrix reduces mod p to a permutation by Euclidean division of exponents, hence has unit determinant at p. This gives a genuine filtered split injection, free faithful flatness, and exact rank multiplicities over Z_(p), Z_p and their coefficient quotients.

The actual Witt-additive comultiplication commutes with Phi. Comparing its coefficients and projecting to the b=1 columns of the integral basis isomorphism gives the exact equality of derivative ideals

    J^D_gamma(Phi f) = P_D Phi(J^d_gamma(f)).

Thus the indicated derivative-ideal transport is two-sided, including integral precision, with exact contractions and joint ideal/module diagrams. It strengthens the local inclusion read in M58801 w930522; it does not yet identify the released bounded null recursion. Translation at a deeper point and at its Frobenius image gives exact preimages of the translated high-weight support spaces.

**Finite-real charge:** for depth 2->3 at normalized weight <=1, the specified ordinary monomial complement has exactly one nonunit Smith factor

    |1+(-1)^p p^(p-1)|.

At p=5 this is 624. The forward operator norm in the displayed Euclidean coefficient bases is at least p^p. These are exact costs of this particular integral comparison, not unavoidable costs for every possible choice of complements or the original true metric.

### RA238 — Finite unramified Frobenius lift, and precise ramified obstructions

On W_N(k) for finite k/F_p of degree f, the actual Witt-Frobenius automorphism fixes the prime-base coefficient ring Z/p^N. For any base-extended submodule, twisting the matrix entries acts by genuine ambient semilinear transport. The regular multiplication matrices are conjugate by the integral Frobenius matrix. Hence all finite image lengths and p-filtration lengths, normalized by f, agree, with exact image/preimage/intersection operations on the simultaneously twisted diagram. At N=1 this is the ordinary finite model of the released Frobenius rank law. An arbitrary fixed k-line not defined over F_p need not satisfy it.

By contrast on our ramified finite free coefficient D with r^M=p, M>=p, no unital ring map W_N(D/p)->D/p^N reducing to the first Witt coordinate exists for N>=2: the Teichmuller element [bar r] has Mth power zero, but every required lift r+pb has Mth power p times a unit. The same proof applies to r^d with 0<d<M and its exact nilpotence exponent. Nor can absolute Frobenius of D/p lift to an endomorphism of D/p^N: the image of r would have Mth power divisible by p^2, contrary to r^M=p. This forbids the specified direct identification, not all Witt-valued/prismatic comparisons. The unramified field embedding/norm product is separate.

### RA239 — Actual monic Teichmuller specialization and derived precision loss

For the actual monic overlap R(g,c), g=p^e, c=r^v V, and H=p^t with g'=g/H>=p, gv<=M, the integral depth substitution specializes on the Teichmuller points to the actual phase-power maps

    R(g',c^H) -> R(g,c),    X'->X^H, T'->T^H.

This is a commuting diagram of actual monic equations and bar terms, compatible with the original first D and flat root extensions. No Witt-vector-to-ramified-lift inverse map is assumed, and both original W roots remain distinct. E38's paid-contact threshold Hv retained.

The comparison on the genuine periodic resolution is even evaluation T'->T^H and odd evaluation multiplied by c^(H-1) N_H(T). On the g'-1 selected augmentation blocks the map is D/c^H->D/c, with kernel cD/c^H; g-g' target blocks are missing. On the norm block it is the injective map D/c^(g-H)->D/c^(g-1), multiplied by c^(H-1), with cokernel D/c^(H-1). The corresponding defects in root-uniformizer length per coefficient rank are

    augmentation kernel (g'-1)(H-1)v, cokernel (g-g')v;
    norm kernel 0, cokernel (H-1)v.

Both coefficient-derived parities retain these block comparisons at every finite modulus p^N, using the explicit identification of each annihilator term by p^N/a for scalar block [a]. Divide by M for normalized p-valuation lengths. The diagonal is unchanged. This computes actual underlying derived comparison costs, not the full syntomic algebra/marks or a consequence of generic rank. Only a geometric residue-point readout loses the indicated nilpotent phase and Tor; derived base change itself does not erase the Tor.

### RA240 — Exact elementary digit-shear and joint entropy defect

For independent uniform E,E' in D/p^N, with D finite free rank R over a DVR with residue cardinal q=p^f and r^M=p, compare reductions at r^a,r^b before and after the shear E->E+p^iE'. The common refinement has additional entropy R log(q) max(0,a-b-Mi). Equality holds exactly at a<=b+Mi. The normalized defect is

    log(p) max(0,a-b-Mi)/M.

For a=Mj,b=Mj' this gives the released elementary precision threshold. For a matrix shear the extra entropy is the logarithm of the cardinality of the **joint** image of the cut map from the second-observation kernel to the first-observation quotient. Thus it preserves the common map rather than adding independent marginal costs. The elementary nested reduction steps of M64137 give the exact min(j,j') log p Gram factor after normalization. This is a finite elementary entropy/precision model, not the full completed real-profile existence theorem in M21443 or the general noncommuting rank/degree realization.

## Verification and continuation

Executed locally with Python 3.13.5 and SymPy 1.14.0: 10,376 exact diagnostics, including 146 weight grades with independent integer ghost recursion, determinant and Smith checks, actual addition/Hasse coefficient transport, degree-two unramified conjugacy and finite lengths, cyclic chain identities, derived block lengths, elementary digit-shear enumeration and ramified obstruction depths. The committed checker and output match the executed files byte-for-byte, with hashes in the proof. Reproduce with python research/relative-addition-geometry/check_e39_witt_bridge.py. No Lean replay or full higher cohomology computation; independent mathematical review pending.

**Next:** combine the simultaneous filtered complement and joint digit cut map with C51's bounded relation spans, products, intersections and dual annihilator ranks, preserving the actual normalization/cost in M64596/M67108 w903476. This is the precise missing bridge from local transport to the common arithmetic rule. Extend beyond the Teichmuller locus only using a correctly typed ramified lift ring. Coordinate T08/CP097 on joint rank/entropy and real degree. No full model equivalence, no qualifying new major theorem, no main edit or merge.
