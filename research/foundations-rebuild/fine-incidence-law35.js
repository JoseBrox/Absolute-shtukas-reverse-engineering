"use strict";
// FINE-INCIDENCE-LAW35: directed word-path gauge on the fixed paired primary carrier.
function wordAlgebra35(z,f,w){
 let count=0;
 const blocks=w.P.map((t,s)=>{let b=0;
  return (t<4?z.E:t<6?z.eA:z.eJ).map((u,i)=>{
   const a=b;b+=u.d;return {s,i,a,b,num:count++,...u};
  });});
 const all=blocks.flat(), by=w.n.map((n,s)=>Array.from({length:n},(_,i)=>blocks[s].find(b=>i>=b.a&&i<b.b))),
   show=(s,j)=>[s,j], str=v=>v.map(String), keys=['q1','q4','J'],
   mate=b=>blocks[w.pm[b.s]][b.i];
 function embed(b,v){const r=w.zero(w.n[b.s]);v.forEach((x,i)=>r[b.a+i]=x);return w.one(b.s,r);}
 function Jblock(b,v){
  if(b.kind==='scalar')return v.slice();
  const c=v.reduce((r,x)=>r+x,0n);
  return v.map(x=>w.P[b.s]&1?5n*x-c:x+c);
 }
 function act(b,v,h){
  if(h==='J')return embed(mate(b),Jblock(b,v));
  return w.H(embed(b,v),h==='q1'?0:2);
 }
 const rows=Object.fromEntries(keys.map(h=>[h,all.map(b=>Array.from({length:b.d},(_,i)=>act(b,w.unit(b.d,i),h)))]));
 if(count!==480)throw Error('wrong literal component census');
 for(const b of all){
  const c=mate(b);
  if(c.kind!==b.kind||c.d!==b.d||mate(c)!==b)throw Error('wrong physical opposite component');
  for(let i=0;i<b.d;i++){
   const u=w.unit(b.d,i), v=Jblock(c,Jblock(b,u)), M=b.kind==='scalar'?1n:5n;
   if(v.some((x,j)=>x!==M*u[j]))throw Error('wrong integral opposite word map');
  }
 }
 for(const h of keys)for(const b of all)for(let i=0;i<b.d;i++)for(const c of all)for(let j=0;j<c.d;j++){
  const u=rows[h][b.num][i][w.pm[c.s]][c.a+j], v=rows[h][c.num][j][w.pm[b.s]][b.a+i];
  if(h==='J'?u!==v:u+v!==BigInt(w.pm[b.s]===c.s&&b.a+i===c.a+j))
   throw Error('wrong signed complement or self-adjoint word map '+h);
 }
 const edges=Object.fromEntries(keys.map(h=>[h,all.map(b=>all.flatMap(d=>{
   const a=rows[h][b.num].map(row=>row[d.s].slice(d.a,d.b));
   return a.some(v=>v.some(Boolean))?[{d,a}]:[];
 }))]));
 function inLattice(input,H){
  const v=input.slice();
  for(const [i,l]of H.P.entries()){
   const p=H.B[i][l];if(v[l]%p)return false;
   w.add(v,H.B[i],-v[l]/p);
  }
  return !v.some(Boolean);
 }
 function orbit(s,j){
  const b=by[s][j], L=[], queue=[[b,w.unit(b.d,j-b.a)]];
  let accepted=0;
  for(let t=0;t<queue.length;t++){
   const [c,v]=queue[t], M=L[c.num];
   if(M&&inLattice(v,M))continue;
   L[c.num]=f.herm([...(M?.B||[]),v],c.d);accepted++;
   for(const h of keys)for(const {d,a}of edges[h][c.num]){
    const u=f.row(v,a,d.d);if(u.some(Boolean))queue.push([d,u]);
   }
   if(queue.length>500000)throw Error('wrong orbit scale');
  }
  for(const b of all){const H=L[b.num];if(!H)continue;for(const h of keys)for(const {d,a}of edges[h][b.num])
   for(const v of H.B){const u=f.row(v,a,d.d);if(u.some(Boolean)&&(!L[d.num]||!inLattice(u,L[d.num])))throw Error('word orbit not closed');}}
  return {L,accepted,reached:L.filter(Boolean).length,rank:L.reduce((x,H)=>x+(H?.r||0),0)};
 }
 function route(s,j,P){
  let b=by[s][j],v=w.unit(b.d,j-b.a);const path=[];
  for(const [h,t,k]of P){
   const d=blocks[t][k], e=edges[h][b.num].find(e=>e.d===d);if(!e)throw Error('route has nonexistent actual arrow');
   v=f.row(v,e.a,d.d);if(!v.some(Boolean))throw Error('route cancelled');
   path.push([h,t,k,str(v)]);b=d;
  }
  return {end:[b.s,b.a],value:str(v),path};
 }
 // The prefixes both start at original e33 and end at slot 4 scalar e18 with signs -/+.
 const suffix=[['J',0,6],['q4',0,0],['J',4,0],['q1',4,0],['J',0,0],['q4',8,10],['J',10,10],
  ['q4',7,0],['J',3,0],['q1',3,0],['J',7,0],['q4',7,6],['J',3,6],['q4',3,20],['J',7,20],
  ['q4',7,30],['J',3,30],['q1',3,28],['J',7,28],['q1',7,29]];
 const routes=[
  route(0,33,[['J',4,21],['q4',4,6],...suffix]),
  route(0,33,[['q1',0,20],['J',4,20],['q4',4,6],...suffix]),
  route(0,26,[['J',4,14],['q4',4,1],['J',0,1],['q4',0,10],['J',4,10],['q1',4,8],['J',0,8],['q1',0,9]]),
  route(0,26,[['J',4,14],['q1',4,12],['J',0,12],['q1',0,14],['J',4,14],['q4',4,1],['J',0,1],['q4',0,10],['J',4,10],['q1',4,8],['J',0,8],['q1',0,9]])
 ];
 const A=[32,33,34,35].map(j=>show(0,j)), B=[0,1,2,3,8,9].flatMap(s=>[show(s,41),show(s,43)]),
  targets=[...A,...B], O=orbit(0,33), unitProof=targets.map(([s,j])=>{
   const b=by[s][j],c=mate(b);if(b.kind!=='scalar'||c.kind!=='scalar'||b.a!==j||c.a!==j)throw Error('not original paired scalar');
   const H=O.L[b.num];if(!H||H.r!==1||H.B[0][0]!==1n)throw Error('missing primitive target');
   return [s,j,String(H.B[0][0])];
  });
 const defect=all.flatMap(b=>{
  const H=O.L[b.num];if(!H||H.P.every((j,i)=>H.B[i][j]===1n))return [];
  return [[b.s,b.i,H.P.map((j,i)=>String(H.B[i][j]))]];
 });
 const expectedDefect=[0,1,2,3,8,9].flatMap(s=>[0,1,2].map(k=>[s,k,['1','1','1','5']]));
 const same=(a,b,n)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(n);};
 same(defect,expectedDefect,'wrong exceptional graph reach; do not claim full integral endomorphisms');
 same([O.accepted,O.reached,O.rank],[2092,384,528],'wrong worklist control');
 if(O.L[by[14][2].num])throw Error('static word operations unexpectedly reached separate clean chart');
 same(routes.map(({end,value})=>[end,value]),[[[7,41],['1']],[[7,41],['-1']],[[0,21],['-1']],[[0,21],['1']]],'wrong opposite and W path values');
 return {A,B,routes,unitProof,defect,reach:[O.accepted,O.reached,O.rank]};
}

function fine35(uwText,entryText,pub,E,D,small,helpers,progress=()=>{}){
 const marker='if(require.main===module)', load=(a,b)=>{const k=a.lastIndexOf(marker);if(k<0)throw Error('wrong script');return new Function(a.slice(0,k)+'\nreturn {'+b+'};')();};
 const u=load(uwText,'setup32,quotient32,selectedUW32Modes'), c=load(entryText,'receiverSafe33,certify33');
 const {t,z,f,A,w,out}=u.setup32(pub,E,D,small,helpers), word=wordAlgebra35(z,f,w);
 progress('directed fine word paths and their integral word-algebra closure');
 const alt=u.quotient32(w,z,f,out.blocks), modes=u.selectedUW32Modes(w,f,out),
  inv=c.receiverSafe33(t,z,f,w,out,alt,modes,progress), check=c.certify33(t,z,f,w,out,A,alt,modes,inv,progress);
 const duals=[[[4,[32,33,34,35].map(x=>[x,'1'])]]], mate=[4,5,6,7,10,11];
 for(const s of mate)duals.push([[s,[[41,'-1'],[43,'-1']]]]);
 if(JSON.stringify(inv.rawDuals)!==JSON.stringify(duals))throw Error('wrong actual raw gauge support');
 const [L,R]=[word.A,word.B], d=[-16522n,-69007n,106029n,-1n,34708n,-24782n],
  earlier=[...modes.slice(0,12),modes[13]],
  shift=d.map((x,k)=>({i:1,j:k+1,support:k===0?[[10,35,-x]]:[[35,10,x]]}));
 let changed=0, matched=0;
 const mates={};for(const [s,j]of L)for(const [t,k]of R){const r=d[[0,1,2,3,8,9].indexOf(t)];
  mates[[s,j,w.pm[t],k]]=-r;mates[[t,k,w.pm[s],j]]=r;}
 for(const [s,n]of w.n.entries())for(let j=0;j<n;j++){
  const v=w.one(s,w.unit(n,j)), y=out.Q2(v,earlier), yy=out.Q2(v,[...earlier,...shift]);
  for(const [t,B]of yy.entries())for(const [k,x]of w.sp(w.diff(B,y[t]))){
   changed++;if(x!==mates[[s,j,t,k]])throw Error('raw sheared entry is not one of the checked scalar matrix units');matched++;
  }
 }
 if(changed!==96||matched!==Object.keys(mates).length)throw Error('wrong whole gauge word-path support');
 const named=v=>out.Q2(w.one(0,w.unit(44,26)),v)[0][21], W=[named(earlier),named([...earlier,...shift])].map(String);
 if(W.join()!=='-1,-1'||check.receiverDelta.join()!=='0,0'||check.dir.join()!=='1,-1')throw Error('receiver, W or held mate failed');
 return {word,gauge:{changed,W,baseline:check.baseline,slope:check.dir,receiverDelta:check.receiverDelta,carries:check.carries,named:check.named}};
}
if(require.main===module){
 const fs=require('node:fs'), crypto=require('node:crypto'), files=process.argv.slice(2);
 const pins=[
   'e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93','fa33e96538de196bbb3807e515a0b7603a5ccd9e',
   '6e60551abe5ece6be170b5b3cd3254f2b4a03231','5bfdcda3130ace3ce3671444882e0fb5add23fe7',
   '4f8479776deb26dcb086e4b751b2b1c1ad38b71a','2eb2fd3e7697220d80fe8a58e2b364be239e489c',
   '6466990b322bf5b560f12a62bab930aa28b7e556'
 ];
 if(files.length!==pins.length)throw Error('Usage: node fine-incidence-law35.js rebuild-joint-uw32.js held-out-signed-entry33.js outgoing.js exceptional.js clean.js old-max9.json scalar-obstruction.js');
 const data=files.map((p,i)=>{
   const bytes=fs.readFileSync(p);
   const id=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
   if(id!==pins[i])throw Error('source blob does not match pin '+pins[i]);
   return bytes.toString('utf8');
 });
 process.stdout.write(JSON.stringify(fine35(...data),null,2)+'\n');
}
module.exports={fine35};
