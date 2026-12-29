// Exact small replay of the cast-blind bucket transfer. node <this-file>
const assert = require("node:assert/strict");
const n = 3, G = 1 << n, m = 2, D = G * G;
const perms = [[1,0,2],[2,1,0],[0,2,1],[1,2,0]];
const identity = [0,1,2];
const names = Array.from({length:D}, (_, z) => ({z, pre:z>>2, pi:z%4===0&&z<16?perms[z>>2]:identity}));
const perm = (x, p) => p.reduce((y, bit, i) => y | (((x>>bit)&1)<<i), 0);
const mod = (x) => ((x%m)+m)%m;
const cell = (y) => y.map(t => Math.floor(t/m)).join(",");
const rank = y => y.map(t => t%m);
const word = (key,v) => key.split(",").map((b,i) => +b*m+v[i]);
const add = (a,b) => a.map((x,i) => mod(x+b[i]));
const sub = (a,b) => a.map((x,i) => mod(x-b[i]));
const h = (d,r) => (d&r)?-1:1;
let retained=0, decorated=0, visible=0, signs=0, maxBucket=0, unpaired=0;
for(let u0=0;u0<G;u0++) for(let u1=0;u1<G;u1++) {
  const u=[u0,u1], raw=names.map(o=>({...o,y:u.map(x=>perm(x,o.pi))}));
  const good=raw.filter(c=>[0,1].every(s=>raw.filter(t=>t.pre===c.pre&&t.y[s]===c.y[s]).length===1));
  retained+=good.length;
  const buckets=new Map();
  for(const entry of good) {
    const key=cell(entry.y);
    if(!buckets.has(key)) buckets.set(key,[]);
    buckets.get(key).push(entry);
  }
  for(const [key, list] of buckets) {
    maxBucket=Math.max(maxBucket,list.length);
    assert(list.length<=m*m);
    for(const [i,c] of list.entries()) for(let j0=0;j0<m;j0++) for(let j1=0;j1<m;j1++) {
      const inj=[i%m,Math.floor(i/m)], j=[j0,j1], r=add(inj,j);
      const t=word(key,r), yRank=rank(c.y), omega=sub(yRank,r);
      const dec=sub(rank(t),j);
      assert.equal(list[dec[0]+m*dec[1]].z,c.z);
      assert.deepEqual(word(key,add(rank(t),omega)),c.y);
      assert.deepEqual(sub(sub(yRank,inj),omega),j);
      decorated++;
      for(let p=0;p<2;p++) {
        const original=p?[t[1],t[0]]:t;
        for(let cast=0;cast<2;cast++) {
          const d=cast^p, seen=original[d];
          const observed=Math.floor(seen/m)*m+yRank[cast];
          assert.equal(observed,c.y[cast]);
          assert.equal(raw.filter(g=>g.pre===c.pre&&g.y[cast]===observed)[0].z,c.z);
          visible++;
        }
        for(let ru=0;ru<2;ru++) for(let rl=0;rl<2;rl++) {
          const coeff=h(0,ru)*h(p,rl)*h(p,rl)+h(1,ru)*h(1^p,rl)*h(p,rl);
          assert.equal(coeff,ru===rl?2:0);
          signs++;
        }
      }
    }
  }
  for(let j0=0;j0<m;j0++) for(let j1=0;j1<m;j1++) {
    const key=cell(u), j=[j0,j1], r=add(rank(u),j);
    assert.deepEqual(word(key,add(r,sub(rank(u),r))),u);
    unpaired++;
  }
}
console.log(JSON.stringify({retained,decorated,visible,signs,maxBucket,unpaired}));
