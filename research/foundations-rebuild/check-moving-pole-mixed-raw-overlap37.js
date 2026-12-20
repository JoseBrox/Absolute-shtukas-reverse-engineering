#!/usr/bin/env node
"use strict";
// Usage: node check-moving-pole-mixed-raw-overlap.js POLE36-replay.js native-intrinsic-comparison-directory
const fs=require("node:fs"),crypto=require("node:crypto");
const upstream=fs.readFileSync(process.argv[2]);
if(crypto.createHash("sha256").update(upstream).digest("hex")!=="8e5e6b8eaed5684786a5332158bbe6e7a49b987a6ab4ab60fc49a7f4baff6b2c")throw Error("wrong POLE36 source pin");
const args={argv:[null,null,process.argv[3]||"."]};
function replaceExactly(s,a,b){
 if(s.split(a).length!==2)throw Error("absent or ambiguous source "+a);
 return s.replace(a,b);
}
let src=String(upstream);
src=replaceExactly(src,"return {X,Y,receipt:{",
 "return {X:{...X,R:A1,Rold:A0},Y:{...Y,R:B1,Rold:B0,stale:assemble(Y,true,X.order)},receipt:{");
src=replaceExactly(src,"'return {result:pole.receipt,pp:ppReceipts};',",
 "'captureMoving(pole.X,pole.Y,pole.receipt);return {result:pole.receipt,pp:ppReceipts};',");
const start='new Function("require","process","console",poleWork36(injectK(inject(files["max11-k-prime-seven-four-copy-repair.js"]))))(require,process,{log:s=>out.push(s)});';
const hooked=[
 'let inner=poleWork36(injectK(inject(files["max11-k-prime-seven-four-copy-repair.js"])));',
 'inner=replaceExactly(inner,\x27new Function("E","D","data","OW",code+work)\x27,\x27new Function("E","D","data","OW","captureMoving",code+work)\x27);',
 'inner=replaceExactly(inner,\x27JSON.parse(read("eight-donor-complementary-transpose.json")),OW\\n);\x27,\x27JSON.parse(read("eight-donor-complementary-transpose.json")),OW,captureMoving\\n);\x27);',
 'new Function("require","process","console","captureMoving",inner)(require,process,{log:s=>out.push(s)},captureMoving);'
].join("\n");
src=replaceExactly(src,start,hooked);
let raw;
new Function("require","process","console","captureMoving","replaceExactly",src)(require,args,{log:()=>{}},
 (X,Y,receipt)=>{raw=[X,Y].map(A=>({F:A.F,H:A.O.H,pole:A.O.pole,D:A.D,raw:A.raw,P:A.P,R:A.R,Rold:A.Rold,stale:A.stale,axis:A.axis,order:A.order,K:{f:A.K.f,BA:A.K.BA,BB:A.K.BB,kClosure:A.K.kClosure,frames:A.K.frames}}));},
 replaceExactly);
if(!raw||raw.length!==2)throw Error("missing the two independently solved moving-pole endpoints");



function movedMixed37(given){
 const ck=(ok,msg)=>{if(!ok)throw Error(msg);};
 const N=181,seq=n=>Array.from({length:n},(_,i)=>i),Z=n=>Array(n).fill(0n);
 const e=(n,i)=>seq(n).map(j=>BigInt(i===j)),I=n=>seq(n).map(i=>e(n,i));
 const ip=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),plus=(a,b,c=1n)=>a.map((x,i)=>x+c*b[i]);
 const eq=(r,s)=>r.length===s.length&&r.every((v,i)=>v===s[i]),ZZ=r=>r.every(x=>x===0n);
 const tr=M=>M[0].map((_,i)=>M.map(r=>r[i])),abs=x=>x<0n?-x:x;
 const pwr=(p,d)=>p**BigInt(d),mod=(x,m)=>(x%m+m)%m;
 function echelon(A,q,track=false){
  const n=A.length,M=A.map(r=>r.slice()),F=track?I(n):null,piv=[];
  const ax=(i,j,c)=>{if(c){M[i]=plus(M[i],M[j],c);if(F)F[i]=plus(F[i],F[j],c);}};
  const sw=(i,j)=>{if(i!==j){[M[i],M[j]]=[M[j],M[i]];if(F)[F[i],F[j]]=[F[j],F[i]];}};
  for(let j=0,k=0;j<q&&k<n;j++){
   const h=M.findIndex((r,i)=>i>=k&&r[j]!==0n);if(h<0)continue;sw(k,h);
   for(let i=k+1;i<n;i++)while(M[i][j]){ax(k,i,-M[k][j]/M[i][j]);sw(i,k);}
   if(M[k][j]<0n){M[k]=M[k].map(a=>-a);if(F)F[k]=F[k].map(a=>-a);}
   piv.push(j);k++;
  }
  ck(M.slice(piv.length).every(ZZ),'integer Hermite residual');
  return {r:M.slice(0,piv.length),piv,L:F?F.slice(0,piv.length):[],K:F?F.slice(piv.length):[]};
 }
 function coords(H,u){
  const r=u.slice(), ans=Z(H.r.length);
  for(let i=0;i<ans.length;i++){
   const j=H.piv[i],v=H.r[i][j];ck(r[j]%v===0n,'nonintegral lattice coordinate');
   const a=ans[i]=r[j]/v;
   if(a)for(let k=j;k<r.length;k++)r[k]-=a*H.r[i][k];
  }
  ck(ZZ(r),'outside stated integer span');return ans;
 }
 const nullRows=(A,n)=>echelon(A,n,true).K;
 const ind=H=>H.piv.reduce((z,j,i)=>z*H.r[i][j],1n);
 function inv(x,q){
  let a=q,b=mod(x,q),u=0n,v=1n;while(b){let z=a/b;[a,b]=[b,a-z*b];[u,v]=[v,u-z*v];}
  ck(a===1n,'nonunit division attempted');return mod(u,q);
 }
 function val(x,p,h){if(!x)return h;let a=0;while(a<h&&x%p===0n){x/=p;a++;}return a;}
 function spanMod(A,p,h){
  const q=pwr(p,h),M=A.map(r=>r.map(x=>mod(x,q))),n=M.length,m=M[0].length,cols=seq(m),piv=[];
  for(let i=0;i<Math.min(n,m);i++){
   let x=-1,y=-1,b=h;
   scan:for(let j=i;j<n;j++)for(let k=i;k<m;k++){
    const v=val(M[j][k],p,h);if(v<b){b=v;x=j;y=k;if(v===0)break scan;}
   }
   if(b===h)break;
   [M[x],M[i]]=[M[i],M[x]];
   if(y!==i){for(const r of M)[r[y],r[i]]=[r[i],r[y]];[cols[y],cols[i]]=[cols[i],cols[y]];}
   const d=pwr(p,b),u=inv(M[i][i]/d,q);
   for(let j=i;j<m;j++)M[i][j]=mod(u*M[i][j],q);
   for(let j=i+1;j<n;j++)if(M[j][i]){
    let c=M[j][i]/d;for(let k=i;k<m;k++)M[j][k]=mod(M[j][k]-c*M[i][k],q);
   }
   piv.push(d);
  }
  return {length:piv.reduce((r,x)=>r+h-val(x,p,h),0),yes(U){
   const r=cols.map(j=>mod(U[j],q));
   for(let i=0;i<piv.length;i++){
    const d=piv[i];if(r[i]%d)return false;const a=r[i]/d;
    if(a)for(let k=i;k<m;k++)r[k]=mod(r[k]-a*M[i][k],q);
   }
   return ZZ(r);
  }};
 }
 const maskNames=[1,2,4,8], form=(F,i)=>F.reduce((s,x,j)=>s^((i&maskNames[j])?x:0),0);
 const A=given[0],B=given[1];
 function relative(A,B){
  const f=Z(16);for(let i=0;i<16;i++)f[form(A.F,i)]=form(B.F,i);
  ck(f[A.pole]===B.pole&&new Set(f).size===16,'actual physical pole arrow');
  const g=seq(64).map(i=>8*B.H.indexOf(f[A.H[i>>3]])+B.H.indexOf(f[A.H[i&7]]));
  ck(new Set(g).size===64&&g.every(i=>i>=0&&i<64),'whole horizontal words');
  const push=r=>{let v=Z(64);r.forEach((x,i)=>v[g[i]]=x);return v;};
  for(const name of ['x','u3','f3','phi','A83','A91','A95','b'])ck(eq(push(A.P[name]),B.P[name]),'literal physical port '+name);
  for(const name of ['obs','z2'])ck(A.P[name].every((r,i)=>eq(push(r),B.P[name][i])),'literal differential probe arrow');
  for(const [C,D] of [[A,B],[B,A]]){
   const h=C===A?push:r=>g.map(j=>r[j]), H=echelon(D.raw,64);
   C.raw.map(h).forEach(r=>coords(H,r));
  }
  return {f,g,push};
 }
 const arrow=relative(A,B),back=relative(B,A);
 ck(eq(maskNames.map(i=>arrow.f[i]),[8,4,2,1])&&A.axis.join()==='83,67'&&B.axis.join()==='80,64','new pole and actual K reader indices');
 const Kc=echelon(B.K.kClosure,96);
 for(const i of [67,83])coords(Kc,e(96,i));
 ck(ip(B.K.f,e(96,64))===1n&&ip(A.K.f,e(96,64))===0n,'literal stale normalized K port');
 function at(A,x,j){return x.slice(75+16*j,91+16*j);}
 function read(A,u,j){return seq(3).map(k=>ip(at(A,u,j),A.df.map(r=>r[k])));}
 function calibrate(X){
  const A=X.raw,D=X.D,H=X.R, RR=echelon(A,64), V=nullRows(tr(D),16), RR2=echelon(V,64);
  ck(RR.r.length===48&&RR2.r.length===48&&D.length===16&&echelon(D,64).r.length===16&&A.every(r=>D.every(u=>ip(u,r)===0n)),'integer raw equations');
  ck(ind(echelon(tr(D),16))===1n,'primitive free reader');
  const finiteIndex=ind(echelon(RR.r.map(u=>coords(RR2,u)),48));
  ck(finiteIndex===4n&&spanMod(A,2n,1).length===46,'independent raw Smith: 1^46,2,2');
  const a=X.P.A83,b=X.P.A91, f=X.P.f3;
  const df=D.map(x=>{
    const f0=ip(x,f),r=ip(x,a),s=ip(x,b);
    ck(r%2n===0n&&s%2n===0n&&ip(x,X.P.A95)===-2n*f0&&ip(x,X.P.b)===2n*f0&&ip(x,X.P.phi)===0n,'literal stable half ports');
    return [f0,r/2n,s/2n];
  });
  ck(ind(echelon(df,3))===1n&&echelon(df,3).r.length===3,'marked free map is primitive');
  for(let i=0;i<2;i++){
   const z=X.P.z2[i];
   ck(A.every(r=>ip(r,z)%2n===0n)&&X.P.obs.every((u,j)=>ip(u,z)===-BigInt(i===j))&&D.every(r=>X.P.obs.every(d=>ip(r,d)===0n)),'full raw tester and stable probe');
   ck([f,a,b,X.P.A95,X.P.b,X.P.phi,...X.K.BA,...X.K.BB].every(r=>ip(z,r)===0n),'actual dyadic differential outside return');
  }
  for(const [slot,count] of [[0,3],[1,1],[2,1],[3,1],[4,1],[5,1]]){
   const ker=nullRows(df.map(r=>r.slice(0,count)),count);
   ck(ker.length===16-count,'supported mark radical dimension');
   const cols=tr(H.slice(75+16*slot,91+16*slot));
   ck(ker.every(v=>cols.every(r=>ip(v,r)===0n)),'supported radical fails on actual return');
  }
  ck(H.every((r,i)=>r.every((v,j)=>v===-H[j][i])),'actual signed return');
  const M=echelon(H,N,true);
  ck(M.r.length===16&&M.K.length===165&&ind(echelon(tr(M.r),16))===1n,'rebuilt full return primitive rank16');
  X.df=df;X.out=H.map(r=>coords(M,r));
  const projecting=M.K.map(row=>({u:read(X,row,0),fs:seq(6).map(j=>read(X,row,j)[0])}));
  const r=projecting.find(r=>r.u[1]!==0n);
  ck(r&&r.fs.every(x=>x%(2n*r.u[1])===0n),'could not recover actual kernel slope');
  const y=r.fs.map(x=>x/(2n*r.u[1]));
  ck(projecting.every(r=>r.u[1]%7n===0n&&r.fs.every((x,j)=>x===2n*y[j]*r.u[1])),'actual projected kernel slope');
  const ker=echelon(projecting.map(r=>[r.u[1]/7n,r.u[2]]),2);
  ck(ker.r.length===2&&ind(ker)===1n,'projected kernel not attained integrally');
  X.y=y;
  return {integralRawRank:48,rawIndex:String(finiteIndex),twoRank:46,statedKernelRank:165,projected:y.map(String)};
 }
 const endpoint=[calibrate(A),calibrate(B)],y=A.y;
 ck(eq(y,B.y)&&eq(y,[2n,9n,-37n,17n,-7n,83n]),'actual independent marked kernels differ');
 const c=[7n,...y.slice(1).map(z=>14n*z)];
 function options(){return {x:Z(N),bits:Z(12)};}
 function pureF(A,V,j,a){
  const i=A.df.findIndex(d=>d[0]===1n||d[0]===-1n);
  ck(i>=0,'raw primitive f3 witness');
  V.x[75+16*j+i]=a*A.df[i][0];
 }
 function matrix(L,R,p,h,k,J,edge){
  const H=Math.max(h,k),N0=64*J.length,N1=56, rows=[];
  for(const [s,X,d] of [[0,L,h],[1,R,k]]){
   const sc=pwr(p,H-d),sign=s===0?1n:-1n;
   const bind=(row,j,r)=>{
    if(s===0)r=edge.push(r);
    for(let i=0;i<J.length;i++)if(J[i][0]===j){
     const f=sign*pwr(p,H-J[i][1]);for(let t=0;t<64;t++)row[64*i+t]=f*r[t];
    }
   };
   for(let i=0;i<N;i++){
    const r=Z(N0+N1);
    for(let j=0;j<16;j++)r[N0+28*s+j]=sc*X.out[i][j];
    if(i>=75&&i<171)bind(r,Math.floor((i-75)/16),X.D[(i-75)%16]);
    rows.push(r);
   }
   if(p===2n)for(let j=0;j<6;j++)for(let i=0;i<2;i++){
    const r=Z(N0+N1);
    r[N0+28*s+16+2*j+i]=-pwr(p,H-1);bind(r,j,X.P.z2[i].map(x=>pwr(p,d-1)*x));
    rows.push(r);
   }
  }
  const whole=spanMod(rows,p,H),hidden=N0?spanMod(rows.map(r=>r.slice(0,N0)),p,H):{length:0};
  function result(X,V,d){
   const r=Z(28),sc=pwr(p,H-d);
   for(let i=0;i<N;i++)if(V.x[i])for(let j=0;j<16;j++)r[j]+=sc*V.x[i]*X.out[i][j];
   if(p===2n)for(let j=0;j<12;j++)r[16+j]=pwr(p,H-1)*V.bits[j];
   return r;
  }
  return {len:whole.length-hidden.length,yes:(V,W)=>whole.yes(Z(N0).concat(result(L,V,h),result(R,W,k)))};
 }
 function gauge(L,R,p,h,k,J,V,W){
  let lift=0n,m=0;
  for(const [j,l] of J){
   const q=pwr(p,l);
   if(p===2n)for(let i=0;i<2;i++)if(mod(pwr(p,h-1)*V.bits[2*j+i]-pwr(p,k-1)*W.bits[2*j+i],q))return false;
   const u=read(L,V.x,j),v=read(R,W.x,j),w=c[j],s=val(w,p,l),g=pwr(p,s),ell=l-s;
   if(j===0&&mod((u[0]-4n*u[1])-(v[0]-4n*v[1]),q))return false;
   const b=mod(j===0?v[1]-u[1]:v[0]-u[0],q);if(b%g)return false;
   if(ell){const q=pwr(p,ell),r=mod(b/g*inv(w/g,q),q);
    if(mod(lift-r,pwr(p,Math.min(m,ell))))return false;
    if(ell>m){m=ell;lift=r;}
   }
  }
  return true;
 }
 function count(p,h,k,J){
  const loss=J.reduce((z,[j,l])=>z+l*(j===0?2:1),0);
  const gain=Math.max(0,...J.map(([j,l])=>l-val(c[j],p,l)));
  return 16*(h+k)-loss+gain+(p===2n?24-2*J.filter(([j,l])=>l===Math.min(h,k)).length:0);
 }
 const trials={cardinalities:0,membership:0,patchPositive:0,patchNegative:0,radicalTrials:0};
 let seed=0x9b2df805;
 function rand(k){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return BigInt((seed>>>0)%k);}
 for(const [L,R,T] of [[A,B,arrow],[B,A,back]])for(const p of [2n,5n,7n])for(const [h,k] of [[3,2],[2,4],[4,3]]){
  const m=Math.min(h,k);
  for(const J of [[[1,m],[4,m-1]],[[0,m],[1,m-1]],[[0,m-1],[4,m]],[[0,m],[1,m-1],[4,m-1]]]){
   const M=matrix(L,R,p,h,k,J,T);
   ck(M.len===count(p,h,k,J),'actual mixed raw output length');
   trials.cardinalities++;
   for(let t=0;t<8;t++){
    const U=options(),V=options();
    if(t%2)for(const [j] of J){pureF(L,U,j,rand(90));pureF(R,V,j,rand(90));}
    if(t>=3)for(const [j] of J)if(t%3===0){U.x[75+16*j+7]=rand(8);V.x[75+16*j+2]=rand(8);}
    if(p===2n&&t>=3){trials.radicalTrials++;for(const [j] of J)for(let k=0;k<2;k++){U.bits[2*j+k]=rand(2);V.bits[2*j+k]=rand(2);}}
    const h0=M.yes(U,V);ck(h0===gauge(L,R,p,h,k,J,U,V),'actual raw overlap vs independent gauge');
    trials.membership++;if(h0)trials.patchPositive++;else trials.patchNegative++;
   }
  }
 }
 function test(p,h,k,J,U,V){const r=matrix(A,B,p,h,k,J,arrow).yes(U,V);ck(r===gauge(A,B,p,h,k,J,U,V),'hostile raw criterion');return r;}
 const U7=options(),V7=options();pureF(A,U7,1,7n);
 ck(test(7n,4,3,[[1,3],[4,2]],U7,V7)&&!test(7n,4,3,[[1,3],[4,3]],U7,V7)&&test(7n,4,3,[[1,3]],U7,V7)&&test(7n,4,3,[[4,3]],U7,V7),'7 mixed-clock obstruction and marginals');
 const U2=options(),V2=options();U2.bits[0]=1n;V2.bits[0]=1n;
 ck(test(2n,3,2,[[0,1]],U2,V2)&&!test(2n,3,2,[[0,2]],U2,V2),'actual fresh shallow bit control');
 V2.bits[0]=0n;ck(test(2n,3,2,[[0,2]],U2,V2),'deep top bit remained free');
 const stale=spanMod(B.stale,7n,1);
 ck(stale.length===14,'stale K repair did not retain the 7 defect');

 const m=echelon(B.df,3,true), xw=coords(m,[0n,1n,0n]);
 const dw=Z(16);for(let i=0;i<xw.length;i++)for(let j=0;j<dw.length;j++)dw[j]+=xw[i]*m.L[i][j];
 const cov=Z(N);for(let i=0;i<16;i++)cov[75+i]=dw[i];
 const missed=173,kcopy=1,kaxis=B.axis[0];
 ck(eq(read(B,cov,0),[0n,1n,0n])&&B.stale.every(r=>ip(r,cov)===0n),'actual supported dual stale-annihilator');

 const dualWord=Z(64);
 for(let i=0;i<16;i++)for(let j=0;j<64;j++)dualWord[j]+=dw[i]*B.D[i][j];
 const dwant=[[13,-1],[29,-1],[40,1],[41,-1],[43,-1],[45,-2],[47,-1],[61,-1]].reduce((r,[i,x])=>(r[i]=BigInt(x),r),Z(64));
 ck(eq(dualWord,dwant)&&B.raw.every(r=>ip(r,dualWord)===0n),'explicit moved supported dual word');
 const detecting=ip(B.R[missed],cov);

 ck(detecting===344n&&detecting%7n===1n&&!stale.yes(B.R[missed]),'actual named missing K return unit at 7');
 const U=options(),V=options();V.x[missed]=1n;
 ck(test(7n,4,3,[[0,1],[1,3],[4,2]],U,V),'literal K witness should share zero OR3 words at all selected clocks');
 ck(kaxis===80&&A.axis[0]===83&&B.K.kClosure.every(r=>!ip(r,e(96,kaxis))),'fresh integral K reader witness');
 // An explicit common CRT raw pair. Source: a 2-adic deep bit and no
 // 7-adic raw reader. Target: the corrected named K reading and no 2-bit.
 const qS=8n*2401n,qT=4n*343n,sA=4n*2401n,sB=344n;
 const rawA=A.P.z2[0].map(x=>sA*x);
 ck(sA%8n===4n&&sA%2401n===0n&&sB%4n===0n&&sB%343n===1n,'mixed modulus CRT amplitudes');
 ck(A.raw.every(r=>ip(r,rawA)%qS===0n)&&ip(A.P.obs[0],rawA)%8n===-4n&&ip(A.P.obs[1],rawA)===0n,'source actual composite dynamic witness');
 ck(arrow.push(rawA).every(x=>x%(4n*7n)===0n),'composite receiver-zero common clock');
 ck(test(2n,3,2,[[0,2],[4,1]],U2,V2),'actual 2-component of composite sharing');
 ck(B.R[missed].map(x=>sB*x).every((x,j)=>x%4n===0n&&(x-B.R[missed][j])%343n===0n),'target actual composite return');
 const freshStale=A.P.z2.map(r=>B.raw.findIndex(v=>ip(r,v)%2n!==0n));
 ck(freshStale.every(i=>i>=0)&&A.P.z2.every(r=>B.P.obs.every(v=>!ip(r,v))),'literal stale detector negative control');
 return {endpoint,trials,hostile:{raisedOnlyClockFails:true,marginalsPass:true,deepProbeSurvives:true,
  staleKRow:missed,Kcopy:kcopy,KrawAxis:kaxis,originalRawAxis:A.axis[(missed-171)%2],staleMod7Rank:14,dualDetection:String(detecting),dualWord:dualWord.flatMap((v,i)=>v?[[i,String(v)]]:[]),composite:{source:String(qS),target:String(qT),rawSourceFactor:String(sA),KTargetFactor:String(sB),clockModuli:[28,343,98]},
  staleDetectors:freshStale,staleAt:freshStale.map((i,j)=>String(ip(B.raw[i],A.P.z2[j])))}};
}

console.log(JSON.stringify(movedMixed37(raw),null,2));
