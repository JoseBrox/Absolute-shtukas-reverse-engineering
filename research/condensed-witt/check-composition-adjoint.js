'use strict';
const assert=require('node:assert/strict');
let split=0;
for(let q=2n;q<=16n;q++){
  const all=[1n,q,q*q,q*q*q], X=[1n,q], Y=[1n,q*q];
  const der=(l,z)=>l.reduce((r,x)=>x===z?r:r*(z-x),1n);
  for(const x of X)for(const y of Y){
    const e=x*y*(x*y-(1n+q-x)*(1n+q*q-y));
    assert.equal(e*der(X,x)*der(Y,y),der(all,x*y));
    split++;
  }
}
let collision=0;
const fact=n=>Array.from({length:n},(_,i)=>BigInt(i+1)).reduce((x,y)=>x*y,1n);
for(let m=2;m<=6;m++)for(let n=2;n<=6;n++){
  let C=Array.from({length:m*n},(_,i)=>i===0?1n:0n);
  for(let s=0;s<m*n;s++){
    let a=s-n+1,b=s-m+1,c=m+n-2-s;
    const target=Math.min(a,b,c)<0?0n:fact(s)/(fact(a)*fact(b)*fact(c));
    assert.equal(C.at(-1),target);
    const D=C.map(()=>0n);
    for(let i=0;i<m;i++)for(let j=0;j<n;j++)
      for(const [a,b] of [[1,0],[0,1],[1,1]])
        if(i+a<m&&j+b<n)D[(i+a)*n+j+b]+=C[i*n+j];
    C=D;collision++;
  }
}
console.log(split+" split slots and "+collision+" collision coefficients checked.");
