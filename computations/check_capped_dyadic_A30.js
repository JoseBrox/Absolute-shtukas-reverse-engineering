"use strict";
// A157: extend A152 at t=±4, k divisible by four; all residues actual.
// Requires A146 certified joint radical image and A113/AP42a norm formulas.
const {verify,jointTest,classTest,torsionBound}=require("./check_joint_finite_cohomology.js");
const mod=(a,m)=>(a%m+m)%m;
const bin=(k,j)=>{if(j>k||j<0)return 0n;let x=1n;for(let i=1;i<=j;i++)x=x*BigInt(k-i+1)/BigInt(i);return x};
function vp(k){let n=0;while(k%2===0){k/=2;n++}return n}
function log5(x,N){if(N<=0)return 0n;const m=2n**BigInt(N+2);x=mod(x,m);for(let y=1n,j=0n;j<2n**BigInt(N);j++,y=y*5n%m)if(y===x)return j;throw Error("log5")}
const gens=[[-1n,0n,0n],[5n,1n,0n],[1n,2n,0n],[1n,0n,1n]];
function test(k,sgn){
 if(k%4||k<4||![0,1].includes(sgn))throw Error("scope");
 const t=(sgn?-1n:1n)*4n,n=vp(k),N=n+1,M=2n**BigInt(N),C=torsionBound(2,k,5);
 // At precision 2^N, all root-index polynomial variation vanishes.
 // Sum all rows whose unit Kummer classes can be nonzero.
 const X=Array(k+1).fill(0n), Z=Array(k+1).fill(0n);
 for(let l=1;2*l<N+2;l+=2){
  const lp=log5(1n-t**BigInt(l),N),lm=log5(1n+t**BigInt(l),N);
  for(let j=0;j<=k;j++)X[j]=mod(X[j]+(j===0?lp*BigInt(l)**BigInt(k):0n)-lm*bin(k,j)*BigInt(l)**BigInt(k-j),M);
 }
 // Z' = c'_k + 2 A0* plus moving coefficients divisible by 2^(k+1).
 // The coefficient of each even negative row is 2; norm unit 1+t^l.
 for(let l=2;2*l<N+1;l+=2){
  const lm=log5(1n+t**BigInt(l),N-1);
  for(let j=0;j<=k;j++)Z[j]=mod(Z[j]+2n*lm*bin(k,j)*BigInt(l)**BigInt(k-j),M);
 }
 const actions=[],H=[],ZZ=[];
 for(const [chi,c2,c5] of gens){
  const ct=2n*c2+BigInt(sgn)*(chi-1n)/2n;
  actions.push(Array.from({length:k+1},(_,i)=>Array.from({length:k+1},(_,j)=>i<j?0n:bin(k-j,i-j)*(2n*ct)**BigInt(i-j)*chi**BigInt(j+1))));
  H.push(X.map(x=>mod(c5*x,M)));
  ZZ.push(Z.map((x,j)=>mod(c5*x+(j===k?c2:0n),M)));
 }
 function check(r,N){if(!verify(r.matrix,r.rhs,2n,N+C,r))throw Error("certificate");return r.ok}
 let h=!check(classTest(2n,1,C,actions,H),1);
 let z=[],joint=[];
 for(let B=1;B<=N;B++){
  z.push(check(classTest(2n,B,C,actions,ZZ),B));
  joint.push(check(jointTest(2n,B,0,C,actions,H,ZZ),B));
 }
 if(!h)throw Error("unexpected H");
 return {k,sgn,N,z:z.filter(Boolean).length,joint:joint.filter(Boolean).length,capped:joint[N-1],zCapped:z[N-1],zTests:z,jointTests:joint};
}
function run(){return [4,8,12,16,20,24,28,32,64].flatMap(k=>[0,1].map(s=>test(k,s)))}
if(require.main===module)console.log(JSON.stringify(run(),null,2));
module.exports={run,test};
