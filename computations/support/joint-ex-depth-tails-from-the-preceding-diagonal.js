#!/usr/bin/env node
// Native original EX scalar endpoint control. No native local valuations evaluated.
"use strict";
const chk=(p,msg)=>{if(!p)throw Error(msg)};
const det=m=>m.length===0?1n:m[0].reduce((z,x,j)=>z+(j%2?-1n:1n)*x*det(m.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const M=[[1,-1,0,0,0,0,0,0],[1,0,-1,-1,0,0,0,0],[0,0,0,0,1,-1,0,0],[0,0,0,0,1,0,-1,-1],[1,0,0,0,1,0,0,0]].map(r=>r.map(BigInt));
const gram=M.map(r=>M.map(s=>r.reduce((z,v,k)=>z+v*s[k],0n)));
const I=gram.map((r,j)=>r.map((v,k)=>v+BigInt(j===k)));
const unit=det(M.map(r=>[r[1],r[2],r[5],r[6],r[0]]));
chk(unit===1n&&det(gram)===20n&&det(I)===253n,"same exact five-row compiler");
const r=1n<<40n,w=r/16n,lam=r/256n,eta=lam/32n,room=eta/8n;
const R=432n*r,W=432n*w;
let nCases=0,bands=0,exactLower=0,envelope=0,leftRestore=0,slopeChecks=0,legality=0,firstTrivial=0,lastFull=0,strictR=0;
const mesh=[];
for(let n=9n;n<=59049n;n*=3n){
 const base=16n*n, delta=W*base/n, Rn=R*base,Wn=W*base,A=-3n*Rn/2n,B=3n*Rn/2n,O=432n*room*base;
 const addr=(th,l,t)=>[Rn-th,Rn-th,A+l-th,-B-th,Rn-t/16n-th,Rn-t/16n-th,A+Wn-th,-B-t-th];
 const a=(s,th)=>A+s-th,b=(s,th)=>B+s+th;
 const slope=[-32n,-32n,-16n,-32n,-33n,-33n,-32n,-48n];
 const REF=(t,v)=>addr(A+2n*t-v,t,t);
 mesh.push(Number(n));
 for(const v of [A-O,A,A+Wn,A+2n*Wn,A+2n*Wn+O]){
   for(const t of [0n,delta,Wn/3n,Wn-delta,Wn]){
     const th=A+2n*t-v;
     chk(-Rn/3n<th&&th<Rn/3n&&a(t,th)<b(0n,th)&&a(Wn,th)<b(t,th)&&Rn-t/16n-th>-Rn+t/16n+th,"true numerical intervals");
     legality++;
   }
 }
 for(const th of [-O,-O/2n,0n,O/2n,O]){
  chk(a(Wn,th)<b(5n*Wn/9n,th)&&b(5n*Wn/9n,th)<b(Wn,th),"complete original B_R");bands++;
  for(let i=1n;i<=n;i++){
   if(i===1n){
     // R_0 duplicates the defining true wide D terminal, lower at a(ω), right at b(0).
     const ro=addr(th,0n,0n).slice(4);
     chk(ro[0]===Rn-th&&ro[1]===Rn-th&&ro[2]===a(Wn,th)&&ro[3]===-b(0n,th),"R0 is the literal D state");
     firstTrivial++;continue;
   }
   const old=(i-1n)*delta,now=i*delta, v=A+2n*old-th;
   const lower=REF(old,v),upper=REF(old-delta,v);
   const vOld=addr(th,old,old),xNew=addr(th,now,old),uMixed=addr(th,old,now);
   chk(lower.every((x,j)=>x===vOld[j]),"exact previous diagonal V denominator");exactLower++;
   chk(upper.every((x,j)=>x>=xNew[j]),"larger numerical reference contains actual P_i+R_{i−1}");envelope++;
   chk(upper[2]===xNew[2],"actual advanced left cut restored");leftRestore++;
   chk(upper.slice(4).every((x,j)=>x>xNew[j+4]),"whole actual previous right donor enlarged");strictR++;
   chk(uMixed.every((x,j)=>x<=lower[j]),"actual mixed last relation factors through old V");
   for(let j=0;j<8;j++){chk(16n*(lower[j]-upper[j])===slope[j]*delta,"fixed oriented slope");slopeChecks++;}
   if(i===n){chk(now===Wn,"literal full endpoint");lastFull++;}
   nCases++;
  }
 }
}
console.log(JSON.stringify({mesh,det_gram:Number(det(gram)),det_regularized:Number(det(I)),unit_minor:Number(unit),nCases,exactLower,envelope,leftRestore,slopeChecks,legality,bands,firstTrivial,lastFull,strictR,scope:"Exact original scalar endpoints, same five-row compiler and complete B_R checks only; no native measured torsion computation."},null,2));
