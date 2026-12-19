# G-004 depth transition: coordinator quality control

This is a check of the existing family, not a new-family submission or independent disposition. Main: `d87240418783e88b9149fd205e5082bf3eb949d0`. [Proof under test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fbddd173050158e88409264fdc2a93a0ceeba38c/research/intrinsic-comparison/saha-marked-interval-G004.md). Same CP410 square, matrix and marks.

For a cap profile a, write E(a) for the classes of u in Frac(O)^4 / O^4 satisfying π^{a_j}ℓ_j(u) ∈ O for all eight marked rows ℓ_j. The depth-h kernel is identified with E(a)[π^h] by z ↦ π^{-h}z. Since the first four rows are the source coordinates, E(a) is killed by π raised to the largest source cap. Thus once both individual profiles reach their largest source caps, the sum on the right of the upper inclusion is constant in Frac(O)^4 / O^4, while the combined group still grows until its largest source cap. A failure from that depth onward cannot disappear. In particular for binary profiles, depth-one failure persists, and depth two already decides every higher depth. This only uses the literal nonnegative Rees-cap convention, not the signed strict-support comparison.

An exact CP410 replay at 2 took the 32,896 unordered pairs of binary profiles, including identical pairs. The counts (fail at both; fail then pass; pass then fail; pass at both) were (14,932; 0; 3,923; 14,041). For example bitmasks 18 and 22 give cardinalities (sum, combined) = (2,2) then (2,4). The zero in the second category is explained by the argument above; the other counts are computational.

Reproduce with Node.js, using physical order x0,x1,x2,x3,01,12,23,30:
```js
const caps = Array.from({length:256}, (_,m) =>
  Array.from({length:8}, (_,j) => m >> j & 1));
const out = [0,0,0,0], ok = [[],[]];
for (const [h,q] of [[0,2],[1,4]]) {
  const kernel = c => {
    const ret = [];
    for (let t=0; t<q**4; ++t) {
      const [x,y,z,w] = Array.from({length:4}, (_,j) => Math.floor(t/q**j)%q);
      if ([x,y,z,w,2*x+y,2*y+z,2*z+w,w+x]
          .every((a,j) => a*2**c[j]%q===0)) ret.push([x,y,z,w]);
    }
    return ret;
  };
  const singles = caps.map(kernel), combined = new Map();
  for (let i=0; i<256; ++i) for (let j=i; j<256; ++j) {
    const key = (i|j)+256*(i&j);
    if (!combined.has(key))
      combined.set(key, kernel(caps[i].map((a,k)=>a+caps[j][k])).length);
    const sum = new Set();
    for (const a of singles[i]) for (const b of singles[j])
      sum.add(a.reduce((s,v,k)=>s+((v+b[k])%q)*q**k,0));
    ok[h].push(Number(sum.size===combined.get(key)));
  }
}
ok[0].forEach((a,i)=>++out[2*a+ok[1][i]]);
console.log(out);
```
