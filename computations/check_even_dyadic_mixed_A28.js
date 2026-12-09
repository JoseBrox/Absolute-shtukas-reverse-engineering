"use strict";
// A28 actual mixed congruences for t=+-2^d 5^v; v positive odd, d even.
// Generators of the certified joint radical image (chi,c_2,c_5).
const {solveMod,verify,jointTest}=require("./check_joint_finite_cohomology.js");
const {mixedTest}=require("./check_mixed_membership_A26.js");
const mod=(a,m)=>(a%m+m)%m;
const bin=(k,j)=>{if(j>k||j<0)return 0n;let x=1n;for(let i=1;i<=j;i++)x=x*BigInt(k-i+1)/BigInt(i);return x;};
function vp(n){if(n===0n)return Infinity;let a=0;while(n%2n===0n){n/=2n;a++}return a}
function powmod(x,n,m){let a=1n;for(;n;n>>=1n,x=x*x%m)if(n&1n)a=a*x%m;return a}
function log5(x,N){const m=2n**BigInt(N+2);x=mod(x,m);if(x%4n!==1n)throw Error("unit");let y=1n;for(let j=0n;j<2n**BigInt(N);j++,y=y*5n%m)if(y===x)return j;throw Error("log5")}
const gens=[[-1n,0n,0n],[5n,1n,0n],[1n,2n,0n],[1n,0n,1n]];
function invodd(a,m){if(a%2n!==1n)throw Error("nonodd");return powmod(a,m/2n-1n,m)}
function test(k,d,v,sgn,B){
 const a=vp(BigInt(d)),s=d-1,N=a+s+B,C=2+Math.floor(Math.log2(k+1));
 if(d%2!==0||d<2||v<1||v%2!==1||a>2||B<1||B>a||N>vp(BigInt(k))+1||N>d+3)throw Error("scope");
 const t=(sgn?-1n:1n)*(2n**BigInt(d))*(5n**BigInt(v)),lp=log5(1n-t,N),lm=log5(1n+t,N);
 const M=2n**BigInt(N),Ma=2n**BigInt(a),MB=2n**BigInt(B);
 const actions=[],eta=[],H=[],Z=[];
 const bs=Array.from({length:k+1},(_,j)=>bin(k,j));
 const refs=Array.from({length:k+1},(_,j)=>mod(bin(k+1,j+1)*invodd(BigInt(k+1),Ma),Ma));
 for(const [chi,c2,c5] of gens){
  const ct=BigInt(d)*c2+BigInt(v)*c5+BigInt(sgn)*(chi-1n)/2n;
  actions.push(Array.from({length:k+1},(_,i)=>Array.from({length:k+1},(_,j)=>i<j?0n:bin(k-j,i-j)*(2n*ct)**BigInt(i-j)*chi**BigInt(j+1))));
  Z.push(Array.from({length:k+1},(_,j)=>j===k?mod(c2,MB):0n));
  eta.push(Array.from({length:k+1},(_,j)=>mod(refs[j]*2n**BigInt(j)*ct**BigInt(j+1)+(j===k?2n*c2:0n),Ma)));
  H.push(Array.from({length:k+1},(_,j)=>mod((j===0?lp*c5:0n)-lm*c5*bs[j]-(j===k?2n**BigInt(d+2)*c2:0n),M)));
 }
 const o=mixedTest(solveMod,2n,B,a,s,C,actions,eta,H,Z);
 if(!verify(o.matrix,o.rhs,2n,o.exponent,o))throw Error("certificate");
 // A132 joint test with eta itself as the target computes plane order.
 // It needs the same eta mod 2^B and H mod 2^(s+B), both supplied.
 const plane=jointTest(2n,B,s,C,actions,H,eta);
 if(!verify(plane.matrix,plane.rhs,2n,B+s+C,plane))throw Error("plane certificate");
 return {k,d,v,sgn,B,ok:o.ok,plane:plane.ok,solution:o.ok?o.solution.slice(-2).map(String):undefined};
}
function run(){
 let results=[];
 for(const k of [4,8,12,16,20,24,28,32,64])for(const v of [1,3])for(const sgn of [0,1])results.push(test(k,2,v,sgn,1));
 for(const k of [64])for(const d of [4,6])for(const sgn of [0,1])for(let B=1;B<=vp(BigInt(d));B++)results.push(test(k,d,1,sgn,B));
 return results;
}
if(require.main===module)console.log(JSON.stringify(run(),null,2));
module.exports={run,test};