
"use strict";
const A=(q,s)=>{if(!q)throw Error(s);};
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
const vp=(u,p)=>{if(!u)return Infinity;let r=0;while(u%p===0n){u/=p;r++;}return r;};
const abs=x=>x<0n?-x:x;
function ring(p,h){
 const mod=p**BigInt(h),q=x=>(x%mod+mod)%mod;
 const a=([x,d],[y,e])=>[q(x+y),q(d+e)], n=([x,d])=>[q(-x),q(-d)];
 const m=([x,d],[y,e])=>[q(x*y),q(x*e+d*y)];
 const power=(x,n)=>{let r=[1n,0n];while(n){if(n%2)r=m(r,x);x=m(x,x);n=Math.floor(n/2);}return r;};
 return {a,n,m,power,mod,q};
}
function at(p,m,h){
 const J=ring(p,h),P=J.power([p,-1n],m),ordinary=J.power([p,0n],m);
 const D=J.a(ordinary,J.n(P));
 A(D[0]===0n&&D[1]===J.q(BigInt(m)*p**BigInt(m-1)),"actual marked first conormal");
 return {first:ordinary[0],conormal:D[1],mod:J.mod};
}
const info=[];
for(const pp of [2,3,5]){
 const p=BigInt(pp),lo=pp*pp-1,hi=lo+1,e=pp===2?2:1, entries=[];
 for(const m of [lo,hi]){
  const ordinary=p**BigInt(m),D=BigInt(m)*p**BigInt(m-1),vpD=vp(D,p), norm=BigInt(m),r=vp(norm,p);
  const pivot=gcd(ordinary,D), fixed=gcd(p**BigInt(lo),D);
  A(vpD===m-1+r&&vp(pivot,p)===m-1+Math.min(1,r),"valuation and clipping");
  A(gcd(p,norm)===pivot/p**BigInt(m-1),"marked grade comparison");
  for(let h=1;h<=m+r+2;h++){
   const C=at(p,m,h);
   A((C.first!==0n)===(h>m)&&(C.conormal!==0n)===(h>vpD),"first raw visible layer");
   A((norm%C.mod!==0n)===(h>r)&&(pivot%C.mod!==0n)===(h>vp(pivot,p)),"normalized and cleared layers");
  }
  entries.push({m,r,jet:String(D),vJet:vpD,firstRawJet:vpD+1,firstNormalizedJet:r+1,
   firstRawPivot:vp(pivot,p)+1,firstFixedShiftPivot:vp(fixed,p)+1,
   firstUniformizerDepthForJet:e*vpD+1,firstUniformizerDepthForPivot:e*vp(pivot,p)+1});
 }
 const c=at(p,lo,lo),d=at(p,hi,lo);
 A(c.first===0n&&d.first===0n&&c.conormal!==0n&&d.conormal===0n,"common zeroth depth and incompatible jets");
 A(gcd(p,gcd(BigInt(lo),BigInt(hi)))===1n,"unmarked combined cone erases second mark");
 // Split lift P^m and actual p^m have same evaluation, but subtracting the marked bracket yields distinct classes.
 A(gcd(p**BigInt(lo),0n)!==gcd(p**BigInt(lo),BigInt(lo)*p**BigInt(lo-1)),"same m different actual lift");
 info.push({p:pp,e,commonDepth:lo,entries});
}
const addG=([a,b],[c,d])=>[a+c,b+d], negG=([a,b])=>[-a,-b];
const mulG=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const zG=([a,b])=>a===0n&&b===0n;
const I=[0n,1n],pi=[1n,1n],AA=addG([1n,0n],negG(pi));  // A(π)=1−π=−i
const gg=mulG(pi,addG(mulG([2n,0n],pi),[-2n,0n]));
A(zG(addG(gg,mulG([2n,0n],mulG(AA,pi)))),"Gaussian h=π and g=−2 A h");
A(zG(addG(mulG(pi,pi),negG(mulG([2n,0n],I)))),"π²=2i");
console.log({examples:info,gaussian2:{pi:"1+i",A:"-i",h:"1+i",g:"-2+2i"}});
