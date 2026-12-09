"use strict";
// A31: compressed alternate Mazur smoothing; p odd prime, k positive even.
// Uses CB53/CB62 and RA75 for the actual unsmoothed cohomology order.
const {fastMoment,truncatedOrder}=require("./check_cyclotomic_truncation_A27.js");
function mod(x,M){return ((x%M)+M)%M}
function power(x,n,M){let a=1n;x=mod(x,M);while(n){if(n&1n)a=a*x%M;x=x*x%M;n>>=1n}return a}
function inv(x,M){let a=1n,b=0n,y=M;x=mod(x,M);while(y){let q=x/y;[x,y]=[y,x-q*y];[a,b]=[b,a-q*b]}if(x!==1n)throw Error("nonunit");return mod(a,M)}
function pascal(r,M){const B=Array.from({length:r},(_,j)=>Array(j+1).fill(1n));for(let j=2;j<r;j++)for(let h=1;h<j;h++)B[j][h]=mod(B[j-1][h-1]+B[j-1][h],M);return B}
function prefix(N,r,M,B){let n=0n,S=Array(r).fill(0n);for(const bit of N.toString(2)){let P=Array(r).fill(1n);for(let j=1;j<r;j++)P[j]=P[j-1]*n%M;
 let V=S.map((v,j)=>mod(v+S.slice(0,j+1).reduce((s,w,h)=>s+B[j][h]*P[j-h]*w,0n),M));n*=2n;
 if(bit==="1"){let z=1n;for(let j=0;j<r;j++){V[j]=mod(V[j]+z,M);z=z*n%M}n++}S=V;
}if(n!==N)throw Error("prefix");return S}
function ceil(x,y){return x>=0n?(x+y-1n)/y:x/y}
function min(x,y){return x<y?x:y}function max(x,y){return x>y?x:y}
function smoothed(p,k,r,c){
 p=BigInt(p);k=BigInt(k);c=BigInt(c);if(p<3n||p%2n===0n||c<1n||c>=p||k<2n||k%2n||!Number.isSafeInteger(r)||r<1)throw Error("scope");
 const M=p**BigInt(r),N=M/p,n=k+1n,B=pascal(r,M),half=inv(2n,M),V=Array(r);let coeff=1n,q=1n;
 for(let j=0;j<r;j++){if(j){coeff=coeff*(n+BigInt(j-1))/BigInt(j);q=q*p%M}V[j]=mod((j%2?-1n:1n)*coeff*q,M)}
 let sum=0n;
 for(let a=1n;a<p;a++){
  let z=inv(a,M),zpow=power(z,n,M),W=Array(r);for(let j=0;j<r;j++){W[j]=V[j]*zpow%M;zpow=zpow*z%M}
  let old=Array(r).fill(0n),last=0n;
  // b=a+p*j, interval for floor(c*b/M)=t
  for(let t=0n;t<c;t++){
   const end=min(N,max(0n,ceil(ceil((t+1n)*M,c)-a,p)));
   if(end<last)throw Error("interval order");
   if(end!==last){const next=prefix(end,r,M,B);let subtotal=0n;
    for(let i=0;i<r;i++)subtotal=mod(subtotal+W[i]*(next[i]-old[i]),M);
    sum=mod(sum+((c-1n)*half-t)*subtotal,M);old=next;last=end}
  }if(last!==N)throw Error("interval coverage")
 }
 return mod(sum*power(inv(c,M),n,M),M)
}
function direct(p,k,r,c){p=BigInt(p);k=BigInt(k);c=BigInt(c);const M=p**BigInt(r),half=inv(2n,M);let sum=0n;
 for(let b=1n;b<M;b++)if(b%p!==0n){const a=c*b%M;sum=mod(sum+((c-1n)*half-(c*b/M))*power(inv(a,M),k+1n,M),M)}return sum}
function intrinsic(p,k,r){p=BigInt(p);k=BigInt(k);if(k%(p-1n)===0n)return 0;
 let c=2n;while(power(c,k,p)===1n)c++;if(c>=p)throw Error("nontrivial branch");
 return truncatedOrder(smoothed(p,k,r,c),p,r)}
function selftest(){
 let directChecks=0,identityChecks=0,orderChecks=0,prefixChecks=0;const P=[3,5,7,11,13,17,19,23,29,31,37];
 for(let N=0;N<=30;N++){const M=97n**3n,B=pascal(6,M),S=prefix(BigInt(N),6,M,B);for(let j=0;j<6;j++){let v=0n;for(let b=0;b<N;b++)v+=BigInt(b)**BigInt(j);if(S[j]!==v%M)throw Error("prefix test");prefixChecks++}}
 for(const p of P)for(let k=2;k<=26;k+=2)for(let r=1;r<=3&&p**r<=30000;r++){
  const M=BigInt(p)**BigInt(r),F2=fastMoment(p,k+1,r);let c=p>3?3:2;
  for(const s of new Set([2,c,p-1])){const Fc=smoothed(p,k,r,s);
   if(Fc!==direct(p,k,r,s))throw Error("direct "+[p,k,r,s]);directChecks++;
   if(mod((1n-power(inv(BigInt(s),M),BigInt(k),M))*F2,M)!==mod((1n-power(inv(2n,M),BigInt(k),M))*Fc,M))throw Error("smoothing");identityChecks++;
  }
  let e=0,n=2n**BigInt(k)-1n;while(n%BigInt(p)===0n){e++;n/=BigInt(p)}
  const j0=intrinsic(p,k,r);
  const old=truncatedOrder(fastMoment(p,k+1,r+e),p,r+e)+(k%(p-1)===0?1+valuation(k,p):0)-e;
  if(j0!==Math.min(r,old))throw Error("order");orderChecks++;
 }
 const deep=[];
 for(const [p,k] of [[37,4],[31,10],[11,4],[13,4],[59,44],[101,32]]){const r=24,j0=intrinsic(p,k,r);
  if(intrinsic(p,k,4)!==Math.min(j0,4))throw Error("deep");deep.push({p,k,r,j0})}
 return {prefixChecks,directChecks,identityChecks,orderChecks,deep};
}
function valuation(k,p){let v=0;while(k%p===0){k/=p;v++}return v}
if(require.main===module)console.log(JSON.stringify(selftest(),null,2));
module.exports={smoothed,intrinsic,selftest};
