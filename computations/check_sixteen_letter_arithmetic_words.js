"use strict";

const assert=(x,m)=>{if(!x)throw Error(m);};
const range=n=>Array.from({length:n},(_,i)=>i);
const comb=(A,k)=>k===0?[[]]:A.flatMap((x,i)=>comb(A.slice(i+1),k-1).map(z=>[x,...z]));
const det=A=>A.length===1?A[0][0]:A[0].reduce((s,x,i)=>s+(-1)**i*x*det(A.slice(1).map(r=>r.filter((_,j)=>i!==j))),0);
const axes=[[1,0],[0,1],[1,1]];
const C=axes.flatMap(a=>axes.map(b=>a.flatMap(x=>b.map(y=>x*y))));
const counts=range(4).map(n=>{
 let units=0; const d=n+1;
 for(const R of comb(range(4),d))for(const K of comb(range(9),d)){
  const q=Math.abs(det(R.map(i=>K.map(j=>C[j][i]))));
  assert(q<=1,"nonunit dictionary minor"); units+=q;
 }
 return units;
});
assert(counts.join()==="16,78,144,81","minor counts");
let modularChecks=0;
for(const n of [1,2,3,4,5,12,25])for(const p of [2,3,5,7])for(const h of [1,2]){
 const m=p**h;
 const val=x=>{let v=0;while(x%p===0){x/=p;v++;}return v;};
 const image=new Set;
 for(let a=0;a<m;a++)for(let b=0;b<m;b++)image.add((n*a%m)*m+((b-a+m)%m));
 assert(image.size===p**(2*h-Math.min(h,val(n))),"final index");
 modularChecks++;
}
console.log(JSON.stringify({unitMinors:counts,modularChecks}));
