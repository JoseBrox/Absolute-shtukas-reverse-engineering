"use strict";
// Node.js replay. Argument: directory containing the eight pinned native intrinsic-comparison files.
const fs=require("node:fs"),path=require("node:path"),{createHash}=require("node:crypto");
const dir=process.argv[2]||".",file=path.join(dir,"sixteen-letter-max11-k-prime-seven-four-copy-repair.js");
const buf=fs.readFileSync(file);
if(createHash("sha1").update("blob "+buf.length+"\0").update(buf).digest("hex")!=="984bad3db25c0fa9158bcd861f72a9f73ff74a09")throw Error("wrong native packed-pencil source");
let stock=buf.toString("utf8");
function replace(x,y){
 if(stock.split(x).length!==2)throw Error("wrong native report anchor");
 stock=stock.replace(x,y);
}
// Same report-only instrumentation as AP-007.12b. The original source itself checks all seven dependent Git blobs.
replace("return receipts;","return JSON.parse(JSON.stringify({ D:stable.map(s=>s.D),old:stableForm,fix:Hfix,raw:rawA,obs:obs,z2:z2 },(k,v)=>typeof v==='bigint'?String(v):v));");
replace("JSON.stringify(got,null,2)","JSON.stringify(got.markedProfiles)");
const records=[];
new Function("require","process","console",stock)(require,{argv:["node",file,dir]},{log:s=>records.push(s)});
if(records.length!==1)throw Error("wrong native report stream");
const data=JSON.parse(records[0]);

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





function mixedCap46(data,rat){
 const {q,add,sub,mul,div,dot,inDot,solve}=rat();
 const seq=n=>Array.from({length:n},(_,i)=>i), M=A=>A.map(r=>r.map(BigInt));
 const tr=A=>seq(A[0].length).map(i=>A.map(r=>r[i]));
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;for(;b;)[a,b]=[b,a%b];return a;};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const ck=(ok,s)=>{if(!ok)throw Error(s);};
 const ABS=x=>x<0n?-x:x;
 const mod=(a,p)=>(a%p+p)%p;
 const ints=[M(data.old),M(data.fix)];
 function endpoint(A){
  const n=A.length,p=101n,u=A.map(r=>r.map(x=>Number(mod(x,p))));
  const pin=[];for(let i=0,h=0;i<n;i++){
   const j=u.findIndex((r,k)=>k>=h&&r[i]);if(j<0)continue;
   [u[j],u[h]]=[u[h],u[j]];
   let v=1;while(v*u[h][i]%101!==1)v++;
   for(let k=i;k<n;k++)u[h][k]=u[h][k]*v%101;
   for(let j=h+1;j<n;j++){const v=u[j][i];if(v)for(let k=i;k<n;k++)u[j][k]=(u[j][k]+10201-v*u[h][k])%101;}
   pin.push(i);h++;
  }
  ck(pin.length===16,"native endpoint rank changed");
  const block=pin.map(i=>pin.map(j=>q(A[i][j])));
  let e=q(1n);
  for(let i=0;i<16;i+=2){
    const j=block[i].findIndex((a,k)=>k>i&&a[0]);ck(j>=0,"native principal endpoint is singular");
    if(j!==i+1){[block[j],block[i+1]]=[block[i+1],block[j]];for(const r of block)[r[j],r[i+1]]=[r[i+1],r[j]];
      e=q(-e[0],e[1]);}
    const v=block[i][i+1];e=mul(e,v);
    for(let k=i+2;k<16;k++)for(let l=i+2;l<16;l++)
       block[k][l]=add(block[k][l],div(sub(mul(block[i+1][k],block[i][l]),mul(block[i][k],block[i+1][l])),v));
  }
  ck(e[0]&&e[1]===1n,"wrong integral endpoint orientation Pfaffian");
  const X=pin.map(i=>A[i].slice());if(e[0]<0n)X[0]=X[0].map(x=>-x);
  return {pin,signed:e[0],den:ABS(e[0]),X};
 }
 function id(n){return seq(n).map(i=>seq(n).map(j=>BigInt(i===j)));}
 function detZ(A){
  A=A.map(r=>r.slice());const n=A.length;let prev=1n,sgn=1n;
  for(let k=0;k+1<n;k++){
   const r=A.findIndex((u,i)=>i>=k&&u[k]);if(r<0)return 0n;
   if(r!==k){[A[r],A[k]]=[A[k],A[r]];sgn=-sgn;}
   const u=A[k][k];
   for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
    const v=A[i][j]*u-A[i][k]*A[k][j];ck(v%prev===0n,"invalid integer Bareiss division");A[i][j]=v/prev;
   }
   for(let i=k+1;i<n;i++)A[i][k]=0n;
   prev=u;
  }
  return A[n-1][n-1]*sgn;
 }
 const [D0,D1,Root]=data.D.map(M);
 ck(Root.length===2&&Root.every((r,i)=>r.length===96&&r.every((x,j)=>x===BigInt(j===[83,67][i]))),"actual native K roots changed");
 const DK=Root.map(r=>seq(120).map(i=>{const f=i/5|0,j=i%5;return j?r[4*f+j-1]:-r.slice(4*f,4*f+4).reduce((a,b)=>a+b,0n)}));
 const D=[D0,D1,DK], G=D.map(A=>A.map(r=>A.map(s=>dot(r,s))));
 ck(G.map(A=>detZ(A).toString()).join()==="377487360000,136080,4","wrong actual word Gram");
 const Jblocks=D.map((A,i)=>tr(solve(G[i],A))), 
   denBlocks=Jblocks.map(A=>A.flat().reduce((s,[x,y])=>lcm(s,y),1n)),
   L=denBlocks.reduce(lcm,1n);
 ck(denBlocks.map(String).join()==="2400,1260,2"&&L===50400n,"wrong native clearing");
 const U=Jblocks.map(A=>A.map(r=>r.map(([x,y])=>{
  ck(L%y===0n,"dual word clearing is not exact");
  return x*(L/y);
 })));
 let exactSection=0;
 for(const [a,B] of U.entries())for(const [i,r] of D[a].entries())for(const [j,s]of tr(B).entries()){
   ck(dot(r,s)===(i===j?L:0n),"word lift not solving the exact marked equation");
   exactSection++;
 }
 const parts=[...seq(3).map(i=>[i*25,25,0]),...seq(6).map(i=>[75+i*16,16,1]),...seq(5).map(i=>[171+i*2,2,2])];
 const E0=endpoint(ints[0]),E1=endpoint(ints[1]);
 function raw(E,A){
  return E.X.map(r=>parts.flatMap(([l,n,a])=>A[a].map(v=>dot(v,r.slice(l,l+n)))));
 }
 const W0=raw(E0,U),W1=raw(E1,U);
 ck(W0.every(r=>r.length===1176)&&W1.every(r=>r.length===1176),"native tagged dimension");
 const C=detZ(W0.map(r=>W1.map(s=>dot(r,s))));
 const denom=E0.den*E1.den*L**32n, read=q(C,denom);
 ck(C>0n,"orientation normalization did not produce the native positive scalar");
 // Independent exact contraction using the original 181 covariant coordinates,
 // via a different square solve; no word lift table is supplied to this path.
 const Gi=G.map(A=>solve(A,id(A.length)));

 const cr=E0.X.map(r=>E1.X.map(s=>{
   let w=q(0n);
   for(const [l,n,a]of parts){
    const R=r.slice(l,l+n).map(x=>q(x)), S=s.slice(l,l+n).map(x=>q(x));
    w=add(w,inDot(R,Gi[a].map(v=>inDot(v,S))));
   }
   return w;
 }));
 const flat=cr.flat(),m=flat.reduce((s,[a,b])=>lcm(s,b),1n);
 const independent=q(detZ(cr.map(r=>r.map(([a,b])=>a*(m/b)))),m**16n*E0.den*E1.den);
 ck(read.join()===independent.join(),"native raw/covariant two computations disagree");
 ck(read.join()==="104127923320775794471363443048708044,4153612763671875","wrong original endpoint comparison target");
 function collapse(v) {
  // Hostile map: identify the six OR3 copies but leave all other tags.
  const s=v.slice(0,192);
  for(let i=0;i<64;i++){let q=0n;for(let k=0;k<6;k++)q+=v[192+64*k+i];s.push(q);}
  return s.concat(v.slice(576));
 }
 const arr0=W0.map(collapse),arr1=W1.map(collapse),bad=detZ(arr0.map(r=>arr1.map(s=>dot(r,s))));
 ck(bad===0n&&C>0n,"wrong original or tag-erased native cap");
 function exactRank(A){
  const B=A.map(r=>A.map(t=>q(dot(r,t))));let h=0;
  for(let i=0;i<B.length;i++){
   const j=B.findIndex((r,k)=>k>=h&&r[i][0]);if(j<0)continue;
   [B[h],B[j]]=[B[j],B[h]];const q=B[h][i];B[h]=B[h].map(x=>div(x,q));
   for(let j=h+1;j<B.length;j++)if(B[j][i][0]){const v=B[j][i];B[j]=B[j].map((x,k)=>sub(x,mul(v,B[h][k])));}
   h++;
  }
  return h;
 }
 const hostileRanks=[W0,W1,arr0,arr1].map(exactRank);
 ck(hostileRanks.join()==='16,16,11,12','unexpected native ranks after tag erasure');

 function val(n,p){let h=0;while(n&&n%p===0n){n/=p;h++;}return h;}
 // Independent, literal summed tableau on a small pointed example with tags A0,B0,A1.
 const u=[[1n,1n,1n],[0n,1n,-1n]],v=[[1n,2n,-1n],[1n,0n,1n]];
 let sum=0n;
 for(const a of seq(3))for(const b of seq(3))for(const c of seq(3))for(const d of seq(3))
  sum+=u[0][a]*u[1][b]*v[0][c]*v[1][d]*(BigInt(a===c&&b===d)-BigInt(a===d&&b===c));
 const merge=w=>[w[0]+w[1],w[2]], f1=u.map(merge), f2=v.map(merge), t=detZ(f1.map(r=>f2.map(s=>dot(r,s))));
 ck(sum===-8n&&t===-12n,"literal mixed cap small hostile replay");
 return {readerWords:W0[0].length,shape:[25,16,2],gramDet:G.map(x=>String(detZ(x))),denBlocks:denBlocks.map(String),
  L:String(L),sectionChecks:exactSection,principal:[E0,E1].map(e=>[e.pin,String(e.signed),String(e.den)]),
  cap:String(C),factorDenominator:String(denom),value:read.map(String),badForgotCopies:String(bad),hostileRanks,
  v2v7:[val(C,2n),val(C,7n)],readProof:{direct:read.map(String),independent:independent.map(String)},control:[String(sum),String(t)]};
}

console.log(JSON.stringify(mixedCap46(data,rational43),null,2));
