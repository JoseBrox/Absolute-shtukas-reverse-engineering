"use strict";

const assert=(x,m)=>{if(!x)throw Error(m)};
const comb=(xs,k)=>k===0?[[]]:xs.flatMap((x,i)=>comb(xs.slice(i+1),k-1).map(z=>[x,...z]));
const labels=Array.from({length:15},(_,i)=>i+1);
const T=comb(labels,3).filter(([a,b,c])=>(a^b^c)===0);
const points=[0,1,2,4,8], edges=comb(points,2), E=Object.fromEntries(edges.map(([a,b])=>[a^b,[a,b]]));
const spec=T.map(t=>comb(labels.filter(l=>!t.includes(l)),2).filter(([a,b])=>!t.includes(a^b)));
const pairs=comb(T,2).filter(([a,b])=>a.every(x=>!b.includes(x)));
const spread=[];for(const [a,b] of pairs){const tail=T.filter(t=>t.every(x=>!a.includes(x)&&!b.includes(x)));const tail2=comb(tail,3).find(y=>new Set(y.flat()).size===9);if(tail2){spread.push(a,b,...tail2);break;}}
const grp=l=>spread.findIndex(t=>t.includes(l));
const isT=t=>t.every(l=>E[l])&&new Set(t.flatMap(l=>E[l])).size===3;

const C=(n,k)=>n<0||k<0||k>n?0:k===0?1:C(n-1,k)+C(n-1,k-1);
const mask=ls=>ls.reduce((v,l)=>v|(1<<(l-1)),0);
function fillMasks(active){
 const spare=labels.filter(l=>!(active&(1<<(l-1))));
 return Array.from({length:1<<spare.length},(_,i)=>mask(spare.filter((_,k)=>i>>k&1)));
}
function minR(active,list){
 let min=Infinity;
 for(const x of fillMasks(active)){
  let r=0;
  for(const [lo,hi,low,high] of list)r+=(!(x&lo)&&(x&hi)===hi?low:0)+(!(x&hi)&&(x&lo)===lo?high:0);
  min=Math.min(min,r);
 }
 return min;
}
const checks=[];
for(let j=1;j<=5;j++){
 let best=Infinity;
 for(const activeGroups of comb([0,1,2,3,4],j)){
 const active=mask(activeGroups.flatMap(i=>spread[i])),d=2**j;
 const pairs0=pairs.filter(([a,b])=>![a,b].some(t=>spread.indexOf(t)>=0&&activeGroups.includes(spread.indexOf(t))));
 const list=pairs0.map(([a,b])=>{const used=new Set([...a,...b].map(grp).filter(q=>activeGroups.includes(q))).size;return [mask(a)&~active,mask(b)&~active,2**(j-used),2**(j-used)];});
 best=Math.min(best,minR(active,list));
 }
 checks.push(["spread "+j,2**j,C(j,2)*2**j,best]);
}
for(const nodes of [4,5]){
 const pts=points.slice(0,nodes),E0=Object.fromEntries(comb(pts,2).map(([a,b])=>[a^b,[a,b]])),active=mask(labels.filter(l=>E0[l])),d=nodes-1;
 function rank(t){
  const aa=t.filter(l=>E0[l]);return aa.length-+(aa.length===3&&new Set(aa.flatMap(l=>E0[l])).size===3);
 }
 const npp=pairs.filter(([a,b])=>a.every(l=>E0[l])&&b.every(l=>E0[l])&&rank(a)===2&&rank(b)===2).length;
 for(let k=1;k<d;k++){
  const list=pairs.map(([a,b])=>{const ra=rank(a),rb=rank(b);return [mask(a)&~active,mask(b)&~active,C(d-ra-rb,k-rb),C(d-ra-rb,k-ra)];});
  checks.push(["clique "+nodes+" degree "+k,C(d,k),4*npp*C(d-4,k-2),minR(active,list)]);
 }
}
for(const [_,d,q,r] of checks)assert(65*q-24*r<=65*d,"separator");
assert(1/36-1/280-(24/65)/18>0,"target gap");
console.log(checks);
