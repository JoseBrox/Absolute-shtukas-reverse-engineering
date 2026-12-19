"use strict";
const assert=require("node:assert/strict");
// Primitive annihilator wedge for (1,1,1) has 3 coefficients of size 1.
const wedge=[1,-1,1].reduce((z,x)=>z+Math.abs(x),0);
assert.equal(wedge,3);
// γ=2: (n a s^{n−1})² with n=3, a²=1/3, s²=2/3.
assert.ok(wedge**2*4>27); // 36/27>1
// γ=1 antidiagonal: exp(required)=2(3/4)=3/2, between sqrt(2) and 2.
assert.ok(4*2<9 && 9<4*4);
console.log("Verified the exact box/Euclidean and linear/quadratic budget comparisons.");
