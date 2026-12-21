'use strict';
const assert=require('node:assert/strict');
let cases=0;
for(const q of [-4n,-3n,2n,3n,4n,6n,8n])for(let n=2;n<=9;n++){
  const d=q-1n, z=Array.from({length:n},(_,i)=>q**BigInt(i)), x=z.at(-1);
  const roots=z.slice(0,-1), factors=roots.map(a=>x-a);
  const E=factors.reduce((a,b)=>a*b,1n), U=E/d;
  for(let i=0;i<factors.length;i++){
    assert.equal(U%(E/factors[i]),0n);
  }
  assert.equal(U*d,E);
  assert.equal(U%d,n===2?1n%d:0n);
  for(let i=0;i<2*n;i++) {
    assert.equal((x**BigInt(i)-1n)%d,0n); // all products act by evaluation mod d
    if(d!==1n&&d!==-1n)
      assert.equal((x**BigInt(i)*U)%E!==0n,true);
  }
  cases++;
}
console.log(cases+" proper-face conductor coordinate checks passed.");
