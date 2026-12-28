"use strict";
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const masks=[1,2,4,8,3,5,9], sizes=[[2,1],[2,1],[2,1],[1,1]];
const b=z=>+(z>0);
const ranges=a=>a?[[0,1],[1,1],[1,2],[2,2],[2,3]]:[[0,0],[1,1],[2,2]];
const stock={source:24,tied:0,killed:0,free:0};
const pins=new Map(),key=(s,t,k)=>[s,t,k].join(",");
for(let i=0;i<4;i++)for(let k=0;k<2;k++){
 const j=(i+1)%4;
 pins.set(key(i,j,k),k<sizes[i][0]);
 pins.set(key(j,i,k),k<sizes[i][1]);
}
for(let s=0;s<4;s++)for(let t=0;t<4;t++)if(s!==t)for(let k=0;k<2;k++){
 const z=pins.get(key(s,t,k));
 stock[z===undefined?"free":z?"tied":"killed"]+=6;
}
eq(stock,{source:24,tied:66,killed:30,free:48});
function terms(a,z){
 const arr=[];
 function add(s,i,t,j){
   const w=[0,0,0,0];w[s]=1+i;
   if(t>=0)w[t]=7+2*s+j;
   arr.push(w);
 }
 for(let s=0;s<4;s++){
   if(a[s]){
     add(s,0,-1,0);
     for(let t=0;t<4;t++)if(t!==s)for(let k=0;k<2;k++)
       if(pins.get(key(s,t,k)))add(s,0,t,k);
   }
   const [d,h]=z[s],t=(s+2)%4, shift=a[s]&&d===h-1?1:0;
   for(let k=0;k<d;k++)add(s,k+shift,t,k);
 }
 return arr;
}
const gcd=(x,y)=>y===0n?(x<0n?-x:x):gcd(y,x%y);
function rank(arr,mask){
 const enc=(w,m)=>w.reduce((s,j,i)=>s+((m>>i)&1)*j*16**i,0);
 const ri=new Map(),ci=new Map();
 const pairs=arr.map(w=>[enc(w,mask),enc(w,15^mask)]);
 for(const [x,y] of pairs){if(!ri.has(x))ri.set(x,ri.size);if(!ci.has(y))ci.set(y,ci.size);}
 const M=Array.from(ri,()=>Array(ci.size).fill(0n));
 for(const [x,y] of pairs)M[ri.get(x)][ci.get(y)]++;
 let r=0;
 for(let j=0;j<ci.size&&r<M.length;j++){
  const p=M.findIndex((v,i)=>i>=r&&v[j]!==0n);if(p<0)continue;
  [M[p],M[r]]=[M[r],M[p]];
  for(let i=r+1;i<M.length;i++)if(M[i][j]){
   const w=M[i][j],v=M[r][j]; let g=0n;
   for(let k=j;k<ci.size;k++){M[i][k]=v*M[i][k]-w*M[r][k];g=gcd(g,M[i][k]);}
   if(g>1n)for(let k=j+1;k<ci.size;k++)M[i][k]/=g;
  }
  r++;
 }
 return r;
}
const selected=[[1,1,0,0],[1,0,1,0],[1,1,1,0],[1,1,1,1]];
let physicalRanks=0;
const result=selected.map(a=>{
 let count=0;const survivors={};
 for(const z0 of ranges(a[0]))for(const z1 of ranges(a[1]))
 for(const z2 of ranges(a[2]))for(const z3 of ranges(a[3])){
  count++;
  const z=[z0,z1,z2,z3],d=z.map(v=>v[0]),h=z.map(v=>v[1]);
  const m=a.reduce((s,x)=>s+x,0),H=h.reduce((s,x)=>s+x,0);
  const sing=a.map((_,i)=>1+h[i]+a[(i+3)%4]+a[(i+1)%4]+d[(i+2)%4]);
  const paired=[H+b(a[0]+a[1])+b(a[2]+a[3]),m+b(d[0]+d[2])+b(d[1]+d[3]),H+b(a[0]+a[3])+b(a[1]+a[2])];
  const tuple=[...sing,...paired],arr=terms(a,z);
  eq(masks.map(mask=>rank(arr,mask)),tuple);physicalRanks+=masks.length;
  const cuts=[[0,1,2,3],[0,2,1,3],[0,3,1,2]];
  if(cuts.every(([i,j,k,l],p)=>sing[i]*sing[j]%paired[p]===0&&sing[k]*sing[l]%paired[p]===0)){
   const key=tuple.join(",");survivors[key]=(survivors[key]??0)+1;
  }
 }
 return {count,survivors};
});
eq(result,[{count:225,survivors:{}},{count:225,survivors:{"4,6,4,6,8,4,8":4}},{count:375,survivors:{}},{count:625,survivors:{"6,6,6,6,9,6,9":12}}]);
console.log(JSON.stringify({stock,physicalRanks,result}));
