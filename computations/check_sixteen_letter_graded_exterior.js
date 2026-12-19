"use strict";

const assert = (t,m)=>{if(!t)throw Error(m)};
const comb=(xs,k)=>k===0?[[]]:xs.flatMap((x,i)=>comb(xs.slice(i+1),k-1).map(z=>[x,...z]));
const perm=xs=>xs.length?xs.flatMap((x,i)=>perm(xs.filter((_,j)=>i!==j)).map(z=>[x,...z])):[[]];
const N=[0,1,2,3,4,5], E=comb(N,2), E0=comb(N.slice(1),2);
const triangles=comb(N,3), cycles=perm(N.slice(1)).filter(z=>z[0]<z.at(-1)).map(z=>[0,...z]);
const cycleEdges=z=>z.map((v,i)=>[v,z[(i+1)%z.length]]);
const code=z=>cycleEdges(z).reduce((s,[x,y])=>s|(1<<E.findIndex(([a,b])=>a===Math.min(x,y)&&b===Math.max(x,y))),0);
const vector=z=>E0.map(([a,b])=>cycleEdges(z).reduce((s,[x,y])=>s+(x===a&&y===b?1:x===b&&y===a?-1:0),0));
const cM=cycles.map(code),tM=triangles.map(code), H=cycles.map(vector), T=triangles.map(vector);
let free=0, graphMax=0, graphMaximizers=0;
for(let g=0;g<(1<<E.length);g++) if(cM.every(c=>(g&c)!==c)){
 ++free; const n=tM.filter(t=>(g&t)===t).length;
 if(n>graphMax){graphMax=n;graphMaximizers=0;}
 if(n===graphMax)++graphMaximizers;
}
const p=1009, mod=x=>(x%p+p)%p;
const inv=Array.from({length:p},(_,x)=>{if(!x)return 0;for(let i=1;i<p;i++)if(x*i%p===1)return i;throw Error("inverse");});
function reduce(B,v){const w=v.map(mod);for(const [i,row] of B){const c=w[i];if(c)for(let k=i;k<w.length;k++)w[k]=mod(w[k]-c*row[k]);}return w;}
const dim=(B,v)=>reduce(B,v).some(Boolean);
let calls=0,kills=0,max=0, maxima=new Set, leaves=0, bad=0;
const pop=x=>{let n=0;while(x){x&=x-1;n++;}return n;};
function dfs(i,B,mask=0,selected=[]){
 ++calls;
 if(i===T.length){
   ++leaves; const n=selected.length; let pairs=0;
   for(let j=0;j<n;j++)for(let q=0;q<j;q++)pairs+=+((tM[selected[j]]&tM[selected[q]])===0);
   if(14*pairs>3*n*(pop(mask)-3))++bad;
   const key=T.map((_,j)=>+selected.includes(j)).join("");
   if(n>max){max=n;maxima.clear();} if(n===max) maxima.add(key);
   return;
 }
 const r=reduce(B,T[i]), j=r.findIndex(Boolean);
 dfs(i+1,B,mask,selected);
 const C=j<0?B:[...B,[j,r.map(x=>mod(x*inv[r[j]]))]].sort((a,b)=>a[0]-b[0]);
 const next=mask|tM[i];
 if(H.some((h,q)=>(cM[q]&next)===cM[q]&&!dim(C,h)))++kills;
 else dfs(i+1,C,next,[...selected,i]);
}
dfs(0,[]);
const k5=N.map(v=>triangles.map(t=>+!t.includes(v)).join(""));
assert(graphMax===10 && free===22690 && graphMaximizers===36,"graph counts");
assert(bad===0 && leaves===20359,"spectator count bound");
assert(max===10 && maxima.size===6 && k5.every(k=>maxima.has(k)),"quotient counts");
console.log({cycles:cycles.length, free, graphMax, graphMaximizers, calls,kills,max,maxima:maxima.size,leaves,bad});
