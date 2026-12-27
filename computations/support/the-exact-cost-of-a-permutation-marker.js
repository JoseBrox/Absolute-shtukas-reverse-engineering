// Exact reindexing controls for AP-007.29s, equation (3).
// Permutations are arrays with left action: compose(a,b)(i)=a(b(i)).
function perm(xs) {
  if(xs.length===0) return [[]];
  return xs.flatMap((x,i)=>perm(xs.filter((_,j)=>j!==i)).map(p=>[x,...p]));
}
const key=a=>a.join(",");
const eq=(a,b)=>key(a)===key(b);
const mul=(a,b)=>b.map(i=>a[i]);
const inv=a=>a.map((_,i)=>a.indexOf(i));
const id=[0,1,2], G=perm(id), keys=new Set(G.map(key));
const out=new Set();
let triples=0, nonCommutingPairs=0;
for(const a of G) for(const b of G)
  if(!eq(mul(a,b),mul(b,a))) nonCommutingPairs++;
for(const u of G) for(const q of G) for(const g of G) {
  const k=mul(inv(g),q), u2=mul(k,u);
  if(!eq(mul(q,u),mul(g,u2))) throw Error("S by wire");
  if(!eq(mul(q,inv(k)),g)) throw Error("Q by group tensor");
  if(!eq(mul(inv(k),u2),u)||!eq(mul(g,k),q)) throw Error("inverse");
  out.add([key(u2),key(k),key(g)].join(";")); triples++;
}
const A=["a","a","b","c","c"];
const S=perm([0,1,2,3,4]);
const sets=new Map();
for(const g of S) {
  const v=g.map(i=>A[i]).join("");
  sets.set(v,(sets.get(v)??0)+1);
}
if(out.size!==G.length**3||sets.size!==30||[...sets.values()].some(n=>n!==4))
  throw Error("reindexing or stabilizer size");
console.log(JSON.stringify({groupOrder:keys.size,nonCommutingPairs,triples,distinctTriples:out.size,examplePermutationOrder:S.length,orderedLists:sets.size,stabilizerSize:4}));
