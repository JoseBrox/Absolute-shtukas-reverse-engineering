"use strict";

// Standalone exact GF(2) replay of the actual marks and its linear repair constraints.
console.log(JSON.stringify((()=>{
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

const bits=Array.from({length:128},(_,i)=>1n<<BigInt(i));
function basis(F){let n=0,V=Array(128).fill(0n);
 for(let v of F)for(let i=127;i>=0;i--)if(v&bits[i]){if(!V[i]){V[i]=v;n++;break;}v^=V[i];}return {n,V};
}
function parity(x){for(let j of [64n,32n,16n,8n,4n,2n,1n])x^=x>>j;return x&1n;}
function ker(F,N){
 const {V}=basis(F),out=[];
 for(let i=0;i<N;i++)if(!V[i]){
   let x=bits[i];for(let j=0;j<N;j++)if(V[j]&&parity(V[j]&x))x|=bits[j];out.push(x);
 }return out;
}
const inds=Array.from({length:64},(_,i)=>i);
const matrix=m=>m.map(x=>x.reduce((v,y,i)=>(y&1)?v|bits[i]:v,0n));
const mv=(m,x)=>{let r=0n;for(let i=0;i<m.length;i++)if(x&bits[i])r^=m[i];return r;};
const mul=(A,B)=>B.map(x=>mv(A,x));
const co=(xs,k,i=0)=>!k?[[]]:xs.slice(i).flatMap((a,m)=>co(xs,k-1,i+m+1).map(z=>[a,...z]));
const W3=co(Y,3), where=new Map(W3.map(([a,b,c],i)=>[1<<a|1<<b|1<<c,i]));
const nullM=n=>Array(n).fill(0n),J8=bits.slice(0,8), tensor=(a,b)=>{let z=0n;for(let i=0;i<8;i++)if(a&bits[i])z^=b<<BigInt(8*i);return z;};
const wedge=(a,b,c)=>{
 let z=0n;for(let i=0;i<8;i++)if(a&bits[i])for(let j=0;j<8;j++)if(j!==i&&b&bits[j])for(let k=0;k<8;k++)if(k!==i&&k!==j&&c&bits[k])z^=bits[where.get(1<<i|1<<j|1<<k)];
 return z;
};
function lift(P,l,kind){
 P=matrix(P); if(kind===8)return P;
 const Q=P.map((a,i)=>a^bits[i]);
 if(kind===64)return inds.map(x=>bits[x]^tensor(Q[x>>3],Q[x&7]));
 return W3.map(tuple=>{
  let r=0n;for(let s=1;s<8;s++){
    if(l<8&&[1,2,4].includes(s))continue;
    r^=wedge(...tuple.map((i,j)=>(s>>j&1)?P[i]:Q[i]));
  }return r;
 });
}
function flags(a,kind){return a.map((u,k)=>lift(pi(u,a.filter((v,j)=>k!==j)),u,kind));}
function cond(P,i,s,pos){
 const C=P.map(p=>p.map((x,j)=>x^bits[j])), n=P[0].length;
 let X=(pos?P[i]:C[i]), k=0;
 for(let j=0;j<4;j++)if(j!==i){X=mul((s>>k&1)?P[j]:C[j],X);k++;}
 return X;
}
function arrow(P,Q){
 let N=nullM(P[0].length);
 for(let s=0;s<8;s++){
  const a=mul(cond(Q,0,s,true),cond(P,0,s,false));
  N=N.map((w,i)=>w^a[i]);
 }return N;
}
function baseMark(l,kind){
 const L=Y.filter(y=>dot(l,y)).map(y=>bits[y]),qv=matrix([q(l&7)])[0];
 const A0=l<8?L:[qv];
 const pseudo=Y.map(y=>l<8?(dot(l,y)?e(y):Z()):y===0?q(l&7):Z());
 return lift(pseudo,l,kind);
}
const allPerm=(xs)=>xs.length?xs.flatMap(x=>allPerm(xs.filter(y=>x!==y)).map(r=>[x,...r])):[[]];
const reps=new Map();for(let x of F){for(let p of allPerm(x)){const k=p.reduce((z,x,i)=>z|(+(x>=8)<<i),0);if(!reps.has(k))reps.set(k,p);}if(reps.size===15)break;}

function pivot(x){return x.toString(2).length-1;}
function basLarge(F,n){const V=Array(n).fill(0n);
 for(let v of F)while(v){const i=pivot(v);if(!V[i]){V[i]=v;break;}v^=V[i];}return V;}
const bitBig=i=>1n<<BigInt(i);
function kerLarge(F,n){
 const V=basLarge(F,n),L=[];
 for(let i=0;i<n;i++)if(!V[i]){
  let x=bitBig(i);for(let j=i+1;j<n;j++)if(V[j]){
    let z=V[j]&x,quo=0;while(z){z&=z-1n;quo^=1;}
    if(quo)x|=bitBig(j);
  }
  L.push(x);
 }return L;
}
function coords(C,x){
 const V=new Map(C.map((w,i)=>[pivot(w),[w,i]]));let y=0n;
 while(x){const j=pivot(x),q=V.get(j);if(!q)throw "not in cell";x^=q[0];y|=bitBig(q[1]);}return y;
}
function extractP(P,Q,H,kind){
 const blocks=[];
 let total=0;
 for(let s=0;s<8;s++){
  const p=cond(P,0,s,false), q=cond(Q,0,s,true), A=basis(p).V.filter(x=>x),B=basis(q).V.filter(x=>x);
  const expanded=Array.from({length:kind},(_,i)=>coords(A,p[i]));
  blocks.push({p,A,B,expanded,ix:total});
  total+=A.length*B.length;
 }
 let eq=[];
 for(const l of H){
  const A=basis(baseMark(l,kind)).V.filter(x=>x),C=ker(A,kind);
  for(const a of A){
    const W=blocks.map(({expanded})=>mv(expanded,a));
    for(const c of C){
      let row=0n;
      for(let j=0;j<8;j++){
       const b=blocks[j],w=W[j];if(w===0n)continue;
       for(let r=0;r<b.B.length;r++)if(parity(c&b.B[r]))row|=w<<BigInt(b.ix+r*b.A.length);
      }
      if(row)eq.push(row);
    }
  }
 }
 return {blocks,total,eq};
}

function maps(P,Q,H,kind){
 const {blocks,total,eq}=extractP(P,Q,H,kind);
 const Sol=kerLarge(eq,total);
 function f(sol,x){
  let z=0n;
  for(const {A,B,expanded,ix} of blocks){
    const t=mv(expanded,x);if(!t)continue;
    for(let i=0;i<B.length;i++)if(parity((sol>>BigInt(ix+i*A.length))&t))z^=B[i];
  }return z;
 }
 return {maps:Sol.map(s=>(x)=>f(s,x)),total,eq:eq.length};
}
function run(a,kind){
 const b=[a[0]^a[1],...a.slice(1)];
 const [P,Q]=a[0]>=8?[flags(a,kind),flags(b,kind)]:[flags(b,kind),flags(a,kind)];
 const H=span(a.slice(1)).filter(x=>x);
 const hi=a[0]>=8?b[0]:a[0],lo=a[0]>=8?a[0]:b[0], F=maps(P,Q,H,kind),G=maps(Q,P,H,kind);
 const B=basis(Q[0]).V.filter(x=>x),PP=B.map(x=>mv(P[0],x));
 const qc=Array.from({length:kind},(_,i)=>PP.reduce((u,x,j)=>x&bits[i]?u|bitBig(j):u,0n));
 const K=kerLarge(qc,B.length).map(x=>mv(B,x)),low=basis(P[0]).V.filter(x=>x), old=low.map(x=>mv(Q[0],x));
 const Kspan=F.maps.flatMap(f=>K.map(f));
 const S=X=>{ // solve PP alpha=X, canonical right inverse on the low X.
   let st=new Map();
   for(let j=0;j<PP.length;j++){
    let q=PP[j],k=bitBig(j);
    while(q){const a=pivot(q);if(!st.has(a)){st.set(a,[q,k]);break;}
     const [w,t]=st.get(a);q^=w;k^=t;
    }
   }
   let k=0n;
   while(X){const i=pivot(X);if(!st.has(i)){X^=bitBig(i);continue;}
     const [a,c]=st.get(i);X^=a;k^=c;
   }
   return mv(B,k);
 };
 const reverse=basis(G.maps.flatMap(g=>low.map(g))).V.filter(x=>x),h=reverse.map(S);
 const shifted=F.maps.flatMap(f=>h.map(f));
 const intralo=maps(P,P,H,kind),intrahi=maps(Q,Q,H,kind), C0=intralo.maps.flatMap(g=>K.map(g)),C1=intrahi.maps.flatMap(g=>low.map(g));
 return {kind,frame:a,low:lo,high:hi,dimNull:K.length,rankA:basis(PP).n,target:B.length,spanK:basis(Kspan).n,
  spanKplusD:basis([...Kspan,...old]).n,
  spanWholeP:basis([...old,...F.maps.flatMap(f=>B.map(f))]).n,
  reverseSpan:reverse.length, both:basis([...old,...Kspan,...shifted]).n,
  intralo:[intralo.total,intralo.eq,intralo.maps.length,basis(C0).n],intrahi:[intrahi.total,intrahi.eq,intrahi.maps.length,basis(C1).n],arbitraryAllHigh:basis([...old,...F.maps.flatMap(f=>B.map(f)),...C1]).n,lowhigh:[F.total,F.eq,F.maps.length],highlow:[G.total,G.eq,G.maps.length]};
}
return [64,56].map(k=>run([1,8,2,12],k));
})(), null, 2));

