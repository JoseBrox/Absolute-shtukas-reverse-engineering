"use strict";
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function det(M){
 if(!M.length)return 1n;
 return M[0].reduce((r,x,j)=>r+(j%2?-x:x)*det(M.slice(1).map(a=>a.filter((_,k)=>k!==j))),0n);
}
const combos=(n,k,from=0)=>k===0?[[]]:Array.from({length:Math.max(0,n-from-k+1)},(_,i)=>from+i).flatMap(i=>combos(n,k-1,i+1).map(z=>[i,...z]));
const abs=a=>a<0n?-a:a;
const kron=(a,b)=>a.flatMap(r=>b.map(s=>r.flatMap(x=>s.map(y=>x*y))));
function smith4(A){
 let old=1n,out=[];
 for(let k=1;k<=4;k++){
  const cs=combos(4,k);let z=0n;
  for(const I of cs)for(const J of cs)z=gcd(z,det(I.map(i=>J.map(j=>A[i][j]))));
  out.push(z/old);old=z;
 }
 return out;
}
let checks=0;
for(const p of [2n,3n,11n])for(let s=1n;s<=3n;s++){
 const a=p**s,B=[[1n,1n],[0n,a]], xx=smith4(kron(B,B));
 eq(xx.map(String),[1n,a,a,a*a].map(String));
 const fill=q=>[[1n,0n,1n,0n],[0n,0n,0n,1n],[0n,1n,1n,0n],[0n,q,0n,1n]];
 eq(abs(det(fill(a))).toString(),String(a));
 eq(abs(det([[1n,0n,1n,0n],[0n,0n,0n,1n],[0n,0n,1n,0n],[0n,1n,0n,1n]])).toString(),"1");
 const ord=m=>{let e=0n;while(m%p===0n){e++;m/=p;}return e;};
 for(let h=1n;h<=6n;h++){
  const min=(x,y)=>x<y?x:y;
  eq(String(xx.reduce((r,x)=>r+min(ord(x),h),0n)),String(2n*min(s,h)+min(2n*s,h)));
  checks++;
 }
}
for(let n=1;n<=12;n++){
 let s=0;for(let mask=0;mask<2**n;mask++)for(let i=0;i<n;i++)s+=(mask>>i)&1;
 eq(s,n*2**(n-1));
}
console.log(JSON.stringify({sameColumnDefectCases:9,cappedTensorChecks:checks,haarPowerMaskChecks:12}));
