// Exact finite controls for the fixed-prime fixed-depth layer formulas.
"use strict";
const assert = require("node:assert/strict");
// Order 0 denotes a free cyclic summand; order 1 is omitted.
const orders = [0, 2, 3, 4, 6, 8, 9, 12, 25];
const groups = [[]];
for (let i = 0; i < orders.length; ++i) {
  groups.push([orders[i]]);
  for (let j = i; j < orders.length; ++j) groups.push([orders[i], orders[j]]);
}
const gcd = (a, b) => b === 0 ? a : gcd(b, a % b);
const layer = (G, q) => G.filter(a => a % q === 0).length;
const rank = G => G.filter(a => a === 0).length;
let checks = 0;
for (const X of groups) for (const Y of groups) {
  const tensor = [], tor = [];
  for (const a of X) for (const b of Y) {
    const d = gcd(a, b);
    if (d !== 1) tensor.push(d);
    if (a !== 0 && b !== 0 && d !== 1) tor.push(d);
  }
  for (const p of [2, 3, 5, 7]) for (let h = 1; h <= 4; ++h) {
    const q = p ** h;
    assert.equal(layer(tensor, q), layer(X, q) * layer(Y, q));
    assert.equal(layer(tor, q), (layer(X, q) - rank(X)) * (layer(Y, q) - rank(Y)));
    ++checks;
  }
}
assert.equal(checks, 48400);
console.log("Verified 48,400 pair/prime/depth tensor and Tor layer cases.");
