"use strict";
function choose(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x;}
function exactQ(n,k,q){
 if(k===0||k===n)return 1n;
 return exactQ(n-1,k-1,q)+q**BigInt(k)*exactQ(n-1,k,q);
}
let orbit=0,divisors=0;
for(const q of [-3n,-2n,-1n,1n,2n,3n,4n])for(let n=1;n<=9;n++){
 const c=[0n];for(let j=1;j<=n;j++)c.push(q*c[j-1]+1n);
 let v=Array.from({length:n},(_,i)=>BigInt(!i));
 for(let j=0;j<n;j++){
  if(v.some((a,i)=>a!==c[j]**BigInt(i)))throw Error("divided orbit");
  v=v.map((_,i)=>v.slice(0,i+1).reduce((s,a,k)=>s+a*q**BigInt(k)*choose(i,k),0n));orbit++;
 }
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
  let a=1n,b=1n;
  for(let k=0;k<j;k++){a*=c[i]-c[k];b*=c[j]-c[k];}
  if(a!==b*exactQ(i,j,q))throw Error("Newton comparison");divisors++;
 }
}
console.log(orbit+" divided orbit columns and "+divisors+" exact Newton entries");
