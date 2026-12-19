"use strict";

const assert=(x,m)=>{if(!x)throw Error(m)};
const mode=[[6,8],[7,8],[6,10]]; // slot order 00,01,10,11
const span=A=>{let S=[0];for(const x of A)if(!S.includes(x))S=S.concat(S.map(y=>x^y));return S;};
const join=(A,B)=>span([...A,...B]), meet=(A,B)=>A.filter(x=>B.includes(x)), rank=A=>Math.log2(A.length);
const R=Array.from({length:16},(_,i)=>i);
function embed(u,v,m){
 const mask=(1<<u)|(1<<v), out=[];
 for(const a of R.filter(x=>(x&mask)===0))for(const g of mode[m]){
  let x=0;for(let j=0;j<4;j++)if((g>>j)&1)x|=1<<(a|((j>>1)<<u)|((j&1)<<v));out.push(x);
 }
 return span(out);
}
const F=Array.from({length:3},(_,i)=>Array.from({length:3},(_,m)=>embed(0,i+1,m)));
let winner=0;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++){
 const cuts=[F[0][a],F[1][b],F[2][c]];
 const d=cuts.map((A,i)=>{const B=cuts[(i+1)%3],C=cuts[(i+2)%3];return rank(meet(A,join(B,C)))-rank(join(meet(A,B),meet(A,C)));});
 const clean=[a,b,c].every(x=>x===0)||[a,b,c].every(x=>x>0);
 const tr=rank(meet(meet(cuts[0],cuts[1]),cuts[2])), su=rank(join(join(cuts[0],cuts[1]),cuts[2]));
 assert(d.every(x=>x===(clean?0:2))&&tr===(clean?2:1)&&su===(clean?14:15),"star "+[a,b,c]);
 winner+=+clean;
}
assert(winner===9,"star modes");console.log({starAssignments:27,passing:winner,threeLineProbability:"1/3",complementaryPlaneMass:"1/12",native:"1/36"});
