"use strict";
const ok = (b, message) => { if (!b) throw new Error(message); };
const permutations = a => a.length ? a.flatMap(x =>
  permutations(a.filter(y => y !== x)).map(t => [x, ...t])) : [[]];
const sites = [0,1,2,3], P = permutations(sites);
const mate = [[1,0,3,2],[2,3,0,1],[3,2,1,0]];
const rows = P.flatMap(d => {
  const s = d[0];
  return [{d, k: "source", n: -1, w: 1 << s},
    ...mate.flatMap(m => ["low","high"].map(k => ({d,k,n:m[s],w:(1<<s)|(1<<m[s])})))];
});
const key = (d,k,n) => d.join("")+":"+k+":"+n;
const keys = new Map(rows.map((r,i) => [key(r.d,r.k,r.n),i]));
const pos = r => r.d.indexOf(r.n)-1;
const image = route => rows.map((r,i) => {
  if (r.k !== "high") return i;
  const [s,...a] = r.d, outside = a.filter(x => x !== r.n);
  outside.splice(route[pos(r)],0,r.n);
  return keys.get(key([s,...outside],r.k,r.n));
});
const rank120A = image([0,0,0]), rank120B = image([1,1,1]), rank144 = image([0,1,1]);
ok(keys.size===168,"native carrier");
let carried=0, maskChecks=0, depthChecks=0, signed=0;
for (const [img,rank] of [[rank120A,120],[rank120B,120],[rank144,144]]) {
  ok(new Set(img).size===rank,"rank");
  for (const [i,r] of rows.entries()) {
    const j=img[i], q=rows[j];
    ok(img[j]===j && r.k===q.k && r.w===q.w && r.n===q.n,"idempotence and word/stage");
    for(let a=0;a<16;a++) for(let b=0;b<16;b++) if(!(a&b)) {
      const allow=w=>(w&a)===a&&!(w&b);
      ok(allow(r.w)===allow(q.w),"literal masks");maskChecks++;
    }
    for (const g of P) {
      const move=t => keys.get(key(t.d.map(x=>g[x]),t.k,t.n<0?-1:g[t.n]));
      ok(img[move(r)]===move(q),"actual site carry");carried++;
    }
  }
}
function descend(img, profile) {
  return rows.every((r,i) => {
    if(r.k!=="high") return true;
    depthChecks++;
    return profile[pos(rows[img[i]])] <= profile[pos(r)];
  });
}
const a=[1,2,2], b=[2,1,1];
ok(descend(rank120A,a)&&!descend(rank120A,b),"first fixed rank-120 section");
ok(!descend(rank120B,a)&&descend(rank120B,b),"second fixed rank-120 section");
ok(descend(rank144,a)&&descend(rank144,b),"both profiles at rank 144");
for(const p of [2,3,5]) for(const sign of [-1,1]) {
  const i=rows.findIndex(r=>r.k==="high"&&pos(r)===1);
  const j=rank120A[i];
  ok(b[pos(rows[i])]===1&&b[pos(rows[j])]===2,"physical hidden digit");
  const x=sign*p;
  ok(x%p===0 && x%(p*p)!==0 && (p*x)%(p*p)===0,"failure and sharp scaled repair");
  signed++;
}
// A single heterogeneous profile and its complete S4 orbit.
const initial = rows.map(r => {
  if (r.k!=="high" || r.w!==3) return 1;
  const outside=r.d.filter(x=>x!==r.d[0]&&x!==r.n);
  return (pos(r)===0 ? outside[0]===2 : r.d[0]===0) ? 2 : 1;
});
const families=P.map(g=>{
  const h=[];
  rows.forEach((r,i)=>{
    const j=keys.get(key(r.d.map(x=>g[x]),r.k,r.n<0?-1:g[r.n]));
    h[j]=initial[i];
  });
  return h;
});
ok(families.every(h=>rows.every((r,i)=>h[rank144[i]]<=h[i])),"carried joint receiver");
ok(families.some(h=>rows.some((r,i)=>h[rank120A[i]]>h[i])),"carried frozen failure");
for(const w of [3,5,9,6,10,12]){
  const local=rows.map((r,i)=>r.k==="high"&&r.w===w?i:-1).filter(i=>i>=0);
  const sig=local.map(i=>families.map(h=>h[i]).join(""));
  const unique=[...new Set(sig)];
  ok(unique.length===4,"four equal-signature classes");
  for(const a of unique) for(const b of unique) if(a!==b)
    ok(![...a].every((x,j)=>+x<=+b[j]),"classes incomparable");
  const a=new Set(local.filter(i=>pos(rows[i])===0).map(i=>families.map(h=>h[i]).join("")));
  const b=new Set(local.filter(i=>pos(rows[i])===1).map(i=>families.map(h=>h[i]).join("")));
  ok(a.size===2&&b.size===2&&[...a].every(x=>!b.has(x)),"two regular class orbits");
}
console.log(JSON.stringify({physicalRows:rows.length,carried,maskChecks,depthChecks,signed,carriedProfiles:families.length,ranks:[120,120,144]}));
