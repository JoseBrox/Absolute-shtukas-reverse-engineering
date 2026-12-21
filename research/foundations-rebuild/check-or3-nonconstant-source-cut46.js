#!/usr/bin/env node
"use strict";
// node check-or3-nonconstant-source-cut46.js check-or3-source-column-chain45.js rebuild-or3-repair-robustness42.js rebuild-or3-routing41.js native-intrinsic-comparison-dir
const fs=require("node:fs"),{createHash}=require("node:crypto");
const base=fs.readFileSync(process.argv[2]);
if(createHash("sha256").update(base).digest("hex")!=="16e98a7fb71fc767f8671518f37f790e3073266e1f40648d1fc12a4526b8f9dc")throw Error("wrong native CHAIN45 replay");
let src=String(base);
const marker=" return {rows:n,rawRank:48,initialRawColumns:288,additionalStableImage:16,terminalPrimitiveComplement:165,";
if(src.split(marker).length!==2)throw Error("wrong native CHAIN45 hook");
src=src.replace(marker,"\\n const makeCut=(coord)=>{\\n  const cube=ev(n,coord), local=z(181), idx=(coord-85)%64, slot=Math.floor((coord-85)/64);\\n  for(let i=0;i<16;i++)local[75+16*slot+i]=D[i][idx];\\n  const native=bmm([local],S.V)[0], jrow=stableRaw(local,true), mapp=icoords(rawBasis,64);\\n  const a=q(6).flatMap(j=>mapp(q(64).map(i=>cube[85+64*j+i]-jrow[85+64*j+i]))).concat(native);\\n  check(eq(bmm([a],frame)[0],cube),\\\"physical selected row does not reconstruct exactly\\\");\\n  const supp=a.flatMap((x,i)=>x?[[i,x]]:[]), t=supp.at(-1)[0], gs=z(n);\\n  const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};\\n  for(let i=t;i>=0;i--)gs[i]=gcd(a[i],gs[i+1]||0n);\\n  check(gs[0]===1n,\\\"nonprimitive identity row\\\");\\n  const v=(p,d)=>{let r=0; if(!d)throw Error(\\\"zero valuation input\\\");while(d%p===0n){r++;d/=p;}return r;};\\n  const vary=p=>q(n).flatMap(i=>{\\n   let d=v(p,weights[i]), gap=i<t?v(p,gs[i+1]/gs[i]):i===t?-d:0;\\n   return gap?[[i,2*d,2*d+gap]]:[];\\n  });\\n  return {a,coord,slot,idx,supp,t,gs,vary};\\n };\\n const dy=makeCut(132), se=makeCut(319), show=L=>JSON.stringify(L,(_,x)=>typeof x===\\\"bigint\\\"?String(x):x);\\n check(show(dy.supp)==='[[0,\\\"-1\\\"],[2,\\\"1\\\"],[12,\\\"1\\\"],[14,\\\"-1\\\"],[37,\\\"1\\\"],[363,\\\"1\\\"],[372,\\\"1\\\"],[374,\\\"-2\\\"]]','incorrect primary exact row coordinate formula');\\n check(dy.gs[373]===2n&&dy.gs[372]===1n&&weights[374]===1n&&show(dy.vary(2n))==='[[372,0,1]]'&&!dy.vary(7n).length,'incorrect primary half length');\\n check(show(se.supp.map(([i])=>i))==='[156,162,301,302,303]'&&se.a[301]===1n&&se.gs[302]===7n&&((se.a[303]%49n+49n)%49n)===35n&&show(se.vary(7n))==='[[301,0,1],[303,2,1]]','incorrect p7 redistribution control');\\n const trace=(r,p,expect)=>{\\n  const actual=deq.filter(([f])=>f===p).map(([_p,y,con])=>{\\n   const change=dot0(ev(n,r.coord),y);\\n   const i=con.findIndex(s=>s!==0n);\\n   check(change*weights[i]===r.a[i]*con[i],\\\"invalid named witness slot\\\");\\n   return change;\\n  });\\n  check(eq(actual.map(x=>(x%p+p)%p),expect),\\\"wrong literal mark evaluation\\\");\\n  const N=Number(p)**actual.length,pow=Number(p);\\n  const count=[];\\n  for(let h=1;h<=6;h++){\\n   const M=p**BigInt(h), u=M/p;\\n   for(const [f,y,A,mark,sign] of deq)if(f===p)check(A.every(x=>x*u%M===0n)&&dot0(mark,y)*u===sign*u,\\\"old marked equation does not survive original matrix\\\");\\n   let upper=0;\\n   for(let code=0;code<N;code++){\\n    let j=code,t=0n;for(let i=0;i<actual.length;i++){t+=BigInt(j%pow)*actual[i];j=Math.floor(j/pow);}\\n    if(t*u%M===0n)upper++;\\n   }\\n   count.push([h,N,upper]);\\n  }\\n  return count;\\n };\\n const cut46={primary:{word:[dy.slot,dy.idx],support:dy.supp.map(([i,x])=>[i,String(x)]),change2Twice:dy.vary(2n),change7Twice:dy.vary(7n),dyadicTrace:trace(dy,2n,[1n,...Array(11).fill(0n)]),sevenTrace:trace(dy,7n,[0n,0n])},\\n hostileSeven:{word:[se.slot,se.idx],gcdTail:String(se.gs[302]),lastResidue49:String((se.a[303]%49n+49n)%49n),change7Twice:se.vary(7n),sevenTrace:trace(se,7n,[0n,0n])}};\\n"+marker.replace("{rows:n","{cut46,rows:n"));
const log=[];
new Function("require","process","console",src.slice(src.indexOf("\n")+1))(require,{argv:[null,null,...process.argv.slice(3)]},{log:x=>log.push(x)});
if(log.length!==1)throw Error("wrong native CHAIN45 receipt stream");
const receipt=JSON.parse(log[0]);

function finiteRankOneControl(){
 const g=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
 const v=(p,d)=>{let r=0; d=Math.abs(d);if(!d)return Infinity; while(d%p===0){r++;d/=p;}return r;};
 function index(A,B,p){let x=A;while(B>0){if(x%p)throw Error("nonintegral length");x/=p;B--; }return x;};
 let tests=0,truncated=0;
 for(const p of [2,3,7])for(let h=1;h<=(p===7?2:3);h++){
  const Q=p**h;
  for(const d of [1,p,p*p])for(const m of [1,p,p*p])for(const b of [0,1,-1,2,-3,7]){
   if(g(b,m)!==1)continue;
   const C=new Set();
   const md=x=>(x%Q+Q)%Q;
   for(let x=0;x<Q;x++)for(let y=0;y<Q;y++)C.add(md(d*x+b*y)*Q+md(m*y));
   const a=Math.min(v(p,d),v(p,m),v(p,b)), e=v(p,d)+v(p,m);
   const len=Math.min(h,a)+Math.min(h,e-a);
   if(index(Q*Q,len,p)!==C.size)throw Error("hostile clipped triangular index");
   if(h>=e&&len!==e)throw Error("full triangular additivity");
   if(h<e&&len!==e)truncated++;
   const bottom=new Set();for(let x=0;x<Q;x++)bottom.add(md(d*x));
   if(index(Q,Math.min(h,v(p,d)),p)!==bottom.size)throw Error("hostile bottom control");
   tests++;
  }
 } 
 return {tests,truncated};
}

console.log(JSON.stringify({cut46:receipt.chain.cut46,existingSourceChecks:receipt.underlying,hostileFinite:finiteRankOneControl()},null,2));
