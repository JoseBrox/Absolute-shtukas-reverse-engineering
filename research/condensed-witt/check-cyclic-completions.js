"use strict";
let a=0,b=0;
for(const p of [2n,3n,5n,7n])for(let r=0;r<=4;r++){
 const N=Number(p**BigInt(r));
 const c=[1n];for(let i=1;i<=N;i++)c.push(c.at(-1)*BigInt(N-i+1)/BigInt(i));
 for(let h=1;h<=4;h++){
  const M=p**BigInt(h);
  for(let j=1;j<N;j++){
   let v=0,k=BigInt(j);while(k%p===0n){k/=p;v++;}
   if(c[j]%(p**BigInt(Math.max(0,r-v))))throw Error("low coefficients");
   if(r-v>=h&&c[j]%M)throw Error("depth");
   a++;
  }
  if(r<=2){
   let v=Array(N).fill(0n);v[0]=1n;
   for(let j=0;j<h*N;j++){const top=v.at(-1);v=[0n,...v.slice(0,-1)].map((z,i)=>(z-(i?c[i]:0n)*top)%M);}
   if(v.some(Boolean))throw Error("reverse inclusion");b++;
  }
 }
}
console.log(a+" coefficient bounds and "+b+" direct quotient nilpotence checks");
