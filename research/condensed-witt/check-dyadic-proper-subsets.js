'use strict';
const assert=require('node:assert/strict');
const sets=[[0,1,2],[0,1,3],[0,2,3],[1,2,3]];
function values(q,h,I){
  const m=1<<h, mod=x=>(x%m+m)%m;
  const roots=I.map(i=>q**i), d=roots.map(x=>x-roots[0]);
  let S=new Map([[0,d.map(()=>0)]]);
  const key=a=>a.reduce((u,x)=>u*m+x,0);
  // Enumerate raw polynomial coefficient contributions in the power basis.
  for(let j=1;j<I.length;j++){
    const T=new Map();
    for(const a of S.values())for(let c=0;c<m;c++){
      const b=a.map((x,i)=>mod(x+c*mod(d[i]**j)));
      T.set(key(b),b);
    }
    S=T;
  }
  return new Set(S.keys());
}
const v=x=>{let k=0;while(x%2===0){k++;x/=2;}return k;};
let cases=0;
for(const q of [3,5,7,9,11,15,17,31])for(let h=1;h<=5;h++){
  const m=1<<h, mod=x=>(x%m+m)%m, a=v(q-1),b=v(q+1);
  const local=sets.map(S=>values(q,h,S)), native=values(q,h,[0,1,2,3]);
  const code=(a,I)=>I.reduce((u,i)=>u*m+mod(a[i]-a[I[0]]),0);
  const pass=a=>sets.every((I,i)=>local[i].has(code(a,I)));
  let count=0;
  for(let u=0;u<m;u++)for(let v=0;v<m;v++)for(let w=0;w<m;w++)if(pass([0,u,v,w]))count++;
  assert.equal(count/native.size,2**(Math.min(h,3*a+b)-Math.min(h,2*a+b)));
  if(q===3&&h===5){
    const row=[0,0,0,16];assert(pass(row));assert(!native.has(code(row,[0,1,2,3])));
  }
  cases++;
}
console.log(cases+' raw dyadic image comparisons passed.');
