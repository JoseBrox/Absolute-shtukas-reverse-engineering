"use strict";
const ok=(b,m)=>{if(!b)throw Error(m);};
const words=Array.from({length:16},(_,i)=>i), bit=(x,j)=>(x>>j)&1;
const parity=(x,[i,j])=>bit(x,i)^bit(x,j), groups=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]];
const basis=x=>words.map(y=>+(x===y));
function topEdge([i,j]){
 const E=[];
 for(const x of words){
  if(bit(x,i)&&bit(x,j))E.push(basis(x));
  else if(bit(x,i)&&!bit(x,j)){
   const y=x^(1<<i)^(1<<j);
   E.push(words.map(z=>+(z===x||z===y)));
  }
 }
 return E;
}
function imageLength(cols,p,h){
 let mod=p**h, len=0, k=0;
 const A=words.map(i=>cols.map(c=>c[i])), n=A.length, m=cols.length;
 for(let d=0;d<h;d++,mod/=p){
  while(k<n&&k<m){
   let i=k,j=k;
   search: for(i=k;i<n;i++)for(j=k;j<m;j++)if(A[i][j]%p!==0)break search;
   if(i===n)break;
   [A[k],A[i]]=[A[i],A[k]];
   for(const a of A)[a[j],a[k]]=[a[k],a[j]];
   let u=1;while(A[k][k]*u%mod!==1)u++;
   for(let i=k+1;i<n;i++){
    const a=A[i], v=a[k]*u%mod;
    if(v)for(let j=k+1;j<m;j++)a[j]=(a[j]-v*A[k][j]+mod*mod)%mod;
    a[k]=0;
   }
   k++;
  }
  len+=k;
  for(let i=k;i<n;i++)for(let j=k;j<m;j++){
   ok(A[i][j]%p===0,"nonunit residual");A[i][j]/=p;
  }
 }
 return len;
}
let stars=0,triangles=0,letters=0,edgeDepthChecks=0,targetDepthChecks=0;
for(const a of groups[0])for(const b of groups[1])for(const c of groups[2]){
 const edges=[a,b,c];
 const triangle=words.every(x=>(parity(x,a)^parity(x,b)^parity(x,c))===0);
 if(triangle)triangles++;else stars++;
 let pad;
 if(triangle)outer:for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  const out=words.map(x=>parity(x,a)+2*parity(x,b)+4*bit(x,i)+8*bit(x,j));
  if(new Set(out).size===16){pad=x=>out[x];break outer;}
 }else for(let i=0;i<4;i++){
  const out=words.map(x=>parity(x,a)+2*parity(x,b)+4*parity(x,c)+8*bit(x,i));
  if(new Set(out).size===16){pad=x=>out[x];break;}
 }
 ok(pad,"genuine physical bijection");
 for(const x of words){
  const y=pad(x);
  ok(bit(y,0)===parity(x,a)&&bit(y,1)===parity(x,b),"first two observations");
  ok((triangle?(bit(y,0)^bit(y,1)):bit(y,2))===parity(x,c),"third observation");
  letters++;
 }
 const raw=edges.flatMap(topEdge), target=[
  ...words.filter(x=>bit(x,0)).map(basis),
  ...words.filter(x=>bit(x,1)).map(basis),
  ...(triangle?topEdge([0,1]):words.filter(x=>bit(x,2)).map(basis))];
 for(const p of [2,3,5])for(let h=1;h<=4;h++){
  ok(imageLength(raw,p,h)===14*h-(triangle&&p===2?2:0),"finite graph length");
  ok(imageLength(target,p,h)===(triangle?12:14)*h,"finite relabeled target length");
  edgeDepthChecks++;targetDepthChecks++;
 }
}
ok(stars===4&&triangles===4,"all eight physical triples");
console.log(JSON.stringify({stars,triangles,letters,edgeDepthChecks,targetDepthChecks}));
