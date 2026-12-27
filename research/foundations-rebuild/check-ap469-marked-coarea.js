#!/usr/bin/env node
"use strict";
// node check-ap469-marked-coarea.js CHAIN45.js ROBUST42.js ASSIGN41.js native-intrinsic-comparison-dir
const fs=require("node:fs"), {createHash}=require("node:crypto");
const [chain,robust,assign,stock]=process.argv.slice(2);
if(!chain||!robust||!assign||!stock)throw Error("four explicit pinned inputs required");
const pin=(f,sha)=>{
 const data=fs.readFileSync(f);
 if(createHash("sha256").update(data).digest("hex")!==sha)throw Error("changed input bytes");
 return data.toString();
};
const base=pin(chain,"16e98a7fb71fc767f8671518f37f790e3073266e1f40648d1fc12a4526b8f9dc");
pin(robust,"7151c72dc69bcd5285f93a6a778127ef4875258d59717cb2e3b4292d1a33e0a0");
pin(assign,"ab86b02bf63e59b6a7cb62325d9c9a31393d2c680ece90869d16759de0a1fa1d");
const anchor=" return {rows:n,rawRank:48,initialRawColumns:288,additionalStableImage:16,terminalPrimitiveComplement:165,";
if(base.split(anchor).length!==2)throw Error("expected one CHAIN45 export anchor");
const probe="\n const e=ev(n,103);\n check(eq(columns[2],e)&&eq(frame[2],e)&&weights[2]===1n,\"not the original unit slot\");\n check(eq(columns[0],emb(P[0].map(x=>2n*x),85))&&eq(columns[1],emb(P[1].map(x=>2n*x),85)),\"old named probes changed\");\n check(D.every(r=>!r[18])&&deq.length===14&&deq.every(row=>!dot0(row[1],e)),\"changed originally marked tester\");\n const pairOut=deq.map(([p,y,A,mark,sign])=>{\n  const slot=A.findIndex(x=>!!x);\n  check(slot>=0&&A.every((x,j)=>x===BigInt(j===slot)*p*sign)&&dot0(mark,y)===sign,\"raw terminal observer drift\");\n  return [String(p),slot,String(sign)];\n });\n const coareaInput={first:columns.slice(0,3).map(r=>r.slice(85,149).map(String)),tester:pairOut};\n";
const instrumented=base.replace(anchor,JSON.stringify(probe+"\n").slice(1,-1)+anchor.replace("{rows:n","{coareaInput,rows:n"));
let logs=[];
new Function("require","process","console",instrumented.slice(instrumented.indexOf("\n")+1))(
 require,{argv:[null,null,robust,assign,stock]},{log:s=>logs.push(s)});
if(logs.length!==1)throw Error("wrong driver receipt");
const c=JSON.parse(logs[0]).chain, [A,B,E]=c.coareaInput.first.map(r=>r.map(BigInt));
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), must=(b,m)=>{if(!b)throw Error(m);};
const sp=r=>r.flatMap((x,j)=>x?[[j,Number(x)]]:[]);
must(eq([sp(A),sp(B),sp(E)],[[[10,2],[18,2],[26,-2]],[[17,2],[18,2],[19,-2]],[[18,1]]]),"raw head arrays");
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
const det=a=>a.length===0?1n:a.length===1?a[0][0]:
 a[0].reduce((z,x,j)=>z+(-1n)**BigInt(j)*x*det(a.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const gram=L=>L.map(a=>L.map(b=>dot(a,b))), dg=L=>Number(det(gram(L)));
const baseFlags=[[],[A],[A,B],[A,B,E]], adjFlags=[[E],[E,A],[E,A,B],[E,A,B]];
const flagD=L=>L.map(dg);
must(eq(flagD(baseFlags),[1,12,128,64])&&eq(flagD(adjFlags),[1,8,64,64]),"coarea determinants");
const D=[26,19,18], f=[A.map(x=>x/2n),B.map(x=>x/2n),E];
must(det(f.map(r=>D.map(i=>r[i])))===1n,"unit minor on the original raw coordinates");
const G=gram([A,B,E]).map(r=>r.map(Number));
must(eq(G,[[12,4,2],[4,12,2],[2,2,1]]),"word equality Gram");
// Independent projections: use actual coordinates rather than Gram ratios.
const diff=(a,b,m,k)=>a.map((x,j)=>m*x-k*b[j]), norm=r=>dot(r,r);
must(norm(A)===12n&&norm(diff(B,A,3n,1n))===96n&&
 norm(diff(E,A.map((x,j)=>x+B[j]),8n,1n))===32n,"original elimination");
const A1=diff(A,E,1n,2n), B1=diff(B,E,1n,2n);
must(norm(A1)===8n&&norm(B1)===8n&&dot(A1,B1)===0n,"pre-adjoined actual elimination");
const nval=(p,d)=>{let v=0;while(d%p===0){d/=p;v++;}return v;};
const flags=[[[],[2],[2,2],[2,2,1]],[[1],[1,2],[1,2,2],[1,2,2]]];
let tests=0;
for(const p of [2,3,7,11])for(let h=1;h<=6;h++)for(let i=0;i<4;i++){
 let lengths=flags.map(L=>L[i].reduce((s,d)=>s+Math.min(h,nval(p,d)),0));
 must(lengths[0]===lengths[1]&&lengths[0]===(p===2?Math.min(i,2):0),"actual primitive-minor cap excess");
 tests++;
}
must(c.determinant==="200704"&&c.namedTests===70&&c.strictTests===140&&
 c.coareaInput.tester.length===14,"terminal replay receipt");
must(eq(c.coareaInput.tester.slice(-2),[["7",302,"1"],["7",303,"1"]]),"stable named 7");
console.log(JSON.stringify({row:103,word:[2,2],primeCapComparisons:tests,terminalNamed:c.namedTests,
 strictClock:c.strictTests,gram:G,baseSquared:["12","32/3","1/2"],preAdjoinedSquared:["8","8","1"],
 ratios:["2/3","3/4","2"],product:"1",metricOnlyValuationAt3:[-1,1,0]}));
