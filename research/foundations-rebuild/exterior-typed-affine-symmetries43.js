"use strict";
// EXTERIOR43: common-anchor transitivity, preserved lifted coefficients, and typed obstruction.
const need=(b,s)=>{if(!b)throw Error(s);};
const pop=n=>{let k=0;for(;n;n&=n-1)k++;return k;};
const mask=(a,b)=>a>>BigInt(b)&1n;
function ext(b){
 const n=1<<b, I=Array.from({length:n},(_,i)=>i), gen=v=>1n^I.slice(0,b).reduce((a,j)=>a^((v>>j&1)?1n<<BigInt(1<<j):0n),0n);
 function mul(a,b){let y=0n;for(const i of I)if(mask(a,i))for(const j of I)if(!(i&j)&&mask(b,j))y^=1n<<BigInt(i|j);return y;}
 const deg=(a,k)=>I.reduce((x,j)=>x^((pop(j)===k&&mask(a,j))?1n<<BigInt(j):0n),0n);
 const one=(a)=>I.slice(0,b).reduce((x,j)=>x^((mask(a,1<<j))?1<<j:0),0);
 const code=(F,z)=>F.reduce((s,v,j)=>(z>>j&1)?mul(s,gen(v)):s,1n);
 function frame(F){
  const U=I.map(a=>code(F,a)), idx=new Map(U.map((u,j)=>[u,j]));
  need(idx.size===n&&new Set(U.map(one)).size===n,'not a basis');
  return {F,U,idx};
 }
 function pf(Q,J){
  if(!J.length)return 1n;let c=0n;
  for(let i=1;i<J.length;i++)c^=mask(Q,(1<<J[0])|(1<<J[i]))*pf(Q,J.slice(1).filter((_,j)=>j!==i-1));
  return c;
 }
 function reconstruct(s,q){
  let p=0n;
  for(const a of I)if(!(pop(a)&1)){
   const J=I.slice(0,b).filter(j=>a>>j&1);if(pf(q,J))p^=1n<<BigInt(a);
  }
  return mul(1n^s,p);
 }
 // Unit coordinates in the common regular basis for the standard frame (superset zeta).
 function coords(a){
  return I.map(t=>I.reduce((c,s)=>(s&t)===t?c^Number(mask(a,s)):c,0));
 }
 return {n,I,mul,deg,one,frame,reconstruct,coords};
}
function orderedBases(b){
 const n=1<<b,W=[];
 function f(A,S){if(A.length===b){W.push(A);return;}
  for(let u=1;u<n;u++)if(!S.has(u))f([...A,u],new Set([...S,...[...S].map(x=>x^u)]));}
 f([],new Set([0]));return W;
}
function verify43(b,frames){
 const X=ext(b), I=X.I,Q=frames.map(a=>X.frame(a)), U0=Q[0];
 need(frames[0].every((v,k)=>v===(1<<k)),'need common standard hub');
 const C=U0.U.filter(d=>Q.every(F=>F.idx.has(d)));
 const lin=C.map(X.one), recovered=I.filter(s=>{
  const q=Q.map(A=>X.deg(A.U[A.U.findIndex(z=>X.one(z)===s)],2));
  return q.every(z=>z===q[0]);});
 need(JSON.stringify(lin.slice().sort((a,b)=>a-b))===JSON.stringify(recovered),'quadratic common section mismatch');
 for(const F of Q)for(const d of F.U)need(X.reconstruct(X.deg(d,1),X.deg(d,2))===d,'Pfaffian unit mismatch');
 const ω=Q.map(F=>F.U.map(d=>X.coords(d))),
   w=(i,a,z,h)=>ω[i][z][h^a];
 const cuts=Q.map(F=>F.F.map((_,j)=>C.some(d=>F.idx.get(d)>>j&1)));
 let equations=0;
 for(const [i,F]of Q.entries())for(const c of C)for(const g of I)for(const a of I)for(const z of I)for(const h of I){
  const k=F.idx.get(c), p=U0.idx.get(c);
  need(w(i,a,z,h)===w(i,a^g,z^k,h^g^p),'not an exact integral coefficient symmetry');equations++;
 }
 for(const i of Q.keys())for(const a of I)for(const h of I)need(w(i,a,0,h)===+(a===h),'unit-minor slice changed');
 // Actual shared signed matrix, a projected power on both row and column tags.
 const B=[[1,2],[-1,1]], S=[[0,1],[1,0]];
 let typed=0;
 for(const ii of S)for(const ll of S)for(const t of C){
  const k=U0.idx.get(t), g=I.at(-1), F=ii.map(i=>Q[i]), pref=ii.reduce((a,i,r)=>a*B[ll[r]][i],1);
  for(const a of I)for(const z of I)for(const y of I){
   const A0=pref*w(ii[0],a,z,y)*w(ii[1],z,a,y^g);
   const A1=pref*w(ii[0],a,z^F[0].idx.get(t),y^k)*
                 w(ii[1],z^g,a^F[1].idx.get(t),y^k);
   need(A0===A1,'shared count coefficient changed');typed++;
  }
 }
 return {frames,commonCount:C.length,commonLinear:lin,cutTransitive:cuts,liftIdentities:equations,typedIdentities:typed};
}
function testAll(){
 let count=0, tests=0;
 for(const b of [1,2,3,4]){
   const X=ext(b), sampled=b===4?orderedBases(b).filter((_,i)=>i%167===0):orderedBases(b);
   for(const F of sampled){count++;for(const a of X.frame(F).U){tests++;
     need(X.reconstruct(X.deg(a,1),X.deg(a,2))===a,'divided-power control');}}
 }
 return [count,tests];
}
function width42(){
 const K=[[-1,-1],[-1,1],[1,-1],[1,1]], A=K, H=K.map(([x,y])=>[x,y+2]), D=K.map(([x,y])=>[x+.35,y]), orig=[.35,0];
 function hull(x){
  const P=x.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]), U=[];
  for(const v of P)if(!U.some(w=>w[0]===v[0]&&w[1]===v[1]))U.push(v);
  function side(P){const s=[];for(const a of P){
   while(s.length>1){const p=s[s.length-2],q=s[s.length-1];
    if((q[0]-p[0])*(a[1]-q[1])-(q[1]-p[1])*(a[0]-q[0])>0)break;s.pop();}
   s.push(a);
  }return s.slice(0,-1);}
  return [...side(U),...side(U.slice().reverse())];
 }
 function W(K){const P=hull(K);return P.reduce((s,a,i)=>s+Math.hypot(a[0]-P[(i+1)%P.length][0],a[1]-P[(i+1)%P.length][1])/2,0);}
 let best=0,cases=0;
 function step(done,seen,n){
  if(!seen.length){best=Math.max(best,n);cases++;return;}
  for(const a of seen){
   const old=[orig,...done], next=[...old,a];
   for(const X of [A,H])step([...done,a],seen.filter(b=>b!==a),n+W([...X,...next])-W([...X,...old]));
  }
 }
 step([],D,0);need(best<=3*W(K)/4+1e-10,'coupled tap width control');
 return {cases,width:W(K),best,certifiedBound:3*W(K)/4};
}
function control43(){
 return {frames:[
  verify43(2,[[1,2],[1,2]]),verify43(2,[[1,2],[1,3]]),
  verify43(3,[[1,2,4],[3,5,7]]),verify43(4,[[1,2,4,8],[7,11,13,14]])],
 all:testAll(),adaptedCopyOrder:width42(),projectedSupport:(()=>{const B=[[1,1],[0,1]],seq=[[0,1],[1,0]];const C=seq.map(r=>seq.map(c=>B[r[0]][c[0]]*B[r[1]][c[1]]));need(String(C)==='1,0,0,1','projected support');return C;})()};
}
if(require.main===module)process.stdout.write(JSON.stringify(control43(),null,2)+'\n');
module.exports={control43};
