#!/usr/bin/env node
'use strict';
// Pass CHAIN45 checker, ROBUST42 script, ASSIGN41 script, then the native intrinsic-comparison directory.
const fs=require('node:fs'),{createHash}=require('node:crypto');
const [chain,...args]=process.argv.slice(2);
let src=fs.readFileSync(chain,'utf8');
if(createHash('sha256').update(src).digest('hex')!=='16e98a7fb71fc767f8671518f37f790e3073266e1f40648d1fc12a4526b8f9dc')throw Error('wrong CHAIN45 pin');
const marker=' return {rows:n,rawRank:';
if(src.split(marker).length!==2)throw Error('wrong CHAIN45 hook');
const hook=String.raw`
 const faithfulNative=(()=>{
  let mapBasis=0,divided=0,strict=0,linearNoSection=0,fixedConstants=0,idealGenerators=0,localMembership=0;
  const localRows=markSpan(R,64), coords=icoords(localRows,64);
  for(let i=0;i<2;i++){
   coords(P[i].map(x=>2n*x));localMembership++;
   check(R.every(row=>dot0(row,Z[i])%2n===0n)&&P.every((m,j)=>dot0(m,Z[i])===-BigInt(i===j)),'original local pp identities');
  }
  check(df.some(x=>x%2n!==0n)&&R.every(x=>dot0(x,df)===0n),'actual free stable local vector is not in the top divisible strip');
  const schedules=[];
  for(const p of [2n,7n]){
   const native=deq.filter(([f])=>f===p),m=native.length;
   for(const [i,[,y,A,M,eps]] of native.entries()){
    const pivot=A.findIndex(x=>x!==0n);
    check(pivot>=0&&eq(A,ev(n,pivot).map(x=>x*p*eps))&&weights[pivot]===p&&eq(columns[pivot],M.map(x=>x*p)),'genuine compiled pP identity');
    check(eq(native.map(([,Y])=>dot0(M,Y)),ev(m,i).map(x=>eps*x)),'all primitive signed PZ identities');
   }
   for(const er of (p===2n?[1,2,3,4]:[1,2,3,7])){
    const pn=Number(p);
    for(let h=1;h<=6;h++){
     const Mod=p**BigInt(h), u=Mod/p;
     const mono=(x,j)=>[ ((x*p**BigInt(Math.floor(j/er)))%Mod+Mod)%Mod, j%er ];
     const eqm=(a,b)=>a[0]===0n&&b[0]===0n||a[0]===b[0]&&a[1]===b[1];
     for(const [i,[,y,A,M,eps]] of native.entries())for(let j=0;j<er;j++){
      check(A.every(x=>!mono(x*eps*u,j)[0])&&eqm(mono(dot0(M,y)*eps*u,j),mono(u,j)),'signed native split map at actual clock');
      check(native.every(([,,,Q],k)=>eqm(mono(dot0(Q,y)*eps*u,j),mono(BigInt(i===k)*u,j))),'off-probe read leakage');
      if(j===1)check(mono(u,j)[0]!==0n&&mono(u,j)[1]!==0,'circle must contain output outside the old p-member subset');
      mapBasis++;
      for(let k=1;k<h;k++){
       const d=p**BigInt(h-k),Q=p**BigInt(k),v=Q/p;
       check(eqm(mono(dot0(M,y)*eps*d*v,j),mono(u,j))&&A.every(x=>x*eps*v%Q===0n)&&v%Q!==0n,'wrong actual divided transition');
       check(u%Q===0n,'ordinary strict reduction must erase probe');
       divided++;strict++;
      }
     }
    }
    const all=er<=3?Array.from({length:pn**er},(_,n)=>Array.from({length:er},(_,j)=>Math.floor(n/pn**j)%pn)):
       Array.from({length:er},(_,i)=>Array.from({length:er},(_,j)=>Number(j===i)));
    let fixed=0;
    for(const a of all){
     const first=a.findIndex(x=>x!==0),fro=new Array(er).fill(0);
     for(let i=0;i<er;i++)if(i*pn<er)fro[i*pn]=a[i];
     const fx=a.every((x,j)=>x===fro[j]);
     if(fx){check(a.slice(1).every(x=>x===0),'extraneous Frobenius-fixed coefficient');fixed++;}
     if(a[0]===1&&er>1){const piA=[0,...a.slice(0,-1)];check(piA[1]===1&&piA.some(Boolean),'native scalar π must not annihilate any lift of residue 1');linearNoSection++;}
     if(first>=0){
      const orbit=Array.from({length:er-first},(_,j)=>Array.from({length:er},(_,i)=>a[i-j]||0));
      check(orbit.every((row,j)=>row.findIndex(x=>x!==0)===first+j),'π-multiple orbit must span its unique ideal by triangularity');
      idealGenerators++;
     }
    }
    if(er<=3)check(fixed===pn,'fixed-coefficient extractor must give exactly F_p');
    fixedConstants+=fixed;
    schedules.push([pn,er,m]);
   }
  }
  return {localMembership,mapBasis,divided,strict,linearNoSection,fixedConstants,idealGenerators,schedules};
 })();
`;
src=src.replace(marker,JSON.stringify(hook).slice(1,-1)+' return {faithfulNative,rows:n,rawRank:');
const logs=[];
new Function('require','process','console',src.slice(src.indexOf('\n')+1))(require,{argv:[null,null,...args]},{log:x=>logs.push(x)});
if(logs.length!==1)throw Error('wrong native output');
const out=JSON.parse(logs[0]);
if(!out.chain?.faithfulNative)throw Error('missing faithful-probe receipts');
console.log(JSON.stringify(out,null,2));
