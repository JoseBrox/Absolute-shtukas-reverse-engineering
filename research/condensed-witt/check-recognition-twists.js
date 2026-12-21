"use strict";
const L=5;
const one=()=>[1n,...Array(L).fill(0n)];
function mul(a,b){const c=Array(L+1).fill(0n);for(let i=0;i<=L;i++)for(let j=0;j<=L-i;j++)c[i+j]+=a[i]*b[j];return c;}
function inv(a){const b=one();for(let i=1;i<=L;i++)for(let j=1;j<=i;j++)b[i]-=a[j]*b[i-j];return b;}
function scale(a,c){return a.map((x,j)=>x*c**BigInt(j));}
function odd(n){let b=0;while(n%3===0){b^=1;n/=3;}return b;}
function T(a,q,n,mode,kind){
 const sign=mode===1&&odd(n)?-1n:1n;
 const xs=Array.from({length:n},(_,i)=>sign*q**BigInt(i));
 let out=kind?scale(a,xs.reduce((x,y)=>x+y,0n)):xs.reduce((x,y)=>mul(x,scale(a,y)),one());
 if(mode===2&&odd(n))out=inv(scale(out,-1n));
 return out;
}
let tests=0;
const probe=one().fill(1n),sample=[1n,2n,-3n,4n,-1n,2n],eq=(a,b)=>a.join()===b.join();
for(const q of [-1n,1n,2n,3n])for(const H of [probe,sample])for(let n=1;n<=6;n++)for(let m=1;m<=6;m++)for(let k=0;k<2;k++){
 for(const mode of [1,2]){
  if(!eq(T(T(H,q**BigInt(m),n,mode,k),q,m,mode,k),T(H,q,m*n,mode,k)))throw Error("twisted cocycle");
  if(!eq(T(H,q,2,mode,k),T(H,q,2,0,k)))throw Error("index two");
  tests++;
 }
}
for(let k=0;k<2;k++){
 const h=T(probe,1n,3,0,k),sign=T(probe,1n,3,1,k),j=T(probe,1n,3,2,k);
 if(h[1]===sign[1]||j[1]!==h[1]||j[2]===h[2])throw Error("normalization witness");
}
console.log(tests+" exact twisted composition and index-two checks");
