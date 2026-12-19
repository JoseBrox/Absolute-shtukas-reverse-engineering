"use strict";

const assert=(x,m)=>{if(!x)throw Error(m)};
const combos=(xs,k)=>k===0?[[]]:xs.flatMap((x,i)=>combos(xs.slice(i+1),k-1).map(z=>[x,...z]));
const labels=[1,2,3,4,8,12,5];
const ea=(n,i)=>Array.from({length:n},(_,j)=>+(j===i));
const plus=(x,y)=>x.map((v,i)=>v+y[i]);
const tensor=(x,y)=>x.flatMap(v=>y.map(w=>v*w));
const a=Array.from({length:4},(_,i)=>ea(4,i)),b=Array.from({length:3},(_,i)=>ea(3,i));
const A=[[plus(a[0],a[1]),a[2],a[3]],[a[0],a[3]],[a[1],a[2]]];
const B=[[plus(b[0],b[1])],[b[0]],[b[1]]];
const W=a.flatMap(v=>b.map(w=>tensor(v,w)));
const box=[...A.map(L=>L.flatMap(v=>b.map(w=>tensor(v,w)))),
...B.map(L=>a.flatMap(v=>L.map(w=>tensor(v,w)))),
[plus(tensor(a[0],B[0][0]),tensor(a[3],b[2])),plus(tensor(a[1],B[0][0]),tensor(a[2],b[2]))]];
function tools(p){
 const mod=x=>(x%p+p)%p;
 const inv=x=>{for(let i=1;i<p;i++)if(mod(i*x)===1)return i;throw Error("inverse");};
 function red(x,n){
  const A=x.map(v=>v.map(mod)), piv=[];for(let j=0;j<n;j++){
    const r=piv.length,s=A.findIndex((v,i)=>i>=r&&v[j]);if(s<0)continue;
    [A[r],A[s]]=[A[s],A[r]];const q=inv(A[r][j]);A[r]=A[r].map(v=>mod(q*v));
    for(let i=0;i<A.length;i++) if(i!==r&&A[i][j]){const k=A[i][j];A[i]=A[i].map((v,t)=>mod(v-k*A[r][t]));}
    piv.push(j);
  }return {A:A.slice(0,piv.length),piv};
 }
 function orth(x,n){
  const {A,piv}=red(x,n);return Array.from({length:n},(_,i)=>i).filter(i=>!piv.includes(i)).map(i=>{
   const z=ea(n,i);piv.forEach((c,j)=>z[c]=mod(-A[j][i]));return z;
  });
 }
 const span=(x,n=12)=>red(x,n).A;
 const meet=(x,y)=>orth([...orth(x,12),...orth(y,12)],12);
 return {span,meet};
}
const bit=x=>Array.from({length:4},(_,i)=>(x>>i)&1);
const independent=I=>tools(2).span(I.map(i=>bit(labels[i])),4).length===I.length;
function splits(F,span,meet){
 const get=S=>F.reduce((R,T,j)=>S&(1<<j)?meet(R,T):R,W);
 const R=Array.from({length:1<<F.length},(_,s)=>get(s)), blocks=[];
 for(let s=R.length-1;s>=0;s--){
   const big=span(R.flatMap((T,t)=>t!==s&&(t&s)===s?T:[]));
   const newRows=[];let v=big;for(const x of R[s]){const v1=span([...v,x]);if(v1.length>v.length){newRows.push(x);v=v1;}}
   blocks.push(...newRows);
 }
 return blocks.length===12&&span(blocks).length===12;
}
const tests=[3,4].map(k=>combos(labels.map((_,i)=>i),k).filter(independent));
assert(tests[0].length===32&&tests[1].length===21,"physical lists");
for(const p of [2,3,5]){
 const {span,meet}=tools(p);
 for(const I of tests.flat())assert(splits(I.map(i=>box[i]),span,meet),"split");
 const x=box[0],y=box[3],z=box[6];
 assert(meet(x,span([...y,...z])).length===5,"dependent triple numerator");
 assert(span([...meet(x,y),...meet(x,z)]).length===4,"dependent triple denominator");
}
console.log({independentTriples:32,independentBases:21,fields:[2,3,5],mixedDefect:1});
