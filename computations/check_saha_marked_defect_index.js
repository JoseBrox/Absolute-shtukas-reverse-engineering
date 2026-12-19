"use strict";
const assert = require("node:assert/strict");
const R = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],
           [2,1,0,0],[0,2,1,0],[0,0,2,1],[1,0,0,1]];
const det = A => A.length === 1 ? A[0][0] : A[0].reduce((z,x,j) =>
  z + (-1)**j*x*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0);
const bases = [], minors = {};
for(let a=0;a<8;++a)for(let b=a+1;b<8;++b)
for(let c=b+1;c<8;++c)for(let d=c+1;d<8;++d){
  const indices = [a,b,c,d], D=Math.abs(det(indices.map(j=>R[j])));
  minors[D]=(minors[D]??0)+1;
  if(D) bases.push([indices,D]);
}
assert.deepEqual(minors,{0:24,1:19,2:17,4:8,7:1,8:1});
function vp(d,p) {let v=0;while(d%p===0){++v;d/=p;}return v;}
function index(c,p,h) {
  return Math.min(...bases.map(([rows,D]) =>
    rows.reduce((z,j)=>z+Math.min(c[j],h),vp(D,p))));
}
const meet=(a,b)=>a.map((x,j)=>Math.min(x,b[j]));
const sum=(a,b)=>a.map((x,j)=>x+b[j]);
const defect=(a,b,p,h)=>index(sum(a,b),p,h)+index(meet(a,b),p,h)-index(a,p,h)-index(b,p,h);
const profiles=Array.from({length:256},(_,mask)=>R.map((_,j)=>mask>>j&1));
function histogram(p) {
  const sums=new Map(), first=profiles.map(c=>index(c,p,1)), second=profiles.map(c=>index(c,p,2));
  const hist=[0,0,0,0,0,0];
  for(let i=0;i<256;++i)for(let j=i;j<256;++j){
    const u=i|j, v=i&j;
    if(first[u]+first[v]-first[i]-first[j]){++hist[0];continue;}
    const key=u+256*v;
    if(!sums.has(key))sums.set(key,index(sum(profiles[i],profiles[j]),p,2));
    const d=sums.get(key)+second[v]-second[i]-second[j];
    ++hist[1+d];
  }
  return hist;
}
assert.deepEqual(histogram(2),[14932,14041,3504,393,25,1]);
assert.deepEqual(histogram(3),[19983,11284,1440,172,16,1]);
assert.deepEqual(histogram(5),[19983,11284,1440,172,16,1]);
assert.deepEqual(histogram(7),[19905,11347,1455,172,16,1]);
function brute(c,p,h){
  const q=p**h, step=c.slice(0,4).map(x=>p**Math.max(h-x,0));
  const out=c.slice(4).map(x=>p**Math.min(x,h));
  let n=0;
  for(let x=0;x<q;x+=step[0])for(let y=0;y<q;y+=step[1])
  for(let z=0;z<q;z+=step[2])for(let w=0;w<q;w+=step[3])
    if(((2*x+y)*out[0])%q===0 && ((2*y+z)*out[1])%q===0 &&
       ((2*z+w)*out[2])%q===0 && ((w+x)*out[3])%q===0) ++n;
  return n;
}
const lo=[2,2,2,2,1,1,1,1];
assert.equal(defect(lo,lo,7,2)-defect(lo,lo,3,2),-1);
const hiA=[1,1,1,1,1,0,0,0], hiB=[1,1,1,1,0,1,0,0];
assert.equal(defect(hiA,hiB,7,2)-defect(hiA,hiB,3,2),2);
let seed=20261219, pairs=0;
const rand=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0;};
for(const [p,h,n] of [[2,3,200],[3,2,130],[5,2,65],[7,2,45],[11,1,64]]) {
  for(let k=0;k<n;++k){
    const a=R.map(()=>rand()%(h+2)), b=R.map(()=>rand()%(h+2));
    if(p===7 && k>3){a[k%4]=0;b[k%4]=0;}
    const got=[a,b,sum(a,b),meet(a,b)].map(c=>{
      const v=brute(c,p,h);assert.equal(v,p**index(c,p,h));return v;
    });
    assert.equal(got[2]*got[3],p**defect(a,b,p,h)*got[0]*got[1]);
    ++pairs;
  }
}
assert.equal(pairs,504);
console.log("Verified 70 minors, four binary histograms and 504 direct arbitrary-cap profile pairs.");
