"use strict";
const A=(x,s)=>{if(!x)throw Error(s)};
function vp(a,p){if(!a)return Infinity;let e=0;a=a<0n?-a:a;while(a%p===0n){a/=p;e++;}return e;}
function fact(n){let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a;}
function partitions(n,max=n){if(!n)return [[]];let r=[];for(let i=Math.min(n,max);i>=1;i--)for(const t of partitions(n-i,i))r.push([i,...t]);return r;}
const key=x=>x.join(",");
const unpack=k=>k===""?[]:k.split(",").map(Number);
const parts=(a,b)=>[...a,...b].sort((x,y)=>y-x);
function put(t,k,v){if(!v)return;const w=(t.get(k)||0n)+v;if(w)t.set(k,w);else t.delete(k);}
const one=new Map([["",1n]]);
function plus(F,G){const t=new Map(F);for(const[k,v]of G)put(t,k,v);return t;}
function prod(F,G){const t=new Map();for(const[k,a]of F)for(const[l,b]of G)put(t,key(parts(unpack(k),unpack(l))),a*b);return t;}
function forward(p,n){let g=Array.from({length:n+1},(_,i)=>i?new Map():one);for(let r=1;r<=p;r++){
 const f=Array.from({length:n+1},()=>new Map());
 for(let d=0;d<=n;d++)for(let j=0;j<=d;j++)f[d]=plus(f[d],prod(g[d-j],j?new Map([[String(j),1n]]):one));
 g=f;
}return g;}
function mod(a,p){return (a%p+p)%p;}
function eRow(mu,p){const m=new Map();for(const j of mu)m.set(j,(m.get(j)||0)+1);return mu.length+[...m.values()].reduce((s,k)=>s+vp(fact(k),p),0);}
let matrixChecks=0, rowChecks=0, residueChecks=0, compChecks=0, cases=[];
for(const pp of [2,3,5,7]){
 const p=BigInt(pp);
 for(let n=1;n<=8;n++){
  const ps=partitions(n).sort((a,b)=>a.length-b.length),N=ps.length, nCol=ps.findIndex(x=>key(x)===String(n)), mm=ps.findIndex(x=>x.length===n);
  const F=forward(pp,n),B=ps.map(()=>[]),E=n+vp(fact(n),p),scale=p**BigInt(E);
  ps.forEach((lam,j)=>{const a=lam.reduce((s,i)=>prod(F[i],s),one);ps.forEach((mu,i)=>B[i][j]=a.get(key(mu))||0n)});
  const Q=ps.map(()=>Array(N));
  for(let i=0;i<N;i++)for(let j=0;j<N;j++){
   A(B[i][i]===p**BigInt(ps[i].length)&&B[i].slice(i+1).every(x=>x===0n),"actual weight-triangular forward");
   let b=i===j?scale:0n;for(let k=0;k<i;k++)b-=B[i][k]*Q[k][j];
   A(b%B[i][i]===0n,"entrywise arithmetic integrality");
   Q[i][j]=b/B[i][i];matrixChecks++;
  }
  const u=fact(n)/p**BigInt(vp(fact(n),p));
  const top=Q[mm][nCol];A(vp(top,p)===0,"named h_n top unit");
  for(let i=0;i<N;i++){
   const e=eRow(ps[i],p);
   A(Q[i].every(x=>vp(x,p)>=E-e)&&vp(Q[i][nCol],p)===E-e,"exact row denominator and named column attainment");
   rowChecks++;
   for(let j=0;j<N;j++){
    const m=fact(n)/ps[j].reduce((r,i)=>r*fact(i),1n);
    A(i===mm?mod(u*Q[i][j]-m,p)===0n:mod(Q[i][j],p)===0n,"rank-one residue and carry-free rule");
    residueChecks++;
   }
  }
  if(n>=2){
   const b=n-1+vp(fact(n-2),p),s=p**BigInt(E-b);
   for(let j=0;j<N;j++)for(let i=0;i<N;i++){
    A((top*Q[i][j]-Q[mm][j]*Q[i][nCol])%s===0n,"original complementary target exponent");compChecks++;
   }
  }
  if([2,4,8].includes(n))cases.push({p:pp,n,E,maxLeadingRow:ps[mm]});
 }
}
function mulZeta(F,j,d,p){
 const T=new Map(); // multiply by h_j times q^d in Z[q]/(q^p−1)
 for(const[k,v]of F){
  const k1=key(parts(unpack(k),j?[j]:[]));
  const u=T.get(k1)||Array(p).fill(0n);
  for(let r=0;r<p;r++)u[(r+d)%p]+=v[r];
  T.set(k1,u);
 }
 return T;
}
function addZeta(F,G,p){for(const [k,v]of G){const u=F.get(k)||Array(p).fill(0n);for(let i=0;i<p;i++)u[i]+=v[i];F.set(k,u);}}
let rootRows=0,rootCoeffs=0;
for(const [p,n]of [[2,6],[3,4],[5,3],[7,2]]){
 const D=p*n, v=Array(p).fill(0n);v[0]=1n;
 let f=Array.from({length:D+1},(_,i)=>i?new Map():new Map([["",v]]));
 for(let a=0;a<p;a++){
  const g=Array.from({length:D+1},()=>new Map());
  for(let i=0;i<=D;i++)for(let j=0;j<=i;j++)addZeta(g[i],mulZeta(f[i-j],j,a*j,p),p);
  f=g;
 }
 const F=forward(p,n);
 for(let d=1;d<=D;d++){
  const t=new Map(), primitive=new Map();
  for(const [k,w]of f[d]){
   const c=w.map(a=>a-w[p-1]); // specialize q to ζ_p by quotient Φ_p
   A(c.slice(1).every(a=>a===0n),"no invented cyclotomic coefficients");
   if(c[0]){
    A(d%p===0,"all nonmultiples vanish over the actual cyclotomic quotient");
    put(primitive,k,c[0]);
    const q=unpack(k);if(q.every(i=>i%p===0))put(t,key(q.map(i=>i/p)),c[0]);
   }
   rootCoeffs++;
  }
  if(d%p===0){
   const j=d/p, l=key(Array.from({length:p},()=>j));
   A([...new Set([...t.keys(),...F[j].keys()])].every(k=>(t.get(k)||0n)===(F[j].get(k)||0n)),"literal V_p* on full specialized coefficient");
   A(mod(primitive.get(l)||0n,BigInt(p))===1n&&[...primitive].every(([k,x])=>k===l||mod(x,BigInt(p))===0n),"actual Frobenius primitive image at residue π");
  }
  rootRows++;
 }
}
console.log(JSON.stringify({matrixChecks,rowChecks,residueChecks,compChecks,rootRows,rootCoeffs,cases:cases.map(({p,n,E})=>({p,n,E}))}));
