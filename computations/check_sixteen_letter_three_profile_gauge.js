"use strict";
const A=[[1,0,0],[0,0,1],[0,1,0]],B=[[0,1,0],[0,0,1],[1,0,0]],C=m=>[[1,1,m],[0,0,1],[1,0,0]];
const ok=(b,msg)=>{if(!b)throw Error(msg);};
const gcd=(x,y)=>{x=Math.abs(x);y=Math.abs(y);while(y)[x,y]=[y,x%y];return x;};
const subsets=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>subsets(a.slice(i+1),k-1).map(z=>[x,...z]));
const det=M=>M.length===0?1:M[0].reduce((z,x,j)=>z+(-1)**j*x*det(M.slice(1).map(row=>row.filter((_,k)=>k!==j))),0);
function smith(cols){
 const out=[];let d=1;
 for(let r=1;r<=Math.min(3,cols.length);r++){
  let g=0;
  for(const rows of subsets([0,1,2],r))for(const K of subsets(cols,r))g=gcd(g,det(rows.map(i=>K.map(c=>c[i]))));
  if(!g) break;
  out.push(g/d);d=g;
 }
 return out.join(",");
}
const rev=x=>x.slice().reverse(), flags=m=>[A,rev(A),B,rev(B),C(m),rev(C(m))];
let pairs=0,triples=0,siblings=0;
for(const m of [-13,-6,-2,-1,1,2,3,4,5,8,12,35]){
 const f=flags(m), base=flags(1);
 for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  ok(smith([...f[a].slice(0,i),...f[b].slice(0,j)])===
     smith([...base[a].slice(0,i),...base[b].slice(0,j)]),"signed pair invariant");
  pairs++;
 }
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++){
  const S=smith([...A.slice(0,i),...B.slice(0,j),...C(m).slice(0,k)]);
  const T=smith([...A.slice(0,i),...rev(A).slice(0,j),...C(m).slice(0,k)]);
  const exceptional=i===1&&j===1&&k===1;
  ok(exceptional?S===`1,1,${Math.abs(m)}`:S.split(",").every(x=>x===""||x==="1"),"three flags");
  ok(exceptional?T===S:T.split(",").every(x=>x===""||x==="1"),"two-chart sibling");
  triples++;siblings++;
 }
}
console.log(JSON.stringify({pairs,triples,siblings}));
