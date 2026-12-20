// Usage: node this.js original-E44.js original-clean-540.js sharp-boundary.js joint96.js
// Original public JS inputs from d06538cfddd4c3744e62a5e4a090a937ccd5cdc3.
"use strict";
const fs=require("fs"), [EText,DText,Sharp,Joint]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
const ei=EText.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="),
 d0=DText.indexOf("const data=["),d1=DText.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
const E=new Function(EText.slice(0,ei).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors")+
 "\nconst G=degreeOneNaturalCompanionQuartets(),A=graphQuartetOrbitClasses(1,G);return A.allBad.map(a=>[a,complementaryCoordinatePacket(G,a)]);")();
const D=new Function(DText.slice(0,d0)+DText.slice(d0,d1)+
 "\nconst G=degreeOneNaturalCompanionQuartets(),p=g1Head14PhysicalOrbits(G);"+
 "\nreturn [[1,7,2,8],[3,4,9,5]].map(rep=>{const C=p.classes.find(a=>a.rep.join()===rep.join()),r=data.find(a=>a.rep.join()===rep.join()),Q=C.Qs.map(f=>G.atlas(f.A)),W=Q.flatMap(z=>z.W);"+
 "\nreturn {rep,frames:W.map(t=>t.A),local4:W.map(t=>t.E[4]),changes:r.n4,qs0:Q.map(z=>z.R),geometry:W.map(t=>[t.P,t.Q])};});")();


const assert=(x,s)=>{if(!x)throw Error(s)};
const LL=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],K=[1,4,5,8,9,12,13], PS=[0,1,2,4,8];
const v=n=>Array.from({length:n},(_,i)=>i), gp=(F,l)=>F.reduce((s,x,i)=>s^((l>>i)&1?x:0),0);
const O=(m,n=m)=>v(m).map(()=>Array(n).fill(0n)), id=n=>v(n).map(i=>v(n).map(j=>BigInt(i===j))),
 tr=A=>Array.from({length:A[0].length},(_,i)=>A.map(v=>v[i])),
 eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]), EQ=(A,B)=>A.length===B.length&&A.every((u,i)=>eq(u,B[i])),
 vecZero=u=>u.every(x=>x===0n), Z=A=>A.every(vecZero);
function mul(u,Q){const w=Array(Q[0].length).fill(0n);for(let i=0;i<u.length;i++)if(u[i])for(let j=0;j<w.length;j++)if(Q[i][j])w[j]+=u[i]*Q[i][j];return w;}
const MM=(A,B)=>A.map(u=>mul(u,B)), dot=(u,w)=>u.reduce((s,x,i)=>s+x*w[i],0n);
const plus=(A,B)=>A.map((v,i)=>v.map((x,j)=>x+B[i][j])), Exact=A=>A.map(u=>u.map(BigInt));
const CP=A=>id(A.length).map((u,i)=>u.map((x,j)=>x-A[j][i])), negtr=A=>tr(A).map(u=>u.map(x=>-x));
function block(Q){
 const n=Q.reduce((s,B)=>s+B.length,0),A=O(n);let r=0;
 for(const B of Q){for(let i=0;i<B.length;i++)for(let j=0;j<B.length;j++)A[r+i][r+j]=BigInt(B[i][j]);r+=B.length;}
 return A;
}
function Natural(F,h){
 const l=gp(F,h);if(!roots.has(l))return l===15?e:O(4);
 const p=PS.slice(1).map(z=>BigInt(!!(LL.find(j=>gp(F,j)===z)&h))), u=roots.get(l)[0][0],d=dot(p,u);
 assert(d===1n||d===-1n,"natural graph head not transverse");
 return p.map(x=>u.map(y=>x*y*d));
}
const e=id(4),pvec=[Array(4).fill(0n),...e],roots=new Map();
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
 const u=pvec[j].map((x,z)=>x-pvec[i][z]),b=u.findIndex(x=>x);
 roots.set(PS[i]^PS[j],[[u],e.flatMap((w,k)=>k===b?[]:[w.map((x,z)=>x-u[k]*u[b]*e[b][z])])]);
}
function mark(F,l,s){const k=gp(F,l);return (roots.get(k)??(k===15?[e,[]]:[[],e]))[s];}
function embed(F,l,s){
 const n=F.length*4, W=[];
 for(let i=0;i<F.length;i++)for(const g of mark(F[i],l,s))W.push(v(n).map(j=>(j>>2)===i?g[j%4]:0n));
 return W;
}
function auth(t,l,s){
 const n=t.frames.length*4,W=[];
 for(let i=0;i<t.frames.length;i++)for(const g of t.geometry[i][s][l])W.push(v(n).map(j=>(j>>2)===i?BigInt(g[j%4]):0n));
 return W;
}
function span(A,B,Ann){return A.length===B.length&&A.every(v=>Ann.every(w=>dot(v,w)===0n));}
function unit(A,want=null){
 const M=A.map(v=>[...v]);let k=0;
 if(!A.length)return 0;
 for(;k<Math.min(M.length,M[0].length);k++){
  let a=-1,b=-1;
  for(let j=k;j<M[0].length&&b<0;j++)for(let i=k;i<M.length;i++)if(M[i][j]===1n||M[i][j]===-1n){a=i;b=j;break;}
  if(b<0)break;
  [M[a],M[k]]=[M[k],M[a]];
  for(const u of M)[u[b],u[k]]=[u[k],u[b]];
  for(let i=k+1;i<M.length;i++){const c=M[i][k]*M[k][k];if(c)for(let j=k;j<M[i].length;j++)M[i][j]-=c*M[k][j];}
 }
 for(let i=k;i<M.length;i++)for(let j=k;j<M[i].length;j++)assert(!M[i][j],"nonzero unit-pivot residual");
 if(want!==null)assert(k===want,"unexpected actual unit rank: "+[k,want]);
 return k;
}
function meet(F,L,s){
 let A=L.map(l=>gp(F,l));
 if(!s){
   if(A.some(l=>l!==15&&!roots.has(l)))return [];
   A=A.filter(l=>roots.has(l));
   if(!A.length)return e;
   if(A.some(x=>x!==A[0]))return [];
   return roots.get(A[0])[0];
 }
 if(A.includes(15))return [];
 const p=[0,1,2,3,4];
 for(const x of A)if(roots.has(x)){
  const [u,w]=PS.map((z,j)=>[z,j]).flatMap(([z,j])=>PS.slice(j+1).map((w,k)=>[z^w,j,j+k+1])).find(u=>u[0]===x).slice(1);
  const a=p[u],b=p[w];for(const k of v(5))if(p[k]===b)p[k]=a;
 }
 return [...new Set(p)].filter(a=>a!==p[0]).map(a=>PS.slice(1).map((_,i)=>BigInt(p[i+1]===a)));
}
function word(discs,L,s){
 const n=discs.reduce((z,x)=>z+x.d,0),P=[];let off=0;
 for(const t of discs){
  const A=t.d===4?meet(t.f,L,s):(L.every(l=>t[s?"Q":"P"][l].length)?[[1n]]:[]);
  for(const a of A)P.push(v(n).map(j=>j>=off&&j<off+t.d?a[j-off]:0n));
  off+=t.d;
 }
 return P;
}
const embA=F=>F.map(f=>({d:4,f}));


function takeCatalog(t,k="const data=["){const i=t.indexOf(k),b=t.indexOf("[",i),j=t.indexOf("];",b);assert(i>=0&&j>=0,"wrong original frozen gauge catalogue");return JSON.parse(t.slice(b,j+1));}
const rows=takeCatalog(DText).concat(takeCatalog(Sharp,"positive=["),takeCatalog(Joint).map(t=>({...t,joint:true})));
const Gs=new Function("rows",DText.slice(0,d0)+
 "\nconst g=degreeOneNaturalCompanionQuartets(),h=g1Head14PhysicalOrbits(g);"+
 "\nreturn rows.map(r=>{const C=h.classes.find(t=>t.rep.join()===r.rep.join());if(!C||C.nbad)throw Error('nonclean');"+
 "const Q=C.Qs.map(f=>g.atlas(f.A)),W=Q.flatMap(w=>w.W);return {r,c:C.n,frames:W.map(w=>w.A),Q:Q.map(w=>w.R),local4:W.map(w=>w.E[4])};});")(rows);
assert(Gs.length===46&&Gs.reduce((z,t)=>z+t.c,0)===660,"wrong actual approved clean catalogue");
const typeE0=E.find(z=>z[0].join()==="3,5,9,14")[1],
 typeE=E.find(z=>z[0].join()==="5,3,10,13")[1];
const p=[2,4,1,8],act=(F,f)=>f.map(x=>gp(F,x));
const J=typeE0.frames.map(f=>act(p,f)).flatMap(f=>PS.slice(1).map(x=>4*typeE.frames.findIndex(w=>w.join()===f.join())+PS.slice(1).indexOf(gp(p,x)))).concat(v(28).map(i=>i+16));
assert(new Set(J).size===44&&Math.min(...J)===0,"wrong other actual E gauge alignment");
const targets=[typeE0.R.map(Exact),typeE.R.map(M=>J.map(i=>J.map(j=>BigInt(M[i][j]))))].map(Q=>{
 const marks={};let o=0;
 for(const d of typeE0.ambient){for(const l of LL){
  marks[l]??=[[],[]];for(const s of [0,1])for(const w of d[s?"P":"Q"][l])marks[l][s].push(v(44).map(j=>j>=o&&j<o+d.d?BigInt(w[j-o]):0n));
 }o+=d.d;}
 return {Q:Q.map(CP),M:marks,n:44};
});
const QW=[1,5,13], h=[1,2,4], B=[0,1,2,3], adj=(A,b)=>b?A:CP(tr(A)); // I−A only by complementary transpose twice at the actual raw level.
const Compl=A=>A.map((u,i)=>u.map((x,j)=>BigInt(i===j)-x));
const M4=C=>B.map(k=>MM(k&2?C[0]:Compl(C[0]),k&1?C[2]:Compl(C[2])));
const bitsHex=r=>r.reduce((z,x,i)=>x&1n?z|(1n<<BigInt(i)):z,0n);
function bitBasis(R){
 const A=[],U=[];
 for(const a of R){let r=bitsHex(a);while(r){const j=r.toString(2).length-1;if(!A[j]){A[j]=r;U.push(a);break;}r^=A[j];}}
 return U;
}
function merge(A,B,alpha,beta){
 let r=[],i=0,j=0;
 while(i<A.length||j<B.length){
  if(j===B.length||(i<A.length&&A[i][0]<B[j][0])){const[k,v]=A[i++];r.push([k,alpha*v]);}
  else if(i===A.length||B[j][0]<A[i][0]){const[k,v]=B[j++];r.push([k,beta*v]);}
  else {const k=A[i][0],v=alpha*A[i++][1]+beta*B[j++][1];if(v)r.push([k,v]);}
 }
 return r;
}
const gcd=(x,y)=>{if(x<0n)x=-x;if(y<0n)y=-y;while(y)[x,y]=[y,x%y];return x;};
function primitive(A){let d=0n;for(const [_,v]of A){d=gcd(d,v);if(d===1n)break;}if(d&&A[0][1]<0n)d=-d;return d!==0n&&d!==1n?A.map(([i,x])=>[i,x/d]):A;}
function reduce(R,a,ins){
 while(a.length){
  const [k,v]=a[0],b=R[k];if(!b){if(ins)R[k]=primitive(a);return false;}
  const w=b[0][1],g=gcd(v,w);a=primitive(merge(a,b,w/g,-v/g));
 }
 return true;
}
function tensor(F,G,D,off){
 const row=[];
 for(let k=0;k<4;k++)for(const [i,x]of F[k])for(const [j,y]of G[k])row.push([off[k]+i*D[k]+j,x*y]);
 return row;
}
const sparse=U=>U.flatMap((x,k)=>x?[[k,x]]:[]);
function test(S,T,word){
 if(!word.length)return [0,0,0];
 const Qs=M4(S.Q),Qt=M4(T.Q);
 const Y=Qs.map(E=>bitBasis(tr(MM(Compl(S.Q[1]),E)))), X=Qt.map(E=>bitBasis(MM(T.Q[1],E)));
 const ds=X.map(U=>U.length),off=[0];for(let j=0;j<4;j++)off.push(off[j]+Y[j].length*ds[j]);
 const Cs=u=>Y.map(L=>sparse(L.map(f=>dot(u,f)))),Ct=u=>X.map(L=>sparse(L.map(f=>dot(u,f))));
 const ann=Ct(id(44)[33]), R=[];let cr=0;
 for(const l of K){
  const F=S.M[l][0].map(Cs),G=T.M[l][1].map(Ct);
  for(const f of F)for(const g of G){const u=tensor(f,g,ds,off);if(u.length){reduce(R,u,true);cr++;}}
 }
 for(const u of word)assert(reduce(R,tensor(Cs(u),ann,ds,off),false),"literal clean incoming raw33 not forced");
 return [off[4],R.filter(Boolean).length,word.length,cr];
}

const commonE=typeE0.ambient.map(t=>t.d===4?{...t,f:t.A}:t),
  gauges=[typeE0.R.map(Exact),typeE.R.map(M=>J.map(i=>J.map(j=>BigInt(M[i][j]))))];
const eSlots=gauges.flatMap(Q=>[0,1].map(s=>{
 const t={Q:s?Q.map(CP):Q,M:Object.fromEntries(LL.map(l=>[l,s?targets[0].M[l]:[targets[0].M[l][1],targets[0].M[l][0]]]))};
 return {t,s,U:word(commonE,[3,...QW],s)};
}));
const eAudit=eSlots.map(({t,s,U},i)=>{
 if(s)assert(U.every(u=>!mul(u,t.Q[1])[33]),"literal natural E-negative affine base does not vanish at raw33");
 return [i,s,U.length,targets.map(T=>test(t,T,U))];
});
const stats=[];
for(const u of Gs){
 const A=block(u.Q.map(x=>x[0])), B=block(u.Q.map(x=>x[1])), C=block(u.local4), N=O(96);
 for(const [i,j,x]of u.r.n4)N[i][j]+=BigInt(x);
 const AN=MM(A,N),NA=MM(N,A);const Q=u.r.joint?[plus(A,NA.map((w,i)=>w.map((x,j)=>x-AN[i][j]))),B,plus(C,N)]:[A,B,plus(C,N)];
 const source=[];
 for(const s of [0,1]){
  const M=Object.fromEntries(LL.map(l=>[l,[embed(u.frames,l,s),embed(u.frames,l,1-s)]]));
  const A=s?Q.map(CP):Q;
  for(let i=0;i<3;i++){assert(EQ(MM(A[i],A[i]),A[i]),"non-idempotent source integral operator");for(let j=0;j<i;j++)assert(EQ(MM(A[i],A[j]),MM(A[j],A[i])),"incorrect frozen companion conjugation");}
  const rhs=word(u.frames.map(f=>({d:4,f})),[3,...QW],s);
  source.push(targets.map(T=>test({Q:A,M},T,rhs)));
 }
 stats.push([u.r.rep,u.c,source]);
}
const checks=stats.flatMap(t=>t[2]).flat().reduce((s,z)=>s+(z[2]??0),0);
assert(checks===1976,"wrong original signed donor word check count");
console.log(JSON.stringify({classes:stats.length,physical:Gs.reduce((z,t)=>z+t.c,0),checks,eAudit,stats},null,2));
