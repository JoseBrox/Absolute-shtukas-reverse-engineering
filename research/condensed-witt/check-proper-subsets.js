'use strict';
const assert=require('node:assert/strict');
const subsets=(n,r,i=0)=>r===0?[[]]:Array.from({length:n-i},(_,j)=>i+j).flatMap(j=>subsets(n,r-1,j+1).map(s=>[j,...s]));
let tests=0;
for(const [p,n,H] of [[5,4,3],[7,5,2]])for(let h=1;h<=H;h++){
  const m=p**h,q=p+1,mod=x=>((x%m)+m)%m;
  const z=Array.from({length:n},(_,i)=>q**i),u=z.map(x=>(x-1)/p);
  const products=(vectors,limits,step=0,start=Array(n).fill(0),out=[])=>{
    if(step===vectors.length){out.push(start);return out;}
    for(let i=0;i<limits[step];i++)products(vectors,limits,step+1,start.map((x,j)=>mod(x+vectors[step][j]*i)),out);
    return out;
  };
  for(let r=2;r<=n;r++){
    const raw=subsets(n,r).map(I=>{
      const origin=z[I[0]];
      // Center each local tuple at its own first coordinate; enumerate powers of z-origin.
      const V=Array.from({length:r-1},(_,j)=>I.map(i=>mod((z[i]-origin)**(j+1))));
      const local=V.reduce((A,v,j)=>A.flatMap(row=>Array.from({length:p**Math.max(h-j-1,0)},(_,c)=>row.map((x,i)=>mod(x+c*v[i])))),[I.map(()=>0)]);
      return[I,new Set(local.map(a=>a.join(',')))];
    });
    const V=Array.from({length:n-1},(_,j)=>u.map(x=>mod(p**Math.min(j+1,r-1)*x**(j+1))));
    const candidates=products(V,V.map((_,j)=>p**Math.max(h-Math.min(j+1,r-1),0)));
    const accepts=a=>raw.every(([I,S])=>S.has(I.map(i=>mod(a[i]-a[I[0]])).join(',')));
    for(const a of candidates){assert(accepts(a));tests++;}
    // To establish the reverse implication without enumerating every ambient vector,
    // evaluate each accepted tuple in the constraints for the first r-1 nodes
    // and each later node. After the prefix, each remaining coordinate independently
    // has exactly the number of continuations tested here.
    const prefix=raw.filter(([I])=>I.slice(0,r-1).every((j,k)=>j===k));
    const rawCount=[...prefix[0][1]].length*(p**Math.max(h-r+1,0))**(prefix.length-1);
    for(const [,S] of prefix){
      const counts=new Map();
      for(const key of S){const a=key.split(',');a.pop();const b=a.join(',');counts.set(b,(counts.get(b)||0)+1);}
      for(const c of counts.values())assert.equal(c,p**Math.max(h-r+1,0));
    }
    assert.equal(new Set(candidates.map(a=>a.join(','))).size,rawCount);
    if(p===5&&h===3)assert.equal(accepts([0,0,0,25]),r!==4);
  }
}
console.log(tests+' exact centered-tuple checks passed.');
