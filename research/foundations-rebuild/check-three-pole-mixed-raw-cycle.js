#!/usr/bin/env node
"use strict";
// node check-three-pole-mixed-raw-cycle.js rebuild-labelled-three-pole-loop38.js native-intrinsic-comparison-dir
const fs=require("node:fs"),{createHash}=require("node:crypto");
const upstream=fs.readFileSync(process.argv[2]);
if(createHash("sha256").update(upstream).digest("hex")!=="1c1a96ab23a004e880e111fda6af4f96db9d2cba551c17241dba5de407083801")throw Error("wrong LOOP38 source pin");
function ex(s,a,b){if(s.split(a).length!==2)throw Error("missing or ambiguous native anchor "+a);return s.replace(a,b);}
let source=String(upstream),captured;
source=ex(source,"'return {result:pole.receipt,pp:ppReceipts};',","'capture39(pole.charts.map(G=>({F:G.F,p:G.O.pole,hV:G.O.H,A:G.raw,D:G.D,P:G.P,R:G.return1,BA:G.K.BA,BB:G.K.BB})),pole.receipt);return {result:pole.receipt,pp:ppReceipts};',");
source=ex(source,"new Function(\"require\",\"process\",\"console\",poleLoopWork38(injectK(inject(files[\"max11-k-prime-seven-four-copy-repair.js\"]))))(require,process,{log:s=>out.push(s)});","let hooked=poleLoopWork38(injectK(inject(files[\"max11-k-prime-seven-four-copy-repair.js\"])));\nhooked=ex(hooked,'new Function(\"E\",\"D\",\"data\",\"OW\",code+work)','new Function(\"E\",\"D\",\"data\",\"OW\",\"capture39\",code+work)');\nhooked=ex(hooked,'JSON.parse(read(\"eight-donor-complementary-transpose.json\")),OW\\n);','JSON.parse(read(\"eight-donor-complementary-transpose.json\")),OW,capture39\\n);');\nnew Function(\"require\",\"process\",\"console\",\"capture39\",hooked)(require,process,{log:s=>out.push(s)},capture39);");
const arg={argv:[null,null,process.argv[3]||"."]};
new Function("require","process","console","capture39","ex",source)(require,arg,{log:()=>{}},a=>{captured=a;},ex);
if(!captured||captured.length!==3)throw Error("missing independently reconstructed charts");
function audit(captured){
function analyze(G) {
 const sx=n=>Array.from({length:n},(_,i)=>i), ID=n=>sx(n).map(i=>sx(n).map(j=>BigInt(i===j)));
 const ip=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
 const raw=G.A,D=G.D,ports=G.P,H=G.R;
 const s=irSmith(raw,64).d;
 if(s.join()!==[...Array(46).fill(1),2,2].join()||irSmith(D,64).d.join()!==Array(16).fill(1).join()||
     !D.every(r=>raw.every(v=>ip(r,v)===0n)&&ports.obs.every(v=>ip(r,v)===0n)))throw Error("native finite reader profile");
 const f=ports.f3,a=ports.A83,b=ports.A91;
 const marks=D.map(r=>[ip(r,f),ip(r,a),ip(r,b),ip(r,ports.phi),ip(r,ports.A95),ip(r,ports.b)]);
 if(marks.some(([f,a,b,c,d,e])=>a%2n||b%2n||c!==0n||d!==-2n*f||e!==2n*f))throw Error("named stable port lattice");
 const df=marks.map(([f,a,b])=>[f,a/2n,b/2n]);
 if(irSmith(df,3).d.join()!=="1,1,1")throw Error("stable half-port primitivity");
 for(let i=0;i<2;i++){
   const Z=ports.z2[i];
   if(!raw.every(a=>ip(a,Z)%2n===0n)||!ports.obs.every((a,j)=>ip(a,Z)===-BigInt(i===j))||
      ![f,a,b,ports.phi,ports.A95,ports.b].every(a=>ip(a,Z)===0n)||
      ![G.BA,G.BB].every(M=>M.every(v=>ip(v,Z)===0n)))throw Error("actual tester or signed radical");
 }
 if(!H.every((r,i)=>r.every((v,j)=>v===-H[j][i])))throw Error("true signed return");
 const S=irSmith(H,181,H.concat(ID(181))),C=S.E.slice(181),F0=S.E.slice(0,181).map(r=>r.slice(0,16));
 if(S.d.join()!==Array(16).fill(1).join())throw Error("nonprimitive rebuilt return");
 const y=[2n,9n,-37n,17n,-7n,83n];
 const projected=sx(165).map(i=>{
   const v=C.map(r=>r[i+16]),u=v.slice(75,91), a=ip(u,df.map(r=>r[1])),b=ip(u,df.map(r=>r[2]));
   const ff=sx(6).map(j=>ip(v.slice(75+16*j,91+16*j),df.map(r=>r[0])));
   if(a%7n||ff.some((x,j)=>x!==2n*y[j]*a))throw Error("wrong marked kernel relation");
   return [a/7n,b];
 });
 if(irSmith(projected,2).d.join()!=="1,1")throw Error("projected kernel not attained");
 return JSON.parse(JSON.stringify({...G,raw,D,F0,df,h:H},(_,v)=>typeof v==="bigint"?String(v):v));
}
function irSmith(M,q,also=M){
 const A=M.map(r=>r.slice()), E=also.map(r=>r.slice()); const n=A.length,abs=x=>x<0n?-x:x;
 const swaps=[]; const swapRows=(a,b)=>{[A[a],A[b]]=[A[b],A[a]];};
 const swapCol=(a,b)=>{if(a===b)return;for(const r of A)[r[a],r[b]]=[r[b],r[a]];for(const r of E)[r[a],r[b]]=[r[b],r[a]];};
 const addRow=(a,b,x)=>{if(x)for(let j=0;j<q;j++)if(A[b][j])A[a][j]+=x*A[b][j];};
 const addCol=(a,b,x)=>{if(x){for(const r of A)if(r[b])r[a]+=x*r[b];for(const r of E)if(r[b])r[a]+=x*r[b];}};
 for(let k=0;k<Math.min(n,q);k++){
  let h=-1,l=-1,b=0n;
  scan:for(let i=k;i<n;i++)for(let j=k;j<q;j++)if(A[i][j]){
   const x=abs(A[i][j]);if(!b||x<b){h=i;l=j;b=x;}if(b===1n)break scan;
  }
  if(h<0)break;
  swapRows(k,h);swapCol(k,l);
  again:for(;;){
   const b=A[k][k];
   for(let i=k+1;i<n;i++)if(A[i][k]){
    addRow(i,k,-A[i][k]/b);if(A[i][k]){swapRows(i,k);continue again;}
   }
   for(let j=k+1;j<q;j++)if(A[k][j]){
    addCol(j,k,-A[k][j]/b);if(A[k][j]){swapCol(j,k);continue again;}
   }
   for(let i=k+1;i<n;i++)for(let j=k+1;j<q;j++)if(A[i][j]%b){addRow(k,i,1n);continue again;}
   swaps.push(abs(b));break;
  }
 }
 return {d:swaps,B:A,E};
}
"use strict";
const ok=(x,s)=>{if(!x)throw Error(s);}, seq=n=>Array.from({length:n},(_,i)=>i),zero=n=>Array(n).fill(0n);
const pow=(p,e)=>p**BigInt(e), rem=(a,m)=>(a%m+m)%m;
const ys=[2n,9n,-37n,17n,-7n,83n];
const val=(x,p,e)=>{if(!x)return e;let v=0;while(v<e&&x%p===0n){x/=p;v++;}return v;};
function inv(s,m){let a=m,b=rem(s,m),u=0n,v=1n;while(b){const q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v];}ok(a===1n,"unit");return rem(u,m);}
function DSU(n){const p=seq(n);const get=i=>p[i]===i?i:(p[i]=get(p[i]));const unify=(a,b)=>{a=get(a);b=get(b); if(a===b)return false;p[a]=b;return true;};return {get,unify};}
function rowMembership(M,p,h){
 const q=pow(p,h), R=M.map(row=>row.map(x=>rem(x,q))), cols=seq(R[0].length),a=R.length,b=cols.length, piv=[];
 for(let i=0;i<Math.min(a,b);i++){
   let x=-1,y=-1,w=h;
   scan:for(let j=i;j<a;j++)for(let k=i;k<b;k++){
     const v=val(R[j][k],p,h);if(v<w){w=v;x=j;y=k;if(v===0)break scan;}
   }
   if(w===h)break;
   [R[x],R[i]]=[R[i],R[x]];
   if(y!==i){for(const r of R)[r[y],r[i]]=[r[i],r[y]];[cols[y],cols[i]]=[cols[i],cols[y]];}
   const d=pow(p,w), f=inv(R[i][i]/d,q);
   for(let j=i;j<b;j++)R[i][j]=rem(R[i][j]*f,q);
   for(let j=i+1;j<a;j++)if(R[j][i]){
     const s=R[j][i]/d;for(let k=i;k<b;k++)R[j][k]=rem(R[j][k]-s*R[i][k],q);
   }
   piv.push(d);
 }
 return {
  length:piv.reduce((z,d)=>z+h-val(d,p,h),0),
  yes:u=>{
   const t=cols.map(j=>rem(u[j],q));
   for(let i=0;i<piv.length;i++){
    const d=piv[i];if(t[i]%d!==0n)return false;
    const c=t[i]/d;for(let j=i;j<b;j++)t[j]=rem(t[j]-R[i][j]*c,q);
   }
   return t.every(x=>x===0n);
  }
 };
}

const plus=(a,b,c=1n)=>a.map((x,i)=>x+c*b[i]), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n), ev=(n,i)=>seq(n).map(j=>BigInt(i===j));

const F=captured.map(analyze).map(t=>{
 const as=A=>A.map(r=>r.map(BigInt));
 return {...t,D:as(t.D),P:Object.fromEntries(Object.entries(t.P).map(([k,v])=>[k,Array.isArray(v[0])?as(v):v.map(BigInt)])),
  raw:as(t.raw),h:as(t.h),F0:as(t.F0),df:as(t.df)};
});
const phys=(F,j)=>F.reduce((s,x,i)=>(j>>i&1)?s^x:s,0);
function edge(A,B){
 const w=Array(16), g=seq(64);
 for(let i=0;i<16;i++)w[phys(A.F,i)]=phys(B.F,i);
 for(const i of g){
   const a=B.hV.indexOf(w[A.hV[i>>3]]),b=B.hV.indexOf(w[A.hV[i&7]]);
   ok(a>=0&&b>=0,"actual horizontal relative word labels");g[i]=8*a+b;
 }
 const push=r=>r.reduce((z,x,i)=>(z[g[i]]=x,z),zero(64));
 const eq=(r,s)=>r.every((x,j)=>x===s[j]);
 for(const x of ["f3","A83","A91","A95","b","phi","x","u3"])ok(eq(push(A.P[x]),B.P[x]),"named physical port arrow");
 for(const x of ["obs","z2"])ok(A.P[x].every((r,i)=>eq(push(r),B.P[x][i])),"named physical tester/obs arrow");
 ok(A.D.every(r=>B.raw.every(s=>dot(push(r),s)===0n)),"literal stable word permutation preserves raw equations");
 return {push,g,w:[1,2,4,8].map(i=>w[i])};
}
const edges=F.map(A=>F.map(B=>edge(A,B)));
ok(F.map(G=>G.p).join()==="8,1,2","distinct physical poles");
ok([edges[0][1].w,edges[1][2].w,edges[2][0].w].map(a=>a.join()).join(";")==="8,4,2,1;2,4,8,1;1,8,4,2","named physical edge loop");
ok(seq(64).every(i=>edges[2][0].g[edges[1][2].g[edges[0][1].g[i]]]===i),"literal raw coordinate loop");
function rawOut(A,p,h,H,v){
 const out=zero(28),g=pow(p,H-h);
 for(let i=0;i<181;i++)if(v.x[i]!==0n)for(let j=0;j<16;j++)out[j]+=g*v.x[i]*A.F0[i][j];
 if(p===2n)for(let i=0;i<12;i++)out[i+16]=pow(p,H-1)*v.probe[i];
 return out;
}
function build(p,h,pattern){
 const H=Math.max(...h),E=pattern.filter(([j,a,b,l])=>l>0),neq=64*E.length,no=3*28,rows=[];
 for(let c=0;c<3;c++){
  const X=F[c],d=h[c],z=pow(p,H-d);
  const tr=(r,j,v)=>{for(let i=0;i<E.length;i++){
    const [t,a,b,l]=E[i];if(t!==j||a!==c&&b!==c)continue;
    const u=a===c?edges[a][b].push(v):v,k=(a===c?1n:-1n)*pow(p,H-l);
    for(let s=0;s<64;s++)r[64*i+s]=k*u[s];
  }};
  for(let i=0;i<181;i++){
   const line=zero(neq+no);
   for(let l=0;l<16;l++)line[neq+28*c+l]=z*X.F0[i][l];
   if(i>=75&&i<171)tr(line,Math.floor((i-75)/16),X.D[(i-75)%16]);
   rows.push(line);
  }
  if(p===2n)for(let j=0;j<6;j++)for(let b=0;b<2;b++){
   const line=zero(neq+no);
   line[neq+28*c+16+2*j+b]=-pow(p,H-1);
   tr(line,j,X.P.z2[b].map(x=>x*pow(p,d-1)));
   rows.push(line);
  }
 }
 const all=rowMembership(rows,p,H),pre=neq?rowMembership(rows.map(r=>r.slice(0,neq)),p,H):{length:0};
 return {len:all.length-pre.length,yes:V=>all.yes(zero(neq).concat(F.flatMap((G,i)=>rawOut(G,p,h[i],H,V[i]))))};
}
const wt=j=>j?14n*ys[j]:7n;
function gRank(E,m){
 let s=0;for(let l=1;l<=m;l++){const d=DSU(3);for(const [a,b,e] of E)if(e>=l&&d.unify(a,b))s++;}
 return s;
}
function count(p,h,E){
 const m=Math.max(...h), D=seq(6).reduce((s,j)=>s+(j===0?2:1)*gRank(E.filter(a=>a[0]===j).map(([j,a,b,l])=>[a,b,l]),m),0), 
 T=gRank(E.map(([j,a,b,l])=>[a,b,l-val(wt(j),p,l)]),m);
 let P=0;
 if(p===2n)for(let j=0;j<6;j++){
  const d=DSU(3),ends=E.filter(e=>e[0]===j&&e[3]>0);
  for(const [j,a,b,l] of ends)if(l===h[a]&&l===h[b])d.unify(a,b);
  const bad=new Set();
  for(const [j,a,b,l] of ends)if((l===h[a])!==(l===h[b]))bad.add(d.get(l===h[a]?a:b));
  P+=2*new Set(seq(3).map(d.get).filter(x=>!bad.has(x))).size;
 }
 return {length:16*h.reduce((s,x)=>s+x)-D+T+P,D,T,P};
}
function values(A,v){
 return seq(6).map(j=>{const r=v.x.slice(75+16*j,91+16*j);return seq(3).map(i=>dot(r,A.df.map(a=>a[i])));});
}
function criterion(p,h,E,V){
 const u=F.map((G,i)=>values(G,V[i])),ne=[];
 for(const [j,a,b,l] of E){
  if(!l)continue;
  const q=pow(p,l);
  if(p===2n)for(let w=0;w<2;w++)
   if(rem(pow(p,h[a]-1)*V[a].probe[2*j+w]-pow(p,h[b]-1)*V[b].probe[2*j+w],q))return false;
  if(!j&&rem((u[b][0][0]-4n*u[b][0][1])-(u[a][0][0]-4n*u[a][0][1]),q))return false;
  const w=wt(j),s=val(w,p,l),g=pow(p,s),f=Number(!j),delta=rem(u[b][j][f]-u[a][j][f],q);
  if(delta%g)return false;
  if(l>s){const r=q/g;ne.push([a,b,l-s,rem(delta/g*inv(w/g,r),r)]);}
 }
 const d=DSU(3),tree=seq(3).map(()=>[]);
 for(const [a,b,e,x]of [...ne].sort((a,b)=>b[2]-a[2]))if(d.unify(a,b)){tree[a].push([b,-x]);tree[b].push([a,x]);}
 const t=Array(3).fill(null), go=(i,a)=>{t[i]=a;for(const [j,b] of tree[i])if(t[j]===null)go(j,a+b);};
 for(let i=0;i<3;i++)if(t[i]===null)go(i,0n);
 return ne.every(([a,b,e,x])=>!rem(t[a]-t[b]-x,pow(p,e)));
}
function coord(D,raw){
 const n=D.length,d=D[0].length,R=D.map((a,i)=>a.concat(ev(n,i))), piv=[];
 for(let j=0;j<d&&piv.length<n;j++){
  const k=piv.length;let i=R.findIndex((r,i)=>i>=k&&r[j]!==0n);if(i<0)continue;
  [R[i],R[k]]=[R[k],R[i]];
  for(let t=k+1;t<n;t++)while(R[t][j]){
   const f=R[k][j]/R[t][j];
   [R[k],R[t]]=[R[t],plus(R[k],R[t],-f)];
  }
  piv.push(j);
 }
 ok(piv.length===Math.min(n,d),"full primitive row rank");
 let r=raw.concat(zero(n));
 for(let k=0;k<piv.length;k++){const j=piv[k];ok(r[j]%R[k][j]===0n,"integral raw fixture coordinates");r=plus(r,R[k],-r[j]/R[k][j]);}
 ok(r.slice(0,d).every(x=>!x),"raw fixture in actual stable cut");
 return r.slice(d).map(x=>-x);
}
const proto=()=>({x:zero(181),probe:zero(12)}), initial=()=>seq(3).map(proto);
function useRaw(V,i,j,d,f){const a=coord(F[i].D,d);a.forEach((v,k)=>V[i].x[75+16*j+k]+=f*v);}
function useF(V,i,j,a){
 const X=F[i],k=X.df.findIndex(d=>d[0]===1n||d[0]===-1n);
 ok(k>=0,"raw primitive f3 witness");V[i].x[75+16*j+k]+=a*X.df[k][0]; 
}
let rndSeed=0x5ca7a41d;
function rnd(b){rndSeed^=rndSeed<<13;rndSeed^=rndSeed>>>17;rndSeed^=rndSeed<<5;return BigInt((rndSeed>>>0)%b);}
const cases=[];
for(const h of [[5,4,3],[2,4,3],[3,3,2],[2,3,3],[1,1,1]]){
 const [ab,bc,ca]=[Math.min(h[0],h[1]),Math.min(h[1],h[2]),Math.min(h[2],h[0])];
 cases.push([h,[[1,0,1,ab],[2,1,2,bc],[4,2,0,ca]]],[h,[[0,0,1,ab],[2,1,2,bc],[4,2,0,ca-1]]],
            [h,[[0,0,1,ab],[0,1,2,bc],[0,2,0,ca],[1,2,0,ca-1]]],
            [h,[[4,0,1,ab],[4,1,2,bc-1],[4,2,0,ca],[5,2,0,ca],[0,0,1,ab-1]]]);
}
let index=0,probes=0,test=0,yes=0,no=0;
for(const p of [2n,3n,5n,7n])for(const [h,E] of cases){
 const M=build(p,h,E),c=count(p,h,E);ok(M.len===c.length,"raw index discrepancy "+p+" "+h+" "+JSON.stringify(E));index++;
 for(let r=0;r<12;r++){
  const V=initial();
  if(r%3!==0)for(const [j,a,b,l] of E)if(l>0){useF(V,a,j,rnd(32)* (r%3===1?pow(p,Math.max(0,l-1)):1n));useF(V,b,j,rnd(24));}
  if(r%5===3)for(let i=0;i<3;i++)for(let j=0;j<16;j++)V[i].x[j]=rnd(41);
  if(p===2n&&r%4>0){V.forEach(x=>{x.probe=x.probe.map(()=>rnd(2));});probes++;}
  const a=criterion(p,h,E,V),b=M.yes(V);
  ok(a===b,"literal mixed raw membership failure "+p+" "+h+" "+JSON.stringify(E));
  if(a)yes++;else no++;test++;
 }
}
const h=[5,4,3],at=r=>[[1,0,1,4],[2,1,2,3],[4,2,0,r]],raw=zero(64);
for(const [j,v] of [[37,-1],[21,-1],[44,1],[42,1],[43,1],[28,1],[30,1],[31,1]])raw[j]=BigInt(v);
ok(F[0].raw.every(r=>dot(r,raw)===0n)&&F[0].P.obs.every(r=>dot(r,raw)===0n)&&dot(F[0].P.f3,raw)===1n,"literal hostile source row");
const hostile=[];
for(const [p,a,want] of [[7n,7n,[188,187]],[2n,4n,[220,217]]]){
 const A=initial();useRaw(A,0,1,raw,a);
 const X=build(p,h,at(2)),Y=build(p,h,at(3));ok(X.len===want[0]&&Y.len===want[1],"sharp one-digit index");
 ok(X.yes(A)&&!Y.yes(A),"three-pole actual cycle clock change");
 const l=at(3);for(let i=0;i<3;i++)ok(build(p,h,l.filter((_,k)=>k!==i)).yes(A),"every proper subdiagram remains feasible");
 if(p===2n){const B=initial();B[2].probe[8]=1n;ok(X.yes(B)&&!Y.yes(B),"separate shallow tester loss at the same clock");
  A[2].probe[8]=1n;ok(X.yes(A)&&!Y.yes(A),"independent shallow tester and cycle loss");}
 hostile.push({p:String(p),levels:[X.len,Y.len],counts:[count(p,h,at(2)),count(p,h,at(3))]});
}

let extra=0;
{
 const E=[[0,0,1,2]],h=[3,2,1],p=5n,V=initial(),M=build(p,h,E);
 function mark(X,target){const a=coord(F[0].df,target);a.forEach((v,k)=>X[0].x[75+k]=v);}
 mark(V,[4n,1n,3n]);ok(M.yes(V)&&criterion(p,h,E,V),"a gauge and free b with the invariant fixed");extra++;
 mark(V,[5n,1n,3n]);ok(!M.yes(V)&&!criterion(p,h,E,V),"unit mismatch of the receiver-zero invariant");extra++;
}
{
 const E=l=>[[4,0,1,2],[4,1,2,l],[4,2,0,1]],h=[2,2,3],p=2n,V=initial(),N=build(p,h,E(1)),M=build(p,h,E(2));
 V[0].probe[8]=V[1].probe[8]=1n;
 ok(N.yes(V)&&!M.yes(V)&&M.len===count(p,h,E(2)).length&&N.len===count(p,h,E(1)).length,
    "one deep endpoint forces the whole tied shallow probe component to zero");extra++;
}
return {index,test,yes,no,probes,hostile,extra};

}
console.log(JSON.stringify(audit(captured),null,2));
