"use strict";
const assert = require("node:assert/strict");
const L=["1","-1","i","-i","j","-j","k","-k"];
const R=[2,3,1,0,7,6,4,5]; // g -> gi: j*i=-k, k*i=j
const e=[1,-1,0,0,0,0,0,0];
const power=(g,r)=>{while(r--)g=R[g];return g;};
for(let g=0;g<8;g++) {assert.equal(power(g,4),g);assert.equal(power(g,2),g^1);}
const choose=(n,k)=>{if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n+1-i)/BigInt(i);return v;};
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
function det(M) {
  if(!M.length)return 1n;
  let d=0n; for(let i=0;i<M.length;i++) d+=(i%2?-1n:1n)*M[0][i]*det(M.slice(1).map(r=>r.filter((_,k)=>k!==i)));
  return d;
}
function subs(n,k,start=0) {
  if(!k)return [[]]; const a=[];
  for(let i=start;i<=n-k;i++)for(const r of subs(n,k-1,i+1))a.push([i,...r]);
  return a;
}
function primeVal(a,p) {
  assert.notEqual(a,0n); if(a<0n)a=-a;
  let v=0; while(a%p===0n){a/=p;v++;} return v;
}
function matrix(a,b,c) {
  return Array.from({length:b},(_,i)=>Array.from({length:b},(_,j)=>{
    const k=i-j; return k<0||k>a?0n:choose(a,k)*c**BigInt(a-k);
  }));
}
function invariantFactors(M) {
  const d=[1n]; for(let k=1;k<=M.length;k++) {
    let v=0n; const S=subs(M.length,k);
    for(const I of S) for(const J of S) v=gcd(v,det(I.map(i=>J.map(j=>M[i][j]))));
    assert(v>0n);d.push(v);
  }
  return d.slice(1).map((v,i)=>{assert.equal(v%d[i],0n);return v/d[i];});
}
function smithExpected(a,b,q,p) {
  const xp=p===2n?1:0, yp=p===3n?1:0;
  if(!q)return Array(a+b).fill(0);
  [a,b]=a<=b?[a,b]:[b,a];
  let out;
  if(a===1)out=[b*q];
  if(a===2&&b===2){let v=Math.min(2*q,q+xp);out=[v,4*q-v];}
  if(a===2&&b===3)out=[2*q+yp,4*q-yp];
  if(a===3)out=[q+yp,3*q+xp,5*q-xp-yp];
  return [...Array(a+b-out.length).fill(0),...out];
}
function fromJets(a,b,x,y) {
  // Coordinate basis (X-x)^k, k=0,...,a+b-1. Top rows are actual
  // early Hasse jets; bottom rows are late Hasse jets at y.
  const c=y-x, n=a+b;
  return Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>{
    if(i<a)return i===j?1n:0n;
    const r=i-a;
    return j<r?0n:choose(j,r)*c**BigInt(j-r);
  }));
}
function boundaryBlock(M,a,b) {
  // First a columns can be subtracted from the last b rows using actual
  // early readings. The lower right block originally multiplies by
  // (c+Y)^a in the local remainder coordinates Y=X-y.
  // Change last b columns from (X-x)^(a+j) to (X-x)^a(X-y)^j, a
  // unit triangular basis change.
  return Array.from({length:b},(_,i)=>Array.from({length:b},(_,j)=>{
    let v=0n;
    // c is read from the r=0 jet of X-x.
    const c=M[a][1];
    for(let k=0;k<=j;k++)v+=choose(j,k)*(-c)**BigInt(j-k)*M[a+i][a+k];
    return v;
  }));
}
function directImageSize(M,p,depth) {
  const m=p**BigInt(depth), N=Number(m), b=M.length, out=new Set();
  for(let z=0;z<N**b;z++){
    let w=z; const X=Array.from({length:b},()=>{let v=BigInt(w%N);w=Math.floor(w/N);return v;});
    const v=M.map(row=>row.reduce((s,c,k)=>s+c*X[k],0n)%m);
    out.add(v.join(","));
  }
  return BigInt(out.size);
}
let surveyed=0, enumerations=0;
for(const p of [2n,3n,5n,7n]) for(const q of [0,1,2,3]){
  const c=p**BigInt(q);
  for(let a=1;a<=3;a++)for(let b=1;b<=3;b++) {
    const M=fromJets(a,b,0n,c), B=boundaryBlock(M,a,b);
    assert.deepEqual(B,matrix(a,b,c));
    assert.equal(det(M),c**BigInt(a*b));
    const s=[...Array(a).fill(0),...invariantFactors(B).map(x=>primeVal(x,p))];
    assert.deepEqual(s,smithExpected(a,b,q,p));
    if((p===2n||p===3n)&&q<=2)for(let d=1;d<=3;d++){
      const len=b*d-s.slice(a).reduce((x,y)=>x+Math.min(d,y),0);
      assert.equal(directImageSize(B,p,d),p**BigInt(len));
      enumerations++;
    }
    surveyed++;
  }
}
function overlap(nodes,r,sign,p) {
  let total=0,C=0n,dim=0; const smith=[];
  for(let g=0;g<8;g++) {
    const a=2+e[g], b=2+sign*e[power(g,r)];
    const M=fromJets(a,b,nodes[0],nodes[r]), B=boundaryBlock(M,a,b);
    const s=[...Array(a).fill(0),...invariantFactors(B).map(x=>primeVal(x,p))];
    smith.push(...s);
    total+=a*b;
    for(const x of s)C+=BigInt(x);
    dim+=a+b;
  }
  const clipped=Array.from({length:6},(_,d)=>smith.reduce((x,v)=>x+Math.min(d+1,v),0));
  return {products:total,dim,loss:Number(C),clipped,firstExact:Math.max(...smith)};
}
const good=[0n,2n,6n], split=[0n,1n,3n];
for(let r=1;r<=2;r++) {
  const traces=[0,-2];
  const pp=overlap(good,r,1,2n), pm=overlap(good,r,-1,2n);
  assert.equal(pp.loss,pp.products);assert.equal(pm.loss,pm.products);
  assert.equal((pp.loss-pm.loss)/2,traces[r-1]);
  assert.equal(pp.dim,32);assert.equal(pm.dim,32);assert.equal(pp.firstExact,r===1?4:3);assert.equal(pm.firstExact,4);
  const a3=overlap(good,r,1,3n), b3=overlap(good,r,-1,3n);
  assert.equal(a3.loss,r===1?0:30);assert.equal(b3.loss,r===1?0:34);
  assert.equal(overlap(split,r,1,2n).loss,0); assert.equal(overlap(split,r,-1,2n).loss,0);
  console.log(JSON.stringify({r,trace:traces[r-1],p2:[pp,pm],p3:[a3,b3],splitP2:0}));
}
console.log("checked",surveyed,"symbolic local Smith cases and",enumerations,"direct modular-image cardinalities");
