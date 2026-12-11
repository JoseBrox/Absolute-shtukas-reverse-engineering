"use strict";
// AP186 exact finite relation-graph checks, no prismatic-stack computation.
function checkC38(){
 function ok(x,s){if(!x)throw Error(s||"check")}
 function dims(m,v,R,L,pair){
  const bas=pair?Array.from({length:m+1},(_,i)=>Array.from({length:m-i+1},(_,j)=>[i,j+i])).flat():Array.from({length:2*m+1},(_,i)=>[i]);
  const pos=new Map(bas.map((x,i)=>[x.join(","),i])),n=bas.length*R*L,par=Array.from({length:n+1},(_,i)=>i);
  function find(x){while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x}
  function join(x,y){x=find(x);y=find(y);if(x!==y)par[x]=y}
  function at(i,r,z){return r>=R||z>=L?n:(i*R+r)*L+z}
  function edge(i,j){for(let r=0;r<R;r++)for(let z=0;z<L;z++)join(at(i,r,z+1),at(j,r+v,z))}
  if(pair){for(let i=0;i<m;i++)for(let j=0;j<=m;j++){
    const a=pos.get([Math.min(i,j),Math.max(i,j)].join(",")),b=pos.get([Math.min(i+1,j),Math.max(i+1,j)].join(","));edge(a,b);
  }}else for(let i=0;i<2*m;i++)edge(i,i+1);
  const roots=new Set(Array.from({length:n},(_,i)=>find(i)));roots.delete(find(n));return roots.size;
 }
 let out=[];
 for(let M of [5,25])for(let v of [1,5,2]){
  let m=M-1,R=Math.min(M,v+1),d=m*(m-1)/2;
  for(let L of [1,2,3]){
    let sym=dims(m,v,R,L,true),pow=dims(m,v,R,L,false);ok(sym-pow===d*v,"ordinary quadratic kernel");
    let groups=Array.from({length:M},()=>[]);
    for(let i=0;i<M;i++)for(let j=i;j<M;j++)groups[(i+j)%M].push([i,j,i+j>=M?3:1]);
    ok(groups.every((g,j)=>g.some(x=>x[0]===0&&x[1]===j&&x[2]===1)),"unit pivots");
    let logD=groups.reduce((s,g)=>s+g.length-1,0);ok(logD===M*(M-1)/2);
    out.push({M,v,R,L,sym,pow,ordinaryQuadraticRank:d*M,logQuadraticRank:logD*M});
  }
 }return out;
}
const result=checkC38();console.log(JSON.stringify({cases:result.length,allPassed:true,results:result},null,2));
