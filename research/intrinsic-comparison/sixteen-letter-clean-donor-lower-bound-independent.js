// Usage: node this.js exceptional44.js clean540.js cleanSharp.js joint96.js
// Pinned public input commit d06538cfddd4c3744e62a5e4a090a937ccd5cdc3.
"use strict";
const fs=require("fs"),[Er,base,sharp,joint]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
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

const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), zero=n=>Array.from({length:n},()=>Array(n).fill(0));
function d4(t){const A=zero(96);for(let z=0;z<24;z++)for(let i=0;i<4;i++)for(let j=0;j<4;j++)A[4*z+i][4*z+j]=t.local4[z][i][j];for(const [i,j,x]of t.changes)A[i][j]+=x;return A;}
const comp=Q=>Q.map((u,i)=>u.map((_,j)=>+(i===j)-Q[j][i]));
function rowsForWord(t,r,K,s,E) {
 const result=[],n=4*t.frames.length+(E?scalar.length:0);
 for(const [j,g]of t.frames.entries()){
  const b=K.concat(r).map(l=>FR(g,l)),edge=b.filter(l=>ec.has(l));let v=[];
  if(s){
   if(b.includes(15))continue;
   const C=Array.from({length:5},(_,i)=>i);
   for(const l of edge){const u=vx.findIndex((a,i)=>vx.slice(i+1).some(f=>(f^a)===l)),v=vx.findIndex((a,j)=>j>u&&(a^vx[u])===l),a=C[u],p=C[v];for(let z=0;z<5;z++)if(C[z]===p)C[z]=a;}
   for(const k of new Set(C))if(k!==C[0])v.push(vx.slice(1).map((_,u)=>+(C[u+1]===k)));
  }else{
   if(b.some(l=>l!==15&&!ec.has(l)))continue;if(!edge.length)v=id(4);
   else if(edge.every(l=>l===edge[0])){
    const l=edge[0],u=vx.findIndex((a,i)=>vx.slice(i+1).some(f=>(f^a)===l)),w=vx.findIndex((a,j)=>j>u&&(a^vx[u])===l);
    v=[vx.slice(1).map((_,k)=>+(k+1===w)-+(k+1===u))];
   }
  }
  for(const a of v){const b=Array(n).fill(0);for(let k=0;k<4;k++)b[4*j+k]=a[k];result.push(b);}
 }
 if(E)for(let j=0;j<scalar.length;j++)if(K.concat(r).every(l=>scalar[j].includes(l)!==!!s)){const u=Array(n).fill(0);u[4*t.frames.length+j]=1;result.push(u);}
 return result;
}
function r2(A){
 const P=[];for(let v of A){while(v){const k=v.toString(2).length-1;if(!P[k]){P[k]=v;break;}v^=P[k];}}
 return P.filter(Boolean).length;
}
const encode=v=>v.reduce((a,x,j)=>(x%2)?a|(1n<<BigInt(j)):a,0n);
const m2=(u,B)=>u.reduce((a,x,i)=>(x%2)?a^B[i]:a,0n);
const mq=(u,B)=>u.reduce((a,x,i)=>{if(x)for(let j=0;j<a.length;j++)a[j]+=x*B[i][j];return a;},Array(B.length).fill(0));
function rq(A) {
 const B=A.map(u=>u.map(BigInt));let h=0;
 for(let j=0;B.length&&j<B[0].length&&h<B.length;j++){
  const i=B.findIndex((u,k)=>k>=h&&u[j]);if(i<0)continue;[B[i],B[h]]=[B[h],B[i]];
  for(let k=h+1;k<B.length;k++)if(B[k][j]){
   const u=B[h][j],w=B[k][j];for(let t=j;t<B[k].length;t++)B[k][t]=u*B[k][t]-w*B[h][t];
   let g=0n;for(let t=j+1;t<B[k].length;t++){let y=B[k][t];while(y)[g,y]=[y,g%y];}if(g<0n)g=-g;if(g>1n)for(let t=j+1;t<B[k].length;t++)B[k][t]/=g;
  }
  h++;
 }
 return h;
}
function unitSmith(A) {
 if(!A.length)return 0;
 const Z=A.map(u=>u.map(BigInt));
 let k=0;
 for(;k<Math.min(Z.length,Z[0].length);k++){
  let h=-1,b=-1;
  for(let j=k;j<Z[0].length&&b<0;j++)for(let i=k;i<Z.length;i++)if(Z[i][j]===1n||Z[i][j]===-1n){h=i;b=j;break;}
  if(b<0)break;
  [Z[k],Z[h]]=[Z[h],Z[k]];
  for(const z of Z)[z[k],z[b]]=[z[b],z[k]];
  for(let i=k+1;i<Z.length;i++){const c=Z[i][k]*Z[k][k];if(c)for(let j=k;j<Z[i].length;j++)Z[i][j]-=c*Z[k][j];}
 }
 for(let i=k;i<Z.length;i++)for(let j=k;j<Z[i].length;j++)if(Z[i][j])throw Error("nonprimitive projected image");
 return k;
}
function projected(t,q,E){
 const W=[[1,12],[4,5,12]];
 return [0,1].map(s=>{const Q=s?comp(q):q,B=Q.map(encode);
  return [3,2].map(r=>{const U=W.flatMap(w=>rowsForWord(t,r,w,s,E));
   const V=U.map(u=>m2(u,B)), UQ=U.map(u=>mq(u,Q));
   return {f2:r2(V),rational:rq(UQ), primitive:unitSmith(UQ)};
  });
 });
}

assert(E.length===24,"wrong E inventory");
const C=cleanFrames(base,sharp,joint);
assert(C.length===46,"wrong approved donor menu");
const inventoryResult=inventory(C,E);
const e=chargeRow(E[0][1].frames,true);
for(const [rep,P]of E){
 assert(P.masks.flat().every((a,j)=>[...a].sort((a,b)=>a-b).join()===[...scalar[j+4]].sort((a,b)=>a-b).join()),"actual scalar mask drift");
 const z=chargeRow(P.frames,true);assert(z.every((a,j)=>a===e[j]),"E charge mismatch at "+rep);
}
const W=maskOf([4,9,12]),chW=key(W,W);
for(const t of C)t.ch=chargeRow(t.frames,false);
const score=(ch)=>-11*ch[chA]+18*ch[chC], S=C.map(t=>[t.rep.join(),t.n,t.ch[chA],t.ch[chW],t.ch[chC],score(t.ch)]);
assert(e[chA]===2&&e[chW]===2&&e[chC]===3&&score(e)===32&&Math.min(...S.map(z=>z.at(-1)))===-168,"wrong separating certificate");
const G=C.filter(t=>score(t.ch)<=-96);
const W5=[];
function five(k,n,a,c,A,rem){
 if(n===0){if(a===-24*e[chA]&&c<=-24*e[chC])W5.push(A);return;}
 for(let j=k;j<G.length;j++){
  const t=G[j],loss=score(t.ch)+168;
  if(loss<=rem&&A.filter(x=>x===t).length<t.n)five(j,n-1,a+t.ch[chA],c+t.ch[chC],A.concat(t),rem-loss);
 }
}
five(0,5,0,0,[],72);
const summ=v=>({max:Math.max(...v),zeros:v.filter(x=>!x).length});
const outcomes=W5.map(A=>({roles:A.map(t=>t.rep.join()),...summ(e.map((x,j)=>24*x+A.reduce((s,t)=>s+t.ch[j],0)))}));
const good=outcomes.filter(z=>z.max===0);
assert(outcomes.length===10&&good.length===2&&good.every(z=>z.roles.slice(0,4).every(r=>r==="1,7,2,8"))&&good.map(z=>z.roles[4]).join(";")==="1,15,2,4;1,15,2,7","wrong five-donor census");
const wantE=[[9,4],[10,13]],check=(M,exact)=>M.every((row,s)=>row.every((m,j)=>m.f2===exact[s][j]&&m.rational===exact[s][j]&&m.primitive===exact[s][j]));
for(const [rep,t]of E)assert(check(projected(t,t.R[2],true),wantE),"unverified frozen E projection "+rep);
const projTest=[];
for(const k of ["1,7,2,8","1,15,2,4","1,15,2,7"]){
 const t=C.find(x=>x.rep.join()===k), W=projected(t,d4(t),false);
 assert(check(W,k==="1,7,2,8"?[[0,0],[24,48]]:[[0,0],[52,0]]),"wrong original projected donor rank");
 projTest.push([k,W]);
}

const Data={C,es:[e],a:chA,c:chC};
const seven=(()=>{

const C=Data.C,e=Data.es[0], ca=Data.a,cc=Data.c, score=(ch)=>-11*ch[ca]+18*ch[cc];
const G=C.filter(x=>score(x.ch)+168<=240);
const W6=[];
function six(k,n,aa,c,arr,rem){
 if(n==0){if(aa===-24*e[ca]&&c<=-24*e[cc])W6.push(arr);return;}
 for(let j=k;j<G.length;j++){
  const t=G[j];let c0=score(t.ch)+168;
  if(c0>rem||arr.filter(x=>x===t).length===t.n)continue;
  six(j,n-1,aa+t.ch[ca],c+t.ch[cc],[...arr,t],rem-c0);
 }
}
six(0,6,0,0,[],240);
const passed=W6.filter(A=>e.every((x,j)=>24*x+A.reduce((s,t)=>s+t.ch[j],0)<=0));

function modularBasis(A) {
 const P=[];for(let v of A){while(v){const k=v.toString(2).length-1;if(!P[k]){P[k]=v;break;}v^=P[k];}}
 return P.filter(Boolean);
}
function kernelF2(A,op){
 const P=[],K=[], src=modularBasis(A); const act=v=>op.reduce((a,x,i)=>(v&(1n<<BigInt(i)))?a^x:a,0n);
 for(const a of src){let v=a,w=act(v);while(w){const k=w.toString(2).length-1;if(!P[k]){P[k]=[v,w];break;}v^=P[k][0];w^=P[k][1];}
  if(!w){if(!v||act(v))throw Error("bad actual kernel vector");K.push(v);}
 }
 if(K.length!==r2(K)||K.length+P.filter(Boolean).length!==src.length)throw Error("wrong direct kernel complement");
 return K.length;
}
const is0=v=>v.every(x=>x===0n);
function reducePaired(A,U,strict) {
 const Z=A.map(u=>u.map(BigInt)), V=U.map(u=>u.map(BigInt));let k=0;
 if(!A.length)return {head:[],tail:[]};
 for(;k<Math.min(Z.length,Z[0].length);k++){
  let h=-1,b=-1;
  for(let j=k;j<Z[0].length&&b<0;j++)for(let i=k;i<Z.length;i++)if(Z[i][j]===1n||Z[i][j]===-1n){h=i;b=j;break;}
  if(b<0)break;
  [Z[k],Z[h]]=[Z[h],Z[k]];[V[k],V[h]]=[V[h],V[k]];
  for(const z of Z)[z[k],z[b]]=[z[b],z[k]];
  for(let i=k+1;i<Z.length;i++){const c=Z[i][k]*Z[k][k];if(c){for(let j=k;j<Z[i].length;j++)Z[i][j]-=c*Z[k][j];for(let j=0;j<V[i].length;j++)V[i][j]-=c*V[k][j];}}
 }
 for(let i=k;i<Z.length;i++)for(let j=k;j<Z[i].length;j++)if(Z[i][j]){if(strict)throw Error("nonprimitive actual paired elimination");return null;}
 return {head:V.slice(0,k),tail:V.slice(k)};
}
function actBig(u,Q){return u.reduce((a,x,i)=>{if(x)for(let j=0;j<a.length;j++)a[j]+=x*BigInt(Q[i][j]);return a;},Array(Q.length).fill(0n));}
function kernelInt(A,Q){
 const r=reducePaired(A,A,true);if(!r.tail.every(is0))throw Error("source was not a primitive basis");
 const B=r.head.map(u=>actBig(u,Q)),w=reducePaired(B,r.head,false);
 if(!w)return null;
 if(!w.tail.every(u=>is0(actBig(u,Q))))throw Error("actual kernel basis failed");
 if(w.tail.length>0&&unitSmith(w.tail)!==w.tail.length)throw Error("kernel lattice not primitive");
 return w.tail.length;
}
const Words=[[[1,12],[4,5,12]],[[1,9,12],[4,5,9,12]],[[1,4],[12]]];
function tests(t,q,E){
 return Words.map((W,k)=>[0,1].map(s=>{const Q=s?comp(q):q,B=Q.map(encode);
  return [3,2].map(r=>{const U=W.flatMap(w=>rowsForWord(t,r,w,s,E));
   if(k===2)return [kernelF2(U.map(encode),B), kernelInt(U,Q)];
   return [r2(U.map(u=>m2(u,B))), reducePaired(U.map(u=>mq(u,Q)),U,false)?.head.length??null];
  });
 }));
}
const uniq=[...new Set(passed.flat())], allE=E.map(z=>tests(z[1],z[1].R[2],true)), data=uniq.map(t=>[t.rep,tests(t,d4(t),false)]);
const charge=(a,k)=>a[k].reduce((z,row)=>z+row[0][0]-row[1][0],0);
const eTotals=Words.map((_,k)=>allE.reduce((z,a)=>z+charge(a,k),0)), dc=new Map(data.map(([t,a])=>[t.join(),Words.map((_,k)=>charge(a,k))]));
const res=passed.map(A=>[A.map(t=>t.rep.join()),eTotals.map((z,k)=>z+A.reduce((s,t)=>s+dc.get(t.rep.join())[k],0))]);
return {num:W6.length,pre:passed.length, e:[...new Set(allE.map(JSON.stringify))].map(JSON.parse), data, eTotals, dc:[...dc],res};

})();
const pass6=seven.res.filter(([_,v])=>v[0]<=0&&v[1]<=0);
const agrees=a=>a.every(W=>W.every(sign=>sign.every(([f,z])=>f===z)));
assert(seven.num===91&&seven.pre===11&&pass6.length===4&&pass6.every(([_,v])=>v.join()==="0,0,24"),"wrong stronger six-menu census");
assert(seven.e.every(agrees)&&seven.data.every(([_,v])=>agrees(v)),"integer rows fail primitive projected image/kernel certificate");
console.log(JSON.stringify({inventoryResult,E:[e[chA],e[chW],e[chC],score(e)],completeScoreTable:S,outcomes,
 projectedE:wantE,projTest,strictCharge:24*2+4*(-24)+52,
 sixWordData:seven,sixLast:pass6},null,2));
