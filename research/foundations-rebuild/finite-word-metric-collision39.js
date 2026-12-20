"use strict";
// OBSERVABILITY39: a finite parallel word-collision metric certificate.
function countMetric39(uwText,pub,E,D,small,helpers,progress=()=>{}){
 const marker='if(require.main===module)', j=uwText.lastIndexOf(marker);if(j<0)throw Error('wrong UW32 input');
 const u=new Function(uwText.slice(0,j)+'\nreturn {setup32,selectedUW32Modes};')();
 const {z,f,w,out}=u.setup32(pub,E,D,small,helpers), modes=u.selectedUW32Modes(w,f,out);
 const co=[...modes.slice(0,12),modes[13]], q=v=>out.Q2(v,co),
   d0=[-16522n,-69007n,106029n,-1n,34708n,-24782n], slots=[0,1,2,3,8,9],
   extra=d0.map((d,k)=>({i:1,j:k+1,support:k===0?[[10,35,-d]]:[[35,10,d]]})),
   qt=v=>out.Q2(v,[...co,...extra]),
   layers=w.P.map((s,i)=>s<4?z.E:s<6?z.eA:z.eJ),
   zero=()=>w.n.map(w.zero), one=(s,j)=>w.one(s,w.unit(w.n[s],j)),
   sr=(v,y)=>v.reduce((r,x,i)=>r+w.dot(x,y[w.pm[i]]),0n), same=(a,b)=>a.every((v,i)=>v.every((x,j)=>x===b[i][j]));
 const P=w.P.map(i=>f.big(z.type(i,[3]))), CO=P.map((_,i)=>f.coords(P[i],w.n[i])),
   B=P.map((_,s)=>P[s].map(v=>({v,raw:q(w.one(s,v))})));
 let old=0n, nxt=0n, seven=0n, cross=0n, H2=0n, nP=0, graph=0, scalar=0, rankP=0,rankX=0, ppCases={};
 const Ys=zero(), Yb=zero();for(let j=32;j<36;j++)Ys[4][j]=1n;
 for(const [k,s]of slots.entries())for(const j of [41,43])Yb[w.pm[s]][j]=-d0[k];
function H7(v){const U=zero(),a=v[0].slice(32,36).reduce((s,x)=>s+x,0n), b=v[8][39];
 U[10][39]=-a;for(let i=32;i<36;i++)U[4][i]=b;return U;}
 function H(v){
   const a=sr(v,Ys), b=sr(v,Yb);
   return Yb.map((W,i)=>W.map((x,j)=>a*x-b*Ys[i][j]));
 }
 // Physical word projection at 10 times the requested operator; pure equality counts.
 function pp(a,s,head){
   const e=w.P[s]&1;
   if(a.kind==='scalar')return [[a.mask.includes(head)!==!!e?10n:0n]];
   const g0=z.graphmark(a.A,head,false), W=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>BigInt(10*(i===j)-2)));
   let K=W.map(r=>r.map(()=>0n)), edge=null;
   if(g0.length===4)K=W;
   else if(g0.length===1){const r=g0[0].map(BigInt);edge=[-r.reduce((x,y)=>x+y,0n),...r];K=edge.map(x=>edge.map(y=>5n*x*y));}
   if(e)K=W.map((u,i)=>u.map((x,j)=>x-K[i][j]));
   const key=head+':'+a.kind+':'+e+':'+g0.length;
   ppCases[key]=1+(ppCases[key]||0);
   for(let i=0;i<5;i++)for(let j=0;j<5;j++)if(K[i][j]!==K[j][i]||w.dot(K[i],K[j])!==10n*K[i][j])
      throw Error('mark projector fails word equality idempotence');
   return K;
 }
 function rooted(v,a,s){
   if(a.kind==='scalar')return v;
   return (w.P[s]&1)?v.slice(1).map(x=>x-v[0]):v.slice(1);
 }
 function toWords5(V){
   let flat=[];
   for(const [i,s]of w.P.entries()){
     let off=0;
     for(const a of layers[i]){
       const v=V[i].slice(off,off+a.d);off+=a.d;
       if(a.kind==='scalar'){flat.push(5n*v[0]);continue;}
       const m=v.reduce((r,x)=>r+x,0n);
       if(s&1)flat.push(-m,...v.map(x=>5n*x-m));
       else flat.push(-5n*m,...v.map(x=>5n*x));
     }
     if(off!==w.n[i])throw Error('wrong original word stock width');
   }
   return flat;
 }
 for(const [s,C]of layers.entries()){
   let off=0;
   for(const a of C){
    if(a.kind==='graph')graph++;else scalar++;
    const rows=pp(a,s,3), R2=pp(a,s,2);
    const tr=A=>A.reduce((t,v,j)=>t+v[j],0n);
    rankP+=Number(tr(rows)/10n);rankX+=Number(tr(R2)/10n);
    for(const v of rows){
      const pr=rooted(v,a,s), raw=w.zero(w.n[s]);pr.forEach((x,j)=>raw[off+j]=x);
      const coef=CO[s](raw);let f0=zero();
      for(const [j,g]of w.sp(coef))f0=f0.map((u,i)=>w.add(u,B[s][j].raw[i],g));
      const h=H(w.one(s,raw)), f1=f0.map((u,i)=>w.add(u.slice(),h[i]));
      const o=toWords5(f0), p=toWords5(f1), cn=toWords5(h), j=H7(w.one(s,raw));
      const p7=toWords5(f0.map((v,i)=>w.add(v.slice(),j[i],2n)));seven+=w.dot(p7,p7);
      if(o.length!==1056||p.some((x,i)=>x!==o[i]+cn[i]))throw Error('bad physical coefficient embedding');
      old+=w.dot(o,o);nxt+=w.dot(p,p);cross+=w.dot(o,cn);H2+=w.dot(cn,cn);nP++;
    }
    off+=a.d;
   }
 }
 if(rankP!==456||rankX!==456||nP!==1056)throw Error('wrong physical projector rank');
 progress('full marked physical word collision');
 // Independent graph and held controls at the exact same receiver and frozen rows.
 const vv=one(0,33), yy=one(3,41), ww=one(0,26), q7=v=>out.Q2(v,[...co,{i:1,j:5,support:[[35,9,2n]]}]);
 for(const v of [vv,yy,ww])if(!same(q7(v),q(v).map((u,i)=>w.add(u.slice(),H7(v)[i],2n))))throw Error('not METRIC38 signed graph');
 if(seven-old!==-10000n||q7(vv)[7][41]||q7(yy)[4][33]||q7(ww)[0][21]!==-1n)throw Error('wrong seventh norm or held read');
 for(const v of [vv,yy,ww])if(!same(qt(v),q(v).map((u,i)=>w.add(u.slice(),H(v)[i]))))throw Error('not ENTRY33 signed graph');
 if(q(vv)[7][41]||qt(vv)[7][41]!==1n||q(yy)[4][33]||qt(yy)[4][33]!==-1n||q(ww)[0][21]!==-1n||qt(ww)[0][21]!==-1n)
   throw Error('wrong named W plus held countermodel');
 const r2=d0.reduce((r,x)=>r+x*x,0n), diff=2500n*(6n*r2-12n*(d0[0]+d0[5]));
 if(nxt-old!==diff||nxt-old!==2n*cross+H2||H2!==2500n*6n*r2||cross!==-2500n*6n*(d0[0]+d0[5]))
   throw Error('collision disagrees with independent six-mode Euclidean formula');
 if(old!==40395500n||seven!==40385500n||nxt!==271439541960500n)throw Error('wrong finite metric values');
 const direct=gram39(layers,B,w,toWords5,H7);
 if(direct[0]!==old||direct[1]!==seven)throw Error('independent block-gram trace mismatch');
 const ord=(a,p)=>{let j=0;while(a%p===0n){j++;a/=p;}return j;};
 return {physicalInputs:nP,graph,scalar,rankP,rankX,ppCases,independentBlockGram:direct.map(String),C0:String(old),C1:String(nxt),C7:String(seven),delta7:String(seven-old),delta:String(diff),cross:String(cross),H2:String(H2),
  valuations:Object.fromEntries([2n,3n,5n,7n,11n,13n,17n,19n,23n,37n,59n,173n,467n].map(p=>[String(p),[ord(old,p),ord(nxt,p),ord(seven,p)]]))};
}

function gram39(layers,B,w,toWords5,H7){
 function det(M){if(!M.length)return 1n;
  return M[0].reduce((r,x,j)=>r+((j&1)?-x:x)*det(M.slice(1).map(u=>u.filter((_,k)=>k!==j))),0n);
 }
 function grams(P){return P.map(v=>P.map(u=>w.dot(v,u)));}
 const F=[0n,0n];let handled=0;
 for(const [s,C] of layers.entries()){
  let off=0;
  for(const a of C){
   let L=B[s].filter(({v})=>v.slice(off,off+a.d).some(Boolean));
   if(L.some(({v})=>v.some((x,i)=>x&&(i<off||i>=off+a.d))))throw Error('unexpected crossing in literal P basis');
   off+=a.d;if(!L.length)continue;
   handled+=L.length;
   const G=grams(L.map(({v})=>toWords5(w.one(s,v)))), D=det(G);
   if(D<=0n)throw Error('nonpositive literal Gram');
   const C=G.map((v,i)=>v.map((_,j)=>((i+j)&1?-1n:1n)*det(G.filter((_,k)=>k!==i).map(u=>u.filter((_,k)=>k!==j)))));
   for(let h=0;h<2;h++){
    const F2=grams(L.map(({v,raw})=>{if(!h)return toWords5(raw);const H=H7(w.one(s,v));return toWords5(raw.map((u,i)=>w.add(u.slice(),H[i],2n)));}));
    const N=2500n*C.reduce((t,r,i)=>t+w.dot(r,F2[i]),0n);
    if(N%D)throw Error('block gram denominator not cleared');F[h]+=N/D;
   }
  }
 }
 if(handled!==456)throw Error('wrong block-gram source dimension');
 return F;
}

if(require.main===module){
 const fs=require('node:fs'), crypto=require('node:crypto'), files=process.argv.slice(2);
 const pins=[
   'e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93',
   '6e60551abe5ece6be170b5b3cd3254f2b4a03231','5bfdcda3130ace3ce3671444882e0fb5add23fe7',
   '4f8479776deb26dcb086e4b751b2b1c1ad38b71a','2eb2fd3e7697220d80fe8a58e2b364be239e489c',
   '6466990b322bf5b560f12a62bab930aa28b7e556'
 ];
 if(files.length!==pins.length)throw Error('Usage: node finite-word-metric-collision39.js rebuild-joint-uw32.js outgoing.js exceptional.js clean.js old-max9.json scalar-obstruction.js');
 const data=files.map((p,i)=>{
   const bytes=fs.readFileSync(p);
   const id=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
   if(id!==pins[i])throw Error('source blob does not match pin '+pins[i]);
   return bytes.toString('utf8');
 });
 process.stdout.write(JSON.stringify(countMetric39(...data),null,2)+'\n');
}
module.exports={countMetric39};
