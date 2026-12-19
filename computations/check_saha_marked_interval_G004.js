// Run with Node.js. CP410 original labelled square, row order 01,12,23,30.
const assert=(ok)=>{if(!ok)throw new Error("failed check");};
const M=x=>x.map((u,i)=>[2,2,2,1][i]*u+x[(i+1)%4]);
const caps=mask=>Array.from({length:8},(_,i)=>(mask>>i)&1);
const vectors=q=>Array.from({length:q**4},(_,j)=>Array.from({length:4},(_,i)=>Math.floor(j/q**i)%q));
const key=x=>x.join(",");
const add=(x,y,q)=>x.map((w,j)=>(w+y[j])%q);
const comp=(a,b)=>a.map((w,j)=>w+b[j]);
const K=(q,a,v)=>v.filter(x=>[...x,...M(x)].every((w,i)=>w*2**a[i]%q===0));
const rs={};
for(const q of [2,4,8]){
 const v=vectors(q);
 const fixtures=[
  [caps(2),caps(16)],
  [[0,1,1,0,1,1,0,0],[1,1,0,1,1,0,1,0]],
  [caps(18),caps(36)],
  [caps(19),caps(90)]
 ];
 rs[q]=fixtures.map(([a,b])=>{
  const A=K(q,a,v), B=K(q,b,v), C=K(q,comp(a,b),v);
  const cKeys=new Set(C.map(key)), bKeys=new Set(B.map(key));
  const sum=new Set(A.flatMap(x=>B.map(y=>key(add(x,y,q)))));
  assert(A.filter(x=>bKeys.has(key(x))).every(x=>cKeys.has(key(x))));
  return {sizes:[A.length,B.length,C.length,sum.size],firstMissing:C.find(x=>!sum.has(key(x)))??null};
 });
}
const expected2=[[1,1,2,1],[4,4,8,8],[2,2,4,4],[2,2,4,2]];
expected2.forEach((v,i)=>assert(String(v)===String(rs[2][i].sizes)));
assert(String(rs[4][1].firstMissing)==="0,1,0,0");
assert(String(rs[8][1].firstMissing)==="0,2,0,0");
// At h=1 the combined kernel is K(mask A OR mask B); intersection is K(A AND B).
const size=Array.from({length:256},(_,s)=>K(2,caps(s),vectors(2)).length);
let pass=0,fail=0;
for(let a=0;a<256;a++)for(let b=0;b<256;b++){
 if(size[a]*size[b]===size[a|b]*size[a&b])pass++;else fail++;
}
assert(pass===35672&&fail===29864);

const signed=Array.from({length:4},(_,i)=>Array.from({length:8},(_,j)=>
 j<4 ? (j===i?1:-1) : ((j-4===i || (j-3)%4===i)?1:-1)));
const eta=signed[2], xi=eta.map((z,j)=>-z-signed[3][j]);
const masks=[xi,eta,comp(xi,eta)].map(a=>a.map(v=>Number(v>=0)));
const bases=[[[1,0,0,0],[0,1,0,0],[0,0,1,-2]],[[0,0,1,0]],[[0,1,0,0]]];
for(let j=0;j<3;j++)for(const g of bases[j])
 assert([...g,...M(g)].every((v,k)=>masks[j][k]===1 || v===0));
const strict=q=>bases.map(b=>b.reduce((old,g)=>old.flatMap(x=>
 Array.from({length:q},(_,k)=>add(x,g.map(y=>(k*y%q+q)%q),q))),[[0,0,0,0]]));
for(const q of [2,4,8]){
 const [A,B,C]=strict(q).map(xs=>new Set(xs.map(key)));
 const witness=key([0,0,q/2,0]);
 assert(A.has(witness)&&B.has(witness)&&!C.has(witness));
 assert(K(q,masks[2].map(n=>n*Math.log2(q)),vectors(q)).some(x=>key(x)===witness));
}
console.log(JSON.stringify({fixtures:rs,orderedDepthOne:{pass,fail},strictControls:[2,4,8]},null,2));
