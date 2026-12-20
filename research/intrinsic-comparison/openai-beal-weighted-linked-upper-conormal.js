"use strict";
// Ramified quotient controls for the proved valuations, not a model of A_inf.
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
 const data=[false,true].map(opp=>{
  const S=opp?add(one,mon(15*k)):one,s=mul(mon(18*k),S),u=mul(S,sub(one,mul(s,s)));
  const d=opp?add(one,mon(9*k)):one,di=inv(d),d3=mul(mul(di,di),di);
  const nu=mul(mon(0,-8),u),mu=sub(mon(0,-8),mul(mon(36*k),mul(u,d3)));
  const n=mul(mon(54*k),nu),m=mul(mon(60*k),mu),J=mul(mon(6*k),mul(mu,inv(nu)));
  ck([v(n),v(m),v(J)].join()===[54,60,6].map(i=>seen(i*k)).join()&&mul(n,J).join()===m.join(),"kernel");
  const err=opp?add(mon(0,-1),mon(7*k)):add(one,mon(6*k));
  return [nu,add(mul(mon(0,8),mul(d,inv(u))),mul(mon(12*k),err))];
 });
 const [[nu,ku],[nv,kv]]=data;
 for(const a of [0,12*k]){
  const n=mul(mon(54*k-a),nu),np=mul(mon(54*k-a),nv),c=mul(mon(24*k-a),ku),cp=mul(mon(24*k-a),kv);
  ck(v(sub(np,n))===seen(69*k-a)&&v(sub(cp,c))===seen(33*k-a),"opposite differences");
  const det=sub(mul(n,cp),mul(np,c)),other=sub(np,mul(n,mul(kv,inv(ku))));
  ck([v(c),v(other),v(det)].join()===[24*k-a,63*k-a,87*k-2*a].map(seen).join(),"Smith and determinant");
  ck(v(sub(mul(n,c),mul(np,c)))===seen(93*k-2*a),"hostile equal conormals");
 }
}
for(const e of [36,72])for(let h=1;h<=5;h++)check(e,h);
console.log("Passed 10 weighted linked-Beal upper conormal arithmetic controls.");
