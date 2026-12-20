"use strict";
// ENTRY33: receiver-preserving integer gauge and a held-out signed native coefficient.
// This executes only the independent UW32 named-target solve, not the native repaired q2.

function receiverSafe33(t,z,f,w,out,alt,modes,progress=()=>{}){
 const D=456, pre=modes.slice(0,12), alternate=[...pre,modes[13]],
   p=z.ord.map(t=>f.big(z.type(t,[3]))),
   offsets=p.map((_,i)=>p.slice(0,i).reduce((a,b)=>a+b.length,0)),
   pc=p.map((V,i)=>f.coords(V,w.n[i])),
   C0=p.flatMap((V,i)=>V.map(v=>out.Q2(w.one(i,v),alternate).flatMap((q,j)=>w.XC[j](q))));
 const coords=[[1,35],...[1,2,3,4,5,6].map(j=>[j,10])];
 function dstDual(g,k){
  const A=w.groups[g], y=w.n.map(w.zero), v=A.Xfirst.map(u=>u[k]);
  for(const [j,i]of A.slots.entries()){
   const c=v.slice(A.offs[j],A.offs[j]+w.B[i].length);
   y[w.pm[i]]=f.row(w.DC[i](c),w.X[w.pm[i]],w.n[w.pm[i]]);
  }
  return y;
 }
 const R=coords.map(([g,k])=>dstDual(g,k)), rhs=R.map(y=>y.flatMap((v,i)=>w.XC[i](v)));
 const M=f.tr(C0,D).map((v,i)=>[...v,...rhs.map(x=>x[i])]);
 let prev=1n;
 for(let k=0;k<D-1;k++){
  let h=M.findIndex((v,i)=>i>=k&&(v[k]===1n||v[k]===-1n));
  if(h<0)h=M.findIndex((v,i)=>i>=k&&v[k]);if(h<0)throw Error('singular baseline');
  if(h!==k)[M[h],M[k]]=[M[k],M[h]];
  const q=M[k][k];for(let i=k+1;i<D;i++){
   const x=M[i][k];if(!x&&q===prev)continue;
   for(let j=k+1;j<D+rhs.length;j++){
    const y=q*M[i][j]-x*M[k][j];if(y%prev)throw Error('gauge inverse Bareiss');M[i][j]=y/prev;
   }M[i][k]=0n;
  }
  prev=q;
 }
 const invRhs=rhs.map(()=>w.zero(D));
 for(let k=D-1;k>=0;k--)for(let h=0;h<rhs.length;h++){
  let r=M[k][D+h];for(let j=k+1;j<D;j++)r-=M[k][j]*invRhs[h][j];
  const d=M[k][k];if(r%d)throw Error('nonintegral graph gauge');invRhs[h][k]=r/d;
 }
 for(const[i,v]of invRhs.entries())if(f.row(v,C0,D).some((x,j)=>x!==rhs[i][j]))throw Error('wrong exact relative direction');
 const pl=invRhs.map(v=>p.map((P,i)=>f.row(v.slice(offsets[i],offsets[i]+P.length),P,w.n[i])));
 const measure=(V,[g,k])=>w.groups[g].slots.reduce((r,i,j)=>r+w.groups[g].proj(V[i],j)[k],0n);
 const rowR=pl.slice(1).map(V=>V[0][30]), rowS=pl.slice(1).map(V=>measure(V,coords[0]));
 if(pl[0][0][30])throw Error('left dual preimage not receiver-zero');
 const x0=pl[0], e33=w.one(0,w.unit(44,33)), e33Alpha=measure(e33,coords[0]);
 const rows=[rowR,rowS], A4=z.ord.map((_,i)=>f.big(z.type(z.ord[z.mate[i]],[4]))),
   A12=z.ord.map((_,i)=>f.big(z.type(z.ord[z.mate[i]],[12])));
 if(A12.some((B,i)=>B.some(b=>w.dot(b,x0[i]))))throw Error('shared inverse direction outside A12');
 for(const [i,B]of A4.entries())for(const b of B){
   const v=pl.slice(1).map(V=>w.dot(b,V[i]));if(v.some(Boolean))rows.push(v);
 }
 const kernels=f.annih(rows,6);
 const fwd=e=>w.sp(e).map(([j,x])=>[j,String(x)]), summary=o=>o.flatMap((v,i)=>v.some(Boolean)?[[i,fwd(v)]]:[]);
 const lefts=z.ord.map((_,i)=>f.big(z.type(z.ord[i],[3])));
 const sourceFunctional=coords.map(u=>lefts.flatMap((V,i)=>V.flatMap((v,j)=>{const a=measure(w.one(i,v),u);return a?[[i,j,fwd(v),String(a)]]:[];})));
 const heldRead=kernels.map(d=>String(d.reduce((r,x,j)=>r+x*R[j+1][7][41]*e33Alpha,0n)));
 return {rowR:fwd(rowR),rowS:fwd(rowS),otherRows:rows.slice(2).map(fwd),kernels:kernels.map(fwd),heldRead,
         e33Alpha:String(e33Alpha),sourceFunctional,invRhs:invRhs.map(fwd),rawDuals:R.map(summary),x0:summary(x0)};
}

function certify33(t,z,f,w,out,A,alt,modes,inv,progress=()=>{}){
 const d=[-16522n,-69007n,106029n,-1n,34708n,-24782n], N=456,
   alt0=[...modes.slice(0,12),modes[13]], coeffs=d.flatMap((x,k)=>x?[{i:1,j:k+1,support:k===0?[[10,35,-x]]:[[35,10,x]]}]:[]),
   z0=()=>w.n.map(w.zero), pair=(U,V)=>U.reduce((r,x,i)=>r+w.dot(x,V[w.pm[i]]),0n),
   add=(U,V,c=1n)=>U.map((v,i)=>w.add(v.slice(),V[i],c)),
   eq=(a,b)=>a.every((v,i)=>v.every((x,j)=>x===b[i][j])),
   nz=a=>a.some(v=>v.some(Boolean)),
   sum=(V,c)=>V.reduce((r,v,i)=>add(r,v,c[i]),z0()),
   unplain=V=>{const out=z0();for(const[i,x]of V)out[i]=w.raw(x,w.n[i]);return out;},
   show=V=>V.flatMap((q,i)=>q.some(Boolean)?[[i,w.sp(q).map(([k,x])=>[k,String(x)])]]:[]);
 const P=w.P.map(i=>f.big(z.type(i,[3]))),
   srcOff=P.map((_,i)=>P.slice(0,i).reduce((a,p)=>a+p.length,0)),
   rawP=v=>P.map((X,i)=>f.row(v.slice(srcOff[i],srcOff[i]+X.length),X,w.n[i])),
   pr=w.X.map((_,i)=>f.coords(P[i],w.n[i]));
 const dR=inv.rawDuals.map(unplain), Ys=dR[0], Yg=sum(dR.slice(1),d),
   rhs=inv.invRhs.map(v=>rawP(w.raw(v,N))), vA=rhs[0], uG=sum(rhs.slice(1),d);
 const Dq=V=>add(add(z0(),Yg,pair(V,Ys)),Ys,-pair(V,Yg));
 const Ng=V=>add(add(z0(),uG,pair(V,Ys)),vA,-pair(V,Yg));
 const Q0=V=>out.Q2(V,alt0), Qcustom=V=>out.Q2(V,[...alt0,...coeffs]);
 const proto=w.one(0,w.unit(44,33)), mateProto=w.one(3,w.unit(44,41));
 if(!eq(Q0(vA),Ys)||!eq(Q0(uG),Yg))throw Error('wrong graph inverse directions');
 if([pair(uG,Ys),pair(uG,Yg),pair(vA,Ys),pair(vA,Yg),uG[0][30],vA[0][30]].some(Boolean))throw Error('gauge not nil or receiver not fixed');
 if(pair(proto,Ys)!==1n||pair(proto,Yg)!==0n||pair(mateProto,Yg)!==1n||pair(mateProto,Ys)!==0n)throw Error('wrong anchored port coefficients');
 for(const [a,i] of coeffs.map(e=>[e,e.j])){
   const G=w.groups[a.i], R=w.groups[a.j], C=out.internals.prepare(G,R), [[p,q,x]]=a.support;
   const k=C.idx.get(p*C.N+q);if(k===undefined)throw Error('not a complementary phase coordinate');
   out.internals.equations(G,R,C,M=>{if((M.get(k)||0n)*x)throw Error('receiver-safe move violates homogeneous constraints');});
 }
 const Dfull=w.n.map((n,i)=>Array.from({length:n},(_,k)=>Dq(w.one(i,w.unit(n,k)))));
 let rawRows=0,mates0=0,carries=0,seenMarks=0,sourceRows=0,sourceFourth=0;
 for(const [i,n]of w.n.entries())for(let j=0;j<n;j++){
   const V=w.one(i,w.unit(n,j)),q=Dfull[i][j];rawRows++;
   if(!eq(Qcustom(V),add(Q0(V),q)))throw Error('raw graph difference vs cup formula');
   for(const h of [0,2])if(!eq(Dq(w.H(V,h)),w.H(q,h)))throw Error('loss of companion');
   if(nz(Dq(w.one(i,w.T0[i][j])))||nz(q.map((v,i)=>w.diff(v,f.row(v,w.T0[i],w.n[i])))))throw Error('not strict on X');
   for(const [k,d]of w.n.entries())for(let l=0;l<d;l++){
    mates0++;if(q[w.pm[k]][l]+Dfull[k][l][w.pm[i]][j])throw Error('wrong signed mate');
   }
 }
 progress('full signed strict shear');
 for(const l of w.K){
  const marks=w.P.map(i=>f.big(z.type(i,[l]))), dual=marks.map((_,i)=>marks[w.pm[i]].map(w.sp));
  for(const [i,V]of marks.entries())for(const v of V){
   const q=Dq(w.one(i,v));
   for(const [j,Y]of dual.entries()){
    carries+=Y.length;
    if(q[j].some(Boolean))for(const b of Y)if(b.reduce((r,[k,y])=>r+y*q[j][k],0n))throw Error('lost original carry');
   }
  }
 }
 for(const [i,A]of P.entries())for(const a of A){
  sourceRows++;const v=w.one(i,a);
  if(!eq(Q0(Ng(v)),Dq(v))||Ng(v)[0][30])throw Error('wrong typed comparison gauge');
  const h=w.H(v,2);h.forEach((v,i)=>pr[i](v));
  if(!eq(Ng(h),w.H(Ng(v),2)))throw Error('source q4 not carried by gauge');
  sourceFourth++;
 }
 for(let l=1;l<16;l++){
  const dual=w.P.map((_,i)=>f.big(z.type(w.P[w.pm[i]],[l])).map(w.sp));
  for(const [i,j]of z.ord.entries())for(const v of f.big(z.type(j,[3,l],true))){
   seenMarks++;const q=Ng(w.one(i,v));
   for(const [j,Y]of dual.entries())if(q[j].some(Boolean))for(const b of Y)if(b.reduce((r,[k,y])=>r+y*q[j][k],0n))throw Error('source gauge loses named mark');
  }
 }
 const named={U:0,W:0,I:0};
 for(const a of A){
  named[a.name]++;if(nz(Ng(w.one(a.i,w.raw(a.v,w.n[a.i])))))throw Error('source gauge moved fixed named domain');
 }
 let common=0;
 for(const [i,A]of P.entries()){
  const b=f.big(z.type(w.P[i],[3,2],true));
  for(const v of b){common++;if(nz(Ng(w.one(i,v))))throw Error('source gauge moved P∩X');}
 }
 if(common!==276)throw Error('wrong fixed common domain');
 const baseline=[Q0(proto)[7][41],Q0(mateProto)[4][33]], dir=[Dq(proto)[7][41],Dq(mateProto)[4][33]];
 if(baseline.join()!=='0,0'||dir.join()!=='1,-1')throw Error('wrong held-out raw family');
 const naturalShift=Ng(proto).map((v,i)=>f.row(v,w.T0[i],w.n[i]));
 const nonzeroNatural=show(naturalShift).slice(0,1);
 if(!nonzeroNatural.length)throw Error('expected richer natural-head observation failed to distinguish');
 progress('all marked source and receiver maps checked');
 const residues={};
 for(const p of [2n,3n]){
  const red=x=>String((x%p+p)%p);
  residues[String(p)]=Array.from({length:Number(p)},(_,t)=>dir.map(z=>red(BigInt(t)*z)));
 }
 return {rawRows,mates0,carries,sourceRows,sourceFourth,seenMarks,named,common,baseline:baseline.map(String),dir:dir.map(String),residues,
   naturalHeadWitness:nonzeroNatural,receiverDelta:[String(uG[0][30]),String(vA[0][30])],
   peakDir:String(Dfull.flat(3).reduce((a,x)=>x>a?x:-x>a?-x:a,0n))};
}

function replay33(uwText,pub,E,D,small,helpers,progress=()=>{}){
 const anchor=uwText.indexOf('if(require.main===module)');
 if(anchor<0)throw Error('wrong UW32 source');
 const u=new Function(uwText.slice(0,anchor)+'\nreturn {setup32,quotient32,selectedUW32Modes};')();
 const {t,z,f,A,w,out}=u.setup32(pub,E,D,small,helpers), alt=u.quotient32(w,z,f,out.blocks),
    modes=u.selectedUW32Modes(w,f,out);
 const inv=receiverSafe33(t,z,f,w,out,alt,modes,progress), r=certify33(t,z,f,w,out,A,alt,modes,inv,progress);
 const same=(a,b,n)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(n);};
 same(inv.rowR,[[0,'8254676581190501'],[1,'182272116994135'],[2,'-462186103041848'],[3,'-3403749468665209'],[4,'-25237207085298'],[5,'-8023544427621487']],'receiver inverse direction row');
 same(inv.rowS,[[0,'-3'],[3,'2'],[5,'2']],'paired inverse direction row');
 same(inv.otherRows,[],'inverse directions are not in source A4');
 same(inv.sourceFunctional,[[[0,17,[[33,'1']],'1']],...[0,1,2,3,8,9].map(i=>[[i,19,[[41,'1']],'-1']])],'wrong raw source anchor functionals');
 same([r.rawRows,r.mates0,r.carries,r.sourceRows,r.sourceFourth,r.seenMarks,r.common],[912,831744,1455552,456,456,4248,276],'wrong exact signed/source gauge census');
 same(r.named,{U:90,W:162,I:40},'wrong named source domain census');
 same([r.baseline,r.dir,r.receiverDelta,r.naturalHeadWitness,r.peakDir],[['0','0'],['1','-1'],['0','0'],[[0,[[23,'-3133']]]],'106029'],'wrong decisive calibration or scope witness');
 return {exact:r,receiverRow:inv.rowR,phaseInverseRow:inv.rowS,
          relation:['-16522','-69007','106029','-1','34708','-24782']};
}
if(require.main===module){
 const fs=require('node:fs'), crypto=require('node:crypto'), files=process.argv.slice(2);
 const pins=[
   'e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93',
   '6e60551abe5ece6be170b5b3cd3254f2b4a03231', '5bfdcda3130ace3ce3671444882e0fb5add23fe7',
   '4f8479776deb26dcb086e4b751b2b1c1ad38b71a', '2eb2fd3e7697220d80fe8a58e2b364be239e489c',
   '6466990b322bf5b560f12a62bab930aa28b7e556'
 ];
 if(files.length!==pins.length)throw Error('Usage: node held-out-signed-entry33.js rebuild-joint-uw32.js outgoing.js exceptional.js clean.js old-max9.json scalar-obstruction.js');
 const data=files.map((p,i)=>{
   const bytes=fs.readFileSync(p);
   const id=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
   if(id!==pins[i])throw Error('source blob does not match pin '+pins[i]);
   return bytes.toString('utf8');
 });
 process.stdout.write(JSON.stringify(replay33(...data),null,2)+'\n');
}
module.exports={replay33};
