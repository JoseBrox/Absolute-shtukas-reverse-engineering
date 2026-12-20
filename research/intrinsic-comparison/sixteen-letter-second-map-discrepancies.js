// Node 18+. Use the three source scripts listed in the companion note.
"use strict";
const fs=require("fs"), OK=(b,m)=>{if(!b)throw Error(m)};
const [pE,pD,pC]=process.argv.slice(2), load=p=>fs.readFileSync(p,"utf8");
const ep=load(pE).split("const R=degreeOneNaturalCompanionQuartets(),atlas=")[0].replace("return {frames:base.frames,masks:scalarDonors.map","return {W,frames:base.frames,masks:scalarDonors.map");
const E=new Function(ep+"\nconst g=degreeOneNaturalCompanionQuartets(); return graphQuartetOrbitClasses(1,g).allBad.map(a=>complementaryCoordinatePacket(g,a));")()
 .map(B=>({frames:B.frames,marks:B.W.map(T=>[T.P,T.Q])}));
function getG(src,filter){
 let s=src.split("const graph=degreeOneNaturalCompanionQuartets(), D=")[0]
   .replace("covered.push(out);count+=D.n;","covered.push({rep:D.rep,count:D.n,marks:F.map(t=>[t.P,t.Q]),frames:F.map(t=>t.A)});count+=D.n;");
 s+="\nconst g=degreeOneNaturalCompanionQuartets(); return g1Head14DirectVerify(g,g1Head14PhysicalOrbits(g),data"+filter+").covered;";
 return new Function(s)();
}
const D=getG(load(pD),".filter(x=>x.rep.join(',')==='3,5,9,2')")[0], C=getG(load(pC),"");
const rank=(A,p)=>{const a=[];for(let x of A){x=x.map(s=>(s%p+p)%p);
 for(const [w,i] of a){const s=x[i];if(s)for(let k=i;k<x.length;k++)x[k]=(x[k]-s*w[k]+p*p)%p;}
 const i=x.findIndex(Boolean);if(i<0)continue;let c=1;while(c*x[i]%p!==1)c++;
 for(let k=i;k<x.length;k++)x[k]=c*x[k]%p;a.push([x,i]);}return a.length;};
const dims=(B,p)=>[0,1].map(s=>[[4,9,12],[4]].map(word=>[3,2].map(l=>B.marks.reduce((z,M)=>{
   const Q=M[1-s],n=(M[0][1][0]??M[1][1][0]).length;
   return z+n-rank([l,...word].flatMap(a=>Q[a]),p);
 },0))));  // opposite signed rows provide the exact annihilators.
const perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,k)=>i!==k)).map(w=>[x,...w])):[[]];
const G=perms([1,2,4,8]), loc=(a,l)=>a.reduce((x,v,i)=>x^((l>>i&1)?v:0),0);
const can=f=>G.map(p=>f.map(a=>loc(p,a))).sort((a,b)=>{for(let i=0;i<4;i++)if(a[i]!==b[i])return a[i]-b[i];return 0;})[0].join(',');
const fs5=[[5,3,10,13],[10,3,5,13],[5,13,10,3]];
const N=new Function(ep+"\nconst g=degreeOneNaturalCompanionQuartets(); return "+JSON.stringify(fs5)+".map(g.native);")();
const unit=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))),I=unit(8),
 dot=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;},kron=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const frames={2:[1,8,2,4],3:[8,12,1,2],6:[1,8,12,2],7:[8,10,12,1]};
function om(n,l,s){const x=loc(frames[n],l),P=x>=8?[I[0].map((r,y)=>y===0?1:-dot(x&7,y))]:I.filter((_,y)=>dot(x,y)),
 Q=x>=8?I.slice(1).map((w,y)=>[dot(x&7,y+1),...w.slice(1)]):I.filter((_,y)=>!dot(x,y));
 return s?Q.flatMap(a=>Q.map(b=>kron(a,b))):P.flatMap(a=>I.flatMap(b=>[kron(a,b),kron(b,a)]));}
function all(f){return Object.fromEntries(Array.from({length:15},(_,j)=>[j+1,f(j+1)]));}
const B5={marks:[...[7,6,3,2].map(n=>[all(l=>om(n,l,0)),all(l=>om(n,l,1))]),...[0,1,2,2,2].flatMap(k=>[[N[k].P,N[k].Q],[N[k].Q,N[k].P]])]};
let held={};for(const e of E)for(const f of e.frames){const k=can(f);held[k]=(held[k]??0)+1;}
const baseDonors=new Set(D.frames.map(can));
OK(E.length===24&&D.count===12&&baseDonors.size===12,"exact physical packet inventory");
OK([...baseDonors].every(x=>!held[x])&&C.every(c=>c.frames.every(f=>!baseDonors.has(can(f)))),"D does not share E or the four new classes");
OK(fs5.map(can).map(x=>held[x]??0).join(',')==="24,0,0"&&fs5.every(f=>!baseDonors.has(can(f))),"full reservation of first 296 graph class");
const output=[];
for(const p of [2,3,5,7]){
 const exception=[...new Set(E.map(x=>JSON.stringify(dims(x,p))))], clean=C.map(c=>[c.rep,dims(c,p)]), Dd=dims(D,p), or=dims(B5,p);
 OK(exception.join()==="[[[9,4],[11,4]],[[10,13],[15,20]]]","E carried W and q4 sector");
 OK(JSON.stringify(Dd)==="[[[0,0],[8,4]],[[16,18],[32,40]]]","D carried W and q4 sector");
 OK(JSON.stringify(or.map(x=>x[0]))==="[[6,7],[4,22]]","296 actual three-carried word");
 OK(JSON.stringify(clean)==="[[[1,2,12,4],[[[0,0],[6,4]],[[24,19],[46,48]]]],[[1,2,12,5],[[[0,0],[6,4]],[[20,15],[46,48]]]],[[1,2,12,6],[[[0,0],[6,4]],[[24,23],[46,48]]]],[[1,2,12,7],[[[0,0],[6,4]],[[20,15],[46,48]]]]]","four disjoint clean classes");
 output.push({p,exception:JSON.parse(exception[0]),Dd,clean,or});
}
console.log(JSON.stringify({exhausted296Class:can(fs5[0]),output}));
