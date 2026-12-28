"use strict";
const {f, Frows, B5, provisional,Wsrc, mm}=require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const p=7,k=p+1,rows=[],choice=[];
function visit(n,m){
 if(n===k){
   let mask=0,b=0;
   for(let j=1;j<k;j++)for(let i=0;i<j;i++,b++)if(choice[i]===choice[j])mask|=1<<b;
   if(!mask)throw Error("too many singleton blocks");
   rows.push([mask,31-Math.clz32(mask&-mask)]);return;
 }
 for(let r=0;r<=Math.min(m+1,p-1);r++){
   choice[n]=r;visit(n+1,Math.max(m,r));
 }
}
choice[0]=0;visit(1,0);
eq(rows.length,4139);
let pairs=0;const codes=new Set();
for(const [a,i] of rows)for(const [b,j] of rows)if(!(a&b)){
 if(i===j)throw Error("confusable first repeat");
 pairs++;codes.add(i*28+j);
 const r=i%p-j%p,s=Math.floor(i/p)-Math.floor(j/p);
 if((r*r+s*s)%p===0)throw Error("not a residue unit");
}
eq([pairs,codes.size],[4807124,756]);
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const z=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"],names=[...tags,...z];
const U={"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59,[z[0]]:28,[z[1]]:-28};
const V={"1320":1,"2031":-2,"3021":-29172,"3210":29176,"0132":1428,"0321":-1428,[z[0]]:-17,[z[1]]:17};
const read=(a,rows)=>mm(rows,names.map(k=>[f(a[k]||0)])).map(r=>Number(r[0][0]/r[0][1]));
let cases=0;
for(let c=0;c<28;c++)for(let e=0;e<2;e++){
 const [real,imag]=[8*(c%7+e*49),8*Math.floor(c/7)];
 for(const [d,base] of [[real,U],[imag,{}]]){
   const raw=Object.fromEntries(names.map(k=>[k,(base[k]||0)+d*(V[k]||0)]));
   eq(read(raw,[...B5,...provisional,Wsrc]),Array(10).fill(0));
   eq(read(raw,Frows),[d,0,0,(base===U?-7:0)+4*d]);
   eq(tags.slice(0,6).reduce((s,k)=>s+(raw[k]||0),0),base===U?1:0);
 }
 cases++;
}
console.log(JSON.stringify({patterns:rows.length,compatibleOrderedPatternPairs:pairs,distinctOrderedResidueCodePairs:codes.size,physicalTagAndHoldChecks:cases}));
