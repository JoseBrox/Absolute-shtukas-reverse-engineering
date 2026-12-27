"use strict";
const report = (() => {
const fail=(ok,where)=>{if(!ok)throw Error(where);};
const ids=[0,1,2,3], shape=[[2,1],[2,1],[2,1],[1,1]], order=["01","12","23","03"];
const perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(t=>[x,...t])):[[]];
const tags=perm(ids), word=(s,j)=>[s,j].sort().join(""), pins=new Map(), ax=(d,j,k)=>[d.join(""),j,k].join("/");
for(let i=0;i<4;i++){const j=(i+1)%4;for(let k=0;k<2;k++){
 pins.set([i,j,k].join(","),k<shape[i][0]);
 pins.set([j,i,k].join(","),k<shape[i][1]);
}}
const seen=new Set(), source=[], free=[];let tied=0,killed=0;
for(const d of tags){
 const s=d[0], row=[0,0,0,0];seen.add(ax(d,-1,-1));let weight=1;
 for(const j of ids)if(j!==s)for(const k of [0,1]){
  const named=ax(d,j,k);seen.add(named);
  const t=pins.get([s,j,k].join(","));
  if(t===undefined){free.push({s,weight:1,row:[0,0,0,0],named});continue;}
  if(t){const c=order.indexOf(word(s,j));fail(c>=0,"unexpected extra held word");row[c]++;weight++;tied++;}
  else killed++;
 }
 source.push({s,weight,row,named:ax(d,-1,-1)});
}
fail(seen.size===168&&source.length===24&&free.length===48&&tied===66&&killed===30,"source stock");
const raw=[...source,...free], tc=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const tr=A=>A[0].map((_,j)=>A.map(r=>r[j])), mm=(A,B)=>A.map(r=>tr(B).map(c=>r.reduce((n,x,i)=>n+x*c[i],0)));
const mv=(A,x)=>A.map(r=>r.reduce((n,a,i)=>n+a*x[i],0));
const Mc=ids.map(s=>source.find(t=>t.s===s).row), M=tr(Mc), mr=tr(raw.map(r=>r.row)), A=[mr[0],mr[2]], AA=[mr[0],mr[1]];
fail(JSON.stringify(M)===JSON.stringify([[2,1,0,0],[0,2,1,0],[0,0,2,1],[1,0,0,1]]),"frozen actual square");
const H=raw.map((r,j)=>j>=24?[0,0]:[[16,0],[8,0],[0,15],[0,10]][r.s]); // raw least section H/240
const GH=H.map((r,j)=>r.map(x=>x*raw[j].weight));
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
fail(eq(mm(A,H),[[240,0],[0,240]])&&eq(GH,mm(tr(A),[[32,0],[0,30]])),"raw Gram identity");
const N=mm(H,A), R=mm(mr,H);
fail(eq(mm(N,N),N.map(r=>r.map(x=>240*x)))&&eq(mm(mr,N),mm(R,A)),"same raw comparison, projection and target");
fail(N.every((r,i)=>r.every((v,j)=>raw[i].weight*v===raw[j].weight*N[j][i])),"raw G-orthogonality");
fail(eq(R,[[240,0],[96,90],[0,240],[96,60]]),"all literal target rows");
const Hnear=raw.map((r,j)=>j>=24?[0,0]:[[10,-4],[1,8],[-2,5],[0,0]][r.s]); // raw least section Hnear/126
const GHnear=Hnear.map((r,j)=>r.map(x=>x*raw[j].weight)), Rnear=mm(mr,Hnear);
fail(eq(mm(AA,Hnear),[[126,0],[0,126]])&&eq(GHnear,mm(tr(AA),[[20,-8],[-8,20]])),"hostile exact raw Gram");
fail(eq(Rnear,[[126,0],[0,126],[-24,60],[60,-24]]),"hostile actual target rows");
const qp=v=>4*v[0]-2*v[1]+v[2]-v[3];
const ker=[1,-2,4,-8], mker=mv(M,ker);
fail(tc(mker,[0,0,0,-7])&&qp(mker.map(x=>x/7))===1,"full cap Bockstein");
for(const [u,v] of [[1,0],[0,1],[1,1],[2,-3]]){
 const z=[-2*u-v,4*u+2*v,-u-4*v,2*u+8*v]; // X*7 on hidden fibre
 fail(tc(mv(M,z),[0,7*u,0,7*v]),"hidden form source controls");
 fail(z.reduce((n,a,i)=>n+[4,4,4,3][i]*a*a,0)===20*(2*u+v)**2+16*(u+4*v)**2,"hidden Gram independent controls");
}
const mod=(a,q)=>((a%q)+q)%q,k=(a,b,q)=>mod(a,q)+q*mod(b,q);
const report=[];
for(const q of [7,49]){
 const inv=(a)=>{for(let x=0;x<q;x++)if(mod(x*a,q)===1)return x;throw Error("nonunit");};
 const h=inv(240),hidden=new Set(),uMarg=new Set(),vMarg=new Set();
 for(let r=0;r<q;r++)for(let s=0;s<q;s++){
  const t=mv(M,[r,-2*r,s,-2*s]);hidden.add(k(t[1],t[3],q));
  uMarg.add(mod(t[1],q));vMarg.add(mod(t[3],q));
 }
 let hCount=0, capChecks=0, adjacentHoriz=0;
 for(let a=0;a<q;a++)for(let b=0;b<q;b++){
  const allowed=mod(2*a+b,7)===0;fail(allowed===hidden.has(k(a,b,q)),"complete joint hidden lattice");hCount+=+allowed;
  const B=mv(R,[a,b]).map(x=>mod(x*h,q)), X=[96*a,48*a,90*b,60*b].map(x=>mod(x*h,q));
  fail(tc(mv(M,X).map(x=>mod(x,q)),B)&&mod(qp(B),7)===0,"canonical full 7-local target on held caps");
  for(const [r,s] of [[0,0],[1,0],[0,1],[q-1,q-1]]){
   const z=X.map((x,j)=>x+[r,-2*r,s,-2*s][j]), S=mv(M,z);
   fail(S[0]%q===a&&S[2]%q===b&&hidden.has(k(S[1]-B[1],S[3]-B[3],q)),"joint section and hidden fibre on same physical source");
   capChecks++;
  }
  const adjacent=mod(10*a-4*b,7)===0&&mod(-4*a+10*b,7)===0;
  fail(adjacent===(mod(a+b,7)===0)&&mod(mv(M,[0,a,b-2*a,0])[0],q)===a&&mod(mv(M,[0,a,b-2*a,0])[1],q)===b,"hostile horizontal domain, ordinary image unchanged");
  adjacentHoriz+=+adjacent;
 }
 const difference=mod(10*(q/7)*inv(3),q);fail(difference!==0,"hostile ambient cap descent countercheck");
 report.push({q,oppositeShort:q*q,hiddenJoint:hCount,hiddenMarginals:[uMarg.size,vMarg.size],fullOrdinary:q*q*hCount,sectionChecks:capChecks,adjacentShort:q*q,adjacentHorizontalAdmittedBaseClasses:adjacentHoriz,adjacentHiddenDifference:difference});
}
return {raw:{axes:seen.size,source:source.length,tied,free:free.length,killed},metric:{oppositeShort:["2/15","1/8"],rawHorizontalIndex:1440,observerHorizontalIndex:40},bockstein:qp(mker.map(x=>x/7)),report};
})();
console.log(JSON.stringify(report, null, 2));
