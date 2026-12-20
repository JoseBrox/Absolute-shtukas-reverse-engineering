const assert=(v,m='failed')=>{if(!v)throw Error(m)};
const vecs=(n)=>Array.from({length:n},(_,i)=>i);
const four=n=>vecs(n).flatMap(i=>vecs(n).flatMap(j=>vecs(n).flatMap(k=>vecs(n).map(l=>[i,j,k,l]))));
const tau=(x,sign)=>sign(x[0])===1?[x[0],x[2],x[1],x[3]]:[...x];
const pg=(x,sign)=>sign(x[0])===1?'M':'S'+sign(x[1]);
const bit=x=>x;
const word=x=>x.join('');
const first=four(2);
for(const x of first){
 const y=tau(x,bit);
 assert(word(tau(y,bit))===word(x),'same chart involution');
 assert(pg(x,bit)===pg(y,bit),'first physical merged name fixed');
 assert((x[0]===1&&x[2]===1)===(y[0]===1&&y[1]===1),'actual original quarter to actual target');}
const anchor=first.filter(x=>x[0]===1&&x[3]===0);
assert(anchor.filter(x=>word(x)!==word(tau(x,bit))).map(word).join(',')==='1010,1100','opposite signs only as WORDS');
// Unequal sign counts: actual level permutations, including same-sign moves.
const signed=x=>x<2?0:1, all=four(5), sw=x=>word(x.map(signed));
const A=all.filter(x=>sw(x)==='1010'), B=all.filter(x=>sw(x)==='1100');
assert(A.length===36&&B.length===36,'full opposite sign blocks');
assert(A.every(x=>sw(tau(x,signed))==='1100')&&new Set(A.map(x=>word(tau(x,signed)))).size===B.length,'actual basis bijection');
assert(all.some(x=>x[0]>=2&&x[3]<2&&signed(x[1])===signed(x[2])&&word(tau(x,signed))!==word(x)),'no same-sign fine-level identity assertion');
const windows=[];
for(const p of [2,3,5,7,11])for(let h=1;h<=4;h++){
 const q=p**h;
 const mod=x=>(x%q+q)%q;
 const gp=Array.from({length:q},(_,a)=>a+','+a);
 const gn=new Set(Array.from({length:q},(_,a)=>a+','+mod(-a)));
 const flipped=gp.map(s=>{const [a,b]=s.split(',').map(Number);return mod(-a)+','+b});
 assert(flipped.every(x=>gn.has(x))&&new Set(flipped).size===gn.size,'independent sign reversal carries graph to negative');
 const common=gp.filter(x=>gn.has(x));
 assert(common.length===(p===2?2:1),'exact raw intersection');
 const M=new Set(gp);
 for(let a=0;a<Math.min(31,q);a++)for(let b=0;b<Math.min(31,q);b++){
  const combined=[mod(a+0),mod(0+b)].join(',');
  assert(M.has(combined)===(a===b),'membership in M with separately typed inputs');
 }
 windows.push([p,h,gp.length,common.length]);
}
console.log(JSON.stringify({anchor:anchor.map(word),rank:A.length,windows}));