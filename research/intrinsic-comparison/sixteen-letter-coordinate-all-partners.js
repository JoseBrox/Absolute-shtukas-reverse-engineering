const masks=Array.from({length:15},(_,j)=>j+1),heads=[1,2,4,8];
const pairs=masks.flatMap((x,i)=>masks.slice(i+1).map(y=>[x,y]));
const triangles=[...new Set(pairs.map(([x,y])=>[x,y,x^y].sort((a,b)=>a-b).join(",")))].map(s=>s.split(",").map(Number));
const join=x=>x.join(","), add=(M,k,v)=>M.set(k,(M.get(k)??0)+v);
const eq=(a,b)=>[...new Set([...a.keys(),...b.keys()])].every(k=>(a.get(k)??0)===(b.get(k)??0));
function apply(q,v){const w=new Map();for(const [k,a] of v)for(const [j,b] of q[k])add(w,j,a*b);return w;}
function dual(q){const d=q.map((_,j)=>new Map([[j,1]]));q.forEach((v,j)=>{for(const [i,a] of v)add(d[i],j,-a);});return d;}
function det(A){
 let sign=1n,old=1n;
 for(let i=0;i<A.length;i++){
  let j=i;while(j<A.length&&!A[j][i])j++;if(j===A.length)return 0n;
  if(j!==i){[A[j],A[i]]=[A[i],A[j]];sign=-sign;}
  const p=A[i][i];
  for(let j=i+1;j<A.length;j++)for(let k=i+1;k<A.length;k++){
   const num=p*A[j][k]-A[j][i]*A[i][k];if(num%old)throw Error("inexact elimination");A[j][k]=num/old;
  }
  old=p;
 }
 return sign*old;
}
function audit(B,kind){
 const idx=new Map(B.map((t,i)=>[join(t),i])),n=B.length;
 const Q=heads.map(i=>B.map(T=>{
  const out=new Map();
  if(kind==="pair"){
   const [u,v]=T;
   const wedge=(a,b)=>{if(a===b)return;add(out,idx.get(join(a<b?[a,b]:[b,a])),a<b?1:-1);};
   if(u&i)wedge(i,v);if(v&i)wedge(u,i);
  }else if(T.some(l=>l&i)){
   const k=T.find(l=>!(l&i));if(!k)throw Error("no carried line");out.set(idx.get(join([i,k,i^k].sort((a,b)=>a-b))),1);
  }
  return out;
 }));
 const results=[];let carries=0;
 for(const d of [false,true]){
  const F=d?Q.map(dual):Q,A=ell=>B.flatMap((T,j)=>T.includes(ell)!==d?[j]:[]);
  for(let v=0;v<heads.length;v++){
   const i=heads[v],q=F[v],X=new Set(A(i));
   for(let j=0;j<n;j++){
    if(!eq(apply(q,q[j]),q[j]))throw Error("idempotence");
    if(X.has(j)&&!eq(q[j],new Map([[j,1]])))throw Error("not identity on head");
    for(const [k,a] of q[j])if(a&&!X.has(k))throw Error("image containment");
    for(let w=v+1;w<heads.length;w++)if(!eq(apply(q,F[w][j]),apply(F[w],q[j])))throw Error("commutator");
   }
   for(const l of masks.filter(x=>!(x&i))){
    const U=new Set(A(l));for(const j of U)for(const [k,a] of q[j]){if(a&&!U.has(k))throw Error("carry");carries++;}
   }
   for(const l of masks.filter(x=>(x&i)&&x!==i)){
    const P=A(l);if(P.length!==X.size)throw Error("rank mismatch");
    const s=det([...X].map(k=>P.map(j=>BigInt(q[j].get(k)??0))));
    if(s!==1n&&s!==-1n)throw Error("not a partner unit");results.push([d,i,l,P.length,String(s)]);
   }
  }
 }
 if(results.length!==56)throw Error("incorrect comparison census");
 return {kind,rank:n,carries,partnerTests:results.length,dimensions:[...new Set(results.map(r=>r[3]))]};
}
console.log(JSON.stringify([audit(pairs,"pair"),audit(triangles,"triangle")],null,2));
