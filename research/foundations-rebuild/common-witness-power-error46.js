"use strict";
// Exact p-adic controls for common witnessed powers (independent of the proof).
const need=(b,s)=>{if(!b)throw Error(s);};
const gcd=(x,y)=>y===0n?(x<0n?-x:x):gcd(y,x%y);
const residue=(x,q)=>(x%q+q)%q;
function inverse(x,q){
 let a=x,b=q,s=1n,t=0n;
 while(b){const k=a/b;[a,b]=[b,a-k*b];[s,t]=[t,s-k*t];}
 need(a===1n,'nonunit');return residue(s,q);
}
function val(x,p){
 if(!x)return Infinity;let n=0;while(x%p===0n){x/=p;n++;}return n;
}
function index(M,p,cap){
 // Unit row/column elimination over Z/p^cap, accumulating Smith valuations.
 if(!M.length)return 0;
 const Q=p**BigInt(cap),A=M.map(r=>r.map(x=>residue(x,Q)));let idx=0;
 for(let k=0;k<A.length;k++){
  let b=Infinity,i0=-1,j0=-1;
  for(let i=k;i<A.length;i++)for(let j=k;j<A[0].length;j++){
   const v=val(A[i][j],p);if(v<b){b=v;i0=i;j0=j;}
  }
  need(b<cap,'rank or precision failure');
  [A[k],A[i0]]=[A[i0],A[k]];
  for(const a of A)[a[k],a[j0]]=[a[j0],a[k]];
  const d=p**BigInt(b), unit=Q/d, inv=inverse(A[k][k]/d,unit);idx+=b;
  for(let i=k+1;i<A.length;i++){
   need(A[i][k]%d===0n,'pivot not minimum');const q=residue(A[i][k]/d*inv,unit);
   for(let j=k;j<A[0].length;j++)A[i][j]=residue(A[i][j]-q*A[k][j],Q);
   need(!A[i][k],'elimination failed');
  }
 }
 return idx;
}
const floor=(x,d)=>Math.floor(x/d);
function words(m,n){
 return n===0?[[]]:words(m,n-1).flatMap(w=>Array.from({length:m},(_,j)=>[j,...w]));
}
function determinant(A){
 if(!A.length)return 1n;
 return A[0].reduce((x,y,j)=>x+(j%2?-1n:1n)*y*determinant(A.slice(1).map(a=>a.filter((_,k)=>j!==k))),0n);
}
function minorsValue(A,p,t,d,q){
 if(!A.length)return 0;
 let best=-Infinity;
 function choose(I,j){
  if(I.length===A.length){
   const b=val(determinant(A.map(r=>I.map(i=>r[i]))),p);
   best=Math.max(best,I.reduce((s,i)=>s+t[i]-q*d[i],0)-q*b);return;
  }
  for(let k=j;k<A[0].length;k++)choose([...I,k],k+1);
 }
 choose([],0);need(Number.isFinite(best),'true ramified rank');return best;
}
function witness(M,r,p0,t,d,q,N){
 const p=BigInt(p0), n=M[0].length,m=M.length,b=m-r, A=M.slice(0,r);
 M=M.map(a=>a.map(BigInt));
 const rows=words(m,N),cols=words(n,N), I=rows.map((J,k)=>J.some(i=>i<r)?k:-1).filter(k=>k>=0);
 const dW=cols.map(J=>J.reduce((s,j)=>s+d[j],0));
 const tW=cols.map(J=>J.reduce((s,j)=>s+t[j],0));
 const gain=tW.map((T,j)=>floor(T,q)-dW[j]), translate=Math.max(0,...gain);
 const K=rows.map(R=>cols.map((C,j)=>p**BigInt(translate-gain[j])*R.reduce((a,i,s)=>a*M[i][C[s]],1n)));
 const fullIndex=index(K,p,96), constraintIndex=index(I.map(j=>K[j]),p,96);
 const out=b**N;
 const volume=out*translate-fullIndex+constraintIndex;
 const truth=minorsValue(M,p,t,d,q)-minorsValue(A.map(a=>a.map(BigInt)),p,t,d,q);
 if(!b){need(volume===0&&truth===0,'zero outputs must vanish');return {p:p0,N,m,b,constraints:r,fullRows:rows.length,mixedRows:I.length,out,volume,truthNumerator:truth,truthDenominator:q,error:['0','1']};}
 const errNum=truth*N*out-q*b*volume, errDen=q*N*out;
 const frac=tW.map(l=>l-q*floor(l,q)), min=Math.min(...frac),max=Math.max(...frac);
 need(errNum>=b*min*out&&errNum<=b*max*out,'fractional common order bound');
 const ge=gcd(BigInt(errNum),BigInt(errDen));
 const ratio=[String(BigInt(errNum)/ge),String(BigInt(errDen)/ge)];
 return {p:p0,N,m,b,constraints:r,fullRows:rows.length,mixedRows:I.length,out,volume,truthNumerator:truth,truthDenominator:q,frac:[min,max],error:ratio};
}
function rawKernelControl(){
 const rows=words(2,2), P=[[2,2],[1,3]], K=rows.map(R=>rows.map(C=>P[R[0]][C[0]]*P[R[1]][C[1]]));
 const R=(x,q)=>(x%q+q)%q, outs=q=>{
  const S=new Set();
  for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
   const C=[a,b,c,d], y=K.map(u=>R(u.reduce((s,z,i)=>s+z*C[i],0),q));
   if(y.slice(0,3).every(i=>!i))S.add(y[3]);
  }
  return [...S].sort((a,b)=>a-b);
 };
 const depth2=outs(4),depth4=outs(16),
   single=[...new Set(Array.from({length:16},(_,i)=>[i>>2,i&3])
       .filter(([a,b])=>R(2*a+2*b,4)===0).map(([a,b])=>R(a+3*b,4)))].sort((a,b)=>a-b);
 const singleSquare=[...new Set(single.flatMap(a=>single.map(b=>R(a*b,4))))];
 need(String(single)==='0,2'&&String(singleSquare)==='0'&&String(depth2)==='0,2'&&String(depth4)==='0,4,8,12',
      'raw residue-to-tower distinction');
 return {single,singleSquare,depth2,depth4};
}
function run(){
 const shared=[[1,1,-1,0],[0,2,1,-1],[1,0,1,1]];
 const sharp=[[1,1,1],[1,0,1],[0,1,1]];
 const aud=[
   witness(shared,2,2,[7,-1,4,0],[0,1,0,1],11,3),
   witness(shared,2,3,[19,3,-2,7],[0,0,1,0],17,2),
   witness(shared,1,5,[5,1,2,-2],[0,1,0,0],7,3),
   witness(sharp,1,2,[996,996,996],[0,1,0],3000,3),
   witness([[1,2],[0,1]],0,2,[2,6],[1,0],7,2),
   witness([[1,1],[1,-1]],2,3,[2,6],[1,0],7,2)
 ];
 need(String(aud[3].error)==='83,125','near sharp wrong');
 // The common-intersection proviso in the trimmed-strip lemma is necessary:
 // measured volume of the lattice {x=y=z mod p} on k nonempty coordinates.
 const g=k=>k===0?0:1-k;
 const unsafeTrim={oldGap:g(2)+g(2)-g(1)-g(3),newGap:g(1)+g(1)-g(0)-g(2)};
 need(unsafeTrim.oldGap===0&&unsafeTrim.newGap===1,'hostile trimming control');
 return {aud,unsafeTrim,rawKernel:rawKernelControl()};
}
if(typeof require!=='undefined'&&require.main===module)process.stdout.write(JSON.stringify(run(),null,2)+'\n');
