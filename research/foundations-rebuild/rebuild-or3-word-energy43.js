"use strict";
// Node.js. Arguments: intrinsic-comparison directory; optional routing41.js and robustness42.js paths, in that order.
const fs=require("node:fs"),path=require("node:path"),{createHash}=require("node:crypto");
const base42=process.argv[4]||path.join(__dirname,"rebuild-or3-repair-robustness42.js");
const base41=process.argv[3]||path.join(__dirname,"rebuild-or3-routing41.js");
const buf=fs.readFileSync(base42);
const sha=createHash("sha1").update("blob "+buf.length+"\0").update(buf).digest("hex");
if(sha!=="0dd8ba279b30ea019bf526e14f6d821315482851")throw Error("wrong public robustness42 source");

const chart=String.raw`
 let routeChecks=0,routeCarries=0,wordChecks=0,repairChecks=0,repairEntries=0,metricEdges=0;
 const peaks=[],wordFactors=[];
 const metric=charts.map(G=>wordMetric43(G.D,G.P));
 for(const M of metric)ck([M.s,M.t,M.u].map(x=>x.join()).join(';')==='124,315;124,315;509,315','moved physical word Gram changed');
 for(const [i,j] of pairs){
  const P=E[[i,j]].P;
  ck(EQ(bmm(bmm(P,metric[j].G),tr(P)),metric[i].G),'actual edge is not a word isometry on the stable OR3 readers');
  metricEdges++;
 }
 for(const G of charts){
  const read=M=>M.flatMap((r,i)=>zz(r)?[]:[[i>>2,dot0(r,r)]]);
  const aa=read(G.K.BA),bb1=read(G.K.BB);
  const dis=aa.concat(bb1).map(z=>z[0]);
  ck(new Set(dis).size===dis.length&&(G.axis[0]>>2)!==(G.axis[1]>>2),'A/B overlap a physical graph frame');
  ck(aa.reduce((z,r)=>z+r[1],0n)===54n&&bb1.reduce((z,r)=>z+r[1],0n)===18n,
    'raw word-norm factor changed under physical transport');
  wordFactors.push({pole:G.O.pole,A:aa.map(z=>z[0]),B:bb1.map(z=>z[0])});
 }
 for(const [widx,route] of routes41.entries()){
  const weights=weightPolicies42[widx];
  const pair=charts.map(G=>[assemble(G,false,G.order,route,weights),assemble(G,true,G.order,route,weights)]);
  for(const [u,v]of pair){
   ck(altSM(u).map(String).join()==='1,1,1,1,1,1,1,7'&&altSM(v).map(String).join()==='1,1,1,1,1,1,1,1',
    'metric candidate lost its old or repaired factors');
   ck(I.every(i=>I.every(j=>u[i][j]===v[i][j]&&v[i][j]===H0[i][j])),
    'the anchored 85-reader block moved');
  }
  for(const [i,j] of pairs)for(const z of [0,1]){
   const M=full(E[[i,j]].P);
   ck(EQ(bmm(bmm(M,pair[j][z]),tr(M)),pair[i][z]),'literal metric-candidate four-pole edge');
   routeChecks+=181*181;
  }
  let peak=0n;
  for(const G of charts){
   for(const slot of route){
    const {target,mate}=targetTypes41[slot],C=outer(G.P.f3,t3),CM=dual(C);
    routeCarries+=carry(G.A,target,C)+carry(mate,G.B,CM);
    ck(G.P.z2.every(z=>zz(vp(z,C))),'rerouting changes a dyadic tester');
    wordChecks++;
   }
   for(let i=0;i<4;i++)for(const [z,j] of [0,4].entries()){
    const M=G.K.BA.map((row,l)=>row.map((v,k)=>(j===0?a[i]:0n)*v+weights[i][z]*G.K.BB[l][k]));
    const MT=dual(M);
    repairChecks+=carry(G.K.out[0],G.B,M)+carry(G.A,G.K.out[1],MT);
    ck(G.P.z2.every(q=>zz(vp(q,MT))),'metric candidate changed raw dyadic tester');
    for(let r=0;r<M.length;r++)for(let q=0;q<64;q++){
     repairEntries++;
     const u=M[r][q]<0n?-M[r][q]:M[r][q];if(u>peak)peak=u;
    }
   }
  }
  ck(peak===590n,'metric candidate changed original raw correction peak');
  peaks.push(String(peak));
 }
`;
const work=String.raw`
function rational43(){
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);for(;b;)[a,b]=[b,a%b];return a;};
 const q=(n,d=1n)=>{if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const sub=(a,b)=>q(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
 const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]), div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
 const dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0n);
 const solve=(M,U)=>{
  const n=M.length, E=M.map((r,j)=>r.concat(U[j]).map(x=>q(x)));
  for(let j=0;j<n;j++){
    const p=E.findIndex((r,k)=>k>=j&&r[j][0]);if(p<0)throw Error('singular metric');
    [E[p],E[j]]=[E[j],E[p]];const x=E[j][j];E[j]=E[j].map(z=>div(z,x));
    for(let i=0;i<n;i++)if(i!==j&&E[i][j][0]){const a=E[i][j];E[i]=E[i].map((x,k)=>sub(x,mul(a,E[j][k])));}
  }
  return E.map(r=>r.slice(n));
 };
 const inDot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(x,b[i])),[0n,1n]);
 return {q,add,sub,mul,div,dot,solve,inDot};
}

function wordMetric43(D,P){
 const {q,add,sub,mul,div,dot,solve,inDot}=rational43(),n=D.length;
 const I=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
 const G=D.map(r=>D.map(s=>dot(r,s))),inv=solve(G,I);
 const f=D.map(r=>dot(r,P.f3)),a=D.map(r=>dot(r,P.A83));
 const dual=r=>inv.map(v=>inDot(v,r.map(x=>q(x))));
 const shade=row=>{
  const c=dual(row),u=D[0].map((_,j)=>inDot(c,D.map(v=>q(v[j]))));
  return {c,u};
 };
 const F=shade(f),A=shade(a);
 const same=(z,w)=>z[0]===w[0]&&z[1]===w[1];
 const gram=[inDot(F.u,F.u),inDot(F.u,A.u),inDot(A.u,A.u)];
 if(!same(gram[0],inDot(F.c,f.map(x=>q(x))))||
    !same(gram[1],inDot(A.c,f.map(x=>q(x))))||
    !same(gram[2],inDot(A.c,a.map(x=>q(x))))||
    D.some((r,i)=>!same(inDot(r.map(x=>q(x)),F.u),q(f[i])))||
    D.some((r,i)=>!same(inDot(r.map(x=>q(x)),A.u),q(a[i]))))
  throw Error("word projection and inverse-gram contractions disagree");
 const nrm=x=>inDot(x.map(v=>q(v)),dual(x));
 return {G,inv,f,a,s:gram[0],t:gram[1],u:gram[2],nrm};
}


function variational43(Y,T,CA,CB,A,s,t,u){
 const seq=n=>Array.from({length:n},(_,i)=>i),S=seq(6);
 const {q,add,sub,mul,div,dot,inDot}=rational43();
 const abs=x=>x<0n?-x:x;
 const mod=(a,p)=>(a%p+p)%p;
 const floor=(a,b)=>{if(b<0n)return floor(-a,-b);return (a-mod(a,b))/b;};
 const ceil=(a,b)=>-floor(-a,b);
 const square=x=>x*x;
 function scalar(y,z,w,alpha,beta,cap){
  const m=abs(z);let a=seq(Number(m)).map(BigInt).find(x=>mod(w-y*x,m)===0n);
  if(a===undefined)throw Error("nonprimitive prescribed route");
  const b=(w-y*a)/z;
  function I(v,d){
   if(d<0n)return I(-v,-d);
   return [ceil(-cap-v,d),floor(cap-v,d)];
  }
  const Q=y*y+z*z,P=(2n*a+alpha)*z-(2n*b+beta)*y,mid=floor(-P,2n*Q);
  let L=mid,H=mid+1n;
  if(cap!==null){
   const [l,h]=I(a,z),[r,k]=I(b,-y);
   L=l>r?l:r;H=h<k?h:k;
   if(L>H)return null;
  }
  const at=x=>[a+z*x,b-y*x];
  const val=(x,y)=>x*x+y*y+alpha*x+beta*y;
  const clip=x=>x<L?L:x>H?H:x;
  const candidates=[...new Set([clip(mid),clip(mid+1n)])].map(x=>[x,val(...at(x))]);
  const minimum=candidates.reduce((a,[,b])=>a===null||b<a?b:a,null);
  const args=candidates.filter(([,v])=>v===minimum).map(([z])=>z);
  // An independent exact progression check, never a 4-row brute-force product.
  let other=null, count=0;
  for(let n=L;n<=H;n++){
   const k=val(...at(n));
   if(other===null||k<other){other=k;count=1;}else if(k===other)count++;
  }
  if(other!==minimum||count!==args.length)throw Error("clipped integer quadratic not exact");
  const x=args[0], left=(cap!==null&&x===L)||Q*(2n*x-1n)+P<=0n, right=(cap!==null&&x===H)||Q*(2n*x+1n)+P>=0n;
  if(!left||!right)throw Error("failed discrete slope certificate");
  return {weights:at(x),v:minimum,count:args.length,poss:cap===null?null:Number(H-L+1n),
    certificate:(cap===null?["-inf","inf",Q,P,x]:[L,H,Q,P,x]).map(String)};
 }
 const weighted=seq(6).map(j=>dot(A,CA.map(r=>r[j]))),aSquare=dot(A,A);
 const route=(a,b)=>{const rest=S.filter(i=>i!==a&&i!==b);return [a,rest[0],rest[1],rest[2],b,rest[3]];};
 const energy=(a,b,score,raw)=>raw?q(score):add(q(aSquare*u[0],u[1]),add(q(2n*weighted[a]*t[0],t[1]),q(4n*score*s[0],s[1])));
 const compare=(x,y)=>x[0]*y[1]-y[0]*x[1];
 function table(cap,raw=false){
  const rows=[];
  for(const a of S)for(const b of S)if(a!==b){
   const parts=T.map((w,i)=>scalar(Y[a],Y[b],w,raw?0n:CB[i][a],raw?0n:CB[i][b],cap===null?null:BigInt(cap)));
   if(parts.some(r=>r===null))continue;
   const score=parts.reduce((s,r)=>s+r.v,0n),value=energy(a,b,score,raw);
   rows.push({a,b,route:route(a,b),weights:parts.map(r=>r.weights),certificates:parts.map(r=>r.certificate),
    score,value,poss:cap===null?null:parts.reduce((a,r)=>a*r.poss,1),ties:parts.reduce((a,r)=>a*r.count,1)});
  }
  rows.sort((a,b)=>Number(compare(a.value,b.value)>0n)-Number(compare(a.value,b.value)<0n));
  return rows;
 }
 function literal(a,b,weights,raw=false){
   const score=weights.reduce((v,[x,y],i)=>v+x*x+y*y+(raw?0n:CB[i][a]*x+CB[i][b]*y),0n);
   return energy(a,b,score,raw);
 }
 return {table,compare,literal,weighted};
}

assert0(stable[1].D.every(r=>!dot0(r,phi))&&stable[2].D.length===2,'known stable ports');
const ids=[...Array.from({length:75},(_,i)=>i),...Array.from({length:10},(_,i)=>171+i)];
const H=stableForm;
const A42=[172n,-97n,214n,295n], Bnom=[[1n,-2n],[2n,2n],[3n,-1n],[0n,4n]];
const state=response42(H,stable[1].D,AP.port,A42);
const mt=wordMetric43(stable[1].D,AP.port);
const snd=(r,s)=>r.length===s.length&&r.every((x,j)=>x===s[j]);
const fit=[mt.s,mt.t,mt.u].map(x=>x.map(String));
assert0(fit.map(r=>r.join()).join(';')==='124,315;124,315;509,315','wrong physical word Gram contractions');
const kAxes=stable[2].D.map(r=>r.findIndex(x=>x===1n));
assert0(kAxes[0]===83&&kAxes[1]===67&&stable[2].D.every(r=>r.filter(Boolean).length===1)&&
 (kAxes[0]>>2)!==(kAxes[1]>>2),'native stable positive root blocks must be orthogonal');
const pivot=mt.f.findIndex(x=>x===1n), read=j=>75+16*j+pivot;
assert0(pivot>=0,'word cue lacks a primitive old read');
const CA=Array.from({length:4},(_,i)=>donors.map((_,j)=>H[173+2*i][read(j)]));
const CB=Array.from({length:4},(_,i)=>donors.map((_,j)=>H[174+2*i][read(j)]));
const VAR=variational43(state.Y,state.T,CA,CB,A42,mt.s,mt.t,mt.u);
const cap3=VAR.table(3),cap4=VAR.table(4),cap590=VAR.table(590),raw4=VAR.table(4,true),raw590=VAR.table(590,true),unbounded=VAR.table(null);
const nominal={a:0,b:4,route:[0,1,2,3,4,5],weights:Bnom,value:VAR.literal(0,4,Bnom)};
const reverse={a:4,b:0,route:[4,1,2,3,0,5],weights:Bnom.map(([a,b])=>[b,a])};
reverse.value=VAR.literal(reverse.a,reverse.b,reverse.weights);
const {q,add,sub,mul,div,dot,inDot}=rational43(),delta=sub(reverse.value,nominal.value);
assert0(delta.join()==='-2073475672,315'&&VAR.weighted.map(String).join()==='-3554394,32060931,-1908044,-39241512,-11915183,48466679',
 'wrong actual orientation energy');
const pair=record=>[donors[record.a],donors[record.b]];
const scaled=q=>{const z=q[0]*315n;if(z%q[1])throw Error("nonintegral exact score scaling");return String(z/q[1]);};
const correctionPeak=w=>w.flat().reduce((z,x)=>abs43(x)>z?abs43(x):z,0n);
function abs43(x){return x<0n?-x:x;}
const clipping=unbounded.map(z=>{
 const s=cap590.find(r=>r.a===z.a&&r.b===z.b),l=cap4.find(r=>r.a===z.a&&r.b===z.b);
 const loss=sub(s.value,z.value);
 assert0(loss[0]>0n&&correctionPeak(z.weights)>590n,'590 cap did not clip a claimed pair');
 return {pair:pair(z),unclippedPeak:String(correctionPeak(z.weights)),unclippedNum:scaled(z.value),
  loss590Num:scaled(loss),loss4Num:l?scaled(sub(l.value,z.value)):null};
});
assert0(pair(unbounded[0]).join()==='7,11'&&clipping[0].unclippedPeak==='31847',
 'unbounded optimizer is not the stated off-cap pair');

const gap=(L)=>sub(L[1].value,L[0].value);
assert0(cap3.length===0&&cap4.length===6&&cap590.length===30&&pair(cap4[0]).join()==='10,4'&&
 pair(cap590[0]).join()==='7,5'&&gap(cap4).join()==='3115376,63'&&gap(cap590).join()==='947819792,45'&&
 cap4[0].ties===1&&cap590[0].ties===1,'wrong clipped variational orientations');
for(const rows of [raw4,raw590]){
 assert0(rows[0].value.join()==='39,1'&&rows[1].value.join()==='39,1'&&rows[2].value[0]>39n&&
 [rows[0],rows[1]].map(z=>pair(z).join()).sort().join(';')==='10,4;4,10','raw norm mistakenly orients the two ties');
}
const sq=Array.from({length:181},(_,i)=>i);
const staged=[];
function coloredActual(P){
 const {route,weights}=P;
 const ms=sq.map(i=>i<75||i>=171?i:75+16*route[Math.floor((i-75)/16)]+((i-75)%16));
 const R0=ms.map(i=>ms.map(j=>H[i][j])), R=R0.map(r=>r.slice());
 for(let i=0;i<4;i++)for(const [u,j]of [0,4].entries()){
  const M=KN.BA.map((row,l)=>row.map((v,k)=>(j===0?A42[i]:0n)*v+weights[i][u]*KN.BB[l][k]));
  for(let k=0;k<2;k++)for(let n=0;n<16;n++){
   const p=173+2*i+k, q=75+16*j+n, v=dot0(vp(stable[2].D[k],M),stable[1].D[n]);R[p][q]+=v;R[q][p]-=v;
  }
 }
 const f=altSM(R).map(String);
 assert0(f.join()==='1,1,1,1,1,1,1,1'&&ids.every(i=>ids.every(j=>R[i][j]===H[i][j])),'metric choice lost all-prime named return');
 const deltaBlock=(i,j)=>sub(mt.nrm(R[i].slice(75+16*j,91+16*j)),mt.nrm(R0[i].slice(75+16*j,91+16*j)));
 let direct=[0n,1n];
 for(let i=173;i<181;i++)for(let j=0;j<6;j++)direct=add(direct,deltaBlock(i,j));
 assert0(snd(direct,P.value),'exact full actual cross-block energy disagrees with separated variational scalar');
 staged.push({P,R,R0});
 return {pair:pair(P),route:route.map(i=>donors[i]),weights:weights.map(z=>z.map(String)),energy:direct.map(String),f};
}
const wanted=[nominal,reverse,cap4[0],cap590[0]], checked=wanted.map(coloredActual);
const passive=[1,2,3,5], recPerm=x=>x.length===0?[[]]:x.flatMap((v,i)=>recPerm(x.filter((_,k)=>k!==i)).map(w=>[v,...w]));
const fullPerm=route=>sq.map(i=>i<75||i>=171?i:75+16*route[(i-75)>>4]+((i-75)&15));
let passiveEntries=0;
for(const {P,R,R0} of staged)for(const p of recPerm(passive)){
 const perm=[0,1,2,3,4,5];passive.forEach((v,i)=>perm[v]=p[i]);
 const real=fullPerm(perm),old=fullPerm(perm.map(i=>P.route[i]));
 for(let i=0;i<181;i++)for(let j=0;j<181;j++){
   assert0(H[old[i]][old[j]]+R[i][j]-R0[i][j]===R[real[i]][real[j]],'actual passive relation failed');
   passiveEntries++;
 }
}

const targets=donors.map(i=>{const decode=t=>({Q:t.Q.map(big),marks:t.M,ann:t.A});
 return {target:decode(type[i]),mate:decode(type[R.mate(i)])};});
// The same actual four-pole chart checker uses the nominal and both exact minimizers.
const scope=[nominal,cap4[0],cap590[0]];
const four=certifyFourPole39({S,Sd,N,Nd,legacyOR:B,oldK:KN,oldKD:KD,stable,H0:stableForm,t3,
 routes41:scope.map(x=>x.route),targetTypes41:targets,weightPolicies42:scope.map(x=>x.weights),wordMetric43,
 bmm,tr,big,bId,markSpan,ker0,icoords,smith0,strict,altSM,hermiteRows,carried,dot0,vp});
const brief=P=>({pair:pair(P),route:P.route.map(i=>donors[i]),weights:P.weights.map(z=>z.map(String)),energy:P.value.map(String),
  poss:P.poss,ties:P.ties,certificates:P.certificates});
return {metric:fit,response:{Y:state.Y.map(String),T:state.T.map(String)}, rawKHS:["216/5","72/5"],
 delta:delta.map(String),cap3:cap3.length,cap4:cap4.map(brief),cap590:cap590.map(brief),
 gaps:[gap(cap4),gap(cap590)].map(r=>r.map(String)),raw4:raw4.map(brief),raw590:raw590.slice(0,3).map(brief),
 actual:checked,unbounded:unbounded.slice(0,2).map(brief),clipping,passiveEntries,four:four.receipt};
`;

let src=buf.toString("utf8"), tick=String.fromCharCode(96);
function site(label,body) {
 const key="const "+label+"=String.raw"+tick, start=src.indexOf(key),close=src.indexOf(tick+";",start+key.length);
 if(start<0||close<0||src.split(key).length!==2)throw Error("wrong immutable stage: "+label);
 src=src.slice(0,start+key.length)+body+src.slice(close);
}
function textChange(a,b){
 if(src.split(a).length!==2)throw Error("wrong immutable patch anchor: "+a);
 src=src.replace(a,b);
}
site("chart",chart);site("work",work);
textChange('"t3,routes41,targetTypes41,weightPolicies42,"','"t3,routes41,targetTypes41,weightPolicies42,wordMetric43,"');
textChange("repairChecks,repairMod7,peaks,parityReceipts,","repairChecks,repairEntries,peaks,metricEdges,wordFactors,");
const argv=[process.argv[0],base42,process.argv[2]||".",base41];
new Function("require","process","console",src)(require,{argv},console);
