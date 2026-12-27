"use strict";

function assert(ok, message) {
  if (!ok) throw Error(message);
}

function logSize(x, p) {
  let k = 0;
  while (x > 1 && x % p === 0) { x /= p; k++; }
  assert(x === 1, "not a p-power cardinality");
  return k;
}

const nested = [];
for (const p of [2, 3]) {
  // Synthetic T = Z/p^2 + Z/p. Enumerate subgroups by pairs of generators.
  const m = p * p, all = Array.from({length: m * p}, (_, i) => i);
  const add = (x,y) => (x % m + y % m) % m
    + m * ((Math.floor(x / m) + Math.floor(y / m)) % p);
  const mul = (k,x) => (k * (x % m)) % m
    + m * ((k * Math.floor(x / m)) % p);
  const sum = (A,B) => new Set([...A].flatMap(a => [...B].map(b => add(a,b))));
  const groups = new Map();
  for (const x of all) for (const y of all) {
    const A = sum(new Set(all.slice(0,m).map(k => mul(k,x))),
                  new Set(all.slice(0,m).map(k => mul(k,y))));
    groups.set([...A].sort((a,b) => a-b).join(","), A);
  }
  let pairs = 0, capChecks = 0, ambientNotOwn = 0;
  for (const A of groups.values()) for (const B of groups.values()) {
    if (![...A].every(x => B.has(x))) continue;
    pairs++;
    const full = logSize(B.size / A.size, p);
    let last = 0;
    for (let h=0; h<=4; h++) {
      const P = new Set(all.map(x => mul(p**h,x)));
      const afterA = sum(A,P), afterB = sum(B,P);
      const cap = logSize(afterB.size / afterA.size, p);
      const tailA = logSize(afterA.size / A.size, p);
      const tailB = logSize(afterB.size / B.size, p);
      assert(full-cap === tailA-tailB, "exact relative tail identity");
      assert(last <= cap && cap <= full && full-cap <= logSize(P.size,p),
             "monotone cap and common-hull tail bound");
      const own = logSize(B.size / sum(A,new Set([...B].map(x => mul(p**h,x)))).size,p);
      if (cap !== own) ambientNotOwn++;
      if (h >= 2) assert(cap === full, "synthetic exhaustion");
      last = cap;
      capChecks++;
    }
  }
  assert(ambientNotOwn > 0, "missing ambient versus own witness");
  nested.push({prime:p, subgroups:groups.size, pairs, capChecks, ambientNotOwn});
}

const gcd = (a,b) => b === 0 ? a : gcd(b, a%b);
const image1 = (a,m) => m/gcd(a,m);
let positiveRankChecks = 0, outsideSupportChecks = 0;
for (const p of [2,3,5,7,11,13]) for (let h=1; h<=4; h++) {
  // Synthetic E = 6 Z e1 + 10 Z e2, E0 = 12 Z e1 in Z^2. Generic gap is 1.
  const m=p**h, len=logSize(image1(6,m)*image1(10,m),p);
  const len0=logSize(image1(12,m),p), d=len-len0;
  const delta = logSize(gcd(6,m)*gcd(10,m),p), delta0=logSize(gcd(12,m),p);
  assert(d === h+delta0-delta, "ambient rank-deficit separation");
  positiveRankChecks++;
  if (p>5) { assert(d===h, "generic contribution outside index support"); outsideSupportChecks++; }
}

console.log(JSON.stringify({
  scope:"Synthetic finite arithmetic only; no native rank, valuation, or W-torsion evaluation.",
  nested, positiveRankChecks, outsideSupportChecks
}, null, 2));
