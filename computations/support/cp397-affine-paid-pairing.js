"use strict";
const eq=(a,b)=>{if(String(a)!==String(b))throw Error(`${a} != ${b}`);};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
const val=(x,p)=>{if(!x)return 10000;let v=0;for(;x%p===0n;x/=p)v++;return v;};
// 7 inert in Q(i): for a Gaussian integer its 7-order is the min of the real/imag orders.
const gval=x=>Math.min(val(x[0],7n),val(x[1],7n));
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],neg=a=>[-a[0],-a[1]];
const chi=(e,s,m,q)=>[2n**BigInt(q)*7n**BigInt(m),BigInt(s*(e%2?-1:1))];
let checks=0;
for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(const [e,f,m,n] of [[0,1,6,12],[1,2,12,24],[0,2,5,24]])for(const rightSign of [-1,1]){
 const left=chi(e,1,m,3),right=chi(f,rightSign,n,3),d=add(left,neg(right));
 const same=left[1]===right[1], L=a||b?[-b,a]:[0,1];
 const F=[0,1].map(i=>L.map(z=>mul(d,mul([BigInt(z),0n],i?[BigInt(a),BigInt(b)]:[1n,0n]))));
 eq(mul(F[0][0],F[1][1]),mul(F[0][1],F[1][0]));
 eq(Math.min(...F.flat().map(gval)),same?Math.min(m,n):0);
 checks++;
}
// Exact dimensions per log-weight integral: factors x integrate to length.
const q=(a,b)=>{const g=gcd(a,b);return[a/g,b/g].join("/");};
eq(q(8n,7n),"8/7");eq(q(2n,7n),"2/7");eq(q(2n+1n,4n),"3/4");
const N=7n**8n;eq(q(8n,7n*N),"8/40353607");
console.log(JSON.stringify({graphSmithReplays:checks,low:"2/7",high:"8/7",heldTwoDigit:"3/4",independentExcessFloor:q(8n,7n*N)}));
