'use strict';
const assert=require('node:assert/strict');
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n;
const w0=M-1n,w1=2n*(2n*M+1n),nA=4804584757n*w0,nC=1254014690n*w1;
const A=Number(nA)/79022710,C=Number(nC)/79022710;
const B=-2429595052/79022710*Math.sqrt(Number(w0*w1));
const low=(A+C-Math.hypot(A-C,2*B))/2;
const k=3n,d=(k+2n)**2n*(nA+nC)**2n-16n*(k+1n)*nA*nC;
assert.equal(d%11n,8n);
assert.equal(Array.from({length:11},(_,j)=>j*j%11).includes(8),false);
const t=(Number(k+2n)*(A+C)+Math.sqrt(Number(d))/79022710)/4;
assert(Math.abs(3*(A/(t-A)+C/(t-C))-2)<1e-12);
const sites=[7,11,19], gcd=(a,b)=>b?gcd(b,a%b):a;
const counts=[];
for(const p of [...sites,23])for(let h=1;h<=5;h++){
 const q=p**h;
 const kers=sites.map(r=>gcd(r,q));
 // q_kappa fixes the sum of coefficients. q_c forces absence of wrong component.
 // Private witness rows impose r a_r=0 per lower field.
 const rankLine=kers.reduce((n,x)=>n*x,1);
 let support=0,wrong=0;
 for(let a=0;a<q;a++){
  if(sites.includes(p)?p*a%q===0:a===0)support++;
  if(2*a%q===0)wrong++;
 }
 assert.equal(rankLine,support);assert.equal(wrong,1);
 counts.push([p,h,support,wrong]);
}
const exponent=49n*121n*361n;
const mockT=w0*w1*exponent;
for(const p of sites)assert.equal(mockT%(BigInt(p)**2n),0n);
console.log(JSON.stringify({M:String(M),sharpK3:t/low,discriminantMod11:String(d%11n),caps:counts}));
