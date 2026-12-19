"use strict";
const ok=(b,m)=>{if(!b)throw Error(m);};
function cross(n,m,one,two,selected,depth){
 const B=1<<n,N=B*m,R=1<<depth, X=R-1, src=selected.flatMap(j=>Array.from({length:B},(_,a)=>a*m+j)), keep=new Set(selected);
 const dst=Array.from({length:N},(_,i)=>i).filter(i=>!keep.has(i%m));
 const M=dst.map(()=>new Uint8Array(src.length));
 function add(V,mask,phase,a,sign){
  for(const [i,s,c] of a)if(!(mask&(1<<i))){
   const x=(mask|(1<<i))*m+(phase+s)%m;
   V[x]=(V[x]+sign*c)&X;
  }
 }
 for(const [j,z] of src.entries()){
  const V=new Uint8Array(N);
  V[z]=1; add(V,Math.floor(z/m),z%m,two,1);
  // Solve the unipotent triangular first-frame equation modulo 2^depth.
  for(let i=0;i<N;i++) if(V[i]) add(V,Math.floor(i/m),i%m,one,-V[i]);
  for(let i=0;i<dst.length;i++) M[i][j]=V[dst[i]];
 }
 return M;
}
function crossChains(weights,m,one,two,selected,depth){
 const strides=[];let B=1;
 for(const w of weights){strides.push(B);B*=w.length+1;}
 const R=1<<depth,X=R-1,N=m*B,src=selected.flatMap(j=>Array.from({length:B},(_,a)=>a*m+j)),keep=new Set(selected);
 const dst=Array.from({length:N},(_,i)=>i).filter(i=>!keep.has(i%m));
 const M=dst.map(()=>new Uint8Array(src.length));
 function add(V,mask,phase,a,sign){
  for(const [i,s,c] of a){
   const w=weights[i],d=Math.floor(mask/strides[i])%(w.length+1);
   if(d===w.length) continue;
   const x=(mask+strides[i])*m+(phase+s)%m;
   V[x]=(V[x]+sign*c*w[d])&X;
  }
 }
 for(const [j,z] of src.entries()){
  const V=new Uint8Array(N);
  V[z]=1; add(V,Math.floor(z/m),z%m,two,1);
  for(let i=0;i<N;i++) if(V[i]) add(V,Math.floor(i/m),i%m,one,-V[i]);
  for(let i=0;i<dst.length;i++) M[i][j]=V[dst[i]];
 }
 return M;
}
function smithCounts(A, depth){
 const rows=A.length, cols=A[0].length, out=[];
 let pivot=0, mask=(1<<depth)-1;
 for(let h=0;h<depth;h++){
  let old=pivot;
  while(pivot<rows&&pivot<cols){
   let i=pivot,j=pivot;
   search: for(i=pivot;i<rows;i++)for(j=pivot;j<cols;j++) if(A[i][j]&1)break search;
   if(i===rows) break;
   [A[i],A[pivot]]=[A[pivot],A[i]];
   for(const V of A){const w=V[j];V[j]=V[pivot];V[pivot]=w;}
   const q=A[pivot][pivot];let inv=1;while(((inv*q)&mask)!==1)inv+=2;
   for(let i=pivot+1;i<rows;i++){
    const V=A[i],t=(V[pivot]*inv)&mask;
    if(t)for(let j=pivot+1;j<cols;j++)V[j]=(V[j]-t*A[pivot][j])&mask;
    V[pivot]=0;
   }
   pivot++;
  }
  out.push(pivot-old);
  for(let i=pivot;i<rows;i++)for(let j=pivot;j<cols;j++){
   ok(!(A[i][j]&1),"residual must be even");
   A[i][j]>>=1;
  }
  mask>>=1;
 }
 return out;
}
const one=[],two=[];
for(let a=0;a<3;a++)for(let b=0;b<3;b++){const i=3*a+b;one.push([i,a,1]);two.push([i,b,1]);}
// In the naive active ring use independent A_0,A_1,A_2,B_0,B_1,
// imposing B_2=A_0+A_1+A_2-B_0-B_1.
const oneA=[[0,0,1],[1,1,1],[2,2,1]],twoA=[[3,0,1],[4,1,1],
 [0,2,1],[1,2,1],[2,2,1],[3,2,-1],[4,2,-1]];
const actual=smithCounts(cross(9,3,one,two,[0],3),3);
const active=smithCounts(cross(5,3,oneA,twoA,[0],3),3);
ok(actual.join()==="384,48,0","literal full-list unit and depth-one pivots");
ok(active.join()==="24,0,0","naive active ring only agrees modulo two");
const weighted=smithCounts(crossChains(Array.from({length:9},(_,i)=>i===1?[1,2,1]:[1]),3,one,two,[0],2),2);
ok(weighted.join()==="768,160","one genuine q3 block exceeds two q2 blocks by 64 valuations");
const length=(d,h)=>d.slice(0,h).reduce((z,x,j)=>z+(h-j)*x,0);
console.log(JSON.stringify({actual,active,weighted,multiplicity:16,actualMod4Length:length(actual,2),naiveMod4Length:16*length(active,2)}));
