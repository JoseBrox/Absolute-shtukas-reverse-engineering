"use strict";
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

const ab=Array.from({length:8},(_,i)=>1<<i), bt=Array.from({length:256},()=>0);for(let n=1;n<256;n++)bt[n]=bt[n>>1]+(n&1);
const vec=r=>r.reduce((z,x,i)=>(x&1)?z|ab[i]:z,0);
const bmat=M=>M.map(vec), vi=(M,x)=>M.reduce((t,y,i)=>x&ab[i]?t^y:t,0);
const mm=(A,B)=>B.map(x=>vi(A,x)), xx=(A,B)=>A.map((v,i)=>v^B[i]), O=ab.map(()=>0);
const bq=(x,y)=>bt[x&y]&1, rank=F=>{const V=Array(8).fill(0);
 for(let v of F)while(v){const i=31-Math.clz32(v);if(!V[i]){V[i]=v;break;}v^=V[i];}return V.filter(x=>x);};
const ort=V=>Array.from({length:256},(_,i)=>i).filter(x=>V.every(v=>!bq(x,v)));
const mark=l=>l>=8?[vec(q(l&7))]:Y.filter(y=>dot(l,y)).map(i=>ab[i]);
const Ps=new Map([...reps].map(([m,a])=>[m,a.map((l,i)=>bmat(pi(l,a.filter((e,j)=>i!==j))))]));
for(const [m,a] of reps){
 const P=a.map((l,i)=>pi(l,a.filter((e,j)=>i!==j)));
 for(let i=0;i<4;i++){
  if(!eq(prod(P[i],P[i]),P[i]))throw "literal projector is not idempotent";
  const K=span(a.filter((_,j)=>i!==j));
  if(K.some(l=>l&&!ok(P[i],l)))throw "literal projector does not preserve K mark";
  for(let j=0;j<i;j++)if(!eq(prod(P[i],P[j]),prod(P[j],P[i])))throw "literal projectors do not commute";
 }
}
const cells=new Map([...Ps].map(([m,P])=>[m,Array.from({length:16},(_,x)=>{
 let q=[...ab];for(let i=0;i<4;i++)q=mm((x>>i&1)?P[i]:xx(ab,P[i]),q);return q;
})]));
const bs=(m,t)=>m.toString(2).split('1').length-1;
const S=new Map([...phi].map(([key,v])=>{const [m,i]=key.split(',').map(Number);return [m+','+(1<<i),bmat(v)];}));
function M(S,m,D,i){
 if(!(D>>i&1))return O;
 let v=S.get(m+','+D)??O;
 for(let e=(D-1)&D;e>0;e=(e-1)&D){
   const t=S.get(m+','+e);
   if(t)v=xx(v,mm(M(S,m^e,D^e,i),t));
 }return v;
}
function variables(m,D){
 const V=[];
 for(let x=0;x<16;x++)if(!(x&D)){
  const C=cells.get(m)[x],B=rank(cells.get(m^D)[x|D]);
  const U=rank(C).reverse();
  for(let u of U)for(let b of B){
   const V8=C.map(v=>{
    let q=v,k=0;for(let x of U)if(q&(1<<(31-Math.clz32(x)))){if(x===u)k=1;q^=x;}
    if(q)throw "not in cell";return k?b:0;
   });
   V.push(V8);
  }
 }return V;
}
function rowForm(A,B,op){return [A,B,op];}
const variablesAll=[],pairs=[];
for(let m=1;m<=15;m++)for(let D=(m-1)&m;D;D=(D-1)&m)if(bs(D)>=2){
 const vs=variables(m,D);for(let x of vs)variablesAll.push({m,D,x});
 pairs.push([m,D]);
}
const constraints=[];
for(const [m,D] of pairs){
 const a=reps.get(m),b=reps.get(m^D);
 for(let i=0;i<4;i++)if(D>>i&1)for(let l=1;l<16;l++)if(!(l>>i&1)){
  const x=a.reduce((q,z,j)=>q^((l>>j&1)?z:0),0),y=b.reduce((q,z,j)=>q^((l>>j&1)?z:0),0), E=mark(x),F=rank(ort(mark(y)));
  for(let v of E)for(let w of F)constraints.push({m,D,i,l,v,w});
 }
}
function evalr(r,S){return bq(r.w,vi(M(S,r.m,r.D,r.i),r.v));}
const b0=constraints.map(r=>evalr(r,S)),equations=b0.map(x=>BigInt(x)<<BigInt(variablesAll.length));
for(let i=0;i<variablesAll.length;i++){
 const {m,D,x}=variablesAll[i],key=m+','+D;S.set(key,x);
 for(let j=0;j<constraints.length;j++)if(evalr(constraints[j],S)!==b0[j])equations[j]|=1n<<BigInt(i);
 S.delete(key);
}
const W=variablesAll.length, high=1n<<BigInt(W);
const GA=new Map();let bad=-1;
for(let i=0;i<equations.length;i++){
 let v=equations[i];while(v&((1n<<BigInt(W))-1n)){
  const k=(v&((1n<<BigInt(W))-1n)).toString(2).length-1;
  if(GA.has(k))v^=GA.get(k);else{GA.set(k,v);v=0n;break;}
 }if(v===high){bad=i;break;}
}

if(bad>=0||GA.size!==W)throw "not a unique solution";
let sol=0n;
for(let i=0;i<W;i++){
 let v=GA.get(i),u=v&sol,c=0;while(u){u&=u-1n;c^=1;}
 if(c!==+((v&high)!==0n))sol|=1n<<BigInt(i);
}
for(let i=0;i<W;i++)if(sol>>BigInt(i)&1n){
 const {m,D,x}=variablesAll[i],key=m+','+D;S.set(key,xx(S.get(key)??O,x));
}
if(constraints.some(r=>evalr(r,S)))throw "closed higher-mask failure";
let degreeOneChecks=0;
for(const [m,a] of reps)for(let i=0;i<4;i++)if(S.has(m+','+(1<<i))){
 const b=reps.get(m^(1<<i));
 for(let l=1;l<16;l++)if(!(l>>i&1)){
   const F=a.reduce((q,z,j)=>q^((l>>j&1)?z:0),0),G=b.reduce((q,z,j)=>q^((l>>j&1)?z:0),0), E=mark(F),K=rank(ort(mark(G)));
   for(let v of E)for(let w of K){if(bq(w,vi(S.get(m+','+(1<<i)),v)))throw "closed first-mask failure";degreeOneChecks++;}
 }
}
const bigRank=A=>{const P=new Map();for(let x of A)while(x){const i=x.toString(2).length-1;if(!P.has(i)){P.set(i,x);break;}x^=P.get(i);}return P.size;};
const ev=(sigma,x)=>BigInt(x)<<BigInt((sigma-1)*8);
function projected(i,s,x){
 let r=ev(s,vi(Ps.get(s)[i],x));
 for(let D=(s-1)&s;D>0;D=(D-1)&s)if(D>>i&1)r^=ev(s^D,vi(M(S,s,D,i),x));
 return r;
}
const checks=[];
for(let i=0;i<4;i++)for(let L=1;L<16;L++)if(!(L>>i&1)){
 const X=[],P=[];
 for(const [s,a] of reps){
  const u=a[i],l=a.reduce((q,x,k)=>L>>k&1?q^x:q,u);
  X.push(...Ps.get(s)[i].map(x=>ev(s,x)));
  P.push(...mark(l).map(x=>projected(i,s,x)));
 }
 const x=bigRank(X),p=bigRank(P);
 if(x!==36||p!==36)throw "all-partner leakage fails";
 checks.push([i,L,p]);
}
const y=sol.toString(16);
return {vars:W,eq:equations.length,rank:GA.size,solutionHex:y,degreeOneChecks,checks};
})();
console.log(JSON.stringify(result));

