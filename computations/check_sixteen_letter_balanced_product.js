"use strict";

// Standalone independent reconstruction of the eight integral blocks and their exact weights.

const assert=(ok,what)=>{if(!ok)throw Error(what)};
const range=n=>Array.from({length:n},(_,i)=>i);
const pairs=A=>A.flatMap((a,i)=>A.slice(i+1).map(b=>[a,b]));
const labels=range(16).slice(1), bit=x=>1<<(x-1), mask=A=>A.reduce((s,x)=>s|bit(x),0);
const pop=x=>{let k=0;while(x){x&=x-1;k++;}return k;};
const ev=(x,y)=>pop(x&y)&1;
const T=pairs(labels).filter(([a,b])=>(a^b)>b).map(([a,b])=>[a,b,a^b]);
const Spec=T.flatMap(A=>pairs(labels.filter(x=>!A.includes(x))).filter(([x,y])=>!A.includes(x^y)).map(B=>[A,B]));
const Opp=pairs(T).filter(([A,B])=>!(mask(A)&mask(B)));
assert(T.length===35&&Spec.length===1680&&Opp.length===280,"physical lists");
function independent(ls){let S=new Set([0]);for(const l of ls){if(S.has(l))return false;for(const x of [...S])S.add(x^l);}return true;}
function scalarRows(s,planes,A,B){
 let R=[[s,0]];
 for(const P of planes){
   const X=P.filter(x=>x>0);let q=0;
   const opts=X.length===3?(q=mask(X)===mask(A)?1:mask(X)===mask(B)&&B.length===3?2:0,
   assert(q,"lost physical triangle"),[[0,q],[0,q]]):X.length===2?[[bit(X[0]),0],[bit(X[1]),0]]:X.length===1?[[0,0],[bit(X[0]),0]]:[[0,0],[0,0]];
   R=R.flatMap(([t,p])=>opts.map(([u,r])=>[t|u,p|r]));
 }
 return R;
}
function combBlocks(A,B){
 const l=A.concat(B), inside=l.filter(x=>x<8), groups=[];
 const mixed=[A,B].filter(Q=>Q.length===3&&Q.filter(x=>x<8).length===1);
 const used=new Set;
 for(const Q of mixed){const I=Q.find(x=>x<8),O=Q.filter(x=>x>=8);groups.push(O[0]&7);O.forEach(x=>used.add(x));}
 for(const x of l.filter(x=>x>=8&&!used.has(x)))groups.push(x&7);
 const diff=groups.length?groups.slice(1).map(x=>x^groups[0]):[];
 const base=[]; for(const x of inside)if(independent([...base,x]))base.push(x);
 for(const x of diff){assert(independent([...base,x]),"outside differences");base.push(x);}
 const cleared=[];
 for(const x of [...mixed.map(Q=>Q.find(x=>x<8)),...diff]){
  assert(base.includes(x),"designated mixed pivot");
  const y=range(8).slice(1).find(y=>base.every(v=>ev(v,y)===+(v===x)));
  assert(y,"unit dual pivot");cleared.push(y);
 }
 const blocks=[];
 for(const Q of mixed)blocks.push({type:2,mask:0,line:Q});
 for(const x of l.filter(x=>x>=8&&!used.has(x)))blocks.push({type:1,mask:bit(x),line:[]});
 if(!groups.length)blocks.push({type:1,mask:0,line:[]});
 for(const y of range(8).slice(1))if(!cleared.includes(y))blocks.push({type:1,mask:mask(inside.filter(l=>ev(l,y))),line:[]});
 assert(blocks.reduce((s,B)=>s+B.type,0)===8,"comb rank");
 return blocks;
}
function plain(A,B,blocks){return blocks.flatMap(Z=>Z.type===1?[[Z.mask,0]]:scalarRows(0,[Z.line],A,B));}
function degreeVectors(blocks,k){
 const ans=[];function go(i,rem,S){if(i===blocks.length){if(!rem)ans.push(S);return;}for(let j=0;j<=Math.min(rem,blocks[i].type);j++)go(i+1,rem-j,[...S,j]);}
 go(0,k,[]);return ans;
}
function quota(A,B,blocks){
 const l=A.concat(B);
 return degreeVectors(blocks,3).flatMap(D=>{
  let s=0;const P=blocks.flatMap((Z,i)=>Z.type===2&&D[i]===1?[[]]:[]);
  for(const x of l){
    let n=0,j=-1,q=-1;
    for(let i=0;i<blocks.length;i++){
      const Z=blocks[i],d=D[i];
      if(Z.type===1){if(Z.mask&bit(x))n+=d;}
      else {if(d===1){q++;if(Z.line.includes(x))j=q;}else if(d===2&&Z.line.includes(x))n++;}
    }
    const r=x<8?2:1;
    if(n>=r)s|=bit(x);else if(n===r-1&&j>=0)P[j].push(x);
  }
  return scalarRows(s,P,A,B);
 });
}
function boolean(A,B,blocks){
 const l=A.concat(B);
 return blocks.flatMap(X=>blocks.flatMap(Y=>{
  if(X.type===2&&Y.type===2&&mask(X.line)===mask(Y.line)){
    const M=mask(X.line);
    return [[M,0],...X.line.map(x=>[M^bit(x),0])];
  }
  let s=0;const P=[[],[]];
  for(const x of l){
   const h=(Z,i)=>Z.line.includes(x)?2+i:(Z.mask&bit(x))?1:0;
   const u=h(X,0),v=h(Y,1); let op;
   op=(u===1||v===1)?1:u||v;
   if(op===1)s|=bit(x);else if(op>1)P[op-2].push(x);
  }
  return scalarRows(s,P.filter((P,i)=>(i===0?X:Y).type===2),A,B);
 }));
}
const V=[0,1,2,4,8], edge=pairs(V).map(([x,y])=>x^y), act=mask(edge);
function graphic(A,B,k,dec){
 const D=[];
 for(const Q of [A,B])if(Q.length===3&&Q.every(x=>act&bit(x)))D.push({type:2,line:Q,mask:0});
 for(const x of A.concat(B))if((act&bit(x))&&!D.some(Z=>Z.line.includes(x)))D.push({type:1,line:[],mask:bit(x)});
 while(D.reduce((s,Z)=>s+Z.type,0)<4)D.push({type:1,line:[],mask:0});
 assert(D.reduce((s,Z)=>s+Z.type,0)===4,"forest rank");
 return degreeVectors(D,k).flatMap(K=>{
   let s=dec&~act;const P=[];for(let i=0;i<D.length;i++){
    const Z=D[i],d=K[i];if(d===1&&Z.type===1)s|=Z.mask;else if(d===1)P.push(Z.line);else if(d===2)s|=mask(Z.line);
   }
   return scalarRows(s,P,A,B);
 });
}
const raw=[
 {name:"comb",dim:8,p:94315n,q:1520802n,fn:(A,B,Z)=>plain(A,B,Z)},
 {name:"K5 degree 2 / mask 28672",dim:6,p:96460n,q:253467n,fn:(A,B)=>graphic(A,B,2,28672)},
 {name:"coordinate mask 32760",dim:1,p:1505n,q:506934n,fn:()=>[[32760,0]]},
 {name:"coordinate all same",dim:1,p:108517n,q:4055472n,fn:()=>[[0,0]]},
 {name:"comb tensor square, OR on all cuts",dim:64,p:78080n,q:760401n,fn:(A,B,Z)=>boolean(A,B,Z)},
 {name:"comb exterior degree 3 quotas (2,1)",dim:56,p:230125n,q:3041604n,fn:(A,B,Z)=>quota(A,B,Z)},
 {name:"K5 degree 1 / mask 16384",dim:4,p:998935n,q:3041604n,fn:(A,B)=>graphic(A,B,1,16384)},
 {name:"coordinate mask 32764",dim:1,p:84875n,q:4055472n,fn:()=>[[32764,0]]}
];
const G=(a,b)=>b?G(b,a%b):a;
const L=(a,b)=>a/G(a,b)*b;
const D0=raw.reduce((s,Z)=>L(s,Z.q),1n), W=raw.map(Z=>Z.p*(D0/Z.q));assert(W.reduce((a,b)=>a+b,0n)===D0,"weights sum");
const queries=Spec.concat(Opp);
const hist=raw.map(Z=>{
 const one=range(15).map(()=>0),two=range(25).map(()=>0);
 for(let i=0;i<queries.length;i++){
  const [A,B]=queries[i],a=mask(A),b=mask(B),R=Z.fn(A,B,combBlocks(A,B));
  assert(R.length===Z.dim,"rank "+Z.name+" "+i);
  for(const [s,p] of R)for(const d of [0,1]){
    const x=(p&1)?4:pop(a&s),y=(p&2)?4:pop(b&s);
    const X=d&&x<4?3-x:x,Y=d&&y<4?(B.length-y):y;
    if(i<Spec.length){assert(Y<=2,"spectator plane");one[3*X+Y]++;}
    else{two[5*X+Y]++;two[5*Y+X]++;}
  }
 }
 return{one,two};
});
const rows=[15,25], bins=[Spec.length,Opp.length*2];
const targetT=[2,3,3,2,2];
for(let type=0;type<2;type++){
 const LDim=raw.reduce((s,Z)=>L(s,BigInt(Z.dim)),1n), den=D0*LDim*BigInt(2*bins[type]);
 for(let i=0;i<rows[type];i++){
  const x=raw.reduce((s,Z,j)=>s+W[j]*(LDim/BigInt(Z.dim))*BigInt(hist[j][type===0?"one":"two"][i]),0n);
  const a=type===0?targetT[Math.floor(i/3)]*[1,2,1][i%3]:targetT[Math.floor(i/5)]*targetT[i%5];
  const d=type===0?48:144;
  assert(x*BigInt(d)===den*BigInt(a),"exact target row "+type+":"+i+" got "+(Number(x)/Number(den))+" target "+a/d);
 }
}
console.log({dimensions:raw.map(Z=>Z.dim),weightDenominator:String(D0),weights:W.map(String),triangles:35,spectatorLists:1680,complementaryPairs:280,verifiedRows:40});

