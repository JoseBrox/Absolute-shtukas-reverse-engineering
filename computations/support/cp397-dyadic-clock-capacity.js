'use strict';
const assert=require('node:assert/strict');
const parity=x=>x.toString(2).replaceAll('0','').length%2;
const seq=n=>Array.from({length:n},(_,i)=>i);
const C=(y,n)=>y===0?0:y-n/2;
const R=(x,n)=>2*x-(n-1);
const same=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const sum=a=>a.reduce((s,x)=>s+x,0);
function signclass(y,n){return y===0||y===n/2?0:Math.min(y,n-y);}
function test(n,name,F,{sign,fullK,fullC=true}){
  const blocks={};for(const x of seq(n))for(const y of seq(n)){const j=F(x,y);(blocks[j]??=[]).push([x,y]);if(sign)assert.equal(j,F(x,(n-y)%n));}
  const sizes=[];
  for(const z of Object.values(blocks)){
    sizes.push(z.length);
    assert.equal(sum(z.map(([x])=>2*x)),z.length*(n-1));
    assert.equal(sum(z.map(([x])=>6*x*x)),z.length*(n-1)*(2*n-1));
    assert.equal(sum(z.map(([x,y])=>R(x,n)*C(y,n))),0);
    if(fullK)assert(seq(n).every(x=>z.filter(([k])=>k===x).length*n===z.length));
    if(fullC)assert(seq(n).every(y=>z.filter(([k,c])=>c===y).length*n===z.length));
  }
  assert(sizes.every(x=>x===sizes[0]));
  return {n,name,labels:sizes.length,cell:sizes[0]};
}
const results=[];
for(const n of [2,4,8,16,32]){
 if(n===2)results.push(test(n,'full-sign',(x,y)=>x^y,{sign:true,fullK:true}));
 else results.push(test(n,'full-sign',(x,y)=>(x+signclass(y,n))%(n/2),{sign:true,fullK:true}));
 if(n>=8){
  const A=[seq(n).filter(x=>parity(x)===0),seq(n).filter(x=>parity(x)===1)];
  results.push(test(n,'moment-sign',(x,y)=>parity(x)*(n/2)+(A[parity(x)].indexOf(x)+signclass(y,n))%(n/2),{sign:true,fullK:false}));
  const r=Math.log2(n),basis=[...seq(r-1).map(j=>1|(1<<(j+1))),7];
  const phi=seq(n).map(y=>{
   const s=+(y===0||y<n/2), m=Math.abs(C(y,n));
   const target=[s,...seq(r-1).map(j=>s^((m>>j)&1))];
   const image=seq(n).filter(z=>same(basis.map(v=>parity(v&z)),target));
   assert.equal(image.length,1);return image[0];
  });
  assert.equal(new Set(phi).size,n);
  results.push(test(n,'full-moments-sign-not-required',(x,y)=>x^phi[y],{sign:false,fullK:true}));
 }
}
function coarseClasses(r,s){
 const n=2**r,b=2**s,h=r-s,m=2**h,half=m/2;
 const out=Array(n);let o=0;
 for(let v=0;v<b;v++){
  const w=(b-v)%b;
  if(v>w)continue;
  if(v===w){
   let i=0;
   if(v===0){out[0]=out[n/2]=o*half;i++;}
   for(let y=v;y<n;y+=b){
    const z=(n-y)%n;
    if(out[y]!==undefined||y>z)continue;
    out[y]=out[z]=o*half+i++;
   }
   assert.equal(i,half);o++;
  }else{
   for(let j=0;j<m;j++){const y=v+b*j,z=(n-y)%n;out[y]=out[z]=o*half+j;}
   o+=2;
  }
 }
 assert.equal(o,b);assert.equal(new Set(out).size,n/2);
 assert(out.every((x,j)=>x===out[(n-j)%n]));
 return out;
}
function lin(x,col){
 let xout=0;for(let j=0;j<col.length;j++)if((x>>j)&1)xout^=col[j];return xout;
}
function maps(nK,hiK,nC,hiC,k){
 const mk=Math.min(hiK,k), mc=Math.min(hiC,k);
 assert(mk+mc>=k);
 const K=Array(nK).fill(0),C=Array(nC).fill(0);
 for(let j=0;j<mk;j++)K[nK-hiK+j]=1<<j;
 for(let j=mk;j<k;j++)K[j-mk]=1<<j;
 for(let j=0;j<mc;j++)C[j]=1<<(k-mc+j);
 for(let j=0;j<k-mc;j++)C[hiC+j]=1<<j;
 return [K,C];
}
function shallow(r,s,F,answer){
 const n=2**r,b=2**s;
 for(let x=0;x<b;x++)for(let y=0;y<b;y++){
  const bins={};
  for(let u=x;u<n;u+=b)for(let v=y;v<n;v+=b){const j=F(u,v);bins[j]=(bins[j]??0)+1;}
  assert.equal(Object.keys(bins).length,answer);
  assert(Object.values(bins).every(z=>z*answer===(n/b)**2));
 }
}
const stronger=(x,y)=>(x>>1)^(y&1);
assert.equal(test(4,'original-high-bit',stronger,{sign:true,fullK:true}).labels,2);
shallow(2,1,stronger,2);
for(const label of [0,1]){
 const c0=label===0?2:1;
 assert.equal(stronger(0,c0%4),label);
 assert.equal(stronger(1,c0%4),label);
 assert.equal(stronger(2,(c0+1)%4),label);
}
let shallowTests=1;
for(let r=2;r<=5;r++)for(let s=1;s<r;s++){
 const n=2**r,hi=r-s,CC=coarseClasses(r,s),k=Math.min(r-1,2*hi-1);
 const [A,B]=maps(r,hi,r-1,hi-1,k);
 const F=(x,y)=>lin(x,A)^lin(CC[y],B);
 assert.equal(test(n,'full-sign-shallow',F,{sign:true,fullK:true}).labels,2**k);
 shallow(r,s,F,2**k);shallowTests++;
 if(r>=3){
  const k1=Math.min(r-1,2*hi-2),[A1,B1]=maps(r-1,hi-1,r-1,hi-1,k1);
  const F1=(x,y)=>(parity(x)<<k1)^(lin(x%(n/2),A1)^lin(CC[y],B1));
  assert.equal(test(n,'moment-sign-shallow',F1,{sign:true,fullK:false}).labels,2**(k1+1));
  shallow(r,s,F1,2**(k1+1));shallowTests++;
 }
}
for(const n of [2,4,8,16]){
 const Q=37,M=n*Q,cs=[...seq(M).map(x=>x+1),...seq(M).map(x=>-x-1)];
 for(const j of seq(n)){
  const data=cs.filter(x=>(x%n+n)%n===j);
  assert.equal(data.length,2*Q);
  const sixformula=6*j*j-6*n*j+n*n*(2*Q*Q+1)+(j===0?3*n*n*Q:0);
  assert.equal(6*sum(data.map(x=>x*x)),2*Q*sixformula);
 }
}
for(const x of seq(4))for(const y of seq(4))for(const b of seq(4)){
 if(x+y+2*b===6)assert.notEqual(x*x+y*y+2*b*b,14);
}
const p=(a,b)=>sum(a.map((x,j)=>x*b[j]));
const a0=[1,.5],a1=[1.5,.5],b0=[.5,.25],b1=[.75,.125];
assert.equal((p(a0,b0)+p(a1,b1))/2,29/32);
assert.equal((p(a0,b1)+p(a1,b0))/2,27/32);
console.log(JSON.stringify({results,shallowTests,signedCells:[29/32,27/32]}));
