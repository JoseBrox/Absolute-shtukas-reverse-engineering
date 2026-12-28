"use strict";
const {f, Frows, B5, provisional,Wsrc, mm, show}=require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const z=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"];
const names=[...tags,...z];
const U={"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59,[z[0]]:28,[z[1]]:-28};
const V={"1320":1,"2031":-2,"3021":-29172,"3210":29176,"0132":1428,"0321":-1428,[z[0]]:-17,[z[1]]:17};
const read=(a,rows)=>mm(rows,names.map(k=>[f(a[k]||0)])).map(r=>Number(r[0][0]/r[0][1]));
const X=a=>ids.map(i=>tags.reduce((s,t)=>s+(+t[0]===i?(a[t]||0):0),0));
for(const [v,x,y] of [[U,[1,-2,4,-8],[0,0,0,-7]],[V,[0,1,-2,4],[1,0,0,4]]]){
 eq(X(v),x);eq(read(v,Frows),y);eq(read(v,[...B5,...provisional,Wsrc]),Array(10).fill(0));
}
let count=0,fact=1;
for(let j=1;j<=6;j++){
 fact*=j;
 for(const c of [0,.25,.5,.75,1]){
  const m=c===0?j:Math.max(2,Math.floor(c*fact));
  const t=2n**BigInt(j)*7n**BigInt(m),delta=4n*t;
  const rawMoved=names.map(k=>BigInt(U[k]||0)+t*BigInt(V[k]||0));
  for (const [p,e] of [[2,j],[7,m]]){
   const cutoff=BigInt(p)**BigInt(e);
   if(!rawMoved.every((u,i)=>(u-BigInt(U[names[i]]||0))%cutoff===0n))throw Error("cap drift");
  }
  if(delta%7n**BigInt(m)!==0n||delta%7n**BigInt(m+1)===0n)throw Error("wrong clock");
  count++;
 }
}
let rees=0;
for(let h=1;h<=12;h++)for(let m=0;m<=20;m++)for(const n of [30,60,120]){
 const clamp=x=>Math.max(0,Math.min(x,n));
 let numer=0;
 for(let a=0;a<=n+h;a++)numer+=clamp(a)-Math.max(clamp(a-h),clamp(a)-m,0);
 if(Math.abs(numer-n*Math.min(h,m))>2*h*h)throw Error("wrong boundary bound");
 rees++;
}
console.log(JSON.stringify({testedPencilCases:count,finiteReesChecks:rees}));
