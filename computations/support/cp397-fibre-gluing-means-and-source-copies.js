'use strict';
const assert=require('node:assert/strict');
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n,m=M*M,P=7n**8n;
const val=(n,p)=>{let v=0;while(n%p===0n){n/=p;v++;}return v;};
assert.equal(val(2n*m,7n),8);
assert.equal(val(m,7n),8);
const indicatorCount=m/P;
assert(indicatorCount>0n&&indicatorCount<m);
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function f(a,b=1n){a=BigInt(a);b=BigInt(b);const g=gcd(a,b);return[a/g,b/g];}
const add=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]);
const neg=x=>[-x[0],x[1]];
const ER=f(indicatorCount,2n*m), EE=f(1,2), ERE=ER;
assert.deepEqual(add(ERE,neg(mul(ER,EE))),f(1,4n*P));
const mean=f(1,P);
assert.deepEqual(add(mul(EE,mul(mean,mean)),neg(mul(ER,ER))),f(1,4n*P*P));
const mod=(a,p)=>(a%p+p)%p;
function balanced(x){let out=[];x=mod(x,2401);for(let i=0;i<4;i++){const b=mod(x+3,7)-3;out.push(b);x=(x-b)/7;}return out;}
function extract(a,j,n){return mod(a.slice(j,j+n).reduce((s,z,i)=>s+z*7**i,0),7**n);}
let signs=0, packs=0;
for(let x=0;x<2401;x++){
 const a=balanced(x), b=balanced(-x);assert.deepEqual(b,a.map(z=>z===0?0:-z));signs++;
 for(const order of [[2,2],[1,1,2],[1,2,1],[2,1,1],[1,1,1,1],[1,3],[3,1]]){
  let j=0,v=0;for(const n of order){v+=a.slice(j,j+n).reduce((s,z,i)=>s+z*7**i,0)*7**j;j+=n;}
  assert.equal(mod(v,2401),x);packs++;
 }
}
for(const order of [[2,2],[1,1,2],[1,2,1],[2,1,1],[1,1,1,1],[1,3],[3,1]]){
 const seen=new Set();for(let x=0;x<2401;x++){
 const a=balanced(x);let j=0;const labs=[];
 for(const n of order){labs.push(extract(a,j,n));j+=n;}
 seen.add(labs.join(','));
 }
 assert.equal(seen.size,2401);
}
function balancedP(x,p){const a=[],m=(p-1)/2;
 for(let j=0;j<4;j++){const v=mod(x+m,p)-m;a.push(v);x=(x-v)/p;}
 return a;
}
let swaps=0;
for(const p of [7,11,19,23]){
 const n=p**4, p2=p*p, swap=x=>{const a=balancedP(x,p);return mod(a[2]+p*a[3]+p2*a[0]+p2*p*a[1],n);};
 const seen=new Set();
 for(let x=0;x<n;x++){
 const s=swap(x);
 assert.equal(swap(s),x);
 assert.equal(swap(mod(-x,n)),mod(-s,n));
 seen.add((x%p2)*p2+(s%p2));swaps++;
 }
 assert.equal(seen.size,n);
}
const N=f(41,196);
assert.deepEqual(mul(f(1,4),f(41,49)),N);
assert.deepEqual(mul(add(f(5,8),f(19,16)),f(1,2)),f(29,32));
assert.deepEqual(mul(add(f(13,16),f(14,16)),f(1,2)),f(27,32));
console.log(JSON.stringify({swaps,specimenSize:String(2n*m),fibreSize:String(m),jointUniformDepthBudget:4,signs,packs,rawCovarianceDenom:String(4n*P),rawVarianceLostDenom:String(4n*P*P),minimizerMeanPole:8,stackNorm:Number(N[0])/Number(N[1])}));
