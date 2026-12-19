"use strict";

// Standalone exact unit-minor and signed-functional certificate.

const assert=(x,m)=>{if(!x)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
const choose=(A,k)=>k===0?[[]]:A.flatMap((x,i)=>choose(A.slice(i+1),k-1).map(z=>[x,...z]));
const V=[0,1,2,3,4], E=choose(V,2), T=choose(V,3), p=[0,1,2,4,8];
const form=([x,y])=>p[x]^p[y], forms=E.map(form);
const pairs=choose(T,2).filter(([A,B])=>A.filter(x=>B.includes(x)).length<=1);
const N=[[[0,1,2],[0,1,4],[0,2,3]],[[0,1,4],[0,2,4],[0,3,4],[1,2,3]]];
const C=choose(V.slice(1),2);
const pp=Q=>Q.join("");
const cyc=([i,j,k])=>C.map(([a,b])=>+((a===i&&b===j)||(a===j&&b===k))-+(a===i&&b===k));
const free3=[[1,3],[2,4],[3,4]],free4=[[1,2],[2,3]];
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
function normal(R,v){
 return R===0?free3.map(e=>v[C.findIndex(c=>pp(c)===pp(e))]):
 free4.map(e=>v[C.findIndex(c=>pp(c)===pp(e))]+v[C.findIndex(c=>pp(c)==="13")]);
}

const rows=[
 [3,0,"13","24",1,4,1,3],[3,1,"02","34",1,4,1,1],[3,2,"01","34",1,4,1,1],
 [3,3,"01","24",1,3,1,1],[3,3,"02","14",1,1,2,1],[3,4,"02","13",1,4,1,1],
 [4,0,"","",1,2,0,0],[4,1,"02","34",-1,2,2,4],[4,2,"01","34",-1,1,2,4],
 [4,2,"04","13",1,1,1,0],[4,3,"04","12",1,2,1,0],[4,4,"","",1,2,0,0]
];
const det=A=>A.length===0?1:A[0].reduce((u,x,i)=>x?u+(-1)**i*x*det(A.slice(1).map(a=>a.filter((_,k)=>k!==i))):u,0);
function unitSpan(A,k){
 if(k===0)return true;
 const K=choose(range(A.length),k), R=choose(range(A[0].length),k);let d=0;
 for(const J of K)for(const I of R){d=gcd(d,det(I.map(i=>J.map(j=>A[j][i]))));if(d===1)return true;}
 return false;
}
function independ(S){let A=new Set([0]);for(const x of S){if(A.has(x))return false;for(const y of [...A])A.add(x^y);}return true;}
const bits=(x,y)=>(x&y).toString(2).split("1").length%2===0?1:0;
const trans=(A,B)=>!A.some(x=>B.includes(x))&&independ([A[0],A[1],B[0],B[1]]);
const ed=s=>E.findIndex(e=>pp(e)===s);
let frameTotal=0, tsTotal=0, ttTotal=0, signsTotal=0, ct=0,dt=0, log=[];
for(const [mode,missing,s,t,sg,weight,targetC,targetD] of rows){
 const dim=10-mode+(s?0:1);
 const vec=E.map(([a,b])=>{
  const root=range(4).map(j=>+(b===j+1)-+(a===j+1));
  const cc=normal(mode===3?0:1,C.map(e=>+(pp(e)===pp([a,b]))));
  return root.concat(cc,s?[]:[0]);
 });
 const w=V.filter(x=>x!==missing).reduce((a,b)=>a^p[b],0);
 const v=s?vec[ed(s)].map((x,i)=>x+sg*vec[ed(t)][i]):range(dim).map(i=>+(i===dim-1));
 assert(!forms.includes(w),"new form");
 const fs=forms.concat(w), M=new Map(fs.map((x,i)=>[x,i<10?vec[i]:v])), list=S=>S.map(x=>M.get(x));
 function good(S,k){return unitSpan(list(S),k);}
 const frames=choose(fs,4).filter(independ);
 for(const F of frames)assert(good(F,4),"primitive frame "+mode+" "+F);
 const Tri=choose(fs,3).filter(([a,b,c])=>(a^b^c)===0);
 const keeps=new Map();for(const A of Tri){
  const retained=!good(A,3);
  assert(retained?good(A.slice(0,2),2):true,"triangle rank");
  keeps.set(pp(A),retained);
 }
 for(const A of Tri.filter(t=>!t.includes(w)))assert(keeps.get(pp(A))===N[mode===3?0:1].some(B=>pp(B.map((a,i)=>i===0?form([a,B[1]]):i===1?form([a,B[2]]):form([B[0],a])).sort((x,y)=>fs.indexOf(x)-fs.indexOf(y)))===pp(A)),"old retention");
 const TS=Tri.flatMap(A=>choose(fs.filter(x=>!A.includes(x)),2).filter(([x,y])=>independ([A[0],A[1],x,y])).map(B=>[A,B]));
 const TT=choose(Tri,2).filter(([A,B])=>trans(A,B));
 for(const [A,B] of TS){
  const AA=keeps.get(pp(A))?A.slice(0,2):A;
  assert(good(AA.concat(B),AA.length+2),"primitive TS "+mode+" "+A+" "+B);
 }
 for(const [A,B] of TT){
  const AA=keeps.get(pp(A))?A.slice(0,2):A,BB=keeps.get(pp(B))?B.slice(0,2):B;
  assert(good(AA.concat(BB),AA.length+BB.length),"primitive TT "+mode+" "+A+" "+B);
 }
 const c=Tri.filter(A=>A.includes(w)&&keeps.get(pp(A))).length;
 const d=TT.filter(([A,B])=>(A.includes(w)||B.includes(w))&&keeps.get(pp(A))&&keeps.get(pp(B))).length;
 assert(c===targetC&&d===targetD,"mixture inventory "+mode+" "+missing+" "+c+" "+d);
 for(let κ=1;κ<16;κ++){
  const crossing=range(10).filter(j=>bits(forms[j],κ));
  let found=false;
  for(let m=0;m<1<<crossing.length;m++){
   const h=range(10).map(i=>crossing.includes(i)?((m>>crossing.indexOf(i))&1)?1:-1:0);
   const ok=N[mode===3?0:1].every(([i,j,k])=>h[ed(pp([i,j]))]+h[ed(pp([j,k]))]-h[ed(pp([i,k]))]===0);
   if(ok&&(!s||Math.abs(h[ed(s)]+sg*h[ed(t)])===bits(w,κ))){found=true;break;}
  }
  assert(found,"unit signs "+mode+" "+missing+" "+κ);signsTotal++;
 }
 ct+=weight*c;dt+=weight*d;frameTotal+=frames.length;tsTotal+=TS.length;ttTotal+=TT.length;log.push([mode,missing,w,c,d]);
}
assert(ct===30&&dt===40,"new label averaged retention");
console.log({number:rows.length,frameTotal,tsTotal,ttTotal,signsTotal,ct,dt,log});

