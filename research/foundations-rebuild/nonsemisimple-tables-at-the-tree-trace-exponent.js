#!/usr/bin/env node
"use strict";
function auditNonsemisimple(){
const ck=(b,s)=>{if(!b)throw Error(s)};
const add=(a,b)=>a.map((x,i)=>x+b[i]), same=(a,b)=>a.every((x,i)=>x===b[i]);
const S=[[0,0],[1,0],[0,1],[2,0],[1,1]];
const deg=a=>a.reduce((z,x)=>z+x,0), words=(d,n)=>n?words(d,n-1).flatMap(w=>Array.from({length:d},(_,i)=>w.concat(i))):[[]];
let local=0,monomialPower=0,metricPower=0,assoc=0,rootFilters=0;
for(const n of [1,2]){
 const q=5n**BigInt(2*n), Q=q**3n, mod=x=>(x%Q+Q)%Q;
 function inv(x){let a=mod(x),b=Q,u=1n,v=0n;while(b){let z=a/b;[a,b]=[b,a%b];[u,v]=[v,u-z*v];}ck(a===1n,"Newton denominator is not a unit");return mod(u);}
 const V=S.map(b=>S.map(a=>a.reduce((z,k,i)=>z*Array.from({length:k},(_,j)=>BigInt(b[i]-j)).reduce((x,y)=>x*y,1n),1n)));
 const Vi=V.map(r=>r.map(()=>0n));
 for(let j=0;j<S.length;j++)for(let i=0;i<S.length;i++){
  const t=V[i].slice(0,i).reduce((s,x,k)=>s+x*Vi[k][j],0n);Vi[i][j]=mod((BigInt(+(i===j))-t)*inv(V[i][i]));
 }
 const C=S.map((a,i)=>S.map((b,j)=>S.map((c,k)=>{
  const e=deg(a)+deg(b)-deg(c), v=mod(V.reduce((r,x,h)=>r+x[i]*x[j]*Vi[k][h],0n));
  ck(e>=0||v===0n,"negative Laurent coefficient");
  if(e===0)ck(v===BigInt(+same(add(a,b),c)),"wrong Newton constant");local++;return [e,v];
 })));
 for(const a of words(S.length,n))for(const b of words(S.length,n))for(const c of words(S.length,n)){
  const [exp,coef]=a.reduce(([e,v],x,i)=>{let [g,w]=C[x][b[i]][c[i]];return [e+g,mod(v*w)];},[0,1n]);
  ck(exp<0?coef===0n:true,"negative power after tensor product");
  ck(mod(q*q*(exp===0?coef:0n))===q*q*BigInt(+a.every((x,i)=>same(add(S[x],S[b[i]]),S[c[i]]))),"wrong actual fixed-modulus monomial coordinate");monomialPower++;
 }
 for(let e=0;e<=4*n;e++){
  const cnt=Array(11).fill(0);for(let j=0;j<11;j++)cnt[(e*j)%11]++;
  ck(e===0?cnt[0]===11:cnt.every(x=>x===1),"bad root filter");rootFilters++;
 }
}
for(const wf of [(i,j)=>+(i!==j),(i,j)=>Math.max(0,j-i)]){
 const d=3, N=d*d, E=Array.from({length:N},(_,u)=>[Math.floor(u/d),u%d]);
 const times=(u,v)=>{if(u<0||v<0)return -1;let [i,j]=E[u],[p,k]=E[v];return j===p&&wf(i,j)+wf(j,k)===wf(i,k)?i*d+k:-1;};
 for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let c=0;c<N;c++){ck(times(times(a,b),c)===times(a,times(b,c)),"associativity");assoc++;}
 for(const n of [1,2]){
  const q=BigInt(N)**BigInt(2*n);
  for(const a of words(N,n))for(const b of words(N,n))for(const c of words(N,n)){
   let zero=false, h=0;
   for(let j=0;j<n;j++){let [i,k]=E[a[j]],[l,m]=E[b[j]],[p,r]=E[c[j]];if(k!==l||p!==i||r!==m)zero=true;else h+=wf(i,k)+wf(k,m)-wf(i,m);}
   ck(h>=0,"metric weight triangle");
   const value=zero||h!==0?0n:q*q;
   ck(value===q*q*BigInt(+a.every((x,j)=>times(x,b[j])===c[j])),"fixed-modulus metric coordinate");metricPower++;
  }
 }
}
return {local,monomialPower,metricPower,assoc,rootFilters};
}
console.log(JSON.stringify(auditNonsemisimple()));
