"use strict";
const eq=(a,b)=>{if(String(a)!==String(b))throw Error(`${a} != ${b}`);};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
const g=(a,b=0)=>[BigInt(a),BigInt(b)];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const abs2=a=>a[0]**2n+a[1]**2n;
const val=(x,p)=>{if(!x)return 100;let v=0;for(;x%p===0n;x/=p)v++;return v;};
const v=(z,p)=>Math.min(val(z[0],p),val(z[1],p));
const det=A=>A.length===0?g(1):A[0].reduce((z,x,j)=>add(z,mul(j%2?neg(x):x,det(A.slice(1).map(w=>w.filter((_,k)=>k!==j))))),g(0));
const b=[g(1),g(0,1),g(3),g(9)],u=[g(1),g(0,1),g(-4),g(9)],w=[g(1),g(0,1),g(3),g(-10)],wrong=[g(1),g(0,-1),g(3),g(9)];
const phase=[b,u,w,wrong], cols=phase[0].map((_,j)=>phase.map(u=>u[j]));
eq(abs2(det(cols)),70756);
eq(phase.flat().reduce((m,a)=>abs2(a)>m?abs2(a):m,0n),100);
const isqrt=a=>BigInt(Math.sqrt(Number(a)));
eq(phase.map(R=>R.reduce((a,z)=>a+isqrt(abs2(z)),0n)).reduce((a,b)=>a>b?a:b),15);
const order=(a,b,p)=>Math.min(...a.map((z,j)=>v(add(z,neg(b[j])),p)));
const minors3=(T,p)=>Math.min(...[0,1,2,3].map(x=>v(det(T[0].map((_,j)=>T.map(R=>R[j])).filter((_,j)=>j!==x)),p)));
let cases=[];
for(const p of [7n,19n,23n]){
 const l1=order(b,u,p),l2=order(b,w,p),l3=order(b,wrong,p);
 eq([l1,l2,l3],p===7n?[1,0,0]:p===19n?[0,1,0]:[0,0,0]);
 eq(minors3([u,w,b],p),p===23n?0:1);eq(minors3([u,w,wrong],p),0);
 for(let h=1;h<=4;h++)cases.push([String(p),h,Math.min(h,Math.max(l1,l2)),0]);
}
for(const p of [7n,19n]){
 // 1 < 20/p < 21/p ≤ p; p <20<21≤p^2; p slope µ/24≤µ' after moving.
 eq(20n>p&&21n<=p*p&&p<=24n,true);
}
eq(21n<23n,true);
const q=(a,b)=>{const d=gcd(a,b);return[a/d,b/d].join("/");};
eq(q(5n*(21n-20n),48n),"5/48");
eq(q(5n*(21n**2n-20n**2n),1152n),"205/1152");
console.log(JSON.stringify({detSquared:70756,house:10,columnHouse:15,capLengths:cases,unit:"log(21/20)",heterogeneous:"5/48"}));
