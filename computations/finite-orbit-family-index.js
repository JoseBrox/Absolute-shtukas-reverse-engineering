// Orbit external-sum vs internal-join check, Node only.
"use strict";
const need=(b,m)=>{if(!b)throw Error(m)};
const cs=[0,1,2],us=[0,1];
const base=us.flatMap(u=>cs.map(c=>[u,c]));
const X=base.filter(([u,c])=>c===0||c===1+u);
const Y=base.filter(([u,c])=>c===0||c===2-u);
const I=base.filter(([u,c])=>c===0);
const E=[...X.map(z=>[0,...z]),...Y.map(z=>[1,...z])];
const pairs=(data,perm)=>{
 const keys=new Set(data.map(x=>x.join(":")));let f=0;for(const x of data){const y=perm(x);need(keys.has(y.join(":")),"stable");need(perm(y).join(":")===x.join(":"),"involutive");f+=y.join(":")===x.join(":");}
 need(!f,"pairs only");return data.length/2;
};
const w=([u,c])=>[1-u,c],tw=([s,u,c])=>[1-s,1-u,c];
need(pairs(E,tw)===4 && pairs(base,w)===3 && pairs(I,w)===1,"exact missing block");
let ppowerChecks=0;
for(const p of [2,3,5])for(let n=1;n<=3;n++){
 const q=p**n, plus=new Set(),minus=new Set();
 for(let x=0;x<q;x++)for(let y=0;y<q;y++){
  plus.add(((2*x+y)%q)*q+(2*y+x)%q);
  minus.add(((2*x-y+q)%q)*q+(2*y-x+q)%q);
 }
 need(plus.size===minus.size&&q*q/plus.size===(p===3?p:1),"same index sign-twist");ppowerChecks++;
}
const hist=[0,0,0,0];
for(let w=0;w<16;w++){
 const i=(w>>0)&1,j=(w>>1)&1,k=(w>>2)&1;hist[2*i*k+i*j]++;
}
need(hist.join()==="10,2,2,2","physical quarter pair");
console.log({extPairs:4,joinPairs:3,meetPairs:1,physicalHist:hist,ppowerChecks});