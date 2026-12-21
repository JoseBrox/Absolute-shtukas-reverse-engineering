#!/usr/bin/env node
'use strict';
// Run with CUT46 checker, CHAIN45 checker, ROBUST42 script, ASSIGN41 script, then the native intrinsic-comparison directory.
const fs=require('node:fs'),{createHash}=require('node:crypto');
const sha=s=>createHash('sha256').update(s).digest('hex');
const [cut,...args]=process.argv.slice(2);
let src=fs.readFileSync(cut,'utf8');
if(sha(src)!=='003dfc5a691448a9cb62f7bf65e59f77324bc58f3091a7086c8ec5fb7e656706')throw Error('wrong CUT46 pin');
const needle='const cut46={primary:';
if(src.split(needle).length!==2)throw Error('bad native CUT anchor');
const injection=`
 const m=makeCut(127), C=m.a[301];
 check(m.slot===0&&m.idx===42&&m.a[12]===1n&&C>0n&&weights[12]===1n&&weights[301]===1n,'wrong bridge row');
 check(dy.a[12]===1n&&!dy.a[301]&&!se.a[12]&&se.a[301]===1n,'wrong scored rows in bridge quotient');
 const link={b:[m.slot,m.idx],C:String(C),support:m.supp.map(x=>x[0]),A:dy.supp.map(([i,x])=>[i,String(x)]),B:se.supp.map(([i,x])=>[i,String(x)])};
`;
const esc=s=>JSON.stringify(s).slice(1,-1);
src=src.replace(needle,esc(esc(injection))+' const cut46={link,primary:');
const o=[];new Function('require','process','console',src.slice(src.indexOf('\n')+1))(require,{argv:[null,null,...args]},{log:s=>o.push(s)});
if(o.length!==1)throw Error('unexpected CUT receipt');
const {b,C,support,A,B}=JSON.parse(o[0]).cut46.link;
if(b.join()!=='0,42'||support.join()!=='12,18,292,293,294,298,299,300,301,302,303'||C.length!==1039||sha(C)!=='1dd2ce483a0e6245b0afbcafba612265a3b42d319768d141c85186449e118224'||BigInt(C)%49n!==36n||BigInt(C)%2n!==1n)throw Error('wrong literal e127 coefficient receipt');
const cells=A.concat(B).map(([i])=>i), n=cells.length;
if(A.map(x=>x[0]).join()!=='0,2,12,14,37,363,372,374'||B.map(x=>x[0]).join()!=='156,162,301,302,303'||new Set(cells).size!==n)throw Error('nonliteral supports');
const xs=A.map(([,x])=>BigInt(x)).concat(B.map(()=>0n)),ys=A.map(()=>0n).concat(B.map(([,x])=>BigInt(x)));
const pure=cells.map((_,i)=>cells.map((_,j)=>BigInt(i===j)));
function rank(M){M=M.map(v=>v.slice());let r=0;for(let j=0;j<n;j++){const i=M.findIndex((v,i)=>i>=r&&v[j]);if(i<0)continue;[M[i],M[r]]=[M[r],M[i]];for(let k=r+1;k<M.length;k++)if(M[k][j]){const a=M[r][j],b=M[k][j];M[k]=M[k].map((x,z)=>a*x-b*M[r][z]);}r++;}return r;}
let total=0;
for(let mask=0;mask<1<<n;mask++){
 const D=pure.filter((_,i)=>(mask>>i)&1), aOpen=(mask&255)!==255,bOpen=(mask>>8)!==31;
 for(let x=0;x<2;x++)for(let y=0;y<2;y++){
  const actual=rank(D.concat(x?[xs]:[],y?[ys]:[]))-D.length;
  if(actual!==x*Number(aOpen)+y*Number(bOpen))throw Error('wrong split rank');total++;
 }
}
const det=(x,y)=>x[0]*y[1]-x[1]*y[0], e=[1n,0n],f=[0n,1n],g=[1n,BigInt(C)];
if(det(e,f)!==1n||det(e,g)!==BigInt(C)||det(f,g)!==-1n)throw Error('bridge minors');
const hist=[3,1,1,3],wild=[1,3,3,1], flags=[[1,1],[1,0],[0,1],[0,0]];
const weighted=(h,rule)=>h.reduce((z,w,i)=>z+w*rule(...flags[i]),0);
if(weighted(hist,(x,y)=>x+y)!==weighted(wild,(x,y)=>x+y)||weighted(hist,(x,y)=>x||y)!==5||weighted(wild,(x,y)=>x||y)!==7)throw Error('atomic hostile');
console.log({originalBridge:'e127',coefficientDigits:C.length,splitRankCases:total,pairedMinorUnitsAt2And7:true,atomicGap:'1/4'});
