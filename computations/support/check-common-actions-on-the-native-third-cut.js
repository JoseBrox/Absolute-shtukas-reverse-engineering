#!/usr/bin/env node
"use strict";
const q=14,b=-4441, labels=[
 ["LL","MM","LK","HL","KH"],["LL","MM","MH","KM","HK"]];
const scaleT={L:8,M:8,H:1,K:1}, base={L:[1,0],M:[0,1],H:[7,2]};
const A={...base,K:[2,7]},B={...base,K:[2,7*b]};
const assert=(ok,e)=>{if(!ok)throw Error(e);};
const banks=labels.map((names,k)=>Object.fromEntries(names.flatMap(name=>{
 const [i,j]=name;const twice=scaleT[i]+2*scaleT[j]+(k===0?-14:-10);
 assert(Math.abs(twice+6)*100>6,"ambiguous genuine box");
 if(twice < -6)return [];
 const left=A[k?j:i],right=B[k?i:j],c=q**(+("LM".includes(i))+ +("LM".includes(j)));
 return [[name,left.flatMap(x=>right.map(y=>c*x*y))]];
})));
assert(JSON.stringify(banks)===JSON.stringify([
 {LL:[196,0,0,0],MM:[0,0,0,196],LK:[28,98*b,0,0],HL:[98,0,28,0]},
 {LL:[196,0,0,0],MM:[0,0,0,196],MH:[0,98,0,28],KM:[0,0,28,98*b]}]),"native arrays");
const mod=(a,m)=>(a%m+m)%m, gcd=(a,b)=>{for(a=Math.abs(a),b=Math.abs(b);b;){const t=a%b;a=b;b=t;}return a;};
const key=v=>v.join(","), vOf=k=>k.split(",").map(Number), rs=(v,m)=>v.map(x=>mod(x,m));
const each=(S,f)=>{for(const t of S)f(vOf(t));};
const liftImage=(G,m)=>{let S=new Set(["0,0,0,0"]);for(const col of Object.values(G)){
 let C=new Set(),len=m/col.reduce((a,x)=>gcd(a,x),m);
 each(S,v=>{for(let a=0;a<len;a++)C.add(key(rs(v.map((x,j)=>x+a*col[j]),m)));}); S=C;
}return S;};
// Exact source intertwining, before taking any cap. Multiply by 4, so
// that both sides can be checked as named integer columns.
const scale=(v,c)=>v.map(x=>c*x);
const plus=(...V)=>V[0].map((_,i)=>V.reduce((r,v)=>r+v[i],0));
let exactColumns=0;
for(const [a,G] of banks.entries())for(const [name,v] of Object.entries(G)){
 const [paid,alt,forced]=a===0?["LL","HL","LK"]:["MM","KM","MH"];
 const exS=plus(scale(v,4),name===alt?plus(scale(G[alt],4),scale(G[paid],-2*(a===0?1:b))):[0,0,0,0]);
 const exK=plus(scale(v,4),name===forced?plus(scale(G[alt],14*(a===0?b:1)),scale(G[paid],-7*b)):[0,0,0,0]);
 assert(key(exS)===key(scale([v[0],v[1],2*v[2],v[3]],4)),"named S pullback");
 assert(key(exK)===key(scale([v[0],v[1],v[2]+v[1],v[3]],4)),"named K pullback");
 exactColumns+=2;
}
const status=[];
for(const [p,forced,free,c,depths] of [[7,1,2,2,[1,2,3]],[2,2,1,3,[1,2,3,4]]]){
 for(const h of depths){
  const m=p**h;
  const K=v=>v.map((x,i)=>i===free?mod(x+v[forced],m):x);
  const S=v=>v.map((x,i)=>i===free?mod(c*x,m):x);
  const U0=[3,0].map((x,i)=>Array(4).fill(0).map((_,j)=> +(j===x)));
  for(const z of U0){assert(key(K(z))===key(z),"K fixed outer plane");assert(key(S(z))===key(z),"S fixed outer plane");}
  const out=[];
  for(const [a,G]of banks.entries()){
   const L=liftImage(G,m), small= h>1?liftImage(G,m/p):void 0, image=new Set();
   let kActive=0, order=0, carry=0, projections=0;
   each(L,v=>{
     const x=K(v),y=S(v);assert(L.has(key(x))&&L.has(key(y)),"set preservation");
     assert(x[forced]===v[forced]&&y[forced]===v[forced],"fixed row");
     if(key(x)!==key(v))kActive++;
     const sk=S(x), ks=K(y);
     if(key(ks)!==key(sk))order++;
     assert(mod(sk[free]-ks[free],m)===mod((c-1)*v[forced],m),"commutator difference");
     if(h>1){
       const z=rs(v,m/p);image.add(key(z));
       const ks0=rs(K(S(z)),m/p),sk0=rs(S(K(z)),m/p);
       assert(key(rs(ks,m/p))===key(ks0)&&key(rs(sk,m/p))===key(sk0),"reduction of compositions");
       projections+=2;
     }
     if(p===7&&h===3){
       assert(mod(2*v[1]-7*(a===0?b:1)*v[a===0?0:3],m)===0,"literal fixed-row carry");
       carry++;
     }
   });
   if(h>1)assert(image.size===small.size&&[...image].every(k=>small.has(k)),"onto unmarked array reduction");
   const donor=rs(G[a===0?(p===7?"LK":"HL"):(p===7?"MH":"KM")],m), held=mod(S(K(donor))[free]-K(S(donor))[free],m);
   out.push({size:L.size,kActive,order,held,carry,projections});
  }
  status.push({p,h,out});
 }
}
const lower=49;
const D=v=>[mod(2*v[0],lower),...v.slice(1)];
for(const G of banks){const L=liftImage(G,lower);each(L,v=>assert(L.has(key(D(v)))&&D(v)[1]===v[1],"lower D gate"));}
const higher=343,L=liftImage(banks[0],higher);
const low=rs(banks[0].LK,lower), shifted=D(low), forced=[new Set(),new Set()];
each(L,v=>{
 const k=key(rs(v,lower));
 if(k===key(low))forced[0].add(v[1]);
 if(k===key(shifted))forced[1].add(v[1]);
});
assert(JSON.stringify(forced.map(s=>[...s]))==="[[49],[98]]","held nonlift, even as a compatible set map");
let relaxedLiftChecks=0;
for(const G of banks){
 const cur=liftImage(G,higher);
 each(cur,v=>{
   const w=rs([2*v[0],v[1]+mod(7*b*172,higher)*v[0],v[2],v[3]],higher);
   assert(cur.has(key(w)),"relaxed cap343 common lift");
   assert(key(rs(w,lower))===key(D(rs(v,lower))),"relaxed lift induces D");
   if(v[1]===0&&v[2]===0)assert(w[1]===0&&w[2]===0,"relaxed lift preserves actual marked raw cap");
   relaxedLiftChecks++;
 });
}
const char2=liftImage(banks[0],4), x=rs(banks[0].LK,4);
const wrong7=x.map((v,i)=>i===2?mod(v+x[1],4):v);
assert(!char2.has(key(wrong7)),"original cross-prime hostile control");
console.log(JSON.stringify({exactColumns,relaxedLiftChecks,status,negative7:{low,shifted,forced:[...forced].map(s=>[...s])},unadapted2:{x,wrong7}},null,2));
