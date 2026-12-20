"use strict";
// PORT34: finite original-word anchors and exact limits of natural zero arguments.

function finiteWordAnchor34(z,f,w,out,modes){
 const n=44, p=0, bS=[4,12], carried=[1,4,5,8,9,12,13], 
   J=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(+(i===j)+ +(i<16&&j<16&&(i/4|0)===(j/4|0))))) ,
   eps=v=>v.slice(16).reduce((a,b)=>a+b,0n);
 const mtx=(l,s)=>f.big(z.type(s,[l])), 
   positive=b=>f.big(z.type(p,[3,b],true)), 
   pairs=C=>C.flatMap((v,i)=>{const a=w.sp(v);return a.length?[[i,a.map(([j,x])=>[j,String(x)])]]:[];});
 function fit(b,L){
  const A=positive(b), 
    Cr=L.flatMap(l=>mtx(l,p).map(v=>f.row(v,J,n))), 
    B=f.mm(Cr,f.tr(A,n),A.length), R=f.herm(B,A.length), 
    K=f.annih(B,A.length).map(x=>f.row(x,A,n));
  for(const v of K)if(B.length&&Cr.some(c=>w.dot(c,v)))throw Error('wrong anchor kernel');
  return {K,imRank:R.r,imUnit:R.P.every((q,i)=>R.B[i][q]===1n)};
 }
 function modRank(A,p){
  const n=A[0]?.length??0,M=A.map(v=>v.map(x=>(Number(x%BigInt(p))+p)%p));let d=0;
  for(let j=0;j<n;j++){
   const k=M.findIndex((v,i)=>i>=d&&v[j]);if(k<0)continue;[M[k],M[d]]=[M[d],M[k]];
   let c=1;while(c*M[d][j]%p!==1)c++;
   for(let i=d+1;i<M.length;i++)if(M[i][j]){
    const b=M[i][j]*c%p;for(let j0=j;j0<n;j0++)M[i][j0]=(M[i][j0]-b*M[d][j0]+p*p)%p;
   }d++;
  }return d;
 }
 const list=bS.map(b=>z.L.filter(l=>l!==3&&l!==b&&fit(b,[l]).K.length===1));
 const single=list[0].filter(x=>list[1].includes(x)), carr=list[0].filter(l=>carried.includes(l));
 const results=bS.map(b=>fit(b,[6])), double=fit(4,[1,8]), generator=[];
 for(const a of results){
  if(a.K.length!==1||!a.imUnit)throw Error('bad all-prime anchor');
  const x=a.K[0], k=eps(x);if(k!==1n&&k!==-1n)throw Error('word count not primitive');
  generator.push(x.map(v=>v*k));
 }
 if(double.K.length!==1||!double.imUnit||!double.K[0].every((x,j)=>x===generator[0][j])){
  if(double.K.length!==1||!double.imUnit||!double.K[0].every((x,j)=>x===-generator[0][j]))throw Error('wrong carried-label two-test anchor');
 }
 const mod={};for(const p of [2,3,5,7])mod[p]={
  Jrank:modRank(J,p),
  kernel:bS.map(b=>{
   const A=positive(b), Cr=mtx(6,0).map(v=>f.row(v,J,n)), B=f.mm(Cr,f.tr(A,n),A.length);
   return A.length-modRank(B,p);
  })
 };
 const fiv=Array.from({length:n},(_,i)=>BigInt(i<4)), five=w.sp(f.row(fiv,J,n)).map(([i,x])=>[i,String(x)]);
 if(five.length!==4||five.some(([i,x])=>x!=='5'))throw Error('wrong J kernel at 5');
 const main=v=>out.Q2(v,[...modes.slice(0,12),modes[12]]),alt=v=>out.Q2(v,[...modes.slice(0,12),modes[13]]),
    x=w.one(0,generator[0]),y=w.one(3,generator[1]), pair=(U,V)=>U.reduce((r,x,i)=>r+w.dot(x,V[w.pm[i]]),0n);
 const reads=[main,alt].map(g=>[String(pair(g(x),y)),String(pair(g(y),x))]), 
  residues=Object.fromEntries([2n,3n,5n].map(p=>[String(p),reads.map(v=>v.map(x=>String((BigInt(x)%p+p)%p)))]));
 const namedSource=w.unit(44,26), namedDomain=f.big(z.type(0,[3,4,9,12],true));
 if(!namedDomain.some(v=>v.every((x,j)=>x===namedSource[j])))throw Error('wrong literal W source');
 if(w.T0[0][26].some(Boolean))throw Error('native W source not in K');
 const namedRead=String(alt(w.one(0,namedSource))[0][21]);
 return {namedRead,positiveDims:bS.map(b=>positive(b).length), results:results.map(r=>[r.K.length,r.imRank,r.imUnit]),orient:pairs(generator),singleForEach:list,singleCommon:single,singleCarriedFor4:carr,carriedPair:[1,8],mod,five,reads,residues};
}

function anchorProbe(pub,E,D,helpers){
 const z=finitePorts(),f=new Function(helpers.slice(helpers.indexOf('const ck='),helpers.indexOf('const W='))+'\nreturn {herm,annih,coords,mm,big,row,tr};')(),t=new Function('E','D',pub.slice(0,pub.indexOf('function integerRaw('))+'\nreturn intTypes(E,D);')(E,D);
 const w=portsW(t,z,f,[]), offsets=w.n.map((_,i)=>w.n.slice(0,i).reduce((a,b)=>a+b,0)),
    selected=(i,j)=>offsets[i]+j, unmapped=w.n.flatMap((n,i)=>Array.from({length:n},(_,j)=>[i,j])),
    edges=unmapped.map(()=>[]), paths=[];
 const gt=(i,j,k,l,v,h)=>{const a=selected(i,j),b=selected(k,l);if(a!==b){const data={h,dir:[i,j,k,l],v:String(v)};edges[a].push([b,data]);edges[b].push([a,data]);}};
 for(const [i,n]of w.n.entries())for(let j=0;j<n;j++){
  const S=w.one(i,w.unit(n,j));
  for(const [h,name] of [[0,'q1'],[2,'q4']]){
   const Y=w.H(S,h);for(const[k,z]of Y.entries())for(const[l,v]of w.sp(z))gt(i,j,k,l,v,name);
  }
  gt(i,j,w.pm[i],j,1n,'mate');
  for(const[l,v]of w.sp(w.T0[i][j]))gt(i,j,i,l,v,'e2');
 }
 function path(B,filter){
  const start=selected(0,33),end=selected(...B), prev=new Map([[start,[]]]), q=[start];
  for(let s=0;s<q.length&&!prev.has(end);s++){
   const j=q[s];for(const[k,x]of edges[j])if(!prev.has(k)&&filter(x)){prev.set(k,prev.get(j).concat([x]));q.push(k);}
  }
  return {connected:prev.has(end),component:q.length,path:prev.get(end)||[]};
 }
 const masks=[3,4,12].map(l=>[l, z.ord.reduce((r,t)=>r+z.type(t,[3,l],true).length,0), z.ord.reduce((r,t)=>r+z.type(t,[2,l],true).length,0)]);
 return {signProbe:path([7,41],e=>e.h!=='e2'&&(/1$/.test(e.v)&&Math.abs(Number(e.v))===1)),
      signProbeE2:path([7,41],e=>Math.abs(Number(e.v))===1), masks};
}

function replay34(uwText,pub,E,D,small,helpers){
 const cut=uwText.indexOf('if(require.main===module)');
 if(cut<0)throw Error('wrong UW32 source');
 const u=new Function(uwText.slice(0,cut)+'\nreturn {setup32,selectedUW32Modes};')();
 const {t,z,f,A,w,out}=u.setup32(pub,E,D,small,helpers), modes=u.selectedUW32Modes(w,f,out);
 const anchor=finiteWordAnchor34(z,f,w,out,modes);
 // Direct export of the same static helpers for the head-only and shear controls.
 const sym=new Function('pub','E','D','helpers',uwText.slice(0,cut)+'\nreturn ('+anchorProbe.toString()+')(pub,E,D,helpers);')(pub,E,D,helpers);
 const same=(x,y,n)=>{if(JSON.stringify(x)!==JSON.stringify(y))throw Error(n);};
 same(anchor.positiveDims,[11,10],'positive cut dimensions');
 same(anchor.results,[[1,10,true],[1,9,true]],'ambient primitive kernels');
 same(anchor.orient,[[0,[[33,'1']]],[1,[[41,'1']]]],'oriented signed word axes');
 same(anchor.singleForEach,[[6,11,15],[4,6,8,9,10,11,13,15]],'opposite single-test census');
 same(anchor.singleCommon,[6,11,15],'common opposite test');
 same(anchor.singleCarriedFor4,[],'no carried singleton for e33');
 same(anchor.carriedPair,[1,8],'carried pair substitute');
 same(anchor.mod,{2:{Jrank:44,kernel:[1,1]},3:{Jrank:44,kernel:[1,1]},5:{Jrank:40,kernel:[1,1]},7:{Jrank:44,kernel:[1,1]}},'wrong reduction data');
 same(anchor.five,[[0,'5'],[1,'5'],[2,'5'],[3,'5']],'p5 graph word dual obstruction');
 same(anchor.reads,[['1','-1'],['0','0']],'actual derived anchor comparison');
 same(anchor.residues,{2:[['1','1'],['0','0']],3:[['1','2'],['0','0']],5:[['1','4'],['0','0']]},'actual signed probe residue');
 same(anchor.namedRead,'-1','global word-diagonal incompatibility');
 same(sym.masks,[[3,456,276],[4,276,276],[12,284,300]],'primary self-action rank mismatch');
 if(!sym.signProbe.connected||sym.signProbe.path.length!==10||sym.signProbe.path.some(a=>a.h==='e2'||Math.abs(Number(a.v))!==1))
    throw Error('wrong q1/q4/mate sign path');
 return {anchor,symmetry:sym};
}
if(require.main===module){
 const fs=require('node:fs'), crypto=require('node:crypto'), files=process.argv.slice(2);
 const pins=[
   'e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93',
   '6e60551abe5ece6be170b5b3cd3254f2b4a03231', '5bfdcda3130ace3ce3671444882e0fb5add23fe7',
   '4f8479776deb26dcb086e4b751b2b1c1ad38b71a', '2eb2fd3e7697220d80fe8a58e2b364be239e489c',
   '6466990b322bf5b560f12a62bab930aa28b7e556'
 ];
 if(files.length!==pins.length)throw Error('Usage: node oriented-port-from-words34.js rebuild-joint-uw32.js outgoing.js exceptional.js clean.js old-max9.json scalar-obstruction.js');
 const data=files.map((p,i)=>{
   const bytes=fs.readFileSync(p);
   const id=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
   if(id!==pins[i])throw Error('source blob does not match pin '+pins[i]);
   return bytes.toString('utf8');
 });
 process.stdout.write(JSON.stringify(replay34(...data),null,2)+'\n');
}
module.exports={replay34};
