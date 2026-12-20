// Usage: node this.js original-E44.js original-clean-540.js original-paired-eight-binary-unit-check.js
// Original public JS inputs from d06538cfddd4c3744e62a5e4a090a937ccd5cdc3.
"use strict";
const fs=require("fs"), [EText,DText,witnessText]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
const ei=EText.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="),
 d0=DText.indexOf("const data=["),d1=DText.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
const E=new Function(EText.slice(0,ei).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors")+
 "\nconst G=degreeOneNaturalCompanionQuartets(),A=graphQuartetOrbitClasses(1,G);return A.allBad.map(a=>[a,complementaryCoordinatePacket(G,a)]);")();
const D=new Function(DText.slice(0,d0)+DText.slice(d0,d1)+
 "\nconst G=degreeOneNaturalCompanionQuartets(),p=g1Head14PhysicalOrbits(G);"+
 "\nreturn [[1,7,2,8],[3,4,9,5]].map(rep=>{const C=p.classes.find(a=>a.rep.join()===rep.join()),r=data.find(a=>a.rep.join()===rep.join()),Q=C.Qs.map(f=>G.atlas(f.A)),W=Q.flatMap(z=>z.W);"+
 "\nreturn {rep,frames:W.map(t=>t.A),local4:W.map(t=>t.E[4]),changes:r.n4,qs0:Q.map(z=>z.R),geometry:W.map(t=>[t.P,t.Q])};});")();

function parseData(x, mode){
 const p=mode===1?x.indexOf("positive=["):x.indexOf("const data=[");
 const i=x.indexOf("[",p),j=x.indexOf("];",i);return JSON.parse(x.slice(i,j+1));
}
function cleanFrames(t, u, v){
 const src=t.slice(0,t.indexOf("const data=["));
 const get=new Function("rows",src+
 "\nconst graph=degreeOneNaturalCompanionQuartets(), A=g1Head14PhysicalOrbits(graph);"+
 "\nreturn rows.map(row=>{const C=A.classes.find(a=>a.rep.join()===row.rep.join());if(!C||C.nbad)throw Error('class not clean');"+
 "const FF=C.Qs.map(f=>graph.atlas(f.A)).flatMap(o=>o.W);return {rep:row.rep,n:C.n,frames:FF.map(t=>t.A),local4:FF.map(t=>t.E[4]),changes:row.n4};});");
 return get([t,u,v].flatMap((f,i)=>parseData(f,i)));
}
const vx=[0,1,2,4,8], ec=new Map();for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)ec.set(vx[i]^vx[j],vx[i]^vx[j]);
const bits=l=>{let n=0;for(;l;l&=l-1)n++;return n;};
const FR=(A,l)=>A.reduce((z,x,j)=>z^((l & (1<<j))?x:0),0);
const lab=[1,4,5,8,9,12,13], size=1<<lab.length;
function maskOf(ls){return ls.reduce((s,l)=>{if(!lab.includes(l))throw Error("bad label");return s|(1<<lab.indexOf(l));},0);}
const dims=new Map(),adds=new Map(), ls=x=>Array.from({length:16},(_,i)=>i).filter(i=>(x>>i)&1);
function dim(x){if(!dims.has(x))dims.set(x,Math.log2(bits(x)));return dims.get(x);}
function dsum(x,y){const k=x<=y?x*65536+y:y*65536+x;if(!adds.has(k)){let z=0;for(const a of ls(x))for(const b of ls(y))z|=1<<(a^b);adds.set(k,dim(z));}return adds.get(k);}
function mark(F,l,s){const v=FR(F,l);
 if(ec.has(v))return s?Array.from({length:16},(_,i)=>i).reduce((a,i)=>a|(bits(i&v)%2===0?1<<i:0),0):1|(1<<v);
 return (v===15)!==!!s?65535:1;
}
const scalar=[1,3,5,7].map(x=>[x,14]).concat([[14,1],[2,1],[2,1],[4,0],[6,0],[12,0]].flatMap(([s,d])=>[1,3,5,7].map(j=>d?Array.from({length:15},(_,t)=>t+1).filter(x=>x!==s&&x!==j):[s,j])));
function hs(F,l,s){return scalar[F].includes(l)!==!!s?3:1;}
function chargeRow(frames,isE){
 const d=new Int16Array(size*(size+1)/2);
 for(let m=0;m<frames.length+(isE?scalar.length:0);m++){
  const op=m<frames.length?(l,s)=>mark(frames[m],l,s):(l,s)=>hs(m-frames.length,l,s);
  for(const s of [0,1]){
   const z=lab.map(l=>op(l,s)), W=[65535];for(let j=1;j<size;j++){const v=j&-j;W.push(W[j^v]&z[Math.log2(v)]);}
   const p=W.map(w=>w&op(3,s)),x=W.map(w=>w&op(2,s));
   let i=0;for(let a=0;a<size;a++)for(let b=0;b<=a;b++)d[i++]+=dsum(p[a],p[b])-dsum(x[a],x[b]);
  }
 }
 return [...d];
}
const key=(a,b)=>{if(a<b)[a,b]=[b,a];return a*(a+1)/2+b;};
const chA=key(0+maskOf([4]),maskOf([4])),chC=key(maskOf([4,5,9,12]),maskOf([1,4,9,12,13]));

const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), zero=n=>Array.from({length:n},()=>Array(n).fill(0));
function block(ls){let o=0;const n=ls.reduce((c,M)=>c+M.length,0),A=zero(n);for(const L of ls){for(let i=0;i<L.length;i++)for(let j=0;j<L.length;j++)A[o+i][o+j]=L[i][j];o+=L.length;}return A;}
const comp=Q=>Q.map((u,i)=>u.map((_,j)=>+(i===j)-Q[j][i]));
function d4(t){const A=block(t.local4);for(const [i,j,x]of t.changes)A[i][j]+=x;return A;}
const pivot=v=>v.toString(2).length-1;
function bas0(A){const P=[];for(let v of A){while(v){const k=pivot(v);if(!P[k]){P[k]=v;break;}v^=P[k];}}return P;}
const bas=A=>bas0(A).filter(Boolean);
const rank=A=>bas(A).length;
const encode=v=>v.reduce((a,x,j)=>(x%2)?a|(1n<<BigInt(j)):a,0n);
function act(v,B){let y=0n;while(v){const l=v&-v;y^=B[pivot(l)];v^=l;}return y;}
const sum=(A,B)=>bas(A.concat(B));
const dimcap=(A,B)=>A.length+B.length-rank(A.concat(B));
const ncap=(A,B,n)=>dual(sum(dual(A,n),dual(B,n)),n);
function dual(A,n){
 const R=bas0(A),out=[];
 for(let i=0;i<n;i++)if(!R[i]){let v=1n<<BigInt(i);
 for(let j=i+1;j<n;j++)if(R[j]){let t=v&R[j],z=0;while(t){t&=t-1n;z=1-z;}if(z)v^=1n<<BigInt(j);}
 out.push(v);}
 return out;
}
function heads(q1,q4){
 const n=q1.length,h1=q1.map(encode),h4=q4.map(encode),I=Array.from({length:n},(_,j)=>1n<<BigInt(j));
 const a=h1.map(v=>act(v,h4)),b=h1.map((v,i)=>v^a[i]),c=h4.map((v,i)=>v^a[i]),d=I.map((v,i)=>v^a[i]^b[i]^c[i]);
 if(a.some((v,i)=>v!==act(h4[i],h1)))throw Error('not actual commuting companions');
 return [a,b,c,d];
}
function Wmarks(t,r,Q,s,E){
 const F=t.frames.slice(),out=[];
 for(let j=0;j<F.length+(E?scalar.length:0);j++){
  const op=j<F.length?(l)=>mark(F[j],l,s):(l)=>hs(j-F.length,l,s);
  const local=(r?[r,...Q]:Q).reduce((a,l)=>a&op(l),j<F.length?65535:3);
  const off=j<F.length?4*j:4*F.length+j-F.length;
  for(const a of bas(ls(local).map(BigInt)))out.push(a<<BigInt(off));
 }
 return out;
}
function buildBoth(t,q1,q4,E,w,name){
 return [0,1].map(s=>{
 const n=q1.length, H=heads(s?comp(q1):q1,s?comp(q4):q4);
 const B=Array.from({length:16},(_,m)=>Array.from({length:n},(_,i)=>H.reduce((a,v,j)=>a^((m>>j)&1?v[i]:0n),0n)));
 const masks=Array.from({length:128},(_,z)=>lab.filter((_,j)=>(z>>j)&1));
 const marks=masks.map(K=>Wmarks(t,0,K,s,E));
 const P=masks.map(K=>Wmarks(t,3,K,s,E)), X=masks.map(K=>Wmarks(t,2,K,s,E));
 return {s,n,B,masks,marks,P,X,w,name};
 });
}

const result=(()=>{

const ass=(x,s)=>{if(!x)throw Error(s)};
const v0=[1,2,4,8], pf=a=>a.length?a.flatMap((x,i)=>pf(a.filter((_,j)=>j!==i)).map(v=>[x,...v])):[[]],
 left=(p,frames)=>frames.map(f=>f.map(x=>FR(p,x))), fk=frames=>frames.map(f=>f.join()).sort().join(";");
const geomK=[1,4,5,8,9,12,13], L=[...new Set(geomK.concat([2,3]))];
const e0=E.find(z=>z[0].join()==="3,5,9,14")[1], group=new Map(), Emap=new Map(E.map(z=>[fk(z[1].frames),z]));
for(const p of pf(v0)){
 const fs=left(p,e0.frames), entry=Emap.get(fk(fs));ass(entry,"absent E inventory");
 const [rep,t]=entry, perm=fs.flatMap(f=>v0.map(x=>4*t.frames.findIndex(w=>w.join()===f.join())+v0.indexOf(FR(p,x)))).concat(Array.from({length:28},(_,i)=>i+16));
 ass(perm.length===44&&new Set(perm).size===44,"not original chart permutation");
 const op=t.R.map(M=>perm.map(i=>perm.map(j=>M[i][j]&1))), k=JSON.stringify(op);
 if(group.has(k))group.get(k).raw.push(rep);else group.set(k,{op,raw:[rep]});
 for(const l of [...L,6,7,10,11,14,15])for(const s of [0,1]){
  const M=Wmarks(t,l,[],s,true), N=Wmarks(e0,l,[],s,true).map(x=>perm.reduce((a,j,i)=>x&(1n<<BigInt(i))?a|(1n<<BigInt(j)):a,0n));
  ass(M.length===N.length&&rank(M.concat(N))===M.length,"incorrect E normalization of literal words");
 }
}
const all=[...group.values()].map(q=>({t:e0,op:q.op,e:true,n:q.raw.length,id:q.raw[0]})).concat(D.map((t,i)=>({t,e:false,op:[block(t.qs0.map(z=>z[0])),block(t.qs0.map(z=>z[1])),d4(t)],n:4,id:t.rep})));
function basisData(bs){
 const R=[],Q=[];
 for(const [j,g]of bs.entries()){let v=g,w=1n<<BigInt(j);while(v){const k=pivot(v);if(!R[k]){R[k]=v;Q[k]=w;break;}v^=R[k];w^=Q[k];}ass(!!v,"dependent actual ordered basis");}
 return {coords:u=>{let v=0n;while(u){const k=pivot(u);if(!R[k])return null;u^=R[k];v^=Q[k];}return v;},R};
}
const image=(U,Q)=>bas(U.map(v=>act(v,Q)));
function fullM(t,s,l,e){
 const p=e?t.ambient.map(v=>[v.d,v[s?"Q":"P"][l]]):t.geometry.map(v=>[4,v[s][l]]);
 let a=0, buf=[];
 for(const [d,C]of p){for(const v of C)buf.push(encode(v)<<BigInt(a));a+=d;}
 return buf;
}
const T=all.flatMap(z=>[0,1].map(s=>{
 const t=z.t,n=z.op[0].length,Q=(s?z.op.map(comp):z.op).map(M=>M.map(encode)),OP=s?z.op.map(comp):z.op;
 const H=heads(OP[0],OP[2]), e2=Q[1],Y0=e2.map((v,i)=>v^(1n<<BigInt(i))),
  Y=H.map(B=>image(Y0,B)), X=H.map(B=>image(e2,B)), p=fullM(t,s,3,z.e),x=fullM(t,s,2,z.e);
 const bx=basisData(x);ass(X.reduce((a,v)=>a+v.length,0)===x.length&&X.every(U=>U.every(g=>bx.coords(g)!==null)),"not exact second-head image");
 for(const v of Y0)for(const y of [0,2])ass(!act(v,e2)&&act(act(v,Q[y]),e2)===0n,"wrong natural invariant kernel");
 ass(Q.every(M=>M.every(v=>act(v,M)===v)),"wrong actual projection");
 for(const y of [0,2])ass(e2.every((v,k)=>act(v,Q[y])===act(Q[y][k],e2)),"literal e2 does not commute");
 for(const l of geomK){
  const U=fullM(t,s,l,z.e), W=fullM(t,1-s,l,z.e);
  ass(U.every(u=>W.every(w=>!dot(act(u,e2),w))),"literal natural second retraction does not carry");
 }
 for(const l of L)for(const k of [0,1]){
  const b=fullM(t,k,l,z.e), W=Wmarks(t,l,[],k,z.e);
  ass(b.length===W.length&&rank(b.concat(W))===W.length,"wrong public mark basis");
 }
 const Yfun=Y.map(b=>basisData(b).coords), xy=X.map(U=>U.map(u=>bx.coords(u)));
 const f=v=>H.map((B,j)=>{const a=Yfun[j](act(act(v,Y0),B));ass(a!==null,"own-strict source projection escaped");return a;});
 const Ms=Object.fromEntries(geomK.map(l=>[l,fullM(t,s,l,z.e).map(f)]));
 const Ns=Object.fromEntries(geomK.map(l=>[l,fullM(t,1-s,l,z.e)]));
 return {n,w:z.n,p,x,bx,OP,Q,H,e2,Y,X,f,Ms,Ns,xy,id:z.id,s};
}));
function dot(a,b){let r=0;for(let u=a&b;u;u&=u-1n)r^=1;return r;}
function cov(a,U){return U.reduce((y,v,i)=>dot(a,v)?y|(1n<<BigInt(i)):y,0n);}
function sb(x,k){return x.reduce((a,i)=>{ass(i>=0&&i<k,"support outside literal basis");return a|(1n<<BigInt(i));},0n);}
function ins(R,v){while(v){const k=pivot(v);if(!R[k]){R[k]=v;return true;}v^=R[k];}return false;}
function red(R,v){while(v){const k=pivot(v);if(!R[k])return v;v^=R[k];}return 0n;}

const stop=witnessText.lastIndexOf("const fs=require('fs');const files=");
ass(stop>=0,"wrong original witness generator");
const mark1="if(insert(col,w))hom.push(w.toString(16));",
      mark2="return {dims,nd,nr,nsol,hom,p:P.length,x:tgt,base};";
ass(witnessText.includes(mark1)&&witnessText.includes(mark2),"witness basis layout changed");
const generator=witnessText.slice(0,stop).replace("col=Array(N).fill(0n),hom=[];","col=Array(N).fill(0n),hom=[],lifts=[];")
 .replace(mark1,"if(insert(col,w)){hom.push(w.toString(16));lifts.push(x);}")
 .replace(mark2,"return {dims,nd,nr,nsol,hom,p:P.length,x:tgt,base,lifts,nv};");
const supplied=new Function("Esource","Dsource",generator+
 "\nconst R0=normalizeAll(Esource,Dsource), Z=readAdditionalClean(Dsource,[[1,7,2,8],[3,4,9,5]]);"+
 "const R=R0.Eclasses.flatMap(g=>[0,1].map(s=>getRaw({...R0.E,R:g.R},s))).concat(Z.flatMap(d=>[0,1].map(s=>getRaw(d,s))));"+
 "return {R,C:R.map(a=>R.map(b=>compactMode(a,b)))};")(EText,DText);
ass(T.length===8&&all.map(z=>z.n).join()==="16,8,4,4","wrong selected fixed operator signatures");
const literal=all.flatMap(z=>[0,1].map(s=>Object.fromEntries(Array.from({length:15},(_,j)=>j+1).map(l=>[l,fullM(z.t,s,l,z.e)]))));
const literalBasis=literal.map(R=>Object.fromEntries(geomK.map(l=>[l,basisData(R[l])])));
for(let i=0;i<8;i++){
 const a=T[i],b=supplied.R[i];
 ass(a.n===b.n&&a.Q.every((v,k)=>v.every((y,j)=>y===encode(b.Q[k][j]))),"frozen advertised binary companion drift");
 for(const l of [...geomK,2,3]){
  const X=literal[i][l],Y=b.M[l].map(encode);
  ass(X.length===Y.length&&X.every((x,j)=>x===Y[j]),"literal authoritative witness ordering drift");
 }
}
const h24=[];
for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])h24.push([a^p,2,d^q,8]);
const picks=[
 [[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1]],
 [[3,4,9,5],[3,4,9,6],[3,4,9,12],[3,8,5,9]]
];
const seen=new Set(E.flatMap(z=>z[1].frames.map(a=>a.join()))), phys=[];
ass(E.length===24&&seen.size===96,"bad E raw graph capacity");
for(const [i,V]of picks.entries())for(const f of V){
 const d=D[i],G=h24.map(g=>g.map(x=>FR(f,x))),p=pf(v0).find(a=>fk(left(a,d.frames))===fk(G));
 ass(p,"selected clean physical packet does not admit original marked transport");
 for(const w of G){const k=w.join();ass(!seen.has(k),"duplicate actual graph raw frame");seen.add(k);}
 const perm=left(p,d.frames).flatMap(w=>v0.map(x=>4*G.findIndex(f=>f.join()===w.join())+v0.indexOf(FR(p,x))));
 ass(new Set(perm).size===96&&Math.min(...perm)===0,"transport not a coordinate permutation");
 for(let l=1;l<16;l++)for(const s of [0,1]){
  const M=Wmarks({frames:G},l,[],s,false), X=Wmarks(d,l,[],s,false).map(x=>perm.reduce((a,j,i)=>x&(1n<<BigInt(i))?a|(1n<<BigInt(j)):a,0n));
  ass(M.length===X.length&&rank(M.concat(X))===M.length,"transport changed actual clean physical mark");
 }
 phys.push([i,f,p]);
}
ass(seen.size===288,"wrong E/A/J raw inventory");
const P=[];
let size=0,outSize=0,ambient=0;
for(const [a,R]of T.entries())for(let j=0;j<R.w;j++){
 P.push({a,in:size,out:outSize});size+=R.p.length;outSize+=R.x.length;ambient+=R.n;
}
ass(P.length===64&&size===1824&&outSize===1824&&ambient===3648,"wrong physical comparison");
const rows=Array(size).fill(0n);
const prepared=supplied.C.map(a=>a.map(b=>({
 vars:b.nv.map(([F,V])=>[F.map(encode),V.map(encode)]),
 lifts:b.lifts, compact:b.hom.map(x=>BigInt("0x"+x))
})));
let seed=3744618773, nonzero=0, selected=0, carries=0, coordChecks=0, strict=0;
const ones=n=>(1n<<BigInt(n))-1n;
function rawN(theta,tran,n){
 const out=Array(n).fill(0n);
 for(const [F,V]of tran){
  const k=BigInt(V.length), m=ones(k);
  for(let u of F){
   let w=act(theta&m,V);theta>>=k;
   if(w)while(u){const v=u&-u;out[pivot(v)]^=w;u^=v;}
  }
 }
 ass(theta===0n,"raw witness parameter truncated");
 return out;
}
for(const [ii,I]of P.entries())for(const [jj,J]of P.entries()){
 const S=T[I.a],Tj=T[J.a], m=prepared[I.a][J.a];
 ass(m.lifts.length===m.compact.length,"missing exact raw lift of witness coordinate");
 let theta=0n, C=0n;
 for(const [k,v]of m.lifts.entries()){
  seed=(Math.imul(seed,1664525)+1013904223)>>>0;
  if((seed>>>25)&1){theta^=v;C^=m.compact[k];selected++;}
 }
 const A=rawN(theta,m.vars,S.n);
 if(A.some(Boolean)){
  nonzero++;
  for(let i=0;i<S.n;i++){
   ass(!act(S.e2[i],A)&&act(A[i],Tj.e2)===A[i],"wrong raw fixed-image/strict kill");
   for(const h of [0,2])ass(act(S.Q[h][i],A)===act(A[i],Tj.Q[h]),"actual frozen companion commutator failed");
   strict++;
  }
  for(const l of geomK)for(const v of literal[I.a][l]){
   ass(literalBasis[J.a][l].coords(act(v,A))!==null,"actual K2 carry failed");
   carries++;
  }
 }
 for(const [k,u]of S.p.entries()){
  const b=Tj.bx.coords(act(u,A));
  ass(b!==null&&b===(C&ones(Tj.x.length)),"raw lift changed literal projected matrix");
  const c=ii===jj?Tj.bx.coords(act(u,S.e2)):0n;
  ass(c!==null,"natural base left actual X2");
  rows[I.in+k]^=(b^c)<<BigInt(J.out);
  C>>=BigInt(Tj.x.length);coordChecks++;
 }
 ass(C===0n,"compacted block dimension mismatch");
}
// Deliberately use highest pivots, independent of generator's lowest-pivot elimination.
const BF=bas0(rows), rk=BF.filter(Boolean).length;
ass(rk===size&&BF.every(x=>!!x),"actual composite is not a full binary unit");
return {rank:rk,comparison:[size,outSize],ambient,signedSlots:P.length,chartsPerSign:[96,192],phys,
  activeStrictBlocks:nonzero,carryGeneratorChecks:carries,landingAndCommutatorRows:strict,
 rawRestrictionChecks:coordChecks,selectedBasisModes:selected,seed0:3744618773,seedEnd:seed};
})();
console.log(JSON.stringify(result,null,2));
