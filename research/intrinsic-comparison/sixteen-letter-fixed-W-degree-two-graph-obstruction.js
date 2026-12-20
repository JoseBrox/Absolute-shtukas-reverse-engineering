"use strict";
const fs=require('node:fs'), path=require('node:path'), {createHash}=require('node:crypto');
const dir=process.argv[2]||".";
function read(f,id){
 const b=fs.readFileSync(path.join(dir,f));
 if(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")!==id)
  throw Error("wrong pinned blob "+f);
 return b.toString("utf8");
}
const w4=read("sixteen-letter-fixed-W-paired-scalar-cancellation.js","fff97cc47a626e6654f7cfc4a4b5b6d0f8441cef");
const A='return {det:-1,';
if(w4.split(A).length!==2)throw Error("wrong main checker anchor");
const extra=String.raw`
 const B6=[1,4,8,9,12,13];
 let sourceChecks=0,sourcePairings=0,nonA5=0;
 ck(scal.every(({omit})=>I.every(l=>!omit.includes(l))),"old scalar input is not on I");
 for(const j of Q.nodes)for(const f of B){
   const w=praw(row(f,oldPre,456),j).map(x=>-x);
   for(const l of B6){sourceChecks++;for(const a of ann[j.a][l]){
     if(dot(a,w))throw Error("actual six-mark blind input failed"); sourcePairings++;
   }}
   if(ann[j.a][5].some(a=>dot(a,w)))nonA5++;
 }
 ck(sourceChecks===1152&&sourcePairings===32832&&nonA5===144,"wrong six-mark census");
 return {sourceChecks,sourcePairings,nonA5,oldScalarSources:scal.length,oldOR3CoefficientsZero:blind.every(w=>w.slice(26).every(x=>!x))};
`;
const at=w4.indexOf(A), end=w4.indexOf('};`;',at);
if(end<at)throw Error("wrong return boundary");
new Function("require","process",w4.slice(0,at)+extra+w4.slice(end+2))(require,process);

const G=read("relative-U-degree-two-replay/graph.js","f7ebb43436c345908e258b1c02462d68da7551f0");
const Native=read("sixteen-letter-degree-two-graph-natural-companions.js","92da98bdf521fb6b17c369ae99a0c8670d9ace28");
const Paid=JSON.parse(read("relative-U-degree-two-replay/arrows.json","0547f4cb5734fb007127a67f42dc47d02073bb4c")).out;
const cut=G.indexOf("\nconst fs=require('fs')");
if(cut<0)throw Error("wrong native graph helper boundary");
const actual=new Function('G2','Paid',G.slice(0,cut)+String.raw`
const F=[1,2,4,8], native=graphReturnNative(G2), orb=[0,1].map(s=>graphReturnSource(F,s,native));
const primal=[1,2,3,13,14,15], dual=[1,2,3,7,11], witness=[[1,0,0,0,0,0],[0,0,0,0,0,1]];
const verify=(s,k)=>{
 const T=orb[s];let z=0;
 const rec=(A,begin)=>{
  if(A.length===k){const [d,res]=unitRankAny(A.flatMap(l=>T.A[l]),6);if(d!==6||res)throw Error('nonzero marked graph cut');z++;return;}
  for(let j=begin;j<=15;j++)rec(A.concat(j),j+1);
 };
 rec([],1);return z;
};
const cuts=[verify(0,7),verify(1,6)], sharp=[primal,dual].map((w,s)=>{
 const rows=w.flatMap(l=>orb[s].A[l]),[d,res]=unitRankAny(rows,6);
 if(d!==5||res||rows.some(l=>dot(l,witness[s])))throw Error('wrong sharp primitive coordinate');
 return {w,s,unitPivots:d,raw:witness[s]};
});
const count=[0,1].map(s=>Paid.filter(x=>x.sign===s).length);
if(Paid.some(x=>x.F.join()===F.join())||String(count)!=='24,24')throw Error('booked original chart');
const hostile=[1,13,4,11], H=graphReturnSource(hostile,0,native);
const U=[1,5,13], W=[4,9,12], I=U.concat(W);
const certificate=(l,S)=>unitRankAny([l,...S].flatMap(k=>H.A[k]),6);
const target=[[0,1,0,0,0,0],[0,0,0,1,0,1]];
const shapes=[U,W,I].map(S=>[3,2].map(l=>{const [r,remainder]=certificate(l,S);
 if(remainder)throw Error('nonunit hostile cut');return 6-r;}));
if(JSON.stringify(shapes)!=='[[0,1],[0,1],[0,0]]'||Paid.some(x=>x.F.join()===hostile.join())
 ||[U,W].some((S,i)=>[2,...S].flatMap(k=>H.A[k]).some(y=>dot(y,target[i])))
 ||[1,8].some(k=>!H.A[k].some(y=>dot(y,target[1]))))
 throw Error('unbalanced hostile frame check');
return {F,cuts,sharp,count,available:count.map(x=>20160-x),hostile:{frame:hostile,shapes}};
`)(Native,Paid);
console.log(JSON.stringify(actual,null,2));
