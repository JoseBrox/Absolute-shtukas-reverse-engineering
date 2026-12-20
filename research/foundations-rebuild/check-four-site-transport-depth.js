#!/usr/bin/env node
"use strict";
// Exact finite controls for the AP-007.6c simultaneous transport-depth bound.
const seq=n=>Array.from({length:n},(_,i)=>i);
const zeros=(h,w=h)=>seq(h).map(()=>seq(w).map(()=>0n));
const check=(x,s)=>{if(!x)throw Error(s);};
const mod=(a,m)=>((a%m)+m)%m;
const pow=(p,e)=>p**BigInt(e);
function inv(a,m) {
  let r=m,s=mod(a,m),x=0n,y=1n;
  while(s) {const q=r/s;[r,s]=[s,r-q*s];[x,y]=[y,x-q*y];}
  check(r===1n,"nonunit pivot");return mod(x,m);
}
function powerMod(a,n,m) {
  let v=1n; while(n){if(n%2)v=mod(v*a,m); a=mod(a*a,m); n=Math.floor(n/2);}
  return v;
}
function valuation(a,p,e) {
  if(a===0n)return e;
  let v=0;while(v<e&&a%p===0n){a/=p;v++;} return v;
}
function smith(M,p,e) {
  const ring=pow(p,e), A=M.map(r=>r.map(a=>mod(a,ring))), h=A.length,w=A[0].length,s=[];
  for(let i=0;i<Math.min(h,w);i++) {
    let v=e, a=-1,b=-1;
    for(let j=i;j<h;j++) for(let k=i;k<w;k++){
      const u=valuation(A[j][k],p,e);
      if(u<v){v=u;a=j;b=k;}
    }
    if(v===e)break;
    [A[i],A[a]]=[A[a],A[i]];
    for(const row of A)[row[i],row[b]]=[row[b],row[i]];
    const d=pow(p,v), ui=inv(A[i][i]/d,ring);
    for(let j=i+1;j<h;j++) if(A[j][i]){
      check(A[j][i]%d===0n,"min pivot valuation");
      const f=mod((A[j][i]/d)*ui,ring);
      for(let k=i;k<w;k++) A[j][k]=mod(A[j][k]-f*A[i][k],ring);
      check(A[j][i]===0n,"column clear");
    }
    s.push(v);
  }
  return s;
}
const count=(s,d)=>s.filter(a=>a<d).length;
const length=(s,d)=>s.reduce((x,a)=>x+Math.max(0,d-a),0);
function pt(A,h,w=h) {
  return seq(h*w).map(x=>seq(h*w).map(y=>{
    const i=Math.floor(x/w),j=x%w,k=Math.floor(y/w),l=y%w;
    return A[i*w+l][k*w+j];
  }));
}
function take(A,i,j,w){
  return seq(w).map(a=>seq(w).map(b=>A[i*w+a][j*w+b]));
}
function graph(A,p,e,h,w=h) {
  const cuts=seq(h).map(i=>seq(h).map(j=>smith(take(A,i,j,w),p,e)));
  return d=>{
    const r=cuts.map(row=>row.map(s=>count(s,d)));
    const deg=r.map(row=>row.filter(Boolean).length);
    const omega=Math.max(0,...seq(h).map(j=>deg.reduce((s,v,i)=>s+(r[i][j]?v:0),0)));
    return [omega,r.flat().reduce((s,a)=>s+a,0)];
  };
}
function exactDet(M) {
  const A=M.map(r=>r.slice()); let prev=1n, sign=1n;
  for(let i=0;i<A.length-1;i++){
    let j=i;while(j<A.length&&!A[j][i])j++;
    if(j===A.length)return 0n;
    if(j!==i){[A[j],A[i]]=[A[i],A[j]]; sign=-sign;}
    for(let j=i+1;j<A.length;j++)for(let k=i+1;k<A.length;k++){
      const x=A[i][i]*A[j][k]-A[j][i]*A[i][k];
      check(x%prev===0n,"Bareiss exact division"); A[j][k]=x/prev;
    }
    prev=A[i][i]; for(let j=i+1;j<A.length;j++)A[j][i]=0n;
  }
  return sign*A.at(-1).at(-1);
}
let rng=0x9e3779b9;
function rand(b){rng=(Math.imul(rng,1664525)+1013904223)|0; return (rng>>>0)%b;}
function cutoff(q,m){return q>=BigInt(m)**2n&&q>=3n;}
function detControls(){
  let tests=0, layers=0;
  for(const p of [2n,3n,5n]) for(const m of [1,2,3,7,9,16]){
    let k=1;while(!cutoff(pow(p,k),m))k++;
    const q=pow(p,k);
    for(let i=0;i<9;i++){
      const A=seq(m).map(x=>seq(m).map(y=>(x===y?q*q:0n)-BigInt(rand(Number(2n*q+1n)))+q));
      const d=exactDet(A);
      check(d>0n&&d<2n*q**BigInt(2*m),"determinant size");
      check(valuation(d,p,3*k*m)<=2*k*m,"valuation budget");
      const s=smith(A,p,3*k);
      for(let d=2*k+1;d<=3*k;d++){check(length(s,d)>=(d-2*k)*m,"determinant length");layers++;}
      tests++;
    }
  }
  return {tests,layers};
}
function randomGraph(){
  let tests=0;
  for(const p of [2n,3n,5n]) for(const h of [2,3,4]) for(const w of [2,3]) for(let z=0;z<12;z++){
    const e=5,V=zeros(h*w);
    for(let i=0;i<h;i++)for(let j=0;j<h;j++) if(rand(5)<3) {
      const t=rand(e); for(let a=0;a<w;a++)for(let b=0;b<w;b++)
        V[i*w+a][j*w+b]=pow(p,t)*BigInt(rand(6)-3);
    }
    const s=smith(V,p,e), t=smith(pt(V,h,w),p,e), f=graph(V,p,e,h,w);
    for(let d=1;d<=e;d++){
      const [o,b]=f(d);
      check(count(t,d)<=b && b<=o*count(s,d),"literal block-edge bound"); tests++;
    }
  }
  return tests;
}
function packed(A,idx,q){
  // The chosen near-identity lift on each physical triple is upper triangular.
  for(let i=0;i<idx.length;i++)for(let j=i+1;j<idx.length&&Math.floor(j/3)===Math.floor(i/3);j++)
    A[idx[i]][idx[j]]=j-i===1?-q:-1n;
}
function witnesses(){
  let layers=0, cells=0, exactRanks=0, sharpBlocks=0;
  for(const p of [2n,3n]) for(const h of [2,4,8]){
    const m=h*h; let k=1;
    while(!cutoff(pow(p,k),m))k++;
    const q=pow(p,k), e=3*k;
    for(let n=1;n<=h;n++)for(const a of [0,k,2*k,2*k+1]){
      const V=zeros(m), E=zeros(m);
      for(let i=0;i<n;i++)for(let j=0;j<n;j++)V[i*h+i][j*h+j]=pow(p,a);
      const H=seq(m).filter(x=>Math.floor(x/h)<n&&x%h<n), out=seq(m).filter(x=>!H.includes(x));
      packed(E,out,q); const W=pt(V,h), A=seq(m).map(i=>seq(m).map(j=>(i===j?q*q:0n)-E[i][j]));
      const U=A.map((row,i)=>row.map((v,j)=>v-W[i][j]));
      for(let i=0;i<m;i++)for(let j=0;j<m;j++){
        check(mod(U[i][j]+W[i][j]+E[i][j]-(i===j?q*q:0n),q**3n)===0n,"actual error-box equation");
        check(E[i][j]>=-q&&E[i][j]<=q,"actual error size"); cells++;
      }
      const sv=smith(V,p,e),sw=smith(W,p,e),su=smith(U,p,e),tv=smith(pt(U,h),p,e);
      const f=graph(V,p,e,h), g=graph(U,p,e,h);
      check(count(sv,e)===1&&count(sw,e)===n*n,"sharp degree-square fixture"); sharpBlocks++;
      check(count(su,e)===Math.ceil(out.length/3)+(a===2*k?n*(n-1)/2:n*n),"hostile witness exact U budget");
      for(let d=1;d<=e;d++){
        const [o,b]=f(d),[o2,b2]=g(d);
        check(count(sw,d)<=b&&b<=o*count(sv,d),"V grade transport");
        check(count(tv,d)<=b2&&b2<=o2*count(su,d),"U grade transport");
        if(d>2*k) {
          const agg=(g,r)=>seq(d).reduce((sum,z)=>sum+Math.min(m,g(z+1)[0]*count(r,z+1)),0);
          const need=(d-2*k)*m;
          check(length(su,d)+agg(f,sv)>=need,"V-side graded inequality");
          check(length(sv,d)+agg(g,su)>=need,"U-side graded inequality");layers+=2;
        }
      }
    }
    const E=zeros(m);packed(E,seq(m),q);
    const A=E.map((r,i)=>r.map((v,j)=>(i===j?q*q:0n)-v));
    check(smith(A,p,e).length===Math.ceil(m/3),"sharp full combined rank");exactRanks++;
  }
  return {layers,cells,exactRanks,sharpBlocks};
}
function rootOfUnity(N,p,e){
  // 3 mod 17 has order 16; lift one primitive Nth root through p^e.
  let t=powerMod(3n,16/N,p);
  for(let i=1;i<e;i++){
    const modulus=pow(p,i+1), h=pow(p,i), prev=t;
    let found=false;
    for(let m=0n;m<p;m++) if(powerMod(prev+m*h,N,modulus)===1n){t=prev+m*h;found=true;break;}
    check(found,"Hensel lift");
  }
  check(powerMod(t,N,pow(p,e))===1n&&powerMod(t,N/2,p)!==1n,"primitive root");
  return t;
}
function fftTransport(){
  let entries=0, profiles=0;
  for(const N of [2,4,8]){
    const p=17n,m=N*N;let k=1;while(!cutoff(pow(p,k),m))k++;
    const e=3*k, ring=pow(p,e), q=pow(p,k), z=rootOfUnity(N,p,e), ui=inv(BigInt(N),ring);
    const V=seq(m).map(a=>seq(m).map(b=>{
      const i=Math.floor(a/N),j=a%N,l=Math.floor(b/N),t=b%N;
      const diff=(i-l+N)%N;
      return BigInt((13*diff+11*j+19*t)%79)*pow(p,k)+pow(p,2*k+1)*BigInt(2*a+b+1);
    }));
    const VI=seq(m).map(a=>seq(m).map(b=>{
      const i=Math.floor(a/N),j=a%N,l=Math.floor(b/N),t=b%N;
      let s=0n;
      for(let x=0;x<N;x++)for(let y=0;y<N;y++){
        s+=powerMod(z,(N-(x*i)%N)%N,ring)*V[x*N+j][y*N+t]*powerMod(z,(y*l)%N,ring);
      }
      const v=mod(ui*s,ring);
      if(i!==l) check(v%pow(p,Math.min(e,2*k+1))===0n,"upper-digit-only leakage after Fourier");
      entries++;return v;
    }));
    const g=graph(VI,p,e,N), sv=smith(V,p,e), si=smith(VI,p,e), tw=smith(pt(V,N),p,e);
    check(sv.join()===si.join(),"unimodular Fourier basis");
    const VT=pt(V,N);
    const U=V.map((r,i)=>r.map((_,j)=>(i===j?q*q:0n)-VT[i][j]));
    const su=smith(U,p,e);
    for(let d=1;d<=e;d++){
      check(count(tw,d)<=g(d)[1]&&g(d)[1]<=g(d)[0]*count(si,d),"Fourier transport grade");
      if(d<=2*k+1)check(g(d)[0]<=1,"old depths really block diagonal");
      if(d>2*k){
        const add=seq(d).reduce((x,t)=>x+Math.min(m,g(t+1)[0]*count(si,t+1)),0);
        check(length(su,d)+add>=(d-2*k)*m,"physical error bound meets transformed support");
      }
      profiles++;
    }
  }
  return {entries,profiles};
}
console.log(JSON.stringify({det:detControls(),rgb:randomGraph(),hostile:witnesses(),fourier:fftTransport()},null,2));
