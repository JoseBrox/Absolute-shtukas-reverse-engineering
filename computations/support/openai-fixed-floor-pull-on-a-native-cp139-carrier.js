"use strict";
const A=(x,s)=>{if(!x)throw Error(s)};
const edges=[[0,1],[0,2],[1,2]], cols=[];
for(const [i,j] of edges)for(let s=0;s<16;s++){
 const a=(s>>i)&1,b=(s>>j)&1;
 if(a&&b)cols.push({edge:[i,j],s,t:s});
 if(a!==b){const t=s^((1<<i)|(1<<j));if(s<t)cols.push({edge:[i,j],s,t});}
}
A(cols.length===24,"actual 24 raw generators");
const slice=(b,k)=>Array.from({length:16},(_,i)=>i).filter(i=>((i>>3)&1)===b&&i.toString(2).split("1").length-1-b===k);
let dimensions=[];
const mod=(a,q)=>(a%q+q)%q;
const apply=(x,q)=>[mod(x[0]+x[1],q),mod(x[0]+x[2],q),mod(x[1]+x[2],q)];
const tuples=q=>Array.from({length:q**3},(_,s)=>[Math.floor(s/q**2),Math.floor(s/q)%q,s%q]);
const eq=(a,b)=>a.join()===b.join();
for(const b of [0,1]){
 const data=[];
 for(const k of [0,1,2,3]){
  const S=slice(b,k),cs=cols.filter(v=>S.includes(v.s));
  A(cs.every(v=>S.includes(v.t)),"actual marked occupancy block");
  data.push([S.length,cs.length]);
  if(k===1){
   const b0=8*b;
   A(eq(cs.map(v=>v.s-b0),[1,1,2])&&eq(cs.map(v=>v.t-b0),[2,4,4]),"literal original sign");
  }
  if(k>=2)A(S.every(s=>cs.some(v=>v.s===s&&v.t===s)),"literal unit pivot");
 }
 dimensions.push(data);
}
const caps=[],tables=new Map();
for(const q of [2,3,4,5,8,9,16,25,27,32]){
 const T=new Map();
 for(const x of tuples(q)){const y=apply(x,q),key=y.join();if(!T.has(key))T.set(key,[]);T.get(key).push(x);}
 tables.set(q,T);
 A(T.size===q**3/(q%2?1:2),"actual image cardinal");
 A([...T.keys()].every(y=>q%2||y.split(",").reduce((z,x)=>z+Number(x),0)%2===0),"ordinary parity image");
 const rankBlock=BigInt(T.size);
 caps.push({q,critical:T.size,full:String((rankBlock*BigInt(q)**4n)**2n)});
}
let carryChecks=0,oddChecks=0;
for(const q of [2,4,8,16]){
 const T=tables.get(2*q),upperZero=T.get("0,0,0"),upperMark=T.get([q,0,0].join());
 A(upperZero.length===2&&upperMark.length===2,"each upstairs fibre");
 for(const u of upperZero)for(const v of upperMark){
  A(eq(u.map(x=>mod(x,q)),[0,0,0]),"all zero-fibre caps");
  A(eq(v.map(x=>mod(x,q)),[q/2,q/2,q/2]),"all mark-fibre caps");
  carryChecks++;
 }
}
function inv(y,q){const [a,b,c]=y;const half=(q+1)/2;return [a+b-c,a+c-b,b+c-a].map(t=>mod(half*t,q));}
for(const [q,p] of [[9,3],[25,5],[27,3]]){
 for(const y of tuples(q)){
  const s=inv(y,q);
  A(eq(apply(s,q),y),"fixed odd section");
  A(eq(s.map(x=>mod(x,q/p)),inv(y.map(x=>mod(x,q/p)),q/p)),"odd ordinary cap sections");
  oddChecks++;
 }
}
console.log(JSON.stringify({axes:16,rawGenerators:cols.length,dimensions,caps,carryChecks,oddChecks}));

