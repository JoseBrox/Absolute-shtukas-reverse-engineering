#!/usr/bin/env node
"use strict";
// node audit.js max9.js raw-E.js raw-D.js
function physical(CP,E,D){
 const cut=CP.indexOf('const fs=require("node:fs"),Esource=');
 const R=Function("E","D",CP.slice(0,cut)+"\nreturn {base:buildE(E).frames,old:fourfoldPhysical(E,D), "+
 "extra:readAdditionalClean(D,[[3,4,9,5],[1,7,8,2]])};")(E,D);
 const NB=D.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
 const native=Function(D.slice(0,NB)+"\nreturn degreeOneNaturalCompanionQuartets().native;")();
 const vertices=[1,2,4,8], ev=(p,x)=>p.reduce((r,a,j)=>x&(1<<j)?r^a:r,0), left=(p,frames)=>frames.map(f=>f.map(x=>ev(p,x)));
 const key=xs=>xs.map(f=>f.join()).sort().join(";"), H=[];
 for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])H.push([a^p,2,d^q,8]);
 const perm=v=>v.length?v.flatMap((x,j)=>perm(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
 const P=perm(vertices), a=(x,s)=>{if(!x)throw Error(s)}, occ=new Set();
 const reg=F=>{for(const x of F){const k=x.join();a(!occ.has(k),"duplicate original physical chart");occ.add(k);}};
 for(const q of R.old.quarters){
  for(const z of q.E0.concat(q.E1))reg(left(z.p,R.base));
  for(const z of [q.A,q.J])reg(left(z.r,H));
 }
 a(occ.size===288,"wrong max9 solved inventory");
 const input=[[5,2,9,3],[3,8,6,10],[6,1,10,3],[5,2,12,6]],
  output=[[1,7,8,2],[1,11,4,2],[1,7,8,4],[1,13,2,4]];
 const old=new Set(occ), dot=(u,v)=>u.reduce((z,x,j)=>z+x*v[j],0);
 let marks=0, natural=0, c=[];
 for(let q=0;q<2;q++){
  const T=R.extra[q], list=q?output:input, forms=new Map();
  for(const p of P){
   const f=left(p,T.frames),k=key(f);
   if(!forms.has(k))forms.set(k,{f,p});
  }
  a(forms.size===T.count,"wrong original clean owner-class size");
  const avail=[...forms.values()].filter(o=>o.f.every(f=>!old.has(f.join())));
  a(avail.length===(q?24:8),"wrong residual original owner-class size");
  const actual=[];
  for(const rep of list){
   const t=forms.get(key(left(rep,H)));a(t&&t.f.every(f=>!old.has(f.join())),"not genuine unused original chart orbit");
   reg(t.f);
   const word=t.p.map(b=>vertices.indexOf(b)), move=u=>{const w=Array(4).fill(0);for(let i=0;i<4;i++)w[word[i]]=u[i];return w;};
   for(const [j,g]of t.f.entries()){
    const J=native(g);for(let l=1;l<16;l++)for(const s of [0,1]){
     const A=T.marks[j][s][l].map(move), B=(s?J.Q:J.P)[l], K=(s?J.P:J.Q)[l];
     a(A.length===B.length,"different literal physical mark rank");
     for(const x of A)for(const y of K){a(dot(x,y)===0,"transport changes a literal mark");marks++;}
    }
    for(const i of [1,2,4])for(let u=0;u<4;u++){
     const x=move(T.e[j][i][u]),y=J.E[i][word[u]];
     a(x.every((v,k)=>v===y[k]),"changed actual natural-chart component");natural+=4;
    }
   }
   actual.push({rep,p:t.p});
  }
  c.push({total:forms.size,free:avail.length,actual});
 }
 a(occ.size-old.size===192&&c[0].actual[0].p.join()==="1,4,2,8"&&c[1].actual[0].p.join()==="1,2,4,8","wrong actual donor charging or base transport");
 return {solved:old.size,extra:occ.size-old.size,transports:c,markTests:marks,naturalTests:natural};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs");console.log(JSON.stringify(physical(...process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"))),null,2));
}
