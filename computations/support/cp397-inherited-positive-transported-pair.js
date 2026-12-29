'use strict';
const assert=require('node:assert/strict');
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n;
const w0=M-1n,w1=2n*(2n*M+1n),nA=4804584757n*w0,nC=1254014690n*w1;
const mod=(a,p)=>(a%p+p)%p;
for(const p of [2n,7n,11n,19n,23n])assert.notEqual(w0%p,0n);
for(const p of [7n,11n,19n,23n])assert.notEqual(w1%p,0n);
assert.equal(w1%4n,2n);
const disc=9n*(nA+nC)**2n-32n*nA*nC;
assert.equal(disc%11n,10n);
assert.equal(Array.from({length:11},(_,j)=>j*j%11).includes(10),false);
const A=Number(nA)/79022710,C=Number(nC)/79022710;
const B=-2429595052/79022710*Math.sqrt(Number(w0*w1));
const root=Math.hypot(A-C,2*B);
const low=(A+C-root)/2,high=(A+C+root)/2;
const t=(3*(A+C)+Math.hypot(A+C,2*Math.SQRT2*(A-C)))/4;
assert(t>=A+C&&A+C>high);
assert(Math.abs(A/(t-A)+C/(t-C)-2)<1e-12);
const caps=[];
for(const [p,max] of [[7,5],[11,3],[19,3],[23,3]]){
 for(let h=1;h<=max;h++){
  const q=p**h;
  // Applying the first receiver row forces equal scalar a on either side.
  // Lower L=(1,1,7); moved good=(1,1,0), moved wrong=(1,-1,0).
  let good=0,bad=0;
  for(let a=0;a<q;a++){
   if(7*a%q===0)good++;
   if(7*a%q===0&&2*a%q===0)bad++;
  }
  assert.equal(good,p===7?7:1);assert.equal(bad,1);
  caps.push([p,h,good,bad]);
 }
}
let floorChecks=0;
for(const [a,d] of [[1,5],[2,9],[7,8],[1,1]])for(let k=0;k<=96;k++)for(let j=0;j<=k;j++){
 assert(Math.floor(a*k/d)-Math.floor(a*j/d)<=k-j);
 floorChecks++;
}
console.log(JSON.stringify({M:M.toString(),discriminantMod11:String(mod(disc,11n)),upperOnly:high/low,positivePair:t/low,caps,floorChecks}));
