#!/usr/bin/env node
// Exact native EX endpoint and raw coefficient controls for the clipping comparison.
const result = (() => {
"use strict";
const A=(ok,m="assert")=>{if(!ok)throw Error(m)};
const det=m=>m.length===0?1n:m[0].reduce((z,x,j)=>z+(j%2?-1n:1n)*x*det(m.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const M=[[1,-1,0,0,0,0],[1,0,-1,-1,0,0],[1,0,0,0,1,1]].map(r=>r.map(BigInt));
const N=M.slice(0,2).map(r=>r.slice(0,4));
const inspect=(b,piv)=>{
 let G=b.map(r=>b.map(s=>r.reduce((z,x,i)=>z+x*s[i],0n)));
 let I=G.map((r,j)=>r.map((v,l)=>v+BigInt(j===l)));
 const u=det(b.map(r=>piv.map(i=>r[i])));
 A(u===1n);return [Number(u),Number(det(G)),Number(det(I))];
};
const matrices={equation:inspect(N,[1,2]),full:inspect(M,[1,2,4])};
A(matrices.equation.join(",")==="1,5,11");A(matrices.full.join(",")==="1,12,39");
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const ge=(a,b)=>a.length===b.length&&a.every((x,j)=>x>=b[j]);
const results=[];
for(let n=9n;n<=59049n;n*=3n){
 const U=(1n<<18n)*27n*n;
 // True legal scale ratios omega/r=1/16, lambda/r=1/256, eta/lambda=1/32.
 const r=U,w=U/16n,lam=U/256n,eta=lam/32n,room=eta/8n,D=w/n;
 const a0=-3n*r/2n,b0=3n*r/2n,f0=-r,e0=r;
 const p=(s,t)=>[a0+s-t,b0+s+t,f0+s/16n+t,e0-s/16n-t];
 const stage=(s,t,v,c)=>{const [,b,f,e]=p(s,t);return [e,-f,v,-b,c,-v];};
 const vv=[-room,0n,w/9n,4n*w/9n,5n*w/9n,22n*w/27n,w,w+room].map(z=>a0+z);
 let cases=0,phys=0,anchor=0,equationSameAcrossMesh=0;
 for(const v of vv){
  const c=v-D;
  for(let i=0n;i<n;i++){
   const s=i*D,y=s+D,th=a0+y-v;
   const B=stage(s,th,v,c),Q=stage(y,th,v,c);
   const basicOld=stage(s,a0+s-v,v,c),basicYoung=stage(y,a0+y-v,v,c);
   const oppositeOld=stage(s,a0+s+D-v,v,c),oppositeYoung=stage(y,a0+y+D-v,v,c);
   A(ge(basicOld,B)&&ge(B,Q)&&eq(Q,basicYoung), "equation-only base interleaves");
   A(eq(B,oppositeOld)&&ge(B,Q)&&ge(Q,oppositeYoung), "full opposite base interleaves");
   A(eq(B.map((x,j)=>x-Q[j]),[D/16n,D/16n,0n,D,0n,0n]));
   A(eq(Q.map((x,j)=>x-oppositeYoung[j]),[D,D,0n,D,0n,0n]));
   const changed=stage(y,a0+y-v,v,c-D);
   A(eq(changed.slice(0,4),basicYoung.slice(0,4)),"equation-only rows independent of clipped outside");
   A(changed[4]!==basicYoung[4],"full old outside shifts honestly");
   if(th>=-room&&th<=room){
    const [u]=p(s,th),[target]=p(y,th);
    A(u===v-D&&target===v,"same true marked earlier stripe");
    const [a,b]=p(w,th),[,br]=p(5n*w/9n,th);
    A(v<=a&&a<br&&br<b,"whole original B_R behind original anchor");
    phys++;anchor++;
   }
   cases++;equationSameAcrossMesh++;
  }
 }
 results.push({n:Number(n),cases,phys,anchor,equationSameAcrossMesh});
}
return {matrices,actual_meshes:results,scope:"Exact scalar coefficient and native address checks only. No local measured clipping or global obstruction is numerically evaluated."};
})();
console.log(JSON.stringify(result, null, 2));
