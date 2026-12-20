const MODES=[[[[8,1],[9,1],[10,1],[11,1]],[[19,-1],[23,-1],[24,1],[26,1],[28,1],[30,1]]],[[[32,1],[33,1],[34,1],[35,1]],[[72,1],[73,1],[74,1],[75,1]]],[[[17,1]],[[80,-1],[82,-1],[83,-1],[84,-1],[86,-1],[87,-1],[88,-1],[90,-1],[92,-1],[94,-1]]],[[[41,1]],[[3,1],[7,1],[8,-1],[10,-1],[12,-1],[14,-1]]],[[[37,1]],[[64,-1],[66,-1],[67,-1],[68,-1],[70,-1],[71,-1],[72,-1],[74,-1],[76,-1],[78,-1]]],[[[0,1],[1,1],[2,1],[4,-1],[5,-1],[6,-1],[9,-1],[11,-1],[13,1],[15,1],[16,1],[17,1],[18,1],[19,1]],[[92,1],[93,1],[94,1],[95,1]]]];

// Usage: node this.js original-E.js original-D.js
// Both original JS files are from main 1dacf6107d82ff78ff0ff94e17121302b24207fd.
"use strict";
const fs=require('fs'), EText=fs.readFileSync(process.argv[2],'utf8'),DText=fs.readFileSync(process.argv[3],'utf8');
const be=EText.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="),
      bd=DText.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
const assert=(x,s)=>{if(!x)throw Error(s)};
assert(be>=0&&bd>=0,'wrong public source');
const E=new Function(EText.slice(0,be).replace(' return {frames:base.frames,masks:scalarDonors',' return {raw:Q,frames:base.frames,masks:scalarDonors')+
 '\nconst G=degreeOneNaturalCompanionQuartets(); return graphQuartetOrbitClasses(1,G).allBad.map(a=>[a,complementaryCoordinatePacket(G,a)]);')();
const D=new Function(DText.slice(0,bd)+
 '\nconst G=degreeOneNaturalCompanionQuartets(), C=g1Head14PhysicalOrbits(G).classes.find(a=>a.rep.join()==="3,5,9,2"),'+
 'd=data.find(a=>a.rep.join()===C.rep.join()), Z=C.Qs.map((F,j)=>G.atlas(F.A,d.gauge?.[j]??{}));'+
 ' return {n:C.n,frames:Z.flatMap(w=>w.W.map(s=>s.A)), natural4:Z.flatMap(w=>w.W.map(s=>s.E[4])),q:Z.map(w=>w.R),n4:d.n4};')();
const V=[1,2,4,8],H=[1,2,4],Ls=Array.from({length:15},(_,j)=>j+1);
const S=[1,3,5,7].map(x=>[x,14]).concat([[14,1],[2,1],[2,1],[4,0],[6,0],[12,0]].flatMap(([s,d])=>[1,3,5,7].map(j=>d?Ls.filter(x=>x!==s&&x!==j):[s,j])));
assert(S.length===28&&E.length===24&&D.n===12&&D.frames.length===24,'raw inventory');
const gp=(f,l)=>f.reduce((z,x,j)=>z^((l & (1<<j))?x:0),0),pers=A=>A.length?A.flatMap((x,j)=>pers(A.filter((_,k)=>j!==k)).map(a=>[x,...a])):[[]];
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), zero=(n,m=n)=>Array.from({length:n},()=>Array(m).fill(0));
const tr=A=>Array.from({length:A[0].length},(_,i)=>A.map(v=>v[i]));
function times(v,B){const out=Array(B[0].length).fill(0);for(let i=0;i<v.length;i++)if(v[i])for(let j=0;j<out.length;j++)out[j]+=v[i]*B[i][j];return out;}
const mm=(A,B)=>A.map(v=>times(v,B)), minus=(A,B)=>A.map((v,i)=>v.map((x,j)=>x-B[i][j])), err=A=>A.reduce((s,v)=>s+v.filter(Boolean).length,0), cp=A=>minus(I(A.length),tr(A));
const applyperm=(f,a)=>a.map(x=>gp(f,x)); const key=A=>A.map(a=>a.join(",")).sort().join(";");
const block=(ls)=>{let o=0;const n=ls.reduce((c,M)=>c+M.length,0),Q=zero(n);for(const A of ls){for(let i=0;i<A.length;i++)for(let j=0;j<A.length;j++)Q[o+i][o+j]=A[i][j];o+=A.length;}return Q;};
const oldD=[block(D.q.map(x=>x[0])),block(D.q.map(x=>x[1])),block(D.natural4)];for(const [i,j,x]of D.n4)oldD[2][i][j]+=x;
const dualD=oldD.map(cp);
const pcoords=(p,A,B,n)=>Array.from({length:n},(_,i)=>{if(i>=4*A.length)return i;
  const g=applyperm(p,A[i>>2]);const j=B.findIndex(a=>a.join()===g.join());assert(j>=0,'wrong graph support');return j*4+V.indexOf(p[i%4]);});
const opt=(B,w)=>w.map(i=>w.map(j=>B[i][j]));
const Nc=zero(44,96);
for(const [f,v]of MODES)for(const [i,x]of f)for(const [j,y]of v)Nc[i][j]+=x*y;
assert(err(Nc)===118&&Nc.every(v=>v.every(x=>Math.abs(x)<=1)),'literal six-arrow map');
const e0=E.find(z=>z[0].join()==="3,5,9,14")[1], dict=new Map(E.map(([_,e])=>[key(e.frames),e]));
const all=pers(V).map(p=>{
 const bE=e0.frames.map(f=>applyperm(p,f)), tD=D.frames.map(f=>applyperm(p,f)), F=dict.get(key(bE));
 const w=pcoords(p,e0.frames,F.frames,44);
 const O=F.raw.map(B=>opt(B,w));
 const dif=[0,2].map(i=>err(minus(mm(O[i],Nc),mm(Nc,dualD[i]))));
 return {p,tD,F,w,dif};
});
const goodE=all.filter(z=>z.dif.every(x=>!x)), seenD=new Set();
const rawD=all.filter(z=>!seenD.has(key(z.tD))&&(seenD.add(key(z.tD)),true));
assert(goodE.length===12&&rawD.length===12&&rawD.filter(z=>z.dif.every(x=>!x)).length===8,'frozen transport counts');
const eUsed=new Set(),dUsed=new Set(), stats=[], pairing=[];
const dots=(v,w)=>v.reduce((z,x,i)=>z+x*w[i],0);
const dotmat=(A,B)=>A.reduce((s,a)=>s+B.reduce((t,b)=>t+(dots(a,b)!==0),0),0);
const pts=[0,1,2,4,8], rootData=new Map(), E4=I(4), VV=[Array(4).fill(0),...E4];
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
 const pos=VV[j].map((x,k)=>x-VV[i][k]);
 const ann=E4.flatMap((e,u)=>u===j-1?[]:[e.map((x,k)=>x+(k===j-1&&u===i-1?1:0))]);
 assert(!dotmat([pos],ann),'construct graph annihilator');rootData.set(pts[i]^pts[j],[[pos],ann]);
}
function rawMarks(frames,scalars){
 const n=4*frames.length+scalars.length, out=[{},{}];
 for(const l of Ls) for(const s of [0,1]){
  const bb=frames.flatMap((f,t)=>{
   const a=gp(f,l), Z=rootData.get(a)??(a===15?[E4,[]]:[[],E4]);
   return Z[s].map(u=>Array.from({length:n},(_,j)=>j>=4*t&&j<4*t+4?u[j-4*t]:0));
  });
  out[s][l]=bb.concat(scalars.flatMap((S,j)=>S.includes(l)!=(s===1)?[I(n)[4*frames.length+j]]:[]));
 }
 return out;
}
function det(A){
 const n=A.length, M=A.map(v=>v.map(BigInt));let d=1n,s=1n;
 for(let k=0;k<n-1;k++){let j=k;while(j<n&&!M[j][k])j++;if(j===n)return 0n;
  if(j!==k){[M[k],M[j]]=[M[j],M[k]];s=-s;}
  const t=M[k][k];for(let i=k+1;i<n;i++){for(let j=k+1;j<n;j++){const v=t*M[i][j]-M[i][k]*M[k][j];assert(v%d===0n,'non-exact Bareiss');M[i][j]=v/d;}M[i][k]=0n;}d=t;
 }
 return n?s*M[n-1][n-1]:1n;
}
function certificate(A, verifyMinor){
 const m=A.length,n=A[0].length, B=A.map(v=>v.map(BigInt)), u=Array.from({length:m},(_,i)=>i),v=Array.from({length:n},(_,i)=>i);let r=0;
 for(;r<Math.min(m,n);r++){
  let h=-1,k=-1;
  for(let j=r;j<n&&k<0;j++)for(let i=r;i<m;i++)if(B[i][j]===1n||B[i][j]===-1n){h=i;k=j;break;}
  if(k<0)break;
  [B[r],B[h]]=[B[h],B[r]];[u[r],u[h]]=[u[h],u[r]];
  for(const z of B)[z[r],z[k]]=[z[k],z[r]];
  [v[r],v[k]]=[v[k],v[r]];
  for(let i=r+1;i<m;i++){const c=B[i][r]*B[r][r];if(c)for(let j=r;j<n;j++)B[i][j]-=c*B[r][j];}
 }
 for(let i=r;i<m;i++)for(let j=r;j<n;j++)assert(B[i][j]===0n,'nonzero full Smith residue');
 if(verifyMinor){const dd=det(u.slice(0,r).map(i=>v.slice(0,r).map(j=>A[i][j])));assert(dd===1n||dd===-1n,'explicit minor not unimodular');return [r,String(dd)];}
 return [r];
}
for(let ix=0;ix<12;ix++){
 const e=goodE[ix],d=rawD[ix],B=e.F;
 for(const f of B.frames){const k=f.join();assert(!eUsed.has(k),'duplicate E chart');eUsed.add(k);}
 for(const f of d.tD){const k=f.join();assert(!dUsed.has(k),'duplicate D chart');dUsed.add(k);}
 // Scalar slot order and all 15 physical masks are the same in every actual published E.
 assert(B.masks.flat().every((a,j)=>[...a].sort((a,b)=>a-b).join()===[...S[j+4]].sort((a,b)=>a-b).join()),'accepted scalar marking drift');
 const Ephys=rawMarks(B.frames,S),Dphys=rawMarks(d.tD,[]),dw=pcoords(d.p,D.frames,d.tD,96);
 const Q=H.map((_,i)=>block([B.raw[i],opt(dualD[i],dw.map((_,j)=>dw.indexOf(j)))]));
 let N=zero(140);
 for(let i=0;i<44;i++)for(let j=0;j<96;j++)N[e.w[i]][44+dw[j]]=Nc[i][j];
 assert(!err(mm(Q[1],N))&&!err(minus(mm(N,Q[1]),N))&&!err(mm(N,N)),'raw own-head strict');
 const M=Q.map(x=>x);M[1]=minus(Q[1],N.map(v=>v.map(x=>-x)));
 const swap=A=>A.map((v,i)=>v.map((x,j)=>+(i===j)-x));  // only used via cp, which transposes
 const pad=(A,left,right)=>A.map(row=>[...Array(left).fill(0),...row,...Array(right).fill(0)]);
 const oldQ=Q[1], raw=Ls.map(l=>[l,pad(Ephys[0][l],0,96).concat(pad(Dphys[1][l],44,0)),pad(Ephys[1][l],0,96).concat(pad(Dphys[0][l],44,0))]);
 const c=[];
 for(let s=0;s<2;s++){
  const S=new Map(raw.map(z=>[z[0],z[1+s]])), T=new Map(raw.map(z=>[z[0],z[2-s]]));
  const A=s?M.map(cp):M;
  let pairs=0;
  for(let i=0;i<3;i++){
   const h=H[i],R=A[i];
   assert(!err(minus(mm(R,R),R)),'idempotence');
   for(let j=0;j<i;j++)assert(!err(minus(mm(R,A[j]),mm(A[j],R))),'frozen companion commutator');
   assert(!err(minus(mm(S.get(h),R),S.get(h)))&&!dotmat(R,T.get(h)),'literal image');
   for(const l of Ls)if(!(l&h)){assert(!dotmat(mm(S.get(l),R),T.get(l)),'literal carried mark');pairs+=S.get(l).length*T.get(l).length;}
  }
  const want=s?60:80;
  for(const [a,i]of [[3,0],[5,0],[7,0],[5,2]]){
   const R=mm(S.get(a),A[i]);assert(R.length===want&&S.get(H[i]).length===want&&certificate(R,false)[0]===want,'full primitive unchanged companion');
  }
  const before=certificate(mm(S.get(3),s?cp(oldQ):oldQ),ix===0), after=certificate(mm(S.get(3),A[1]),ix===0);
  assert(before[0]===(s?47:67)&&after[0]===(s?53:73),'whole primitive second comparison');
  c.push({s,before,after,pairs});
 }
 stats.push(c);pairing.push([e.p,B.frames[0],d.p]);
}
assert(eUsed.size===48&&dUsed.size===288&&[...eUsed].every(x=>!dUsed.has(x)),'signed physical inventory');
console.log(JSON.stringify({pairing, inventory:[12,eUsed.size,dUsed.size,0], first:stats[0],checkedSignedCases:stats.flat().length,carriedPairings:stats.flat().reduce((s,z)=>s+z.pairs,0)},null,2));