#!/usr/bin/env node
// Exact native EX fixed-wide and opposed-flag scalar/address controls.
const result = (() => {
"use strict";
const A=(ok,m="assert")=>{ if(!ok) throw Error(m); };
const det=m=>m.length===0?1n:m[0].reduce((z,x,j)=>z+(j%2?-1n:1n)*x*det(m.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const M=[[1,-1,0,0,0,0],[1,0,-1,-1,0,0],[1,0,0,0,1,1]].map(r=>r.map(BigInt));
const D=[[1,-1,0,0],[1,0,1,-1]].map(r=>r.map(BigInt));
const G=b=>b.map(r=>b.map(s=>r.reduce((z,x,i)=>z+x*s[i],0n)));
const iG=b=>G(b).map((r,j)=>r.map((v,k)=>v+BigInt(j===k)));
const u=det(M.map(x=>[x[1],x[2],x[4]])),v=det(D.map(x=>[x[1],x[2]]));
A(u===1n&&v===-1n);
A(det(G(M))===12n&&det(iG(M))===39n&&det(G(D))===5n&&det(iG(D))===11n);
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
// Formal coefficient check in the two components of the TRUE earlier primitive split.
for(const pi of [0n,1n]){
 for(let j=0;j<6;j++){
  const allowed=[1n,1n,pi,1n-pi,pi,1n-pi][j];
  const [x,y,z]=M.map(r=>allowed*r[j]);
  const w=(1n-pi)*y+pi*z,g=y-z;
  A(eq([x,y,z],[x,w+pi*g,w-(1n-pi)*g]));
  A(w===allowed*[1n,0n,0n,-1n,1n,0n][j],"correct retained equation/output coefficient");
 }
 // The l column covers the free direction on P; beta covers it on R.
 A((pi?M[1][2]-M[2][2]:M[1][5]-M[2][5])===-1n);
}
// Actual EX original endpoints, in legal exact rational parameter ratios.
const mesh=[];
for(let n=9n;n<=59049n;n*=3n){
 const U=(1n<<18n)*27n*n,r=U,omega=U/16n,lambda=U/256n,eta=lambda/32n,room=eta/8n,Dlt=omega/n;
 const abase=-3n*r/2n,bbase=3n*r/2n,fbase=-r,ebase=r;
 const E=(s,theta)=>[abase+s-theta,bbase+s+theta,fbase+s/16n+theta,ebase-s/16n-theta];
 let cuts=0,kZero=0,anchors=0,opp=0;
 for(const theta of [-room,-room/2n,0n,room/2n,room]){
  const [a0,b0,f0,e0]=E(0n,theta),[aw,bw]=E(omega,theta),[,z]=E(5n*omega/9n,theta);
  A(a0<aw&&aw<b0&&aw<z&&z<bw&&f0<e0);anchors++;
  const raw=(s)=>[e0,-f0,aw,-b0,E(s,theta)[0],-aw];
  for(let i=0n;i<=n;i++){
   const s=i*Dlt,[a,b,f,e]=E(s,theta);
   const whole=[a,aw,b0,b];
   A(whole.every((x,j)=>j===0||x>=whole[j-1]),"contiguous original zero pieces");
   A(a>=a0&&a<=aw);kZero++;
   if(i===0n)A(a===a0&&b===b0,"actual C0 zero formed by B plus wide zero");
   if(i>0n){
    const t=(i-1n)*Dlt,[ap,bp,fp,ep]=E(t,theta);
    A(a-ap===Dlt&&b-bp===Dlt&&f-fp===Dlt/16n&&ep-e===Dlt/16n);
    A(eq(raw(s).map((x,j)=>x-raw(t)[j]),[0n,0n,0n,0n,Dlt,0n]),"one fixed wide flag, only prefix moves");
    cuts++;opp++;
   }
  }
 }
 mesh.push({n:Number(n),endpoint_cases:kZero,opposed_flag_steps:opp,wide_fixed_flag_steps:cuts,complete_right_anchor_checks:anchors});
}
return {wide3row:{unit_minor:Number(u),det_gram:Number(det(G(M))),det_regularized:Number(det(iG(M)))},wide2row:{unit_minor:Number(v),det_gram:Number(det(G(D))),det_regularized:Number(det(iG(D)))},actual_meshes:mesh,scope:"Exact original scalar row and address checks only; no native local valuation evaluated."};
})();
console.log(JSON.stringify(result, null, 2));
