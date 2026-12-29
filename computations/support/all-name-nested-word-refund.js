"use strict";
const D=4,mod=x=>(x%D+D)%D,ids=[0,1,2,3],vec=ids.flatMap(a=>ids.map(b=>[a,b]));
const assert=(ok,label)=>{if(!ok)throw Error(label);};
function image(x,z){return (z&1)===0?x:((x&1)<<1)|(x>>1);}
function retains(u,z){
 const other=z^1; // Genuine two-name prefix bin in the toy (id,swap,id,swap) menu.
 return image(u,z)!==image(u,other);
}
let passes=0,rejects=0,targetCounts=0;
for(const U of vec)for(let mask=0;mask<4;mask++){
 const perTarget=new Map(),outputs=new Set();
 for(const t of vec)for(const j of vec){
  const z=[null,null],y=[0,0],omega=[0,0];let ok=true;
  for(let l=0;l<2;l++){
   if(mask>>l&1){
    z[l]=mod(t[l]-j[l]);y[l]=image(U[l],z[l]);ok&&=retains(U[l],z[l]);
    omega[l]=mod(y[l]-t[l]);
   } else {y[l]=mod(t[l]-j[l]);omega[l]=mod(-j[l]);}
  }
  if(!ok){rejects++;continue;}
  const target=JSON.stringify([y,z]),w=omega.join(",");passes++;
  assert(!outputs.has(target+j.join(",")),"target coefficient repeated");
  outputs.add(target+j.join(","));
  for(let l=0;l<2;l++){
   assert(mod(t[l]+omega[l])===y[l],"actual lower shift");
   assert(j[l]===(z[l]===null?mod(-omega[l]):mod(y[l]-omega[l]-z[l])),"literal inverse message");
  }
  if(!perTarget.has(target))perTarget.set(target,new Set());
  const s=perTarget.get(target);assert(!s.has(w),"non-bijective word symbol");s.add(w);
 }
 const fs=[0,1].map(l=>(mask>>l&1)?ids.filter(z=>retains(U[l],z)).length:D);
 assert(perTarget.size===fs[0]*fs[1],"all original target names, not one-name");
 for(const s of perTarget.values())assert(s.size===D*D,"every independent word message");
 targetCounts+=perTarget.size;
}
console.log(JSON.stringify({passes,rejects,targetCounts}));
