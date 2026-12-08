// CP-C13 exact finite arithmetic tests; node check_c13.js
function run() {
 const counts={diagonal:0,depth:0,powers:0,cyclicNorm:0,shallow:0,trace:0};
 const ck=(ok,name)=>{if(!ok)throw Error(name);counts[name]++};
 function vp(x,p){if(!x)return Infinity;let n=0;x=x<0n?-x:x;while(x%p===0n){x/=p;n++}return n}
 function binom(n,j){if(j>n||j<0)return 0n;let c=1n;for(let i=1;i<=j;i++)c=c*BigInt(n+1-i)/BigInt(i);return c}
 for(let k=2;k<=256;k+=2){
  let A=3+Math.floor(Math.log2(k)); // exact on this finite integer range
  for(let j=1;j<=k;j++){
   ck(vp(25n**BigInt(j)-1n,2n)===3+vp(BigInt(j),2n),"diagonal");
   ck(vp(25n**BigInt(j)-1n,2n)<=A,"diagonal");
  }
  ck(2**A*(A+1)<=8*k*(4+Math.floor(Math.log2(k))),"depth")
 }
 for(const p0 of [5,7,11,13,17,19,23,29,31]){
  const p=BigInt(p0);
  for(let k=2;k<=Math.min(p0-3,12);k+=2){
   for(let r=1;r<=4;r++){
    const M=p**BigInt(r),d=(M+BigInt(k)*p)/(p-1n)+1n;
    ck((p-1n)*d>M+BigInt(k)*p,"depth");
    if(r===1)ck(d<=BigInt(k+2),"depth");
    for(let v=0;v<=r+5;v++){
     if(v<r){
      let Q=p**BigInt(r-v);
      ck((p-1n)*d>BigInt(k)*p+Q*(BigInt(v)*(p-1n)+1n),"depth")
     }else{
      ck((p-1n)*(d*p**BigInt(v-r)-BigInt(v))>1n,"depth")
     }
    }
   }
   for(let r=1;r<=3;r++){
    // Exact sums, including the j=0 convention, for the group norm
    const M=p**BigInt(r);
    let sums=Array(k+1).fill(0n);
    for(let a=0n;a<M;a++){let x=1n;for(let j=0;j<=k;j++){sums[j]=(sums[j]+x)%M;x=x*a%M}}
    for(let j=0;j<=k;j++)ck(sums[j]===0n,"powers");
    for(let a=0;a<r;a++){
     const n=p**BigInt(r-a),shift=p**BigInt(a);
     let ss=Array(k+1).fill(0n);
     for(let l=0n;l<n;l++){let x=1n;for(let j=0;j<=k;j++){ss[j]=(ss[j]+x)%M;x=x*l*shift%M}}
     for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++){
      ck((binom(k-i,j)*ss[j])%M===(j===0?n%M:0n),"cyclicNorm")
     }
    }
   }
   for(let d=2;d<=k+1;d++){
    const j=d-1,b0=p0-1-j,base=p*p-BigInt(d);
    ck(base>0n&&base<p*p&&base%p!==0n,"shallow");
    for(let n=1;n<p0;n++){
     let f=1n;for(let u=1;u<=b0;u++)f=f*BigInt(u)%p;
     for(let b=0;b<=b0;b++){
      let s=0n;for(let a=0;a<p0;a++){s=(s+BigInt(a)**BigInt(j)*binom(a*n,b))%p}
      ck(b<b0?s===0n:(s*f+BigInt(n)**BigInt(b0))%p===0n,"shallow");
     }
    }
    ck(BigInt(d)*p*(p-1n)>base,"shallow");
    for(let l=2;l<=20;l++){
     ck(BigInt(l*d)*(p-1n)+p*BigInt(p0-1-j)>base,"shallow");
     ck(BigInt(l*d)*p*(p-1n)>base,"shallow");
    }
   }
  }
 }
 // Trace and pullback of residues on adjacent actual finite torsion-label sets.
 for(let r=1;r<=6;r++){
  let N=2**r,Q=2*N;
  let coarse=Array(N*N).fill(0).map((_,i)=>((i*71)%19)-9);
  coarse[0]-=coarse.reduce((s,x)=>s+x,0);
  let fine=Array(Q*Q).fill(0),back=Array(N*N).fill(0),push=Array(N*N).fill(0);
  for(let i=0;i<Q;i++)for(let j=0;j<Q;j++){
   let I=i*Q+j,idx=(i%N)*N+(j%N);
   fine[I]=coarse[idx];back[idx]+=fine[I];
   if(I!==0){push[idx]++;push[0]--;}
  }
  for(let i=0;i<coarse.length;i++){ck(back[i]===4*coarse[i],"trace");ck(push[i]===4*(i===0?1-N*N:1),"trace")}
  ck(fine.reduce((s,x)=>s+x,0)===0,"trace");
 }
 return counts;
}
console.log(JSON.stringify(run(), null, 2));
