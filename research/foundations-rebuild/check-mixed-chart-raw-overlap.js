#!/usr/bin/env node
"use strict";
// Usage: node check-mixed-chart-raw-overlap.js CYCLE35-replay.js native-intrinsic-comparison-directory
const fs=require("node:fs"), crypto=require("node:crypto");
const upstream=fs.readFileSync(process.argv[2]);
if(crypto.createHash("sha256").update(upstream).digest("hex")!=="60c5b3d4e2208733bd09cee0f7dc9a852e490df9e882751656bdaf8bfd9287c8")throw Error("wrong CYCLE35 source pin");
const args={argv:[null,null,process.argv[3]||"."]};
let source=String(upstream);
function replaceExactly(s,a,b){
 if(s.split(a).length!==2)throw Error("missing or ambiguous native anchor "+a); return s.replace(a,b);
}
const e="const {charts,...result}=cycle;return {result,charts:";
source=replaceExactly(source,e,
 "const {charts,...result}=cycle;captureHet(charts.map(G=>({F:G.F,p:G.p,A:G.raw,D:G.D,P:G.P,R:G.R1,BA:G.K.BA,BB:G.K.BB})));return {result,charts:");
const a='new Function("require","process","console",cycleWork35(injectK(inject(files["max11-k-prime-seven-four-copy-repair.js"]))))(require,process,{log:s=>out.push(s)});';
const b=[
 'let hooked=cycleWork35(injectK(inject(files["max11-k-prime-seven-four-copy-repair.js"])));',
 'hooked=replaceExactly(hooked,\x27new Function("E","D","data","OW",code+work)\x27,\x27new Function("E","D","data","OW","captureHet",code+work)\x27);',
 'hooked=replaceExactly(hooked,\x27JSON.parse(read("eight-donor-complementary-transpose.json")),OW\\n);\x27,\x27JSON.parse(read("eight-donor-complementary-transpose.json")),OW,captureHet\\n);\x27);',
 'new Function("require","process","console","captureHet",hooked)(require,process,{log:s=>out.push(s)},captureHet);'
].join("\n");
source=replaceExactly(source,a,b);
let captured;
new Function("require","process","console","captureHet","replaceExactly",source)(require,args,{log:()=>{}},
 charts=>{captured=charts;},replaceExactly);
if(!captured||captured.length!==3)throw Error("missing independently rebuilt charts");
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
const rebuilt=captured.map(analyze);
const load=k=>rebuilt[Number(k.slice(-1))];
const text=x=>console.log(JSON.stringify(x,null,2));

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
const v0=u=>JSON.parse(JSON.stringify(u,(_,x)=>typeof x==="bigint"?String(x):x));

"use strict";
const ok=(x,s)=>{if(!x)throw Error(s);}, seq=n=>Array.from({length:n},(_,i)=>i),zero=n=>Array(n).fill(0n);
const pow=(p,e)=>p**BigInt(e), rem=(a,m)=>(a%m+m)%m;
const ys=[2n,9n,-37n,17n,-7n,83n];
const val=(x,p,e)=>{if(!x)return e;let v=0;while(v<e&&x%p===0n){x/=p;v++;}return v;};
function inv(s,m){let a=m,b=rem(s,m),u=0n,v=1n;while(b){const q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v];}ok(a===1n,"unit");return rem(u,m);}
function DSU(n){const p=seq(n);const get=i=>p[i]===i?i:(p[i]=get(p[i]));const unify=(a,b)=>{a=get(a);b=get(b); if(a===b)return false;p[a]=b;return true;};return {get,unify};}
function standard(n,S){
 const J=seq(6).map(()=>DSU(n));
 for(const [j,T] of S)for(const i of T.slice(1))J[j].unify(T[0],i);
 const classes=J.map(p=>{const m=new Map();for(let i=0;i<n;i++){const j=p.get(i);if(!m.has(j))m.set(j,[]);m.get(j).push(i);}return [...m.values()];});
 const E=classes.flatMap((C,j)=>C.flatMap(T=>T.slice(1).map(i=>[j,T[0],i])));
 return {classes,E};
}
function edges(n,E,v,p,h){
 const q=pow(p,h), ends=[];
 for(const [j,i,k] of E){
  const w=j===0?7n:14n*ys[j], s=val(w,p,h),d=pow(p,s);
  if(j===0&&rem((v[k].f[0]-4n*v[k].a)-(v[i].f[0]-4n*v[i].a),q)!==0n)return null;
  const delta=rem(j===0?v[k].a-v[i].a:v[k].f[j]-v[i].f[j],q);
  if(delta%d!==0n)return null;
  if(s<h){const e=h-s,m=pow(p,e);ends.push([i,k,e,rem((delta/d)*inv(w/d,m),m)]);}
 }
 return ends;
}
function solving(n,ends,p,h){
 if(!ends)return false;
 const q=pow(p,h), tree=seq(n).map(()=>[]), d=DSU(n);
 for(const [i,j,e,r] of [...ends].sort((a,b)=>b[2]-a[2]))if(d.unify(i,j)){tree[i].push([j,-r]);tree[j].push([i,r]);}
 const t=Array(n).fill(null);
 function go(i,s){t[i]=rem(s,q);for(const [j,x] of tree[i])if(t[j]===null)go(j,s+x);}
 for(let i=0;i<n;i++)if(t[i]===null)go(i,0n);
 return ends.every(([i,j,e,r])=>rem(t[i]-t[j]-r,pow(p,e))===0n);
}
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
const F=seq(3).map(i=>{const t=load("hetero_alt_"+i);const as=A=>A.map(r=>r.map(BigInt));
 return {...t,D:as(t.D),P:Object.fromEntries(Object.entries(t.P).map(([k,v])=>[k,Array.isArray(v[0])?as(v):v.map(BigInt)])),raw:as(t.raw),h:as(t.h),F0:as(t.F0),df:as(t.df)};});
const phys=(F,j)=>F.reduce((s,x,i)=>(j>>i&1)?s^x:s,0);
function edge(A,B){
 const w=Array(8).fill(null), g=seq(64);
 for(let i=0;i<16;i++){const a=phys(A.F,i),b=phys(B.F,i);if(a<8)w[a]=b;}
 for(const i of g)g[i]=8*w[i>>3]+w[i&7];
 const push=r=>r.reduce((z,x,i)=>(z[g[i]]=x,z),zero(64));
 const eq=(r,s)=>r.every((x,j)=>x===s[j]);
 for(const x of ["f3","A83","A91","A95","b","phi","x","u3"])ok(eq(push(A.P[x]),B.P[x]),"named physical port arrow");
 for(const x of ["obs","z2"])ok(A.P[x].every((r,i)=>eq(push(r),B.P[x][i])),"named physical tester/obs arrow");
 ok(A.D.every(r=>B.raw.every(s=>dot(push(r),s)===0n)),"literal stable word permutation preserves raw equations");
 return push;
}
function build(A,B,p,h,k,J){
 const H=Math.max(h,k), q=pow(p,H),neq=64*J.length;
 const no=2*28; // 16 return + 12 probe values at each original clock
 const rows=[], rr=[], sides=[A,B],depth=[h,k], push=edge(A,B);
 for(let c=0;c<2;c++){
   const X=sides[c], d=depth[c], z=pow(p,H-d), u=c===0?1n:-1n;
   const tr=(r,j,v)=>{const a=c===0?push(v):v;for(let i=0;i<J.length;i++)if(J[i][0]===j){
      const f=u*pow(p,H-J[i][1]);for(let k=0;k<64;k++)r[64*i+k]=f*a[k];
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
 const all=rowMembership(rows,p,H), pre=neq?rowMembership(rows.map(r=>r.slice(0,neq)),p,H):{length:0};
 return {len:all.length-pre.length,yes:(v,w)=>all.yes(zero(neq).concat(rawOutput(A,p,h,H,v),rawOutput(B,p,k,H,w)))};
}
function rawOutput(A,p,h,H,v){
 const out=zero(28), g=pow(p,H-h);
 for(let i=0;i<181;i++)if(v.x[i]!==0n)for(let j=0;j<16;j++)out[j]+=g*v.x[i]*A.F0[i][j];
 if(p===2n)for(let i=0;i<12;i++)out[i+16]=pow(p,H-1)*v.probe[i];
 return out;
}
function values(A,v){
 const out=[];
 for(let j=0;j<6;j++){
  const r=v.x.slice(75+16*j,91+16*j);
  out.push(seq(3).map(i=>dot(r,A.df.map(a=>a[i]))));
 }
 return out;
}
function crit(A,B,p,h,k,J,V,W){
 const u=values(A,V),v=values(B,W);let longest=0,x=0n;
 for(const [j,l] of J){
  const q=pow(p,l);
  if(p===2n)for(let w=0;w<2;w++)
   if(rem(pow(p,h-1)*V.probe[2*j+w]-pow(p,k-1)*W.probe[2*j+w],q)!==0n)return false;
  const w=j===0?7n:14n*ys[j], a=val(w,p,l),g=pow(p,a),ell=l-a;
  if(j===0&&rem((u[j][0]-4n*u[j][1])-(v[j][0]-4n*v[j][1]),q)!==0n)return false;
  const b=rem(v[j][j===0?1:0]-u[j][j===0?1:0],q);if(b%g!==0n)return false;
  if(ell>0){
    const R=pow(p,ell), d=rem((b/g)*inv(w/g,R),R);
    if(rem(x-d,pow(p,Math.min(longest,ell)))!==0n)return false;
    if(ell>longest){longest=ell;x=d;}
  }
 }
 return true;
}
function predicted(p,h,k,J){
 const D=J.reduce((s,[j,l])=>s+l*(j===0?2:1),0);
 const L=Math.max(0,...J.map(([j,l])=>l-val(j===0?7n:14n*ys[j],p,l)));
 return 16*(h+k)-D+L+(p===2n?24-2*J.filter(([j,l])=>l===Math.min(h,k)).length:0);
}
function proto(){return {x:zero(181),probe:zero(12)};}
function useF(X,V,j,a){
  const i=X.df.findIndex(d=>d[0]===1n||d[0]===-1n);
  ok(i>=0,"raw primitive f3 witness");V.x[75+16*j+i]=a*X.df[i][0]; 
}
let rndSeed=0x5ca7a41d;
function rnd(b){rndSeed^=rndSeed<<13;rndSeed^=rndSeed>>>17;rndSeed^=rndSeed<<5;return BigInt((rndSeed>>>0)%b);}
function trials(){
 let index=0,probes=0,cases=0,yes=0,no=0,hosts=0;
 for(const [i,j] of [[0,1],[1,2],[2,0],[0,2]])for(const p of [2n,5n,7n])for(const [h,k] of [[3,2],[2,4],[4,3]]){
  const A=F[i],B=F[j],m=Math.min(h,k);
  for(const J of [[[1,m],[4,m-1]],[[0,m],[1,m-1]],[[0,m-1],[4,m]]]){
   const prep=build(A,B,p,h,k,J);
   ok(prep.len===predicted(p,h,k,J),"actual raw-linked output cardinality");index++;
   for(let t=0;t<6;t++){
    const V=proto(),W=proto();
    if(t%2){for(const [s] of J){useF(A,V,s,rnd(50));useF(B,W,s,rnd(50));}}
    if(p===2n&&t>=3){for(const [s] of J){V.probe[2*s]=rnd(2);W.probe[2*s]=rnd(2);}probes++;}
    const e=crit(A,B,p,h,k,J,V,W),f=prep.yes(V,W);
    ok(e===f,"actual raw-linked membership vs heterogeneous residue tag");cases++;if(e)yes++;else no++;
   }
  }
 }
 {
   const A=F[0],B=F[2],V=proto(),W=proto(),h=4,k=3;
   useF(A,V,1,7n);
   ok(build(A,B,7n,h,k,[[1,3],[4,2]]).yes(V,W),"7-adic two-clock match");
   ok(!build(A,B,7n,h,k,[[1,3],[4,3]]).yes(V,W),"raise ONLY second common clock: obstruction");
   ok(build(A,B,7n,h,k,[[4,3]]).yes(V,W)&&build(A,B,7n,h,k,[[1,3]]).yes(V,W),"marginals still glue");hosts+=4;
 }
 {
   const A=F[0],B=F[2],V=proto(),W=proto(),h=3,k=2;
   V.probe[0]=1n;W.probe[0]=1n;
   ok(build(A,B,2n,h,k,[[0,1]]).yes(V,W),"below both top digits");
   ok(!build(A,B,2n,h,k,[[0,2]]).yes(V,W),"equal normalized bits but literal shallow bit must be zero");
   W.probe[0]=0n;
   ok(build(A,B,2n,h,k,[[0,2]]).yes(V,W),"deep top digit free");hosts+=3;
 }
 {
   const A=F[0],B=F[2],P=edge(A,B);
   const v=[[-1,19],[-1,23],[1,26],[1,30],[-1,35],[-1,39],[1,42],[1,46]].reduce((r,[c,j])=>(r[j]=BigInt(c),r),zero(64));
   const w=P(v);
   ok(A.raw.every(s=>dot(v,s)===0n)&&B.raw.every(s=>dot(w,s)===0n),"stale port witness is genuinely raw on both sides");
   ok(dot(v,A.P.f3)===0n&&dot(w,B.P.f3)===0n&&dot(w,A.P.f3)===1n,"stale literal tap alters marked equality");hosts++;
 }
 return {index,cases,yes,no,probes,hosts};
}
text(trials());
