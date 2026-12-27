#!/usr/bin/env node
// Exact native EX endpoint and fixed-Gram controls; no local measured torsion computation.
const result = (() => {
"use strict";
const A=(ok,msg="assert")=>{ if(!ok) throw Error(msg); };
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const det=m=>m.length===0?1n:m[0].reduce((z,x,j)=>z+(j%2?-1n:1n)*x*det(m.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const M=[[1,-1,0,0,0,0],[1,0,-1,-1,0,0],[1,0,0,0,1,1]].map(r=>r.map(BigInt));
const gram=M.map(r=>M.map(s=>r.reduce((z,v,j)=>z+v*s[j],0n)));
const Igram=gram.map((r,i)=>r.map((v,j)=>v+BigInt(i===j)));
const unit=det(M.map(r=>[r[1],r[2],r[4]]));
A(unit===1n); A(det(gram)===12n); A(det(Igram)===39n);
const out=[];
for(let n=9n;n<=59049n;n*=3n){
 const D=(1n<<18n)*27n*n;
 // Original endpoint formulas in units of r, based at a_circ=t0=0.
 // omega=r/16, lambda=r/256, eta=lambda/32 are strict legal test ratios.
 const r=D, omega=D/16n, lambda=D/256n, eta=lambda/32n, delta=omega/n;
 const a0=-3n*r/2n,b0=3n*r/2n,f0=-r,e0=r;
 const room=eta/8n, vt=[-room,0n,omega/9n,4n*omega/9n,5n*omega/9n,22n*omega/27n,omega,omega+room].map(z=>a0+z);
 const endpoint=(s,t)=>[a0+s-t,b0+s+t,f0+s/16n+t,e0-s/16n-t];
 const stage=(s,t,v)=>{const [,b,f,e]=endpoint(s,t);return [e,-f,v,-b,v-delta,-v];};
 let tested=0,bins=0,interlaced=0,rightAnchor=0;
 for(const v of vt){
  let previousActive=false;
  for(let i=0n;i<n;i++){
   const s=i*delta,y=s+delta;
   const theta=a0+y-v,thetaOld=a0+s-v;
   const O=stage(s,thetaOld,v),K=stage(s,theta,v),L=stage(y,theta,v);
   A(O.every((u,j)=>u>=K[j]&&K[j]>=L[j]), "interleave increasing subspace constraints");
   A(eq(O.map((x,j)=>x-K[j]),[delta,delta,0n,delta,0n,0n]),"first triple widths");
   A(eq(K.map((x,j)=>x-L[j]),[delta/16n,delta/16n,0n,delta,0n,0n]),"second triple widths");
   const q=stage(y,a0+y-v,v);A(eq(q,L),"exact younger original endpoint");
   const [u]=endpoint(s,theta),[w]=endpoint(y,theta);
   A(u===v-delta&&w===v,"same physical true stripe");
   const active=theta>=-room&&theta<=room;
   if(active){
    const [aa,bb]=endpoint(omega,theta),[,z]=endpoint(5n*omega/9n,theta);
    A(v<=aa&&aa<z&&z<bb,"whole B_R after anchor left cut");
    rightAnchor++;bins++;
    if(previousActive)interlaced++;
   }
   previousActive=active;
   tested++;
  }
 }
 A(4n*omega/9n===(4n*(n/9n))*delta && 5n*omega/9n===(5n*(n/9n))*delta);
 out.push({n:Number(n),endpoint_cases:tested,physical_grade_cases:bins,consecutive_physical_pairs:interlaced,right_anchor_checks:rightAnchor});
}
return {matrix:M.map(r=>r.map(Number)),gram:gram.map(r=>r.map(Number)),unit_minor:Number(unit),det_gram:Number(det(gram)),det_regularized:Number(det(Igram)),actual_address_controls:out,scope:"Exact coefficient and native address bookkeeping only; no local measured torsion evaluated."};
})();
console.log(JSON.stringify(result, null, 2));
