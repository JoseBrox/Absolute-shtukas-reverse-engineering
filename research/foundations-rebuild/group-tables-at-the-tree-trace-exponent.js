#!/usr/bin/env node
"use strict";
function audit(){
const check=(x,m)=>{if(!x)throw Error(m)};
const perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter(y=>y!==x)).map(p=>[x,...p])):[[]];
const G=perms([0,1,2]),mul=(a,b)=>b.map(j=>a[j]),id="0,1,2";
const sign=g=>BigInt((+(g[0]>g[1])+ +(g[0]>g[2])+ +(g[1]>g[2]))%2?-1:1);
const rho=g=>[0,1].map(i=>[0,1].map(j=>BigInt(+(g[j]===i)- +(g[2]===i))));
const mm=(A,B)=>A.map(a=>B[0].map((_,j)=>a.reduce((z,x,i)=>z+x*B[i][j],0n)));
const tr=A=>A.reduce((z,r,i)=>z+r[i],0n);
const ch=(g,h,k)=>1n+sign(g)*sign(h)*sign(k)+2n*tr(mm(mm(rho(g),rho(h)),rho(k)));
const fixed=(g,h,k)=>mul(mul(g,h),k).join()===id;
let characters=0, groupPower=0, route=0;
for(const g of G)for(const h of G)for(const k of G){check(ch(g,h,k)===(fixed(g,h,k)?6n:0n),"regular character");characters++;}
const pairs=G.flatMap(a=>G.map(b=>[a,b]));
const q=36n, mod=q**3n, norm=(v,r)=>(v%r+r)%r;
for(const g of pairs)for(const h of pairs)for(const k of pairs){
 const a=ch(g[0],h[0],k[0])*ch(g[1],h[1],k[1])*q*q/36n;
 const b=fixed(g[0],h[0],k[0])&&fixed(g[1],h[1],k[1])?q*q:0n;
 check(norm(a,mod)===norm(b,mod),"standard modulus at two powers");groupPower++;
}
for(const [s,ds] of [[5,[0,1]],[11,[0,1,3,4]]]){
 const parts=Array.from({length:s},(_,x)=>ds.map(d=>[x,(x+d)%s,(x+2*d)%s])).flat();
 for(const a of parts)for(const b of parts)for(const c of parts){
  const hit=a[1]===b[1]&&b[2]===c[2]&&c[0]===a[0];
  check(hit===(a===b&&b===c),"induced label routing");route++;
 }
}
return {characters,groupPower,route};
}
console.log(JSON.stringify(audit()));
