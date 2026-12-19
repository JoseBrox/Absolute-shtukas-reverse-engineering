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
