'use strict';
const assert = require('node:assert/strict');

let cases=0;
for (const [p,H] of [[2,6],[3,4],[5,3]]) {
  for (let h=1;h<=H;h++) {
    const m=p**h, mod=x=>((x%m)+m)%m;
    for (let q=2;q<=24;q++) {
      if(q%p===0) continue;
      const d=q-1,e=q*q-1;
      const v=x=>{let i=0;while(x%p===0){x/=p;i++}return i;};
      const a=v(d),b=v(e);
      const native=new Set(), pairwise=new Set();
      // Center the first evaluation at zero; enumerate the raw coefficients of
      // (X-1) and (X-1)^2, rather than using the Newton formula.
      for(let u=0;u<m;u++)for(let w=0;w<m;w++){
        native.add(mod(u*d+w*d*d)*m+mod(u*e+w*e*e));
        pairwise.add(mod(u*d)*m+mod(w*e));
      }
      for(const row of native)assert(pairwise.has(row));
      assert.equal(pairwise.size/native.size,p**Math.min(a,Math.max(0,h-b)));
      if(p===2&&q===3&&h===4) {
        assert(pairwise.has(8));
        assert(!native.has(8));
      }
      cases++;
    }
  }
}
console.log(cases+' exact reduced image comparisons passed.');
