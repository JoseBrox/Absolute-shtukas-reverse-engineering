"use strict";
const {test} = require("../check_even_dyadic_mixed_A28.js");
const k=4, d=2, B=1, C=4, N=3, period=2**(C+N);
let counts = new Map(), total = 0;
for (let exponent=1; exponent<period; exponent+=2) {
  for (const sign of [0,1]) {
    const result = test(k,d,exponent,sign,B);
    const key = JSON.stringify([result.ok,result.plane]);
    counts.set(key,(counts.get(key) || 0)+1);
    total++;
  }
}
console.log({counts:Object.fromEntries(counts),total});
