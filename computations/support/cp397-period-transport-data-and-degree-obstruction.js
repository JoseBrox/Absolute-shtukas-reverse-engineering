'use strict';
const assert=require('node:assert/strict');
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n,a=1n+M/7n**3n;
const mod=(a,p)=>(a%p+p)%p;
function pow(a,n,p){let x=1n;while(n){if(n%2n)x=x*a%p;a=a*a%p;n/=2n;}return x;}
assert(a<M);
assert.equal((a-1n)%7n,0n);assert.notEqual((a-1n)%49n,0n);
assert.equal(pow(3n,6n,7n),1n);assert.notEqual(pow(3n,3n,7n),1n);assert.notEqual(pow(3n,2n,7n),1n);
const orders=[];
for(let h=1n;h<=4n;h++){
 const p=7n**h,n=7n**(h-1n);
 assert.equal(pow(a,n,p),1n);
 if(h>1n)assert.notEqual(pow(a,n/7n,p),1n);
 orders.push(String(n));
}
assert.equal(pow(a,7n,49n),1n);
assert.notEqual(a%49n,1n);
const gmul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const gpow7=x=>Array.from({length:7}).reduce(r=>gmul(r,x),[1n,0n]);
function Q(x){const v=gpow7(x);const u=[x[0]-v[0],-x[1]-v[1]];assert(u.every(z=>z%7n===0n));return u.map(z=>z/7n);}
let checks=0;
for(let k=0n;k<=14n;k++)for(let c=-14n;c<=14n;c++){
 if(c===0n)continue;
 const x=[k,c], q=Q(x),s=Q(x.map(z=>a*z)),u=(a-1n)/7n;
 assert.equal(mod(s[0]-q[0],7n),mod(u*k,7n));
 assert.equal(mod(s[1]-q[1],7n),mod(-u*c,7n));
 checks++;
}
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function f(a,b=1n){a=BigInt(a);b=BigInt(b);const g=gcd(a,b);return[a/g,b/g];}
const add=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>f(x[0]*y[0],x[1]*y[1]);
const linear=add(f(1,20),f(2,77));
const source=add(mul(linear,f(1,7)),mul(f(1,110),f(41,49)));
assert.deepEqual(source,f(199,10780));
assert.deepEqual(add(f(1),f(1,4)),f(5,4));
assert.deepEqual(mul(add(f(1),f(1,4)),f(3,70)),f(3,56));
assert.deepEqual(mul(add(f(1),f(1,8)),f(3,70)),f(27,560));
assert.deepEqual(mul(f(1,4),f(41,49)),f(41,196));
let momentChecks=0;
for(let d=1;d<=8;d++)for(let m=0;m<d;m++){
 let sum=0n;
 for(let j=0;j<2**d;j++){
   const sign=j.toString(2).replaceAll('0','').length%2?-1n:1n;
   sum+=sign*BigInt(j)**BigInt(m);
 }
 assert.equal(sum,0n);momentChecks++;
}
console.log(JSON.stringify({momentChecks,M:String(M),primitiveRayOrders:orders,carriesLiftChecks:checks,transportedRationalPart:source.map(String).join('/'),fixedBandSwap:['3/56','27/560']}));
