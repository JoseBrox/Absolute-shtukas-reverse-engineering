"use strict";
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
const q=(p,d=1n)=>{p=BigInt(p);d=BigInt(d);if(d<0n){p=-p;d=-d;}const g=gcd(p,d);return [p/g,d/g];};
const f=a=>q(a),add=(a,b)=>q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),lt=(a,b)=>sub(a,b)[0]<0n;
const show=a=>a.map(String).join("/"), sum=xs=>xs.reduce(add,q(0));
const sets=[[6,14,21],[7,10,24]];
for(const t of sets){
 const prod=t.reduce((r,j)=>mul(r,q(j+1,j)),q(1));
 eq([show(prod),show(q(t.length,4)),show(sum(t.map(j=>q(2*j+1,32))))],["55/42","3/4","85/32"]);
}
eq(sets.map(t=>t.some(j=>j+1>23)),[false,true]);
let cases=0;
for(const a of [2,3])for(let n=1;n<=12;n++){
 const x=Array.from({length:n},(_,i)=>add(f(a),q(2*i+1,2*n)));
 const ranks=x.map(v=>q(2n*v[1],BigInt(n)*v[0]));
 if(!lt(sum(ranks),q(1)))throw Error("stack too large");
 eq(show(sum(x.map(v=>mul(v,q(1,n))))),show(q(2*a+1,2)));
 for(let j=0;j<=4*n;j++){
  const c=add(f(a),q(j,4*n)),R=sum(x.map(v=>mul(q(1,n),lt(v,c)?v:c)));
  const y=sub(c,f(a)),C=sub(c,mul(q(1,2),mul(y,y))),err=sub(R,C);
  if(lt(err,f(0))||lt(q(1,8*n*n),err))throw Error("midpoint bound");
  cases++;
 }
}
console.log(JSON.stringify({equalBandMasses:["log(55/42)","3/4","85/32"],distinguishingThreshold:"23/4",exactQuadratureChecks:cases}));
