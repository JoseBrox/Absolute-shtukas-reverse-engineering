"use strict";
const {f, Frows, B5, provisional,Wsrc, mm}=require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const z=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"],names=[...tags,...z];
const U={"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59,[z[0]]:28,[z[1]]:-28};
const V={"1320":1,"2031":-2,"3021":-29172,"3210":29176,"0132":1428,"0321":-1428,[z[0]]:-17,[z[1]]:17};
const read=(a,rows)=>mm(rows,names.map(k=>[f(a[k]||0)])).map(r=>Number(r[0][0]/r[0][1]));
const p=7,a=Array.from({length:p},(_,i)=>i-3),hist=Array(13).fill(0);
let xx=0,yy=0,xy=0,check=0;
for(let i=0;i<p;i++)for(let j=0;j<p;j++){
 hist[a[i]+a[j]+6]++;xx+=a[i]**2;yy+=a[j]**2;xy+=a[i]*a[j];
 if(i>=j)continue;
 const delta=(j-i)*196, raw=Object.fromEntries(names.map(k=>[k,(U[k]||0)+delta*(V[k]||0)]));
 eq(read(raw,[...B5,...provisional,Wsrc]),Array(10).fill(0));
 const [c,aa,b,d]=read(raw,Frows);
 eq([c,aa,b,d],[delta,0,0,-7+4*delta]);eq(4*c-2*aa+b-d,7);
 if(c%343===0||!names.every(k=>(raw[k]-(U[k]||0))%196===0))throw Error("wrong native depth");
 check++;
}
eq([xx,yy,xy,check],[196,196,0,21]);
eq(hist,[1,2,3,4,5,6,7,6,5,4,3,2,1]);
const num=Array(7).fill(0).map((_,t)=>{
 let s=0;for(let i=0;i<p;i++)for(let j=i+1;j<p;j++)s+=(a[j]-a[i])*Math.min(a[j]-a[i],t);return s;
});
eq(num,[0,56,106,146,174,190,196]);
console.log(JSON.stringify({signedIgVarianceNumerator:xx,unionHist:hist,contactGainNumerators:num,checkedNativeSlopes:check}));
