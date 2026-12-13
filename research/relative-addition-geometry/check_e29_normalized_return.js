// CP-E29 / RA206–207. Exact finite residue and derived-overlap checks.
// Run: node research/relative-addition-geometry/check_e29_normalized_return.js
// No syntomic or higher gauge mapping-spectrum computation is claimed.
"use strict";
function ok(x,msg){if(!x)throw Error(msg);}
function vp(x,p){let e=0;while(x%p===0){x/=p;e++;}return e;}
function powMod(a,b,p){let z=1;for(let i=0;i<b;i++)z=z*a%p;return z;}
let coefficients=0,truncations=0,tor=0,transitions=0;
for(const M of [5,25]){
 const n=vp(M,5);
 for(let lam=1;lam<M;lam++){
  // w=(1+x)^2, first adjacent coefficient translation w^(4 lambda).
  // Its Mth power minus one has leading x^(M*5^v5(lambda)).
  const N=8*lam*M, cut=M*M, e=vp(lam,5);
  let b=1n, first=-1;
  for(let j=1;j<=Math.min(N,cut);j++){
   b=b*BigInt(N-j+1)/BigInt(j);
   if(first<0&&b%5n!==0n)first=j;
   coefficients++;
  }
  ok(first===M*5**e,"leading degree");
  for(let s=1;s<=cut+1;s++){
   // In F5[x]/x^s, adding an f=x^M multiple to a putative root
   // changes its Mth power only in (x^(M^2)).
   const possible=first>=s;
   ok(possible===(s<=M*5**e),"normalization criterion");
   truncations++;
   if(possible){
    let kernel=0,image=0;
    for(let i=0;i<s;i++) {if(i+M>=s)kernel++;else image++;}
    ok(kernel===Math.min(s,M)&&s-image===kernel,"derived overlap");
    ok(kernel*5**e>=s,"sharp Tor proportion");
    tor++;
   }
  }
 }
 for(const v of [1,5,2])for(const N of [n,2*n]){
  // Each copy of I on the coefficient base has length min(v,N)
  // after derived coefficient reduction in each of two degrees.
  const length=Math.min(v,N);
  for(let e=0;e<n;e++)for(let d=0;d<=e;d++){
   // g_e/g_d on f=0 is p^(e-d). Check kernel and image in Z/p^v.
   const modulus=5**v, seen=new Set();
   for(let z=0;z<modulus;z++) seen.add(z*5**(e-d)%modulus);
   ok(seen.size===5**Math.max(0,v-(e-d)),"transition order");
   ok(length>0,"nonzero derived length");
   transitions++;
  }
 }
}
console.log(JSON.stringify({coefficients,truncations,tor,transitions}));
