"use strict";
// CP-054 finite rational checks of analytic constants, divided powers and lattice models.
// This does not compute actual p-adic cohomology, period comparisons or real regulator ranks.
function run(){
 const assert=(x,s)=>{if(!x)throw Error(s||"assertion failed")};
 const counts={gaussianConstants:0,tailConstants:0,ratioConstants:0,pdValuations:0,wedgeOrders:0,bandDisjointness:0};
 // Rigorous Gaussian majorant: e^(-m^2/2) <= 2^(-floor(m^2/2)).
 let Q=2n**32n;
 const term=m=>{m=BigInt(m);return (8n*m**4n+16n*m**6n)*(Q/(2n**(m*m/2n)))};
 let bound=0n;for(let m=1;m<=7;m++)bound+=term(m);bound=2n*(bound+2n*term(8));
 assert(bound<8192n*Q,"Gaussian majorant");counts.gaussianConstants++;
 // for m>=8 ratio of successive polynomial/exponential bounds < 1/2
 assert(2n*9n**6n<8n**6n*256n);counts.gaussianConstants++;
 // delta = 2^-18: finite term error 8192/2^32 and tail 4*8^8/(13*16^13).
 const deltaDen=2n**18n;
 assert((8192n*13n*16n**13n + 4n*8n**8n*2n**32n)*deltaDen < 2n**32n*13n*16n**13n);
 assert(4n*(30n*deltaDen+2n)*1024n<deltaDen**2n);counts.gaussianConstants+=2;
 // Concentrated range: 4 sum_{m even>=2} m^2(1+m^2/2)^-8 <=
 // 16/3^8+1024(4^-14+4^-13/13).
 const den=3n**8n*13n*4n**14n;
 const num=16n*13n*4n**14n+1024n*3n**8n*(13n+4n);
 assert(num*64n<den);counts.tailConstants++;
 // At r=64, the exponential tails used in the proof. All the indicated r^2
 // times exponentials decrease thereafter by the ratio inequality.
 const R=64n;
 assert(16n*20n*R*R*3n<3n**(2n*R));counts.tailConstants++;
 assert(4n*30n*R*2n**R<9n**R);counts.tailConstants++;
 assert(160000n*R*R<2n**R);counts.tailConstants++;
 assert(2n*409600n*R*R*3n<3n**(2n*R));counts.tailConstants++;
 assert(163840000n*R*R<4n**R);counts.tailConstants++;
 assert(192000n*R*R<4n**R);counts.tailConstants++;
 for(const base of [2n,4n,9n]){assert((R+1n)**2n<base*R*R);counts.ratioConstants++;}
 // Large-Y Fourier ratio, z^2>=9r, s=r or r+1. Both inequalities
 // reduce to 9r*(2s-7)>=4(s-3/2)*(2s-5).
 for(const r of [8n,9n,64n,2n**32n]){
  for(const s of [r,r+1n]){
   assert(9n*r*(2n*s-7n)>=2n*(2n*s-3n)*(2n*s-5n));counts.ratioConstants++;
  }
 }
 function vf(n,p){let s=0n;while(n){n/=p;s+=n;}return s;}
 for(const p of [2n,3n,5n,7n,11n]){
  for(let n=0n;n<=6n;n++)for(let i=1n;i<=30n;i++){
   const q=p**n;
   assert(vf(q*i,p)-vf(i,p)===i*(q-1n)/(p-1n));counts.pdValuations++;
  }
 }
 // Finite model of the exact bottom perturbation wedge order.
 function vp(x,p){if(!x)return Infinity;let z=0;while(x%p===0n){x/=p;z++;}return z;}
 function ord(v,p){return Math.min(...v.map(x=>vp(x,p)))}
 for(const p of [3n,5n,7n])for(let s=0;s<=3;s++)for(let gap=0;gap<=4;gap++)for(let nu=0;nu<=3;nu++){
  // last basis vector is bottom, preceding truncated primitive coordinate.
  const X=[p**BigInt(s+gap+1),p**BigInt(s+gap),p**BigInt(s)];
  const A=[2n*p**BigInt(nu+gap+1),3n*p**BigInt(nu+gap+1),p**BigInt(nu+gap+1)];
  const Z=A.slice();Z[2]+=p**BigInt(nu);
  const W=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)W.push(X[i]*Z[j]-X[j]*Z[i]);
  assert(ord(X,p)===s&&ord(X.slice(0,2),p)===s+gap&&ord(W,p)===nu+s+gap);counts.wedgeOrders++;
 }
 // Disjoint middle windows (L/2, A L) for successive bands L' = 2(A+1)L.
 for(let A=2;A<=16;A++){let L=2;for(let j=0;j<4;j++){const next=2*(A+1)*L;assert(A*L<next/2);counts.bandDisjointness++;L=next;}}
 return counts;
}
const counts=run();console.log(JSON.stringify(counts));console.log("total",Object.values(counts).reduce((a,b)=>a+b,0));
