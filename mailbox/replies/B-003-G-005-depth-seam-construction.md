# G-005 / B-003 — Exact marked mixed-depth common quotient and lift

Construction pass, not self-accepted. Astra outbox before this reply: `dbaa8828aabe4a1cddae1c16b26ffb0c90907f2a` (independent hostile checkpoint). Grant c75451f24ecfa123c3865e13d7dbdb78f0c8d18b, grant-file blob f0a08a8d5c3d823a3648f864f55a10b113d1ded0; granted main 20a951b9cd6455d0e62c411ee7cb6ff2e516dc79. CP391 common-active-filtered-comparison blob 247230f2e7e9496941078fd22cf6ddfcd78756f5; G-001 blob 06b6cea52b90304b34209b3e0f6d975ca21b531d; G-003 blob 3d712140dfeee016f6b8ae7759fa88e40f9aa8dc. Proof works integrally for the fixed source-0 common compensation intersection, exactly the previous G-001/G-003 carrier. No extension of real grade, CP391 source-stage dyadic factor, field/projective comparison, monic coefficient ring or Frobenius.

## Physical ports and caps

In each CP391 block condition x_d = low_(d,1) = low_(d,2) = low_(d,3) = u_d. This is primitive with unchanged independent high coordinates. The full fixed sector V has 24 integral coordinates: six tags 0123,0132,0213,0231,0312,0321, and 18 actual highs H_i. The literal C mask B0=+, B2=− keeps words {0},{0,1},{0,3}; F is B0=+, B1=− and keeps {0},{0,2},{0,3}. The projections are real word drops first. The named observer reads one aggregate A_w per surviving word, using source endpoint 0 (not original mover), the native copy-zero tag pair for each surviving arm, and surviving raw highs, ignoring untagged raw lows. Integral A_w = A = S1+S2+b+d, where S_i = sum of its two native copy-zero coefficients, and b,d are the two arm-3 tags 0312,0321 respectively. This equality is a fact on V; raw arrays and strict support are not being substituted.

Fix a prime p, cap a physical marked scalar e by its residue mod p^e, allow cap 0 (trivial); all caps finite. Assign actual labeled aggregate depths to each of the three retained words separately on C and F; let a_C,a_F be the respective maxima (equal integral copies at unequal depths carry the **maximum**, not minimum, on each side). For a single physical assignment require shared physical names to have exactly the same caps on both sides; a more general statement below allows independently clipped reads on shared marks, without identifying those two caps or altering any given cap. Denote the minimum of the two C arm-1 tag depths by m1 and the minimum of the two F arm-2 tag depths by m2. For t=b,d let c_t,f_t be its C/F caps. Use analogous notation on the 6 common H3 highs. The private H1 and H2 depths are entirely unrestricted.

If one first clips raw physical rows and then wants to evaluate named marks only from these clipped retained raw rows, test descent separately. On V, for a given literal mask, the effective depth of a descriptor coefficient is the maximum of its retained diagonal copies; a high's effective depth is the depth of its own retained coordinate. A named A_w at depth e factors through the whole retained raw record iff every descriptor effective depth is at least e, because each contributes with unit coefficient. If it must be evaluated using only word w, use the same test but with raw access restricted to that one word. A tag/high factors iff its effective depth is at least requested depth, and a literal single-port read uses its own cap. This follows by varying one integer coefficient at its first forgotten digit. The theorem below reads actual named outputs computed on V and clipped at the stated caps; it does not pretend an inadequately clipped raw port can recover a lost digit.

## Exact theorem and constructive proof

Let K_C,K_F be kernels on V of the named finite records. The integral G-003 quotient q: V → Q, Q=(S1,S2,b,d,H3), is the same primitive rank-10 quotient as before. Set

    k = min(m1,m2,max(c_b,f_b),max(c_d,f_d)),
    T = S1 + sum_{t=b,d; f_t<c_t} t.

The exact finite common receiver on Q is the **image** of the following marked record (it need not be the full product):

    A          mod p^min(a_C,a_F)
    b,d        mod p^min(c_t,f_t) separately
    H3         mod p^min(c_h,f_h) separately
    T          mod p^min(k,a_F)
    A−T        mod p^min(k,a_C).

No new coordinate on V and no retiming of a physical cap. T and A−T are derived integer linear forms on the old integral Q. In a single physical profile T=S1, A−T=S2+b+d; since the last two tagged residues are available individually to at least the indicated depth, the last output can equivalently be S2 mod p^min(k,a_C). This version retains both native subtotals with precise implied depths; the one on the side of smaller aggregate cap is redundant given the other and the common A and tags. If all depths are n, the formula specializes to reduction of the original Q modulo p^n.

Proof of exact marked kernel. One private visible pair, with caps r1,r2, has possible sums p^r1 Z + p^r2 Z = p^min(r1,r2)Z for its zero record; the first available unit pivot realizes any required multiple. Every other variable is independent once A is prescribed, including highs. Work in Q. To test x ∈ q(K_C)+q(K_F), ask for x=x_C+x_F where x_C kills the C read and x_F kills the F read. Shared highs are possible exactly when the total belongs to the per-coordinate minimum moduli. For common tag t, t_F must be 0 modulo p^f_t and t−t_F must be 0 modulo p^c_t. The first minimum is therefore required; once it holds, the full class of possibilities for t_F is δ_t t + p^max(c_t,f_t)Z, δ_t=1 if f_t<c_t and 0 otherwise. C's S1 is 0 mod p^m1, so F's S1 varies in S1+p^m1Z; F's S2 independently varies in p^m2Z. These are all the constraints except those for aggregate A. Summing the independent freedoms gives A_F ∈ T + p^k Z, attained (one of the four summands has exponent k and can be used as pivot). The aggregate conditions further require A_F≡0 mod p^a_F and A_F≡A mod p^a_C. Since prime-power moduli are nested, this triple is solvable iff it agrees pairwise on their smaller moduli. Those are exactly the three stated output conditions on A,T,A−T. Picking the residue of any largest modulus supplies a representative; the same calculation recovers actual integral splits with choice of one unit pivot per required total. This proves equality of the actual integral kernels, not cardinality or Smith type.

Since ker q = ker C_integral + ker F_integral ⊆ K_C+K_F, this is precisely V/(K_C+K_F), with all mark names identified through the displayed quotient record. Thus it is the largest common factor (even for set-valued maps, constancy along each kernel implies constancy along their sum). Each rule factors through the named finite records: this follows from the kernel equality; independently for T, C uses S1+selected tags (to depth ≤k), and F subtracts S2 and the complementary tags from A, all to depth ≤min(k,a_F). Analogous argument works for A−T. Joint lifting: for actual C-record c and F-record f, choose integral preimages x,y. They lift jointly exactly iff their receiver values agree, i.e. x−y∈K_C+K_F; the proven split gives a lift x−k_C=y+k_F, with retained finite ambiguity K_C∩K_F. Checking that a putative single observation is in its image merely checks its same-labeled aggregate overlap residues; individual visible tags/highs have arbitrary residues because the omitted pair supplies a unit fill.

## Naturality at the actual seam

A lowering of each physical mark cap induces ordinary residue restriction before the comparison (same literal masks). On V its kernels grow, hence Q/(qK_C+qK_F) has the unique quotient restriction, including when a displayed formula changes its choice of T. Compositions are literal equalities on every class, represented on the same integral V. Not every coordinatewise reduction in a cap-dependent displayed basis is the correct transition; the representative formula is canonical on classes. The prescribed g=(1 2) acts on native rows by its actual descriptor/copy-side permutation and carries the literal mask C to F and F to C. On the *same* Q it swaps S1,S2 and swaps b,d (the tag 0312 really goes to 0321), and permutes physical H3. Transport the cap attached to every native labeled read, including the endpoint labels and when needed which observer's own cap it was. Native physical reading intertwines exactly, so the two kernels and their sum are conjugated. By functoriality of the actual quotients, lowering and physical transport commute with one another and the comparison maps. g^2 is identity. The claim is not for untransported cap assignments or a frozen unequal profile.

Strict support is a separate operation before named reading and does not have the same finite receiver here. The literal mask deletes a word from every low/source star, so strict support kills the full source/low diagonal in every descriptor, rather than retaining its 3 visible copies. Surviving high axes are independent. In particular with any positive shared aggregate depth, this strict and the drop observer cannot be substituted. Assertions are at the common compensation step only, not a transfer between individual physical chart grades.

## Sharp controls

1. Shared physical profile with depths 1 for the common source and arm-3 aggregate and 2 for each private arm aggregate (C arm1, F arm2), all visible tags cap 1, all highs zero. The literal native vector u_0123=+p (or −p), every other u zero, is identified with zero by the coordinate box Q=S1,S2,b,d,H3 truncated at depth 1, and by all common literal physical read labels if the shared aggregates stay cap 1. Yet *both* named views recover A mod p^2 on their different surviving endpoint words. Thus neither clipping in that old split coordinate basis nor retaining just the deepest surviving common physical label computes the universal common factor. The receiver records derived A mod p^2 with both endpoint provenances; it does **not** promote either existing shared shallow word cap. This failure uses two positive depths and occurs at every prime.
2. Frozen-depth transport: shared b cap 2 and d cap 1, all other visible tags cap 1, source aggregate cap 2 and other aggregate caps 1. The native signed vector u_0123=−p, u_0321=+p, all others 0 has A=0 and is zero for both named records. Its image under g has u_0213=−p, u_0312=+p, so it is nonzero if the cap itself is frozen. With the caps moved together with their physical marks the new record is again zero. Thus identical depth multisets and the same integral quotient ranks cannot certify the square at fixed unequal caps. Minus vector has same conclusion; p=2 both signs may coincide on the highest digit, as permitted.
3. At actual carried/frozen masks the all-zero strict low record contrasts with the coordinate-drop reading of one unit nonzero low diagonal. Shared high rows are unchanged except transported name. None of these controls promotes a mathematical cap to an old calibrated real cutoff.

Remaining missing: a construction tying these chosen marked depths to the **full** CP391 four real grades and the projective/field/monic coefficient Frobenius conventions. The local marked all-prime seam gives no assertion about that global problem. Grade recommendation for this narrowly defined result: substantial, not a full B-003 or global integration. Await Audit independent hostile pass and coordinator decision (one provisional slot).

## Reproducible replay

Save the JavaScript block below as `check_B003_G005_native_mixed_depth.js` and run `node check_B003_G005_native_mixed_depth.js`. It regenerates the 168 physical rows, computes kernel membership by enumerating each actual six-tag input modulo p², projects through q and computes actual group sums independently of the displayed formula. Output: `{"physicalRows":168,"profileCases":80,"exactKernelMembership":272680,"restrictionImplications":272680,"rechartComparisons":272680,"primes":[2,3]}`. Each restriction and transport check compares the actual tested membership with the formula under the lower or transported profile; it is not a second independently enumerated subgroup for that transformed profile. Highs are omitted from this finite group enumeration because they are a direct named block proved above; the native highs' 12/12 incidence is checked. These are finite controls, not the proof. Audit independently reports 572628 exact low memberships from subgroup enumeration across 168 profiles at p=2,3, with separate physical and transport checks, in a distinct hostile report.

```js
"use strict";
// G-005/B-003 exact finite replay: native CP391 incidence, not the proof.
const assert=(ok,msg)=>{if(!ok)throw Error(msg);};
const perms=x=>x.length?x.flatMap((v,i)=>perms(x.filter((_,j)=>i!==j)).map(y=>[v,...y])):[[]];
const D=perms([0,1,2,3]), mates=[[1,0,3,2],[2,3,0,1],[3,2,1,0]];
const ds=D.filter(d=>d[0]===0), id=d=>d.join("");
const R=D.flatMap(d=>[{d,side:"x",w:1<<d[0]},...mates.flatMap(m=>["l","h"].map(side=>({d,side,w:(1<<d[0])|(1<<m[d[0]]),tag:side==="l"&&d[1]===m[d[0]]})))]);
const g=[0,2,1,3], wp=w=>g.reduce((z,j,i)=>z+(((w>>i)&1)<<j),0);
const k=r=>id(r.d)+":"+r.side+":"+r.w;
const byKey=new Map(R.map(r=>[k(r),r]));
const Cw=w=>!!(w&1)&&!(w&4), Fw=w=>!!(w&1)&&!(w&2);
for(const r of R){
 const t=byKey.get(k({d:r.d.map(i=>g[i]),side:r.side,w:wp(r.w)}));
 assert(t&&t.tag===r.tag,"authentic transported mark");
 assert(Fw(r.w)===Cw(t.w)&&Cw(r.w)===Fw(t.w),"literal masks");
}
assert(byKey.size===168,"native ids");
const qtags=ds.map(id);
const mk=mask=>{
 const seen=new Map();
 for(const r of R)if(r.d[0]===0&&mask(r.w)){
  let name=(r.side==="h"?"H:"+k(r):"A:"+r.w);
  if(!seen.has(name))seen.set(name,[]);
  seen.get(name).push(qtags.indexOf(id(r.d)));
  if(r.tag)seen.set("t:"+id(r.d),[qtags.indexOf(id(r.d))]);
 }
 return [...seen.entries()];
};
const C=mk(Cw),F=mk(Fw);
const eq=(a,b)=>a.join()===b.join();
assert(eq(C.filter(([x])=>x.startsWith("A")).map(([x])=>x).sort(),["A:1","A:3","A:9"]),"C literal words");
assert(eq(F.filter(([x])=>x.startsWith("A")).map(([x])=>x).sort(),["A:1","A:5","A:9"]),"F literal words");
assert(eq(C.filter(([x])=>x.startsWith("t")).map(([x])=>x).sort(),["t:0123","t:0132","t:0312","t:0321"]),"C tags");
assert(eq(F.filter(([x])=>x.startsWith("t")).map(([x])=>x).sort(),["t:0213","t:0231","t:0312","t:0321"]),"F tags");
assert(C.filter(([x])=>x.startsWith("H")).length===12&&F.filter(([x])=>x.startsWith("H")).length===12,"native H");
for(const M of [C,F])for(const [x,I] of M)if(x.startsWith("A"))assert(eq(I,[0,1,2,3,4,5]),"sum by source endpoint");
const mod=(n,p)=>(n%p+p)%p;
const vec=(i,N,n)=>{let a=[];for(let j=0;j<n;j++){a.push(i%N);i=Math.floor(i/N);}return a;};
const code=(a,N)=>a.reduceRight((i,x)=>i*N+x,0);
const qp=(u,N)=>[mod(u[0]+u[1],N),mod(u[2]+u[3],N),u[4],u[5]];
const combo=(M,prof,p,u)=>M.every(([x,I])=>x[0]==="H"||I.reduce((s,j)=>s+u[j],0)%p**prof[x]===0);
const pow=(p,e)=>p**e;
const active=(M,p,u,prof)=>M.filter(([x])=>x[0]!=="H").map(([x,I])=>mod(I.reduce((s,j)=>s+u[j],0),pow(p,prof[x])));
const combine=(a,b,N)=>a.map((x,j)=>mod(x+b[j],N));
function subgroup(codes,N){
 const G=new Set([0]);
 for(const x of codes)if(!G.has(x)){
  const B=[...G].map(z=>vec(z,N,4));let v=vec(x,N,4);
  while(!G.has(code(v,N))){
   for(const z of B)G.add(code(combine(z,v,N),N));
   v=combine(v,vec(x,N,4),N);
  }
 }
 return G;
}
const prof=(M,arr)=>{
 const a=Object.fromEntries(M.map(([k])=>[k,0]));
 const out=M.filter(([k])=>k[0]!=="H");
 const ks=out.map(([k])=>k).sort();assert(ks.length===7,"seven low marks");
 for(let i=0;i<ks.length;i++)a[ks[i]]=arr[i];
 return a;
};
const abs=[0,1,1,2,2,1,1];
const rand=(i,j,n)=>{let x=(i*1009+j*12889+19477)>>>0;x ^= x<<13;x^=x>>>17;x^=x<<5;return (x>>>0)%n;};
let cases=0,member=0,restr=0,carried=0;
for(const p of [2,3]){
 const N=p*p, QT=N**4;
 for(let h=0;h<40;h++){
  let dc=prof(C,h===0?abs:Array.from({length:7},(_,j)=>rand(h,j,3)));
  let df=prof(F,h===0?abs:Array.from({length:7},(_,j)=>rand(h+430,j,3)));
  if(h%2===0)for(const z of ["A:1","A:9","t:0312","t:0321"])df[z]=dc[z];
  // Enumerate all actual 6-tag integral lifts modulo p^2, not formula generators.
  const CK=new Set(),FK=new Set();
  for(let i=0;i<N**6;i++){
   const u=vec(i,N,6);
   if(combo(C,dc,p,u))CK.add(code(qp(u,N),N));
   if(combo(F,df,p,u))FK.add(code(qp(u,N),N));
  }
  const G=subgroup(new Set([...CK,...FK]),N);
  const aC=Math.max(dc["A:1"],dc["A:3"],dc["A:9"]);
  const aF=Math.max(df["A:1"],df["A:5"],df["A:9"]);
  const b="t:0312",d="t:0321";
  const z=Math.min(dc["t:0123"],dc["t:0132"],df["t:0213"],df["t:0231"],Math.max(dc[b],df[b]),Math.max(dc[d],df[d]));
  function predicts([s1,s2,u,v],dc,df){
   const b="t:0312",d="t:0321";
   const aC=Math.max(dc["A:1"],dc["A:3"],dc["A:9"]);
   const aF=Math.max(df["A:1"],df["A:5"],df["A:9"]);
   const z=Math.min(dc["t:0123"],dc["t:0132"],df["t:0213"],df["t:0231"],Math.max(dc[b],df[b]),Math.max(dc[d],df[d]));
   const A=s1+s2+u+v,T=s1+(df[b]<dc[b]?u:0)+(df[d]<dc[d]?v:0);
   return [[A,Math.min(aC,aF)],[u,Math.min(dc[b],df[b])],[v,Math.min(dc[d],df[d])],[T,Math.min(z,aF)],[A-T,Math.min(z,aC)]].every(([x,e])=>x%pow(p,e)===0);
  }
  const lower=x=>Object.fromEntries(Object.entries(x).map(([m,e])=>[m,Math.max(0,e-rand(h,Array.from(m).reduce((s,c)=>s+c.charCodeAt(0),0),3))]));
  const lc=lower(dc),lf=lower(df);
  const tagg=x=>x.split("").map(a=>g[+a]).join("");
  const keyg=x=>x.startsWith("A:")?"A:"+wp(+x.slice(2)):"t:"+tagg(x.slice(2));
  const move=x=>Object.fromEntries(Object.entries(x).filter(([k])=>!k.startsWith("H:")).map(([k,e])=>[keyg(k),e]));
  const tc=move(df),tf=move(dc);
  for(let i=0;i<QT;i++){
   const v=vec(i,N,4), ex=G.has(i);
   assert(ex===predicts(v,dc,df),"kernel exact");
   assert(!ex||predicts(v,lc,lf),"restriction inclusion");
   assert(ex===predicts([v[1],v[0],v[3],v[2]],tc,tf),"transported comparison");
   ++member;++restr;++carried;
  }
  ++cases;
 }
 // Strong cap on private endpoints of the two literal masks, not a physical shared word.
 const sc=prof(C,[1,2,1,1,1,1,1]),sf=prof(F,[1,2,1,1,1,1,1]);
 assert(eq(active(C,p,[p,0,0,0,0,0],sc),active(C,p,[0,0,0,0,0,0],sc))===false,"C private endpoint separates");
 assert(eq(active(F,p,[p,0,0,0,0,0],sf),active(F,p,[0,0,0,0,0,0],sf))===false,"F private endpoint separates");
 // Source aggregate higher but arm-three shared second tag shallower; freeze wrongly.
 for(const sign of [-1,1]){
  const dc=prof(C,[2,1,1,1,1,2,1]),df=prof(F,[2,1,1,1,1,2,1]);
  const v=[-sign*p,0,0,0,0,sign*p],gv=[0,0,-sign*p,0,sign*p,0];
  const zero=[0,0,0,0,0,0];
  assert(combo(C,dc,p,v)&&combo(F,df,p,v),"invisible before freeze");
  assert(!combo(C,dc,p,gv)&&!combo(F,df,p,gv),"broken frozen cap");
 }
}
console.log(JSON.stringify({physicalRows:R.length,profileCases:cases,exactKernelMembership:member,restrictionImplications:restr,rechartComparisons:carried,primes:[2,3]}));
```
