// Exact checks for G3100. Run: node computations/support/cp397-eight-arm-defect.js
"use strict";
const ok = (b, message) => { if (!b) throw new Error(message); };
const mod = (x, p) => (x % p + p) % p;
const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const dot = (a, b) => a.reduce((s, v, j) => s + v*b[j], 0);
const e = (i, n=12) => Array.from({length:n}, (_,j) => +(i===j));
const C = Array.from({length:7}, (_,i) => e(i).map((_,j) => j<7 ? 2-7*(i===j) : 0));
const E = e(7).map(x=>7*x), F=e(8).map(x=>7*x), G=e(9).map(x=>7*x),
  H=e(10).map(x=>7*x), I=e(11).map(x=>7*x);
const add = (a,b,k=1) => a.map((v,j)=>v+k*b[j]);
const mul = (a,k) => a.map(x=>k*x);
const grams = (c) => c.map(a=>c.map(b=>dot(a,b)));
const rows = cols => cols[0].map((_,i)=>cols.map(c=>c[i]));
const f = x => mod(x+3,7)-3;
const slopes = [0,7,1,2,3,4,5,6];
function high(rows0) {
  const full=[];
  for(let x=0;x<7;x++) for(let k=0;k<7;k++)
    for(const a of rows0) full.push(a.map((v,j)=>v*f(x+slopes[j]*k)));
  return full;
}
// Eliminate unit pivots modulo p^m. Once no unit remains, divide
// the residual matrix by p, counting one more valuation on its columns.
function primary(data,p,m=4) {
  let q=p**m, a=data.map(row=>row.map(x=>mod(x,q))),size=data[0].length;
  const found=[]; let v=0;
  while(size && v<m) {
    let pi=-1,pj=-1;
    search: for(let i=0;i<a.length;i++) for(let j=0;j<size;j++)
      if(a[i][j]%p){pi=i;pj=j;break search;}
    if(pi<0) { a=a.map(row=>row.map(x=>x/p)); q/=p; v++; continue; }
    [a[0],a[pi]]=[a[pi],a[0]];
    for(const row of a) [row[0],row[pj]]=[row[pj],row[0]];
    let inv=1; while(mod(inv*a[0][0],q)!==1) inv++;
    const pivot=a.shift();
    a=a.map(row=>{
      const c=mod(row[0]*inv,q);
      return row.slice(1).map((x,j)=>mod(x-c*pivot[j+1],q));
    });
    found.push(v); size--;
  }
  return found.concat(Array(size).fill(m));
}
function check(name,cols,norms,den,low7,low2,identical=true) {
  ok(eq(grams(cols),norms.map((x,i)=>norms.map((_,j)=>i===j?x*49*den**2:0))), name+" Gram");
  for (const col of cols) {
    const k=mod(col[0],7);
    ok(k!==0 && col.every((x,j)=>mod(x,7)===(j<7?k:0)), name+" common line");
    if(identical) ok(k===mod(2*den,7),name+" identical low residue");
  }
  const low=rows(cols),hi=high(low), out={};
  for(const p of [2,3,5,7,11,19,23]) {
    if(den%p===0)continue;
    out[p]=[primary(low,p),primary(hi,p)];
    const zero=Array(8).fill(0);
    ok(eq(out[p][0],p===7?low7:p===2?low2:zero),name+" lower p="+p);
    ok(eq(out[p][1],p===7?[0,0,1,1,1,1,1,1]:zero),name+" upper p="+p);
  }
  return out;
}
const one7=[0,1,1,1,1,1,1,1], more7=[0,1,1,1,1,1,1,2];
const one2=[0,0,0,0,0,0,0,1], zero=Array(8).fill(0), ones=Array(8).fill(1);
const cost8=[...C.slice(0,6), add(C[6],E),add(C[6],E,-1)];
const cost9max2=[...C.slice(0,5),add(C[5],E),add(C[5],E,-1),add(C[6],F)];
const cost9max3=[...C.slice(0,6),add(C[6],E),add(add(C[6],E,-1),F)];
const d3=[...C.slice(0,2).map(c=>mul(c,3)),add(add(C[2],E,-2),F,-2),
  ...C.slice(3,6).map(c=>mul(c,3)),add(add(E,C[2],-2),F,-2),add(add(F,C[2],-2),E,-2)];
const n5=add(add(add(add(C[6],E),F),G),H);
const d5=[...C.slice(0,6).map(c=>mul(c,5)),add(mul(E,5),n5,-2),add(mul(F,5),n5,-2)];
const n9=add(add(add(add(add(C[6],E,-1),F,-1),G,-1),H,-1),I,-2);
const d5small=[...C.slice(0,6).map(c=>mul(c,5)),add(add(add(mul(C[6],-2),E,4),F,2),G),add(add(add(mul(C[6],-2),E,-1),F,2),G,-4)];
const d9=[...C.slice(0,6).map(c=>mul(c,9)),add(mul(E,9),n9,2),add(mul(F,9),n9,2)];
const report={
  cost8:check("cost8",cost8,[1,1,1,1,1,1,2,2],1,more7,one2),
  cost9max2:check("cost9max2",cost9max2,[1,1,1,1,1,2,2,2],1,one7,one2),
  cost9max3:check("cost9max3",cost9max3,[1,1,1,1,1,1,2,3],1,one7,zero),
  d3:check("d3",d3,ones,3,one7,zero,false),
  d5:check("d5",d5,ones,5,one7,zero),
  d5small:check("d5small",d5small,ones,5,one7,zero),
  d9:check("d9",d9,ones,9,one7,zero)
};
const seen=new Set(), pairs=Array.from({length:8},()=>Array.from({length:8},()=>new Set()));
for(let X=0;X<49;X++) for(let K=0;K<49;K++) {
  const caps=slopes.map(r=>mod(X+7*r*K,49)); seen.add(caps.join(","));
  for(let i=0;i<8;i++) for(let j=i+1;j<8;j++) pairs[i][j].add(caps[i]+49*caps[j]);
}
ok(seen.size===343,"joint flags");
for(let i=0;i<8;i++) for(let j=i+1;j<8;j++)
  ok(pairs[i][j].size===(i===0&&j===1?49:343),"pair flags "+i+" "+j);
console.log(JSON.stringify({flags:seen.size,report}));
