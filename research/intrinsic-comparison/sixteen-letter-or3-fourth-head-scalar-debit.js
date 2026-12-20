"use strict";
// Physical tensors and normal labels from sixteen-letter-marked-inventory-obstruction.js,
// pinned blob 50df81b987695bf59353e36b3f51fe294b27a57c. Different elimination checks the residual ranks.
const ap=(F,l)=>F.reduce((s,x,i)=>s^(l&(1<<i)?x:0),0), par=x=>{let b=0;for(;x;x&=x-1)b^=1;return b;};
const r=n=>Array.from({length:n},(_,i)=>i), L=r(16).slice(1), H=L.slice(0,7);
const id=n=>r(n).map(i=>r(n).map(j=>BigInt(i===j))), e=id(8);
const kron=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const base=l=>{
 if(l<8)return [e,e,r(8).map(y=>par(l&y))];
 const x=l&7, q=r(8).map(y=>y?BigInt(-par(x&y)):1n);
 return [[q,...e.slice(1)],[e[0],...H.map(y=>e[y].map((x0,j)=>j?x0:BigInt(par(x&y))))],[1,0,0,0,0,0,0,0]];
};
const r8=r(8);
function tensor(l,s){
 const [A,B,a]=base(l);
 return r8.flatMap(i=>r8.flatMap(j=>(s?!a[i]&&!a[j]:a[i]||a[j])?[kron((s?B:A)[i],(s?B:A)[j])]:[]));
}
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function rank(A,n){
 const p=Array(n).fill(null);let n0=0;
 for(const v of A){
  const u=[...v];
  for(let j=0;j<n;j++)if(u[j]){
   if(!p[j]){p[j]=u;n0++;break;}
   const a=p[j],c=gcd(a[j],u[j]),m=a[j]/c,b=u[j]/c;
   let d=0n;for(let k=j;k<n;k++){u[k]=m*u[k]-b*a[k];d=gcd(d,u[k]);}
   if(d>1n)for(let k=j+1;k<n;k++)u[k]/=d;
  }
 }
 return n0;
}
const ts=[0,1].map(s=>new Map(L.map(l=>[l,tensor(l,s)])));
function normal(m){
 let a=1;while(!(a&m))a*=2;
 let b=1;
 return [1,2,4,8].map(x=>{const t=x&m?8:0;if(a===x)return t;const u=b;b*=2;return u^t;});
}

const Q=[[3],[2],[3,4],[2,4],[2,3]];
function modRank(rows,p){
 const A=rows.map(a=>a.map(v=>((Number(v)%p)+p)%p)); let k=0;
 for(let j=0;j<64&&k<A.length;j++){
  const i=A.findIndex((a,t)=>t>=k&&a[j]);if(i<0)continue;
  [A[k],A[i]]=[A[i],A[k]];
  let u=1;while((u*A[k][j])%p!==1)u++;
  for(let l=k+1;l<A.length;l++){const c=(u*A[l][j])%p;
   if(c)for(let t=j;t<64;t++)A[l][t]=(A[l][t]+p*p-c*A[k][t])%p;
  }k++;
 }return k;
}
let exact=0,residue=0;
const rows=L.map(m=>{
 const F=normal(m);
 const signs=[0,1].map(s=>Q.map(q=>{
  const A=q.flatMap(l=>ts[s^1].get(ap(F,l)));
  const d=rank(A,64);exact++;
  for(const p of [2,3,5,7]){if(modRank(A,p)!==d)throw Error('residue rank');residue++}
  return 64-d;
 }));
 return {normal:m,frame:F,signs,defect:signs.reduce((a,x)=>a+x[2]-x[3],0)};
});
if(rows.map(x=>x.defect).join()!=='-23,0,23,0,21,0,-21,0,-23,0,23,0,21,0,-21')throw Error('defects');
if(rows[2].signs.flat().join()!=='48,15,36,8,8,16,49,4,9,9')throw Error('OR3 marks');
if(rows[11].signs.flat().join()!=='48,48,8,8,36,16,16,9,9,4')throw Error('OR12 marks');
console.log(JSON.stringify({exact,residue,rows}));
