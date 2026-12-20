"use strict";
const assert=require("node:assert/strict");
const m=x=>(x%3+3)%3, id=(...a)=>a.join(",");
function choose(n,k){let u=1n;for(let i=1;i<=k;i++)u=u*BigInt(n+1-i)/BigInt(i);return Number(u%3n);}
function normal(a,b,c,d){
 const out=new Map, j=Math.floor(b/2); b%=2; a+=j;
 const i=Math.floor(a/2);a%=2; c+=i;d+=i;
 for(let k=0;k<=j;k++){const v=m((k%2?-1:1)*choose(j,k));if(v)out.set(id(a,b,c+j-k,d+k),v);}
 return out;
}
function basis(n){let out=[];for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<=n-a-b;c++)out.push([a,b,c,n-a-b-c]);return out;}
for(let n=0;n<=40;n++){
 const B=basis(n), T=basis(n+1).map(z=>id(...z));
 assert.equal(B.length,n?4*n:1);assert.equal(new Set(B.map(([a,b,c])=>2*a+3*b+4*c)).size,B.length);
 assert(B.every(([a,b,c,d])=>T.includes(id(a,b,c+1,d))&&T.includes(id(a,b,c,d+1))));
}
function minus(A,B,C=new Map) {for(const [e,v] of A)C.set(e,m((C.get(e)||0)+v)); for(const [e,v] of B)C.set(e,m((C.get(e)||0)-v));return C;}
for(const q of [1,3,9]){
 assert([...minus(normal(2*q,0,0,0),normal(0,0,q,q)).values()].every(x=>x===0));
 const D=minus(normal(0,2*q,0,0),normal(q,0,q,0));for(const [k,v] of normal(q,0,0,q))D.set(k,m((D.get(k)||0)+v));
 assert([...D.values()].every(x=>x===0));
}
function det(A,zero,one,add,mul){if(!A.length)return one;let r=zero;
 for(let j=0;j<A.length;j++)r=add(r,mul(A[0][j],det(A.slice(1).map(a=>a.filter((_,k)=>k!==j)),zero,one,add,mul)),j%2?-1:1);
 return r;
}
function field(poly) {
 const d=poly.length,Q=3**d;
 const dec=x=>Array.from({length:d},(_,i)=>Math.floor(x/3**i)%3);
 const enc=a=>a.reduce((r,x,i)=>r+m(x)*3**i,0);
 const add=(a,b,s=1)=>{const B=dec(b);return enc(dec(a).map((x,i)=>x+s*B[i]));};
 function mul(a,b){const x=dec(a),y=dec(b),z=Array(2*d-1).fill(0);
  for(let i=0;i<d;i++)for(let j=0;j<d;j++)z[i+j]+=x[i]*y[j];
  for(let k=2*d-2;k>=d;k--)for(let i=0;i<d;i++)z[k-d+i]-=m(z[k])*poly[i];
  return enc(z.slice(0,d));
 }
 function pow(a,n){let b=1;while(n){if(n%2)b=mul(a,b);n>>=1;if(n)a=mul(a,a);}return b;}
 const inv=a=>{assert(a);const r=pow(a,Q-2);assert.equal(mul(a,r),1);return r;};
 return {Q,add,mul,pow,inv};
}
const N=10;
function testField(poly){
 const K=field(poly), plus=(a,b,s=1)=>a.map((x,i)=>K.add(x,b[i],s));
 const con=c=>[c,...Array(N-1).fill(0)];
 function times(a,b){const c=con(0);for(let i=0;i<N;i++)if(a[i])for(let j=0;i+j<N;j++)if(b[j])c[i+j]=K.add(c[i+j],K.mul(a[i],b[j]));return c;}
 const ss=(a,n)=>a.reduce((r,x,i)=>{if(n*i<N)r[n*i]=K.pow(x,n);return r;},con(0));
 const T=con(0);T[1]=1;
 const aff=(x,y)=>plus(plus(times(y,y),times(times(x,x),x),-1),x);
 const relU=(r,s)=>plus(plus(times(s,s),r,-1),times(times(r,r),r));
 function solve(a,D,F){let A=con(a),iD=K.inv(D);for(let i=1;i<N;i++)A[i]=K.mul(K.add(0,F(A)[i],-1),iD);assert(F(A).every(x=>x===0));return A;}
 const val=a=>{const r=a.findIndex(x=>x!==0);return r<0?N:r;};
 function pair(r,s){let u=N;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)
   u=Math.min(u,val(plus(times(r[i],s[j]),times(r[j],s[i]),-1)));return u;}
 const hist=new Map();
 function test(P,isInf=false) {
  let a,b,base;
  if(isInf){let r=solve(0,2,x=>relU(x,T));base=[times(r,r),r,T,con(1)];}
  else { [a,b]=P;
   if(b){let x=plus(con(a),T),y=solve(b,K.mul(2,b),z=>aff(x,z));base=[con(1),x,y,times(x,x)];}
   else {let D=1,x=solve(a,D,z=>aff(z,T));base=[con(1),x,T,times(x,x)];}
  }
  const M=[1,3,9].map(q=>base.map(f=>ss(f,q)));
  const p01=pair(M[0],M[1]),p02=pair(M[0],M[2]),p12=pair(M[1],M[2]);
  const s=Math.min(p01,p02,p12),v=Math.min(...[0,1,2,3].map(k=>val(det(M.map(row=>row.filter((_,i)=>i!==k)),con(0),con(1),plus,times)))),key=[p01,p02,p12,s,v].join(",");
  hist.set(key,(hist.get(key)||0)+1);
 }
 for(let a=0;a<K.Q;a++)for(let b=0;b<K.Q;b++)if(K.mul(b,b)===K.add(K.pow(a,3),a,-1))test([a,b]);
 test(null,true);
 return [...hist].sort();
}
function rank3(A){
 let d=0; for(let j=0;j<A[0].length&&d<A.length;j++){
  const k=A.findIndex((r,i)=>i>=d&&r[j]!==0);if(k<0)continue;
  [A[k],A[d]]=[A[d],A[k]];
  const inv=[0,1,2][A[d][j]];
  for(let i=d+1;i<A.length;i++){const c=m(A[i][j]*inv);if(!c)continue;
   for(let z=j;z<A[i].length;z++)A[i][z]=m(A[i][z]-c*A[d][z]);}
  d++;
 }return d;
}

assert.deepEqual(testField([0]),[["1,1,3,1,5",4]]);
assert.deepEqual(testField([1,0]),[["0,1,0,0,1",12],["1,1,3,1,5",4]]);
assert.deepEqual(testField([2,2,0]),[["0,0,0,0,0",24],["1,1,3,1,5",4]]);
function finite(n,qs){
 const bn=basis(n), source=4*bn.length;
 let target=0;
 const index=qs.map(q=>new Map(basis(n+q).map(a=>[id(...a),target++])));
 const M=Array.from({length:target},()=>Array(source).fill(0));
 const idx=[3,0,1,2]; // Z,X,Y,U
 for(let j=0;j<bn.length;j++)for(let i=0;i<4;i++)for(let r=0;r<qs.length;r++){
  const expo=bn[j].slice();expo[idx[i]]+=qs[r];
  for(const [w,c] of normal(...expo))M[index[r].get(w)][4*j+i]=c;
 }
 const rank=rank3(M);
 return [source,target,rank,target-rank];
}
const seq=Array.from({length:10},(_,i)=>i+1).map(n=>finite(n,[1,3,9]));
assert.deepEqual(seq.map(r=>r[3]),[48,44,40,36,33,32,32,32,32,32]);
const all=[[1,3],[1,9],[3,9],[1,3,9]].map(q=>finite(6,q));
assert.deepEqual(all,[[96,64,60,4],[96,88,72,16],[96,96,84,12],[96,124,92,32]]);
console.log("actual elliptic jets 4/16/28, triple grade profile",JSON.stringify(seq.map(a=>a[3])),"common n=6 matrices",JSON.stringify(all));