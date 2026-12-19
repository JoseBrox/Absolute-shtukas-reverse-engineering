"use strict";
// G-007 literal two-packet comparison: exact ranks and integer determinant.
const A=(ok,what)=>{if(!ok)throw Error(what);};
const B=[[1n,0n],[0n,1n],[2n,3n]];
const orders=[[0,1],[1,0]];
const tuples=[[0,0],[0,1],[1,0]];
function marks(j) {
 // First three cells = two highest-axis strips, then bottom/bottom.
 const [a,b]=tuples[j];return [[0,0],[0,1],[1,0],[1,1]].map(([i,k])=>2*orders[a][i]+orders[b][k]);
}
const columns=B.map((v,j)=>marks(j).map(t=>Array.from({length:8},(_,i)=>i%4===t?v[Math.floor(i/4)]:0n)));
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
console.log(JSON.stringify({orders:tuples.map((_,j)=>marks(j)),greedyPrefixRanks:prefix,chosenByColumn:byCol,det:String(det),prime2:{selectedReward:5,delta:4},prime3:{selectedReward:6,delta:4},normalizer:4}));
