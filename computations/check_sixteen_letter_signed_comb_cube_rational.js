"use strict";
const candidates = (()=>{
const P=Array.from({length:15},(_,i)=>i+1), Y=Array.from({length:8},(_,i)=>i);
const pop=x=>x.toString(2).split('1').length-1, dot=(x,y)=>pop(x&y)&1;
const e=k=>Y.map(j=>+(j===k));const q=x=>Y.map((_,y)=>y===0?1:-dot(x,y));
const choose=(xs,k,i=0)=>!k?[[]]:xs.slice(i).flatMap((a,m)=>choose(xs,k-1,i+m+1).map(z=>[a,...z]));
const span=a=>[...new Set(a.reduce((S,x)=>S.concat(S.map(b=>b^x)),[0]))];
const F=choose(P,4).filter(a=>span(a).length===16);
const apply=(M,v)=>Y.map(i=>M.reduce((z,x,j)=>z+v[j]*x[i],0));
const prod=(A,B)=>B.map(x=>apply(A,x));
const J=Y.map(e), Z=()=>Y.map(_=>0), eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), trans=x=>Y.map(y=>y===0?q(x):e(y).map(v=>dot(x,y)?-v:v));
function pi(i,L){
 const H=span(L), D=H.filter(l=>l<8), t=D.length===8?0:Y.find(y=>y&&D.every(a=>!dot(y,a)));
 if(i>=8){
  const u=trans(i&7),p=Y.map(y=>!y||y===t?e(0):Z());
  return prod(prod(u,p),u);
 }
 const ext=H.find(x=>x>=8),u=trans(ext&7),
  p=Y.map(y=>!y?Z():dot(y,i)?e(y):e(y^t).map(x=>-x));
 return prod(prod(u,p),u);
}
function ok(M,l){
 if(l<8)return Y.filter(y=>dot(l,y)).every(y=>M[y].every((x,j)=>!x||dot(l,j)));
 const a=q(l&7),u=apply(M,a);return eq(u,a.map(x=>x*u[0]));
}
const zs=J.map(_=>Z()),add=(A,B)=>A.map((v,i)=>v.map((x,j)=>x+B[i][j])),neg=A=>A.map(v=>v.map(x=>-x)), comp=A=>add(J,neg(A));
function re(p,i,bits, pos){let m=pos?p[i]:comp(p[i]), k=0;
 for(let j=0;j<4;j++)if(j!==i){m=prod(m,(bits>>k&1)?p[j]:comp(p[j]));k++;}
 return m;
}
function preserves(M,l){
 if(l<8)return Y.filter(y=>dot(l,y)).every(y=>M[y].every((x,j)=>!x||dot(l,j)));
 const a=q(l&7),u=apply(M,a);return eq(u,a.map(x=>x*u[0]));
}
function make(a,i,j){
 const b=a.map((x,k)=>k===i?x^a[j]:x);
 const M=a.map((u,k)=>pi(u,a.filter((v,j)=>k!==j))),N=b.map((u,k)=>pi(u,b.filter((v,j)=>k!==j)));
 let X=zs;for(let s=0;s<8;s++)X=add(X,prod(re(N,i,s,true),re(M,i,s,false)));
 return {X,M,N,b};
}

const allPerm=(xs)=>xs.length?xs.flatMap(x=>allPerm(xs.filter(y=>x!==y)).map(r=>[x,...r])):[[]];
const reps=new Map();for(let x of F){for(let p of allPerm(x)){const k=p.reduce((z,x,i)=>z|(+(x>=8)<<i),0);if(!reps.has(k))reps.set(k,p);}if(reps.size===15)break;}
function transport(A,B){
 const map=(v)=>{for(let m=0;m<16;m++)if(A.reduce((z,x,i)=>z^((m>>i&1)?x:0),0)===v)return B.reduce((z,x,i)=>z^((m>>i&1)?x:0),0);throw "not in frame";};
 const k=map(8)&7, g=Y.map(map), Yinv=Y.map(i=>g.indexOf(i));
 return Y.map(y=>{
  if(y===0)return q(k);
  const w=Y.find(j=>Y.every(x=>dot(y,Yinv[x])===dot(j,x)));
  return e(w).map(v=>dot(w,k)?-v:v);
 });
}
const phi=new Map();
for(const [m,a] of reps)if(m.toString(2).split('1').length>2)for(let i=0;i<4;i++)if(m>>i&1){
 const j=[0,1,2,3].find(j=>j!==i&&(m>>j&1));
 const {X,b}=make(a,i,j);
 const targ=reps.get(m^(1<<i));
 const M=prod(transport(b,targ),X);
 phi.set(m+','+i,M);
}

const O=J.map(_=>Z()), det=A=>A.length?A[0].reduce((z,x,i)=>x?z+((i%2)?-1:1)*x*det(A.slice(1).map(a=>a.filter((_,k)=>k!==i))):z,0):1;
const dotZ=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0),ab=Array.from({length:8},(_,i)=>1<<i);
const vec=r=>r.reduce((z,x,i)=>(x&1)?z|ab[i]:z,0);
function rk(F){const V=Array(8).fill(0);
 for(let v of F.map(vec))while(v){const i=31-Math.clz32(v);if(!V[i]){V[i]=v;break;}v^=V[i];}return V.filter(x=>x).length;}
function plus(A,B){return A.map((a,i)=>a.map((x,j)=>x+B[i][j]));}
function minus(A){return A.map(a=>a.map(x=>-x));}
const mark=l=>l>=8?[q(l&7)]:Y.filter(y=>dot(l,y)).map(i=>e(i));
const ort=l=>l>=8?Y.slice(1).map(y=>e(y).map((w,j)=>j===0?dot(y,l&7):w)):Y.filter(y=>!dot(l,y)).map(i=>e(i));
const Ps=new Map([...reps].map(([m,a])=>[m,a.map((l,i)=>pi(l,a.filter((e,j)=>i!==j)))]));
const cells=new Map([...Ps].map(([m,P])=>{
 const Cs=Array.from({length:16},(_,x)=>{
   let q=J;for(let i=0;i<4;i++)q=prod((x>>i&1)?P[i]:comp(P[i]),q);
   const r=q.reduce((s,a,i)=>s+a[i],0);
   return choose(q,r).find(F=>rk(F)===r);
 });
 const Big=Cs.flat(),M=Y.map(i=>Big.map(a=>a[i])),d=det(M);
 if(Math.abs(d)!==1)throw "not a primitive full base";
 const inv=Y.map(j=>Y.map(i=>(((i+j)%2)?-1:1)*det(M.filter((_,k)=>k!==i).map(a=>a.filter((_,k)=>k!==j)))/d));
 let off=0;const duals=Cs.map(T=>{const out=inv.slice(off,off+T.length);off+=T.length;return out;});
 return [m,{Cs,duals}];
}));
const bs=(m,t)=>m.toString(2).split('1').length-1;
const S=new Map([...phi].map(([key,v])=>{const [m,i]=key.split(',').map(Number);return [m+','+(1<<i),minus(v)];}));
let cubeCache=new Map();
function M(S,m,D,i){
 if(!(D>>i&1))return O;
 const cacheKey=m+','+D+','+i;if(cubeCache.has(cacheKey))return cubeCache.get(cacheKey);
 let v=minus(S.get(m+','+D)??O);
 for(let e=(D-1)&D;e>0;e=(e-1)&D){
   const t=S.get(m+','+e);
   if(t)v=plus(v,minus(prod(M(S,m^e,D^e,i),t)));
 }cubeCache.set(cacheKey,v);return v;
}
function variables(m,D){
 const V=[];
 for(let x=0;x<16;x++)if(!(x&D)){
  const C=cells.get(m).duals[x],B=cells.get(m^D).Cs[x|D];
  for(let u of C)for(let b of B)V.push(Y.map(i=>b.map(x=>x*u[i])));
 }return V;
}

const abs=x=>x<0n?-x:x;
function gcd(a,b){while(b){[a,b]=[b,a%b]}return abs(a);}
function nullBasis(rows,W){
 const GA=new Map();
 for(let i=0;i<rows.length;i++){
  let v=rows[i];
  for(let k=W-1;k>=0;k--)if(v[k]){
   if(GA.has(k)){
     const h=GA.get(k),q=h[k],r=v[k];v=v.map((t,j)=>t*q-h[j]*r);
   }else{const g=v.reduce((z,x)=>gcd(z,x),0n);GA.set(k,v.map(x=>x/g));break;}
  }
 }
 const out=[];
 for(let f=0;f<W;f++)if(!GA.has(f)){
  const v=Array(W).fill(0n);v[f]=1n;
  for(let i=0;i<W;i++)if(GA.has(i)){
   const a=GA.get(i),b=-v.reduce((z,x,j)=>j<i?z+x*a[j]:z,0n);
   if(b%a[i])throw 'fractional basis';
   v[i]=b/a[i];
  }out.push(v.map(Number));
 }
 return out;
}
function transposeTest(i,L,m,n,N){
 const p=reps.get(m).reduce((q,x,j)=>q^((L>>j&1)?x:0),reps.get(m)[i]);
 const o=reps.get(n).reduce((q,x,j)=>q^((L>>j&1)?x:0),reps.get(n)[i]);
 const D0=Ps.get(m)[i],D1=Ps.get(n)[i];
 const cx=reps.get(m)[i],cy=reps.get(n)[i],inA=mark(p),inB=mark(o),
   K0=cx>=8?[0]:Y.filter(y=>dot(cx,y)),K1=cy>=8?[0]:Y.filter(y=>dot(cy,y));
 const mat=[...inA.map(x=>K0.map(k=>apply(D0,x)[k]).concat(K1.map(k=>0))),
            ...inB.map(x=>K0.map(k=>apply(N,x)[k]).concat(K1.map(k=>apply(D1,x)[k]))) ];
 return det(mat);
}
const out=[];
for(const [key,base] of S){
 const [m,D]=key.split(',').map(Number),i=31-Math.clz32(D),t=m^D,a=reps.get(m),b=reps.get(t);
 const var0=variables(m,D),rows=[];
 for(let l=1;l<16;l++)if(!(l>>i&1)){
  const x=a.reduce((q,z,j)=>q^((l>>j&1)?z:0),0),y=b.reduce((q,z,j)=>q^((l>>j&1)?z:0),0), E=mark(x),F=ort(y);
  for(let v of E)for(let w of F)rows.push(var0.map(N=>BigInt(dotZ(w,apply(N,v)))));
 }
 const basis=nullBasis(rows,var0.length).map(x=>x.reduce((z,c,j)=>c?plus(z,var0[j].map(r=>r.map(y=>y*c))):z,O));
 out.push({m,D,dim:basis.length,vars:var0.length,basis});
}
return out;
})();
const result = (()=>{
const P=Array.from({length:15},(_,i)=>i+1), Y=Array.from({length:8},(_,i)=>i);
const pop=x=>x.toString(2).split('1').length-1, dot=(x,y)=>pop(x&y)&1;
const e=k=>Y.map(j=>+(j===k));const q=x=>Y.map((_,y)=>y===0?1:-dot(x,y));
const choose=(xs,k,i=0)=>!k?[[]]:xs.slice(i).flatMap((a,m)=>choose(xs,k-1,i+m+1).map(z=>[a,...z]));
const span=a=>[...new Set(a.reduce((S,x)=>S.concat(S.map(b=>b^x)),[0]))];
const F=choose(P,4).filter(a=>span(a).length===16);
const apply=(M,v)=>Y.map(i=>M.reduce((z,x,j)=>z+v[j]*x[i],0));
const prod=(A,B)=>B.map(x=>apply(A,x));
const J=Y.map(e), Z=()=>Y.map(_=>0), eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), trans=x=>Y.map(y=>y===0?q(x):e(y).map(v=>dot(x,y)?-v:v));
function pi(i,L){
 const H=span(L), D=H.filter(l=>l<8), t=D.length===8?0:Y.find(y=>y&&D.every(a=>!dot(y,a)));
 if(i>=8){
  const u=trans(i&7),p=Y.map(y=>!y||y===t?e(0):Z());
  return prod(prod(u,p),u);
 }
 const ext=H.find(x=>x>=8),u=trans(ext&7),
  p=Y.map(y=>!y?Z():dot(y,i)?e(y):e(y^t).map(x=>-x));
 return prod(prod(u,p),u);
}
function ok(M,l){
 if(l<8)return Y.filter(y=>dot(l,y)).every(y=>M[y].every((x,j)=>!x||dot(l,j)));
 const a=q(l&7),u=apply(M,a);return eq(u,a.map(x=>x*u[0]));
}
const zs=J.map(_=>Z()),add=(A,B)=>A.map((v,i)=>v.map((x,j)=>x+B[i][j])),neg=A=>A.map(v=>v.map(x=>-x)), comp=A=>add(J,neg(A));
function re(p,i,bits, pos){let m=pos?p[i]:comp(p[i]), k=0;
 for(let j=0;j<4;j++)if(j!==i){m=prod(m,(bits>>k&1)?p[j]:comp(p[j]));k++;}
 return m;
}
function preserves(M,l){
 if(l<8)return Y.filter(y=>dot(l,y)).every(y=>M[y].every((x,j)=>!x||dot(l,j)));
 const a=q(l&7),u=apply(M,a);return eq(u,a.map(x=>x*u[0]));
}
function make(a,i,j){
 const b=a.map((x,k)=>k===i?x^a[j]:x);
 const M=a.map((u,k)=>pi(u,a.filter((v,j)=>k!==j))),N=b.map((u,k)=>pi(u,b.filter((v,j)=>k!==j)));
 let X=zs;for(let s=0;s<8;s++)X=add(X,prod(re(N,i,s,true),re(M,i,s,false)));
 return {X,M,N,b};
}

const allPerm=(xs)=>xs.length?xs.flatMap(x=>allPerm(xs.filter(y=>x!==y)).map(r=>[x,...r])):[[]];
const reps=new Map();for(let x of F){for(let p of allPerm(x)){const k=p.reduce((z,x,i)=>z|(+(x>=8)<<i),0);if(!reps.has(k))reps.set(k,p);}if(reps.size===15)break;}
function transport(A,B){
 const map=(v)=>{for(let m=0;m<16;m++)if(A.reduce((z,x,i)=>z^((m>>i&1)?x:0),0)===v)return B.reduce((z,x,i)=>z^((m>>i&1)?x:0),0);throw "not in frame";};
 const k=map(8)&7, g=Y.map(map), Yinv=Y.map(i=>g.indexOf(i));
 return Y.map(y=>{
  if(y===0)return q(k);
  const w=Y.find(j=>Y.every(x=>dot(y,Yinv[x])===dot(j,x)));
  return e(w).map(v=>dot(w,k)?-v:v);
 });
}
const phi=new Map();
for(const [m,a] of reps)if(m.toString(2).split('1').length>2)for(let i=0;i<4;i++)if(m>>i&1){
 const j=[0,1,2,3].find(j=>j!==i&&(m>>j&1));
 const {X,b}=make(a,i,j);
 const targ=reps.get(m^(1<<i));
 const M=prod(transport(b,targ),X);
 phi.set(m+','+i,M);
}

const O=J.map(_=>Z()), det=A=>A.length?A[0].reduce((z,x,i)=>x?z+((i%2)?-1:1)*x*det(A.slice(1).map(a=>a.filter((_,k)=>k!==i))):z,0):1;
const dotZ=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0),ab=Array.from({length:8},(_,i)=>1<<i);
const vec=r=>r.reduce((z,x,i)=>(x&1)?z|ab[i]:z,0);
function rk(F){const V=Array(8).fill(0);
 for(let v of F.map(vec))while(v){const i=31-Math.clz32(v);if(!V[i]){V[i]=v;break;}v^=V[i];}return V.filter(x=>x).length;}
function plus(A,B){return A.map((a,i)=>a.map((x,j)=>x+B[i][j]));}
function minus(A){return A.map(a=>a.map(x=>-x));}
const mark=l=>l>=8?[q(l&7)]:Y.filter(y=>dot(l,y)).map(i=>e(i));
const ort=l=>l>=8?Y.slice(1).map(y=>e(y).map((w,j)=>j===0?dot(y,l&7):w)):Y.filter(y=>!dot(l,y)).map(i=>e(i));
const Ps=new Map([...reps].map(([m,a])=>[m,a.map((l,i)=>pi(l,a.filter((e,j)=>i!==j)))]));
const cells=new Map([...Ps].map(([m,P])=>{
 const Cs=Array.from({length:16},(_,x)=>{
   let q=J;for(let i=0;i<4;i++)q=prod((x>>i&1)?P[i]:comp(P[i]),q);
   const r=q.reduce((s,a,i)=>s+a[i],0);
   return choose(q,r).find(F=>rk(F)===r);
 });
 const Big=Cs.flat(),M=Y.map(i=>Big.map(a=>a[i])),d=det(M);
 if(Math.abs(d)!==1)throw "not a primitive full base";
 const inv=Y.map(j=>Y.map(i=>(((i+j)%2)?-1:1)*det(M.filter((_,k)=>k!==i).map(a=>a.filter((_,k)=>k!==j)))/d));
 let off=0;const duals=Cs.map(T=>{const out=inv.slice(off,off+T.length);off+=T.length;return out;});
 return [m,{Cs,duals}];
}));
const bs=(m,t)=>m.toString(2).split('1').length-1;
const S=new Map([...phi].map(([key,v])=>{const [m,i]=key.split(',').map(Number);return [m+','+(1<<i),minus(v)];}));
let cubeCache=new Map();
function M(S,m,D,i){
 if(!(D>>i&1))return O;
 const cacheKey=m+','+D+','+i;if(cubeCache.has(cacheKey))return cubeCache.get(cacheKey);
 let v=minus(S.get(m+','+D)??O);
 for(let e=(D-1)&D;e>0;e=(e-1)&D){
   const t=S.get(m+','+e);
   if(t)v=plus(v,minus(prod(M(S,m^e,D^e,i),t)));
 }cubeCache.set(cacheKey,v);return v;
}
function variables(m,D){
 const V=[];
 for(let x=0;x<16;x++)if(!(x&D)){
  const C=cells.get(m).duals[x],B=cells.get(m^D).Cs[x|D];
  for(let u of C)for(let b of B)V.push(Y.map(i=>b.map(x=>x*u[i])));
 }return V;
}

const abs=x=>x<0n?-x:x;
function gcd(a,b){while(b){[a,b]=[b,a%b]}return abs(a);}
function red(rows,W){
 const GA=new Map(),rest=[];
 for(let i=0;i<rows.length;i++){
  let v=rows[i];
  for(let k=W-1;k>=0;k--)if(v[k]){
   if(GA.has(k)){
     const h=GA.get(k),q=h[k],r=v[k];v=v.map((t,j)=>t*q-h[j]*r);
   }else{const g=v.reduce((z,x)=>gcd(z,x),0n);GA.set(k,v.map(x=>x/g));v=null;break;}
  }
  if(v&&v.some(x=>x))rest.push(v);
 }
 return {GA,rest};
}
const by=new Map(candidates.map(a=>[a.m+','+a.D,a]));
function basis(k){return by.get(k).basis;}
const out=[];
for(let D of [5,6]){
 const m=7, dirs=[0,1,2,3].filter(i=>D>>i&1), [i,j]=dirs, xs=variables(m,D),W=xs.length;
 const edges=[[m,1<<i],[m,1<<j],[m^(1<<i),1<<j],[m^(1<<j),1<<i]].map(([x,y])=>x+','+y);
 const [A,B,C,E]=edges.map(basis);
 const paths0=B.map(z=>prod(E[0],z)),paths1=A.map(z=>prod(C[0],z));
 const a=reps.get(m),b=reps.get(m^D),r0=[],meta=[];
 for(let k of dirs)for(let l=1;l<16;l++)if(!(l>>k&1)){
  const x=a.reduce((q,z,j)=>q^((l>>j&1)?z:0),0),y=b.reduce((q,z,j)=>q^((l>>j&1)?z:0),0);
  for(let [vi,v] of mark(x).entries())for(let [wi,w] of ort(y).entries()){
   meta.push([k,l,vi,wi]);const r=xs.map(M=>BigInt(dotZ(w,apply(M,v))));
   r0.push(r.concat(paths0.map(M=>k===i?BigInt(dotZ(w,apply(M,v))):0n),paths1.map(M=>k===j?BigInt(dotZ(w,apply(M,v))):0n)));
  }
 }
 const rows = r0.map((v,i)=>v.concat(r0.map((_,j)=>BigInt(+(j===i)))));
 const {GA,rest}=red(rows,W), final=red(rest.filter(r=>r.slice(W,W+4).some(Boolean)).map(r=>r.slice(W)),4).GA;
 const piv=[...final.values()];
 const wanted= D===5?[1n,1n,0n,0n]:[-1n,1n,0n,0n];
 const R=piv.find(r=>wanted.every((x,j)=>r[j]===r[1]*x));
 if(!R)throw "row not found";
 const provenance=R.slice(4).map((w,j)=>[w.toString(),meta[j]]).filter(x=>x[0]!=="0");
 const actualRows=provenance.map(([w,[k,l,vi,wi]])=>{
  const label=T=>T.reduce((q,z,j)=>q^((l>>j&1)?z:0),0), x=label(a),y=label(b);
  return {weight:w,i:k,L:l,sourceMark:x,targetMark:y,v:mark(x)[vi],ann:ort(y)[wi]};
 });
 let cert=Array(W+4).fill(0n);
 for(let j=0;j<r0.length;j++)for(let u=0;u<W+4;u++)cert[u]+=R[4+j]*r0[j][u];
 if(cert.slice(0,W).some(Boolean)||wanted.some((c,j)=>R[1]*c!==cert[W+j])||R[1]!==1n)throw "row certificate failed";
 out.push({D,W,edges,frames:[a,b],edgeDims:edges.map(k=>by.get(k).dim),weights:piv.map(R=>R.slice(0,4).map(x=>x.toString())),provenance,actualRows});
}
return out;
})();
console.log(JSON.stringify(result, null, 2));

