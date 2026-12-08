"use strict";
// A143: exact truncated cyclotomic moment, without looping over p^r residues.
// The cohomological order interpretation requires the AP43/AP48 comparison
// and the good-normalization odd prime range. This is not a nonvanishing theorem.
function mod(x,M){return ((x%M)+M)%M}
function power(x,n,M){let a=1n;x=mod(x,M);while(n){if(n&1n)a=a*x%M;x=x*x%M;n>>=1n}return a}
function inv(x,M){let a=1n,b=0n,y=M;x=mod(x,M);while(y){let q=x/y;[x,y]=[y,x-q*y];[a,b]=[b,a-q*b]}if(x!==1n)throw Error("nonunit");return mod(a,M)}
function bin(n,j){if(j<0||j>n)return 0n;let c=1n;for(let i=1;i<=j;i++)c=c*BigInt(n+1-i)/BigInt(i);return c}
function alternatingMoments(N,r,M){
 // Prefix 0,1,...,n-1 with signed powers through degree r-1.
 let n=0n,U=Array(r).fill(0n);
 const B=Array.from({length:r},(_,j)=>Array(j+1).fill(1n));
 for(let j=2;j<r;j++)for(let h=1;h<j;h++)B[j][h]=mod(B[j-1][h-1]+B[j-1][h],M);
 for(const bit of N.toString(2)){
  let powers=Array(r).fill(1n);for(let j=1;j<r;j++)powers[j]=powers[j-1]*n%M;
  let sign=(n&1n)?-1n:1n;
  let V=U.map((v,j)=>mod(v+sign*U.slice(0,j+1).reduce((s,w,h)=>s+B[j][h]*powers[j-h]*w,0n),M));
  n*=2n;
  if(bit==="1"){let z=1n;for(let j=0;j<r;j++){V[j]=mod(V[j]+z,M);z=z*n%M}n++}
  U=V;
 }
 if(n!==N)throw Error("prefix");
 return U;
}
function fastMoment(p,n,r){
 p=BigInt(p);n=BigInt(n);
 if(p<3n||p%2n===0n||n<1n||!Number.isSafeInteger(r)||r<1)throw Error("scope: p odd prime, n positive");
 const M=p**BigInt(r),N=p**BigInt(r-1),U=alternatingMoments(N,r,M);
 let W=Array(r).fill(0n),c=1n,q=1n;
 for(let j=0;j<r;j++){
  if(j){c=c*(n+BigInt(j-1))/BigInt(j);q=q*p%M}
  W[j]=mod((j%2?-1n:1n)*c*q*U[j],M);
 }
 let L=0n;
 for(let a=1n;a<p;a++){
  const z=inv(a,M);let T=W[r-1];
  for(let j=r-2;j>=0;j--)T=mod(W[j]+z*T,M);
  L+=((a&1n)?-1n:1n)*power(z,n,M)*T;
  L=mod(L,M);
 }
 return mod(L*inv(2n,M),M);
}
function directMoment(p,n,r){
 p=BigInt(p);n=BigInt(n);const M=p**BigInt(r);let L=0n;
 for(let a=1n;a<M;a++)if(a%p!==0n)L=mod(L+((a&1n)?-1n:1n)*power(inv(a,M),n,M),M);
 return mod(L*inv(2n,M),M);
}
function truncatedOrder(x,p,r){p=BigInt(p);if(!x)return r;let j=0;while(j<r&&x%p===0n){j++;x/=p}return j}
function selftest(){
 let momentChecks=0,prefixChecks=0;
 for(const p of [3,5,7,11,13,17,19,23,29,31,37,41]){
  for(const n of [3,5,7,9,13,19])for(let r=1;r<=4&&p**r<=20000;r++){
   if(fastMoment(p,n,r)!==directMoment(p,n,r))throw Error("moment mismatch");
   momentChecks++;
  }
 }
 for(let N=0;N<=40;N++)for(let r=1;r<=8;r++){
  const M=97n**3n;let U=alternatingMoments(BigInt(N),r,M);
  for(let j=0;j<r;j++){let v=0n;for(let b=0;b<N;b++)v+=(b%2?-1n:1n)*BigInt(b)**BigInt(j);if(U[j]!==mod(v,M))throw Error("prefix mismatch");prefixChecks++}
 }
 const deep=[];
 for(const p of [11,13,37,59,101]){
  const n=5,r=64,L=fastMoment(p,n,r),small=fastMoment(p,n,2);
  if(mod(L,BigInt(p)**2n)!==small)throw Error("restriction mismatch");
  deep.push({p,n,r,truncatedOrder:truncatedOrder(L,p,r),modP2:String(small)});
 }
 return {momentChecks,prefixChecks,deep};
}
if(require.main===module)console.log(JSON.stringify(selftest(),null,2));
module.exports={fastMoment,truncatedOrder,selftest};
