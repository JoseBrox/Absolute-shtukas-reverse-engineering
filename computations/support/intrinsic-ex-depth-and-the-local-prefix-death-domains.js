"use strict";
const A=(ok,msg)=>{if(!ok)throw Error(msg);};
const low=(a,b)=>a.every((x,j)=>x<=b[j]), same=(a,b)=>a.every((x,j)=>x===b[j]);
const span=(t)=>t[0]+t[1]>0n&&t[4]+t[5]>0n&&-t[3]-t[2]>0n&&-t[7]-t[6]>0n;
const counts={mesh_sizes:[],physical_true_edges:0,adjacent_shifted_brackets:0,lower_exact_endpoints:0,
  shifted_reference_legal_states:0,nominal_cross_cut_regressions:0,held_complete_right_anchors:0};
function stock(maxn){
 const r=16777216n*maxn,w=r/16n,eta=r/8192n,lambda=r/256n;
 A(w<r/8n&&lambda<r/128n&&eta<lambda/16n,"literal EX bounds");
 const a0=-3n*r/2n,b0=3n*r/2n;
 const a=(s,t)=>a0+s-t,b=(s,t)=>b0+s+t,e=(s,t)=>r-s/16n-t,f=(s,t)=>-r+s/16n+t;
 const tups=(L,S,t)=>[e(0n,t),-f(0n,t),a(L,t),-b(0n,t),e(S,t),-f(S,t),a(w,t),-b(S,t)];
 return {r,w,eta,a0,a,b,tups,theta:[-eta/8n,-eta/16n,0n,eta/16n,eta/8n]};
}
for(let n=9n;n<=59049n;n*=3n){
 const c=stock(n),d=c.w/n;
 counts.mesh_sizes.push(Number(n));
 for(const t of c.theta){
  A(c.a(c.w,t)<c.b(c.w,t),"complete B_R host interval");
  counts.held_complete_right_anchors++;
  for(let i=1n;i<=n;i++){
   const s=i*d,v=c.a0+2n*s-d-t;
   const shift=(x)=>c.tups(x-d,x,c.a0+2n*x-v-d);
   const U=c.tups(s-d,s,t),V=c.tups(s,s,t),lo=shift(s),hi=shift(s-d);
   A(same(lo,U),"lower endpoint");counts.lower_exact_endpoints++;
   A(low(U,V)&&low(V,hi)&&V[2]===hi[2],"relative adjacent bracket");counts.adjacent_shifted_brackets++;
   A(span(U)&&span(V),"original physical spans");counts.physical_true_edges++;
   A(span(lo)&&span(hi),"reference spans");counts.shifted_reference_legal_states+=2;
   if(i<n){
    const l=U.map((x,j)=>lo[j]-shift(s+d)[j]);
    A(same(l,[2n*d,2n*d,d,2n*d,2n*d+d/16n,2n*d+d/16n,2n*d,3n*d]),"all eight fixed shifted slopes");
    counts.nominal_cross_cut_regressions++;
   }
  }
 }
}
const c=stock(27n),d=c.w/27n;
const expected=[0n,0n,4n*d,0n,-d/16n,-d/16n,0n,-d];
let simultaneous=0,orientation=[];
for(const t of c.theta){
 const U=c.tups(6n*d,9n*d,t),V=c.tups(10n*d,10n*d,t),change=V.map((x,j)=>x-U[j]);
 A(same(expected,change)&&span(U)&&span(V)&&!low(U,V)&&!low(V,U),"same theta held counterexample");
 A(9n*d!==4n*c.w/9n&&9n*d!==5n*c.w/9n&&10n*d!==4n*c.w/9n&&10n*d!==5n*c.w/9n,"neither selected right donor is a special leaf");
 orientation=change.map(x=>Math.sign(Number(x)));simultaneous++;
}
console.log(JSON.stringify({...counts,same_theta_regular_coarse_fine_crossings:simultaneous,
  difference_in_units_of_omega:["0","0","4/27","0","-1/432","-1/432","0","-1/27"],orientation},null,2));
