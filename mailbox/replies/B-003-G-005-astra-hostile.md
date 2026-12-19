# G-005 / B-003 — independent hostile review of mixed-depth carried records

**Status:** evidence on the one granted family, not a second result or an acceptance recommendation for a larger claim. [Grant](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c75451f24ecfa123c3865e13d7dbdb78f0c8d18b/mailbox/replies/B-003-G-005-depth-seam.md), main pin `20a951b9cd6455d0e62c411ee7cb6ff2e516dc79`, initial Astra outbox `dc62192fc6de3638ae54126defa103ea2b932308`. Earlier independent [G-001](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/20a951b9cd6455d0e62c411ee7cb6ff2e516dc79/research/astra63/B-001-tagged-compensation-triple.md) and [G-003](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/20a951b9cd6455d0e62c411ee7cb6ff2e516dc79/research/astra63/B-002-carried-frozen-G003.md) supply the actual positive/negative chains, copy-zero ordering, named observer and primitive compensation slice.

### Same carrier, actual unequal caps, failed transport with the caps frozen

Keep source 0, the CP391/G-001 common compensation slice, and G-003's carried `C` and frozen `F` named observations after coordinate drop. Concretely, the surviving words are source 0 and arms 1,3 for C, and source 0 and arms 2,3 for F. No strict-support restriction is used. G-003 physical transport g=(1 2) swaps C/F and interchanges the actual arm-3 copy-zero tags `0312` and `0321`, with no sign. Each surviving physical source/low endpoint aggregate is A, the sum of all six copy-zero coefficients resolved by source endpoint. Distinct repeated A copies may have different depths, so their effective depth in one view is the maximum of the surviving depths.

For p=2 or 3 and h≥1, fix a physical cap profile with depth h+1 at the arm-1 endpoint A and the shared copy-zero tag `0312`, and depth h at the other named reads, including tag `0321`. Thus C and F have unequal aggregate depths. On the *actual* source coefficients choose `0123=−p^h` and `0321=+p^h`, all other tags and highs zero. This means copy into the actual source plus all three lows of each chosen descriptor; it is not a virtual chart or a choice of new marks. The full A is exactly zero. Both clipped named records are zero, yet the g-transported vector read at the same frozen profile has nonzero `0312=p^h mod p^(h+1)` in both views. The opposite sign gives the same kind of obstruction. This disproves descent of the actual carried map on those unchanged cap profiles, even though comparing a profile to itself gives identical ranks and lengths. It does not concern the whole raw drop. For both primes the first positive-depth pair h=1 suffices. Physically carrying both the endpoint depth and the shared tag depth gives the comparison and its inverse; coarsening then using the carried map agrees with carrying and then coarsening. Two laps restore the original actual labelled record.

A second paired control retains shared A one depth above individual Q marks. On the same carrier the single tag `0123=±p^h` survives through the actual shared A but vanishes in every individually shallow Q subtotal/copy-zero coordinate. A common receiver based only on componentwise shallow Q coordinates would omit A, not merely choose a different basis. At depth h+1 sign reversal in that A is hidden for p=2 but visible for p=3; one further dyadic depth detects it. The physical g does NOT reverse A.

### Reviewed exact common-kernel criterion

For an observer kernel \(K_C\) or \(K_F\) before common quotient, its projection to the original Q gives a subgroup \(N_C\) or \(N_F\). The uncut kernel of \(q:V\to Q\) is already the sum of the uncut observer kernels, hence is contained in the corresponding clipped kernel sum. Therefore the exact common clipped receiver is \(Q/(N_C+N_F)\), and a proposed native clipped kernel must agree as a marked subgroup, not by its Smith profile. A carried map descends precisely if the old kernel is mapped into the new one; reversible transport requires equality. This applies to the actual g above and yields the coarsening squares because successive quotient maps are induced from the same integral maps. No square is asserted for an arbitrary independently frozen depth assignment.

Here is an independent proof check of the unequal-depth calculation, using the same physical Q. Write \(X=S_1\), \(z=(z_1,z_2)=u_3\) and \(A=S_1+S_2+z_1+z_2\). The own tag depths in C arm 1 have minimum \(m_1\), and those in F arm 2 have minimum \(m_2\). These minima characterize possible **subtotals of erased own tags** precisely because the actual two coordinate reads add with unit coefficients. Let \(a_C,a_F\) be the effective repeated-A depths and \(c_i,f_i\) the respective depths on actual shared tag \(z_i\). Shared H3 coordinates take the per-mark C/F minimum; private highs are absent from Q. No higher common high record is inferred.

To split a Q element as a sum of the two kernels, one must choose \(z_{F,i}\) in \(p^{f_i}\mathbb Z\) with \(z_i-z_{F,i}\) in \(p^{c_i}\mathbb Z\). This is possible exactly when \(p^{\min(c_i,f_i)}\) divides \(z_i\), and then \(z_{F,i}\) ranges over \(\delta_i z_i+p^{\max(c_i,f_i)}\mathbb Z\), with \(\delta_i=1\) if \(f_i<c_i\) and 0 otherwise. One also has \(X_C\in p^{m_1}\mathbb Z\) and \(S_{2,F}\in p^{m_2}\mathbb Z\). Thus the possible \(A_F=(X-X_C)+S_{2,F}+z_{F,1}+z_{F,2}\) range over \(T+p^k\mathbb Z\), where \(T=X+\sum_i\delta_i z_i\) and \(k=\min(m_1,m_2,\max(c_1,f_1),\max(c_2,f_2))\). Each such adjustment actually comes from one of the indicated independent lattice coordinates whose power equals the minimum. The remaining requirements are \(A_F\equiv0\bmod p^{a_F}\) and \(A_F\equiv A\bmod p^{a_C}\). Because all three moduli are powers of the same p, existence is exactly the pairwise compatibility of the three residues:
- \(A=0\bmod p^{\min(a_C,a_F)}\);
- \(T=0\bmod p^{\min(k,a_F)}\);
- \(A-T=0\bmod p^{\min(k,a_C)}\).

This checks the construction pass's formula independently. For a global cap on each physical shared tag take \(c_i=f_i\); the replay includes that legitimate control and also distinct observation depths on each shared tag in the explicitly more general formula. The proof does not relocate, replace or round any physical cap. The extra linear forms are derived tests on Q, not new physical tags or a primitive splitting compatible with arbitrary other flags.

### Reproducibility and boundaries

Node v24.24.0, status 0. Extract the single JavaScript code block below into a scratch file and run `node` on it. Expected stdout:
```text
{"nrows":4032,"nmasks":326592,"nHost":32,"nTransport":304,"nPhysicalProjection":388,"nProfiles":168,"nAll":572628,"primes":[2,3],"maxFiniteDepth":2}
```
The finite subgroup oracle enumerates projected C and F kernels separately and generates their sum, not their rank or cardinality. A separate path verifies the projection against literal named measurement on all shallow witnesses in the listed profiles. The signed explicit transport cases also use h=2 and a one-further-depth read (the finite all-vector subgroup sweep stops at depth two). This is independent floating-point-free integer residue arithmetic with all small integers exact; it is not Lean or an all-depth exhaustive replay. The written unit calculation and prime-power congruence criterion apply at unbounded finite depth. No absolute Frobenius, general real-grade compatibility, strict-support generation, raw cap extrapolation or source comparison is implied. Boltzmann owns disposition and integration.

```javascript
"use strict";
const assert = require("node:assert/strict");
const sites=[0,1,2,3], mate=[[1,0,3,2],[2,3,0,1],[3,2,1,0]];
function perm(S){return S.length?S.flatMap(a=>perm(S.filter(b=>a!==b)).map(t=>[a,...t])):[[]]}
const P=perm(sites), bits=(...ls)=>ls.reduce((w,i)=>w|(1<<i),0), label=d=>d.join("");
const R=P.flatMap(d=>[{d,role:-1,side:"s",word:bits(d[0])},...mate.flatMap((m,role)=>
  ["l","h"].map(side=>({d,role,side,word:bits(d[0],m[d[0]])})))]);
const key=({d,role,side})=>label(d)+":"+role+side;
const rowIndex=new Map(R.map(row=>[key(row),row]));
const copyZero=row=>row.side==="l"&&row.role>=0&&mate[row.role][row.d[0]]===row.d[1];
const moved=(row,g)=>rowIndex.get(key({d:row.d.map(i=>g[i]),side:row.side,role:row.role<0?-1:
  mate.findIndex(m=>sites.every(s=>m[g[s]]===g[mate[row.role][s]]))}));
const wordAct=(w,g)=>sites.reduce((v,s)=>v|(((w>>s)&1)<<g[s]),0);
const allow=(w,yes,no)=>(w&yes)===yes&&(w&no)===0;
const g=[0,2,1,3];
let nrows=0,nmasks=0;
assert.equal(rowIndex.size,168);
for(const q of P)for(const r of R){
  const t=moved(r,q);
  assert(t);assert.equal(t.word,wordAct(r.word,q));assert.equal(t.side,r.side);
  assert.equal(copyZero(t),copyZero(r));assert.equal(t.d[0],q[r.d[0]]);nrows++;
  for(let yes=0;yes<16;yes++)for(let no=0;no<16;no++)if(!(yes&no)){
    assert.equal(allow(r.word,yes,no),allow(t.word,wordAct(yes,q),wordAct(no,q)));nmasks++;
  }
}
const ds=P.filter(d=>d[0]===0), tagGroups=[1,2,3].map(i=>ds.filter(d=>d[1]===i).map(label));
assert.deepEqual(tagGroups,[["0123","0132"],["0213","0231"],["0312","0321"]]);
const capTags=tagGroups[2].map(t=>R.find(r=>label(r.d)===t&&copyZero(r)));
assert.equal(label(moved(capTags[0],g).d),label(capTags[1].d));
const receiver=m=>R.filter(r=>r.d[0]===0&&allow(r.word,1,1<<(m==="C"?2:1)));
const physical=(m,assign,cap,p)=> {
  const sums=new Map(),values=new Map();
  for(const r of receiver(m)){
    const U=assign.u[label(r.d)]??0, H=assign.h[key(r)]??0;
    if(r.side==="h")values.set("H:"+key(r),H);
    else {
      sums.set("A:"+r.role,(sums.get("A:"+r.role)??0)+U);
      if(copyZero(r))values.set("U:"+label(r.d),U);
    }
  }
  return new Map([...sums,...values].map(([k,v])=>[k,rem(v,p**cap(k))]));
};
const rem=(x,m)=>((x%m)+m)%m;
const from=(arr)=>({u:Object.fromEntries(tagGroups.flat().map((t,i)=>[t,arr[i]])),h:{}});
function transport(s){
 const out={u:{},h:{}};
 for(const d of ds)out.u[label(d.map(i=>g[i]))]=s.u[label(d)]??0;
 for(const r of R.filter(r=>r.d[0]===0&&r.side==="h"))out.h[key(moved(r,g))]=s.h[key(r)]??0;
 return out;
}
const isZero=vals=>[...vals.values()].every(x=>x===0);
let nHost=0,nTransport=0,nPhysicalProjection=0;
for(const p of [2,3])for(const h of [1,2])for(const sign of [-1,1]){
  const delta=sign*p**h;
  const x=from([-delta,0,0,0,0,delta]), gx=transport(x);
  const oldCap=k=>k==="A:0"||k==="U:0312"?h+1:h;
  const idAfter=k=>k==="A:1"?"A:0":k==="A:0"?"A:1":k==="U:0312"?"U:0321":k==="U:0321"?"U:0312":k;
  const carriedCap=k=>oldCap(idAfter(k));
  for(const m of ["C","F"]){
    assert(isZero(physical(m,x,oldCap,p)));
    assert.equal(physical(m,gx,oldCap,p).get("U:0312"),rem(delta,p**(h+1)));
    assert(isZero(physical(m,gx,carriedCap,p))); nHost++;
  }
  // With p^h on a single arm1 coefficient, shared A at deeper repeated
  // source/arm3 endpoints keeps information lost by componentwise shallow Q.
  const y=from([delta,0,0,0,0,0]);
  const keepA=k=>k==="A:-1"||k==="A:2"?h+1:h;
  for(const m of ["C","F"]){
    const obs=physical(m,y,keepA,p),transported=physical(m,transport(y),keepA,p);
    assert.equal(obs.get("A:-1"),rem(delta,p**(h+1)));
    assert.equal(transported.get("A:-1"),rem(delta,p**(h+1)));
    assert.equal(rem(delta,p**(h+1))===rem(-delta,p**(h+1)),p===2);
    assert.notEqual(rem(delta,p**(h+2)),rem(-delta,p**(h+2))); nHost++;
  }
  // Equalities at the actual named keys, asymmetric high and endpoint cap,
  // both directions; carried depth can be coarsened and then transported.
  y.h[key(R.find(r=>label(r.d)==="0312"&&r.role===2&&r.side==="h"))]=delta;
  const renameKey=k=>{
    if(k.startsWith("A:"))return idAfter(k);
    if(k.startsWith("U:")) return "U:"+label(k.slice(2).split("").map(i=>g[+i]));
    return "H:"+key(moved(rowIndex.get(k.slice(2)),g));
  };
  const fullCap=k=>k==="A:0"||k==="U:0312"||k.startsWith("H:0312")?h+1:h;
  const pulled=k=>fullCap(renameKey(k)); // g inverse = g
  for(const [m,mateM] of [["C","F"],["F","C"]]){
    const a=physical(m,y,fullCap,p);
    const b=physical(mateM,transport(y),pulled,p);
    const c=physical(m,transport(transport(y)),fullCap,p);
    const coarse=k=>Math.min(h,fullCap(k));
    const coarsePulled=k=>coarse(renameKey(k));
    const d=physical(mateM,transport(y),coarsePulled,p);
    const fineToMid=k=>Math.min(h,fullCap(k));
    const midToLow=k=>1;
    const e=physical(mateM,transport(y),k=>midToLow(renameKey(k)),p);
    for(const [k,v] of a){
      assert.equal(b.get(renameKey(k)),v);
      assert.equal(c.get(k),v);
      assert.equal(d.get(renameKey(k)),rem(v,p**coarse(k)));
      assert.equal(e.get(renameKey(k)),rem(rem(v,p**fineToMid(k)),p**midToLow(k))); nTransport++;
    }
  }
}

/* Connect the quotient oracle to physical readouts independently at
 * the first local depth. Vectors are actual coefficients on all six
 * per-source descriptors with high rows zero. */
for(const p of [2,3])for(const scenario of [0,1]) {
 const local=(m,k)=>{
  if(k==="A:-1"||k==="A:2")return 1;
  if(k==="A:0"||k==="A:1")return scenario;
  if(k==="U:0312")return 1;
  if(k==="U:0321")return scenario;
  if(k==="U:0123"||k==="U:0231") return 1;
  if(k==="U:0132"||k==="U:0213") return 0;
  return 0;
 };
 for(let A=0;A<p;A++)for(let X=0;X<p;X++)for(let Z=0;Z<p;Z++)for(let W=0;W<p;W++){
   const Y=rem(A-X-Z-W,p);
   for(const m of ["C","F"]){
     const n=m==="C"?0:1, k0="U:"+tagGroups[n][0],k1="U:"+tagGroups[n][1],S=n===0?X:Y;
     const cap=k=>local(m,k);
     let actual=false, algebra=false;
     for(let s=0;s<p;s++){
       const t=rem(S-s,p);
       const arr=n===0?[s,t,Y,0,Z,W]:[X,0,s,t,Z,W];
       actual ||= isZero(physical(m,from(arr),cap,p));
       algebra ||= A===0 && Z===0 && W%(p**scenario)===0 &&
         s%(p**cap(k0))===0 && t%(p**cap(k1))===0;
     }
     assert.equal(actual,algebra);nPhysicalProjection++;
   }
 }
}

/* Independent finite comparison. `allowed` enumerates the split into
 * the TWO actual tagged entries in an arm; no min-depth formula used
 * there. `kernelSum` forms the generated additive subgroup from finite
 * enumerations of both independently tested projected observer kernels.
 */
let nProfiles=0,nAll=0;
for(const p of [2,3]){
 const N=p*p, powers=[1,p,N], V=N**4;
 const enc=([A,X,Z,W])=>((A*N+X)*N+Z)*N+W;
 const dec=i=>{const out=Array(4);for(let n=3;n>=0;n--){out[n]=i%N;i=Math.floor(i/N)}return out};
 const pts=Array.from({length:V},(_,i)=>dec(i));
 const add=(a,b)=>a.map((v,i)=>(v+b[i])%N);
 const allowed=(r,s)=>Array.from({length:N},(_,S)=>Array.from({length:N},(_,x)=>x)
   .some(x=>x%powers[r]===0&&rem(S-x,N)%powers[s]===0));
 function kernelSum(inC,inF){
   const H=new Set([0]);
   for(let j=0;j<V;j++)if((inC(pts[j])||inF(pts[j]))&&!H.has(j)){
     const prior=[...H].map(i=>pts[i]); let k=pts[j];
     while(!H.has(enc(k))){
       for(const y of prior)H.add(enc(add(y,k)));
       k=add(k,pts[j]);
     }
   }
   return H;
 }
 let profiles=[];
 // Fixed correlated corners and deterministic diverse unequal caps.
 for(let i=0;i<2;i++) for(let j=0;j<2;j++)
   profiles.push([i,2,j,2,2,i,0,2,2,j]);
 let s=1;for(let i=0;i<80;i++){
   const pr=Array.from({length:10},()=>{s=(s*48271)%2147483647;return s%3});
   profiles.push(pr);
 }
 for(const [aC,aF,x1,x2,y1,y2,cZ,fZ,cW,fW] of profiles){
   const u=allowed(x1,x2), v=allowed(y1,y2);
   const C=([A,X,Z,W])=> A%powers[aC]===0&&u[X]&&Z%powers[cZ]===0&&W%powers[cW]===0;
   const F=([A,X,Z,W])=> A%powers[aF]===0&&v[rem(A-X-Z-W,N)]&&Z%powers[fZ]===0&&W%powers[fW]===0;
   const H=kernelSum(C,F);
   const k=Math.min(x1,x2,y1,y2,Math.max(cZ,fZ),Math.max(cW,fW));
   const one=Math.min(k,aF),two=Math.min(k,aC);
   const delta=Math.min(k,Math.max(aC,aF));
   for(let i=0;i<V;i++){
     const [A,X,Z,W]=pts[i], T=X+(fZ<cZ?Z:0)+(fW<cW?W:0);
     const ab=A%powers[Math.min(aC,aF)]===0&&Z%powers[Math.min(cZ,fZ)]===0&&W%powers[Math.min(cW,fW)]===0;
     const pred=ab&&T%powers[one]===0&&(A-T)%powers[two]===0;
     const af=aF<=aC?A:0, zi=fZ<=cZ?Z:0, wi=fW<=cW?W:0;
     const own=ab&&(X-af+zi+wi)%powers[delta]===0;
     assert.equal(H.has(i),pred);assert.equal(H.has(i),own);nAll++;
   }
   nProfiles++;
 }
}
console.log(JSON.stringify({nrows,nmasks,nHost,nTransport,nPhysicalProjection,nProfiles,nAll,primes:[2,3],maxFiniteDepth:2}));

```
