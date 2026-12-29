'use strict';
const assert = require('node:assert/strict');

const primes = [2n, 7n, 11n, 19n, 23n];
const M = 4n * primes.slice(1).reduce((a,p) => a*p**4n,1n);
const a = M-1n, n = 9, k = 3n;
const mod = (x,q) => (x%q+q)%q;
const inv = (x,q) => {
  let a = mod(x,q), b = q, u = 1n, v = 0n;
  while (b) { const j = a/b; [a,b]=[b,a-j*b]; [u,v]=[v,u-j*v]; }
  assert.equal(a,1n);
  return mod(u,q);
};
const min = (x,y) => x<y?x:y;
const words = Array.from({length:1<<n},(_,w)=>Array.from({length:n},(_,i)=>(w>>i)&1?1n:-1n));
let controls=0, sum4=0n, sum2=0n;
for (const s of words) {
  const x=s.reduce((u,v)=>u+v,0n);
  sum2+=x*x; sum4+=x**4n;
}
assert.equal(sum2, BigInt(words.length*n));
assert.equal(sum4, BigInt(words.length*(3*n*n-2*n)));
for (const p of primes) {
  const b=p===2n?2:4, e=p===2n?1:0;
  for(let h=1;h<=b+e+3;h++){
    const q=p**BigInt(h), u=inv(a**BigInt(n-1),q), v=inv(k,q);
    const raw=new Set(), f=new Set(), normalized=new Set();
    for(const s of words){
      const coords=s.map(x=>mod(a**BigInt(n-1)*M*x,q));
      const dec=coords.map(x=>mod(u*x,q));
      assert.deepEqual(dec,s.map(x=>mod(M*x,q)));
      raw.add([mod(a**BigInt(n),q),...coords].join(','));
      const sum=s.reduce((x,y)=>x+y,0n);
      const fval=mod(v*dec.reduce((x,y)=>x+y,0n),q);
      assert.equal(fval,mod(v*M*sum,q));
      f.add(fval);
      normalized.add(mod(v*sum,q));
      controls++;
    }
    assert.equal(raw.size,h<=b+e?1:words.length);
    assert.equal(BigInt(f.size),min(BigInt(n+1),p**BigInt(Math.max(h-b-e,0))));
    assert.equal(BigInt(normalized.size),min(BigInt(n+1),p**BigInt(Math.max(h-e,0))));
  }
}
assert.equal(controls,17408);
const g=19898n*a*a, h=5123047750n*M*M, j=-960n*a*M;
const D=g**BigInt(n-1)*h, E=g**BigInt(n-2)*j*j;
const edges=[]; for(let i=0;i<n;i++)for(let j=i+1;j<n;j++) edges.push([i,j]);
const inc=(i,[u,v])=>i===u?1n:i===v?-1n:0n;
for(let i=0;i<n;i++)for(let j=0;j<n;j++){
  const corr=E*edges.reduce((s,e)=>s+inc(i,e)*inc(j,e),0n);
  assert.equal((i===j?D:E)+corr,i===j?D+BigInt(n-1)*E:0n);
}
console.log(JSON.stringify({wordDepthControls:controls,signWords:words.length,edges:edges.length,gramChecks:n*n}));
