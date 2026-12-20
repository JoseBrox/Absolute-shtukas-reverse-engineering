#!/usr/bin/env node
"use strict";
function check8a(){
 let ncase=0,projections=0,peak=0n;
 const mul=(a,b)=>a*b, abs=a=>a<0n?-a:a,count=x=>x.toString(2).replaceAll("0","").length;
 for(let a=1;a<=5;a++)for(let r=1;r<=5;r++)for(let h=1;h<=r;h++){
 const k=a+1, q=2n**BigInt(a), qs=q**BigInt(h), m=[1n,1n,...Array.from({length:a-1},(_,j)=>2n**BigInt(j+1))],N=k**r, ds=j=>Array.from({length:r},(_,i)=>Math.floor(j/k**i)%k);
 const d=Array.from({length:N},(_,j)=>ds(j));let t=BigInt((a+r)*23+h)*(h%2?-1n:1n);
 const D=d.map(z=>{
 let w=0n;
 for(let mask=0;mask<2**r;mask++)if(count(mask)>=h){
 w+=z.reduce((v,j,i)=>v*((mask>>>i)&1?(j===0?q:0n):(j===0?1n-q:1n)),t);
 }
 if(w%qs!==0n)throw Error("integrality of W0");return w-t;
 });
 function tensorAxis(v,fn,axis){const step=k**axis,out=v.slice();for(let j=0;j<N;j++)if(d[j][axis]===0){const y=fn(Array.from({length:k},(_,i)=>v[j+i*step]));for(let i=0;i<k;i++)out[j+i*step]=y[i];}return out;}
 function inv(x){let c=Array(k).fill(0n);for(let i=a;i>=2;i--)c[i]=2n*(c[i+1]??0n)-x[i];c[1]=x[1]-2n*(c[2]??0n);c[0]=x[0]+c[1];return c;}
 function bas(c){let x=Array(k).fill(0n);x[0]=c[0]-c[1];x[1]=c[1]+2n*(c[2]??0n);for(let i=2;i<=a;i++)x[i]=-c[i]+2n*(c[i+1]??0n);return x;}
 let C=D;for(let i=0;i<r;i++)C=tensorAxis(C,inv,i);
 if(C.some((x,j)=>x&&d[j].filter(Boolean).length<r-h+1))throw Error("kernel support");
 let M=C.map(x=>x-qs*((x>=0n?x+qs/2n:x-qs/2n)/qs));
 for(let i=0;i<r;i++)M=tensorAxis(M,bas,i);
 if(M.some(x=>(x+t)%qs!==0n||2n*abs(x)>3n**BigInt(r)*qs))throw Error("integrality or error");
 for(let mask=0;mask<2**r;mask++)if(count(mask)===h){
  let sums=new Map();for(let j=0;j<N;j++){let bad=1n, key="";for(let i=0;i<r;i++)if((mask>>>i)&1)bad*=m[d[j][i]];else key+=d[j][i]+",";sums.set(key,(sums.get(key)??0n)+M[j]*bad);}
  for(let z of sums.values())if(z!==0n)throw Error("conditional mean");
  projections+=sums.size;
 }
 ncase++;peak=BigInt(Math.max(Number(peak),N));
 }
 return {ncase,projections,largestTable:Number(peak)};
}
console.log(JSON.stringify(check8a()));
