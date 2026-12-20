"use strict";
// RECOVERY37: exact discrete word-metric selection in the six original ENTRY33 modes.
function recovery37(uwText,entryText,pub,E,D,small,helpers,progress=()=>{}){
 const m='if(require.main===module)', load=(a,b)=>{const k=a.lastIndexOf(m);if(k<0)throw Error('wrong script');return new Function(a.slice(0,k)+'\nreturn {'+b+'};')();};
 const U=load(uwText,'setup32,quotient32,selectedUW32Modes'), C=load(entryText,'receiverSafe33');
 const {t,z,f,A,w,out}=U.setup32(pub,E,D,small,helpers), modes=U.selectedUW32Modes(w,f,out), alt=U.quotient32(w,z,f,out.blocks);
 const baseline=[...modes.slice(0,12),modes[13]], inSlots=[0,1,2,3,8,9], targetSlots=inSlots.map(s=>w.pm[s]);
 const same=(a,b,n)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(n);};
 const as=v=>v.map(String), dot=w.dot, one=(s,j)=>w.one(s,w.unit(w.n[s],j)), read=(V,s,j)=>V[s][j],
  Q0=v=>out.Q2(v,baseline), sig=(r,i)=>({i:1,j:i+1,support:i===0?[[10,35,-r]]:[[35,10,r]]}), z0=()=>w.n.map(w.zero);
 const slotsK=inSlots.map((i,g)=>{const B=w.groups[g+1];if(B.slots.length!==1||B.slots[0]!==i)throw Error('wrong singleton mode slot');return B;});
 const vA=z0(), vB=targetSlots.map(()=>z0());for(const i of [32,33,34,35])vA[4][i]=1n;
 for(const [j,i]of targetSlots.entries()) for(const k of [41,43])vB[j][i][k]=-1n;
 const sr=(v,y)=>v.reduce((r,x,i)=>r+dot(x,y[w.pm[i]]),0n);
 const H=(v,j)=>{const a=sr(v,vA),b=sr(v,vB[j]);return vA.map((x,i)=>x.map((y,k)=>a*vB[j][i][k]-b*y));};
 const delta=(v,y)=>v.map((a,i)=>w.diff(a,y[i])), eq=(v,y)=>!delta(v,y).some(a=>a.some(Boolean)),
  add=(v,y)=>v.map((a,i)=>w.add(a.slice(),y[i]));
 const named={U:0,W:0,I:0};
 for(const a of A){
  const v=w.one(a.i,w.raw(a.v,w.n[a.i])), y=Q0(v).flatMap((q,i)=>w.XC[i](q)), ex=w.raw(a.b,456);
  if(y.some((x,i)=>x!==ex[i]))throw Error('wrong named baseline');
  if(sr(v,vA)||vB.some(b=>sr(v,b)))throw Error('gauge changes existing named anchor');
  named[a.name]++;
 }
 same(named,{U:90,W:162,I:40},'wrong named census');
 for(let j=0;j<6;j++){
  const B=slotsK[j], L=slotsK[0], e=sig(1n,j), [a,b,c0]=e.support[0], P=out.internals.prepare(L,B), k=P.idx.get(a*P.N+b);
  if(k===undefined)throw Error('illegal joint phase');
  out.internals.equations(L,B,P,M=>{if((M.get(k)||0n)*c0)throw Error('not an actual homogeneous mode');});
 }
 let raw=0, carries=0;
 for(const [s,n]of w.n.entries())for(let j=0;j<n;j++){
   const v=one(s,j), a=s===0?slotsK[0].proj(v[s],0)[35]:0n, preH=[w.H(v,0),null,w.H(v,2)];
   if(a!==sr(v,vA))throw Error('wrong raw A covector');
   for(const [i,B]of slotsK.entries()){
    if((s===inSlots[i]?B.proj(v[s],0)[10]:0n)!==sr(v,vB[i]))throw Error('wrong raw B covector');
    if(!eq(H(w.one(s,w.T0[s][j]),i),z0()))throw Error('gauge does not kill literal image');
    const y=H(v,i);
    if(!eq(y,y.map((Q,r)=>f.row(Q,w.T0[r],w.n[r]))))throw Error('gauge not in same literal image');
    for(const h of [0,2])if(!eq(H(preH[h],i),w.H(y,h)))throw Error('wrong actual companion');
   }
   raw++;
 }
 for(const l of w.K){
  const B=w.P.map(i=>f.big(z.type(i,[l]))), probes=B.flatMap((A,i)=>A.map(v=>w.one(i,v)));
  const a=probes.map(v=>sr(v,vA));
  for(let i=0;i<6;i++){
   const b=probes.map(v=>sr(v,vB[i]));
   // The entire A_l×A_l block of H_i is zero: signed carry condition.
   for(let j=0;j<probes.length;j++)for(let k=0;k<probes.length;k++){
    if(a[j]*b[k]-b[j]*a[k])throw Error('literal carry broken');carries++;
   }
  }
 }
 progress('six signed raw modes, actual companion/carry and named maps checked');
 const inv=C.receiverSafe33(t,z,f,w,out,alt,modes,progress), fromSparse=(v,n)=>w.raw(v,n);
 let r=fromSparse(inv.rowR,6), s=fromSparse(inv.rowS,6);
 same(as(r),['8254676581190501','182272116994135','-462186103041848','-3403749468665209','-25237207085298','-8023544427621487'],'wrong exact receiver row');
 same(as(s),['-3','0','0','2','0','2'],'wrong oriented determinant row');
 if(inv.otherRows.length)throw Error('wrong inverse carry domain');
 if(w.T0[0][33].some(Boolean)||inSlots.some(i=>w.T0[i][41].some(Boolean)))throw Error('natural e2 does not kill the seven metric axes');
 const R0=Q0(one(0,33));
 const b=inSlots.map((i,j)=>{
  // On P, x and the six y_j are scalar unit basis vectors on orthogonal summands.
  // Hence H_j acts only on x and y_j; the induced word metric tests these exact scalar blocks.
  const y=Q0(one(i,41)), a=[R0[targetSlots[j]][41],R0[targetSlots[j]][43]], b=y[4].slice(32,36);
  return [i,as(a),as(b),String(b.reduce((r,x)=>r+x,0n)-a[0]-a[1])];
 });
 same(b.map(v=>v[3]),['-6','0','0','0','0','-6'],'wrong literal Hilbert–Schmidt cross term');
 const q=(v,d)=>out.Q2(v,[...baseline,...d.map(sig)]), rawDiff=(v,d)=>d.reduce((V,x,i)=>{if(!x)return V;const h=H(v,i);return V.map((a,j)=>w.add(a.slice(),h[j],x));},z0());
 same([String(R0[7][41]),String(Q0(one(3,41))[4][33]),String(Q0(one(0,26))[0][21])],['0','0','-1'],'wrong held or named W control');
 const e=[1n,0n,0n,0n,0n,1n], hits=[];let enumerated=0;
 function ball(k,budget){
  if(k.length===6){
   enumerated++;
   const d=k.map((x,i)=>x+e[i]), re=dot(r,d), se=dot(s,d);
   if(se!==0n&&se!==-2n)return;
   const xx=one(0,33), yy=one(3,41), ww=one(0,26), QX=q(xx,d), QY=q(yy,d);
   for(const v of [xx,yy,ww])if(!eq(q(v,d),add(Q0(v),rawDiff(v,d))))throw Error('actual raw graph violates mode formula');
   const U=q(ww,d)[0][21], dW=6*(2-budget-2);
   if(QX[7][41]!==-d[3]||QY[4][33]!==d[3]||U!==-1n)throw Error('wrong actual signed held pair');
   hits.push({d:as(d),s:String(se),r:String(re),held:[String(QX[7][41]),String(QY[4][33])],W:String(U),deltaEnergy:dW});
   return;
  }
  for(const a of [-1,0,1])if(a*a<=budget)ball([...k,BigInt(a)],budget-a*a);
 }
 ball([],2);
 same(enumerated,73,'wrong full radius count');
 same(hits.map(t=>[t.d,t.s,t.r,t.deltaEnergy]),[
  [['0','0','0','-1','0','1'],'0','-4619794958956278',0],
  [['0','0','0','0','0','0'],'0','0',0],
  [['2','0','0','0','0','2'],'-2','462264307138028',0],
  [['2','0','0','1','0','1'],'-2','5082059266094306',0]],'wrong integer unit-shell or exact receiver');
 const rr=dot(r,r), rs=dot(r,s), ss=dot(s,s), re=dot(r,e), se=dot(s,e), den=rr*ss-rs*rs;
 if(den<=0n)throw Error('dependent real conditions');
 const real=[0n,-2n].map(k=>{
  const a=re*ss-rs*(se-k), b=rr*(se-k)-re*rs, p=e.map((x,i)=>den*x-a*r[i]-b*s[i]), score=re*a+(se-k)*b;
  if(dot(r,p)||dot(s,p)!==k*den||dot(w.diff(p,e.map(x=>den*x)),w.diff(p,e.map(x=>den*x)))!==den*score)
    throw Error('wrong exact orthogonal projection');
  return {phase:String(k),p:as(p),held:String(-p[3]),normDivisor:String(den),radiusNumerator:String(score)};
 });
 same(real.map(a=>[a.held,a.radiusNumerator]), [
  ['-117979813929110658136410546227595','123245725111421290190926698418256'],
  ['135256246286876983550540655408231','167270499595854829951010243552376']],'wrong real hostile optima');
 return {raw,carries,named,metric:b,enumerated,hits,real};
}
if(require.main===module){
 const fs=require('node:fs'), crypto=require('node:crypto'), files=process.argv.slice(2);
 const pins=[
   'e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93','fa33e96538de196bbb3807e515a0b7603a5ccd9e',
   '6e60551abe5ece6be170b5b3cd3254f2b4a03231','5bfdcda3130ace3ce3671444882e0fb5add23fe7',
   '4f8479776deb26dcb086e4b751b2b1c1ad38b71a','2eb2fd3e7697220d80fe8a58e2b364be239e489c',
   '6466990b322bf5b560f12a62bab930aa28b7e556'
 ];
 if(files.length!==pins.length)throw Error('Usage: node native-signed-value-recovery37.js rebuild-joint-uw32.js held-out-signed-entry33.js outgoing.js exceptional.js clean.js old-max9.json scalar-obstruction.js');
 const data=files.map((p,i)=>{
   const bytes=fs.readFileSync(p);
   const id=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
   if(id!==pins[i])throw Error('source blob does not match pin '+pins[i]);
   return bytes.toString('utf8');
 });
 process.stdout.write(JSON.stringify(recovery37(...data),null,2)+'\n');
}
module.exports={recovery37};
