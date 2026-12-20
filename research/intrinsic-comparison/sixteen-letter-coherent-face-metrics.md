# One real metric on the original common face

**Source and scope.** Main cd5e3b6a204af04afd5fd3ea282e8f0a617d0837; common-bit-atlas.md §§2–4, shift-flags.md §2, sixteen-letter-coherent-refinements.md, sixteen-letter-branch-section-naturality.md, sixteen-letter-three-direction-square.md, and marked-gauge-height-obstruction.md §§1–2. The actual original P,C, literal 7c/4 and 5c/2 masks, old side hulls, H42 native mixed C and ρ=(234) are unchanged. Numerators below are ordinary finite real log volumes, not an identification with an unprovided CP123 or source adelic height.

## 1. First missing datum and exact metric criterion

CP123-B gives an integral lattice comparison, a split basis and finite histogram/score assignment; its orthogonal Gaussian rotation is on the score pair. CP120-S expressly says the real scores are labels, separate from the integral matrices. Neither specifies a positive bilinear form on the marked CP123 lattice, let alone one whose restrictions and quotient norms agree on every carried object. A dot product mentioned for a prior finite ordinary covolume calculation is a declared comparison choice for that calculation, not a native metric. CP139's declared bit-sector Euclidean form belongs to another, explicitly distinct atlas. The minimal missing datum here is one independently specified positive form on the actual common ambient real lattice (or a proved source-compatible height/slope assignment), with the same transported restriction/quotient norm through the diagrams and tensor products. In particular it cannot be selected anew from a desired marked inequality or to flatten the chosen section.

With such a form G, let q:V→V/K be a primitive lattice quotient, metrize the real quotient by the orthogonal quotient norm `||qx||=inf_{k∈K_R}||x+k||`, and write s_⊥ for its orthogonal lift. An exact linear section is s=s_⊥+A with A mapping to K_R, so
  s* s=I+A* A,
  D_G(s):=log vol(s)=½ log det(I+A* A)≥0.
Here the determinant is the positive determinant of the Gram operator on the source quotient, and log vol is relative to that quotient metric. All singular values of s are ≥1. Thus contraction, isometry and zero volume excess are equivalent to image(s)=K_R^⊥. This gives a precise degree condition, with sign conventions explicit (some heights use the negative logarithm). For a primitive integral splitting L=K⊕s(qL), D_G(s) is also H(K)+H(s(qV))−H(V) for H=ordinary log covolume of actual lattice intersections; equivalently minus the sum of log sines of principal angles. Thus the finite index is 1 and this is genuinely a real remainder on the same integral comparison.

There is a separate restriction condition. For an actual subspace V_i⊂V, the quotient norm intrinsic to V_i/(K∩V_i) equals restriction of the ambient quotient norm on q(V_i) iff
  orthogonal projection P_K(V_i)⊂V_i .
Proof: both norms minimize ||v+k|| over their respective fibers, whose unique ambient minimizer k=−P_Kv must belong to the smaller fiber for equality. In particular primitive integral restriction alone does not give real restriction. If K⊂V_i (as for the e002/e004 shared old E) this equality always holds, for any common positive form.

## 2. Two fixed real metrics and a sharp difference on the genuine H42 refinement

On verified H42, the old q39 coordinate kernel is K_c=span(E2,E3,E4). Its previously retained literal partner span is L_c. Refine coherently so as to preserve the actual full native H42 P,C (both original side diagrams and selected actual joint-square marks stay fixed, not the entire square). The established optimal rank40 product kernels are exactly
  K_{s,t}=span(E3+sE2,E4+tE2),  s,t∈Z ,
with the common active partner product-section image L=L_c⊕Z E2. Indeed the actual Vef5=γ1+G5−G1+E2−E1 forces E2 fixed; all entire old side hulls and retained physical coordinates are unchanged. The earlier criterion is no native metric claim. Some graph is zero-volume-excess for fixed G iff L_R^⊥ is contained in (K_c)_R and its unique graph over E3,E4 has integral entries. Equivalently, on the whole L one must have G(x,E3)+sG(x,E2)=G(x,E4)+tG(x,E2)=0, with necessarily s=−G(E2,E3)/G(E2,E2), t=−G(E2,E4)/G(E2,E2). Thus a metric compatible with old physical masks need not yield an integral orthogonal refinement.

Use one declared G_ρ on the physical lattice as a finite comparison probe: literal split-coordinate dot product except G(E2,E3)=ρ with |ρ|<1 and each coordinate still unit. E2,E3,E4 sit in one genuine joint bad cell; this form makes the existing literal cut projectors orthogonal. Use its same copy on each of the three partner factors and standard real dot product at the four-root sector. The actual literal permutation ρ_cycle=(234) is then isometric. No Gram data are varied with the section or across faces. The E-plane is orthogonal to the old retained complement L_c, and the coarse q39 section is isometric. The two old side hulls are orthogonal to this E-plane and quotient restriction norms on those old side hulls really coincide.

On E2,E3,E4 the determinant of G is 1−ρ². The Gram matrix of the two K_{s,t} generators has entries `1+2ρs+s², t(ρ+s), 1+t²`, so determinant is `(1−ρ²)(1+t²)+(s+ρ)²`. A basis of K together with E2 has determinant a unit relative to the ordinary E-basis. The Schur complement therefore gives the sole local section singular value not necessarily 1:
  λ² = 1+t²+(s+ρ)²/(1−ρ²),
  D_G(s_{s,t}) = ½ log[1+t²+(s+ρ)²/(1−ρ²)] .
All other 39 local singular values are one (on L_c). This follows also from projecting E2 off K; its quotient norm is 1/λ.

* For the standard literal dot product (ρ=0), the coordinate graph s=t=0 is an exact simultaneous lossless comparison, while the volume excess of other valid coherent graphs is unbounded in |s|+|t|. All these coverings have the same valid marks and cut/carry arrows, with primitive integral quotient and section; no finite-place defect in the splitting distinguishes the growing real cost.
* For the independently specified unit-coordinate metric ρ=1/2, the minimum over integral s,t is ½ log(4/3), achieved at (s,t)=(0,0) or (−1,0), never zero. A common isometric natural refinement preserving every named original mark needs at least rank41 in this product-kernel class; killing only E4 is a marked coherent rank41 choice whose complement is precisely orthogonal, so the bound is sharp. The positive obstruction for a prescribed metric is not a no-go for some better independent source metric: the original data do not choose either of these forms.

For the literal product section on the four-root, three-partner global H42 carrier and its rank40-per-partner quotient, the singular values are λ^j, multiplicities 4·binom(3,j)·39^(3−j); its ordinary real log volume excess is 12·40² log λ, or (3/40)log λ per quotient dimension (normalize by ambient instead if that is the declared size). The product quotient metric really is the tensor of the local orthogonal quotient norms: its orthogonal complement to the total kernel is the tensor of the local orthogonal complements. These are exact finite real spectra, not a native asymptotic normalization.

**Not an artifact of insisting on tensor sections.** For any global fine/projector-preserving section of this fixed product quotient, preserving the actual C_H42 forces the active-leg read on r_L q(E2) with any quotient spectators to be the original r_L E2 with those spectators. Indeed C_H42→q(C_H42) is injective on the active pair (its sole verticals A5,E5+2A1 are retained), and after q on spectators this forces each original C column. Apply the literal both-lower projector Λ and their combinations; E2 lies in their actual bad projection (Vef5 provides it). This proves the read on the entire 40²-dimensional subspace r_L q(E2)⊗Q⊗Q. In the fixed product metric the read id⊗q⊗q is contractive, whereas the orthogonal section reads s_{⊥,local}(qE2), not E2, if λ>1. Hence no arbitrary isometric section either. Moreover on this subspace A=s−s_⊥ has each singular lower bound √(λ²−1): that is the normalized norm of the required difference after this contractive read. By min–max D_G(s)≥40² log λ on the global quotient. The exact global minimum for a nonproduct section is not claimed; sharpness of the displayed spectral formula is for the natural product section. This lower needs the same native C and literal fine projectors, not only a score or a sum estimate.

## 3. Shared e002/e004 quotient: any fixed common real metric sees the actual lift conflict

In the exact common original d-face E, the two equally valid local marked rank20 receivers share literal kernel K=Zk, k=A2+A4, and same old quotient. On x=q(A2) their lifts are A2 and −A4, a primitive difference k. As K⊂E, the real quotient metrics inherited from a common G really agree with the intrinsic E/K metric (§1); one cannot blame this on a quotient normalization mismatch.

For ANY fixed common positive G on E, at least one of the two real excesses is ≥
  ½ log(1+||k||²/(4||x||²)).
Indeed compare each lift against the same orthogonal lift of x; their vertical correction vectors differ by k, so one correction has norm at least ||k||/2. For ordinary split dot product both attain exactly ½ log 2 in this one split plane, all other axes orthonormal. They cannot both be isometric for any prescribed common G (uniqueness of orthogonal lift of x). The larger common identity refinement previously proved remains compatible and gives zero splitting excess. This real witness is on the exact same original overlap and the actual same q map, not a comparison of independent metrics or fitted scores.

## 4. Uniform finite-real necessity, stated at the actual normalization

For a declared finite measure size b_n and primitive section at stage n, the genuinely separate nonnegative real line item is
  b_n^(-1) D_{G_n}(s_n)= (2b_n)^(-1)Σ_i log(1+σ_i(A_n)^2)
                      = b_n^(-1)Σ_i (−log sin θ_{n,i}),
where θ are principal angles of the section image with the actual kernel. If one also compares two literal marked submodules U,V at common windows, the standard primitive-lattice identity gives the finite index of L_U+L_V in its saturation plus the nonnegative quotient principal-angle term (see marked-gauge-height-obstruction.md). A signed total or a fixed-prime estimate cannot hide either of these terms. To claim uniform real cost requires a bound on these normalized angular/determinant sums on the SAME diagrams on which one controls the normalized all-prime log indices. If moreover taking limits from angle/valuation truncations, one needs appropriate uniform control of their tails; a bound on the number of discarded generators or on finitely many windows cannot substitute for small normalized log cost of discarded directions. Uniform lower angle bounds together with rank/size control are sufficient but stronger than necessary; if using weakening via a moment, prove the normalized logarithmic control directly.

Our integer family with fixed physical G_0 and unchanged actual mixed marks has arbitrarily large local real cost already at fixed finite stage; the angle tail can diverge under orthogonal repetitions with a fixed positive proportion of these ports, despite completely unit integral splitting data. This is a finite-real necessary control and a counterexample to deducing it from algebraic naturality. It is not a proof that this face has positive density in the full native CP123 sequence, nor that all possible better selections of sections fail. To pass the original sixteen-letter acceptance gate one still must specify independently the source-compatible shared G_n or true height, verify it restricts and transports on all genuine mixed maps, and prove a uniform angular/prime budget with explicit stage normalization; neither the isolated family nor a chosen metric here closes that gate.

Independent source comparison detail: sixteen-letter-cyclic-marked-face.md labels its ordinary split dot product explicitly as a specified Euclidean computational choice, not source height. sixteen-letter-balanced-arithmetic.md's finite-template bounds do not supply a metric or bounds for this unrestricted CP123 mixed comparison; it even separates fixed template bounds from growing generated words. The noncomparability statements above are only about the actual displayed H42 and old e002/e004 overlaps under the stated independently fixed G, not a purported failure of those distinct positive controls.

## Exact rational Gram replay
```js

const A=(x,msg)=>{if(!x)throw Error(msg)};
const det3=M=>M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
 -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
 +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]);
const dot=(u,G,v)=>u.reduce((z,x,i)=>z+x*G[i].reduce((w,y,j)=>w+y*v[j],0n),0n);
const e=[1n,0n,0n];
let n=0;
for(let [h,p] of [[1n,0n],[2n,1n],[5n,-2n],[7n,3n]]){
 const G=[[h,p,0n],[p,h,0n],[0n,0n,h]];
 for(let s=-8n;s<=8n;s++)for(let t=-8n;t<=8n;t++){
  const k=[s,1n,0n],l=[t,0n,1n],b=[k,l,e];
  const gram=b.map(x=>b.map(y=>dot(x,G,y)));
  const DK=gram[0][0]*gram[1][1]-gram[0][1]*gram[1][0],D=det3(gram);
  A(D===h*(h*h-p*p)&&DK>0n,"real Gram determinant");
  // λ² = norm²(E2)/(norm²(qE2)) = h DK/D
  const rhsNumerator=(h*h-p*p)*(1n+t*t)+(h*s+p)**2n;
  A(h*DK*(h*h-p*p)===D*rhsNumerator,"exact quotient norm ratio");
  if(h===2n&&p===1n){
   A(3n*h*DK>=4n*D,"sharp lambda squared >= 4/3");
   A((3n*h*DK===4n*D)===(t===0n&&(s===0n||s===-1n)),"equality exactly");
  }
  n++;
 }
}
text({rationalGramChecks:n,minRhoHalf:"lambda^2=4/3",q41:"orthogonal E4"});

```

**Bounded versus lossless.** Within this particular preset one-parameter metric family, if one is allowed to choose a single graph for that specified G_ρ, t=0 and integral s nearest to −ρ always give local D≤½log(4/3), with equality only at |ρ|=1/2. For |ρ|≤1/2 use ρ²/(1−ρ²)≤1/3; for |ρ|≥1/2 use (1−|ρ|)/(1+|ρ|)≤1/3. Thus positive error at rank40 is a lossless-condition obstruction, not the failure of every finite uniform tolerance on this fixed family. Independent stage-by-stage minimizers do not automatically define a coherent section if the physical overlaps or dominant metric change. For the fixed Gρ and the chosen graph, orthogonal replication preserves the stated normalized product cost without growth.

## Comparison with released norms and heights

Two ordinary coefficient embeddings can [agree on the observed quotient metrics but disagree on their common refinement](sixteen-letter-frobenius-refinement-metrics.md). Separately, [the released height normalization](sixteen-letter-released-height-calibration.md) shows why unscaled ordinary reductions of the two diagonals cannot serve as its local windows.
