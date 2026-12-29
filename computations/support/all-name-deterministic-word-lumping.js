"use strict";
const assert=(x,s)=>{if(!x)throw Error(s);};
const words=["00","01","10","11"],names=words;
const image=(x,z)=>z[1]==="0"?x:x[1]+x[0];
const entries=[];
for(const u of words)for(const z of names){
 const v=image(u,z);
 const good=names.filter(e=>e[0]===z[0]&&image(u,e)===v);
 if(good.length===1)entries.push([u,v,z].join("/"));
}
const copies=[];
for(const x of words)for(const v of words){
 if(v==="00"||v==="11")continue;
 const u=x[0]==="0"?"01":"10",z=x[1]+(u===v?"0":"1");
 // Each copy reads the same literal raw x,v, so this output repeats.
 const o=[u,v,z].join("/");
 assert(!copies.includes(o),"no duplicate coefficient");
 copies.push(o);
}
assert(entries.length===8 && entries.sort().join(",")===copies.sort().join(","),"exact old retained name table");
console.log(JSON.stringify({retained:entries,rawPreimageCount:copies.length,extraNameTape:1}));
