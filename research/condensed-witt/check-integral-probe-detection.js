"use strict";
function parts(n,min=1){if(!n)return [[]];const D=[];for(let i=min;i<=n;i++)for(const x of parts(n-i,i))D.push([i,...x]);return D;}
function subsets(n,j,start=0){if(!j)return [[]];const z=[];for(let i=start;i<=n-j;i++)for(const x of subsets(n,j-1,i+1))z.push([i,...x]);return z;}
function cmp(a,b){for(let i=0;i<a.length;i++)if(a[i]!==b[i])return a[i]-b[i];return 0;}
const lex=(a,b)=>cmp(a.split(",").map(Number),b.split(",").map(Number));
let tests=0;
for(const m of [4,6,8,9])for(let D=1;D<=7;D++){
 const zero=Array(D).fill(0).join(","),E=Array.from({length:D+1},(_,j)=>new Map(subsets(D,j).map(I=>[Array.from({length:D},(_,i)=>Number(I.includes(i))).join(","),1])));
 const seen=new Set();
 for(const lambda of parts(D)){
  let F=new Map([[zero,1]]);
  for(const j of lambda){
   const B=new Map();
   for(const [k,c] of F)for(const l of E[j].keys()){
    const L=l.split(",").map(Number),K=k.split(",").map((x,i)=>Number(x)+L[i]).join(",");
    B.set(K,((B.get(K)||0)+c)%m);
   }
   F=new Map([...B].filter(([,c])=>c));
  }
  const lead=[...F.keys()].sort(lex).at(-1),expected=Array.from({length:D},(_,i)=>lambda.filter(j=>j>i).length).join(",");
  if(lead!==expected||F.get(lead)!==1||seen.has(lead))throw Error("integral leading term");
  seen.add(lead);tests++;
 }
}
for(const p of [2,3,5,7,11]){
 const D=2*p,H=Array(D+1).fill(1);
 let F=H.map((_,i)=>Number(i===0));
 for(let j=0;j<p;j++)F=F.map((_,i)=>F.slice(0,i+1).reduce((s,c)=>s+c,0)%p);
 if(F.some((a,i)=>a!==Number(i%p===0)))throw Error("characteristic-p probe");
}
console.log(tests+" modular leading-term checks and 5 characteristic-p probe contrasts");
