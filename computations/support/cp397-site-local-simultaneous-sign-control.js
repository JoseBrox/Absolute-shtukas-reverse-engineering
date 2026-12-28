"use strict";
const {f,show,mm,Frows,B5,provisional,Wsrc}=require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const zNames=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"], all=tags.concat(zNames);
const make=(ts,z)=>Object.fromEntries([...Object.entries(ts),...z.map((x,i)=>[zNames[i],x])]);
const A0=make({"1023":3,"1032":63,"1203":54,"2013":-6,"2031":21,"3012":-5,"3021":-135,"3210":110},[0,0,0,0]);
const A1=make({"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59},[28,-28,0,0]);
const C0=make({"0321":2040,"1023":42,"1032":876,"1203":867,"2013":-84,"2031":84,"3012":-70,"3021":29870,"3210":-31840},[-5865,5865,0,0]);
const C1=make({"0231":1,"1320":-2,"2103":4,"3102":23,"3120":-24},[0,0,0,0]);
const raw=(cols,a)=>cols.map(x=>a[x]||0);
const dot=(r,c)=>r.reduce((s,x,i)=>s+x*c[i],0);
const vals=(a,rows)=>mm(rows,raw(all,a).map(x=>[f(x)])).map(r=>show(r[0]));
const frz=[[2,1],[2,1],[2,1],[1,1]], pins=new Map(), ax=(s,t,k)=>[s,t,k].join(",");
for(let i=0;i<4;i++)for(let k=0;k<2;k++){
 const j=(i+1)%4;
 pins.set(ax(i,j,k),k<frz[i][0]);
 pins.set(ax(j,i,k),k<frz[i][1]);
}
const rows=["01","12","23","03"], axes=[];
for(const d of tags){
 const s=+d[0];
 axes.push({d,id:d,knd:"source",copy:d,y:-1,mon:[0,0,0,0].map((x,i)=>i===s?1+tags.filter(t=>+t[0]===s).indexOf(d):0)});
 for(let t=0;t<4;t++)if(t!==s)for(let k=0;k<2;k++){
   const id=d+"/"+t+"/"+k, p=pins.get(ax(s,t,k));
   const mon=axes.find(x=>x.id===d).mon.slice();mon[t]=7+2*s+k;
   axes.push({d,id,knd:p===undefined?"free":p?"tied":"killed",copy:p===undefined?id:p?d:"",y:p?rows.indexOf([s,t].sort().join("")):-1,mon});
 }
}
eq(new Set(axes.map(x=>x.mon.join(","))).size,168);
const tensor=a=>axes.map(x=>a[x.copy]||0);
const dec=v=>rows.map((_,j)=>axes.reduce((s,x,i)=>s+(x.y===j?v[i]:0),0));
const lin=(x,y,n)=>x.map((v,i)=>v+n*y[i]);
function check(t0,t1,short,expected0,expected1,expectedN){
 const [p,q]=[tensor(t0),tensor(t1)];
 eq(dot(p,q),0);eq([dot(p,p),dot(q,q)],expectedN);
 eq(dec(p),expected0);eq(dec(q),expected1);
 const flip=new Set(axes.filter((x,i)=>q[i]!==0).map(x=>x.d));
 p.forEach((v,i)=>{if(v&&flip.has(axes[i].d))throw Error("sign support overlaps reference");});
 for(const a of [t0,t1]){
   eq(vals(a,[...B5,...provisional,Wsrc]),Array(10).fill("0/1"));
   eq(vals(a,Frows),dec(tensor(a)).map(v=>v+"/1"));
 }
 for(let h=0;h<=11;h++){
  const n=2**h, plus=lin(p,q,n), minus=lin(p,q,-n);
  const a=dec(plus),b=dec(minus);
  eq(plus.map((v,i)=>flip.has(axes[i].d)?-v:v),minus);
  eq(short.map(i=>a[i]),short.map(i=>b[i]));
  eq(a.every((v,i)=>(v-b[i])%n===0),true);
  eq(a.every((v,i)=>(v-b[i])%7===0),true);
  eq(a.some((v,i)=>(v-b[i])%49!==0),true);
  eq(dot(plus,plus),expectedN[0]+n*n*expectedN[1]);eq(dot(plus,plus),dot(minus,minus));
 }
 for(let j=0;j<=5;j++)for(let h=0;h<=5;h++){
   const n=2**h*7**j, x=dec(lin(p,q,n)), y=dec(lin(p,q,-n));
   eq(x.every((v,i)=>(v-y[i])%2**(h+1)===0),true);
   eq(x.every((v,i)=>(v-y[i])%7**(j+1)===0),true);
   eq(x.some((v,i)=>(v-y[i])%7**(j+2)!==0),true);
 }
 return {expectedN,flips:[...flip]};
}
const A=check(A0,A1,[1,2],[120,255,0,-30],[0,0,0,-7],[120534,19898]);
const C=check(C0,C1,[0,3],[5865,3570,-2040,0],[0,0,7,0],[5809604814,3399]);
console.log(JSON.stringify({A,C,checkedDepthsPerPair:12,checkedMixedDepthsPerPair:36,axes:axes.length}));
