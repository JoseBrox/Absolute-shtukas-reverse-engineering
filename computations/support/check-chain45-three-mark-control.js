#!/usr/bin/env node
"use strict";
// node check-chain45-three-mark-control.js CHAIN45.js ROBUST42.js ASSIGN41.js intrinsic-comparison-dir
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
const audit='const sparse=r=>r.flatMap((x,i)=>x?[[i,String(x)]]:[]); return {audit:{local:columns.slice(0,48).map(sparse),unitSilent:columns.slice(2,48).every(v=>D.every(u=>dot0(v,emb(u,85))===0n)&&deq.every(t=>dot0(v,t[1])===0n)),unitScales:weights.slice(2,48).map(String),candidateZeros:[95,102,105].map(j=>[j,D.every(v=>!v[j-85]),deq.every(t=>!t[1][j])]),probeCount:deq.length},rows:n,rawRank:48,';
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

ck(a.unitScales.length===46&&a.unitScales.every(x=>x==="1")&&a.unitSilent,"wrong unit family or existing tester");
ck(det(V)>0n,"raw receiver compiler columns dependent");
const literalPointUnits=V.slice(2).filter(r=>r.length===1&&(r[0][1]===1n||r[0][1]===-1n)).length;
const birth=[12,3,2], control=new Map(), allocation=[];
const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a};
const frac=(a,b)=>{const d=gcd(a,b);a/=d;b/=d;return b===1n?String(a):a+"/"+b;};
let capComparisons=0;
for(let n=0;n<8;n++){
 const tags=[n&1,(n>>1)&1,(n>>2)&1];
 const mark=birth.map((j,l)=>tags[l]?tag(V[j]):V[j]);
 const old=V.slice(0,2).concat(V.slice(0,2).map(tag)), D=det(old);
 const Q=(...a)=>frac(det(old.concat(a)),D);
 const singles=mark.map(a=>Q(a)), pair=[Q(mark[0],mark[1]),Q(mark[0],mark[2]),Q(mark[1],mark[2])], triple=Q(...mark);
 const k=JSON.stringify([singles,pair]);
 ck(!control.has(k)||control.get(k)===triple,"native three-mark ambiguity");
 control.set(k,triple);allocation.push({tags,singles,pair,triple});
 for(let i=0;i<6;i++) {
  const prior=V.slice(0,i).concat(V.slice(0,i).map(tag));
  const live=mark.filter((_,k)=>i<=birth[k]);
  for(const p of [2n,7n])for(let h=1;h<=4;h++){
   const w=h*(2*i+live.length)-(p===2n?2*Math.min(i,2):0);
   ck(len(prior.concat(live),p,h)===w,"raw marked cap mismatch");capComparisons++;
  }
 }
}
ck(control.size===4,"wrong class count");
const [x,y,z]=birth.map(j=>V[j]);
const old=V.slice(0,2), denom=det(old);
function numerator(u,v) {
 // Actual Schur complement with the 2×2 old Gram, times its determinant.
 const a=dot(u,old[0]),b=dot(u,old[1]),c=dot(v,old[0]),d=dot(v,old[1]);
 const g11=dot(old[0],old[0]),g12=dot(old[0],old[1]),g22=dot(old[1],old[1]);
 return denom*dot(u,v)-(a*(g22*c-g12*d)+b*(g11*d-g12*c));
}
const crossed=[numerator(x,y),numerator(x,z),numerator(y,z)];
ck(JSON.stringify(crossed.map(v=>frac(v,denom)))===JSON.stringify(["1/8","-1/4","-1/4"]),"wrong signed native triangle");
console.log(JSON.stringify({silentScaleOne:46,literalPointUnits,namedProbeRows:a.probeCount,capComparisons,crossed:crossed.map(v=>frac(v,denom)),allocation}));
