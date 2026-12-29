'use strict';
const mod=(a,p)=>(a%p+p)%p;
function check(v,label){if(!v)throw new Error(label);}
for(const p of [7,11,19,23]){
 const mid=(p-1)/2;
 const ordinary=x=>mod(x,p),balanced=x=>mod(x+mid,p)-mid;
 const encode=(coeff,n,lift)=>mod(coeff.slice(0,n).reduceRight((a,b)=>a*p+lift(b),0),p**n);
 const B=[24,26,9,1],A=[0,12,7,1]; // coefficients of f(4+X) for f=T(T−1)(T−2), T(T−1)(T−4)
 const expected=[[p,p,p,p],[1,p,p,p]];
 const count=[B,A].map((r,k)=>Array.from({length:4},(_,j)=>{
  const n=j+1,images=[ordinary,balanced].map(lift=>new Set(Array.from({length:p},(_,t)=>encode(r.map(a=>a*t),n,lift))));
  for(const z of images)check(z.size===expected[k][j],'literal native prefix cardinal');
  return images[0].size*images[1].size;
 }));
 const n2=new Set(Array.from({length:p},(_,t)=>encode(B.map(a=>a*t),2,ordinary)));
 const y=[...n2].find(x=>x%p===1);
 check(y!==undefined&&!n2.has(p*y%(p*p)),'pointwise conditional fibre nonadditive');
 console.log(JSON.stringify({p,conditional:count,ordinaryGraphWitness:y}));
}
