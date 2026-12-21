#!/usr/bin/env node
'use strict';
// Pass CUT46, CHAIN45, ROBUST42, routing41, and the pinned native directory.
const fs = require('node:fs');
const { createHash } = require('node:crypto');
const hash = x => createHash('sha256').update(x).digest('hex');
const assert = (ok, why) => { if (!ok) throw Error(why); };
const [cut, ...args] = process.argv.slice(2);
assert(args.length === 4, 'expected four checker paths and the native directory');
const pins = [
  '003dfc5a691448a9cb62f7bf65e59f77324bc58f3091a7086c8ec5fb7e656706',
  '16e98a7fb71fc767f8671518f37f790e3073266e1f40648d1fc12a4526b8f9dc',
  '7151c72dc69bcd5285f93a6a778127ef4875258d59717cb2e3b4292d1a33e0a0',
  'ab86b02bf63e59b6a7cb62325d9c9a31393d2c680ece90869d16759de0a1fa1d'
];
[cut, ...args.slice(0, 3)].forEach((file, i) =>
  assert(hash(fs.readFileSync(file)) === pins[i], 'wrong pinned replay ' + file));
const source = fs.readFileSync(cut, 'utf8');
const anchor = 'const cut46={primary:';
assert(source.split(anchor).length === 2, 'missing pinned CUT46 hook');

// Stringify twice for the two nested source transformations in CUT46.
function extract() {
  const B = makeCut(112), L = makeCut(128), J = makeCut(127);
  const x = [0, 1, 301, 302, 303];
  check(n === 469 && show(x.map(i => Number(weights[i]))) === '[2,2,1,7,7]',
        'original scales');
  const axes = deq.filter(([p,y,A]) => A.some((v,i) => v && x.includes(i)))
    .map(([p,y,A,mark,sign]) => [String(p),A.findIndex(v => v),String(sign),String(dot0(mark,y))]);
  check(show(axes) === '[["2",0,"-1","-1"],["2",1,"-1","-1"],["7",302,"1","1"],["7",303,"1","1"]]',
        'original probe and signed return vectors');
  const supports = Z.map(w => w.flatMap((v,i) => v ? [[85+i, Number(v)]] : []));
  check(show(supports) === '[[[108,1],[111,1],[112,1],[115,1],[124,1],[132,1]],[[104,1],[112,1],[120,1],[128,1]]]',
        'two exact raw detector supports');
  for (const [j,entries] of supports.entries()) {
    for (const [idx,v] of entries) {
      const row = makeCut(idx);
      check(row.a[j] === -BigInt(v), 'probe coefficient from actual identity');
      if (j === 0) check(x.slice(2).every(k => !row.a[k]), 'a one-row shortcut exists');
    }
  }
  for (const row of [dy,se,B,L,J]) {
    check(row.supp.every(([i]) => x.includes(i) || weights[i] === 1n),
          'unexpected nonunit coordinate');
  }
  check(x.slice(2).every(i => L.a[i] === J.a[i]), 'signed tail unequal to e127');
  check(dy.a[12] === 1n && !se.a[12] && J.a[12] === 1n && weights[12] === 1n,
        'e127 original comparison');
  return JSON.parse(show([dy,se,B,L,J].map(row => x.map(i => row.a[i]))));
}
const escape = s => JSON.stringify(s).slice(1,-1);
const patch = 'const twoRows=(' + extract.toString() + ')();';
const src = source.replace(anchor, () => escape(escape(patch)) + 'const cut46={twoRows,primary:');
const logs = [];
new Function('require','process','console',src.slice(src.indexOf('\n')+1))
  (require, {argv:[null,null,...args]}, {log:s => logs.push(s)});
assert(logs.length === 1, 'CUT46 receipt');
const rows = JSON.parse(logs[0]).cut46.twoRows.map(r => r.map(BigInt));
const [,H,,L] = rows;
const [C, b, a] = L.slice(2);
const [,d,c] = H.slice(2);
const expected = [
  [-1n,0n,0n,0n,0n], [0n,0n,1n,d,c], [-1n,-1n,0n,0n,0n],
  [0n,-1n,C,b,a], [0n,0n,C,b,a]
];
assert(rows.every((r,i) => r.every((v,j) => v === expected[i][j])), 'full five-coordinate table');
assert(hash(String(C)) === '1dd2ce483a0e6245b0afbcafba612265a3b42d319768d141c85186449e118224', 'e127 C');
const mod = (x,r) => (x%r+r)%r;
assert([b,a,d,c].map(x => mod(x,343n)).join() === '203,105,63,329', 'signed residues');
assert(mod(a,32n) === 6n && mod(c,32n) === 19n, 'dyadic residues');
function gcd(x,y) {
  while (y) [x,y] = [y,x%y];
  return x < 0n ? -x : x;
}
assert(gcd(a,c) === 7n && (d*a-c*b)%343n !== 0n, 'primitive return comparison');

// Independent finite calculation in the four remaining coordinates x,x',y,z.
// All omitted coordinates are already paid units or disjoint spectator probes.
function colength(input,p,h) {
  const N = p**BigInt(h);
  const F = x => mod(x,N);
  const A = input.map(row => row.map(F));
  const order = x => {
    if (!x) return h;
    let m = 0;
    while (x%p === 0n) { m++; x /= p; }
    return m;
  };
  let total = 0;
  for (let i=0; i<4; i++) {
    let v = h, k, l;
    for (let r=i; r<A.length; r++) for (let j=i; j<4; j++) {
      const t = order(A[r][j]);
      if (t<v) { v=t; k=r; l=j; }
    }
    if (v === h) return total + h*(4-i);
    [A[i],A[k]] = [A[k],A[i]];
    for (const row of A) [row[i],row[l]] = [row[l],row[i]];
    const s = p**BigInt(v), u = A[i][i]/s;
    for (let r=i+1; r<A.length; r++) {
      const t = A[r][i]/s;
      for (let j=i; j<4; j++) A[r][j] = F(u*A[r][j] - t*A[i][j]);
      assert(!A[r][i], 'nonzero entry below pivot');
    }
    total += v;
  }
  return total;
}
const unit = i => [0,1,2,3].map(j => BigInt(i === j));
const paid = [2n,2n,7n,7n].map((v,i) => unit(i).map(x => x*v));
const [E4,H4,B4,L4] = rows.map(([x,t,w,y,z]) => [x,t,y,z]);
let tests = 0;
for (const p of [2n,7n]) for (let h=1; h<=12; h++) for (let choice=0; choice<4; choice++) {
  const base = [B4,L4,paid[2]];
  if (choice & 1) base.push(E4);
  if (choice & 2) base.push(H4);
  for (let mask=0; mask<4; mask++) {
    const A = base.slice();
    if (mask & 1) A.push(paid[0]);
    if (mask & 2) A.push(paid[1]);
    const len = colength(A,p,h);
    const image = (...r) => len-colength(A.concat(r),p,h);
    const top = p===2n && !choice && h>=2 ? 1 : 0;
    if (mask) {
      assert(image(unit(0)) === top && image(unit(1)) === top &&
             image(unit(0),unit(1)) === top, 'joint detector length');
      assert(image(unit(2),unit(3)) === (p===7n ? 2 : len), 'signed pair');
      assert(image(paid[3]) === (p===7n ? 0 : len), 'restore paid 303');
    } else {
      assert(image(unit(0)) === (!choice ? h-1 : 0), 'two open probes');
    }
    assert(image([1n,1n,0n,0n]) === 0, 'true signs');
    tests++;
  }
}
console.log(JSON.stringify({bridge:[112,128],signedTail:[302,303],gcd:'7',
  residues32:[6,19],residues343:[203,105,63,329],finiteCases:tests}));
