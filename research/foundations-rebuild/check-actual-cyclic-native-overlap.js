#!/usr/bin/env node
"use strict";
// Argument: directory containing the pinned research/intrinsic-comparison files.
const fs=require("node:fs"), path=require("node:path"), crypto=require("node:crypto");
const dir=process.argv[2]||".", name="sixteen-letter-max11-k-prime-seven-four-copy-repair.js";
const bytes=fs.readFileSync(path.join(dir,name));
const sha=crypto.createHash("sha1").update("blob "+bytes.length+"\0").update(bytes).digest("hex");
if(sha!=="984bad3db25c0fa9158bcd861f72a9f73ff74a09")throw Error("wrong native checker blob");
let source=String(bytes);
function inject(a,b){
 if(source.split(a).length!==2)throw Error("native capture anchor missing/ambiguous: "+a);
 source=source.replace(a,b);
}
const e="receipts.push({label:'dyadic-pp-observation',depthPairs,ppChecks});";
inject(e,e+"\n"+[
  "const aaOverlap=[M.Q[1],S.Q[1],kg[0].Q[1]], nnOverlap=[M.C[3],S.ann[3],kg[0].ann[3]];",
  "const raw=aaOverlap.map((q,j)=>tr(q).concat(big(nnOverlap[j]),stable[j].C));",
  "captureOrbit({H:Hfix,D:stable.map(s=>s.D),ports:[f3,phi,A83,A91,A95,b],testers:z2,obs,raw});"
].join("\n"));
inject('new Function("E","D","data","OW",code+work)','new Function("E","D","data","OW","captureOrbit",code+work)');
inject('JSON.parse(read("eight-donor-complementary-transpose.json")),OW\n);','JSON.parse(read("eight-donor-complementary-transpose.json")),OW,captureOrbit\n);');
let captured;
new Function("require","process","console","captureOrbit",source)(require,{argv:[null,null,dir]},{log:()=>{}},d=>{captured=d;});
if(!captured)throw Error("native form not captured");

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
function certify(d) {
 const ok=(x,s)=>{if(!x)throw Error(s);};
 const n=181, seq=n=>Array.from({length:n},(_,i)=>i), as=A=>A.map(r=>r.map(BigInt));
 const H=as(d.H),D=d.D.map(as),ports=as(d.ports),T=as(d.testers),obs=as(d.obs),raw=d.raw.map(as);
 const dot=(u,v)=>u.reduce((a,x,i)=>a+x*v[i],0n);
 const Z=n=>Array(n).fill(0n);
 const ppRanks=[39,48,94], dims=[64,64,96];
 raw.forEach((A,j)=>{
   const s=irSmith(A,A[0].length).d, want=j===1?["2","2"]:[];
   ok(s.length===ppRanks[j]&&s.filter(x=>x!==1n).map(String).join()===want.join(),"actual receiver Smith");
   ok(D[j].length===dims[j]-ppRanks[j]&&irSmith(D[j],dims[j]).d.every(x=>x===1n),"primitive free readers");
   ok(D[j].every(r=>A.every(a=>dot(r,a)===0n)),"literal original equations");
 });
 ok(T.every(t=>raw[1].every(a=>dot(a,t)%2n===0n)&&ports.every(a=>dot(a,t)===0n)),"actual radical testers");
 ok(T.every((t,i)=>obs.every((a,j)=>dot(a,t)===-BigInt(i===j)))&&D[1].every(r=>obs.every(a=>dot(a,r)===0n)),"literal probe splitting");
 const W=D[1].map(r=>ports.map(a=>dot(a,r)));
 ok(W.every(([f,z,a,b,c,d])=>z===0n&&!(a%2n)&&!(b%2n)&&c===-2n*f&&d===2n*f),"actual port identities");
 const half=W.map(([f,_,a,b])=>[f,a/2n,b/2n]);
 ok(irSmith(half,3).d.join()==="1,1,1","primitive labelled half-ports");
 const I=seq(n).map(i=>seq(n).map(j=>BigInt(i===j)));
 ok(H.every((r,i)=>r.every((v,j)=>v===-H[j][i])),"true alternating sign");
 const native=irSmith(H,n,H.concat(I));
 ok(native.d.join()===Array(16).fill("1").join(),"sixteen unit returns");
 const F=native.E.slice(0,n).map(r=>r.slice(0,16)), C=native.E.slice(n);
 ok(native.E.slice(0,n).every(r=>r.slice(16).every(x=>!x)),"no omitted return slots");
 const local=(j,r)=>dot(r.slice(75+16*j,91+16*j),half.map(x=>x[0]));
 const a0=r=>dot(r.slice(75,91),half.map(x=>x[1])); const b0=r=>dot(r.slice(75,91),half.map(x=>x[2]));
 const ys=[2n,9n,-37n,17n,-7n,83n],gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
 const K=seq(165).map(j=>C.map(r=>r[j+16]));
 const Rels=K.map(k=>{
   const a=a0(k),b=b0(k), f=seq(6).map(j=>local(j,k));
   ok(a%7n===0n&&f.every((x,j)=>x===2n*ys[j]*a),"complete projected kernel");
   return [a/7n,b];
 });
 ok(irSmith(Rels,2).d.join()==="1,1","both projected generators are exact");
 const except=(S,k)=>S.some(j=>k>=75+16*j&&k<91+16*j);
 function Dims(S) {
   if(!S.length)return [0,1n];
   if(S.includes(0))return [S.length,7n];
   return [S.length-1,14n*S.map(i=>ys[i]).reduce(gcd,0n)];
 }
 const pval=(x,p,e)=>{if(!x)return e;let i=0;while(i<e&&x%p===0n){x/=p;i++;}return i;};
 function length(M,p,h){
   const q=p**BigInt(h), rem=x=>(x%q+q)%q,A=M.map(r=>r.map(rem));
   const rows=A.length,cols=A[0].length;let z=0;
   function inv(u){let a=q,b=u,x=0n,y=1n;while(b){const k=a/b;[a,b]=[b,a-k*b];[x,y]=[y,x-k*y];}ok(a===1n,"unit");return rem(x);}
   for(let i=0;i<Math.min(rows,cols);i++){
     let a=-1,b=-1,v=h;
     pivot:for(let j=i;j<rows;j++)for(let k=i;k<cols;k++){
       const w=pval(A[j][k],p,h);if(w<v){a=j;b=k;v=w;if(v===0)break pivot;}
     }
     if(v===h)break;
     [A[i],A[a]]=[A[a],A[i]];for(let j=i;j<rows;j++)[A[j][i],A[j][b]]=[A[j][b],A[j][i]];
     const d=p**BigInt(v), u=inv(A[i][i]/d);
     for(let j=i+1;j<rows;j++) if(A[j][i]){
       const f=rem(u*(A[j][i]/d));for(let k=i+1;k<cols;k++)A[j][k]=rem(A[j][k]-f*A[i][k]);
     }
     z+=h-v;
   }
   return z;
 }
 const sels=seq(64).map(i=>seq(6).filter(j=>(i>>j)&1));
 function joined(S) { return F.flatMap((r,k)=>except(S,k)?[r.concat(r)]:[r.concat(Z(16)),Z(16).concat(r)]); }
 for(const S of sels){
   const B=F.filter((_,k)=>!except(S,k)), t=irSmith(B,16).d,[free,d]=Dims(S);
   ok(t.length===16-free&&t.filter(x=>x!==1n).join()===(d===1n?"":String(d)),"literal all-subset deletion");
 }
 let joinedChecks=0,hostile=0;
 for(const p of [2n,3n,5n,7n,37n,83n])for(const h of [1,2,4])for(const S of [[],[0],[1],[4],[1,4],[0,4],[0,1,4],[0,1,2,3,4,5]]){
   const [f,d]=Dims(S);
   ok(length(joined(S),p,h)===32*h-f*h-pval(d,p,h),"actual joint image cardinality");joinedChecks++;
 }
 const d4=D[1][4],support=d4.flatMap((x,i)=>x?[[i,String(x)]]:[]);
 ok(half[4][0]===1n,"hostile receiver f1=1");
 const Z0=F[75+16+4];
 for(const p of [2n,5n])for(let h=1;h<=6;h++)for(const S of [[1],[4],[1,4]]){
   const B=joined(S), v=Z0.map(x=>p===2n?2n*x:x).concat(Z(16));
   const yes=length(B,p,h)===length(B.concat([v]),p,h);
   ok(yes===(S.length===1||(p===2n&&h===1)),"actual marginal-compatible, jointly incompatible witness");hostile++;
 }
 return {projectedKernelBasis:[[0,0,1,0,0,0,0,0],[28,7,0,126,-518,238,-98,1162]],halfSupports:[2,4,6],hostileRawSupport:support,allSubsetChecks:sels.length,joinedChecks,hostile};
}

const kernelControls=certify(captured);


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
function joined(F,n,classes){
 const R=[];
 for(let row=0;row<181;row++){
  const g=(row>=75&&row<171)?classes[Math.floor((row-75)/16)]:seq(n).map(i=>[i]);
  for(const S of g){const M=zero(16*n);for(const i of S)for(let k=0;k<16;k++)M[16*i+k]=F[row][k];R.push(M);}
 }
 return R;
}
function predictedIndex(n,E,p,h){
 const D=E.reduce((z,[j])=>z+(j===0?2:1),0);
 let sum=0;
 for(let l=1;l<=h;l++){
  const d=DSU(n);let c=n;
  for(const [j,a,b] of E)if(h-val(j===0?7n:14n*ys[j],p,h)>=l&&d.unify(a,b))c--;
  sum+=c;
 }
 return h*(D-n)+sum;
}
function tuple(F,v){
 const out=zero(16),add=(i,c)=>{for(let k=0;k<16;k++)out[k]+=c*F[i][k];};
 for(let j=0;j<6;j++)add(75+16*j+4,v.f[j]); // literal D4
 add(75+2,-v.f[0]);                       // separate f0 from the half-ports
 add(75+2,v.a-v.b);add(75+6,-v.a);         // D2−D6, and −D2
 add(7,v.noise||0n);                      // outside receiver, no effect on values
 return out;
}
let seed=0x5ca7a41d;
function rand(b){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return BigInt((seed>>>0)%b);}
const t0=()=>({f:zero(6),a:0n,b:0n,noise:0n});
function run(F){
 const tests=[
  [3,[[1,[0,1]],[2,[1,2]],[4,[2,0]]]],
  [3,[[0,[0,2]],[1,[0,1]],[2,[1,2]],[4,[2,0]]]],
  [4,[[1,[0,1,2]],[2,[1,3]],[4,[2,3]],[0,[0,3]],[5,[0,2]]]],
  [4,[[1,[0,1]],[1,[2,3]],[2,[1,2]],[0,[0,2]],[0,[1,3]],[4,[0,3]]]],
  [4,[[1,[0,1]],[1,[1,2]],[1,[2,3]],[4,[0,3]],[2,[1,2]],[5,[0,1]]]]
 ];
 let cases=0,yes=0,no=0,indices=0,hostile=0,nearBoundary=0;
 for(const [n,S] of tests){
  const {E,classes}=standard(n,S), M=joined(F,n,classes);
  for(const p of [2n,3n,5n,7n,37n])for(const h of [1,2,3,5]){
   const B=rowMembership(M,p,h),e=predictedIndex(n,E,p,h);
   ok(B.length===16*n*h-e,"actual native joint image exact count");indices++;
   for(let s=0;s<26;s++){
    const v=seq(n).map(()=>({f:seq(6).map(()=>rand(917)),a:rand(917),b:rand(917),noise:rand(917)}));
    if(s%3!==0){
     const potentials=seq(n).map(()=>rand(917));
     for(let j=0;j<6;j++)for(const C of classes[j]){
      const x=rand(917), y=rand(917);
      for(const i of C){v[i].f[j]=x-14n*ys[j]*potentials[i];if(j===0)v[i].a=y-7n*potentials[i];}
     }
     if(s%3===2){const [j,i]=E[0];v[i].f[j]+=1n;}
    }
    const a=solving(n,edges(n,E,v,p,h),p,h), b=B.yes(v.flatMap(r=>tuple(F,r)));
    ok(a===b,"actual return membership equals labelled cycle test");
    if(a)yes++;else no++;cases++;
   }
  }
 }
 const [n,S]=tests[0],{E,classes}=standard(n,S),J=joined(F,n,classes);
 for(const p of [2n,5n,7n])for(let h=1;h<=6;h++){
  const v=seq(n).map(t0),x=p===5n?1n:p;
  v[0].f[1]=x;
  const z=v.flatMap(r=>tuple(F,r)), expected=p===2n?h===1:p===7n?h<=2:false;
  ok(rowMembership(J,p,h).yes(z)===expected,"hostile exact cycle onset");
  for(const se of S){
   const {classes}=standard(n,[se]);
   ok(rowMembership(joined(F,n,classes),p,h).yes(z),"pairwise admissibility of hostile witness");hostile++;
  }
  if(p===7n&&h>=3){
   v[0].f[1]=pow(p,h-1);
   ok(rowMembership(J,p,h).yes(v.flatMap(r=>tuple(F,r))),"one shorter edge forces only minimum cycle depth");nearBoundary++;
  }
 }
 return {cases,yes,no,indices,hostile,nearBoundary};
}


function sparseGauge(d) {
 const H=d.H,n=H.length,I=seq(n).map(i=>seq(n).map(j=>BigInt(i===j)));
 const x=irSmith(H,n,H.concat(I));
 const F=x.E.slice(0,n).map(r=>r.slice(0,16));
 const Q=zero(n), v=[[28,-54],[34,54],[53,1210],[59,-1210],[77,-21],[79,28],
                   [81,-7],[95,126],[111,-518],[127,238],[143,-98],[159,1162]];
 for(const [j,g] of v)Q[j]=BigInt(g);
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
 ok(H.every(r=>dot(r,Q)===0n),"the stated sparse lift lies in the literal signed integral return kernel");
 const D=d.D[1], D4=D[4]; 
 ok(dot(D4,d.ports[0])===1n&&d.obs.every(t=>dot(D4,t)===0n),"the physical D4 control");
 const rawWitness=j=>D4.map((_,i)=>seq(16).reduce((s,z)=>s+(5n*Q[75+16*j+z]+BigInt(j===1&&z===4)*7n)*D[z][i],0n));
 ok([1,4].every(j=>rawWitness(j).every(x=>x%49n===0n)),"literal common raw slots at p=7 depth two");
 return F;
}
console.log(JSON.stringify({kernelControls,cyclicControls:run(sparseGauge(captured))},null,2));
