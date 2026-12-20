"use strict";
// Integral CM degree-five endomorphism on the two-quadric coefficient algebra.
// Replays the polynomial identities over Z[i], both reduction maps, and the mod25 failure.
const assert=require("node:assert/strict");
const g=(a,b=0n)=>[BigInt(a),BigInt(b)];
const addg=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const mulg=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const zero=a=>a[0]===0n&&a[1]===0n;
const key=(a,b,c,d)=>[a,b,c,d].join(",");
const mem=new Map();
function comb(A,B,m=g(1)){
 let C=new Map(A);
 for(const [k,v] of B){const w=addg(C.get(k)||g(0),mulg(m,v));if(zero(w))C.delete(k);else C.set(k,w);}
 return C;
}
function normal(a,b,c,d){
 const k=key(a,b,c,d);if(mem.has(k))return mem.get(k);
 let r;
 if(b>=2)r=comb(normal(a+1,b-2,c+1,d),normal(a+1,b-2,c,d+1),g(-1));
 else if(a>=2)r=normal(a-2,b,c+1,d+1);
 else r=new Map([[k,g(1)]]);
 mem.set(k,r);return r;
}
function mul(A,B){let C=new Map();
 for(const [k,u] of A)for(const [l,v] of B){
   const x=k.split(",").map(Number),y=l.split(",").map(Number),r=normal(...x.map((a,i)=>a+y[i]));
   C=comb(C,r,mulg(u,v));
 }
 return C;
}
function pow(A,n){let B=normal(0,0,0,0);while(n){if(n%2)B=mul(B,A);A=mul(A,A);n>>=1;}return B;}
const Z=normal(0,0,0,1),X=normal(1,0,0,0),Y=normal(0,1,0,0),U=normal(0,0,1,0);
const delta=g(1,-2),Psi=comb(comb(new Map(),U,delta),Z,g(-1)),H=comb(U,Z,g(-1,2));
const K=comb(comb(pow(U,2),mul(U,Z),g(2,-8)),pow(Z,2));
const images=[mul(pow(Psi,4),Z),mul(mul(pow(Psi,2),X),pow(H,2)),comb(new Map(),mul(mul(Psi,Y),mul(H,K)),g(-1)),mul(U,pow(H,4))];
assert.equal(comb(pow(images[1],2),mul(images[3],images[0]),g(-1)).size,0);
assert.equal(comb(pow(images[2],2),mul(images[1],comb(images[3],images[0],g(-1))),g(-1)).size,0);
assert.equal(comb(mul(comb(U,Z,g(-1)),pow(K,2)),comb(mul(U,pow(H,4)),mul(Z,pow(Psi,4)),g(-1)),g(-1)).size,0);
function subst(A,images){
 let C=new Map();for(const [k,v] of A){const w=k.split(",").map(Number),es=[w[3],w[0],w[1],w[2]];
  let B=normal(0,0,0,0);for(let i=0;i<4;i++)B=mul(B,pow(images[i],es[i]));C=comb(C,B,v);
 }return C;
}
const images2=images.map(A=>subst(A,images)),variables=[Z,X,Y,U];
function nonzeros(A,p,i){return [...A].map(([k,c])=>[k, Number(((c[0]+i*c[1])%p+p)%p)]).filter(z=>z[1]!==0);}
const mismatchCounts=[];
for(const [q,rs] of [[5,images],[25,images2]]){
 const errs=rs.map((A,i)=>comb(A,pow(variables[i],q),g(-1)));
 for(const E of errs)assert.equal(nonzeros(E,5n,3n).length,0);
 const m=errs.map(E=>nonzeros(E,25n,18n).length);assert(m.some(x=>x>0));mismatchCounts.push([q,m]);
}
const bad5=comb(pow(Y,10),mul(pow(X,5),comb(pow(U,5),pow(Z,5),g(-1))),g(-1));
assert(nonzeros(bad5,25n,18n).length>0);
console.log({preservesTwoQuadrics:true,preservesAuxiliaryIdentity:true,mod5:"all 8 mono-section checks pass",mismatchCounts,naiveEquationMod25:nonzeros(bad5,25n,18n)});
