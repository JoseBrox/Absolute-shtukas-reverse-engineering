"use strict";
// CP-052: exact finite models and interval certificates for two real minors.
// Does not compute Galois cohomology or certify any comparison theorem.
function run(){
 const assert=(x,msg)=>{if(!x)throw Error(msg||"assertion failed")};
 function C(n,j){let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n-i+1)/BigInt(i);return v;}
 const mod=(a,m)=>((a%m)+m)%m;
 const counts={dyadicModel:0,dyadicWitness:0,dyadicDenominator:0,signShear:0,profiles:0,realMinorCertified:0,realSummands:0};
 function delta(k,c,chi,y,M){c=BigInt(c);chi=BigInt(chi);let z=y.map(x=>-x);
  for(let j=0;j<=k;j++)for(let i=j;i<=k;i++)z[i]+=C(k-j,i-j)*c**BigInt(i-j)*chi**BigInt(j+1)*y[j];
  return z.map(x=>mod(x,M));
 }
 const eq=(x,y)=>x.every((z,i)=>z===y[i]);
 for(let k=2;k<=24;k+=2){
  const P=Array.from({length:k+1},(_,i)=>i===0?0n:C(k,i)%2n);
  assert(P.every((x,j)=>j%2===0||x===0n));
  const y=Array.from({length:k+1},(_,j)=>j%2===1?P[j+1]:0n);
  for(let a=1;a<16;a+=2)for(let chi of [-1,1,3,5,7,9,17,25])for(let x=0;x<4;x++)for(let z=0;z<4;z++){
   const d=delta(k,4*x+2*a*z,chi,y,4n);
   assert(eq(d,P.map(v=>2n*BigInt(z%2)*v)));
   counts.dyadicWitness++;
  }
  // The polynomial P is unchanged by a shear e_0 -> e_0+e_1 modulo two.
  for(let j=0;j<=k;j++){
   let x=0n;for(let i=0;i<=j;i++)x+=P[i]*C(k-i,j-i);
   assert(x%2n===P[j]);counts.signShear++;
  }
 }
 function* vectors(n,max,prefix=[]){if(n===0){yield prefix;return;}for(let i=0;i<max;i++)yield* vectors(n-1,max,[...prefix,BigInt(i)]);}
 for(let k of [2,4,6,8]){
  const P=Array.from({length:k+1},(_,i)=>i===0?0n:C(k,i)%2n);
  for(const ys of vectors(k/2,8)){
   const y=Array.from({length:k+1},(_,j)=>j%2?ys[(j-1)/2]:0n);
   const zero=y.map(()=>0n);
   if(!eq(delta(k,4,5,y,16n),zero))continue;
   assert(y.every(x=>x%4n===0n),"g5 denominator test");
   counts.dyadicDenominator++;
   for(let a=0;a<8;a++){
    const expected=P.map(x=>8n*x);
    const ok=eq(delta(k,2*a,1,y,16n),expected);
    if(ok)assert(a%2===1,"even exponent torsion");
    counts.dyadicModel++;
   }
  }
 }
 // The nonprimitive least profile, with lower envelope n'_j >= a*j.
 function* monotone(n,lo,hi,prefix=[]){if(n===0){yield prefix;return;}for(let i=lo;i<=hi;i++)yield* monotone(n-1,i,hi,[...prefix,i]);}
 for(let k=1;k<=4;k++)for(let a=0;a<=2;a++)for(let m=0;m<=2;m++){
  const profiles=[...monotone(k,0,m+a*k)].map(b=>[0,...b]).filter(b=>b.every((v,j)=>v>=a*j));
  for(const v0 of vectors(k,m+2)){
   const v=[m,...v0.map((x,j)=>Number(x)-a*(j+1))]; // powered-base valuations, possibly negative
   let lam=Infinity;const bmin=v.map((x,j)=>{lam=Math.min(lam,x);return Math.max(a*j,m-lam);});
   for(const b of profiles){
    const feasible=b.every((x,j)=>v[j]+x>=m);
    assert(feasible===b.every((x,j)=>x>=bmin[j]),"nonprimitive profile");
    counts.profiles++;
   }
   assert(profiles.some(b=>eq(b,bmin)),"minimum profile present");
  }
 }
 // Rigorous finite certificates for the two real exterior minors, by square truncation.
 // All finite sums are scaled integer intervals; the omitted shell bound is analytic.
 const scale=2n**100n;
 function prod(a,b){const v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [v.reduce((x,y)=>x<y?x:y),v.reduce((x,y)=>x>y?x:y)];}
 for(const r of [3,4,5,6,8])for(const [a0,b0] of [[1,1],[5,4],[3,2],[2,1],[3,1],[4,1],[8,1]]){
  const a=BigInt(a0),b=BigInt(b0),L=32*Math.ceil(a0/b0);
  let sums=Array(6).fill(0n);
  const base=b**BigInt(2*r)*scale;
  for(let i=0;i<=L;i++)for(let j=0;j<=L;j++){
   if(i===0&&j===0)continue;
   const x=BigInt(i)*b,y=BigInt(j)*a;
   const den=x*x+y*y, mult=BigInt((i===0?1:2)*(j===0?1:2));
   const num=base*mult;
   const ns=j%2?-1n:1n, ms=i%2?-1n:1n;
   const coeffs=[1n,ns-ms,ns-ms*ns];
   const pden=den**BigInt(r);
   for(let l=0;l<3;l++){sums[2*l]+=coeffs[l]*num/pden;sums[2*l+1]+=coeffs[l]*num*(x*x-y*y)/(pden*den);}
   counts.realSummands++;
  }
  const tailDen=BigInt(2*r-2)*BigInt(L)**BigInt(2*r-2);
  const tail=(8n*scale+tailDen-1n)/tailDen;
  const nterms=BigInt((L+1)**2-1);
  const iv=sums.map((x,i)=>{const err=nterms+(i<2?tail:2n*tail);return [x-err,x+err]});
  for(let j of [2,4]){
   const u=prod(iv[0],iv[j+1]),v=prod(iv[1],iv[j]);const lower=u[0]-v[1];
   assert(lower*a**BigInt(2*r)>2n*scale*scale*b**BigInt(2*r),`minor certificate ${r},${a0}/${b0}`);
   counts.realMinorCertified++;
  }
 }
 return counts;
}
const counts=run();console.log(JSON.stringify(counts));
