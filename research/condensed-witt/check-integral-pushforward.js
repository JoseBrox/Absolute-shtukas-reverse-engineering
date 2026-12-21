'use strict';
const assert=require('node:assert/strict');
let count=0;
for(const q of [-3n,-2n,2n,3n,5n,7n])for(let n=1;n<=10;n++){
  const roots=Array.from({length:n},(_,i)=>q**BigInt(i));
  const ds=roots.map((x,i)=>roots.reduce((a,y,j)=>i===j?a:a*(x-y),1n));
  const D=ds.reduce((a,b)=>a*b,1n);
  for(let j=0;j<n;j++){
    const N=roots.reduce((a,x,i)=>a+x**BigInt(j)*(D/ds[i]),0n);
    assert.equal(N,j===n-1?D:0n);
    count++;
  }
}
assert.equal(16n*702n,26n*24n*18n);
assert.equal(702n%4n,2n);
console.log(count+" integral weighted-moment checks and the exact dyadic residual passed.");
