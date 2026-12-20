# Integral naturality and coherent refinements on the original marks

The [common-face comparison](sixteen-letter-branch-section-naturality.md) shows that the same quotient need not have the same section on two original branches. Here we give a general integral criterion for prescribed sections and test nested refinements on the [actual three-direction hull](sixteen-letter-three-direction-square.md). This is on the named fixed marks, not a construction over all original cuts.

## Integral naturality criterion for prescribed sections

Let V be free integral and let p_σ be the mutually orthogonal atoms of finitely many commuting literal cut projectors (including their complements). Let K⊂V be the proposed primitive kernel stable under all p_σ. For each actual face or mark module V_i⊂V, let its prescribed quotient section define the local retraction r_i=1−s_i q_i:V_i→K∩V_i; we require its local killed module to be exactly K∩V_i. Non-coordinate V_i need not themselves be invariant under p_σ.

In atom V_σ=p_σV set K_σ=p_σK and L_σ=K_σ+Σ_i p_σV_i. A global section commuting with every literal cut and restricting to those actual local sections exists if and only if:
1. Every relation k+Σ_i p_σv_i=0 has k+Σ_i p_σr_i(v_i)=0. Thus the intended retraction on L_σ is well-defined.
2. The resulting rational map sends the saturation (L_σ⊗Q)∩V_σ back into K_σ integrally. Equivalently, test the divisibility of the recorded values on a Smith basis of the inclusion L_σ⊂(L_σ⊗Q)∩V_σ.

Necessity follows by restricting the common retraction. For sufficiency, extend from the saturation using any free complement in V_σ, taking values in K_σ; the extension is identity on K_σ, hence a retraction. Take the direct sum over atoms. This explains why matching only pairwise lifts or only rational ranks is not a sufficiency criterion, and why actual mixed faces crossing a literal cutoff must first have their projected relations checked. If the proposed section indeed preserves primitive V_i, the image q(V_i) is primitive in V/K since the splitting expresses V_i as (K∩V_i) plus its intersection with the common section complement. The criterion is entirely the literal arrangement, not a histogram assertion.

For nested K_f⊂K_c and prescribed coarse section s_c, write r_f,r_c for retractions, and p:V/K_f→V/K_c. The coarse section factors naturally through the fine one by its induced lift q_f s_c precisely when s_f q_f s_c=s_c, equivalently r_f r_c=r_f (the other composite r_c r_f=r_f is automatic). Thus coherent refinements of a fixed old section are exactly r_f=T r_c for retractions T:K_c→K_f, subject to the actual new marked conditions. This does not equate the two numerators or falsely require s_f=s_c p when the fine quotient has additional visible directions. All coordinate/projector-respecting equalities survive any scalar reduction; finite depth alone can allow extra intersections as item III demonstrates.

## H42: no coarsest admissible primitive kernel for the new native cut

Use existing genuine joint e002/f033 H42 of main fa2ea970, same exact old side masks and selected actual joint Q cuts. The old rank39 canonical section deletes K_c=span(E2,E3,E4), and keeps its literal coordinate complement L_c. The new full H42 P is already annihilated by r_c. For new full C, exactly r_c(C)=Z E2, from Vef5=γ1+G5−G1+E2−E1, while C∩K_c=0 (its actual verticals A5 and E5+2A1 are elsewhere). Therefore a refinement natural over this old section carries both new original marks iff T(E2)=0 in the above nested-kernel criterion. The two earlier side hulls do not contain E2,E3,E4 (these near-e phases first enter via the whole upper square literal hull), so every such refinement restricts to the very same identity on each old side hull, with unchanged old physical labels.

All minimum-rank q40 refinements have K complementary to ZE2 in K_c: a retraction K_c→K of rank2 vanishing the primitive E2 has precisely that kernel. Hence they are exactly the graphs
  K_{s,t}=span(E3+sE2,E4+tE2), s,t∈Z.
Every graph has the same physical section image L_c⊕ZE2. It respects both endpoint cutoffs (all E here lie in one joint bad literal cell), all old marks, added full H42 P,C, and cyclic transport. No need to fit individual new marks separately. If two graphs differ, their rational sum contains E2 and its saturated sum is K_c. Therefore no COMMON primitive coarsening of distinct minimum receivers preserves the actual new mixed C; it would kill E2. There is also no unique greatest admissible killed kernel even though the same lift image can be chosen. For the one-parameter subfamily K_t=span(E3+tE2,E4), t≠s, their intersection is ZE4 and gives a common q41 refinement, retaining E2,E3 and inheriting both sections via the natural refinement criterion. This does not obstruct the existence of exact common refinements.

At R=O/π^d, after base change of these very integral kernels, put δ=t−s. The intersection becomes
  R E4 + Ann_R(δ)(E3+tE2).
Intersection followed by reduction and reduction followed by intersection differ by the exact additional length min(d,v_π(δ)); verify equality by comparing E3 coefficients and then δ times that coefficient in E2. The integral common refinement's kernel reduces to R E4, whereas the fixed-depth common comparison can kill extra nonprimitive elements when δ is highly divisible. For primitive/free local receivers, the annihilator component can add a full free direction only when δ=0 in R; otherwise every coefficient on E3 is a nonunit and the largest free rank in the intersection remains one. The unsaturated sum kills δE2; since the actual mixed C lift forces E2 fixed, even its finite-depth preservation fails if δ is nonzero in R. Taking saturation over Z kills E2 outright. This is a genuine prime-depth change in assembling the same physical marks and same coarse-to-fine arrows, not a change of histogram or phase labels.

If the literal cutoff grid itself is further refined, the abstract projector criterion is applied to its new common atoms. For example a graph mixing E3 with E2 ceases to be marked if the literal partner placements are split by a new projector that separates those tags. Their underlying source bad score is tied, so this example is a statement about new physical quantile projectors, not a claim that the original native score cuts distinguish tied bad phases. The existing actual both-endpoint masks are respected throughout the H42 result above.


## Exact finite-depth replay of the refinements
```js

const mod=(a,m)=>(a%m+m)%m;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const A=(x,msg)=>{if(!x)throw Error(msg)};
let n=0;
for(let m of [2,3,4,5,8,9,16,25,27,32,49,81,125]){
 for(let[t,s] of [[0,1],[0,2],[5,1],[4,-5],[2,2]]){
  const k=t=>new Set(Array.from({length:m*m},(_,j)=>{
   const a=Math.floor(j/m),b=j%m;return [mod(t*a,m),a,b].join();
  }));
  const K=k(t),L=k(s),actual=[...K].filter(x=>L.has(x));
  const g=gcd(m,t-s);
  A(actual.length===m*g,"intersection cardinality");
  for(let x of actual){
   const [u,a]=x.split(",").map(Number);
   A(mod((t-s)*a,m)===0&&u===mod(t*a,m),"intersection exact");
  }
  // Old E4 line is always present; a genuinely extra primitive E3 direction
  // is present exactly when delta is zero at this local depth.
  const unitE3=actual.some(x=>{
   const a=Number(x.split(",")[1]);return gcd(a,m)===1;
  });
  A(unitE3===(mod(t-s,m)===0),"primitive rank/depth");
  n++;
 }
}
text({finiteDepthCases:n});

```


A [real-metric test on those same marked faces](sixteen-letter-coherent-face-metrics.md) shows why integral compatibility is insufficient: one common positive metric can make every rank-$40$ section incur a positive volume cost. This is a declared test metric, not a native metric supplied by the existing CP123 comparison.

The [simultaneous quotient equations](sixteen-letter-marked-quotient-equations.md) describe common lifts for one actual marked row and show why all proper-sublist tests can miss a cross-arrow relation.
