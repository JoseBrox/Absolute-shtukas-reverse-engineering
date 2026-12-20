"use strict";
// Exact ramified-quotient controls of valuation patterns, not a reconstruction of A_inf.
function v3(x){if(!x)return Infinity;let t=0;while(x%3===0){x/=3;t++}return t}
function check(e,h){
 const k=e/36,q=3**h;
 const mod=x=>((x%q)+q)%q;
 const mon=(i,x=1)=>Array.from({length:e},(_,j)=>j===i%e?mod(x*3**Math.floor(i/e)):0);
 const add=(a,b)=>a.map((x,j)=>mod(x+b[j])),sub=(a,b)=>a.map((x,j)=>mod(x-b[j]));
 function mul(a,b){const c=mon(0,0);for(let i=0;i<e;i++)if(a[i])for(let j=0;j<e;j++)if(b[j])c[(i+j)%e]=mod(c[(i+j)%e]+a[i]*b[j]*(i+j>=e?3:1));return c}
 const one=mon(0),v=a=>Math.min(...a.map((x,i)=>i+e*v3(x))),seen=i=>i<e*h?i:Infinity;
 const ck=(ok,msg)=>{if(!ok)throw Error(msg+" at "+e+","+h)};
 function inv(z){
  let x=1;while(x<q&&mod(x*z[0])!==1)x++;
  ck(x<q,"not a unit");const c=mon(0,x),d=sub(one,mul(z,c));let a=one,t=one;
  for(let i=0;i<e*h;i++){t=mul(t,d);a=add(a,t);if(!t.some(Boolean))break}
  const out=mul(a,c);ck(mul(out,z).join()===one.join(),"inverse");return out;
 }

 let gates=0, fibres=0;
 const vals=[false,true].map(opp=>{
  const S=opp?add(one,mon(15*k)):one,s=mul(mon(18*k),S),u=mul(S,sub(one,mul(s,s)));
  const d=opp?add(one,mon(9*k)):one,d3=mul(mul(d,d),d);
  return {u,lambda:mul(mon(0,-8),mul(d3,inv(u)))};
 });
 const [{u,lambda},{u:up,lambda:lp}]=vals;
 ck(v(sub(lp,lambda))===15*k,"opposite lambda difference unit");
 if(h>=3)for(let j=26*k;j<=43*k;j++){
  const delta=v(mul(mon(3*j-e),sub(lp,lambda)));
  ck((delta>=78*k)===(j>=33*k),"sharp shared-value gate");gates++;
  if(j===33*k)ck(v(mul(mon(3*j-e),lambda))===63*k,"sharp upper evaluation");
 }
 const zeta=mul(up,inv(u));
 ck(v(sub(zeta,one))===15*k,"twist valuation");
 for(const scale of [0,12*k]){
  const A=mul(mon(54*k-scale,-8),u),Ap=mul(mon(54*k-scale,-8),up);
  const noise=mon(96*k-scale,64), cutoff=Math.min(e*h,96*k-scale), minSignal=Math.min(e*h,54*k-scale);
  ck(mul(zeta,A).join()===Ap.join(),"joint conormal");
  ck(v(sub(Ap,mul(zeta,A)))>=cutoff&& (v(mul(zeta,A))>=cutoff)===(cutoff===minSignal),"missing marginal");
  ck(v(noise)===seen(96*k-scale),"fixed literal raw noise");
  const len=cutoff-minSignal;
  ck(len===Math.max(0,Math.min(e*h,96*k-scale)-(54*k-scale)),"visible length");
  if(h===2&&scale===12*k)ck(len===30*k,"physical h=2");
  if(h>=3)ck(len===42*k,"stabilized");
  fibres++;
 }
 return [gates,fibres];
}
let g=0,f=0;
for(const e of [36,72])for(let h=1;h<=5;h++){const [a,b]=check(e,h);g+=a;f+=b}
console.log(JSON.stringify({gates:g,twistAndMarginalControls:f}));
