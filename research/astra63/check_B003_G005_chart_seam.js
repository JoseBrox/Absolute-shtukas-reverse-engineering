"use strict";
const assert=require("node:assert/strict");let tuples=0,strict=0;
for(const p of [2,3])for(let s=0;s<3;s++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++){
 const h=[s,a,b,c], largest=[a,b,c].sort((x,y)=>y-x)[1];let different=false;
 for(let x=0;x<p**s;x++)for(let y=0;y<p**a;y++)for(let z=0;z<p**b;z++)for(let w=0;w<p**c;w++){
   const v=[x,y,z,w];
   const agree=(i,j)=>(v[i]-v[j])%p**Math.min(h[i],h[j])===0;
   const pair=[1,2,3].every(i=>agree(0,i));
   const common=pair&&agree(1,2)&&agree(1,3)&&agree(2,3);
   if(pair&&!common)different=true;
   ++tuples;
 }
 assert.equal(different,largest>s);
 // Enumerate a common diagonal after physical clipping, then ask for
 // zero outside; compare the number of observable inside residues.
 for(let mask=1;mask<15;mask++){
   const inside=Math.max(...h.filter((_,i)=>mask>>i&1));
   const outside=Math.max(...h.filter((_,i)=>!(mask>>i&1)));
   const seen=new Set();
   for(let u=0;u<p**Math.max(inside,outside);u++)
     if(u%p**outside===0)seen.add(u%p**inside);
   assert.equal(seen.size,p**Math.max(0,inside-outside));++strict;
 }
}
console.log({tuples,strict});
