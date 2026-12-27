"use strict";
// Native CP396/397 chart at the one ACTUAL fixed common grade.
// Each raw coordinate is keyed by its ordered descriptor and original word.
const permutations=a=>a.length===0?[[]]:a.flatMap((x,i)=>permutations(a.slice(0,i).concat(a.slice(i+1))).map(z=>[x,...z]));
const V=[0,1,2,3],T=permutations(V), fail=(b,n)=>{if(!b)throw Error(n);};
const word=(s,i)=>(1<<s)|(i<0?0:1<<i);
const mod=(a,p)=>(a%p+p)%p;
const vecs=(n,q)=>Array.from({length:q**n},(_,z)=>Array.from({length:n},(_,i)=>Math.floor(z/q**i)%q));
const key=(x,q)=>x.map(v=>mod(v,q)).join(",");
const plus=(x,y)=>x.map((a,i)=>a+y[i]), minus=(x,y)=>x.map((a,i)=>a-y[i]);
const image=(cols,z,n)=>cols.reduce((a,g,j)=>a.map((v,i)=>v+z[j]*g[i]),Array(n).fill(0));
function chart(n,head){
  const words=Array.from({length:n},(_,i)=>word(i,(i+1)%n)), axisId=(d,i=-1,j=-1)=>[d.join(""),i,j].join(":");
  const axes=new Map(),G=[],A=Array(n);
  for(const d of T){
    const s=d[0], e=axisId(d), g=[];axes.set(e,word(s,-1));g.push(e);
    for(const i of V)if(i!==s)for(const j of [0,1]){
      const x=axisId(d,i,j);axes.set(x,word(s,i));
      if(s<n && (i===(s+1)%n || (i===(s+n-1)%n && j<head[(s+n-1)%n])))g.push(x);
    }
    if(s<n)G.push({site:s,axes:g});
  }
  fail(axes.size===168,"not original 168 axes");
  const norms=Array(n),rows=[];
  for(const {site,axes:g} of G){
    const c=Array(n).fill(0);
    for(const k of g){const i=words.indexOf(axes.get(k));if(i>=0)c[i]++;}
    rows.push(c);
    if(A[site])fail(key(c,17)===key(A[site],17)&&norms[site][0]===g.length,"true ordered tags agree only after raw read");
    A[site]=c; norms[site]=[g.length,c.reduce((z,a)=>z+a,0)];
  }
  return {A,rows,norms};
}
function verify(label,n,p,head,preRegistered){
  const {A,norms,rows}=chart(n,head), summary=[];
  for(let mask=0;mask<1<<n;mask++){
    const I=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1),k=I.length,q=p*p;
    const project=v=>I.map(i=>v[i]), cols=A.map(project), raw=rows.map(project);
    // Keep an actual image made by the individual raw tagged generators.
    let S=new Map([[key(Array(k).fill(0),q),Array(k).fill(0)]]);
    for(const c of raw){
      const U=new Map();
      for(const z of S.values())for(let j=0;j<q;j++){
        const w=z.map((a,i)=>mod(a+j*c[i],q));U.set(key(w,q),w);
      }
      S=U;
    }
    const source=vecs(n,p), I1=new Map(), beta=[];
    for(const x of source){
      const y=image(cols,x,k),u=key(y,p);
      if(!I1.has(u))I1.set(u,[]);I1.get(u).push(x);
      if(y.every(v=>v%p===0))beta.push(y.map(v=>v/p));
    }
    const capFloor=new Set();
    for(const u of I1.keys()){
      const a=k?u.split(",").map(Number):[];
      for(const b of beta)capFloor.add(key(plus(a,b),p));
    }
    let passed=0, first=0, allLiftChecks=0;
    for(const y of vecs(k,q)){
      const F=I1.get(key(y,p));let ok=false;
      if(F){
        first++;const reads=F.map(x=>capFloor.has(key(minus(y,image(cols,x,k)).map(v=>v/p),p)));
        fail(reads.every(r=>r===reads[0]),"choice of first-cap solution");
        allLiftChecks+=F.length;ok=reads[0];
      }
      fail(ok===S.has(key(y,q)),"Bockstein/cap quotient disagrees with literal raw image");
      if(mask===(1<<n)-1) fail(ok===preRegistered(y),"frozen named read failed");
      passed+=+ok;
    }
    if(mask===(1<<n)-1||label==="dyadic square"&&mask===11){
      summary.push({mask,first,passed,allLiftChecks,rawGenerators:raw.length,norms});
    }
    if(label==="dyadic square"&&mask===11)fail(passed===first,"drop row 23, loses depth-two obstruction");
  }
  return summary;
}
const old=n=>{const r=4*n[0]-2*n[1]+n[2];return n.reduce((a,b)=>a+b)%3===0&&r%9===0;};
const frozen=y=>y[3]%2===0&&(y[3]-2*y[2])%4===0;
const triangle=verify("triangle",3,3,[1,1,1],old), square=verify("dyadic square",4,2,[1,1,1,0],frozen);
fail(frozen([0,0,1,2])&&!frozen([0,0,1,0]),"explicit square contrast");
console.log(JSON.stringify({triangle,square}));
