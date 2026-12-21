#!/usr/bin/env node
'use strict';
// Exact rational enclosures for the two e127 source prices.
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];}
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),inv=a=>Q(a[1],a[0]),div=(a,b)=>mul(a,inv(b)),lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
function isqrt(x){if(x<2n)return x;let r=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){const s=(r+x/r)>>1n;if(s>=r)return r;r=s;}}
const D=10n**18n;
function sqrt(a){const f=isqrt(a[0]*D*D/a[1]);return[Q(f,D),Q(f+1n,D)];}
// Alternating arctangent and the positive log series with geometric tail bound.
function atan(q){let a=Q(0);for(let n=0;n<=17;n++)a=add(a,Q((-1n)**BigInt(n),(2n*BigInt(n)+1n)*q**(2n*BigInt(n)+1n)));return[a,add(a,Q(1n,37n*q**37n))];}
const p5=atan(5n),p239=atan(239n),p=[sub(mul(Q(16),p5[0]),mul(Q(4),p239[1])),sub(mul(Q(16),p5[1]),mul(Q(4),p239[0]))];
let ell=Q(0);for(let n=0;n<=21;n++)ell=add(ell,Q(2n,(2n*BigInt(n)+1n)*3n**(2n*BigInt(n)+1n)));
const L=[ell,add(ell,Q(9n,4n*45n*3n**45n))],RR=[inv(L[1]),inv(L[0])];
const sig=[sqrt(L[0])[0],sqrt(L[1])[1]],rp=[sqrt(mul(Q(2),p[0]))[0],sqrt(mul(Q(2),p[1]))[1]],d=[inv(rp[1]),inv(rp[0])];
function terms(r,n,den){let t=Q(1),ts=[];for(let i=0;i<=n;i++){ts.push(den?mul(t,Q(1,2*i+1)):t);t=mul(t,div(neg(r),Q(2*(i+1))));}return ts;}
function es(r,n,den){return terms(r,n,den).reduce(add,Q(0));}
const E=[es(RR[1],13,false),es(RR[0],12,false)], H=[mul(sqrt(RR[0])[0],es(RR[0],13,true)),mul(sqrt(RR[1])[1],es(RR[1],12,true))];
const J=[0,1].map(i=>add(Q(935,2),mul(d[i],add(mul(sig[i],add(Q(1),E[i])),H[i]))));
function T(r,n){const p=terms(r,n,true);let t=Q(0);for(let i=0;i<=n;i++)for(let j=0;j<=n;j++)t=add(t,mul(mul(p[i],p[j]),Q(1,2*(i+j)+3)));return mul(r,t);}
const gap=[sub(Q(1,4),div(T(RR[1],12),mul(Q(2),p[0]))),sub(Q(1,4),div(T(RR[0],13),mul(Q(2),p[1])))];
const independent=[add(J[0],gap[0]),add(J[1],gap[1])];
for(const [r,a,b] of [[J,'468378742162','468378742163'],[gap,'191160530','191160531'],[independent,'468569902692','468569902693']])if(!lt(Q(a,1000000000),r[0])||!lt(r[1],Q(b,1000000000)))throw Error('enclosure');
console.log('all exact rational enclosures pass');
