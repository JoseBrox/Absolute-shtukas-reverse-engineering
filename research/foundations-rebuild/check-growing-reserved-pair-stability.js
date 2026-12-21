#!/usr/bin/env node
"use strict";
// Independent exact finite sign-word and binomial replay.
function row(n) {
  const b = [1n];
  for (let j = 0; j < n; ++j) b.push(b[j] * BigInt(n-j) / BigInt(j+1));
  return b;
}
function mismatch(n,k) {
  const a=row(k), b=row(n-k);
  let count=0n;
  for(let i=0;i<a.length;i++){
    const u=2*i-k;
    for(let j=0;j<b.length;j++){
      const c=2*j-(n-k);
      if(c>=-Math.abs(u)&&c<Math.abs(u)) count+=a[i]*b[j];
    }
  }
  return count;
}
let exact=0;
for(let n=1;n<=13;n++)for(let k=0;k<=n;k++){
  let v=0n;
  for(let w=0;w<1<<n;w++){
    let a=0,b=0;
    for(let i=0;i<n;i++){const s=((w>>i)&1)*2-1; a+=s; b+=i<k?-s:s;}
    if((a>=0)!==(b>=0))v++;
  }
  if(v!==mismatch(n,k))throw Error("wrong conditional disagreement");
  exact++;
}
// These are completed-walk controls: use n fair signs if the finite word
// runs short. The proof, not this completion, controls finite short walks.
const controls=[];
for(const [n,r] of [[32,4],[32,16],[64,16],[64,32],[96,32],[96,48],
                   [128,32],[128,64],[256,64],[256,128]]) {
 const b=row(r);
 let c=0n;
 for(let k=0;k<=r;k++) c+=mismatch(n,k)*b[k]*4096n**BigInt(k)*215865n**BigInt(r-k);
 const d=2n**BigInt(n)*219961n**BigInt(r);
 if(c<=0n||c>=d)throw Error("invalid exact count");
 controls.push([n,r,String(c*1000000000n/d)]);
}
console.log(JSON.stringify({exact,controls}));
