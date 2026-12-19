"use strict";
const ok=(b,m)=>{if(!b)throw Error(m);};
const words=Array.from({length:16},(_,i)=>i), bit=(x,j)=>(x>>j)&1;
const swap=(x,i,j)=>((bit(x,i)^bit(x,j))? x^(1<<i)^(1<<j):x);
const Q=(x,i,j)=>bit(x,i)&bit(x,j);
const C=(x,i,j)=>bit(x,i)?2:bit(x,j);
const τ=x=>bit(x,0)?swap(x,1,2):x;
const σ=x=>bit(x,0)+2*bit(x,3)+4*bit(x,1)+8*bit(x,2);
for(const x of words){
 const y=τ(x);
 ok(τ(y)===x&&σ(σ(σ(x)))===x,"word maps");
 ok(C(y,0,1)===C(x,0,1)&&C(y,0,3)===C(x,0,3),"fixed unbalanced cuts");
 ok(Q(y,0,1)===Q(x,0,2)&&Q(y,0,3)===Q(x,0,3),"transported quarter and fixed quarter");
 ok((bit(y,1)^bit(y,2))===(bit(x,1)^bit(x,2)),"fixed parity");
 ok(bit(y,1)===(bit(x,0)?bit(x,2):bit(x,1)),"actual nonlinear bit transport");
}
let histogramChecks=0,pairedBlocks=0;
for(const L of [2,4,6,8]){
 const b=Array.from({length:L},(_,i)=>2*i+1-L), bySum=new Map();
 for(const x of b)for(const y of b){
  if(!bySum.has(x+y))bySum.set(x+y,[]);
  bySum.get(x+y).push([x,y]);
 }
 const product=b.flatMap(x=>b.map(y=>`${x}:${y}`)).sort().join("|");
 for(const coord of [0,1]){
  const h=[];
  for(const rows of bySum.values()){
   rows.sort((a,b)=>a[coord]-b[coord]);
   for(let j=0;j<rows.length;j++){
    const a=rows[j][coord],c=rows[rows.length-1-j][coord];
    ok(a+c===rows[0][0]+rows[0][1],"opposite levels in a fixed center");
    h.push(`${a}:${c}`);
    if(j<(rows.length-1)/2)pairedBlocks++;
   }
  }
  ok(h.sort().join("|")===product,"exact empirical bit-parity histogram");histogramChecks++;
 }
}
const g=(x,y)=>y===0?Math.abs(x):g(y,x%y);
const row6Smith1=[6,0,0,6,0,10,15,0].reduce(g,0), row6Smith2=[36,60,90,150].reduce(g,0)/row6Smith1;
ok(row6Smith1===1&&row6Smith2===6,"transported 6P+10U+15R row");
console.log(JSON.stringify({words:words.length,histogramChecks,pairedBlocks,mixedSmith:[row6Smith1,row6Smith2]}));
