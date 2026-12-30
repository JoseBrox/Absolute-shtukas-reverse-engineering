"use strict";
// Exact branch/cap replay; all counts on original aggregate coordinates.
function exactOverlap(){
const assert=(p,s)=>{if(!p)throw Error(s);}, mod=(x,m)=>((x%m)+m)%m, key=(a,b)=>a+","+b;
const counts=[];
for(const m of [2,3,4,5,7,8,9,16,32,64,128,256]){
 const pp=new Set(),mp=new Set(),coarse=new Set(),rawFirst=new Set(),integralFirst=new Set(),metric=new Set();
 for(let delta=0;delta<m;delta++)for(let z=0;z<m;z++){
  const k=key(mod(2*delta,m),z);
  if(delta===0)pp.add(k);
  if(mod(delta-2*z,m)===0)mp.add(k);
  if(delta===0&&mod(2*z,m)===0)rawFirst.add(k);
  if(delta===0&&z===0)integralFirst.add(k);
  if(mod(delta*(delta-2*z),m)===0)metric.add(k);
 }
 for(const k of pp)if(mp.has(k))coarse.add(k);
 const h=Math.log2(m);
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 assert(integralFirst.size===1&&rawFirst.size===gcd(m,2)&&coarse.size===gcd(m,4),"three exact overlap images");
 const is2=Number.isInteger(h);
 if(is2&&h>=2)assert(metric.size===h*2**(h-1)&&new Set([...pp,...mp]).size===2*m-4,"finite metric impostors");
 counts.push({m,baseFixed:[integralFirst.size,rawFirst.size,coarse.size],finiteMetricZeros:metric.size,linearBranches:new Set([...pp,...mp]).size});
}
const a=4,z=0;
assert(mod(a*(a-2*z),16)===0&&mod(2*a,16)!==0&&mod(2*a-4*z,16)!==0,"actual mod16 hostile mark");
const cp392=[];
for(const [p,max] of [[2,5],[3,4],[5,3],[7,3]])for(let dz=1;dz<=max;dz++)for(let ds=1;ds<=max;ds++)for(let dt=1;dt<=max;dt++){
 const m=p**dt, canLow=mod(p**ds,m)===0, canZ=mod(2*p**dz,m)===0;
 assert(canLow===(dt<=ds)&&((canLow&&canZ)===(dt<=ds&&dt<=dz+(p===2?1:0))),"typed clipped transport");
 cp392.push([p,dz,ds,dt]);
}
return {counts,cp392DepthChecks:cp392.length};
}
console.log(JSON.stringify(exactOverlap(), null, 2));
