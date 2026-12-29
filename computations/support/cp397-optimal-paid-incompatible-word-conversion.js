'use strict';
const assert=require('node:assert/strict');
const letters=Array.from({length:8},(_,j)=>[j>>2,(j>>1)&1,j&1]);
const xor=(a,b)=>a.map((x,j)=>x^b[j]);
const e=x=>x[2]^(x[0]&x[1]);
const key=x=>x.join('');
const getq=(x,y)=>{const u=xor(x,y);return [u[0],u[1],u[2]^e(x)^e(y)]};
const valid=(q,a,b)=>q[0]===(a^b)&&(a!==b||q[2]===(a&q[1]));
const qs=[...new Map(letters.flatMap(x=>letters.map(y=>getq(x,y))).map(q=>[key(q),q])).values()];
assert.equal(qs.length,7);
const words=(n,a)=>n?a.flatMap(x=>words(n-1,a).map(w=>[x,...w])):[[]];
const gray=x=>x.map(Number);
const sum=x=>x.reduce((s,j)=>s+j,0);
function colors(n){
 const Q=words(n,qs), groups={};
 for(const w of Q){
  const v=key(w.map(q=>q[0]));
  const tile=w.map(q=>q[0]===1?String(2*q[1]+q[2]):q[1]===0?'C':'L').join('');
  (groups[v]??={})[tile]??=[];
  groups[v][tile].push(w.map(key).join(','));
 }
 const c={};
 for(const v of Object.keys(groups)){
 const T=Object.values(groups[v]).sort((a,b)=>b.length-a.length||a[0].localeCompare(b[0]));
 for(let i=0;i<T.length;i++)for(const q of T[i])c[q]=i;
 }
 const loads=[];for(const i of Object.values(c))loads[i]=(loads[i]??0)+1;
 return {Q,c,loads};
}
let cases=0;
for(let n=1;n<=2;n++){
 const {Q,c,loads}=colors(n);
 assert.deepEqual(loads,n===1?[3,2,1,1]:[9,7,7,6,3,3,3,3,1,1,1,1,1,1,1,1]);
 assert.equal(sum(loads),7**n);
 for(const x of words(n,letters))for(const y of words(n,letters)){
  const q=x.map((t,j)=>getq(t,y[j])), id=q.map(key).join(','), cls=c[id];
  const matches=Q.filter(z=>c[z.map(key).join(',')]===cls&&z.every((zz,j)=>valid(zz,x[j][0],y[j][0])));
  assert.equal(matches.length,1);
  assert.deepEqual(matches[0],q);
  const decoded=q.map((v,j)=>[v[0],v[1],v[2]^e(x[j])^e(y[j])]);
  assert.deepEqual(decoded,x.map((v,j)=>xor(v,y[j])));
  assert.deepEqual(q,y.map((v,j)=>getq(v,x[j])));
  cases++;
 }
}
const B=[[1,0,1,0,2,-1],[2,1,2,1,2,-1],[0,0,0,0,-1,1]];
const R=[[1,0,-1,0,0,0],[0,1,0,-1,0,0],[-1,1,0,0,1,1]];
const J=[[1,-2,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,1,2]];
const products=A=>A.map(row=>B.map(b=>sum(row.map((r,j)=>r*b[j]))));
assert.deepEqual(products(R),[[0,0,0],[0,0,0],[0,0,0]]);
assert.deepEqual(products(J),[[1,0,0],[0,1,0],[0,0,1]]);
const det=A=>A.length===1?A[0][0]:sum(A[0].map((v,j)=>v*(-1)**j*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j)))));
assert.equal(det(R.concat(J)),1);
const f=(a,p)=>sum(a.map(x=>x**p));
const p=.5;
const n1=colors(1).loads,n2=colors(2).loads;
const edge= (1-p)*Math.log(4)+p*Math.log(7);
const asym=p*Math.log(4**(1/p)+(1+2**p)**(1/p));
console.log(JSON.stringify({cases,n1,n2,midpoint:[(1+p)*Math.log(2),asym,Math.log(f(n2,p))/2,Math.log(f(n1,p)),edge]}));
