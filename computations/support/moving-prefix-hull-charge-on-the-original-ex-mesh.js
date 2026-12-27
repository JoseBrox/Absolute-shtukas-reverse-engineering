#!/usr/bin/env node
// Exact native EX bilateral prefix-leakage address and scalar row controls.
const result = (() => {
"use strict";
const A=(c,m="assert")=>{if(!c)throw Error(m)};
const det=m=>m.length===0?1n:m[0].reduce((z,x,j)=>z+(j%2?-1n:1n)*x*det(m.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const M=[[1,-1,0,0,0],[1,0,-1,-1,0],[0,0,1,0,1]].map(r=>r.map(BigInt));
const gram=M.map(r=>M.map(s=>r.reduce((z,x,i)=>z+x*s[i],0n)));
const ig=gram.map((r,j)=>r.map((v,l)=>v+BigInt(j===l)));
const unit=det(M.map(r=>[r[1],r[3],r[4]]));
A(unit===1n&&det(gram)===8n&&det(ig)===30n);
const anchors=[[0,1],[1,9],[4,9],[5,9],[7,9],[22,27],[1,2],[1,5],[3,7],[4,11],[5,13],[1,1]];
const offsets=[-8,-3,-1,0,1,3,8];
const powers=Array.from({length:13},(_,j)=>9n*3n**BigInt(j));
const stats={native_meshes:powers.map(Number),cofinal_fractions:anchors.map(t=>t.join("/")),actual_edges:0,fixed_v_cases:0,fixed_u_cases:0,endpoint_cases:0,anchor_cases:0,affine_phase_checks:0,phases:{}};
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const phase=(n,p,q)=>n*p%q;
for(const [p0,q0] of anchors){
 const p=BigInt(p0),q=BigInt(q0), lab=p0+"/"+q0;
 let core=q,ex=0;while(core%3n===0n){core/=3n;ex++}
 let period=1;if(core>1n){let t=3n%core;while(t!==1n){t=(3n*t)%core;period++;}}
 const phaseClasses=new Map();
 for(let j=0;j<powers.length;j++){
  const n=powers[j];
  if(j+2>=ex){
   const f=phase(n,p,q),w=phase(n*3n**BigInt(period),p,q);
   A(f===w,"exact triadic phase repeat");stats.affine_phase_checks++;
   const cl=j%period;
   if(phaseClasses.has(cl)) A(phaseClasses.get(cl)===String(f),"same phase in residue class");
   else phaseClasses.set(cl,String(f));
  }
  const U=(1n<<18n)*27n*5n*7n*11n*13n*n;
  const r=U,w=U/16n,lambda=U/256n,eta=lambda/32n,room=eta/8n,D=w/n;
  const a0=-3n*r/2n,b0=3n*r/2n,f0=-r,e0=r;
  const cs=p*w/q;
  const E=(s,theta)=>[a0+s-theta,b0+s+theta,f0+s/16n+theta,e0-s/16n-theta];
  const G=(s,theta,v,u)=>{const [,b,f,e]=E(s,theta);return [e,-f,v,-b,u];};
  for(const k of offsets){
   const i=(n*p/q)+BigInt(k);if(i<0n||i>=n) continue;
   const cn=q*i-n*p;
   const mode=cn>=0n?"fixed_v_cases":"fixed_u_cases";
   const s=i*D,y=s+D;A((s-cs)*q===cn*D);
   stats.actual_edges++;
   for(const theta of [-room,-room/2n,0n,room/2n,room]){
    const [u,b]=E(s,theta),[v]=E(y,theta);
    A(v-u===D&&v<b,"whole actual zero interval");
    const [aomega,bomega]=E(w,theta),[,br]=E(5n*w/9n,theta);
    A(v<=aomega&&aomega<br&&br<bomega,"unchanged complete B_R anchor");
    stats.anchor_cases++;
    const old=G(s,theta,v,u);
    if(cn>=0n){
     const theta0=a0+cs-v,base=G(cs,theta0,v,v),step=old.map((x,j)=>x-base[j]);
     const d=-(17n*cn+16n*q)*D/(16n*q);
     A(eq(step,[d,d,0n,-(2n*cn+q)*D/q,-D]),"fixed upper endpoint flag");
     A(step.every(x=>x<=0n));
    }else{
     const theta0=a0+cs-u,base=G(cs,theta0,u,u),step=old.map((x,j)=>x-base[j]);
     const d=-17n*cn*D/(16n*q);
     A(eq(step,[d,d,D,-2n*cn*D/q,0n]),"fixed lower endpoint flag");
     A(step.every(x=>x>=0n));
    }
    stats[mode]++;stats.endpoint_cases++;
   }
  }
 }
 stats.phases[lab]={period,observed:phaseClasses.size};
}
return {matrix:M.map(r=>r.map(Number)),gram:gram.map(r=>r.map(Number)),unit_minor:Number(unit),det_gram:Number(det(gram)),det_regularized:Number(det(ig)),exact_native_address_controls:stats,scope:"Exact original scalar row and address checks. No native local valuations or whole-mesh leakage magnitudes are computed."};
})();
console.log(JSON.stringify(result, null, 2));
