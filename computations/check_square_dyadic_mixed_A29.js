"use strict";
// A29: depth 2, t = (+/-)4*5^v, v even, k divisible by four.
// Certified A146 image of (chi,c2,c5); torsion allowance uses det(A(5)-1).
const {verify,jointTest,classTest,torsionBound}=require("./check_joint_finite_cohomology.js");
const mod=(a,m)=>(a%m+m)%m;
const bin=(k,j)=>{if(j>k||j<0)return 0n;let x=1n;for(let i=1;i<=j;i++)x=x*BigInt(k-i+1)/BigInt(i);return x};
function log5(x,N){const m=2n**BigInt(N+2);x=mod(x,m);for(let y=1n,j=0n;j<2n**BigInt(N);j++,y=y*5n%m)if(y===x)return j;throw Error("log5")}
const gens=[[-1n,0n,0n],[5n,1n,0n],[1n,2n,0n],[1n,0n,1n]];
function test(k,v,sgn){
 if(k%4||k<4||v<0||v%2)throw Error("scope");
 const t=(sgn?-1n:1n)*4n*5n**BigInt(v),N=3,M=8n,C=torsionBound(2,k,5);
 const lp=log5(1n-t,N),lm=log5(1n+t,N);
 const actions=[],eta=[],H=[],Z=[];
 for(const [chi,c2,c5] of gens){
  const ct=2n*c2+BigInt(v)*c5+BigInt(sgn)*(chi-1n)/2n;
  actions.push(Array.from({length:k+1},(_,i)=>Array.from({length:k+1},(_,j)=>i<j?0n:bin(k-j,i-j)*(2n*ct)**BigInt(i-j)*chi**BigInt(j+1))));
  Z.push(Array.from({length:k+1},(_,j)=>j===k?mod(c2,M):0n));
  eta.push(Array.from({length:k+1},(_,j)=>j===0?mod(ct,2n):0n));
  H.push(Array.from({length:k+1},(_,j)=>mod(c5*((j===0?lp:0n)-lm*bin(k,j)),M)));
 }
 function check(r,N){if(!verify(r.matrix,r.rhs,2n,N+C,r))throw Error("certificate");return r.ok}
 const primH=!check(classTest(2n,1,C,actions,H),1);
 const plane=check(jointTest(2n,1,0,C,actions,H,eta),1);
 const ordZ=[1,2,3].map(B=>check(classTest(2n,B,C,actions,Z),B));
 const joint=[1,2,3].map(B=>check(jointTest(2n,B,0,C,actions,H,Z),B));
 if(!primH||!plane)throw Error("unexpected plane");
 return {k,v,sgn,ordZ:ordZ.filter(Boolean).length,joint:joint.filter(Boolean).length,capped:joint[2]};
}
function run(){let R=[];for(const k of [4,8,12,16,20,24,28,32,64])for(const v of [0,2,4,6])for(const sgn of [0,1])R.push(test(k,v,sgn));return R}
if(require.main===module)console.log(JSON.stringify(run(),null,2));
module.exports={run,test};
