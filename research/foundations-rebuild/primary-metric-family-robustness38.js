"use strict";
// METRIC38: a seventh physical signed mode and exact revised discrete minimum.
function metric38(uwText,pub,E,D,small,helpers){
 const marker='if(require.main===module)', k=uwText.lastIndexOf(marker);
 if(k<0)throw Error('wrong UW32 input');
 const u=new Function(uwText.slice(0,k)+'\nreturn {setup32,selectedUW32Modes};')();
 const {z,f,w,A,out}=u.setup32(pub,E,D,small,helpers), modes=u.selectedUW32Modes(w,f,out);
 const co=[...modes.slice(0,12),modes[13]], q=v=>out.Q2(v,co),
   Q=(v,t)=>out.Q2(v,[...co,{i:1,j:5,support:[[35,9,t]]}]),
   zero=()=>w.n.map(w.zero), one=(s,j)=>w.one(s,w.unit(w.n[s],j)),
   ab=v=>v[0].slice(32,36).reduce((r,x)=>r+x,0n), b=v=>-v[8][39],
   dot=w.dot, sp=v=>w.sp(v).map(([j,x])=>[j,String(x)]),
   show=V=>V.flatMap((v,i)=>v.some(Boolean)?[[i,sp(v)]]:[]),
   eq=(a,b)=>a.every((u,i)=>u.every((x,j)=>x===b[i][j])),
   add=(a,b,t=1n)=>a.map((v,i)=>w.add(v.slice(),b[i],t)),
   same=(a,b,n)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(n);};
 const Y_A=zero();for(let j=32;j<36;j++)Y_A[4][j]=1n;
 const Y=zero();Y[10][39]=-1n;
 const H=v=>add(Y.map(a=>a.map(x=>ab(v)*x)),Y_A,-b(v));
 const pair=(v,w0)=>v.reduce((r,x,i)=>r+dot(x,w0[w.pm[i]]),0n);
 const l=w.groups[1], r=w.groups[5], C=out.internals.prepare(l,r);
 same([l.slots,r.slots],[[0],[8]],'wrong physical source slots');
 same([z.E[27]?.key,w.P[8],w.P[10],w.pm[8]],[[6,0,0,7],2,3,10],'wrong actual scalar tag and true opposite');
 if(!out.internals.active(l,r))throw Error('new stock block would be needed');
 const k39=C.idx.get(35*C.N+9);if(k39===undefined)throw Error('wrong complementary phases');
 let nonempty=0;const stat=out.internals.equations(l,r,C,M=>{
   nonempty++;if(M.get(k39))throw Error('mode changes a carried entry or frozen row');
 });
 const rawRows=[], outRows=[], cuts=[], named={U:0,W:0,I:0}, axioms={companion:0,carry:0,mate:0};
 for(const a of [Y_A,Y])if(!eq(a,a.map((x,i)=>f.row(x,w.T0[i],w.n[i]))))throw Error('dual is not in X');
 for(const [s,n]of w.n.entries())for(let j=0;j<n;j++){
  const v=one(s,j), h=H(v), ax=s===0?l.proj(v[s],0)[35]:0n, by=s===8?r.proj(v[s],0)[9]:0n;
  if(ax!==ab(v)||by!==b(v))throw Error('wrong raw eigen-covectors');
  if(H(w.one(s,w.T0[s][j])).some(a=>a.some(Boolean)))throw Error('correction does not kill X');
  if(h.some(a=>a.some(Boolean))){
   if(!eq(Q(v,1n),add(q(v),h))||!eq(Q(v,2n),add(q(v),h,2n)))throw Error('actual raw mode discrepancy');
   outRows.push([s,j,show(h)]);
  }
  for(const k of [0,2]){axioms.companion++;if(!eq(H(w.H(v,k)),w.H(h,k)))throw Error('actual q1 or q4 commutator');}
  rawRows.push({v,h,s,j});
 }
 for(const u of rawRows)for(const v of rawRows){
  axioms.mate++;
  if(u.h[w.pm[v.s]][v.j]+v.h[w.pm[u.s]][u.j])throw Error('wrong true adjoint');
 }
 for(const k of w.K){
  const A=w.P.flatMap((s,i)=>f.big(z.type(s,[k])).map(v=>w.one(i,v)));
  const a=A.map(ab), c=A.map(b);
  for(let i=0;i<A.length;i++)for(let j=0;j<A.length;j++){
    axioms.carry++;
    if(a[i]*c[j]-c[i]*a[j])throw Error('original carry not preserved');
  }
 }
 for(const a of A){
  const v=w.one(a.i,w.raw(a.v,w.n[a.i])), y=q(v).flatMap((t,i)=>w.XC[i](t)), ex=w.raw(a.b,456);
  if(y.some((x,i)=>x!==ex[i])||H(v).some(a=>a.some(Boolean)))throw Error('original named UWI map falsified');
  named[a.name]++;
 }
 for(let k=1;k<16;k++){
  const Q=w.P.flatMap((s,i)=>f.big(z.type(s,[3,k],true)).map(v=>w.one(i,v)));
  const count=Q.filter(v=>ab(v)).length;
  if(Q.some(v=>b(v)))throw Error('second covector nonzero on P');
  if(count){
   const f0=f.coords(f.big(z.type(w.P[10],[3,k],true)),w.n[10]);
   f0(Y[10]);
  }
  cuts.push([k,Q.length,count]);
 }
 const D39=f.coords(f.big(z.type(w.P[10],[3,2,4],true)),w.n[10]);D39(Y[10]);
 if(Y[0][30]||ab(Y)||b(Y)||!eq(q(Y),Y))throw Error('receiver, nilpotence or the common domain failed');
 const x=one(0,33), y=one(3,41), ww=one(0,26), qr=q(x), d=Q(x,2n);
 const c=dot(qr[10],Y[10]), norm=dot(Y[10],Y[10]), other=[4,5,6,7,10,11].map(s=>Y[s][41]+Y[s][43]);
 if(c!==-2n||norm!==1n||other.some(Boolean)||pair(Y,x)||pair(Y,y))throw Error('bad metric or held orthogonality');
 const dyad=[String(H(x)[10][39]*2n%2n),String((H(x)[10][39]*2n%4n+4n)%4n)];
 const hostile=pair(H(x),one(8,39));if(hostile!==-1n||pair(x,H(one(8,39)))!==1n)
   throw Error('the reverse signed mate was accidentally optional');
 same(outRows,[...[32,33,34,35].map(j=>[0,j,[[10,[[39,'-1']]]]]),[8,39,[[4,[32,33,34,35].map(j=>[j,'1'])]]]],'wrong actual raw support');
 same([axioms.companion,axioms.carry,axioms.mate],[1824,1455552,831744],'wrong exact constraint census');
 same(cuts.filter(a=>a[2]).map(a=>a[0]),[3,4],'gauge would change another source cut');
 const readings={W:[String(q(ww)[0][21]),String(Q(ww,2n)[0][21])],
  held:[[String(qr[7][41]),String(q(y)[4][33])],[String(d[7][41]),String(Q(y,2n)[4][33])]],
  extra:[String(qr[10][39]),String(d[10][39])]};
 same(readings,{W:['-1','-1'],held:[['0','0'],['0','0']],extra:['2','0']},'wrong actual winning read');
 return {pair:[1,5,35,9],outRows,axioms,named,cuts,stat,nonempty,readings,dyad,
   delta:[String(norm),String(2n*c)],optimalSeventh:2,energyChangeAtOptimum:-4,oneSidedMateDefect:String(hostile)};
}
if(require.main===module){
 const fs=require('node:fs'), crypto=require('node:crypto'), files=process.argv.slice(2);
 const pins=[
   'e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93',
   '6e60551abe5ece6be170b5b3cd3254f2b4a03231','5bfdcda3130ace3ce3671444882e0fb5add23fe7',
   '4f8479776deb26dcb086e4b751b2b1c1ad38b71a','2eb2fd3e7697220d80fe8a58e2b364be239e489c',
   '6466990b322bf5b560f12a62bab930aa28b7e556'
 ];
 if(files.length!==pins.length)throw Error('Usage: node primary-metric-family-robustness38.js rebuild-joint-uw32.js outgoing.js exceptional.js clean.js old-max9.json scalar-obstruction.js');
 const data=files.map((p,i)=>{
   const bytes=fs.readFileSync(p);
   const id=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
   if(id!==pins[i])throw Error('source blob does not match pin '+pins[i]);
   return bytes.toString('utf8');
 });
 process.stdout.write(JSON.stringify(metric38(...data),null,2)+'\n');
}
module.exports={metric38};
