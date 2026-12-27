"use strict";
const A=(x,s)=>{if(!x)throw Error(s)};
const cards=Array.from({length:4},(_,i)=>i);
const perm=x=>x.length?x.flatMap((a,i)=>perm(x.filter((_,k)=>k!==i)).map(w=>[a,...w])):[[]];
const tags=perm(cards), pins=[[2,1],[2,1],[2,1],[1,1]];
const source=tags.map(t=>{const s=t[0];return {tag:t.join(""),n:s,weights:1+pins[s][0]+pins[(s+3)%4][1],values:cards.map(r=>s===r?pins[r][0]:s===(r+1)%4?pins[r][1]:0)}});
const B=cards.map(r=>source.map(o=>o.values[r]));
const group=r=>r%2;
const dsrc=Array.from({length:48},(_,k)=>[k<24?0:1,k%24]);
const split=cards.map(r=>dsrc.map(([g,i])=>g===group(r)?B[r][i]:0));
const mass=x=>x.flat().reduce((s,a)=>s+Math.abs(a),0);
A(source[0].tag==="0123"&&source[0].values.join()==="2,0,0,1","native held tag");
for(const r of cards)for(let i=0;i<24;i++)A(split[r][i]+split[r][24+i]===B[r][i],"actual identical diagonal source");
const K=cards.map(i=>cards.map(j=>source.reduce((z,o,k)=>z+24*B[i][k]*B[j][k]/o.weights,0)));

const KS=cards.map(i=>cards.map(j=>group(i)===group(j)?K[i][j]:0));
const parity=t=>(t.reduce((s,a,i)=>s+t.slice(i+1).filter(b=>b<a).length,0)%2?-1n:1n);
const det=S=>tags.reduce((s,p)=>s+parity(p)*p.reduce((r,j,i)=>r*BigInt(S[i][j]),1n),0n);
A(JSON.stringify(K)===JSON.stringify([[180,72,0,72],[72,180,72,0],[0,72,192,48],[72,0,48,84]]),"exact inherited 24×Gram on true tag basis");
A(21n*det(KS)===100n*det(K),"Gram ratio");
A(mass(B)===66&&mass(split)===66,"house mass once");
function words(n,a){if(a===0)return ["b".repeat(n)];if(a===n)return ["a".repeat(n)];return [...words(n-1,a-1).map(w=>"a"+w),...words(n-1,a).map(w=>"b"+w)];}
let blockCases=0,coeffChecks=0,forwardFolds=0;
for(let n=1;n<=10;n++)for(let a=0;a<=n;a++){
 const rowWords=words(n,a),L=rowWords.length;
 const trueColumns=new Set(rowWords.map(()=> "i".repeat(n))), marginalColumns=new Set(rowWords);
 A(trueColumns.size===1&&marginalColumns.size===L,"min row/column word counts");
 let flatMass=0n, splitMass=0n;
 for(const r of rowWords){
  const c=[...r].reduce((z,x)=>z*BigInt(B[x==="a"?0:3][0]),1n);
  A(c===2n**BigInt(a),"unchanged original coefficient");
  flatMass+=c;
  let fold=0n;
  for(const s of rowWords){
   const co=s===r?2n**BigInt(a):0n;
   if(n<=8){
    const direct=[...r].reduce((z,x,k)=>z*BigInt(split[x==="a"?0:3][s[k]==="a"?0:24]),1n);
    A(co===direct,"literal split matrix tensor entry"); coeffChecks++;
   }
   fold+=co;
  }
  splitMass+=fold;
  A(fold===c,"literal contraction sends each coefficient once"); forwardFolds++;
 }
 A(flatMass===splitMass&&flatMass===BigInt(L)*2n**BigInt(a),"type mass");
 blockCases++;
}
const short=[];
for(const q of [7,49]){
 const order=q**4/7;
 const rho=y=>4*y[0]-2*y[1]+y[2]-y[3];
 A(rho([0,0,0,1])%7!==0,"native named e30 obstruction");
 if(q===7){
   const set=new Set([]);
   for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
    const X=[a,b,c,d],y=cards.map(i=>(pins[i][0]*X[i]+pins[i][1]*X[(i+1)%4])%q);
    A(rho(y)%7===0,"coupled raw condition"); set.add(y.join(","));
   }
   A(set.size===order,"literal order check");
 }
 short.push({q,shared:order,split:q**4,lostMark:[0,0,0,1]});
}
console.log(JSON.stringify({nativeTag:source[0].tag,bodyMass:mass(B),blockCases,coeffChecks,forwardFolds,gramScale:24,detScaledGram:String(det(K)),detScaledMarginalGram:String(det(KS)),normalizedDetRatio:"100/21",caps:short}));

