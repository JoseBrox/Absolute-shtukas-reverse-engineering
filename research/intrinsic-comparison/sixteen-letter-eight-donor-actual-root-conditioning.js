#!/usr/bin/env node
"use strict";
const fs=require("node:fs"), {createHash}=require("node:crypto");
const pins=["e380ea3657c0bc222ce618f17cbbd76a4b5b0ba4","dfbe80c573a644af2c185ce8eb7a427c40172530","5bfdcda3130ace3ce3671444882e0fb5add23fe7","4f8479776deb26dcb086e4b751b2b1c1ad38b71a","e25c02053d367d50ae02205775ebdf8050a992aa"];
const ok=(b,msg)=>{if(!b)throw Error(msg);};
function quarter(C,S,E,D,W){
 let s=C.replace(/^#![^\n]*\n/,"").replace('const fs=require("node:fs");','').split('if(typeof require')[0];
 const anchor='return {trail, checks, live, peak:String(peak), quarters:labels.quarters.length, seedIndices:data.J.length};';
 ok(s.split(anchor).length===2,"bad replay anchor");
 const hook=String.raw`
 const ro=[],co=[]; let rr=0,cc=0;
 for(const [i,I]of nodes.entries()){ro[i]=rr;co[i]=cc;rr+=I.r;cc+=I.h;}
 if(rr!==456||cc!==456||peak!==11n||checks!==664574||live!==166||labels.quarters.length!==4)throw Error("wrong max11 quarter");
 const F=Array.from({length:rr},()=>Array(cc).fill(0n));
 for(const {i,j,M}of H.values()){
  const I=nodes[i],J=nodes[j];
  const B=M.map((r,p)=>r.map((v,q)=>v+(i===j?Gr[I.a][1][p][q]:0n)));
  const Z=bmm(big(T[I.a].M[3]),B).map(coordinates[J.a]);
  for(let p=0;p<I.r;p++)for(let q=0;q<J.h;q++)F[ro[i]+p][co[j]+q]=Z[p][q];
 }
 return {F,P:nodes.map(o=>T[o.a].M[3]),X:nodes.map(o=>T[o.a].M[2]),shape:nodes.map(o=>[o.a,T[o.a].n,o.r,o.h]),trail,checks,live,peak:String(peak)};
 `;
 return Function("S","E","D","W",s.replace(anchor,hook)+"\nreturn check(S,E,D,JSON.parse(W));")(S,E,D,W);
}

function completePositiveScales(F,F1,I,S,T,g1,mid,largeTail){
 const eq=([a,b],[c,d])=>a*d===b*c;
 ok(largeTail.certifiedInterval.join()==='9/20,Infinity'&&largeTail.ratioUpper==='99/100','missing verified upper ray');
 const n=F.length,H=g1.HS, anchors=[[40,47600],[50,38293],[70,27704],[90,21834],[120,16718],[160,12909],[220,9841],[300,7726],[375,6619],[450,5920]];
 const a45=mid.anchorCertificate.find(s=>eq(s.scale,[9n,20n]));ok(a45&&eq(a45.upper,[296n,5n]),'a=.45 anchor missing');
 const cert=anchors.slice(0,-1).map(([p,U])=>forwardCertificate(F1,S,T,BigInt(U),0n,[BigInt(p),1000n])).concat([a45]);
 const pick=(G,k)=>G.filter(z=>z.eps===k),ix=G=>G.flatMap(z=>z.ix), opRows=(M,d)=>M.map(u=>u.flatMap((v,j)=>v?[[j,Number(v)/d]]:[]));
 const tr=M=>M[0].map((_,j)=>M.map(u=>u[j]));
 function sample(M,U,V,p,d,it=180){
  const rows=opRows(M,d), cols=opRows(tr(M),d), a=p/1000;
  const prep=G=>G.map(z=>({...z,B:z.H.map(r=>r.map(v=>Number(v)*a**z.eps/5)),Bi:z.adj.map(r=>r.map(v=>Number(v)*a**(-z.eps)*5/Number(z.d)))}));
  const cg=(v,G,i)=>{const w=Array(n).fill(0);for(const z of G)for(const [j,t] of z.ix.entries())
      for(const [k,s] of z.ix.entries())w[s]+=v[t]*z[i?"Bi":"B"][j][k];return w;};
  const sv=(v,M)=>{const w=Array(n).fill(0);for(let j=0;j<n;j++)if(v[j])for(const [k,c] of M[j])w[k]+=v[j]*c;return w;};
  const A=prep(U),B=prep(V),isU=new Set(ix(U));let z=Array.from({length:n},(_,i)=>isU.has(i)?(i*31+17)%103-51:0);
  for(let i=0;i<it;i++){z=cg(sv(cg(sv(z,rows),B,false),cols),A,true);const d=Math.max(...z.map(Math.abs));z=z.map(v=>v/d);}
  return z.map(v=>BigInt(Math.round(v*20000)));
 }
 const apply=(v,M)=>M[0].map((_,j)=>sum(v.map((u,k)=>u*M[k][j])));
 const gram=(v,G)=>{const a=Array(n).fill(0n);for(const z of G)for(const [i,t]of z.ix.entries())a[t]=sum(z.ix.map((s,j)=>v[s]*z.H[j][i]));return a;};
 function form(v,G){const a=[0n,0n,0n];for(const z of G){const q=z.ix.map(i=>v[i]);const k=sum(q.map((w,j)=>w*dot(z.H[j],q)));ok(k>=0n,'negative Gram block');a[z.eps+1]+=k;}return a;}
 function times(a,b){const r=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return r;}
 const lcm=(a,b)=>a*b/gcd(a,b), LC=A=>A.reduce((d,[v,b])=>{ok(v>=0n&&b>0n,'wrong positive polynomial');return lcm(d,b);},1n);
 const choose=(n,k)=>{if(k<0||k>n)return 0n;let p=1n;for(let i=1;i<=k;i++)p=p*BigInt(n+1-i)/BigInt(i);return p;};
 function certify(A,B,L,U,d,n){
  const sub=512n,D=d*sub, ev=(A,x)=>sum(A.map((v,k)=>v*x**BigInt(k)*D**BigInt(n-k)));
  let worst=[1n,0n];
  for(let j=0n;j<sub;j++){const l=L*sub+j*(U-L),h=l+U-L,lo=ev(A,l),hi=ev(B,h);ok(lo>hi,'closed mixed endpoint failed');if(hi*worst[0]>lo*worst[1])worst=[lo,hi];}
  const dc=Array(n+1).fill(0n),C=Array.from({length:n+1},(_,i)=>choose(n,i)).reduce(lcm,1n);
  for(let j=0;j<=n;j++)for(let m=j;m<=n;m++)
    dc[j]+=((A[m]??0n)-(B[m]??0n))*choose(m,j)*L**BigInt(m-j)*(U-L)**BigInt(j)*d**BigInt(n-m);
  ok(dc.every((_,i)=>sum(dc.slice(0,i+1).map((v,j)=>v*choose(i,j)*(C/choose(n,j))))>0n),'independent Bernstein failed');
  return Q(worst[1],worst[0]);
 }
 const pp=pick(S,1),pm=pick(S,-1),xm=pick(T,-1),uSet=new Set(ix(pp)),vSet=new Set(ix(xm));
 const C=F.map((row,i)=>row.map((v,j)=>uSet.has(i)&&vSet.has(j)?v:0n));
 const x=sample(C,pp,xm,1000,1,220),xC=apply(x,C),loF=Q(dot(xC,gram(xC,xm)),dot(x,gram(x,pp)));
 ok(loF[0]*10000n>loF[1]*1855n**2n,'small-scale forward lower failed');
 function dualAdjoint(r){
  const g=gram(I[r],pm),d=dot(I[r],g),u=I.map(row=>dot(row,g)),M=Array.from({length:3},()=>[0n,1n]);
  ok(d>0n,'zero dual test direction');
  for(const z of T){const v=z.ix.map(i=>u[i]),q=sum(v.map((x,j)=>x*dot(z.adj[j],v)));M[1-z.eps]=add(M[1-z.eps],Q(q,z.d*d));}
  return M;
 }
 const tiny=[376,360].map(seed=>{
  const M=dualAdjoint(seed),L=LC(H.concat(M));
  return {seed,lowerSq:M,worst:certify(M.map(([a,b])=>576n*a*(L/b)),H.map(([a,b])=>625n*a*(L/b)),0n,1n,25n,4)};
 });
 ok(476n*20n*24n*100n<99n*25n*371n*25n,'small-scale product failed');
 const L=LC(H),H0=H.map(([v,b])=>v*(L/b)),bridge=[];
 for(let i=1;i<anchors.length;i++){
  const l=anchors[i-1][0],h=anchors[i][0],a=Math.floor((l+h)/2),u=anchors[i][1];
  const z=sample(F,S,T,a,1),y=sample(I,T,S,a,1e22);
  const nF=form(apply(z,F),T),dF=form(z,S),nI=form(apply(y,I),S),dI=form(y,T);
  const A=[0n,0n,0n,0n,...times(nF,nI).map(v=>1000000n*99n**2n*L*v)],B=times(times(dF,dI),H0).map(v=>(BigInt(h)*BigInt(u))**2n*v);
  bridge.push({l,h,a,worst:certify(A,B,BigInt(l),BigInt(h),1000n,8)});
 }
 return {intervalOpen:['0','Infinity'],ratioUpper:'99/100',smallTail:['0','1/25'],
  anchorCertificate:cert,smallForwardLowerSq:loF,smallAdjoint:tiny,bridge,bridgeMixedSubcells:4608,bridgeBernstein:81};
}


function independentSector(F,F1,I,I1,S,T,g1){
 const pick=(G,k)=>G.filter(z=>z.eps===k),ix=G=>G.flatMap(z=>z.ix),p0=pick(S,0),pp=pick(S,1),x0=pick(T,0),xp=pick(T,1),n=F.length;
 const lt=([a,b],[c,d])=>a*d<b*c,eq=([a,b],[c,d])=>a*d===b*c;
 const tr=M=>M[0].map((_,j)=>M.map(r=>r[j])),mm=(A,B)=>{const C=tr(B);return A.map(r=>C.map(s=>dot(r,s)));};
 const power=(A,k)=>{if(k===1)return A;if(k%2===0){const B=power(A,k/2);return mm(B,B)}return mm(A,power(A,k-1));};
 const trace=A=>sum(A.map((r,j)=>r[j]));
 function scalarPrimal(M,U,V,k){
  ok(U.every(z=>z.eps===0&&z.H.length===1&&z.H[0][0]===5n),'source is not genuine unit scalar');
  const J=ix(V), C=ix(U).map(i=>J.map(j=>M[i][j]));
  const H=J.map(i=>J.map(j=>{const z=V.find(z=>z.ix.includes(i));return z.ix.includes(j)?z.H[z.ix.indexOf(i)][z.ix.indexOf(j)]:0n;}));
  const A=mm(mm(tr(C),C),H);
  return {hs:Q(trace(A),5n),lower:Q(trace(power(A,k)),5n*trace(power(A,k-1)))};
 }
 ok(ix(p0).every(i=>ix(xp).every(j=>F[i][j]===F1[i][j])),'leading forward changed');
 const oldF=scalarPrimal(F,p0,xp,8),oldI=scalarPrimal(I,x0,pp,8),newI=scalarPrimal(I1,x0,pp,2);
 const D=F.map((u,i)=>u.map((v,j)=>F1[i][j]-v));
 let delta=[0n,1n], deltaBlocks=0;
 for(const A of S)for(const B of T){
  const C=A.ix.map(i=>B.ix.map(j=>D[i][j]));if(!C.some(r=>r.some(Boolean)))continue;
  deltaBlocks++;
  const K=C.map(r=>C.map(s=>sum(r.map((x,j)=>x*dot(B.H[j],s)))));
  delta=add(delta,Q(sum(A.adj.map((r,j)=>dot(r,K[j]))),A.d));
 }
 ok(eq(delta,[75n,1n])&&deltaBlocks===25,'wrong repair norm');
 const hi=g1.HS.reduce(add,[0n,1n]),iRem=add(hi,[-newI.hs[0],newI.hs[1]]);
 const Lf=20n,Li=159n*10n**20n,Ui=94n*10n**20n,Ud=9n,Ur=61n*10n**21n;
 ok(lt([Lf*Lf,1n],oldF.lower)&&lt([Li*Li,1n],oldI.lower),'old moment lower cone tests failed');
 ok(lt(newI.hs,[Ui*Ui,1n])&&lt(delta,[Ud*Ud,1n])&&lt(iRem,[Ur*Ur,1n]),'new cone/remainder failed');
 function ray(M,U,V,r){
  const gram=(x,G)=>{const y=Array(n).fill(0n);for(const z of G)for(const [i,t]of z.ix.entries())y[t]=sum(z.ix.map((s,j)=>x[s]*z.H[j][i]));return y;};
  ok(ix(U).includes(r),'bad scalar input');
  let x=Array(n).fill(0n);x[r]=1n;
  for(let k=0;k<8;k++){const a=M[0].map((_,j)=>sum(x.map((v,i)=>v*M[i][j]))),w=gram(a,V);
   const p=M.map(row=>dot(row,w));for(const i of ix(U))x[i]=p[i];
   const q=x.reduce((s,v)=>gcd(s,v<0n?-v:v),0n);ok(q>0n,'zero scalar witness');x=x.map(v=>v/q);
  }
  const a=M[0].map((_,j)=>sum(x.map((v,i)=>v*M[i][j])));return Q(dot(a,gram(a,V)),dot(x,gram(x,U)));
 }
 const rF=ray(F,p0,xp,18),rI=ray(I,x0,pp,127);
 ok(lt([Lf*Lf,1n],rF)&&lt([Li*Li,1n],rI),'hostile row lower failed');
 const R=12n, bound=mul(Q(R*Lf+Ud,R*Lf),Q(R*Ui+Ur,R*Li));
 ok(eq(bound,[72127n,76320n])&&lt(bound,[95n,100n]),'sector condition bound failed');
 return {domain:'independent [lambda,1,mu] on P and X',gap:144,ratioUpper:bound,
         oldF,oldI,newIHS:newI.hs,deltaHS:delta,deltaBlocks,inverseRemainderHS:iRem,
         hostileRayleigh:[rF,rI]};
}


function verifySeparatedCones(F,F1,I,I1,S,T,f1,g1){
 const n=F.length,pick=(G,k)=>G.filter(z=>z.eps===k),ix=G=>G.flatMap(z=>z.ix),abs=x=>x<0n?-x:x;
 const lt=([a,b],[c,d])=>a*d<b*c, div=([a,b],[c,d])=>Q(a*d,b*c);
 function gram(v,G){let x=Array(n).fill(0n);for(const z of G)for(const [i,t]of z.ix.entries())x[t]=sum(z.ix.map((k,j)=>v[k]*z.H[j][i]));return x;}
 const norm=(v,G)=>dot(v,gram(v,G));
 function ray(M,U,V,steps,si){
  const ui=ix(U),vi=ix(V),A=ui.map(i=>vi.flatMap(j=>M[i][j]?[[j,M[i][j]]]:[]));
  const order=ui.map(i=>[i,norm(M[i],V)]).sort((a,b)=>a[1]>b[1]?-1:a[1]<b[1]?1:a[0]-b[0]),[seed,v]=order[si];
  ok(v>0n,'wrong nonzero block');
  function apply(v){const w=Array(n).fill(0n);for(const [k,i]of ui.entries())if(v[i])for(const [j,x]of A[k])w[j]+=v[i]*x;return w;}
  const D=U.reduce((d,z)=>d*z.d/gcd(d,z.d),1n), x=Array(n).fill(0n);x[seed]=1n;
  for(let k=0;k<steps;k++){
   const h=gram(apply(x),V),p=Array(n).fill(0n);
   for(const [j,i]of ui.entries())p[i]=sum(A[j].map(([l,x])=>x*h[l]));
   for(const z of U)for(const [j,t] of z.ix.entries())x[t]=sum(z.ix.map((k,i)=>p[k]*z.adj[i][j]))*(D/z.d);
   const c=x.reduce((s,v)=>gcd(s,abs(v)),0n);ok(c!==0n,'zero test iterand');for(let t of ui)x[t]/=c;
  }
  return {seed,lower:Q(norm(apply(x),V),norm(x,U))};
 }
 function hs(M,U,V){
  let h=[0n,1n];
  for(const A of U)for(const B of V){
   const C=A.ix.map(i=>B.ix.map(j=>M[i][j])), k=C.map(r=>C.map(s=>sum(r.map((x,j)=>x*dot(B.H[j],s)))));
   h=add(h,Q(sum(A.adj.map((r,j)=>dot(r,k[j]))),A.d));
  }
  return h;
 }
 const mode=G=>G.reduce((p,z)=>(z.ix.forEach(i=>p[i]=z.eps),p),[]), e=mode(S), f=mode(T),ft=[],it=[];
 for(const i of [-1,0,1])for(const j of [-1,0,1]){
  const U=pick(S,i),V=pick(T,j),Vi=pick(T,i),Ui=pick(S,j),key=i+'/'+j;
  const core=ix(U).flatMap(p=>ix(V).map(q=>[F[p][q],F1[p][q]])),same=core.every(([a,b])=>a===b);
  if(i===-1&&j===1){ok(same&&!core.some(([a])=>a),'wrong forward zero');ft.push({key,zero:true});}
  else{
   ok(core.some(([a])=>a)&&core.some(([a,b])=>b),'wrong forward support');
   const lower=[ray(F,U,V,16,0),ray(F,U,V,32,1)];
   ok(lower.every(q=>lt([289n,1n],q.lower)),'bad forward modal lower');
   let upper=null;
   if(!same){
    const c=({'0/-1':2460n,'0/0':3210n,'1/0':2175n})[key];ok(c,'unexpected changed forward cone');
    const M=F1.map((r,p)=>r.map((v,q)=>e[p]===i&&f[q]===j?v:0n));
    upper=forwardCertificate(M,S,T,c,0n,[1n,1n]);
    const [a,b]=upper.upper,s=[10000n*a*a,102n**2n*b*b];
    ok(lower.every(q=>lt(s,q.lower)),'forward cone ratio failed');
   }
   ft.push({key,same,lower,upper});
  }
  const hi=hs(I1,Vi,Ui),lower=[ray(I,Vi,Ui,10,0),ray(I,Vi,Ui,16,1)],m=i===-1&&j===1?90000n:2n*10n**21n;
  ok(hi[0]>0n&&lower.every(q=>lt([m*m,1n],q.lower)&&lt(div(hi,q.lower),[936n**2n,1000n**2n])),'inverse cone ratio failed');
  it.push({key,hi,lower});
 }
 ok(ft.filter(z=>z.same).length===5&&['-1/-1','-1/0','0/1','1/1'].every(k=>ft.find(z=>z.key===k)?.same),'fallback blocks changed');
 const Hf=f1.HS.reduce(add,[0n,1n]),Hi=g1.HS.reduce(add,[0n,1n]);
 ok(lt(Hf,[151n**2n,1n])&&lt(Hi,[(62n*10n**21n)**2n,1n]),'repaired remainder bounds');
 function productBound(s,L){
  return mul(add([102n,100n],[151n,17n*s]),add([936n,1000n],[62n*10n**21n,L*s]));
 }
 const wide=productBound(10n**20n,90000n), other=productBound(10n**4n,2n*10n**21n);
 ok(lt(wide,[963n,1000n])&&lt(other,[960n,1000n]),'finite separated bounds failed');
 return {forward:ft,inverse:it,powerRayRatioUpper:'0.95472',allOrders:{gap:'1e40',bound:wide},
  exceptionalInverseLeaderExcluded:{gap:'1e8',bound:other}};
}


function certifyTiedStars(F,F1,I,I1,S,T,hostile=false){
 const pick=(G,k)=>G.filter(z=>z.eps===k), ix=G=>G.flatMap(z=>z.ix),abs=x=>x<0n?-x:x;
 const lcm=(a,b)=>a*b/gcd(a,b),tr=M=>M[0].map((_,j)=>M.map(r=>r[j]));
 const scale=(M,c)=>M.map(r=>r.map(x=>x*c)),sq=(x)=>x*x;
 function gram(G,inv){
  const J=ix(G),D=inv?G.reduce((d,z)=>lcm(d,z.d),1n):1n,K=new Map(J.map((i,j)=>[i,j]));
  const H=Array.from({length:J.length},()=>Array(J.length).fill(0n));
  for(const z of G)for(const [i,t]of z.ix.entries())for(const [j,s]of z.ix.entries())
    H[K.get(t)][K.get(s)]=inv?z.adj[i][j]*(D/z.d):z.H[i][j];
  return {H,D,J};
 }
 const years=[{kind:'F',M:F,M1:F1,U:S,V:T,c:[17n,16n],nor:[31,28,1,25,32,21,19,22,24].map(BigInt)},
              {kind:'I',M:I,M1:I1,U:T,V:S,c:[39n,40n],nor:[7n*10n**21n,4n*10n**22n,10n**5n,4n*10n**22n,5n*10n**22n,16n*10n**21n,5n*10n**21n,7n*10n**21n,2n*10n**21n]}];
 const out=[];
 function numericChol(A,n){
  const L=Array.from({length:n},(_,i)=>new Float64Array(i+1));
  for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
   let v=A[i][j];for(let k=0;k<j;k++)v-=L[i][k]*L[j][k];
   if(i===j){if(!(v>0&&Number.isFinite(v)))return null;L[i][i]=Math.sqrt(v);}
   else L[i][j]=v/L[j][j];
  }return L;
 }
 function solve(L,v){
  const n=v.length,y=new Float64Array(n),x=new Float64Array(n);
  for(let i=0;i<n;i++){let z=v[i];for(let j=0;j<i;j++)z-=L[i][j]*y[j];y[i]=z/L[i][i];}
  for(let i=n-1;i>=0;i--){let z=y[i];for(let j=i+1;j<n;j++)z-=L[j][i]*x[j];x[i]=z/L[i][i];}return x;
 }
 function pd(A){
  const n=A.length,D=A.reduce((d,r,i)=>r[i]>d?r[i]:d,0n);
  if(D<=0n)return null;
  const L=numericChol(A.map(r=>r.map(x=>Number(x)/Number(D))),n);if(!L)return null;
  const W=Array.from({length:n},(_,i)=>new Float64Array(i+1));
  for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let v=+(i===j);for(let k=j;k<i;k++)v-=L[i][k]*W[k][j];W[i][j]=v/L[i][i];}
  const Z=2n**(hostile?24n:30n), Z2=Z*Z, Z4=Z2*Z2, round=r=>Array.from(r,x=>BigInt(Math.round(x*Number(Z))));
  const u=L.map(round),v=W.map(round), E=Array(n).fill(0n);let inv=0n,kerr=0n;
  for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
   let f=0n,g=0n;for(let k=0;k<=j;k++)f+=u[i][k]*u[j][k];for(let k=j;k<=i;k++)g+=v[i][k]*u[k][j];
   const err=abs(A[i][j]*Z2-D*f),e=g-BigInt(i===j)*Z2;
   E[i]+=err;if(i!==j)E[j]+=err;kerr+=e*e;inv+=v[i][j]*v[i][j];
  }
  const r=E.reduce((v,w)=>v>w?v:w,0n);
  if(!(10000n*kerr<Z4&&10000n*r*inv<9801n*D*Z4))return null;
  return {gramResidual:Q(r,D*Z2), inverseResidualSq:Q(kerr,Z4)};
 }

 for(const sys of years){
  const G=Array.from({length:3},(_,k)=>[pick(sys.U,k-1),pick(sys.V,k-1)]),cache=new Map();
  function single(i,j,side){
   const key=[i,j,side].join();if(cache.has(key))return cache.get(key);
   const U=G[i+1][0],V=G[j+1][1],ui=ix(U),vi=ix(V),base=sys.nor[(i+1)*3+j+1];
   const B=ui.map(k=>vi.map(l=>sys.M[k][l])),B1=ui.map(k=>vi.map(l=>sys.M1[k][l])),same=B.every((r,i)=>r.every((x,j)=>x===B1[i][j]));
   let A,A1,fixed,other;
   if(side==='source'){A=B;A1=B1;fixed=U;other=gram(V,false);}
   else{A=tr(B);A1=tr(B1);fixed=V;other=gram(U,true);}
   const hrows=other.H.map(r=>r.flatMap((v,k)=>v?[[k,v]]:[]));
   function square(A){
    const P=A.map(r=>{const v=Array(r.length).fill(0n);for(let i=0;i<r.length;i++)if(r[i])for(const [j,x]of hrows[i])v[j]+=r[i]*x;return v;});
    return P.map(r=>A.map(s=>dot(r,s)));
   }
   const z={a:square(A),b:same?null:square(A1),D:other.D*base*base,fixed,same};
   cache.set(key,z);return z;
  }
  for(const side of ['source','target'])for(const u of [-1,0,1])for(const [v,w]of [[-1,0],[-1,1],[0,1]]){
   const pair=side==='source'?[[u,v],[u,w]]:[[v,u],[w,u]];
   const s0=single(...pair[0],side),s1=single(...pair[1],side);
   if(s0.same&&s1.same){out.push({kind:sys.kind,side,u,v,w,identity:true});continue;}
   const q=[s0.a,s1.a,s0.b??s0.a,s1.b??s1.a], fixed=s0.fixed, G0=gram(fixed,side==='target');
   let sites=[], off=0;
   for(const z of fixed){
    const a=Array.from({length:z.ix.length},(_,i)=>off+i);off+=a.length;
    if(a.some(i=>q.some(M=>M[i][i]!==0n)))sites.push(...a);
   }
   const D=[s0.D,s1.D,G0.D].reduce(lcm,1n),n=sites.length, cut=M=>sites.map(i=>sites.map(j=>M[i][j]));
   const G1=scale(cut(G0.H),D/G0.D),A=scale(cut(s0.a),D/s0.D),B=scale(cut(s1.a),D/s1.D),
     C=scale(cut(s0.b??s0.a),D/s0.D),E=scale(cut(s1.b??s1.a),D/s1.D);
   const base=Number(G1.reduce((v,r,i)=>r[i]>v?r[i]:v,0n));
   const L=numericChol(G1.map(r=>r.map(t=>Number(t)/base)),n);ok(!!L,'shared Gram proposal failed');
   const Af=A.map(r=>r.map(x=>Number(x)/base)), Bf=B.map(r=>r.map(x=>Number(x)/base));
   function propose(t){
    const C=Af.map((r,i)=>r.map((v,j)=>(1-t)*v+t*Bf[i][j]));
    let x=Float64Array.from(Array.from({length:n},(_,i)=>hostile?(19*i+37)%101-50:(31*i+17)%103-51));
    for(let k=0;k<120;k++){
     const y=new Float64Array(n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)y[i]+=C[i][j]*x[j];
     x=solve(L,y);let d=Math.max(...x.map(Math.abs));for(let i=0;i<n;i++)x[i]/=d;
    }
    return Array.from(x,t=>BigInt(Math.round(t*20000)));
   }
   const quad=(x,G)=>sum(x.map((v,i)=>v*dot(G[i],x))), leaves=[];
   function verify(lo,hi,d,depth){
    const x=propose(Number(lo+hi)/Number(2n*d)), aa=quad(x,A),bb=quad(x,B),gg=quad(x,G1);
    const s=sq(sys.c[0]),t=sq(sys.c[1]);
    function endpoint(p){
     const u=((d-p)*aa+p*bb)*s, v=gg*t;
     const Q=G1.map((r,i)=>r.slice(0,i+1).map((w,j)=>u*w-v*((d-p)*C[i][j]+p*E[i][j])));
     return pd(Q);
    }
    const a0=endpoint(lo),a1=a0?endpoint(hi):null;
    if(a0&&a1){leaves.push({lo:Q(lo,d),hi:Q(hi,d),a0,a1});return;}
    ok(depth<7,'uncertified tied star '+[sys.kind,side,u,v,w,lo,hi,d].join());
    verify(2n*lo,lo+hi,2n*d,depth+1);verify(lo+hi,2n*hi,2n*d,depth+1);
   }
   verify(0n,1n,1n,0);
   out.push({kind:sys.kind,side,u,v,w,n,leaves});
  }
 }
 return out;
}


function certifyForwardTiedRectangles(F,F1,S,T,cones,hostile=false){
 const abs=x=>x<0n?-x:x,lcm=(a,b)=>a*b/gcd(a,b),tr=M=>M[0].map((_,j)=>M.map(r=>r[j]));
 const lt=([a,b],[c,d])=>a*d<b*c;
 const pairs=[[-1,0],[-1,1],[0,1]],ix=G=>G.flatMap(z=>z.ix),pick=(G,k)=>G.filter(z=>z.eps===k);
 const D=G=>G.reduce((a,z)=>lcm(a,z.d),1n);
 function sections(G,chosen){let pos=0;return chosen.flatMap(k=>pick(G,k)).map(z=>({...z,L:z.ix.map(()=>pos++)}));}
 function cut(M,U,V){const b=ix(V);return ix(U).map(i=>b.map(j=>M[i][j]));}
 function applyGram(G,x,inv=false,den=1n){
  const y=Array(x.length).fill(0n);
  for(const z of G)for(const [i,t]of z.L.entries())y[t]=sum(z.L.map((u,j)=>x[u]*(inv?z.adj[i][j]*(den/z.d):z.H[i][j])));
  return y;
 }
 function sliceQuad(M,G,k){const t=pick(G,k), W=M.map(r=>applyGram(t,r));return W.map(r=>M.map(s=>dot(r,s)));}
 function numericChol(A,n){
  const L=Array.from({length:n},(_,i)=>new Float64Array(i+1));
  for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
   let v=A[i][j];for(let k=0;k<j;k++)v-=L[i][k]*L[j][k];
   if(i===j){if(!(v>0&&Number.isFinite(v)))return null;L[i][i]=Math.sqrt(v);}else L[i][j]=v/L[j][j];
  }return L;
 }
 function pd(A){
  const n=A.length,D=A.reduce((d,r,i)=>r[i]>d?r[i]:d,0n);if(D<=0n)return null;
  const L=numericChol(A.map(r=>r.map(x=>Number(x)/Number(D))),n);if(!L)return null;
  const W=Array.from({length:n},(_,i)=>new Float64Array(i+1));
  for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let v=+(i===j);for(let k=j;k<i;k++)v-=L[i][k]*W[k][j];W[i][j]=v/L[i][i];}
  const Z=2n**(hostile?24n:30n), Z2=Z*Z, Z4=Z2*Z2, round=r=>Array.from(r,x=>BigInt(Math.round(x*Number(Z))));
  const u=L.map(round),v=W.map(round), E=Array(n).fill(0n);let inv=0n,kerr=0n;
  for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
   let f=0n,g=0n;for(let k=0;k<=j;k++)f+=u[i][k]*u[j][k];for(let k=j;k<=i;k++)g+=v[i][k]*u[k][j];
   const err=abs(A[i][j]*Z2-D*f),e=g-BigInt(i===j)*Z2;
   E[i]+=err;if(i!==j)E[j]+=err;kerr+=e*e;inv+=v[i][j]*v[i][j];
  }
  const r=E.reduce((v,w)=>v>w?v:w,0n);
  if(!(10000n*kerr<Z4&&10000n*r*inv<9801n*D*Z4))return null;
  return {gramResidual:Q(r,D*Z2), inverseResidualSq:Q(kerr,Z4)};
 }
 function hard(U,V,old,new0,tag){
  const n=old.length,m=old[0].length,u=U[0].eps,v=V[0].eps,
    ul=Array(n),vl=Array(m),UH=Array.from({length:n},()=>Array(n).fill(0n)),denV=D(V);
  for(const z of U)for(const [i,j]of z.L.entries()){
   ul[j]=+(z.eps!==u); for(const [k,l]of z.L.entries())UH[j][l]=z.H[i][k];
  }
  for(const z of V)for(const j of z.L)vl[j]=+(z.eps!==v);
  const old0=sliceQuad(old,V,v),old1=sliceQuad(old,V,V.at(-1).eps),nf=[sliceQuad(new0,V,v),sliceQuad(new0,V,V.at(-1).eps)],
    of=[old0,old1].map(M=>M.map(r=>r.map(Number))), oldT=tr(old).map(r=>r.map(Number)),
    Us=hostile?[1n,2n]:[1n,1n],Vs=hostile?[2n,1n]:[1n,1n];
  function weights(p,d,B){return [B[0]*(d-p),B[1]*p];}
  function proposal(p,t,d){
   const sw=weights(p,d,Us).map(x=>Number(x)/Number(d)),tw=weights(t,d,Vs).map(x=>Number(x)/Number(d));
   const b=of[0].map((r,i)=>Float64Array.from(r,(q,j)=>(tw[0]*q+tw[1]*of[1][i][j])*sw[ul[j]]));
   let x=Float64Array.from(Array.from({length:n},(_,i)=>hostile?(19*i+37)%101-50:(31*i+17)%103-51));
   for(let it=0;it<96;it++){
    const y=new Float64Array(n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)y[i]+=b[i][j]*x[j];
    for(const z of U)for(const [i,j]of z.L.entries()){
     x[j]=0;for(const [k,l]of z.L.entries())x[j]+=Number(z.adj[i][k])*y[l]; x[j]/=Number(z.d);
    }
    const a=x.reduce((s,v)=>Math.max(s,Math.abs(v)),0); for(let i=0;i<n;i++)x[i]/=a;
   }
   const r=oldT.map(a=>a.reduce((s,z,i)=>s+z*sw[ul[i]]*x[i],0)),y=new Float64Array(m);
   for(const z of V)for(const [i,j]of z.L.entries())for(const [k,l]of z.L.entries())y[j]+=Number(z.H[i][k])*r[l];
   const q=y.reduce((s,v)=>Math.max(s,Math.abs(v)),0), quant=z=>BigInt(Math.round(z*(hostile?131071:1048573)));
   ok(Number.isFinite(q)&&q>0,'invalid rectangle proposal');return [Array.from(x,quant),Array.from(y,z=>quant(z/q))];
  }

  function witness(p,t,d){
   const [x,y]=proposal(p,t,d), aa=[0n,0n], bb=[0n,0n], cc=[[0n,0n],[0n,0n]],
     gx=applyGram(U,x),gy=applyGram(V,y,true,denV);
   for(let i=0;i<n;i++){
    aa[ul[i]]+=x[i]*gx[i];
    for(let j=0;j<m;j++)cc[ul[i]][vl[j]]+=x[i]*old[i][j]*y[j];
   }
   for(let j=0;j<m;j++)bb[vl[j]]+=y[j]*gy[j];
   function val(p,q,d){const sw=weights(p,d,Us),tw=weights(q,d,Vs);return [dot(sw,cc.map(r=>dot(tw,r))),dot(sw,aa)*dot(tw,bb)];}
   const [N,B]=val(p,t,d);ok(N!==0n&&B>0n,'invalid midpoint Rayleigh');
   return (p,t,d)=>{const [C,E]=val(p,t,d);return Q(2n*N*C*B-N*N*E,B*B*d*d).map((w,i)=>i===0?w*denV:w);};
  }
  const leaves=[];let tests=0;
  function verify(x0,x1,y0,y1,d,depth){
   const w=witness(x0+x1,y0+y1,2n*d),proof=[];
   function endpoint(p,t){
    const [a,b]=w(p,t,d);if(a<=0n)return null;
    const sw=weights(p,d,Us),tw=weights(t,d,Vs),J=ul.flatMap((k,i)=>sw[k]?[i]:[]),
     L=sw.filter(Boolean).reduce(lcm,1n),up=289n*a*d*d,low=256n*b*L;
    const A=J.map((i,k)=>J.slice(0,k+1).map(j=>up*(L/sw[ul[i]])*UH[i][j]-low*(tw[0]*nf[0][i][j]+tw[1]*nf[1][i][j])));
    tests++;return pd(A);
   }
   for(const p of [x0,x1])for(const q of [y0,y1])if(!proof.length||proof.at(-1))proof.push(endpoint(p,q));
   if(proof.length===4&&proof.every(Boolean)){leaves.push({x:[Q(x0,d),Q(x1,d)],y:[Q(y0,d),Q(y1,d)],proof});return;}
   ok(depth<5,'uncertified rectangle '+[tag,x0,x1,y0,y1,d]);
   const a=x0+x1,b=y0+y1;
   for(const [p,q]of [[2n*x0,a],[a,2n*x1]])for(const [r,s]of [[2n*y0,b],[b,2n*y1]])verify(p,q,r,s,2n*d,depth+1);
  }
  verify(0n,1n,0n,1n,1n,0);return {leaves,tests};
 }
 const out=[];
 for(const a of pairs)for(const b of pairs){
  const U=sections(S,a),V=sections(T,b),M=cut(F,U,V),N=cut(F1,U,V),
        im=[-1,0,1].find(i=>!b.includes(i)),jm=[-1,0,1].find(i=>!a.includes(i)), c=cones.inverse.find(q=>q.key===im+'/'+jm);
  ok(c&&c.lower.every(r=>lt(c.hi,mul(r.lower,[936n**2n,1000n**2n]))),'bad inverse singleton');
  if(jm===-1&&im>=0){out.push({a,b,inverse:[im,jm],ratio:[1989n,2000n],...hard(U,V,M,N,[a,b])});continue;}
  let A=[0n,1n];
  for(const i of a)for(const j of b){
   const P=pick(U,i),V0=pick(V,j),e=ix(P),f=ix(V0),C=e.map(i=>f.map(j=>F1[i][j]-F[i][j]));
   if(!C.some(r=>r.some(Boolean)))continue;
   let h=[0n,1n];
   for(const p0 of P)for(const q0 of V0){
    const E=p0.ix.map(i=>q0.ix.map(j=>F1[i][j]-F[i][j])),Q1=E.map(r=>E.map(s=>sum(r.map((x,j)=>x*dot(q0.H[j],s)))));
    h=add(h,Q(sum(p0.adj.map((r,j)=>dot(r,Q1[j]))),p0.d));
   }
   const lower=cones.forward.find(x=>x.key===i+'/'+j).lower[0].lower;
   A=add(A,mul(h,[lower[1],lower[0]]));
  }
  let t=1n;while(!lt(A,[t*t,10000n]))t++;
  const K=[100n+t,100n],J=[1989n,2000n],L=mul(J,[K[1],K[0]]);
  ok(c.lower.every(r=>lt(c.hi,mul(r.lower,[L[0]**2n,L[1]**2n]))),'innocuous rectangle product failed '+[a,b]);
  out.push({a,b,inverse:[im,jm],ratio:J,forwardUpper:K,deltaRelSq:A});
 }
 return out;
}

const mod=(x,p)=>(x%=p)<0?x+p:x;
function invP(x,p){let r=1;for(let e=p-2;e;e>>=1,x=x*x%p)if(e&1)r=r*x%p;return r;}
function exactInverse(F){
 const n=F.length, Z=F.map(()=>Array(n).fill(0n)), primes=[65521,65519,65497,65479,65449];
 let P=1n;
 for(const p of primes){
  const b=BigInt(p), J=invP(Number(P%b),p);
  const A=F.map((u,i)=>Int32Array.from([...u.map(x=>mod(Number(x%b),p)),...Array.from({length:n},(_,j)=>+(i===j))]));
  for(let k=0;k<n;k++){
   let j=k;while(j<n&&!A[j][k])j++;ok(j<n,"singular mod "+p);
   [A[k],A[j]]=[A[j],A[k]];
   const r=A[k], ip=invP(r[k],p);for(let t=k;t<2*n;t++)r[t]=r[t]*ip%p;
   for(let i=0;i<n;i++)if(i!==k){const s=A[i],v=s[k];if(!v)continue;s[k]=0;for(let t=k+1;t<2*n;t++)s[t]=mod(s[t]-v*r[t],p);}
  }
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)Z[i][j]+=BigInt(mod(A[i][n+j]-Number(Z[i][j]%b),p)*J%p)*P;
  P*=b;
 }
 const I=Z.map(u=>u.map(x=>x>P/2n?x-P:x));
 const rows=F.map(u=>u.flatMap((v,k)=>v?[[k,v]]:[]));
 const cols=F[0].map((_,j)=>F.flatMap((u,k)=>u[j]?[[k,u[j]]]:[]));
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
  const d=BigInt(i===j);
  ok(rows[i].reduce((s,[k,x])=>s+x*I[k][j],0n)===d,"left inverse failure");
  ok(cols[j].reduce((s,[k,x])=>s+I[i][k]*x,0n)===d,"right inverse failure");
 }
 return I;
}
const sum=u=>u.reduce((a,x)=>a+x,0n);
const dot=(u,v)=>sum(u.map((x,j)=>x*v[j]));
const minor=(G,i,j)=>G.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));
const sg=i=>i%2?-1n:1n;
function det(G){return G.length?sum(G[0].map((x,j)=>sg(j)*x*det(minor(G,0,j)))):1n;}
function groups(bases,shape){
 const out=[];let off=0;
 for(const [h,B] of bases.entries()){
  const [k,n]=shape[h], sign=(k%2?-1:1), lanes=new Map();
  const key=j=>n===44&&j>=16?-j:j>>2;
  for(const [i,row] of B.entries()){
   const supp=row.flatMap((x,j)=>x?[j]:[]),t=key(supp[0]);ok(supp.length&&supp.every(j=>key(j)===t),"nonlocal basis row");
   if(!lanes.has(t))lanes.set(t,[]);lanes.get(t).push([off+i,row.map(BigInt)]);
  }
  for(const [t,C] of lanes){
   const eps=t<0?0:sign;
   const H=C.map(([,u])=>C.map(([,v])=>5n*dot(u,v)+(eps===1?5n:eps===-1?-1n:0n)*sum(u)*sum(v)));
   const d=det(H),adj=H.map((r,i)=>r.map((_,j)=>sg(i+j)*det(minor(H,j,i))));
   ok(d>0n&&adj.every((r,i)=>r.every((_,j)=>sum(r.map((x,k)=>x*H[k][j]))===(i===j?d:0n))),"wrong Gram adjugate");
   out.push({ix:C.map(x=>x[0]),H,eps,d,adj});
  }
  off+=B.length;
 }
 ok(off===456,"wrong endpoint rank");return out;
}
function gcd(a,b){if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a;}
function Q(a,b){const g=gcd(a,b);return [a/g,b/g];}
const add=([a,b],[c,d])=>Q(a*d+b*c,b*d),mul=([a,b],[c,d])=>Q(a*c,b*d);
const poly=()=>Array.from({length:5},()=>[0n,1n]);
function receipt(M,S,T,w){
 const HS=poly(), lower=poly();
 let wt=0, cnt=0;
 for(const U of S)for(const V of T){
  const A=U.ix.map(i=>V.ix.map(j=>M[i][j]));
  if(!A.some(r=>r.some(Boolean)))continue;
  const K=A.map(r=>A.map(s=>sum(r.map((u,h)=>u*dot(V.H[h],s)))));
  const v=sum(U.adj.map((r,i)=>dot(r,K[i]))), k=2+V.eps-U.eps;
  ok(v>0n,"negative nonzero trace contribution"); cnt++;
  HS[k]=add(HS[k],Q(v,U.d));
  const i=U.ix.indexOf(w);
  if(i>=0){ok(U.eps===0&&U.H[i][i]===5n,"wrong scalar witness");wt++;lower[k]=add(lower[k],Q(K[i][i],5n));}
 }
 ok(wt>0,"empty witness");return {HS,lower,cnt};
}
const l=6309n,h=6310n,d=10000n;
function posPow(a,b,k){return k>=0?[a**BigInt(k),b**BigInt(k)]:[b**BigInt(-k),a**BigInt(-k)];}
function forwardCertificate(M,S,T,upper,lower,rat=null){
 const n=M.length,[p,q]=rat??[630957344n,1000000000n],p1=p+1n,f100=100n;
 if(!rat)ok(10n*p**5n<q**5n&&q**5n<10n*p1**5n,"bad fine scale enclosure");
 const B=M.map(r=>r.map(BigInt));
 const rows=B.map(r=>r.flatMap((x,j)=>x?[[j,x]]:[]));
 const cols=B[0].map((_,j)=>B.flatMap((r,i)=>r[j]?[[i,r[j]]]:[]));
 function metric(G){
  let row=Array.from({length:n},()=>[]), C=Array.from({length:n},()=>Array(n).fill(0n));
  for(const z of G){
   const f=z.eps===1?p*p:z.eps===-1?q*q:p*q;
   for(const [i,t] of z.ix.entries()){
    for(const [j,s] of z.ix.entries())if(z.H[i][j]){
     let x=f*z.H[i][j]; C[t][s]=x; row[t].push([s,x]);
    }
   }
  }
  return {row,C};
 }
 const S0=metric(S),T0=metric(T), den=5n*p*q*f100*f100;
 const BCT=rows.map(r=>{
  let w=Array(n).fill(0n);
  for(const [k,v] of r)for(const [i,x] of T0.row[k])w[i]+=v*x;
  return w;
 });
 const Qn=Array.from({length:n},(_,i)=>Array.from({length:i+1},(_,j)=>
    upper*upper*S0.C[i][j]-f100*f100*sum(rows[j].map(([k,x])=>x*BCT[i][k]))));
 // Floating point constructs a candidate only; the two residuals below are exact.
 const L=Array.from({length:n},(_,i)=>new Float64Array(i+1));
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
  let v=Number(Qn[i][j])/Number(den);
  for(let k=0;k<j;k++)v-=L[i][k]*L[j][k];
  if(i===j){ok(v>0&&Number.isFinite(v),"candidate Cholesky failed");L[i][i]=Math.sqrt(v);}
  else L[i][j]=v/L[j][j];
 }
 const W=Array.from({length:n},(_,i)=>new Float64Array(i+1));
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
   let v=+(i===j);for(let k=j;k<i;k++)v-=L[i][k]*W[k][j];
   W[i][j]=v/L[i][i];
 }
 const Z=2n**30n, Z2=Z*Z, Z4=Z2*Z2, round=(r)=>Array.from(r,x=>BigInt(Math.round(x*Number(Z))));
 const U=L.map(round), V=W.map(round), abs=x=>x<0n?-x:x;
 const err=Array(n).fill(0n);let inv=0n,kerr=0n;
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
   let prod=0n,rev=0n;
   for(let k=0;k<=j;k++)prod+=U[i][k]*U[j][k];
   for(let k=j;k<=i;k++)rev+=V[i][k]*U[k][j];
   const e=abs(Qn[i][j]*Z2-den*prod), r=rev-BigInt(i===j)*Z2;
   err[i]+=e;if(i!==j)err[j]+=e;
   kerr+=r*r; inv+=V[i][j]*V[i][j];
 }
 const delta=err.reduce((a,b)=>a>b?a:b,0n);
 ok(10000n*kerr<Z4,"inverse residual exceeds 1/100 in Frobenius norm");
 ok(10000n*delta*inv<9801n*den*Z4,"strict positivity not certified");
 if(rat)return {scale:Q(p,q),upper:Q(upper,100n),gramResidual:Q(delta,den*Z2),inverseResidualSq:Q(kerr,Z4),approxInverseHSSq:Q(inv,Z2)};
 // Guess a near-extremal vector; the final quotient is exact.
 const sv=(v,M)=>{let r=Array(n).fill(0);for(let j=0;j<n;j++)if(v[j])for(const [i,x] of M[j])r[i]+=v[j]*Number(x);return r;};
 const ga=(v,G,i)=>{const a=Array(n).fill(0);for(const z of G)for(const [j,t] of z.ix.entries())for(const [k,u] of z.ix.entries())
     a[u]+=v[t]*Number(i?z.adj[j][k]:z.H[j][k])*Math.pow(Number(p)/Number(q),i?-z.eps:z.eps)/(i?Number(z.d):1);
     return a;};
 let v=Array.from({length:n},(_,i)=>(17*i+31)%97-48);
 for(let k=0;k<160;k++){
  v=ga(sv(ga(sv(v,rows),T,false),cols),S,true);
  const a=Math.max(...v.map(Math.abs));v=v.map(x=>x/a);
 }
 const vx=v.map(x=>BigInt(Math.round(20000*x))), wx=B[0].map((_,j)=>sum(cols[j].map(([k,x])=>vx[k]*x)));
 const quad=(r,G)=>sum(r.map((x,j)=>x*sum(G.row[j].map(([k,y])=>y*r[k]))));
 const x=quad(vx,S0),y=quad(wx,T0);
 ok(x>0n&&10000n*p*p*y>lower*lower*p1*p1*x,"strict lower norm not certified");
 ok(upper*p1<(upper+1n)*p,"upper transfer bracket");
 return {testScale:[String(p),String(q)],proofThreshold:String(upper),operatorInterval:[String(lower),String(upper+1n),"denominator 100"],rayleighAtTestScale:Q(y,x),certificate:{gramResidual:Q(delta,den*Z2),inverseResidualSq:Q(kerr,Z4),approxInverseHSSq:Q(inv,Z2)}};
}

function extendLargeScale(F,F1,I,S,T,g1,large,mid){
 const pick=(G,k)=>G.filter(z=>z.eps===k),ix=G=>G.flatMap(z=>z.ix);
 const lt=([a,b],[c,d])=>a*d<b*c, eq=([a,b],[c,d])=>a*d===b*c;
 const n=F.length, H=g1.HS;
 const apply=(v,M)=>M[0].map((_,j)=>sum(v.map((u,k)=>u*M[k][j])));
 const gram=(v,G)=>{const a=Array(n).fill(0n);for(const z of G)for(const [i,t]of z.ix.entries())a[t]=sum(z.ix.map((s,j)=>v[s]*z.H[j][i]));return a;};
 function modalLower(M,U,V,r){
  ok(ix(U).includes(r),'bad modal seed');
  const D=U.reduce((d,z)=>d*z.d/gcd(d,z.d),1n), x=Array(n).fill(0n);x[r]=1n;
  for(let t=0;t<8;t++){
   const h=gram(apply(x,M),V), y=M.map(u=>dot(u,h));
   for(const z of U)for(const [j,i] of z.ix.entries())x[i]=sum(z.ix.map((k,h)=>y[k]*z.adj[h][j]))*(D/z.d);
   const c=x.reduce((s,v)=>gcd(s,v<0n?-v:v),0n);ok(c>0n,'zero modal iterand');
   for(let j=0;j<n;j++)x[j]/=c;
  }
  const v=apply(x,M);return Q(dot(v,gram(v,V)),dot(x,gram(x,U)));
 }
 const lf=modalLower(F,pick(S,-1),pick(T,0),158), li=modalLower(I,pick(T,-1),pick(S,0),234);
 const ell1=(4n*10n**22n)**2n,ell2=93000n**2n, h2=3211000000n;
 ok(large.forward.blocks[0].rank===0&&lt([275n**2n,100n],lf)&&lt([ell1,1n],li)
   &&lt([ell2,1n],large.old.lower)&&lt(large.repaired.upper,[h2,1n]),'tail modal tests failed');
 const at2=mid.anchorCertificate.find(s=>eq(s.scale,[2n,1n]));
 ok(at2&&eq(at2.upper,[227n,5n]),'a=2 upper not established');
 const at4=forwardCertificate(F1,S,T,5860n,0n,[4n,1n]);
 ok(eq(at4.scale,[4n,1n])&&eq(at4.upper,[293n,5n]),'a=4 upper not established');
 const fac=(x,k)=>k>=0?[x**BigInt(k),1n]:[1n,x**BigInt(-k)];
 const part=x=>H.slice(0,4).reduce((a,v,i)=>add(a,mul(v,fac(x,i-3))),[0n,1n]);
 const forward=[293n**2n,5n**2n*55n**2n];
 function tail(M){
  const first=mul(add(part(4n),[h2*M,1n]),[1n,ell1]), second=add(mul(part(M),[1n,ell1]),[h2,ell2]);
  const a=mul(forward,first),b=mul(forward,second);
  ok(lt(a,[576n,625n])&&lt(b,[576n,625n]),'all-large-scale bound failed');
  return {split:M,inverseRatioSq:[first,second],conditionRatioSq:[a,b]};
 }
 const analytic=tail(1000000n), hostileTail=tail(1000n);
 const opRows=(M,d)=>M.map(u=>u.flatMap((v,j)=>v?[[j,Number(v)/d]]:[]));
 const tr=M=>M[0].map((_,j)=>M.map(u=>u[j]));
 function sample(M,U,V,p,d){
  const rows=opRows(M,d), cols=opRows(tr(M),d), a=p/100;
  const prep=G=>G.map(z=>({...z,B:z.H.map(r=>r.map(v=>Number(v)*a**z.eps/5)),Bi:z.adj.map(r=>r.map(v=>Number(v)*a**(-z.eps)*5/Number(z.d)))}));
  const cg=(v,G,i)=>{const w=Array(n).fill(0);for(const z of G)for(const [j,t] of z.ix.entries())
      for(const [k,s] of z.ix.entries())w[s]+=v[t]*z[i?"Bi":"B"][j][k];return w;};
  const sv=(v,M)=>{const w=Array(n).fill(0);for(let j=0;j<n;j++)if(v[j])for(const [k,c] of M[j])w[k]+=v[j]*c;return w;};
  const A=prep(U),B=prep(V);let z=Array.from({length:n},(_,i)=>(i*31+17)%103-51);
  for(let i=0;i<180;i++){z=cg(sv(cg(sv(z,rows),B,false),cols),A,true);const d=Math.max(...z.map(Math.abs));z=z.map(v=>v/d);}
  return z.map(v=>BigInt(Math.round(v*20000)));
 }
 function form(v,G){const a=[0n,0n,0n];for(const z of G){const q=z.ix.map(i=>v[i]);const k=sum(q.map((w,j)=>w*dot(z.H[j],q)));ok(k>=0n,'negative Gram block');a[z.eps+1]+=k;}return a;}
 function times(a,b){const r=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return r;}
 const L=H.reduce((a,[v,b])=>{ok(v>=0n&&b>0n,'wrong HS polynomial');return a*b/gcd(a,b);},1n);
 const H0=H.map(([v,b])=>v*(L/b)), sub=512n, D=100n*sub;
 const ev8=(A,x)=>sum(A.map((v,k)=>v*x**BigInt(k)*D**BigInt(8-k)));
 const lcm=(a,b)=>a*b/gcd(a,b), choose=(n,k)=>{if(k<0||k>n)return 0n;let p=1n;for(let i=1;i<=k;i++)p=p*BigInt(n+1-i)/BigInt(i);return p;};
 function bern(A,B,L,U){
  const n=8,d=100n,dc=Array(9).fill(0n),M=Array.from({length:9},(_,i)=>choose(n,i)).reduce(lcm,1n);
  for(let j=0;j<=n;j++)for(let m=j;m<=n;m++)
    dc[j]+=((A[m]??0n)-(B[m]??0n))*choose(m,j)*L**BigInt(m-j)*(U-L)**BigInt(j)*d**BigInt(n-m);
  return dc.map((_,i)=>sum(dc.slice(0,i+1).map((v,j)=>v*choose(i,j)*(M/choose(n,j)))));
 }
 const bridge=[];
 for(let [l,h,a] of [[200,225,212],[225,250,238],[250,275,262],[275,300,288],[300,350,325],[350,400,375]]){
  const z=sample(F,S,T,a,1),y=sample(I,T,S,a,1e22);
  const nF=form(apply(z,F),T),dF=form(z,S),nI=form(apply(y,I),S),dI=form(y,T);
  const A=[0n,...times(nF,nI).map(v=>2n*99n**2n*L*v)],B=times(times(dF,dI),H0).map(v=>4540n**2n*v);
  let worst=[1n,0n];
  for(let j=0n;j<sub;j++){
    const s=BigInt(l)*sub+j*BigInt(h-l),t=s+BigInt(h-l),v=ev8(A,s),w=ev8(B,t);
    ok(v>w,'bridge mixed endpoint failed');if(w*worst[0]>v*worst[1])worst=[v,w];
  }
  ok(bern(A,B,BigInt(l),BigInt(h)).every(v=>v>0n),'independent Bernstein bridge failed');
  bridge.push({l,h,a,worst:Q(worst[1],worst[0])});
 }
 return {anchor4:at4,modalRayleighSq:[lf,li],analytic,hostileTail,bridge,subcells:3072,bernsteinChecks:54,
  certifiedInterval:['9/20','Infinity'],ratioUpper:'99/100',tailStart:4,tailRatioUpper:'24/25'};
}

function largeScaleLimit(F,F1,I,I1,S,T,hs0,hs1){
 const pick=(G,k)=>G.filter(z=>z.eps===k), ix=G=>G.flatMap(z=>z.ix);
 const pp=pick(S,1),pm=pick(S,-1),p0=pick(S,0), xp=pick(T,1),xm=pick(T,-1),x0=pick(T,0);
 const sub=(M,U,V)=>ix(U).map(i=>ix(V).map(j=>M[i][j]));
 const tr=M=>M[0].map((_,j)=>M.map(r=>r[j])), mm=(A,B)=>{const C=tr(B);return A.map(r=>C.map(s=>dot(r,s)));};
 const abs=x=>x<0n?-x:x, trace=M=>sum(M.map((r,j)=>r[j]));
 const div=([a,b],[c,d])=>Q(a*d,b*c), less=([a,b],[c,d])=>a*d<b*c;
 function rank(A){let B=A.map(u=>u.slice()),h=0;for(let j=0;j<A[0].length&&h<B.length;j++){
  let b=h;while(b<B.length&&!B[b][j])b++;if(b===B.length)continue;
  [B[h],B[b]]=[B[b],B[h]];
  for(let i=h+1;i<B.length;i++)if(B[i][j]){
   const u=B[h][j],v=B[i][j],d=gcd(abs(u),abs(v));
   for(let q=j;q<B[i].length;q++)B[i][q]=(u/d)*B[i][q]-(v/d)*B[h][q];
   const g=B[i].reduce((w,x)=>gcd(w,abs(x)),0n);
   if(g>1n)for(let q=j+1;q<B[i].length;q++)B[i][q]/=g;
  }h++;
 }return h;}
 function ceilRoot(n,k){let lo=0n,hi=1n,K=BigInt(k);while(hi**K<n)hi*=2n;while(hi-lo>1n){const m=(lo+hi)/2n;if(m**K<n)lo=m;else hi=m;}return hi;}
 function power(A,k){if(k===1)return A;if(k%2===0){const B=power(A,k/2);return mm(B,B);}return mm(A,power(A,k-1));}
 function moments(A,D,k){
  const t=trace(power(A,k)),u=trace(power(A,k-1));ok(t>0n&&u>0n,"wrong positive trace moments");
  return {lower:Q(t,D*u),upper:Q(ceilRoot(t,k),D)};
 }
 const matrix=(G,J)=>J.map(i=>J.map(j=>{const z=G.find(z=>z.ix.includes(i));return z.ix.includes(j)?z.H[z.ix.indexOf(i)][z.ix.indexOf(j)]:0n;}));
 const cones=[[pm,xp],[pm,x0],[p0,xp]].map(([U,V])=>{
  const A=sub(F,U,V),B=sub(F1,U,V);
  ok(A.every((u,i)=>u.every((x,j)=>x===B[i][j])),"leading forward changed");
  return {dim:[ix(U).length,ix(V).length],rank:rank(A)};
 });
 ok(cones.map(z=>z.rank).join()==="0,41,22","wrong leading forward shapes");
 function ray(M,U,V,r){
  const n=M.length, gram=(v,G)=>{const x=Array(n).fill(0n);for(const z of G)for(const [i,t]of z.ix.entries())x[t]=sum(z.ix.map((k,j)=>v[k]*z.H[j][i]));return x;};
  ok(ix(U).includes(r),"bad cone seed");
  const seed=gram(M[r],V),y=M.map(u=>dot(u,seed)),D=U.reduce((d,z)=>d*z.d/gcd(d,z.d),1n),x=Array(n).fill(0n);
  for(const z of U)for(const [j,t] of z.ix.entries())x[t]=sum(z.ix.map((k,i)=>y[k]*z.adj[i][j]))*(D/z.d);
  const a=M[0].map((_,j)=>sum(x.map((v,k)=>v*M[k][j])));
  return Q(dot(a,gram(a,V)),dot(x,gram(x,U)));
 }
 const B=sub(F,p0,xp);
 ok(p0.every(z=>z.H.length===1&&z.H[0][0]===5n),"unexpected scalar normalization");
 const scalarPrimal=moments(mm(mm(tr(B),B),matrix(xp,ix(xp))),5n,16).upper;
 const dualScalar=ray(F,pm,x0,158);
 ok(less(scalarPrimal,[625n,1n])&&less([625n,1n],dualScalar),"no common forward-block dominance");
 function inverse(M,hs){
  const J=ix(xm).filter(i=>ix(pp).some(j=>M[i][j])),QJ=new Map(J.map((i,k)=>[i,k])),Vdim=ix(pp).length, B=J.map(i=>ix(pp).map(j=>M[i][j]));
  const D=xm.reduce((d,z)=>d*z.d/gcd(d,z.d),1n),n=J.length,K=Array.from({length:n},()=>Array(n).fill(0n));
  for (const z of xm)for(const [i,t]of z.ix.entries())if(QJ.has(t))for(const [j,v]of z.ix.entries())if(QJ.has(v))K[QJ.get(t)][QJ.get(v)]=z.adj[i][j]*(D/z.d);
  const N=mm(mm(B,matrix(pp,ix(pp))),tr(B)), A=mm(K,N);
  ok(trace(A)*hs[1]===D*hs[0],"moment trace disagrees with inverse leading HS^2");
  const rr=rank(B);ok(n===22&&rr===12,"inverse leading rank changed");
  return {dim:[ix(xm).length,Vdim],active:n,rank:rr,D,hs,...moments(A,D,96)};
 }
 const old=inverse(I,hs0),rpd=inverse(I1,hs1);
 const hostile=ray(I,xm,pp,236);
 ok(less(div(hs1,hostile),[169n,256n]),"independent Rayleigh/HS separation failed");
 const lo=div(rpd.lower,old.upper),hi=div(rpd.upper,old.lower),l=60377833526n,h=60377833530n,d=10n**11n;
 ok(less([l*l,d*d],lo)&&less(hi,[h*h,d*d]),"large-scale ratio interval failed");
 return {forward:{blocks:cones,dualScalarLowerSq:dualScalar,scalarPrimalUpperSq:scalarPrimal},
  old,repaired:rpd,hostileOldRayleighSq:hostile,ratio:['0.60377833526','0.60377833530'],ratioSq:[lo,hi]};
}

function smallScaleLimit(F,F1,I,I1,S,T,hs0,hs1,r=376){
 const pick=(G,k)=>G.filter(z=>z.eps===k);
 const pp=pick(S,1),pm=pick(S,-1),xp=pick(T,1),xm=pick(T,-1);
 const ix=G=>G.flatMap(z=>z.ix), extract=(M,U,V)=>ix(U).map(i=>ix(V).map(j=>M[i][j]));
 const norm1=(u,G)=>sum(G.map(z=>{const x=z.ix.map(i=>u[i]);return sum(x.map((c,j)=>c*dot(z.H[j],x)));}));
 const abs=x=>x<0n?-x:x;
 function rank(A){let B=A.map(u=>u.slice()),h=0;for(let j=0;j<A[0].length&&h<B.length;j++){
  let b=h;while(b<B.length&&!B[b][j])b++;if(b===B.length)continue;
  [B[h],B[b]]=[B[b],B[h]];
  for(let i=h+1;i<B.length;i++)if(B[i][j]){
   const u=B[h][j],v=B[i][j],d=gcd(abs(u),abs(v));
   for(let k=j;k<B[i].length;k++)B[i][k]=(u/d)*B[i][k]-(v/d)*B[h][k];
   const g=B[i].reduce((w,x)=>gcd(w,abs(x)),0n);
   if(g>1n)for(let k=j+1;k<B[i].length;k++)B[i][k]/=g;
  }
  h++;
 }return h;}
 const C=extract(F,pp,xm),C1=extract(F1,pp,xm);
 ok(C.length===78&&C[0].length===240&&C.every((u,i)=>u.every((x,j)=>x===C1[i][j]))&&rank(C)===64,"wrong common forward cone");
 const led=(A,hs)=>{
  const X=extract(A,xp,pm);
  ok(X.length===48&&X[0].length===210&&X.filter(u=>u.some(Boolean)).length===30&&rank(X)===30,"wrong inverse cone");
  const e=ix(xp);ok(e.includes(r),"not a primal target seed");
  const v=Array(A.length).fill(0n);
  for(const z of pm)for(const [i,t] of z.ix.entries())v[t]=sum(z.ix.map((s,j)=>A[r][s]*z.H[j][i]));
  const y=A.map(u=>dot(u,v)),D=xp.reduce((p,b)=>p*b.d/gcd(p,b.d),1n), x=Array(A.length).fill(0n);
  for(const z of xp)for(const [j,i] of z.ix.entries())x[i]=sum(z.ix.map((k,h)=>y[k]*z.adj[h][j]))*(D/z.d);
  const xA=A[0].map((_,j)=>sum(x.map((v,k)=>v*A[k][j])));
  const low=Q(norm1(xA,pm),norm1(x,xp));
  const [a,b]=hs,[c,d]=low, gap=a*d-b*c;
  ok(gap>=0n&&gap*10n**38n<a*d,"unexpected spectral-HS gap");
  return {lower:low,upper:hs,rank:30,witnessSupport:x.filter(Boolean).length};
 };
 const old=led(I,hs0),rpd=led(I1,hs1);
 const frac=([a,b],[c,d])=>Q(a*d,b*c), lo=frac(rpd.lower,old.upper),hi=frac(rpd.upper,old.lower);
 const l=9347331926706295n,h=9347331926706296n,d=10n**16n;
 ok(lo[0]*d*d>lo[1]*l*l&&hi[0]*d*d<hi[1]*h*h,"bad leading condition ratio bracket");
 return {forward:{dimensions:[78,240],rank:64},old,repaired:rpd,ratio:['0.9347331926706295','0.9347331926706296'],seed:r,ratioSq:[lo,hi]};
}

function metricInterval(F,F1,I,S,T,g1,x,form){
 const anchors=[[45,5920],[50,5590],[60,5120],[70,4810],[90,4440],[180,4430],[200,4540]];
 const witness=[45,55,60,90,140,190];
 const cert=anchors.map(([p,U])=>forwardCertificate(F1,S,T,BigInt(U),0n,[BigInt(p),100n]));
 const opRows=M=>M.map(u=>u.flatMap((v,j)=>v?[[j,Number(v)]]:[]));
 const Frows=opRows(F), FtRows=opRows(F[0].map((_,j)=>F.map(u=>u[j])));
 const n=F.length;
 const prep=(G,a)=>G.map(z=>({...z,
  B:z.H.map(r=>r.map(v=>Number(v)*a**z.eps/5)),
  Bi:z.adj.map(r=>r.map(v=>Number(v)*a**(-z.eps)*5/Number(z.d)))}));
 const cg=(v,G,i)=>{const w=Array(n).fill(0);for(const z of G)for(const [j,t] of z.ix.entries())
     for(const [k,s] of z.ix.entries())w[s]+=v[t]*z[i?"Bi":"B"][j][k];return w;};
 const sv=(v,M)=>{const w=Array(n).fill(0);for(let j=0;j<n;j++)if(v[j])for(const [k,c] of M[j])w[k]+=v[j]*c;return w;};
 function sample(p){
  const A=prep(S,p/100),B=prep(T,p/100);let z=Array.from({length:n},(_,i)=>(i*31+17)%103-51);
  for(let i=0;i<220;i++){z=cg(sv(cg(sv(z,Frows),B,false),FtRows),A,true);const d=Math.max(...z.map(Math.abs));z=z.map(v=>v/d);}
  return z.map(v=>BigInt(Math.round(v*20000)));
 }
 const apply=(v,M)=>M[0].map((_,j)=>sum(v.map((u,k)=>u*M[k][j])));
 const coefficients=(v,G)=>form(v,G).slice(1,4).map(([z,d])=>{ok(d===1n&&z>=0n,"wrong positive norm polynomial");return z;});
 const nI=coefficients(apply(x,I),S),dI=coefficients(x,T);
 function times(a,b){const r=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return r;}
 const L=g1.HS.reduce((a,[v,b])=>{ok(v>=0n&&b>0n,"wrong HS polynomial");return a*b/gcd(a,b);},1n);
 const H=g1.HS.map(([v,b])=>v*(L/b)), sub=512n, D=100n*sub;
 const eval8=(A,x)=>sum(A.map((v,k)=>v*x**BigInt(k)*D**BigInt(8-k)));
 let least=null;
 for(let i=0;i<witness.length;i++){
  const [a,u]=anchors[i],[b,v]=anchors[i+1],U=BigInt(Math.max(u,v)),z=sample(witness[i]);
  const nF=coefficients(apply(z,F),T),dF=coefficients(z,S);
  const A=[0n,0n,...times(nF,nI).map(v=>99n**2n*L*v)],B=times(times(dF,dI),H).map(v=>U**2n*v);
  for(let j=0n;j<sub;j++){
    const l=BigInt(a)*sub+j*BigInt(b-a),r=l+BigInt(b-a),lo=eval8(A,l),hi=eval8(B,r);
    ok(lo>hi,"closed mixed endpoint failure");
    if(!least||hi*least[0]>least[1]*lo)least=[lo,hi];
  }
 }
 return {interval:["9/20","2"],ratioUpper:"99/100",anchorCertificate:cert,forwardWitnessScales:witness.map(p=>Q(BigInt(p),100n)),subcells:3072,worstMixedEndpointRatio:Q(least[1],least[0])};
}

function endpoint(A,upper){
 return A.reduce((s,x,i)=>add(s,mul(x,posPow((i>=2)===upper?h:l,d,i-2))),[0n,1n]);
}

function inverseModeMoments(M,U,V){
 const n=M.length,d=U.reduce((p,g)=>p*g.d/gcd(p,g.d),1n),modes=[-1,0,1],
 xs=modes.map(k=>U.filter(g=>g.eps===k).flatMap(g=>g.ix));
 const A=modes.map(j=>{
  const vv=V.filter(g=>g.eps===j),js=vv.flatMap(g=>g.ix),k=new Map(js.map((i,j)=>[i,j]));
  const col=js.map(l=>M.flatMap((r,i)=>r[l]!==0n?[[i,r[l]]]:[]));
  const H=M.map(r=>{
   const a=Array(js.length).fill(0n);
   for(const g of vv)for(const [i,t]of g.ix.entries())if(r[t]!==0n)for(const [j,l]of g.ix.entries())a[k.get(l)]+=r[t]*g.H[i][j];
   return a;
  });
  const G=H.map(h=>{
   const r=Array(n).fill(0n);
   for(let j=0;j<h.length;j++)if(h[j]!==0n)for(const [i,v]of col[j])r[i]+=h[j]*v;
   return r;
  }), Z=Array(n);
  for(const g of U){
   const b=d/g.d;
   for(const [i,j]of g.ix.entries())Z[j]=Array.from({length:n},(_,t)=>b*sum(g.ix.map((k,l)=>g.adj[i][l]*G[k][t])));
  }
  return Z;
 });
 const h=xs.map(a=>A.map(C=>sum(a.map(i=>C[i][i])))),
  t=xs.map(a=>xs.map(b=>A.map(C=>A.map(E=>{
   let x=0n;for(const i of a)for(const j of b)x+=C[i][j]*E[j][i];return x;
  }))));
 ok(h.every(r=>r.every(x=>x>0n)),"empty inverse mode");return {h,t,d};
}
function inverseModeAdjointMoments(M,U,V){
 const n=M.length,d=U.reduce((p,g)=>p*g.d/gcd(p,g.d),1n),modes=[-1,0,1],
 xs=modes.map(a=>V.filter(g=>g.eps===a).flatMap(g=>g.ix));
 const C=modes.map(a=>{
  const uu=U.filter(z=>z.eps===a),is=uu.flatMap(z=>z.ix),ix=new Map(is.map((v,j)=>[v,j])),
        rows=is.map(i=>M[i].flatMap((v,j)=>v?[[j,v]]:[]));
  const A=Array.from({length:n},()=>Array(is.length).fill(0n));
  for(const z of uu)for(const [i,t]of z.ix.entries())for(const [j,l]of z.ix.entries()){
   const q=z.adj[i][j]*(d/z.d);
   if(q)for(const [k,v]of rows[ix.get(t)])A[k][ix.get(l)]+=q*v;
  }
  const B=A.map(a=>{const b=Array(n).fill(0n);
   for(let j=0;j<a.length;j++)if(a[j])for(const [k,v]of rows[j])b[k]+=a[j]*v;
   return b;
  });
  return B.map(b=>{const C=Array(n).fill(0n);for(const z of V)for(const [k,j]of z.ix.entries())C[j]=sum(z.ix.map((i,l)=>b[i]*z.H[l][k]));return C;});
 });
 const h=C.map(A=>xs.map(a=>sum(a.map(i=>A[i][i])))),
  t=C.map(A=>C.map(B=>xs.map(a=>xs.map(b=>{
   let x=0n;for(const i of a)for(const j of b)x+=B[i][j]*A[j][i];return x;
  }))));
 return {h,t,d};
}
function certifyInverseTiedRectangles(F,F1,I,I1,S,T,cones){
 const A=inverseModeMoments(I,T,S),B=inverseModeMoments(I1,T,S),
       A1=inverseModeAdjointMoments(I,T,S),B1=inverseModeAdjointMoments(I1,T,S);
 const eq=(x,y)=>Array.isArray(x)?Array.isArray(y)&&x.length===y.length&&x.every((z,j)=>eq(z,y[j])):x===y;
 for(const [x,y]of [[A,A1],[B,B1]])for(const k of ["h","t","d"])ok(eq(x[k],y[k]),"inverse moment/adjoint disagreement");
 const modes=[-1,0,1],pairs=[[0,1],[0,2],[1,2]],ix=(G,k)=>G.filter(z=>z.eps===k).flatMap(z=>z.ix),
       multiply=(a,b)=>a.reduce((r,x,i)=>(b.forEach((y,j)=>r[i+j]+=x*y),r),Array(a.length+b.length-1).fill(0n)),
       sub=(a,b)=>a.map((x,i)=>x-b[i]),plus=(a,b)=>a.map((x,i)=>x+b[i]),scale=(k,a)=>a.map(x=>k*x),
       min=a=>a.reduce((x,y)=>x<y?x:y);
 const checkForward=(i,j,zero)=>{
  const P=ix(S,i),Q0=ix(T,j);
  ok(P.every(p=>Q0.every(q=>F[p][q]===F1[p][q]&&(!zero||F[p][q]===0n))),"changed forward fallback");
 };
 checkForward(-1,1,true);for(const [i,j]of [[-1,-1],[-1,0],[0,1],[1,1]])checkForward(i,j,false);
 const N=39n**2n,D=40n**2n,out=[];
 for(const a of pairs)for(const b of pairs){
  const u=a.map(i=>b.map(j=>A.h[i][j])),v=a.map(i=>b.map(j=>B.h[i][j]));
  const t=(W,i,j)=>[W.t[a[i]][a[j]][b[0]][b[0]],W.t[a[i]][a[j]][b[0]][b[1]]+W.t[a[i]][a[j]][b[1]][b[0]],W.t[a[i]][a[j]][b[1]][b[1]]];
  const mode=a[0]===0?"star-cross":"whole-moment";
  let signs;
  if(mode==="star-cross"){
   const p=[0,1].map(i=>sub(scale(N,t(A,i,i)),scale(D,multiply(u[i],v[i])))),
        lhs=multiply(p[0],p[1]),rhs=scale(D*D,multiply(multiply(u[0],u[1]),t(B,0,1)));
   signs=p.flat().concat(sub(lhs,rhs));ok(min(sub(scale(7n,lhs),scale(10n,rhs)))>0n,"inverse cross margin");
  }else{
   const lhs=t(A,0,0).concat(plus(t(A,0,1),t(A,1,0)),t(A,1,1)),
        rhs=multiply(u[0],v[0]).concat(plus(multiply(u[0],v[1]),multiply(u[1],v[0])),multiply(u[1],v[1]));
   signs=sub(scale(N,lhs),scale(D,rhs));ok(min(sub(scale(9n,lhs),scale(10n,rhs)))>0n,"whole inverse moment margin");
  }
  ok(min(signs)>0n,"inverse rectangle coefficient not positive");
  const ip=modes.find((_,i)=>!b.includes(i)),jx=modes.find((_,i)=>!a.includes(i));
  const lead=cones.forward.find(x=>x.key===ip+'/'+jx);
  if(ip===-1&&jx===1)ok(lead.zero,"wrong missing forward leader");
  else {
   const P=ix(S,ip),Q0=ix(T,jx);
   ok(P.some(p=>Q0.some(q=>F[p][q]!==0n&&F1[p][q]!==0n)),"empty forward singleton");
   if(lead.same)checkForward(ip,jx,false);
   else{const [p,q]=lead.upper.upper;ok(lead.lower.every(({lower:[l,m]})=>2500n*p*p*m<2601n*q*q*l),"forward singleton bound");}
  }
  out.push({source:a.map(i=>modes[i]),target:b.map(i=>modes[i]),forward:[ip,jx],
            inverseMethod:mode,positiveCoefficients:signs.length,minCoefficient:min(signs),conditionRatioUpper:[1989n,2000n]});
 }
 return out;
}


function finiteNearTiedInverse(F,F1,I,I1,S,T,cones,hostile=false){
 const lt=([a,b],[c,d])=>a*d<b*c, div=([a,b],[c,d])=>Q(a*d,b*c), sq=([a,b])=>Q(a*a,b*b),
       minus=([a,b],[c,d])=>Q(a*d-b*c,b*d), minQ=(a,b)=>lt(a,b)?a:b,maxQ=(a,b)=>lt(a,b)?b:a,
       sumQ=a=>a.reduce(add,[0n,1n]), zero=[0n,1n],one=[1n,1n], modes=[-1,0,1],pairs=[[0,1],[0,2],[1,2]],
       ix=(G,k)=>G.filter(z=>z.eps===k).flatMap(z=>z.ix),
       cmp=(x,y)=>Array.isArray(x)?Array.isArray(y)&&x.length===y.length&&x.every((z,j)=>cmp(z,y[j])):x===y;
 const A=inverseModeMoments(I,T,S),B=inverseModeMoments(I1,T,S);
 if(hostile){
  for(const [x,M] of [[A,I],[B,I1]]){
   const y=inverseModeAdjointMoments(M,T,S);
   for(const k of ["h","t","d"])ok(cmp(x[k],y[k]),"finite inverse adjoint mismatch");
  }
 }
 const caps=[[3075,2795,0],[2460,3210,2035],[1880,2175,2380]], gden=[...S,...T].reduce((d,z)=>d*z.d/gcd(d,z.d),1n), fc=[];
 for(const a of modes){const row=[];for(const b of modes){
  const c=cones.forward.find(x=>x.key===a+'/'+b);
  if(c.zero){row.push({upper:zero});continue;}
  if(!c.same&&!hostile){row.push(c.upper);continue;}
  let SU=S.filter(z=>z.eps===a),TV=T.filter(z=>z.eps===b),u=SU.flatMap(z=>z.ix),v=TV.flatMap(z=>z.ix),M=F1;
  if(hostile){[SU,TV]=[TV,SU];[u,v]=[v,u];M=F1[0].map((_,j)=>F1.map(r=>r[j]));}
  const n=Math.max(u.length,v.length);
  const rec=U=>{let k=0;const g=U.map(z=>({...z,eps:0,ix:z.ix.map(()=>k++),
   H:hostile?z.adj.map(r=>r.map(x=>x*(gden/z.d))):z.H}));
   while(k<n)g.push({eps:0,ix:[k++],H:[[5n]],d:5n,adj:[[1n]]});return g;};
  const W=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i<u.length&&j<v.length?M[u[i]][v[j]]:0n));
  row.push(forwardCertificate(W,rec(SU),rec(TV),BigInt(caps[a+1][b+1]),0n,[1n,1n]));
 }fc.push(row);}
 const Fsq=fc.map(r=>r.map(x=>sq(x.upper))),Isq=B.h.map(r=>r.map(x=>Q(x,B.d)));
 const Fl=modes.map(i=>modes.map(j=>cones.forward.find(z=>z.key===i+'/'+j).lower?.map(a=>a.lower).reduce(maxQ)??zero)),
       Il=modes.map(i=>modes.map(j=>cones.inverse.find(z=>z.key===i+'/'+j).lower.map(a=>a.lower).reduce(maxQ)));
 const multiply=(a,b)=>a.reduce((r,x,i)=>(b.forEach((y,j)=>r[i+j]+=x*y),r),Array(a.length+b.length-1).fill(0n)),
       sub=(a,b)=>a.map((x,i)=>x-b[i]),plus=(a,b)=>a.map((x,i)=>x+b[i]),scale=(k,a)=>a.map(x=>k*x),
       pow=(a,k)=>Array.from({length:k},()=>a).reduce(multiply,[1n]), allpos=p=>p.every(x=>x>0n);
 function limitInverse(a,b,c,range=null){
  const u=a.map(i=>b.map(j=>A.h[i][j])),v=a.map(i=>b.map(j=>B.h[i][j])),
        t=(W,i,j)=>[W.t[a[i]][a[j]][b[0]][b[0]],W.t[a[i]][a[j]][b[0]][b[1]]+W.t[a[i]][a[j]][b[1]][b[0]],W.t[a[i]][a[j]][b[1]][b[1]]];
  const [N,D]=sq(c);
  if(a[0]===0){
   const p=[0,1].map(i=>sub(scale(N,t(A,i,i)),scale(D,multiply(u[i],v[i])))),
        q=sub(multiply(p[0],p[1]),scale(D*D,multiply(multiply(u[0],u[1]),t(B,0,1))));
   function restrict(P){if(range===null)return P;
    return P.map((z,k)=>scale(z,multiply(pow([range,1n],P.length-1-k),pow([1n,range],k)))).reduce(plus);}
   ok([...p,q].every(P=>allpos(restrict(P))),"sharpened inverse row-star certificate failed");
  }else{
   const p=t(A,0,0).concat(plus(t(A,0,1),t(A,1,0)),t(A,1,1)),
         q=multiply(u[0],v[0]).concat(plus(multiply(u[0],v[1]),multiply(u[1],v[0])),multiply(u[1],v[1]));
   ok(allpos(sub(scale(N,p),scale(D,q))),"sharpened inverse whole-moment certificate failed");
  }
 }
 const d0=[25n,200n,1000n,400n,800n,250n,60n,70n,10n],rI=[938n,945n,945n,936n,945n,945n,936n,936n,796n];
 const ret=[];
 for(const a of pairs)for(const b of pairs){
  const p=[0,1,2].find(i=>!b.includes(i)),x=[0,1,2].find(i=>!a.includes(i)),L=cones.forward.find(z=>z.key===modes[p]+'/'+modes[x]),k=ret.length;
  const iP=sumQ(a.map(i=>div(Isq[i][p],b.map(j=>Il[i][j]).reduce(maxQ)))),
        iX=sumQ(b.map(j=>div(Isq[x][j],a.map(i=>Il[i][j]).reduce(maxQ)))),
        iB=div(Isq[x][p],a.flatMap(i=>b.map(j=>Il[i][j])).reduce(maxQ));
  let f0=zero,fP=zero,fX=zero,fB=zero,split=[];
  if(!L.zero){
   const l=Fl[p][x];
   f0=L.same?one:div(Fsq[p][x],l);
   fP=div(sumQ(b.map(i=>Fsq[i][x])),l);
   fX=div(sumQ(a.map(j=>Fsq[p][j])),l);
   fB=div(sumQ(b.flatMap(i=>a.map(j=>Fsq[i][j]))),l);
  }else{
   ok(p===0&&x===2&&same(p,x),"wrong absent finite forward leader");
   for(const i of b)ok(same(i,x),"finite fallback column star changed");
   for(const j of a)ok(same(p,j),"finite fallback row star changed");
   split=b.flatMap(i=>a.map(j=>[div(Fsq[i][j],Fl[p][j]),div(Fsq[i][j],Fl[i][x])]));
  }
  function same(i,j){const U=ix(S,modes[i]),V=ix(T,modes[j]);return U.every(p=>V.every(q=>F[p][q]===F1[p][q]&&(!L.zero||i!==0||j!==2||F[p][q]===0n)));}
  function envelope(eP,eX,c,R){
   const ab=mul(eP,eX), i2=add(sq(c),sumQ([mul(eP,iP),mul(eX,iX),mul(ab,iB)]));
   if(!L.zero){
    const f2=add(f0,sumQ([mul(eP,fP),mul(eX,fX),mul(ab,fB)]));
    ok(lt(mul(i2,f2),sq(R)),"finite regular condition bound failed");
    return {i2,f2};
   }
   const q=sumQ(split.map(([u,v])=>minQ(mul(eP,u),mul(eX,v)))),
         r=minus(minus(div(sq(R),i2),one),q);
   ok(r[0]>0n&&lt(mul([4n,1n],q),sq(r)),"finite crossed-star condition bound failed");
   return {i2,forwardCorrectionSq:q};
  }
  const c=Q(rI[k],1000n),e=[1n,d0[k]], R=[499n,500n];
  limitInverse(a,b,c);
  let widened=null;
  if(L.zero){const c0=[411n,500n],q=10n**30n, u=[1n,100n],r=[97n,100n];
   limitInverse(a,b,c0,q);
   widened={targetRatioLow:[1n,q],targetRatioHigh:[q,1n],suppressedCap:u,ratioUpper:r,receipt:envelope(u,u,c0,r)};
  }
  ret.push({inverseSource:a.map(i=>modes[i]),inverseTarget:b.map(i=>modes[i]),suppressedCap:e,ratioUpper:R,
   receipt:envelope(e,e,c,R),uniform001:envelope([1n,1000n],[1n,1000n],c,R),widened});
 }
 return {cases:ret,forwardCaps:fc};
}

function main(files,modified=false){
 ok(10n*l**5n<d**5n&&10n*h**5n>d**5n,"invalid bracket");
 const R=quarter(...files), F=R.F,I=exactInverse(F), S=groups(R.P,R.shape),T=groups(R.X,R.shape);
 ok(R.P[0][7].every((x,k)=>x===+(k===17))&&R.X[6][23].every((x,k)=>x===+(k===31)),"wrong witness raw axes");
 const f=receipt(F,S,T,7),g=receipt(I,T,S,127);
 const out={certificate:{trail:R.trail,checks:R.checks,live:R.live,peak:R.peak},scaleBounds:["6309/10000","6310/10000"],forward:f,inverse:g};
 for(const [z,HSlo,HShi,OpLo] of [[f,164n,165n,26n],[g,816n*10n**20n,817n*10n**20n,25n*10n**21n]]){
  z.HSSqBounds=[endpoint(z.HS,false),endpoint(z.HS,true)];
  z.witnessSqLower=endpoint(z.lower,false);
  const [[a,b],[c,d]]=z.HSSqBounds,[x,y]=z.witnessSqLower;
  ok(a>HSlo**2n*b&&c<HShi**2n*d&&x>OpLo**2n*y,"incorrect asserted norm bounds");
 }
 if(modified){
  const data=JSON.parse(files[4]), step=data.steps[1];
  ok(step.i===0&&JSON.stringify(step.sourceF)==='[[41,"1"]]','wrong source covector');
  const update=[[1,-2],[3,2],[4,1]].map(([i,c])=>[step.target[i][0],String(c),step.target[i][2]]);
  data.steps.push({before:'1',after:'1',multiply:'1',i:step.i,sourceF:step.sourceF,target:update});
  const R1=quarter(...files.slice(0,4),JSON.stringify(data));
  ok(['P','X','shape'].every(k=>JSON.stringify(R[k])===JSON.stringify(R1[k])),'endpoint bases changed');
  ok(R1.trail.at(-1).join()===R.trail.at(-1).join(),'sector determinants changed');
  let changed=0;
  for(let i=0;i<456;i++)for(let j=0;j<456;j++){
    const delta=R1.F[i][j]-F[i][j];
    ok(delta>=-2n&&delta<=2n,'update too large'); if(delta)changed++;
  }
  ok(changed===35,'wrong primitive-coordinate update count');
  const I1=exactInverse(R1.F),g1=receipt(I1,T,S,127), b=g.lower, c=g1.lower;
  for(const i of [1,2,3])ok(8n*c[i][0]*b[i][1]<7n*b[i][0]*c[i][1],'uniform witness reduction failed');
  const bl=endpoint(b,false),bh=endpoint(b,true),cl=endpoint(c,false),ch=endpoint(c,true);
  ok(1000n*cl[0]*bh[1]>725n*bh[0]*cl[1]&&1000n*ch[0]*bl[1]<726n*bl[0]*ch[1],'balanced witness bracket failed');
  out.modified={trail:R1.trail,changed,checks:R1.checks,live:R1.live,peak:R1.peak,oldWitnessSq:b,newWitnessSq:c,ratioSq:['725/1000','726/1000']};
  const gramAtOne=(input,groups)=>{
    const output=Array(input.length).fill(0n);
    for(const z of groups)for(const [i,t] of z.ix.entries())
      output[t]=sum(z.ix.map((s,j)=>input[s]*z.H[j][i]));
    return output;
  };
  const seed=gramAtOne(I[127],S), y=I.map(row=>dot(row,seed));
  const D=T.reduce((p,b)=>p*b.d/gcd(p,b.d),1n), x=Array(456).fill(0n);
  for(const z of T)for(const [j,t] of z.ix.entries())
    x[t]=sum(z.ix.map((k,i)=>y[k]*z.adj[i][j]))*(D/z.d);
  const inverseImage=input=>I[0].map((_,j)=>sum(input.map((v,k)=>v*I[k][j])));
  const form=(input,groups)=>{
    const a=poly();
    for(const z of groups){
      const q=z.ix.map(i=>input[i]), k=sum(q.map((w,j)=>w*dot(z.H[j],q)));
      ok(k>=0n,'negative Gram block');
      a[z.eps+2][0]+=k;
    }
    return a;
  };
  const [p,q]=endpoint(form(inverseImage(x),S),false);
  const [r,s]=endpoint(form(x,T),true), [u,v]=endpoint(g1.HS,true);
  ok(r>0n&&p*s>(740n*10n**20n)**2n*q*r&&u<(668n*10n**20n)**2n*v,'operator separation failed');
  const sparse=Array(456).fill(0n);
  for(const [k,n] of [[54,2],[55,2],[90,1],[122,-1],[123,1],[124,-1],[127,2],[156,-1],
                      [159,1],[160,1],[163,-2],[212,-1],[215,2],[244,1],[246,-1],[247,-2]])
    sparse[k]=BigInt(n);
  const [j,k]=endpoint(form(inverseImage(sparse),S),false);
  const [l,m]=endpoint(form(sparse,T),true);
  ok(l>0n&&j*m>(688n*10n**20n)**2n*k*l,'sparse witness separation failed');
  out.modified.forwardNorms=[forwardCertificate(F,S,T,4992n,4991n),forwardCertificate(R1.F,S,T,4998n,4997n)];
  out.modified.operatorSeparation={
    oldInverseLower:'7.4e22',newInverseUpper:'6.68e22',
    oldQuotientLower:Q(p*s,q*r),newHSSqUpper:[u,v],sparseQuotientLower:Q(j*m,k*l)
  };
  out.modified.metricInterval=metricInterval(F,R1.F,I,S,T,g1,x,form);
  out.modified.largeScale=largeScaleLimit(F,R1.F,I,I1,S,T,g.HS[4],g1.HS[4]);
  out.modified.largeTail=extendLargeScale(F,R1.F,I,S,T,g1,out.modified.largeScale,out.modified.metricInterval);
  out.modified.positiveScales=completePositiveScales(F,R1.F,I,S,T,g1,out.modified.metricInterval,out.modified.largeTail);
  out.modified.independentSector=independentSector(F,R1.F,I,I1,S,T,g1);
  out.modified.separatedCones=verifySeparatedCones(F,R1.F,I,I1,S,T,receipt(R1.F,S,T,7),g1);
  out.modified.finiteNearTiedInverse=finiteNearTiedInverse(F,R1.F,I,I1,S,T,out.modified.separatedCones);
  out.modified.inverseTiedRectangles=certifyInverseTiedRectangles(F,R1.F,I,I1,S,T,out.modified.separatedCones);
  out.modified.forwardTiedRectangles=certifyForwardTiedRectangles(F,R1.F,S,T,out.modified.separatedCones);
  out.modified.tiedModes=certifyTiedStars(F,R1.F,I,I1,S,T);
  out.modified.smallScale=[smallScaleLimit(F,R1.F,I,I1,S,T,g.HS[0],g1.HS[0]),smallScaleLimit(F,R1.F,I,I1,S,T,g.HS[0],g1.HS[0],360)];
 }
 return out;
}
if(require.main===module){
 const paths=process.argv.slice(2), modified=paths[0]==='--paired-witness-step';
 if(modified)paths.shift();
 ok(paths.length===pins.length,"usage: node this.js complementary.js integral.js exceptional.js clean.js complementary.json");
 const files=paths.map((path,i)=>{
  const raw=fs.readFileSync(path), hash=createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
  ok(hash===pins[i],"incorrect pinned blob "+path);return raw.toString("utf8");
 });
 console.log(JSON.stringify(main(files,modified),(_,x)=>typeof x==="bigint"?String(x):x,2));
}
