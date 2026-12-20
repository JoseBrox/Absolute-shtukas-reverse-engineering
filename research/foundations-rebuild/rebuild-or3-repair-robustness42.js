"use strict";
// Node.js. Arguments: intrinsic-comparison directory; optional released routing41 checker.
const fs=require("node:fs"),path=require("node:path"),{createHash}=require("node:crypto");
const primary=process.argv[3]||path.join(__dirname,"rebuild-or3-routing41.js");
const file=fs.readFileSync(primary);
const blob=createHash("sha1").update("blob "+file.length+"\0").update(file).digest("hex");
if(blob!=="4005dc3175af88dd566d20477c1164f832d1f42c")throw Error("wrong native routing41 primary blob");
function injectAssignment42(src){

function response42(H,D,port,U){
 const e=n=>Array.from({length:n},(_,i)=>i), dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0n);
 const I=e(75).concat(e(10).map(i=>171+i)), lhs=[8,28,34,59];
 const f=D.map(r=>dot(r,port.f3)), k=f.findIndex(x=>x===1n||x===-1n);
 if(k<0)throw Error("f3 has no unit pivot");
 const C=I.map(i=>lhs.map(j=>H[i][I[j]]).concat(e(6).map(j=>f[k]*H[i][75+16*j+k])));
 if(!I.every((i,t)=>e(6).every(j=>e(16).every(l=>H[i][75+16*j+l]===C[t][4+j]*f[l]))))
  throw Error("not the exact old six-port catalogue");
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);for(;b;)[a,b]=[b,a%b];return a;};
 const q=(n,d=1n)=>{if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
 const subq=(a,b)=>q(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
 const mulq=(a,b)=>q(a[0]*b[0],a[1]*b[1]), divq=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
 const E=C.slice(0,77).map(r=>r.concat(0n)).concat(U.map((u,i)=>C[77+2*i].concat(u))).map(r=>r.map(x=>q(x)));
 let r=0;
 for(let j=0;j<10;j++){
  const i=E.findIndex((v,i)=>i>=r&&v[j][0]);if(i<0)throw Error("old response not forced at coordinate "+j);
  [E[r],E[i]]=[E[i],E[r]];const p=E[r][j];E[r]=E[r].map(x=>divq(x,p));
  for(let i=0;i<E.length;i++)if(i!==r&&E[i][j][0]){const c=E[i][j];E[i]=E[i].map((x,k)=>subq(x,mulq(c,E[r][k])));}
  r++;
 }
 if(E.slice(r).some(v=>v.some(a=>a[0])))throw Error("inconsistent old residual");
 const x=E.slice(0,r).map(v=>v[10]);
 function toZ(v){if(v[1]!==1n)throw Error("old U response is not integral in this coordinate");return v[0];}
 const Y=x.slice(4).map(toZ), T=U.map((_,i)=>toZ(divq(C[78+2*i].reduce((z,v,j)=>subq(z,mulq(q(v),x[j])),[0n,1n]),[2n,1n])));
 return {Y,T,pivot:k,solution:x.map(z=>z.map(String))};
}

function arithmetic42(U,Y,T,short,donors){
 const seq=n=>Array.from({length:n},(_,i)=>i),S=seq(6);
 const mod=(x,p)=>(x%p+p)%p,abs=x=>x<0n?-x:x;
 const eq=(x,y)=>x.join()===y.join(), ck=(b,s)=>{if(!b)throw Error(s);};
 const range=n=>seq(Number(n)).map(i=>BigInt(i));
 const centered=(u,v,t)=>{
   const m=abs(v);let b=range(m).find(b=>mod(t-u*b,m)===0n);
   if(b===undefined)throw Error("noncoprime landing readings");
   if(2n*b>m)b-=m;
   return [b,(t-u*b)/v];
 };
 const route=(a,b)=>{const rest=S.filter(i=>i!==a&&i!==b);return [a,rest[0],rest[1],rest[2],b,rest[3]];};
 const sol=(a,b,B)=>B.every(([d,e],i)=>Y[a]*d+Y[b]*e===T[i]);
 const slotLabel=r=>r.map(j=>donors[j]);
 let bMax=0n; const K=[],fixed=[],locked=[];
 for(const a of S)for(const b of S)if(a!==b){
   const u=Y[a],v=Y[b], weights=T.map(t=>centered(u,v,t));
   ck(sol(a,b,weights),"bad full arbitrary repair");
   for(const z of weights.flat().map(abs))if(z>bMax)bMax=z;
   K.push({a,b,weights});
   if(sol(a,b,short))fixed.push([a,b]);
   if(T.every((t,i)=>mod(t-u*short[i][0]-v*short[i][1],7n)===0n))locked.push([a,b]);
 }
 ck(K.length===30&&bMax<=55n&&fixed.length===1&&locked.length===2,"weight family misclassified");
 ck(eq(fixed[0],[0,4])&&eq(locked[0],[0,4])&&eq(locked[1],[1,4]),"unexpected active slots");
 const [a,b]=locked[1], u=Y[a],v=Y[b];
 const hostile=T.map((t,i)=>{
   const d=short[i][0],e=short[i][1],gap=t-u*d-v*e;
   ck(gap%7n===0n,"wrong locked gap");
   const [k,l]=centered(u,v,gap/7n);return [d+7n*k,e+7n*l];
 });
 ck(sol(a,b,hostile)&&eq(hostile.map(z=>z.map(String).join()),["22,26","-5,-5","17,20","0,4"]),"incorrect hostile repair");
 const [β,γ]=hostile[0],step=[7n*v,-7n*u];
 const peak=(b,c)=>({v:abs(b)>abs(c)?abs(b):abs(c)}).v;
 ck(eq(step,[49n,63n])&&peak(β,γ)===26n&&
    peak(β-step[0],γ-step[1])===37n&&β+step[0]>26n&&γ-step[1]<-26n,
    "hostile peak optimum not attained at the displayed progression origin");
 ck((u+v)%2n===0n&&T[0]%2n===0n&&mod(short[0][0]+short[0][1],2n)===1n
    &&mod(β+γ,2n)===0n,"one-bit route obstruction failed");
 // The shortest correction A and the graph catalogue remain unchanged.
 const bad=hostile.map(r=>r.slice());bad[0][0]+=7n;
 ck(!sol(a,b,bad),"same-mod-seven weight error accidentally satisfies the old response");
 const encode=X=>X.map(z=>z.map(String));
 return {routes:[route(...fixed[0]),route(a,b)],weights:[short,hostile],bad,bMax:String(bMax),
   receipt:{targetSlots:donors,shortPair:fixed.map(r=>r.map(i=>donors[i])),
    lockedPairs:locked.map(r=>r.map(i=>donors[i])),nominalRoutings:720,lockedRoutings:48,
    routes:[route(...fixed[0]),route(a,b)].map(slotLabel),weights:[short,hostile].map(encode),
    shortBPeak:4,lockedWrongBPeak:26,otherBMax:String(bMax),peakA:String(2n*U.reduce((p,x)=>abs(x)>p?abs(x):p,0n))}};
}

const chart=String.raw`
 let routeChecks=0,routeCarries=0,wordChecks=0,repairChecks=0,repairMod7=0;
 const peaks=[],parityReceipts=[];
 const baselineTap=Z0.K.BB[Z0.axis[1]].findIndex(x=>x*x===1n);
 ck(baselineTap>=0,'primitive native B word unavailable');
 for(const [widx,route] of routes41.entries()){
  const weights=weightPolicies42[widx];
  const pair=charts.map(G=>[assemble(G,false,G.order,route,weights),assemble(G,true,G.order,route,weights)]);
  for(const [u,v]of pair){
   ck(altSM(u).map(String).join()==='1,1,1,1,1,1,1,7'&&altSM(v).map(String).join()==='1,1,1,1,1,1,1,1',
    'rerouted actual signed chart lost its old or repaired factors');
   ck(I.every(i=>I.every(j=>u[i][j]===v[i][j]&&v[i][j]===H0[i][j])),
    'the anchored 85-reader block moved');
  }
  for(const [i,j] of pairs)for(const z of [0,1]){
   const M=full(E[[i,j]].P);
   ck(EQ(bmm(bmm(M,pair[j][z]),tr(M)),pair[i][z]),'literal rerouted four-pole edge');
   routeChecks+=181*181;
  }
  let peak=0n;
  for(const G of charts){
   const X=edge(Z0,G),tap=X.row(baselineTap), Baxis=G.axis[1];let parity=0n;
   ck(G.K.BB[Baxis][tap]===Z0.K.BB[Z0.axis[1]][baselineTap],'named parity tap failed the physical edge');
   for(const slot of route){
    const {target,mate}=targetTypes41[slot],C=outer(G.P.f3,t3),CM=dual(C);
    routeCarries+=carry(G.A,target,C)+carry(mate,G.B,CM);
    ck(G.P.z2.every(z=>zz(vp(z,C))),'rerouting changes a dyadic tester');
    wordChecks++;
   }
   for(let i=0;i<4;i++)for(const [z,j] of [0,4].entries()){
    const M=G.K.BA.map((row,l)=>row.map((v,k)=>(j===0?a[i]:0n)*v+weights[i][z]*G.K.BB[l][k]));
    const N=G.K.BA.map((row,l)=>row.map((v,k)=>(j===0?a[i]:0n)*v+bb[i][z]*G.K.BB[l][k]));
    const MT=dual(M);
    repairChecks+=carry(G.K.out[0],G.B,M)+carry(G.A,G.K.out[1],MT);
    ck(G.P.z2.every(q=>zz(vp(q,MT))),'retuning changed raw dyadic tester');
    for(let r=0;r<M.length;r++)for(let q=0;q<64;q++){
     ck((M[r][q]-N[r][q])%7n===0n,'literal raw seven congruence failed');
     repairMod7++;
     const u=M[r][q]<0n?-M[r][q]:M[r][q];if(u>peak)peak=u;
    }
    if(i===0)parity+=M[Baxis][tap];
   }
   ck((parity%2n+2n)%2n===1n-BigInt(widx),'literal parity read did not see the retuning');
   parityReceipts.push({route:widx,pole:G.O.pole,rawK:Baxis,word:tap,parity:String((parity%2n+2n)%2n)});
  }
  ck(peak===590n,'retuning changed original raw correction peak');
  peaks.push(String(peak));
 }
`;
const work=String.raw`
assert0(stable[1].D.every(r=>!dot0(r,phi))&&stable[2].D.length===2,'known stable ports');
const ids=[...Array.from({length:75},(_,i)=>i),...Array.from({length:10},(_,i)=>171+i)];
const H=stableForm;
const A42=[172n,-97n,214n,295n], Bnom=[[1n,-2n],[2n,2n],[3n,-1n],[0n,4n]];
const state=response42(H,stable[1].D,AP.port,A42);
assert0(state.Y.join()==='-2,-9,37,-17,7,-83'&&state.T.join()==='-16,10,-13,28','independent exact U residual changed');
const sol=arithmetic42(A42,state.Y,state.T,Bnom,donors);
const {routes,weights,bad,receipt}=sol, sq=Array.from({length:181},(_,i)=>i);
const pivot=state.pivot,ff=stable[1].D.map(r=>dot0(r,f3)),fa=stable[1].D.map(r=>dot0(r,AP.port.A83));
assert0(fa[pivot]===0n&&fa.every(x=>x%2n===0n)&&fa.some(x=>x===-2n)&&
 stable[1].D.every((r,i)=>dot0(r,AP.port.b)===2n*ff[i]),'integral compression of the physical A/B ports failed');
const left85=ids.map(i=>ids.map(j=>H[i][j]));
const C77=ids.map(i=>[8,28,34,59].map(j=>H[i][ids[j]]).concat(Array.from({length:6},(_,j)=>ff[pivot]*H[i][75+16*j+pivot])));
assert0(altSM(left85).map(String).join()==='1,7'&&rank0(C77.slice(0,77))===8,'wrong old compressed rank');
assert0(rank0(C77.map(r=>r.slice(0,4)))===4,'selected old L columns do not span rationally');
const ff7=ids.map(i=>[8,34].map(j=>H[i][ids[j]]).concat(Array.from({length:6},(_,j)=>ff[pivot]*H[i][75+16*j+pivot])));
function rank7(rows){
 const a=rows.map(r=>r.map(x=>Number((x%7n+7n)%7n)));let r=0;
 for(let j=0;j<a[0].length;j++){
  const i=a.findIndex((v,i)=>i>=r&&v[j]);if(i<0)continue;
  [a[i],a[r]]=[a[r],a[i]];
  const inv=[0,1,4,5,2,3,6][a[r][j]];
  a[r]=a[r].map(x=>x*inv%7);
  for(let k=r+1;k<a.length;k++){const x=a[k][j];a[k]=a[k].map((v,i)=>(v-x*a[r][i]+49)%7);}
  r++;
 }
 return r;
}
const oldKernel=[0n,0n,5n,2n,1n,0n,1n,1n], oldResid=ff7.map(r=>((dot0(r,oldKernel)%7n+7n)%7n));
assert0(rank7(ff7.slice(0,77))===7&&rank7(ff7.map(r=>r.slice(0,2)))===2&&
 oldResid.slice(0,77).every(x=>!x)&&oldResid.slice(77).join()==='1,0,1,4,6,0,4,4'&&
 (oldResid[77]*A42[1]-oldResid[79]*A42[0])%7n!==0n,'wrong independent leading mod-seven residual');
const onlyUndeformed=ids.filter(i=>![174,176,178,180].includes(i)).concat(Array.from({length:6},(_,j)=>75+16*j+pivot));
const baseMinor=altSM(onlyUndeformed.map(i=>onlyUndeformed.map(j=>H[i][j]))).map(String);
assert0(baseMinor.join()==='1,1,1,1,1,1,2,14','wrong fixed principal restriction');
function actual(route,weights){
 const ms=sq.map(i=>i<75||i>=171?i:75+16*route[Math.floor((i-75)/16)]+((i-75)%16));
 const R=ms.map(i=>ms.map(j=>H[i][j])), increment=R.map(r=>r.map(()=>0n));
 for(let i=0;i<4;i++)for(const [u,j]of [0,4].entries()){
  const M=KN.BA.map((row,l)=>row.map((v,k)=>(j===0?A42[i]:0n)*v+weights[i][u]*KN.BB[l][k]));
  for(let k=0;k<2;k++)for(let n=0;n<16;n++){
   const p=173+2*i+k, q=75+16*j+n, v=dot0(vp(stable[2].D[k],M),stable[1].D[n]);
   R[p][q]+=v;R[q][p]-=v;increment[p][q]+=v;increment[q][p]-=v;
  }
 }
 return {R,increment,f:altSM(R).map(String)};
}
const good=routes.map((r,i)=>actual(r,weights[i])), unretuned=actual(routes[1],weights[0]), misweighed=actual(routes[1],bad);
assert0(good.every(G=>G.f.length===8&&G.f.every(x=>x==='1'))&&unretuned.f.at(-1)==='392'&&
 misweighed.f.length===9&&misweighed.f.at(-1)==='1764','hostile stable repairs incorrect');
assert0(good[0].increment.every((r,i)=>r.every((v,j)=>!(v%2n)&&!(good[1].increment[i][j]%2n)&&
 (v-good[1].increment[i][j])%7n===0n&&(v-misweighed.increment[i][j])%7n===0n)),
 'stable increments no longer agree mod 7 or vanish mod 2');
assert0(ids.every(i=>ids.every(j=>good[0].R[i][j]===good[1].R[i][j]&&good[1].R[i][j]===H[i][j])),
 'rerouting changed the named old 85x85 boundary');
const namedDiff=(p)=>sq.flatMap(i=>sq.flatMap(j=>(good[1].R[i][j]-good[0].R[i][j])%p?[[i,j,String(good[0].R[i][j]),String(good[1].R[i][j])]]:[]))[0];
assert0(namedDiff(2n)&&namedDiff(7n),'weakened scope: literal named total matrices genuinely differ');
const targets=donors.map(i=>{const decode=t=>({Q:t.Q.map(big),marks:t.M,ann:t.A});
 return {target:decode(type[i]),mate:decode(type[R.mate(i)])};});
const four=certifyFourPole39({S,Sd,N,Nd,legacyOR:B,oldK:KN,oldKD:KD,stable,H0:stableForm,t3,
 routes41:routes,targetTypes41:targets,weightPolicies42:weights,bmm,tr,big,bId,markSpan,ker0,icoords,smith0,strict,altSM,hermiteRows,carried,dot0,vp});
return {receipt,saturation:{leftFactors:['1','7'],baseMinor,oldSevenResid:oldResid.slice(77).map(String),
   bFandAPrimitive:true,Y:state.Y.map(String),T:state.T.map(String),response:state.solution},
 exactFactors:{short:good[0].f,retuned:good[1].f,unretuned:unretuned.f,misweighed:misweighed.f},
 namedDifference:{mod2:namedDiff(2n),mod7:namedDiff(7n)},four:four.receipt};
`;

 function rep(a,b){
  if(src.split(a).length!==2)throw Error("wrong pinned routing41 anchor: "+a);
  src=src.replace(a,b);
 }
 rep("t3,routes41,targetTypes41,", "t3,routes41,targetTypes41,weightPolicies42,");
 rep("function assemble(G,joint,order=G.order,route=[0,1,2,3,4,5]){",
     "function assemble(G,joint,order=G.order,route=[0,1,2,3,4,5],weights=bb){");
 rep("bb[i][z]*G.K.BB[l][k]", "weights[i][z]*G.K.BB[l][k]");
 let l=src.indexOf(" let routeChecks=0,routeCarries=0,wordChecks=0;");
 let r=src.indexOf(" return {charts,receipt:{routeChecks,routeCarries,wordChecks,",l);
 if(l<0||r<=l)throw Error("wrong pinned chart-check anchors");
 src=src.slice(0,l)+chart+src.slice(r).replace("receipt:{routeChecks,routeCarries,wordChecks,",
   "receipt:{routeChecks,routeCarries,wordChecks,repairChecks,repairMod7,peaks,parityReceipts,");
 l=src.indexOf("assert0(stable[1].D.every(r=>!dot0(r,phi))&&stable[2].D.length===2,'known stable ports');");
 r=src.indexOf("})();return markedProfiles;",l);
 if(l<0||r<=l)throw Error("wrong pinned blind-catalogue anchors");
 src=src.slice(0,l)+response42.toString()+"\n"+arithmetic42.toString()+"\n"+work+src.slice(r);
 l=src.indexOf('if(!process.argv.includes("--blind")){');
 r=src.lastIndexOf('console.log(JSON.stringify(got,null,2));');
 if(l<0||r<=l)throw Error("wrong pinned optional-control anchors");
 return src.slice(0,l)+src.slice(r);  // the native matching and the three gauge readings are not used
}
new Function("require","process","console",injectAssignment42(file.toString("utf8")))(require,process,console);
