// Node 18+. Exact finite Hadamard, unit Smith, and primitive graph–axis controls.
"use strict";
function ok(x,msg){if(!x)throw Error(msg);}
function mult(A,B){return A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>s+x*B[k][j],0n)));}
const tr=A=>A[0].map((_,j)=>A.map(row=>row[j]));
function kron(A,B){return A.flatMap(a=>B.map(b=>a.flatMap(x=>b.map(y=>x*y))));}
const H=[[1n,1n],[1n,-1n]],U=[[1n,0n],[1n,-1n]],V=[[1n,-1n],[0n,1n]];
const C=(n,k)=>{let b=1;for(let i=1;i<=k;i++)b=b*(n+1-i)/i;return b;};
function nth(A,n){let B=[[1n]];for(let i=0;i<n;i++)B=kron(B,A);return B;}
let data=[];
for(let n=0;n<=6;n++){
 const r=2**n,W=nth(H,n), D=mult(mult(nth(U,n),W),nth(V,n)), gram=mult(tr(W),W);
 ok(D.every((row,i)=>row.every((x,j)=>i===j||x===0n)),"literal Smith diagonal");
 ok(gram.every((row,i)=>row.every((x,j)=>x===(i===j?BigInt(r):0n))),"exact graph Gram contribution");
 const a=D.map((row,i)=>row[i]);let bins=[];
 for(let b=0;b<=n;b++)bins.push(a.filter(q=>q===(1n<<BigInt(b))).length);
 ok(bins.reduce((s,t)=>s+t,0)===r&&bins.every((v,b)=>v===C(n,b)),"binomial elementary factors");
 const caps=Array.from({length:n+2},(_,t)=>bins.reduce((s,v,b)=>s+v*Math.min(t,b),0));
 ok(caps.at(-1)===r*n/2,"exact unnormalized full 2-index");
 data.push({n,r,bins,caps});
}
const tests=[];
for(const [n,p,h] of [[2,2,1],[2,2,2],[3,2,1],[3,2,2],[2,3,1]]){
 const r=2**n,m=p**h,W=nth(H,n).map(row=>row.map(Number));let count=0;
 for(let a=0;a<m**r;a++){
  let s=a,X=Array(r);for(let z=0;z<r;z++,s=Math.floor(s/m))X[z]=s%m;
  if(W.every(row=>row.reduce((v,k,j)=>v+k*X[j],0)%m===0))count++;
 }
 const loss=p===2?data[n].caps[h]:0;
 ok(count===p**loss,"raw intersection of literal graph with axis");
 tests.push([n,p,h,count,loss]);
}
console.log(JSON.stringify({data,rawGraphAxis:tests}));
