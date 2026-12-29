"use strict";
const W=4,mod=x=>(x%W+W)%W,bit=[0,1],w=[0,1,2,3],word=w.flatMap(a=>w.map(b=>[a,b]));
const assert=(ok,label)=>{if(!ok)throw Error(label);};
const perm=(x,z)=>((z[0]+z[1])&1)?((x&1)<<1)|(x>>1):x;
let rows=0,trials=0;
for(const d of bit) for(const p of bit)for(const e of bit){
 const h=bit.reduce((s,r)=>s+(-1)**(d*r+e*r),0);
 assert(h===2*(+(d===e)),"anchor inverse Walsh");
 const a=d^p;
 for(const r of bit)assert((-1)**(a*r)===(-1)**(d*r+p*r),"single raw lower phase");
 rows++;
 for(const t of word)for(const u of word)for(const j of word){
  const tp=p?[t[1],t[0]]:t;
  assert(tp[a]===t[d],"no hidden positive input component obtained by swap");
  const z=tp.map((x,i)=>mod(x-j[i])),y=u.map(x=>perm(x,z));
  const live=mod(t[d]-j[a]),packed=[...z];packed[a]=live; // other component is carried from the origin
  assert(packed.join()===z.join(),"actual live name reconstruction");
  const omega=y.map((x,i)=>mod(x-tp[i]));
  assert(perm(u[a],packed)===mod(tp[a]+omega[a]),"live output translation");
  assert(j.every((x,i)=>x===mod(y[i]-omega[i]-z[i])),"inverse word message per literal cast");
  trials++;
 }
}
for(const r of bit)for(const s of bit)
 assert(bit.reduce((acc,a)=>acc+(-1)**(a*(r+s)),0)===2*(+(r===s)),"one Walsh erasure");
console.log(JSON.stringify({rowChecks:rows,wordTrials:trials,oneWalshSum:true}));
