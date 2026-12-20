// Usage: node this.js exceptional44.js clean540.js cleanSharp.js joint96.js common-certificate.json
// Pinned public input commit d06538cfddd4c3744e62a5e4a090a937ccd5cdc3.
"use strict";
const fs=require("fs"),[Er,base,sharp,joint,commonJSON]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
const assert=(x,s)=>{if(!x)throw Error(s)};
const ei=Er.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas=");
assert(ei>=0,"wrong E source");
const E=new Function(Er.slice(0,ei).replace(" return {frames:base.frames,masks:scalarDonors"," return {R:Q,frames:base.frames,masks:scalarDonors")+
 "\nconst G=degreeOneNaturalCompanionQuartets(),A=graphQuartetOrbitClasses(1,G);return A.allBad.map(a=>[a,complementaryCoordinatePacket(G,a)]);")();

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

const pf=a=>a.length?a.flatMap((x,i)=>pf(a.filter((_,j)=>j!==i)).map(v=>[x,...v])):[[]];
const templ=pf([1,2,4,8]), hg=[];
for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])hg.push([a^p,2,d^q,8]);
const LC=(A,B)=>B.map(x=>FR(A,x)), fcode=A=>A.reduce((r,x,i)=>r*16+x,0), fstr=n=>[n>>12,(n>>8)&15,(n>>4)&15,n&15];
function phys(rep, group=hg){
 const orbits=new Map();
 for(const t of templ){const l=LC(t,rep),h=group.map(g=>fcode(LC(l,g))).sort((a,b)=>a-b);orbits.set(h[0],h);}
 return orbits;
}
function inventory(C,E){
 const seen=new Set(), erep=new Set(E.flatMap(t=>t[1].frames.map(fcode))), raw=[];
 let n=0;
 for(const t of C){
  const rr=phys(t.rep);
  if(rr.size!==t.n)throw Error('wrong count in physical atlas '+t.rep);
  n+=rr.size;
  if(![...rr.values()].some(v=>JSON.stringify(v)===JSON.stringify(t.frames.map(fcode).sort((a,b)=>a-b))))throw Error('raw ordered matrices have no actual physical carrier');
  for(const [k,L]of rr)for(const a of L){
   if(seen.has(a))throw Error('duplicate clean footprint');
   if(erep.has(a))throw Error('reused E footprint');
   seen.add(a);
  }
  if([[1,7,2,8],[1,15,2,4],[1,15,2,7]].some(a=>a.join()===t.rep.join()))raw.push([t.rep,[...rr.keys()].sort((a,b)=>a-b).map(fstr)]);
 }
 if(n!==660||erep.size!==96||seen.size!==15840)throw Error('wrong physical slot count');
 return {n,Eraw:erep.size,cleanRaw:seen.size,raw};
}


const common=JSON.parse(commonJSON), C=cleanFrames(base,sharp,joint);
assert(C.length===46&&E.length===24,"wrong approved clean and exceptional sets");
const inventoryResult=inventory(C,E);
const e=chargeRow(E[0][1].frames,true);
for(const [_,P]of E){
 assert(P.masks.flat().every((a,j)=>[...a].sort((a,b)=>a-b).join()===[...scalar[j+4]].sort((a,b)=>a-b).join()),"actual scalar mask drift");
 const z=chargeRow(P.frames,true);assert(z.every((a,j)=>a===e[j]),"E charge mismatch");
}
for(const t of C)t.ch=chargeRow(t.frames,false);
const W=maskOf([4,9,12]),chW=key(W,W), score=(ch)=>-11*ch[chA]+18*ch[chC];
assert(e[chA]===2&&e[chW]===2&&e[chC]===3&&score(e)===32&&Math.min(...C.map(t=>score(t.ch)))===-168,"wrong separating certificate");
const eligible=C.filter(t=>score(t.ch)+168<=408), budget=[];
function select(k,n,a,c,A,rem){
 if(n===0){if(a===-24*e[chA]&&c<=-24*e[chC])budget.push(A);return;}
 for(let j=k;j<eligible.length;j++){
  const t=eligible[j],loss=score(t.ch)+168;
  if(loss<=rem&&A.filter(x=>x===t).length<t.n)select(j,n-1,a+t.ch[chA],c+t.ch[chC],A.concat(t),rem-loss);
 }
}
select(0,7,0,0,[],408);
const passed=budget.filter(A=>e.every((x,j)=>24*x+A.reduce((s,t)=>s+t.ch[j],0)<=0));
const sh=passed.filter(A=>A.some(t=>t.rep.join()==="1,2,4,9"));
assert(budget.length===2505&&passed.length===316&&sh.length===12,"invalid pure census");
const pivot=v=>v.toString(2).length-1;
function bas0(A){const P=[];for(let v of A){while(v){const k=pivot(v);if(!P[k]){P[k]=v;break;}v^=P[k];}}return P;}
const bas=A=>bas0(A).filter(Boolean), rank=A=>bas(A).length;
const encode=v=>v.reduce((a,x,j)=>(x%2)?a|(1n<<BigInt(j)):a,0n);
function act(v,B){let y=0n;while(v){const l=v&-v;y^=B[pivot(l)];v^=l;}return y;}
const z0=n=>Array.from({length:n},()=>Array(n).fill(0));
function fourth(t){const A=z0(96);for(const [j,T]of t.local4.entries())for(let x=0;x<4;x++)for(let y=0;y<4;y++)A[4*j+x][4*j+y]=T[x][y];for(const [i,j,x]of t.changes)A[i][j]+=x;return A;}
const comp=Q=>Q.map((u,i)=>u.map((_,j)=>+(i===j)-Q[j][i]));
function marked(t,r,Q,s,E){
 const F=t.frames,out=[];
 for(let j=0;j<F.length+(E?scalar.length:0);j++){
  const op=j<F.length?(l)=>mark(F[j],l,s):(l)=>hs(j-F.length,l,s);
  const local=(r?[r,...Q]:Q).reduce((a,l)=>a&op(l),j<F.length?65535:3);
  const off=j<F.length?4*j:4*F.length+j-F.length;
  for(const a of bas(ls(local).map(BigInt)))out.push(a<<BigInt(off));
 }
 return out;
}
const ms=Array.from({length:128},(_,z)=>lab.filter((_,j)=>(z>>j)&1));
function unique(A){
 const M=new Map(),W=[],I=A.map(U=>{
  const B=bas0(U);
  for(let i=0;i<B.length;i++)if(B[i])for(let j=i+1;j<B.length;j++)if((B[j]??0n)&(1n<<BigInt(i)))B[j]^=B[i];
  const C=B.filter(Boolean), k=C.map(x=>x.toString(16)).join();
  if(M.has(k))return M.get(k);const j=W.length;M.set(k,j);W.push(C);return j;
 });
 const D=W.map((u,i)=>W.slice(0,i+1).map(v=>rank(u.concat(v))));
 return (a,b)=>{const u=I[a],v=I[b];return D[Math.max(u,v)][Math.min(u,v)];};
}
function scan(t,isE,q){
 const result=[[],[]];
 for(let s=0;s<2;s++){
  const H=(s?comp(q):q).map(encode), U=H.map((v,i)=>v^(1n<<BigInt(i)));
  for(const r of [3,2]){
   const W=ms.map(k=>marked(t,r,k,s,isE));
   for(const [neg,R]of [H,U].entries()){
    const M=unique(W.map(K=>K.map(v=>act(v,R)))), Y=new Uint8Array(8256);
    let z=0;for(let i=0;i<128;i++)for(let j=0;j<=i;j++)Y[z++]=M(i,j);result[neg].push(Y);
   }
  }
 }
 return result;
}
const posNeg=scan(E[0][1],true,E[0][1].R[2]);
for(const [_,t]of E.slice(1)){
 const X=scan(t,true,t.R[2]);
 assert(X.every((v,k)=>v.every((A,s)=>A.every((x,j)=>x===posNeg[k][s][j]))),"mismatch of true signed E profiles");
}
function del(T){return T.map(A=>Int16Array.from(A[0],(x,i)=>x-A[1][i]+A[2][i]-A[3][i]));}
const DE=del(posNeg), used=new Set(passed.flat());
for(const t of used)t.projected=del(scan(t,false,fourth(t)));
function test(A){
 let positive=false,kernel=false,negative=false,complementKernel=false;
 for(let j=0;j<8256;j++){
 const u=24*e[j]+A.reduce((s,t)=>s+t.ch[j],0),
   p=24*DE[0][j]+A.reduce((s,t)=>s+t.projected[0][j],0),
   q=24*DE[1][j]+A.reduce((s,t)=>s+t.projected[1][j],0);
 if(p>0)positive=true;if(u-p>0)kernel=true;
 if(q>0)negative=true;if(u-q>0)complementKernel=true;
 }
 return [positive,kernel,negative,complementKernel];
}
const table=passed.map(A=>[A,test(A)]), notPos=table.filter(z=>!z[1][0]), notNeg=table.filter(z=>!z[1][2]&&!z[1][3]);
const survivors=table.filter(z=>z[1].every(v=>!v)).map(([m])=>m.map(x=>x.rep));
assert(survivors.length===11&&notPos.length===11&&notNeg.length===316&&notPos.every(([A])=>A.every(t=>t.rep.join()!=="1,2,4,9")),"wrong projected menu counts");
assert(JSON.stringify(survivors)===JSON.stringify(common.rankScreen.yes),"ordered genuine roster differs");
console.log(JSON.stringify({counts:[budget.length,passed.length,notPos.length,survivors.length],usedTypes:used.size,recoveredRejected:sh.length,rawGaugeECount:E.length,
 rightH24Census:inventoryResult.n,cleanRaw:inventoryResult.cleanRaw,survivors},null,2));
