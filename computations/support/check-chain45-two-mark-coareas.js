#!/usr/bin/env node
"use strict";
// node check-chain45-two-mark-coareas.js CHAIN45.js ROBUST42.js ASSIGN41.js intrinsic-comparison-dir
const fs=require("node:fs"), {createHash}=require("node:crypto");
const pins=["79fe6dd44bd95446fdd2ab689bd83a3f70f4c369","0dd8ba279b30ea019bf526e14f6d821315482851","4005dc3175af88dd566d20477c1164f832d1f42c"];
const files=process.argv.slice(2,5);
const ck=(b,s)=>{if(!b)throw Error(s)};
ck(files.length===3&&process.argv[5],"supply three pinned checkers and the native stock directory");
const input=files.map((f,i)=>{
 const b=fs.readFileSync(f);ck(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")===pins[i],"wrong checker blob "+f);return b.toString("utf8");
});
let chain=input[0].replace(/^#![^\n]*\n/,"");
const hook="return {rows:n,rawRank:48,";
ck(chain.split(hook).length===2,"wrong source hook");
const audit='const sparse=r=>r.flatMap((x,i)=>x?[[i,String(x)]]:[]); return {audit:{local:columns.slice(0,13).map(sparse),candidateZeros:[95,102,105].map(j=>[j,D.every(v=>!v[j-85]),deq.every(t=>!t[1][j])]),probeCount:deq.length},rows:n,rawRank:48,';
chain=chain.replace(hook,audit);
let out;
new Function("require","process","console",chain)(require,
 {argv:[null,null,files[1],files[2],process.argv[5]]},{log:s=>out=JSON.parse(s)});
const a=out.chain.audit;
ck(a.probeCount===14&&a.candidateZeros.every(([,d,z])=>d&&z),"a stable row or a named tester sees a candidate");
for(const [i,j] of [[2,103],[3,102],[4,105],[12,95]])ck(JSON.stringify(a.local[i])===JSON.stringify([[j,"1"]]),"wrong literal compiled unit");
const V=a.local.map(r=>r.map(([j,k])=>[j,BigInt(k)]));
const tag=u=>u.map(([j,k])=>[j+469,k]);
const dot=(u,v)=>u.reduce((s,[j,c])=>s+c*(v.find(([k])=>k===j)?.[1]??0n),0n);
function det(rows){
 const M=rows.map(u=>rows.map(v=>dot(u,v)));
 let prev=1n;
 for(let i=0;i<M.length-1;i++){
  const p=M[i][i];ck(p!==0n,"dependent visible generator set");
  for(let j=i+1;j<M.length;j++)for(let k=i+1;k<M.length;k++){
   const x=M[j][k]*p-M[j][i]*M[i][k];ck(x%prev===0n,"non-exact Bareiss division");M[j][k]=x/prev;
  }
  prev=p;
 }
 return M.length?M.at(-1).at(-1):1n;
}
const mod=(a,q)=>(a%q+q)%q;
function len(U,p,h) {
 const q=p**BigInt(h),coord=[...new Set(U.flatMap(a=>a.map(c=>c[0])))];
 const M=U.map(r=>coord.map(c=>mod(r.find(([j])=>j===c)?.[1]??0n,q)));
 const ord=x=>{if(!x)return h;let d=0;while(x%p===0n){d++;x/=p}return d;};
 let w=0;
 for(let j=0;j<Math.min(U.length,coord.length);j++){
  let b=h,piv=null;
  for(let k=j;k<U.length;k++)for(let l=j;l<coord.length;l++){const z=ord(M[k][l]);if(z<b){b=z;piv=[k,l];}}
  if(!piv)break;
  const [k,l]=piv;[M[k],M[j]]=[M[j],M[k]];
  for(const r of M)[r[l],r[j]]=[r[j],r[l]];
  const unit=p**BigInt(b),re=q/unit,coeff=M[j][j]/unit;
  let inv=1n;while(mod(inv*coeff,re)!==1n)inv++;
  for(let k=j+1;k<U.length;k++){
   const a=mod((M[k][j]/unit)*inv,re);
   for(let l=j;l<coord.length;l++)M[k][l]=mod(M[k][l]-a*M[j][l],q);
  }
  w+=h-b;
 }
 return w;
}
const result=[];
let capComparisons=0;
for(const [bSlot,b] of [[3,102],[4,105]]) {
 const ds=[];
 for(let i=0;i<=5;i++){
  const prior=V.slice(0,i).concat(V.slice(0,i).map(tag)), aLive=V[12], live=i<=bSlot?[V[bSlot]]:[];
  const together=prior.concat([aLive],live), split=prior.concat([aLive],live.map(tag));
  const A=det(prior), B=det(together), C=det(split);
  ck(B>0n&&C>0n,"unexpected rank defect");
  if(b===102&&i===2){
   ck(B===6144n&&C===6400n&&A===16384n,"wrong complete joint metric");
   // Direct named-sum reading: append with the original coefficient vector a+b.
   const sumTogether=aLive.concat(V[bSlot]), sumSplit=aLive.concat(tag(V[bSlot]));
   ck(2n*det(prior.concat([sumTogether]))===3n*A,"wrong joint marked sum norm");
   ck(4n*det(prior.concat([sumSplit]))===5n*A,"wrong split marked sum norm");
   ck(8n*det(prior.concat([aLive]))===5n*A&&8n*det(prior.concat([V[bSlot]]))===5n*A,"wrong equal diagonals");
  } else ck(B===C,"unexpected cross in control");
  for(const p of [2n,7n])for(let h=1;h<=4;h++){
   const w=h*(2*i+1+live.length)-(p===2n?2*Math.min(i,2):0);
   ck(len(together,p,h)===w&&len(split,p,h)===w,"raw marked cap mismatch");capComparisons++;
  }
  ds.push([String(A),String(B),String(C)]);
 }
 result.push({otherPoint:b,prefixGramDeterminants:ds});
}
console.log(JSON.stringify({visibleUnits:[95,102,103,105],namedProbeRows:a.probeCount,capComparisons,result}));
