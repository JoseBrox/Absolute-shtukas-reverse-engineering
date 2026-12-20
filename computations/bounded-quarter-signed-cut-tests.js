// Outward arithmetic for the bounded AP-006.3 signed-cut rejection margin.
"use strict";
function gcd(a,b){if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a||1n;}
const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);const g=gcd(a,b);return[a/g,b/g]};
const plus=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const times=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const minus=(a,b)=>plus(a,[-b[0],b[1]]);
const div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
function need(v){if(!v)throw Error("certificate");}
const x=q(16n,7n);let s=q(1n),term=q(1n);
for(let k=1n;k<=16n;k++){term=div(times(term,x),q(k));s=plus(s,term);}
term=div(times(term,x),q(17n));
need(lt(plus(s,div(term,minus(q(1n),div(x,q(18n))))),q(10n)));
let L=q(1n),T=q(1n);for(let k=1n;k<=8n;k++){T=div(times(T,q(3n)),q(k));L=plus(L,T);}
need(lt(q(20n),L));
need(3n**5n<2n**8n && 80n<81n); // s/h>4/5, sqrt(5)/4<9/16.
need(lt(plus(q(7n,6000n),q(7n,26000n)),q(3n,2000n)));
need(minus(minus(q(3n,800n),q(3n,2000n)),q(1n,1000n)).join()===q(1n,800n).join());
console.log("outward constants verified: exact compact margin >3/800, grid error <3/2000, surviving margin >1/800");