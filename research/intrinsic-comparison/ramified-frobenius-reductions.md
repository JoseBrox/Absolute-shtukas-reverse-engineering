# Finite-depth normalization under ramification

These comparisons concern a specified equal-characteristic model, not an absolute coefficient theory. Primary source: OpenAI/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026/build/main.tex, especially 5254–5266 (wild height-one extension), 1723–1795 (pointed Frobenius at source levels), and 4291–4370 (the actual thickened corner of the family over an Artin jet). The finite-depth reduction diagram follows the actual-image/containment/defect pattern of Absolute Shtukas AP-004.1, but in this example the depth parameter means powers of a geometric uniformizer π over a field of characteristic p. It is not multiplication by the integer p on the AP-004.1 local modules.

## 1. Wild height-one semilinear stability on a fixed uniform lattice

Let O be a characteristic-p DVR with fraction field K, valuation v(π)=1, and rank a>0. Fix the literal reference lattice O^a with a chosen integral basis. The source treats a commutative height-one factor through its restricted Lie algebra p-operation
  Φ_C(x)=C x^[p],  C ∈ Mat_a(K).
Here x^[p] is the componentwise p-power and Φ_C is additive and Frobenius-semilinear. This is the actual height-one p-map used in the paper; classification of commutative height-one finite flat group schemes by such restricted Lie data, and Cartier dualization for dual factors, are the source's external steps. We use only the displayed p-operation for the lattice calculation.

Define c=max(0,max_{C_ij≠0} −v(C_ij)), with c=0 for the zero matrix. For an effective uniform shift L_m=π^m O^a (m integer ≥0), stability holds if and only if
  v(C_ij)+(p−1)m≥0 for every nonzero C_ij.
Indeed the generators π^m e_j go to columns π^(pm) C e_j; sufficiency for every lattice point follows from semilinearity and O^p⊂O. The least nonnegative uniform exponent is m_0=ceil(c/(p−1)). Globally on a smooth base curve in a fixed generic basis this is the local coefficient formula for the source's effective twist O(−D)^a, with (p−1)D bounding all poles of C. Since C is a rational matrix, the required effective divisor has finite support. The pole bound is invariant under integral change of basis of that fixed reference lattice: C'=U^(−1) C U^[p], and both the transformation and its inverse use integral matrices when U ∈ GL_a(O).

This is not a classification of arbitrary invariant lattices. Even for a diagonal shifted lattice ⊕_j π^{m_j}Oe_j the actual criterion is v(C_ij)+p m_j≥m_i separately. For instance C=diag(π^(−1),1) admits the stable lattice πOe_1⊕Oe_2, strictly larger than its minimal-shift uniform lattice πO². Choosing a different generic rational reference lattice can change the uniform minimum and its defect. If negative shifts are allowed and C≠0, the least integer shift instead uses max_{nonzero entries} −v(C_ij) without clipping at zero; for C=0 there is then no least integer. All following comparisons use the source's effective uniform shifts in the same fixed coordinates. No assertion about a universal minimal invariant lattice or Cartier dual's minimal uniform shift is made.

## 2. Ramification and the named exact induced-reduction diagram

Let O→O' be a ramified extension of DVRs of characteristic p, v'(π')=1 and v'|_K=e v. Both separable and inseparable scalar base changes satisfy this calculation; keep the actual semilinear map C'=image(C). Set
  m_1=ceil(e c/(p−1)),  b=e m_0,  δ_01=b−m_1.
The pullback L_pb=L_0⊗_O O' is literally (π')^b O'^a in the same coordinates (the uniformizer unit does not change it). The new minimal effective uniform lattice L_new=(π')^m_1 O'^a contains L_pb. Both stable; 0≤δ_01≤e−1 because e ceil(x)−ceil(e x) lies in that interval for x≥0. The full actual defect D_01=L_new/L_pb has length aδ_01.

For each integer depth h≥0 let Q_h L=(L+π'^h O'^a)/π'^h O'^a, the induced mark in the same ambient reduction. The named diagram is the commuting diagram of additive p-semilinear maps with exact rows
  0 → L_pb → L_new → D_01 → 0
      ↓       ↓        ↓
  0 → Q_h L_pb → Q_h L_new → D_01(h) → 0 .
Here D_01(h)=L_new/[L_pb+(L_new∩π'^h O'^a)]. This is not naive tensoring of the top row modulo π'^h: that can change the left-hand image. The p-maps descend because L_j∩π'^h O'^a=L_max(j,h) and every uniform exponent ≥m_1 is stable. Thus not only the lengths but the indicated four marks and all arrows are actual in the common reduction. Its length is exactly
  d_01(h)=a[(h−m_1)_+−(h−b)_+].
It vanishes through depth m_1, is linear until depth b, then is aδ_01. Intrinsic uniformizer-adic reduction of the defect object as an O'-module would give a min(h,δ_01); we are comparing the **induced ambient** cuts instead.

## 3. Two successive ramified extensions

Let O=O_0→O_1→O_2 have indices e_1,e_2. With x=c/(p−1), set m_0=ceil(x), m_1=ceil(e_1x), m_2=ceil(e_2e_1x). All maps are actual relative to the same generic coordinates and their inherited semilinear operations. On O_2 the nested stable lattices are
  L_0⊗O_2=(π_2)^{e_2e_1m_0} O_2^a
  ⊂ L_1⊗O_2=(π_2)^{e_2m_1} O_2^a
  ⊂ L_2=(π_2)^{m_2} O_2^a.
The quotient between the first two is literally (L_1/(L_0⊗O_1))⊗_{O_1}O_2, by flatness of a DVR extension (torsion-free module over a PID). The other quotient is the defect from O_1's new minimal lattice. These are the ends of the canonical short exact defect sequence. Therefore
  δ_02=e_2e_1m_0−m_2 = e_2(e_1m_0−m_1)+(e_2m_1−m_2)
       = e_2δ_01+δ_12.
At each common O_2 ambient depth h the exact three nested induced reductions give
  d_02(h)=d_12(h)+a[(h−e_2m_1)_+−(h−e_2e_1m_0)_+].
The second term is e_2 d_01(h/e_2) interpreted only as a piecewise-linear length expression if h/e_2 is not integral, not a purported nonintegral ideal on O_1. When h=e_2k it is the literal base change of the earlier depth-k diagram. Thus stable comparison and transitive ramification commute as maps; *renormalizing to a new minimum at each step* has this exact nonzero correction.

Actual tame-then-wild check: characteristic 5, use π=u² for index 2, then v obeying v^5−u v−u=0, so u=v^5/(1+v), index 5. This polynomial is Eisenstein at u and its derivative is −u, so the second complete DVR extension is totally ramified separable and wild. With rank one C=π^(−1), c=1 and m_0=m_1=1,m_2=3. Thus δ_01=1,δ_12=2,δ_02=7=5·1+2. The O_2 marked endpoints are v^10O_2⊂v^5O_2⊂v^3O_2. At h=6 the three actual reduced lengths are 0,1,3; the total defect 3 equals the first-stage lifted defect 1 plus the second-stage defect 2. At h≥10 the total is 7. Nothing here assumes étale descent of a height-one object across a ramified trait.

## 4. Separate tame control: the actual pointed cross and full preimages

At ℓ-primary level µ_{ℓ^t} with ℓ≠p, the source has a pointed class α in relative degree two on (X,H_1∪H_2), invariant under geometric Galois Frobenius over a fixed F_q-model. Its scheme pullback F_q^*=qΦ is not Φ itself; absolute Frobenius on the finite étale roots contributes q and the coefficient-field action must be separated. Since q is a unit on the band, at each level the source chooses a pointed gerbe equivalence to the q-power band change and iterates that lift within the level. It is finite flat of degree P² for P a power of q on the smooth surface; pulled-back charge multiplies by P and pushforward divides by P. This uses the **whole scheme-theoretic inverse image** of each thick branch: if dH_1 has equation Y^d and dH_2 equation X^d, under X=x^P and Y=y^P their inverse images have equations y^{Pd} and x^{Pd}, not y^d,x^d and not reduced branches. The statement invokes the source pointing/gerbe construction; neither arbitrary wild ramification nor cross-level coherence of chosen lifts is deduced.

At the chosen left or right jet of the family (4291–4370), A=k[τ]/τ^j, the actual corner is
  B_A=A[x,y]/(x^{Pd},y^{Pd}),   R_A=A[X,Y]/(X^d,Y^d),   X=x^P, Y=y^P.
The A-algebra map R_A→B_A is finite free of rank P² by the unique residues 0≤i,j<P in the monomial powers. The source's bundle on the corner, after the stated trivialization of the fixed twist, is free of rank g over B_A (it is locally free over this local Artin ring); its section module V is free of rank P²g over R_A. The central value module V/(X,Y)V has A-rank P²g and k-dimension jP²g. This is the target of the two actual branch restriction maps; the following is a statement on their corner quotients, not a claim that arbitrary branch section maps split.

The exact marked strip relation is
  0 → V/(XY)V → V/XV ⊕ V/YV → V/(X,Y)V → 0,
with diagonal reductions and difference, so the square with the two strips and their central square is Cartesian. In B_A, (X) has precisely monomials with x-exponent ≥P, (Y) precisely those with y-exponent ≥P; their intersection is (XY), and this holds on V by freeness. These are direct A-summands using bounded monomial bases, proving the same ideal intersection and exact diagram after **any** permitted Artin coefficient change A→A' without flatness. The case d=1 gives both strip ideals zero and the same exact sequence. All arrows retain the actual two strip marks, including the central intersection.

## Boundaries for transfer

The wild construction is uniform lattice stability for a specified restricted Lie p-map and its marked depth profiles, not an arbitrary invariant-lattice comparison or arbitrary wild descent theorem. A scalar change of coefficient characteristic is not supplied. In the tame jet calculation R_A→B_A is A-linear and fixes τ, whereas absolute Frobenius sends τ to τ^P (possibly zero) and acts on coefficient scalars. The geometric finite-field pointing uses group-band/Galois compatibility and cannot be inferred merely from the corner monomial identity. None of these computations constructs Frobenius on absolute coefficient modules, a simultaneous all-prime descent, a nonabelian Galois action, or the project’s original sixteen-letter nonbit comparisons. The transferable object is the named exact marked depth diagram and its actual ramification correction, on each stated carrier.
[Exact replay](../../computations/ramified-frobenius-reductions.js).
