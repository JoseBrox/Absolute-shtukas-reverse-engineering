"use strict";
let tested=0;
for(let h=1;h<=4;h++){
 const M=2**h,r=x=>(x%M+M)%M;
 // x^2+x+1=0 in the unramified quadratic ring.
 const mul=([a,b],[c,d])=>[r(a*c-b*d),r(a*d+b*c-b*d)];
 const sig=([a,b])=>[r(a-b),r(-b)],key=x=>x.join(",");
 const U=[];for(let a=0;a<M;a++)for(let b=0;b<M;b++)if(a%2||b%2)U.push([a,b]);
 const N=new Set(),K=new Set(),B=new Set(),I=new Map;
 for(const x of U){
  const [n,c]=mul(x,sig(x));if(c||n%2!==1)throw Error("norm");N.add(n);if(n===1)K.add(key(x));
  const v=U.find(y=>key(mul(y,x))==="1,0");if(!v)throw Error("inverse");I.set(key(x),v);
 }
 for(const x of U)B.add(key(mul(sig(x),I.get(key(x)))));
 if(N.size!==M/2||K.size!==B.size||[...K].some(x=>!B.has(x)))throw Error("finite-depth classification");
 tested+=U.length;
}
// In F_7[b]/(b^3-2), b^12=2^4, so the frame b^2 sends a=2 to a=4.
if([0,1,2,3,4,5,6].some(x=>(x*x*x-2)%7===0)||2**4%7!==2||2**3%7!==1||4**3%7!==1||(2*2)%7!==4)throw Error("odd-prime witness");
console.log(tested+" unramified units and the exact odd-prime reciprocal witness");
