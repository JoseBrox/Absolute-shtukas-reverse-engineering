"use strict";
const D=5;
let count=0,nonunit=0;
for(const M of [4,6,8,9,12,25]){
 const mod=x=>(x%M+M)%M,gcd=(a,b)=>b?gcd(b,a%b):a;
 const one=()=>[1,...Array(D).fill(0)];
 function mul(a,b){const c=Array(D+1).fill(0);for(let i=0;i<=D;i++)for(let j=0;j<=D-i;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);return c;}
 function pow(q,n){let a=1;for(let i=0;i<n;i++)a=mod(a*q);return a;}
 function scale(H,c){return H.map((v,i)=>mod(v*pow(c,i)));}
 function map(H,q,n,k){
  const roots=Array.from({length:n},(_,i)=>pow(q,i)),trace=mod(roots.reduce((a,b)=>a+b,0));
  if(!trace)nonunit++;
  return k?scale(H,trace):roots.reduce((a,x)=>mul(a,scale(H,x)),one());
 }
 for(let q=1;q<M;q++)if(gcd(q,M)===1)for(let m=1;m<=5;m++)for(let n=1;n<=5;n++)for(const H of [[1,2,-3,4,0,1],one().fill(1)])for(let k=0;k<2;k++){
  if(map(map(H,pow(q,m),n,k),q,m,k).join()!==map(H,q,m*n,k).join())throw Error("line composition");
  count++;
 }
}
if(!nonunit)throw Error("no degenerate traces");
console.log(count+" line-element comparisons with degenerate traces included");
