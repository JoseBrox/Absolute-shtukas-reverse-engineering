"use strict";
const assert = require("node:assert/strict");
// Z/p^a -> Z/p^b sends 1 to p^e; Y is Z/p^c.
// All logarithmic masses below are measured in units of log(p).
let count=0;
for(let a=1;a<=9;++a)for(let b=1;b<=9;++b)for(let c=1;c<=9;++c)
for(let e=Math.max(b-a,0);e<=b;++e){
  const A=Math.min(a,c), B=Math.min(b,c);
  const imageF=Math.max(b-e,0), imageT=Math.max(B-e,0);
  // Chain map on the resolution has exponent e+a-b in degree one.
  const torExponent=e+a-b+Math.max(c-a,0)-Math.max(c-b,0);
  const imageU=Math.max(B-torExponent,0);
  assert.ok(torExponent>=0 && imageT<=A && imageU<=A);
  const signedT=(B-imageT)-(A-imageT), signedU=(B-imageU)-(A-imageU);
  assert.equal(signedT-signedU,0);
  const unsignedT=A+B-2*imageT, unsignedU=A+B-2*imageU;
  const K=a-imageF, C=b-imageF;
  assert.equal(unsignedT+unsignedU,2*(Math.min(K,c)+Math.min(C,c)));
  ++count;
}
assert.equal(count,3294);
console.log("Verified signed and unsigned identities in 3,294 cyclic map controls.");
