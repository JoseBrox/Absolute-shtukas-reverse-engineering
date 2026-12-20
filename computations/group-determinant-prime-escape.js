// Node 18+. Exact finite controls for the sparse-word cyclic regular counterexample.
"use strict";
function ok(x,msg){if(!x)throw Error(msg);}
function smithUnits(q) {
 const A=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>(i===j?2n:0n)-((i+1)%q===j?1n:0n)));
 for(let h=0;h<q-1;h++){
  let a=-1,b=-1;
  for(let i=h;i<q&&a<0;i++)for(let j=h;j<q;j++)if(A[i][j]===1n||A[i][j]===-1n){a=i;b=j;break;}
  ok(a>=0,"available unit pivot");[A[a],A[h]]=[A[h],A[a]];
  for(const row of A)[row[b],row[h]]=[row[h],row[b]];
  if(A[h][h]===-1n)for(let j=h;j<q;j++)A[h][j]=-A[h][j];
  for(let i=h+1;i<q;i++){
   const k=A[i][h];for(let j=h;j<q;j++)A[i][j]-=k*A[h][j];
  }
  for(let j=h+1;j<q;j++){
   const k=A[h][j];for(let i=h;i<q;i++)A[i][j]-=k*A[i][h];
  }
 }
 const D=A.map((row,i)=>row[i]<0n?-row[i]:row[i]);
 ok(A.every((r,i)=>r.every((v,j)=>i===j||v===0n)),"diagonal by unimodular operations");
 return D;
}
function factors(z){
 const p=[];let d=2n;
 for(;d*d<=z;d++)if(z%d===0n){p.push(d);while(z%d===0n)z/=d;}
 if(z>1n)p.push(z);return p;
}
function modpow(a,n,p){let r=1n;for(;n;n>>=1n,a=a*a%p)if(n&1n)r=r*a%p;return r;}
let data=[];
for(const q of [3,5,7,11,13,17,19,23,29,31]){
 const D=smithUnits(q), n=(1n<<BigInt(q))-1n;
 ok(D.slice(0,-1).every(d=>d===1n)&&D[q-1]===n,"full cyclic Smith");
 const p=factors(n);
 ok(p.every(z=>z>BigInt(q)&&z%BigInt(q)===1n&&modpow(2n,BigInt(q),z)===1n),"exact order and moving-prime floor");
 data.push([q,String(n),p.map(String)]);
}
const ham=(x,y,n)=>{let r=0;for(let i=0;i<n;i++,x=Math.floor(x/16),y=Math.floor(y/16))r+=x%16!==y%16;return r;};
const hs=[];
for(const [n,q]of [[1,3],[2,5],[4,11]]){
 let forward=0,back=0;
 for(let x=0;x<16**n;x++){
  const y=x<q?(x+1)%q:x, z=x<q?(x-1+q)%q:x;
  forward+=ham(x,y,n);back+=ham(x,z,n);
 }
 ok(forward<=n*q&&back<=n*q,"same forward/inverse word support Hamming bound");
 hs.push([n,q,forward,back,n*16**n]);
}
console.log(JSON.stringify({data,wordControls:hs}));
