#!/usr/bin/env node
'use strict';
// Run with CHAIN45 checker, ROBUST42 script, ASSIGN41 script, then the native intrinsic-comparison directory.
const fs=require('node:fs'),{createHash}=require('node:crypto');
const [chain,...args]=process.argv.slice(2);
let src=fs.readFileSync(chain,'utf8');
if(createHash('sha256').update(src).digest('hex')!=='16e98a7fb71fc767f8671518f37f790e3073266e1f40648d1fc12a4526b8f9dc')throw Error('wrong CHAIN45 pin');
const marker=' return {rows:n,rawRank:';
if(src.split(marker).length!==2)throw Error('wrong CHAIN45 hook');
const hook=String.raw`
 const wittNative=(()=>{
  let namedDimensions=0, detectorBasis=0, chains=0, finiteThetas=0, rawWord=0;
  const receipts=[];
  for(const p of [2n,7n]){
   const native=deq.filter(([f])=>f===p),m=native.length;
   check(m===(p===2n?12:2),'actual named p-tester multiplicity');
   const e132=ev(n,132);
   check(eq(native.map(([,y])=>dot0(e132,y)),p===2n?[1n,...Array(11).fill(0n)]:[0n,0n]),'actual e132 observer');
   for(const [i,[,y,A,P,sgn]] of native.entries()){
    check(eq(native.map(([,Y])=>dot0(P,Y)),ev(m,i).map(x=>sgn*x)),'all actual named probe pairings');
    check(A.filter(x=>x!==0n).length===1&&A.some(x=>x===sgn*p),'original detector column');
   }
   for(let N=0;N<=(p===2n?4:2);N++){
    const e=Number(p**BigInt(N));
    for(let h=1;h<=6;h++){
     const Mod=p**BigInt(h),u=Mod/p;
     const mono=(x,j)=>[ ((x*p**BigInt(Math.floor(j/e)))%Mod+Mod)%Mod, j%e ];
     const equal=(x,y)=>(!x[0]&&!y[0])||x[0]===y[0]&&x[1]===y[1];
     const power=(x,k)=>mono(x[0]**BigInt(k),x[1]*k);
     const z_j=j=>mono(1n,Number(p**BigInt(N-j)));
     for(let j=0;j<=N;j++){
      if(j){check(equal(power(z_j(j),Number(p)),z_j(j-1)),'actual Frobenius root prefix');chains++;}
      check(equal(power(z_j(j),Number(p**BigInt(j))),mono(p,0)),'ordinary lift evaluates to p');
      if(h===j+1)finiteThetas++;
     }
     if(N>0&&h===1)check(z_j(N)[0]===1n&&z_j(N)[1]===1&&Array.from({length:e},(_,a)=>a).every(a=>mono(1n,a*Number(p))[0]===0n||mono(1n,a*Number(p))[1]!==1),'no next Frobenius root in literal stage');
     for(const [i,[,y,A,P,sgn]] of native.entries())for(let j=0;j<e;j++){
      check(A.every(x=>!mono(x*u,j)[0])&&equal(mono(dot0(P,y)*u,j),mono(sgn*u,j)),'extended raw equation or signed probe');
      check(equal(mono(dot0(e132,y)*u,j),mono(BigInt(p===2n&&i===0)*u,j)),'extended original word detector');
      if(j===1)check(mono(u,j)[0]!==0n&&mono(u,j)[1]===1,'new output not in old p-member probe');
      detectorBasis++;
     }
     let r=0;for(const d of weights){if(d!==p)check(d%p!==0n,'old nonunit pivot profile');r+=d===p?1:0;}
     check(r===m,'wrong normalized literal torsion');namedDimensions+=r;rawWord++;
    }
    receipts.push([Number(p),N,e,m,e*m]);
   }
  }
  return {namedDimensions,detectorBasis,chains,finiteThetas,rawWord,receipts};
 })();
`;
src=src.replace(marker,JSON.stringify(hook).slice(1,-1)+' return {wittNative,rows:n,rawRank:');
const logs=[];
new Function('require','process','console',src.slice(src.indexOf('\n')+1))(require,{argv:[null,null,...args]},{log:x=>logs.push(x)});
if(logs.length!==1)throw Error('wrong native output');
const out=JSON.parse(logs[0]);
if(!out.chain?.wittNative)throw Error('missing native Witt receipts');
console.log(JSON.stringify(out,null,2));
