// Outward rational certification of the AP-006.3 zero-pair lower bound.
// Node 18+; no packages. All mathematical comparisons use BigInt fractions.
"use strict";
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a;}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denom");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];}
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]], sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
const cmp=(a,b)=>a[0]*b[1]-b[0]*a[1];
function log(n,M=35n){
  const z=Q(n-1n,n+1n), z2=mul(z,z);let p=z,v=Q(0n);
  for(let k=0n;k<M;k++){v=add(v,div(p,Q(2n*k+1n)));p=mul(p,z2);}
  return[mul(Q(2n),v),mul(Q(2n),add(v,div(p,mul(Q(2n*M+1n),sub(Q(1n),z2)))))];
}
function atanInverse(n,M=24n){
  const z=Q(1n,n), z2=mul(z,z);let p=z,v=Q(0n);
  for(let k=0n;k<M;k++){const a=div(p,Q(2n*k+1n));v=k%2n?sub(v,a):add(v,a);p=mul(p,z2);}
  const rem=div(p,Q(2n*M+1n));
  return M%2n?[sub(v,rem),v]:[v,add(v,rem)];
}
function sqrtInterval(x){
  const D=10n**20n;let l=0n,r=2n*D;
  while(l+1n<r){const m=(l+r)/2n;if(m*m*x[1]<=x[0]*D*D)l=m;else r=m;}
  return [Q(l,D),Q(r,D)];
}
function asin(x,M=38n){
  const x2=mul(x,x);let term=x,v=Q(0n);
  for(let k=0n;k<M;k++){
    v=add(v,term);term=mul(term,mul(x2,Q((2n*k+1n)**2n,2n*(k+1n)*(2n*k+3n))));
  }
  return[v,add(v,div(term,sub(Q(1n),x2)))];
}
const [hL,hU]=log(2n),[lL,lU]=log(3n),c=Q(3n,4n),half=Q(1n,2n);
const rL=sub(Q(2n),mul(c,div(lU,hL))), rU=sub(Q(2n),mul(c,div(lL,hU)));
const [rSL]=sqrtInterval(rL),[,rSU]=sqrtInterval(rU);
const aL=div(half,rSU),aU=div(half,rSL);
const bL=div(sub(rL,half),rSU),bU=div(sub(rU,half),rSL);
const [aSL]=asin(aL),[,aSU]=asin(aU),[bSL]=asin(bL),[,bSU]=asin(bU);
const [p5L,p5U]=atanInverse(5n),[p239L,p239U]=atanInverse(239n);
const piL=sub(mul(Q(16n),p5L),mul(Q(4n),p239U));
const piU=sub(mul(Q(16n),p5U),mul(Q(4n),p239L));
const lo=div(sub(aSL,bSU),mul(Q(2n),piU)), hi=div(sub(aSU,bSL),mul(Q(2n),piL));
const d=10n**14n,L=3750246243122n,U=3750246243123n;
if(cmp(lo,Q(L,d))<=0n||cmp(hi,Q(U,d))>=0n)throw Error("precision assertion");
console.log("certified 0.03750246243122 < lower endpoint < 0.03750246243123");