"use strict";
const {f, Frows, B5, provisional,Wsrc, mm}=require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const z=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"],names=[...tags,...z];
const U={"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59,[z[0]]:28,[z[1]]:-28};
const V={"1320":1,"2031":-2,"3021":-29172,"3210":29176,"0132":1428,"0321":-1428,[z[0]]:-17,[z[1]]:17};
const read=(a,rows)=>mm(rows,names.map(k=>[f(a[k]||0)])).map(r=>Number(r[0][0]/r[0][1]));
const mod=(a,n)=>(a%n+n)%n;
const N=343;
for(let a=0;a<N;a++)for(let d=0;d<N;d++){
 const b=mod((d+7*a)*86,N);
 if(mod(-7*a+4*b,N)!==d)throw Error("wrong native uniform lift");
}
const H=chi=>[7,mod(chi-7,N)];
const H0=H(-7),H1=H(42);
eq(H0,[7,329]);eq(H1,[7,35]);eq(H1.map((x,i)=>mod(x-H0[i],N)),[0,49]);
eq(H0.map(x=>x%49),H1.map(x=>x%49));
for(const [x,y] of [H0,H1])for(const [a,d] of [[1,x],[0,y]]){
 const b=mod((d+7*a)*86,N);
 const r=Object.fromEntries(names.map(k=>[k,a*(U[k]||0)+b*(V[k]||0)]));
 eq(read(r,[...B5,...provisional,Wsrc]),Array(10).fill(0));
 const [c,A,B,D]=read(r,Frows);
 eq([A,B,4*c-2*A+B-D,mod(D,N)],[0,0,7*a,d]);
 eq(tags.slice(0,6).reduce((s,k)=>s+(r[k]||0),0),a);
}
let overlap=0;
for(let x=0;x<N;x++)for(let y=0;y<N;y++){
 if(mod(49*x,N)===0&&mod(49*y,N)===0)overlap++;
}
eq(overlap,49**2);
const second=[1,2],third=[0,1]; // Frobenius of 1−2i modulo 7, double Frobenius of i.
eq(second,[1,mod(-2*6,7)]);
eq(third,[0,mod(6*6,7)]);
console.log(JSON.stringify({uniformNativePairs:N*N,overlayAtDepthThreeF49:overlap,secondWittOfFirst:second,thirdWittDifference:third}));

function power(x,n,m){
 const mul=([a,b],[c,d])=>[mod(a*c-b*d,m),mod(a*d+b*c,m)];
 let y=[1,0];for(let j=0;j<n;j++)y=mul(y,x);return y;
}
function witt(x){
 let R=x.slice(), ds=[];
 for(let j=0;j<3;j++){
  const h=3-j,m=7**h,a=R.map(v=>mod(v,7));
  ds.push(power(a,7**j,7));
  const tau=power(a,49**(h-1),m);
  R=R.map((v,i)=>mod(v-tau[i],m)/7);
 }
 return ds;
}
eq(witt(H0),[[0,0],[1,2],[3,2]]);
eq(witt(H1),[[0,0],[1,2],[3,3]]);
