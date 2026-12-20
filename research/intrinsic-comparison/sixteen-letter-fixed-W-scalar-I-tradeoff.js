"use strict";
const fs=require('node:fs'), path=require('node:path'), {createHash}=require('node:crypto');
const dir=process.argv[2]||'.';
function read(f,id){const b=fs.readFileSync(path.join(dir,f));if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==id)throw Error('wrong blob '+f);return b.toString('utf8');}
const E=read('sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js','5bfdcda3130ace3ce3671444882e0fb5add23fe7');
const pub=read('sixteen-letter-compatible-outgoing-comparison.js','6e60551abe5ece6be170b5b3cd3254f2b4a03231');
const Panel=JSON.parse(read('incoming-intersection-replay/scalar-panel.json','ffc114fefcd0686bc587ba11c050fe40a253e6da'));
const Icert=JSON.parse(read('relative-U-degree-two-replay/intersection-certificate.json','a8c7a36d6a5bf65710d546579b18e57bb4f27d6c'));
const U=[1,5,13],W=[4,9,12],I=U.concat(W),K=[1,4,5,8,9,12,13], lab=Array.from({length:15},(_,j)=>j+1);
const check=(x,s)=>{if(!x)throw Error(s);};
const bit=j=>1<<(j-1), O=m=>lab.filter(j=>!(m&bit(j)));
const full=2**15-1, natural=new Set([0,full]);
for(let i=1;i<=15;i++)for(let j=i+1;j<=15;j++)
for(const x of [bit(i)|bit(j),bit(i)|bit(j)|bit(i^j)]){natural.add(x);natural.add(full^x);}
const testTypes=[...natural].filter(m=>[2,...W].every(l=>m&bit(l))&&U.some(l=>!(m&bit(l)))&&!(m&bit(3))).map(O).map(o=>o.join()).sort();
check(String(testTypes)===String(['1,3','3,13','3,13,14','3,5','3,5,6']),'wrong complete outside-I target menu');
const oldU=Panel.picked.filter((_,k)=>![15,28,32,33].includes(k)).map(([,k])=>Panel.occ[k].excluded).concat(Icert.extension.map(()=>[2,8]));
const step4=[[2,9],[2,12],[3,7],[3,10]], d5=[[2,8],[2,11]], t5=[[3,9],[3,12]], proposed=d5.concat(t5);
const stop=pub.indexOf('const fs=require("node:fs")');check(stop>=0,'wrong max9 decoder pin');
const et=Function('E',pub.slice(0,stop)+'\nreturn buildE(E);')(E);
const ec=new Map();for(const a of et.ambient)if(a.d===1)for(const m of [a.P,a.Q]){
 const key=lab.filter(l=>!m[l].length).join();ec.set(key,(ec.get(key)??0)+24);
}
check(ec.size===40,'wrong E inventory');
const stock=proposed.map(m=>{
 const key=m.join(), e=ec.get(key)??0, u=4*oldU.filter(o=>o.join()===key).length, w4=24*step4.filter(o=>o.join()===key).length, added=24;
 check(28541n*BigInt(e+u+w4+added)<1396800n,'exhausted signed mask stock');
 return {mask:m,e,u,w4,added,total:e+u+w4+added};
});
check(String(stock.map(x=>x.total))==='32,24,24,48','stock receipt drift');
const sh=(m,M)=>[3,2].map(h=>+[h,...M].every(l=>!m.includes(l)));
const legal=(S,T)=>S.includes(2)&&!T.includes(2)&&[1,4].every(l=>S.includes(l)===T.includes(l))&&K.every(l=>S.includes(l)||!T.includes(l));
let good=0,bad=0;
for(let j=0;j<12;j++){
 const i=j<6?0:1, D=step4[i], T=step4[2+i], Dp=d5[i], Tp=t5[i];
 check(legal(D,T)&&legal(Dp,T)&&legal(D,Tp),'strict carry failed');
 check(!legal(Dp,Tp),'forbidden I-to-U-only arrow passed');good+=2;bad++;
 check(JSON.stringify([D,T,Dp,Tp].map(m=>[U,W,I].map(x=>sh(m,x))))==='[[[1,0],[0,0],[0,0]],[[0,1],[0,1],[0,1]],[[1,0],[1,0],[1,0]],[[0,1],[0,0],[0,0]]]','wrong literal cut shape');
}
function det(A){let sign=1n;A=A.map(u=>u.slice());
 for(let j=0;j<A.length;j++){
  const i=A.findIndex((u,k)=>k>=j&&u[j]);if(i<0)return 0n;
  if(i!==j){[A[i],A[j]]=[A[j],A[i]];sign=-sign;}
  if(A[j][j]<0n){A[j]=A[j].map(x=>-x);sign=-sign;}
  if(A[j][j]!==1n)throw Error('nonunit cancellation pivot');
  for(let i=j+1;i<A.length;i++){const c=A[i][j];A[i]=A[i].map((x,k)=>x-c*A[j][k]);}
 }return sign;
}
const stages=[];
for(let k=0;k<=12;k++){
 const R=Array.from({length:12+k},(_,i)=>Array.from({length:12+k},(_,j)=>
  BigInt(i<12?(j<12?i===j:j-12===i):(j<12&&j===i-12))));
 const d=det(R);check(d===(-1n)**BigInt(k),'nonunit mixed U block');
 for(let i=0;i<k;i++)for(let j=0;j<12;j++)check(R[i][j]===R[12+i][j],'N-minus-new-W-source failed');
 stages.push({k,U:[152+k,152+k],I:[66+k,78],W:[200+k,180],det:String(d),remainingBlindGain:12-k});
}
console.log(JSON.stringify({testTypes,stock,good,bad,stages},null,2));
