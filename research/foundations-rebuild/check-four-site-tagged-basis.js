#!/usr/bin/env node
"use strict";
// Exact finite controls for simultaneous tagged crossing bases.
const seq=n=>Array.from({length:n},(_,i)=>i), Z=(n,m=n)=>seq(n).map(()=>seq(m).map(()=>0n));
const M=(a,p)=>(a%p+p)%p, F=(p,k)=>p**BigInt(k), I=n=>seq(n).map(i=>seq(n).map(j=>i===j?1n:0n));
const ok=(a,s)=>{if(!a)throw Error(s);}, plus=(X,Y,c=1n)=>X.map((r,i)=>r.map((v,j)=>v+c*Y[i][j]));
const scale=(X,c)=>X.map(r=>r.map(v=>v*c)), D=(n,i)=>I(n).map((r,j)=>r.map(v=>i===j?v:0n));
function mul(X,Y,p){return X.map(r=>Y[0].map((_,j)=>M(r.reduce((a,x,i)=>a+x*Y[i][j],0n),p)));}
const com=(X,Y,p)=>plus(mul(X,Y,p),mul(Y,X,p),-1n);
const iszero=(X,p)=>X.every(r=>r.every(v=>M(v,p)===0n));
const isdiag=(X,p)=>X.every((r,i)=>r.every((v,j)=>i===j||M(v,p)===0n));
function inv(a,m){
 let x=m,y=M(a,m),u=0n,v=1n;
 while(y){const q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v];}
 ok(x===1n,"nonunit");return M(u,m);
}
function inverse(P,p,m){
 const n=P.length,X=P.map((r,i)=>[...r,...I(n)[i]].map(v=>M(v,m)));
 for(let i=0;i<n;i++){
   let j=i;while(j<n&&X[j][i]%p===0n)j++;
   if(j===n)return null;
   [X[j],X[i]]=[X[i],X[j]];const u=inv(X[i][i],m);
   X[i]=X[i].map(a=>M(a*u,m));
   for(let j=0;j<n;j++)if(j!==i&&X[j][i]){const v=X[j][i];X[j]=X[j].map((a,k)=>M(a-v*X[i][k],m));}
 }
 return X.map(r=>r.slice(n));
}
function val(a,p,e){if(!a)return e;let v=0;while(v<e&&a%p===0n){a/=p;v++;}return v;}
function smith(X,p,e){
 const m=F(p,e),A=X.map(r=>r.map(x=>M(x,m))),n=A.length,S=[];
 for(let i=0;i<n;i++){
   let a=-1,b=-1,v=e;
   for(let j=i;j<n;j++)for(let k=i;k<n;k++){const w=val(A[j][k],p,e);if(w<v){a=j;b=k;v=w;}}
   if(v===e)break;
   [A[i],A[a]]=[A[a],A[i]];for(const r of A)[r[i],r[b]]=[r[b],r[i]];
   const d=F(p,v),u=inv(A[i][i]/d,m);
   for(let j=i+1;j<n;j++)if(A[j][i]){const c=M(u*(A[j][i]/d),m);for(let k=i;k<n;k++)A[j][k]=M(A[j][k]-c*A[i][k],m);}
   S.push(v);
 }
 return S;
}
function tags(N,K,q,r){
 const Ds=seq(N).map(i=>D(N,i)),Cs=Ds.map(X=>com(K,X,r));
 return [Ds.map((X,i)=>plus(X,Cs[i],2n*q)),Ds.map((X,i)=>plus(scale(X,2n),Cs[i],2n*q))];
}
const change=(A,P,Pi,r)=>A.map(X=>mul(mul(Pi,X,r),P,r));
function graph(A,N,q,r){
 const g=seq(N).map(a=>seq(N).map(b=>A.some(X=>M(q*X[a][b],r)!==0n)));
 return Math.max(...g.map(x=>x.filter(Boolean).length),...seq(N).map(b=>g.filter(r=>r[b]).length));
}
const dense=N=>seq(N).map(a=>seq(N).map(b=>a<N/2&&b>=N/2?1n:0n));
function actual(N,K,q,R){
 const [A,B]=tags(N,K,q,R),U=scale(I(N*N),q*q),V=Z(N*N),E=Z(N*N);
 for(let i=0;i<N;i++)for(let a=0;a<N;a++)for(let b=0;b<N;b++){
   const j=i,l=i^1;
   V[a*N+l][b*N+j]+=q*A[i][a][b];
   U[a*N+j][b*N+l]-=q*B[i][a][b];
   if(a===i&&b===i)E[a*N+j][b*N+l]=q;
 }
 const W=V.map((r,x)=>r.map((_,y)=>V[Math.floor(x/N)*N+y%N][Math.floor(y/N)*N+x%N]));
 return {U,V,W,E,A,B};
}
// Use non-consecutive high and low bits so dyadic residues are not periodic by row.
let seed=0x6ab2c633;
function random32(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return BigInt(seed>>>0);}
function basis(n,p,m){
 for(let trial=0;trial<1000;trial++){
   const P=seq(n).map(()=>seq(n).map(()=>((random32()<<32n)+random32())%m)),Pi=inverse(P,p,m);
   if(Pi!==null)return [P,Pi];
 }
 throw Error("sampling basis");
}
function control(){
 let cells=0,nontrivial=0,norms=0,depths=0,random=0,oldLift=0,subsets=0,idempotents=0;
 for(const p of [2n,3n,5n])for(const N of [2,4,8]){
   let k=1;while(F(p,k)<BigInt(N)**4n)k++;
   const q=F(p,k),R=F(p,3*k),K=dense(N),h=N/2,s=p===2n?1:0,d0=2*k+s;
   const {U,V,W,E,A,B}=actual(N,K,q,R);
   for(let i=0;i<N*N;i++)for(let j=0;j<N*N;j++){
     ok(M(U[i][j]+W[i][j]+E[i][j]-(i===j?q*q:0n),R)===0n&&E[i][j]>=-q&&E[i][j]<=q,"real crossing");
     if(M(W[i][j]-V[i][j],R)!==0n)nontrivial++;cells++;
   }
   ok(smith(V,p,3*k).length===N&&smith(W,p,3*k).length===N,"one-cut rank");
   ok(smith(U,p,3*k).length===(p===2n?N*N:N*N-N),"hostile U rank");norms+=3;
   const P1=plus(I(N),K,2n*q),Pi1=plus(I(N),K,-2n*q),P2=plus(I(N),K,q),Pi2=plus(I(N),K,-q);
   const one=change(A,P1,Pi1,R),two=change(B,P2,Pi2,R),old=change(B,P1,Pi1,R);
   ok(one.every(X=>isdiag(X,R))&&two.every(X=>isdiag(X,R)),"individual integral bases");
   const J=K.map((r,i)=>r.map((v,j)=>v*((i+j)%2?2n:1n))),P=plus(I(N),J,q),Pi=plus(I(N),J,-q);
   const X=change(A,P,Pi,R),Y=change(B,P,Pi,R);
   for(let d=1;d<=3*k;d++){
     const m=F(p,d); if(d<=d0)ok(Math.max(graph(A,N,q,m),graph(B,N,q,m))<=1,"old coarse basis");
     else{
       ok(Math.max(graph(X,N,q,m),graph(Y,N,q,m))===1+Math.ceil(h/2),"exact unrestricted balance");
       if(p===2n)ok(graph(old,N,q,m)===1+h,"dyadic marked lift");
     }
     depths++;
   }
   if(p===2n){
     if(h>=2)ok(graph(X,N,q,F(p,d0))>1,"dyadic balanced lift sacrifices a coarse digit");
     for(let j=0;j<10;j++){
       const L=seq(N).map(()=>seq(N).map(()=>random32()%8n)),P=plus(I(N),L,2n*q),Pi=inverse(P,p,R);
       ok(Pi!==null,"all old marked lifts are units");
       for(let d=d0+1;d<=3*k;d++){
         ok(graph(change(B,P,Pi,R),N,q,F(p,d))>=1+h,"dyadic U locked against dense marked lift");oldLift++;
       }
     }
   }
   for(let j=0;j<20;j++){
     const [P,Pi]=basis(N,p,R),X=change(A,P,Pi,R),Y=change(B,P,Pi,R);
     for(let d=d0+1;d<=3*k;d++){
       const m=F(p,d);
       ok(graph(X,N,q,m)+graph(Y,N,q,m)>=h+2,"arbitrary basis degree lower");random++;
     }
   }
 }
 for(const p of [2n,3n,5n]){
   const N=4,k=8,s=p===2n?1:0,q=F(p,k),R=F(p,3*k),K=Z(N);
   K[0][2]=1n;K[1][3]=p;K[0][3]=p**3n;K[1][2]=p**5n;
   const [A,B]=tags(N,K,q,R);
   for(let d=k+1;d<=3*k;d++){
     const m=F(p,d-k), visible=(a,b)=>K[a][b]!==0n&&val(K[a][b],p,3*k)<d-2*k-s;
     function verify(J){
       const actual=[...A,...B].every(T=>iszero(com(J,T,m),m));
       const criterion=isdiag(J,m)&&seq(N).every(a=>seq(N).every(b=>!visible(a,b)||M(J[a][a]-J[b][b],m)===0n));
       ok(actual===criterion,"exact idempotent and marked edges");
     }
     for(let mask=0;mask<1<<N;mask++){
       const J=Z(N);for(let i=0;i<N;i++)J[i][i]=BigInt((mask>>i)&1);
       verify(J);subsets++;
     }
     for(let j=0;j<8;j++){const [P,Pi]=basis(N,p,m);verify(mul(mul(P,D(N,j%N),m),Pi,m));idempotents++;}
   }
 }
 return {cells,nontrivial,norms,depths,random,oldLift,subsets,idempotents};
}
console.log(JSON.stringify(control(),null,2));
