// RA211–213: exact low Ext rows, phase valuations, allowable lift images, relative cotangent transitions.
// Run node research/relative-addition-geometry/check_e31_low_phase_ext.js
// Bounded safe integer arithmetic; proofs are symbolic, no syntomic simulation.
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,m)=>((a%m)+m)%m;
 function pow5(a){return 5**a}
 function ve5(a){if(a===0)return Infinity;let t=0;while(a%5===0){a/=5;t++}return t}
 let low=0,joint=0,phase=0,finite=0,cot=0,cotExt=0,cal=0,enumChecks=0;
 for(let n=3;n<=4;n++){
  const M=pow5(n);
  for(let b=2;b<n;b++)for(let a=1;a<b;a++){
   const G=pow5(b),h=pow5(a),k=G/h;
   for(let j=1;j<G;j++){
    const r=j%h,q=Math.floor(j/h),counts=Array(h).fill(0);
    for(let i=0;i<j;i++)counts[i%h]++;
    ok(counts.every((x,i)=>x===q+Number(i<r)),"prefix quotient");
    low++;
    for(let t=1;t<=a;t++){
     const l=pow5(t),s=h/l;
     ok(Math.floor(j/l)===s*q+Math.floor(r/l),"composite Ext row");
     if(j%h===0)ok(Math.floor(j/l)===s*q,"joint kernel Ext");
     joint++;
    }
   }
   for(let d of [1,5,2]){
    for(let ell=1;ell<2*M;ell+=2){
     const v=d*ell,q=128*ell**3,j=mod(q,k)*h;
     ok(mod(j,G)===mod(q*h,G),"actual phase");
     ok(Math.floor(j/h)===mod(q,k),"actual weighted phase row");
     const order=Math.max(0,b-a-ve5(q)); // order in universal mu_k
     ok(order===Math.max(0,b-a-ve5(mod(q,k))),"phase order");
     phase++;
     for(const P of [1,n-b,n-a,2*n]){
      const R=M*P,s=b-a,ann=Math.max(R-v,0);
      const delta=Math.min(v,M*s,ann);
      const direct=Math.min(Math.min(v,R),M*s,ann);
      ok(delta===direct,"allowable-lift ideal");
      ok(delta>=0&&delta<=Math.min(v,M*s),"reduced residual");
      if(v>=R)ok(delta===0,"deep arbitrary lift");
      if(2*v<=R)ok(delta===Math.min(v,M*s),"shallow residual");
      finite++;
      for(let t=1;t<=a;t++){
       const w=M*(a-t),len=Math.max(0,Math.min(v,M*s+w)-Math.min(v,w));
       ok(len<=Math.min(v,M*s),"joint component length");
       joint++;
      }
     }
     const m1=Math.min(v,M*a),m2=Math.min(v,M*b),mmap=M*(b-a)+m1-m2;
     ok(mmap>=0,"cotangent H1 multiplier");
     const e1=v*(h-1)+m1,e2=v*(G-1)+m2;
     ok(e2+mmap===e1+M*(b-a)+v*(G-h),"cotangent transition");
     // The actual integral diagonalizations use d=Z or d=g.
     if(v<=M*a){ok(m1===v&&m2===v&&mmap===M*(b-a),"shallow diagonal")}
     else if(v>=M*b){ok(m1===M*a&&m2===M*b&&mmap===0,"deep diagonal")}
     else{
      const p=v-M*a,q0=M*b-v;
      ok(m1===M*a&&m2===v&&mmap===q0,"intermediate");
      ok(p+q0===M*(b-a),"intermediate Ext ideals");
      ok(Math.min(p,q0)>0,"primitive residual");
      cotExt++;
     }
     cot++;
    }
    // Actual low contact of the inverse factor.
    const delta=Math.min(d,M*(b-a),M*(n-a)-d);
    ok(delta===d,"low inverse actual output residual");cal++;
   }
  }
 }
 // Exhaustive arithmetic of the allowable changes over small DVR quotients.
 // This is an independent elementary DVR model of the ideal calculation.
 for(let R=1;R<=3;R++){
  const m=5**R;
  for(let v=1;v<=R+1;v++)for(let s=1;s<=R+1;s++){
   const z=5**v,k=5**s;
   const ann=[];for(let u=0;u<m;u++)if(u*z%m===0)ann.push(u);
   const attainable=new Set();
   for(let u of ann)for(let t=0;t<m;t++)attainable.add(mod(u+k*t,m));
   const zz=5**Math.min(v,R),res=new Set([...attainable].map(x=>x%zz));
   const e=Math.min(v,s,Math.max(R-v,0));
   ok(res.size===zz/(5**e),"all reduced corrections");
   for(let a=0;a<zz;a++){
    ok(res.has(a)===(a%(5**e)===0),"exact correction image");
    enumChecks++;
   }
  }
 }
 return {low,joint,phase,finite,cot,cotExt,cal,enumChecks};
}
console.log(JSON.stringify(verify()));
