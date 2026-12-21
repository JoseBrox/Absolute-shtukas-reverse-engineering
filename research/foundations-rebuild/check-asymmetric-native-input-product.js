#!/usr/bin/env node
"use strict";
// node check-asymmetric-native-input-product.js CUT46-checker CHAIN45-checker ROBUST42-checker routing41.js native-intrinsic-comparison-dir
const fs=require("node:fs"),{createHash}=require("node:crypto");
const hash=s=>createHash("sha256").update(s).digest("hex");
const [cut,...args]=process.argv.slice(2);
let src=fs.readFileSync(cut,"utf8");
if(hash(src)!=="003dfc5a691448a9cb62f7bf65e59f77324bc58f3091a7086c8ec5fb7e656706")throw Error("wrong CUT46 pin");
const marker="const cut46={primary:";
if(src.split(marker).length!==2)throw Error("wrong CUT46 hook");
const inj="\n const link127=makeCut(127), C127=link127.a[301];\n check(link127.slot===0&&link127.idx===42&&link127.a[12]===1n&&C127>0n&&C127%49n===36n&&C127%2n===1n,\n       'original e127 link');\n check(dy.a[12]===1n&&!dy.a[301]&&!se.a[12]&&se.a[301]===1n&&weights[12]===1n&&weights[301]===1n,\n       'original e127 projections');\n const ex=[0,1,144,145,302,303], named=deq.filter(([p,y,A,mark])=>A.some((v,i)=>v&&ex.includes(i)))\n    .map(([p,y,A,mark,sign])=>[String(p),A.findIndex(x=>x),String(sign),String(dot0(mark,y))]);\n check(JSON.stringify(named)==='[[\"2\",0,\"-1\",\"-1\"],[\"2\",1,\"-1\",\"-1\"],[\"2\",144,\"-1\",\"-1\"],[\"2\",145,\"-1\",\"-1\"],[\"7\",302,\"1\",\"1\"],[\"7\",303,\"1\",\"1\"]]',\n        'literal named original dual axes');\n check([0,1,144,145].every(i=>weights[i]===2n)&&[302,303].every(i=>weights[i]===7n)&&\n       [372,374].every(i=>weights[i]===1n),'literal scales');\n const remainder=(cut,i)=>cut.supp.filter(([j,x])=>j>=i||weights[j]!==1n).map(([j,x])=>[j,String(x)]);\n const earlyE=remainder(dy,372), lateE=remainder(dy,373), activeH=remainder(se,302);\n check(JSON.stringify(earlyE)==='[[0,\"-1\"],[372,\"1\"],[374,\"-2\"]]'&&\n       JSON.stringify(lateE)==='[[0,\"-1\"],[374,\"-2\"]]','literal asymmetric E transition');\n check(activeH.map(r=>r[0]).join()==='302,303'&&se.gs[302]===7n&&se.a[302]%7n===0n&&\n       (se.a[303]/7n%343n+343n)%343n===145n,'literal H return tail W');\n const asym={earlyE,lateE,activeH,named,C:String(C127)};\n";

const esc=s=>JSON.stringify(s).slice(1,-1);
src=src.replace(marker,esc(esc(inj))+"const cut46={asym,primary:");
const logs=[];
new Function("require","process","console",src.slice(src.indexOf("\n")+1))
 (require,{argv:[null,null,...args]},{log:s=>logs.push(s)});
if(logs.length!==1)throw Error("wrong native receipt");
const a=JSON.parse(logs[0]).cut46.asym;
if(a.C.length!==1039||hash(a.C)!=="1dd2ce483a0e6245b0afbcafba612265a3b42d319768d141c85186449e118224")
 throw Error("wrong frozen e127 C pin");

function klen(A,p,h){
 const q=p**BigInt(h), n=A[0].length, F=x=>(x%q+q)%q, D=A.map(r=>r.map(F));
 function o(x){if(!x)return h;let s=0;while(x%p===0n){x/=p;s++;}return s;}
 function inv(x,q){let a=1n,b=0n,y=q;while(y){const m=x/y;[x,y]=[y,x%y];[a,b]=[b,a-m*b];}if(x!==1n)throw Error('not a unit');return a;}
 let k=0, out=0;
 for(;k<Math.min(n,D.length);k++){
  let b=h,i0=-1,j0=-1;
  for(let i=k;i<D.length;i++)for(let j=k;j<n;j++){const v=o(D[i][j]);if(v<b){b=v;i0=i;j0=j;}}
  if(i0<0)break;
  [D[k],D[i0]]=[D[i0],D[k]];D.forEach(r=>[r[k],r[j0]]=[r[j0],r[k]]);
  const s=p**BigInt(b), w=inv(D[k][k]/s,q/s);
  for(let i=k+1;i<D.length;i++){
   const t=D[i][k]/s*w;
   for(let j=k;j<n;j++)D[i][j]=F(D[i][j]-t*D[k][j]);
   if(D[i][k])throw Error('mod pivot');
  }
  out+=b;
 }
 return out+(n-k)*h;
}
function il(A,rs,p,h){return klen(A,p,h)-klen(A.concat(rs),p,h);}
const constraints=(A,B)=>A.flatMap(u=>e(B[0].length,0).map((_,j)=>u.flatMap(x=>e(B[0].length,j).map(y=>x*y))))
 .concat(B.flatMap(v=>e(A[0].length,0).map((_,i)=>e(A[0].length,i).flatMap(x=>v.map(y=>x*y)))));

const coeff=a.activeH.map(r=>BigInt(r[1]));
let checks=0;
const e=(n,i)=>Array.from({length:n},(_,j)=>BigInt(i===j));
const read=(A,p)=>p.map(i=>e(A[0].length,i));
const ck=(b,s)=>{checks++;if(!b)throw Error(s);};
const summary=[];
for(let h=1;h<=12;h++)for(let k=1;k<=h;k++){
 const soft=2n**BigInt(h-k), B=[[2n*soft,0n],[0n,2n]];
 const old=[[2n,0n,0n,0n],[0n,2n,0n,0n],[-1n,0n,1n,-2n]];
 const late=old.concat([[0n,0n,1n,0n]]);
 const A0=constraints(old,B), A1=constraints(late,B);
 ck(il(old,read(old,[0,1]),2n,h)===2,"early marginals");
 ck(il(late,read(late,[0,1]),2n,h)===(h===1?1:2),"late marginals");
 ck(il(B,read(B,[0,1]),2n,h)===h-k+2,"H marginals");
 ck(il(A0,read(A0,[0,1,2,3]),2n,h)===4,"early joint");
 const extra=+(k<h);
 ck(il(A1,read(A1,[0,1,2,3]),2n,h)===2+extra,"late joint");
 ck(il(A1,read(A1,[0,1]),2n,h)===extra,"late first row");
 ck(il(A1,read(A1,[2,3]),2n,h)===2,"late second row");
 ck(il(A1,read(A1,[6,7]),2n,h)===2+extra,"hidden tail pair");
 ck(il(A1,read(A1,[0]).map(v=>v.map(x=>soft*x)),2n,h)===0,"rescale top");
 if(h<=3)summary.push([h,k,il(A1,read(A1,[0,1,2,3]),2n,h)]);
}
for(let h=1;h<=12;h++){
 const B=[coeff], E=[[7n,0n],[0n,7n]], T=constraints(E,B), W=coeff.map(x=>x/7n);
 ck(il(E,read(E,[0,1]),7n,h)===2,"signed E");
 ck(il(B,read(B,[0,1]),7n,h)===1+h,"signed H full");
 ck(il(B,[W],7n,h)===1,"signed H surviving W");
 ck(klen(T,7n,h)===4,"signed pp all top");
 const ordinary=h===1?T:T.concat([[...W,0n,0n],[0n,0n,...W]]);
 ck(klen(ordinary,7n,h)===(h===1?4:2),"signed ordinary cap");
}
if(checks!==762)throw Error("unrun checks");
console.log(JSON.stringify({retainedE127:true,exactNamedDetectors:a.named,finiteChecks:checks,lateMixedLogLengths:summary}));
