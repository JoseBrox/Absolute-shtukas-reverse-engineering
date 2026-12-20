// Usage: node this.js original-E44.js original-clean-540.js seven-invariant.json
// Original public JS inputs from d06538cfddd4c3744e62a5e4a090a937ccd5cdc3.
"use strict";
const fs=require("fs"), [EText,DText,certText]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
const cert=JSON.parse(certText), ei=EText.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="),
 d0=DText.indexOf("const data=["),d1=DText.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
const E=new Function(EText.slice(0,ei).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors")+
 "\nconst G=degreeOneNaturalCompanionQuartets(),A=graphQuartetOrbitClasses(1,G);return A.allBad.map(a=>[a,complementaryCoordinatePacket(G,a)]);")();
const D=new Function(DText.slice(0,d0)+DText.slice(d0,d1)+
 "\nconst G=degreeOneNaturalCompanionQuartets(),p=g1Head14PhysicalOrbits(G);"+
 "\nreturn [[1,7,2,8],[1,6,10,14],[3,15,5,1]].map(rep=>{const C=p.classes.find(a=>a.rep.join()===rep.join()),r=data.find(a=>a.rep.join()===rep.join()),Q=C.Qs.map(f=>G.atlas(f.A)),W=Q.flatMap(z=>z.W);"+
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
const all=[...group.values()].map(q=>({t:e0,op:q.op,e:true,n:q.raw.length,id:q.raw[0]})).concat(D.map((t,i)=>({t,e:false,op:[block(t.qs0.map(z=>z[0])),block(t.qs0.map(z=>z[1])),d4(t)],n:[4,2,1][i],id:t.rep})));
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
const inv=T.map((t,i)=>{
 const VB=cert.C.V[i].map(u=>sb(u,t.p.length)), WB=cert.C.W[i].map(u=>sb(u,t.x.length)),bW=basisData(WB),UA=VB.map(u=>act(u,t.p)),TW=dual(WB,t.x.length);
 ass(rank(VB)===VB.length&&rank(WB)===WB.length&&TW.length+WB.length===t.x.length,"dependent supplied invariant directions");
 for(const z of UA){const w=t.bx.coords(act(z,t.e2));ass(w!==null&&bW.coords(w)!==null,"natural base violates given invariant");}
 return {VB,WB,UA,TW};
});
const summary=[];
let Ntests=0;
for(let i=0;i<T.length;i++)for(let j=0;j<T.length;j++){
 const A=T[i],B=T[j],o=[0];for(let z=0;z<4;z++)o.push(o[z]+A.Y[z].length*B.X[z].length);
 const tensor=(f,g)=>f.reduce((a,w,k)=>{let r=0n; while(w){const v=w&-w;r^=g[k]<<BigInt(o[k]+pivot(v)*B.X[k].length);w^=v;}return a^r;},0n);
 const ROW=[];
 for(const l of geomK){
  const U=A.Ms[l], N=B.Ns[l].map(v=>B.X.map(X=>cov(v,X)));
  for(const u of U)for(const v of N)ins(ROW,tensor(u,v));
 }
 const h=ROW.filter(Boolean).length, nd=o[4], info=cert.matrices[i][j];
 ass(nd===info[0]&&nd-h===info[1],"independent full raw Hom width/rank differs at ordered type pair");
 const checks=inv[i].UA.map(A.f), dest=inv[j].TW.map(w=>B.xy.map(X=>cov(w,X)));
 for(const f of checks)for(const g of dest){
  const a=tensor(f,g);
  ass(!red(ROW,a),"invariant functional not forced by native carries at "+i+","+j);
  Ntests++;
 }
 summary.push([i,j,nd,h,checks.length*dest.length]);
}

const raw=new Set(E.flatMap(t=>t[1].frames.map(x=>x.join())));
ass(E.length===24&&raw.size===96,"bad raw E inventory");
const h24=[];
for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])h24.push([a^p,2,d^q,8]);
const picks=[
 [[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1]],
 [[1,6,10,14],[1,10,6,14]],
 [[3,15,5,1]]
];
const placed=[];
for(const [k,F]of picks.entries())for(const f of F){
 const fs=h24.map(g=>g.map(x=>FR(f,x))), code=fk(fs), p=pf(v0).find(a=>fk(left(a,D[k].frames))===code);
 ass(p,"selected clean packet has no actual template transport");
 for(const a of fs){const s=a.join();ass(!raw.has(s),"original physical graph overlap");raw.add(s);}
 placed.push([k,f,p]);
}
ass(raw.size===264,"wrong clean raw allocation");
const r=T.reduce((acc,t,i)=>[acc[0]+t.p.length*t.w,acc[1]+t.x.length*t.w,acc[2]+inv[i].VB.length*t.w,acc[3]+inv[i].WB.length*t.w],[0,0,0,0]);
ass(r.join()==="1728,1728,812,788","wrong actual signed ranks");
return {total:r,upper:r[0]-r[2]+r[3],signatureCounts:all.map(z=>z.n),summary,Ntests,placed};

})();
console.log(JSON.stringify(result,null,2));
