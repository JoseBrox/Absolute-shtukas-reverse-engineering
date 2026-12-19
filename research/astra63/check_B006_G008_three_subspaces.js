"use strict";
// G-008 three actual one-step flags on BOTH packets, each top a distinct line.
const A=(ok,what)=>{if(!ok)throw Error(what);};
const B=[[1n,0n],[0n,1n],[2n,3n]];
const frames=[[[1n,0n],[0n,1n]],[[0n,1n],[1n,0n]],[[1n,1n],[0n,1n]]];
const order=[[0,0],[0,1],[1,0],[1,1]];
const columns=B.map((v,j)=>order.map(([a,b])=>Array.from({length:8},(_,i)=>v[Math.floor(i/4)]*frames[j][a][(i%4)>>1]*frames[j][b][i%2])));
const top=j=>columns[j].slice(0,3);
function determinant(cols){
 const n=cols.length;const M=Array.from({length:n},(_,i)=>cols.map(c=>c[i]));
 let out=1n,prev=1n;
 for(let k=0;k<n-1;k++){
  let h=k;while(h<n&&M[h][k]===0n)h++;
  if(h===n)return 0n;
  if(h!==k){[M[k],M[h]]=[M[h],M[k]];out=-out;}
  const lead=M[k][k];
  for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
   const num=M[i][j]*lead-M[i][k]*M[k][j];A(num%prev===0n,"Bareiss exact");M[i][j]=num/prev;
  }
  for(let i=k+1;i<n;i++)M[i][k]=0n;
  prev=lead;
 }
 return out*M[n-1][n-1];
}
function rank(cols,p){
 const M=cols.map(x=>x.slice());let r=0;
 const red=x=>p?(x%p+p)%p:x;
 for(let j=0;j<8;j++){
  let i=r;while(i<M.length&&red(M[i][j])===0n)i++;
  if(i===M.length)continue;
  [M[r],M[i]]=[M[i],M[r]];
  for(let k=r+1;k<M.length;k++){
   const s=red(M[r][j]),t=red(M[k][j]);for(let a=j;a<8;a++)M[k][a]=red(s*M[k][a]-t*M[r][a]);
  }
  r++;
 }
 return r;
}
const path=[...top(0).map(c=>[c,0]),...top(2).map(c=>[c,2]),...top(1).map(c=>[c,1]),...columns.map((x,j)=>[x[3],j])];
const basis=[],byCol=[0,0,0],prefix=[0];const all=[];
for(const [v,j] of path){all.push(v);const a=rank(all,0n);if(a>prefix.at(-1)){basis.push(v);byCol[j]++;}prefix.push(a);}
A(byCol.join()==="3,2,3","real mixed rank increments");
const det=determinant(basis);
A(det*det===324n,"fixed single chosen basis determinant");
const t3=[...top(0),...top(2)],t2=[...top(1),...top(2)];
A(rank(t3,0n)===6&&rank(t2,0n)===6,"rational prefix dimensions");
A(rank(t3,3n)===4&&rank(t2,2n)===4,"actual field-rank saturation");
A(rank(columns.flat(),2n)===8&&rank(columns.flat(),3n)===8,"unit spanning stock");
// Pair/triple incidence classification replay through independent product ranks.
function rk(M,p,n){
 M=M.map(x=>x.slice());let r=0;
 const red=x=>(x%p+p)%p;
 for(let j=0;j<n;j++){
  let h=r;while(h<M.length&&red(M[h][j])===0)h++;
  if(h===M.length)continue;
  [M[r],M[h]]=[M[h],M[r]];
  for(let k=r+1;k<M.length;k++){
   const a=red(M[r][j]),b=red(M[k][j]);
   for(let l=j;l<n;l++)M[k][l]=red(a*M[k][l]-b*M[r][l]);
  }
  r++;
 }
 return r;
}
const axes=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const pairs=[[0,1],[0,2],[1,2]];
function ss(p){
 const V=Array.from({length:p**3},(_,x)=>[x%p,Math.floor(x/p)%p,Math.floor(x/(p*p))%p]);
 const K=new Map(),add=(L,v)=>{for(const r of L)if(rk([...r,v],p,3)>r.length)return false;return true;};
 for(let a=0;a<V.length;a++)for(let b=0;b<V.length;b++){
  let U=[];for(const x of [V[a],V[b]])if(rk([...U,x],p,3)>U.length)U.push(x);
  const F=V.filter(v=>add([U],v));K.set(F.map(x=>x.join("")).join(":"),{basis:U,exact:F});
 }
 return [...K.values(),{basis:axes(3),exact:V}];
}
const tests=[[1,1,1],[2,1,1],[1,2,1],[1,1,2],[2,2,1],[0,2,1],[2,0,2],[1,2,2]];
function prodRank(E,p,mode){
 const ff=frames.map(x=>x.map(y=>y.map(Number))),vs=B.map(x=>x.map(Number)),cols=[];
 for(let j=0;j<3;j++){
  const tensor=(x,y)=>cols.push(vs[j].flatMap(a=>x.flatMap(b=>y.map(c=>a*b*c))));
  if(mode[j])for(const x of E[j])tensor(x,ff[j][0]);
  if(mode[j]===2){
   for(const x of E[j])tensor(x,ff[j][1]);
   for(const x of axes(3))tensor(x,ff[j][0]);
  }
 }
 return rk(cols,p,12);
}
let normalTriples=0,mixedRanks=0;
for(const p of [2,3]){
 const L=ss(p),memo=new Map();
 A(L.length===(p===2?16:28),"all subspaces");
 for(const u of L)for(const v of L)for(const w of L){
  const O=[u,v,w], E=O.map(x=>x.basis),m=E.map(z=>z.length);
  const ij=pairs.map(([i,j])=>m[i]+m[j]-rk([...E[i],...E[j]],p,3));
  let n3=u.exact.filter(x=>v.exact.includes(x)&&w.exact.includes(x)).length;
  n3=n3===1?0:n3===p?1:n3===p*p?2:3;
  const sum=rk(E.flat(),p,3),k=m.reduce((a,b)=>a+b,0)-ij.reduce((a,b)=>a+b,0)+n3-sum;
  const two=ij.map(a=>a-n3);
  const one=m.map((a,i)=>a-n3-k-two.reduce((r,n,j)=>r+(pairs[j].includes(i)?n:0),0));
  const tag=[n3,...two,...one,k,sum].join();
  let vals=memo.get(tag);
  if(!vals){
   const f=axes(3),N=[[],[],[]];let n=0;
   const fill=(I,z)=>{for(let a=0;a<z;a++){for(const i of I)N[i].push(f[n]);n++;}};
   fill([0,1,2],n3);pairs.forEach((v,i)=>fill(v,two[i]));one.forEach((v,i)=>fill([i],v));
   for(let a=0;a<k;a++){N[0].push(f[n]);N[1].push(f[n+1]);N[2].push(f[n].map((x,i)=>x+f[n+1][i]));n+=2;}
   A(n===sum,"normal multiplicities");
   vals=tests.map(t=>prodRank(N,p,t));memo.set(tag,vals);
  }
  for(let i=0;i<tests.length;i++){A(prodRank(E,p,tests[i])===vals[i],"one actual fixed-F rank versus canonical E");++mixedRanks;}
  ++normalTriples;
 }
}
console.log(JSON.stringify({normalTriples,mixedRanks,flags:3,greedyPrefixRanks:prefix,chosenByColumn:byCol,det:String(det),prime2:{selectedReward:5,delta:4},prime3:{selectedReward:6,delta:4},normalizer:4}));
