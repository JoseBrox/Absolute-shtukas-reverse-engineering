#!/usr/bin/env node
"use strict";
const fs=require('node:fs'), {createHash}=require('node:crypto');
const src=fs.readFileSync(process.argv[2]||'rebuild-or3-routing41.js');
if(createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex')!=='4005dc3175af88dd566d20477c1164f832d1f42c')throw Error('wrong routing41');
const ss=String(src), lo=ss.indexOf('function rebuildOR36('), hi=ss.indexOf('function rebuildK36(');
if(lo<0||hi<=lo)throw Error('missing exact OR head builder');
const OR=new Function(ss.slice(lo,hi)+'\nreturn rebuildOR36;')();
const ns=n=>Array.from({length:n},(_,i)=>i), I=n=>ns(n).map(i=>ns(n).map(j=>BigInt(i===j)));
const dot=(u,v)=>u.reduce((a,x,i)=>a+x*v[i],0n), tr=A=>A[0].map((_,i)=>A.map(r=>r[i]));
const mm=(A,B)=>A.map(x=>tr(B).map(y=>dot(x,y))), ck=(b,s)=>{if(!b)throw Error(s);};
const eq=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]), zero=r=>r.every(x=>!x), abs=x=>x<0n?-x:x;
function echelon(M,n,track=false){
 const A=M.map(r=>r.slice()), U=track?I(A.length):[];
 const swap=(i,j)=>{for(const T of [A,U])if(T.length)[T[i],T[j]]=[T[j],T[i]];};
 const add=(j,i,z)=>{for(const T of [A,U])if(T.length)T[j]=T[j].map((x,k)=>x+z*T[i][k]);};
 let i=0;
 for(let k=0;k<n&&i<A.length;k++){
  let j=A.findIndex((r,l)=>l>=i&&r[k]);if(j<0)continue;swap(i,j);
  for(j=i+1;j<A.length;j++)while(A[j][k]){add(j,i,-(A[j][k]/A[i][k]));if(A[j][k])swap(j,i);}
  i++;
 }
 return [A.slice(0,i),U.slice(i)];
}
const span=(M,n)=>echelon(M,n)[0];
const ker=(M,n)=>M.length?echelon(tr(M),M.length,true)[1]:I(n);
function mem(x,B){
 x=x.slice();for(const b of B){const k=b.findIndex(v=>v);if(x[k]%b[k])return false;
 const z=x[k]/b[k];if(z)x=x.map((v,i)=>v-z*b[i]);}return zero(x);
}
function smith(M){
 const A=M.map(r=>r.slice()), h=A.length,w=A[0].length,s=[];
 const rs=(i,j)=>{[A[i],A[j]]=[A[j],A[i]];};const cs=(i,j)=>{for(const r of A)[r[i],r[j]]=[r[j],r[i]];};
 const ra=(j,i,z)=>{A[j]=A[j].map((x,k)=>x+z*A[i][k]);};const ca=(j,i,z)=>{for(const r of A)r[j]+=z*r[i];};
 for(let k=0;k<Math.min(h,w);k++){
  let a=-1,b=-1;
  for(let i=k;i<h&&a<0;i++)for(let j=k;j<w;j++)if(A[i][j]){a=i;b=j;break;}
  if(a<0)break;rs(k,a);cs(k,b);
  again:for(;;){
   const d=A[k][k];
   for(let i=k+1;i<h;i++)if(A[i][k]){ra(i,k,-(A[i][k]/d));if(A[i][k]){rs(k,i);continue again;}}
   for(let j=k+1;j<w;j++)if(A[k][j]){ca(j,k,-(A[k][j]/d));if(A[k][j]){cs(k,j);continue again;}}
   for(let i=k+1;i<h;i++)for(let j=k+1;j<w;j++)if(A[i][j]%d){ra(k,i,1n);continue again;}
   s.push(abs(d));break;
  }
 }
 ck(A.every((r,i)=>r.every((v,j)=>i===j&&i<s.length?abs(v)===s[i]:!v))&&s.every((v,i)=>!i||v%s[i-1]===0n),'Smith');
 return s;
}
const want=(M,k,l)=>eq(smith(M),Array(k).fill(1n).concat(Array(l).fill(2n)));
const C=[[1,4,2,8],[8,2,4,1],[1,4,8,2],[2,8,1,4]].map(p=>{
 const O=OR(p),F=[8,9,2,4].map(O.phys), A=O.orbase(F,0),B=O.orbase(F,1), LX=span(B.marks[2],64);
 const cut=L=>{const G=L.flatMap(i=>B.ann[i]).map(v=>LX.map(u=>dot(u,v)));ck(smith(G).every(v=>v===1n),'literal cut');return mm(ker(G,LX.length),LX);};
 const U=cut([1,5,13]),W=cut([4,9,12]),seed=mm(B.marks[3],B.Q[1]).concat(U,W);
 const Q=span([I(64),B.Q[0],B.Q[2],mm(B.Q[0],B.Q[2])].flatMap(M=>mm(seed,M)),64);
 const L=tr(A.Q[1]).concat(A.ann[3],Q), M=span(L,64), P=O.port;
 ck(U.length===16&&W.length===0&&Q.length===33&&L.length===113&&want(L,46,2),'raw unsaturated');
 const bit=i=>+Boolean(O.H[i>>3]&p[1]), take=(r,b)=>r.filter((_,i)=>bit(i)===b);
 for(const b of [0,1]){
  const R=L.map(r=>take(r,b)), J=P.obs.map(r=>take(r,b)), H=span(R,32);
  ck(R[0].length===32&&want(R,b?23:26,b?0:1)&&want(R.concat(J),b?23:27,0),'fibre Smith');
  ck(mem(J[0],H)===Boolean(b)&&mem(J[1],H)&&mem(J[0].map(x=>2n*x),H),'actual probe memberships');
 }
 return {O,p,L,M,P,bit};
});
function edge(X,Y,r){const w=x=>Y.p.reduce((z,a,j)=>z^(x&X.p[j]?a:0),0);return 8*Y.O.ind(w(X.O.H[r>>3]))+Y.O.ind(w(X.O.H[r&7]));}
function move(X,Y,r){const v=Array(64).fill(0n);r.forEach((a,i)=>{v[edge(X,Y,i)]=a;});return v;}
const X=C[0], w=ns(64).map(i=>BigInt([26,27,28,29].includes(i)));
const d=ns(64).map(i=>i===40?-1n:BigInt([42,43,44,45].includes(i)));
ck(eq(X.L[42],I(64)[10])&&eq(X.P.f3,ns(64).map(i=>i===42?1n:[10,34].includes(i)?-1n:0n)),'bit-zero row');
let rowInclusions=0,probeRows=0,f3Rows=0;
for(let a=0;a<4;a++)for(let b=a+1;b<4;b++){
 const S=C[a],T=C[b];
 ck(ns(64).every(i=>S.bit(i)===T.bit(edge(S,T,i))),'physical bit');
 ck(S.M.every(r=>mem(move(S,T,r),T.M))&&T.M.every(r=>mem(move(T,S,r),S.M)),'unsaturated spans');
 ck(S.P.obs.every((r,j)=>eq(move(S,T,r),T.P.obs[j]))&&eq(move(S,T,S.P.f3),T.P.f3),'edge probes and landing');
 rowInclusions+=S.M.length+T.M.length;probeRows+=2;f3Rows++;
}
for(const Y of C){
 const v=move(X,Y,d), z=move(X,Y,w), t=Y.P.f3.map((c,i)=>Y.bit(i)?0n:c);
 ck(ns(64).every(i=>(!v[i]||Y.bit(i)===1)&&(!z[i]||Y.bit(i)===0))&&[42,47].every(i=>Y.bit(edge(X,Y,i))===1),'support');
 ck(mem(t,Y.M)&&Y.L.every(r=>!dot(r,v)&&dot(r,z)%2n===0n)&&eq(Y.P.obs.map(r=>dot(r,v)),[0n,0n])&&eq(Y.P.obs.map(r=>dot(r,z)),[-1n,0n])&&dot(Y.P.f3,v)===1n&&dot(Y.P.f3,z)===0n,'two witnesses');
}
console.log(JSON.stringify({raw:[46,2],fibre0:[26,1],fibre1:[23,0],rowInclusions,probeRows,f3Rows,allFourCharts:true}));
