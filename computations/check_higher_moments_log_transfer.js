// Exact finite arithmetic checks for CP-A22; standard ECMAScript BigInt.
// These tests do not compute Galois or syntomic cohomology, period rings, or elliptic models.
function checkA22(){
 const assert=(x,s)=>{if(!x)throw Error(s)};
 const vp=(x,p)=>{if(x===0n)return Infinity;if(x<0n)x=-x;let r=0;let P=BigInt(p);while(x%P===0n){x/=P;r++}return r};
 const bin=(a,b)=>{if(b<0||b>a)return 0n;let z=1n;for(let i=1;i<=b;i++)z=z*BigInt(a+1-i)/BigInt(i);return z};
 const fact=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
 let fourier=0, ordinary=0, thresholds=0, kernel=0, dyadic=0, directional=0, carrying=0;
 for(const p of [2,3,5,7])for(let N=1;N<=3;N++){
  const n=p**N,P=BigInt(p);
  for(let j=0;j<=10;j++){
   let S=0n;for(let i=0;i<n;i++)S+=BigInt(i)**BigInt(j);
   assert(vp(S,p)>=N-1,"power-sum lower bound");ordinary++;
  }
  for(let s=1;s<=N;s++){
   const order=p**s,ph=order-order/p;
   const C=Array(ph+1).fill(0n);
   for(let a=0;a<p;a++)for(let d=0;d<=a*order/p;d++)C[d]+=bin(a*order/p,d);
   assert(C[ph]===1n&&C[0]===P&&C.slice(1,ph).every(x=>x%P===0n),"Eisenstein cyclotomic");
   let z=Array(ph).fill(0n);z[0]=1n;
   const sums=Array.from({length:11},()=>Array(ph).fill(0n));
   for(let i=0;i<n;i++){
    let w=1n;
    for(let j=0;j<=10;j++){
     for(let u=0;u<ph;u++)sums[j][u]+=w*z[u];w*=BigInt(i);
    }
    const lead=z[ph-1],next=z.map((a,u)=>a+(u?z[u-1]:0n)-lead*C[u]);z=next;
   }
   assert(sums[0].every(x=>x===0n),"geometric sum");
   for(let j=1;j<=10;j++){
    const v=Math.min(...sums[j].map((x,u)=>vp(x,p)*ph+u));
    assert(v>=N*ph-j,"weighted Fourier lower bound");
    if(j<p-1)assert(v===N*ph-j,"small-weight equality");
    fourier++;
   }
  }
 }
 for(const p of [2,3,5,7,11,13,17,19])for(let N=1;N<=5;N++)for(let r=1;r<=12;r++){
  const n=p**N,d=Math.floor((n+r*p)/(p-1))+1;
  for(let j=1;j<=r;j++)for(let a=0;a<=N+4;a++){
   if(a<N){const b=p**(N-a);assert(d*(p-1)-j*p-a*b*(p-1)>b,"nontrivial ghost threshold")}
   else assert((N-1-a+d*p**(a-N))*(p-1)>N*(p-1)+1,"trivial ghost threshold");
   thresholds++;
  }
 }
 for(const p of [2,3,5,7,11,13,17,19,23,29,31]){
  let g=5n;
  if(p>2){const phi=p*(p-1),m=BigInt(p*p);
   g=2n;for(;;g++){if(g%BigInt(p)===0n)continue;let x=1n,i=0;do{x=x*g%m;i++}while(x!==1n&&i<=phi);if(i===phi)break;}
  }
  let s=0;
  for(let j=1;j<=32;j++){
   const v=vp(g**BigInt(j)-1n,p);
   const v2=vp(g**BigInt(j+1)-1n,p);
   s+=v+v2;
   let predicted;
   if(p===2)predicted=4*j+vp(fact(j),2)+vp(fact(j+1),2);
   else {let a=Math.floor(j/(p-1)),b=Math.floor((j+1)/(p-1));predicted=a+b+vp(fact(a),p)+vp(fact(b),p)}
   assert(s===predicted,"kernel exponent formula");kernel++;
  }
 }
 const sq=x=>({1:0,3:3,5:2,7:1})[Number((x%8n+8n)%8n)];
 for(const u of [1n,3n,5n,7n])for(let d=1;d<=5;d++)for(const k of [2,4,6,8,10,12,16,24,32]){
  const t=u*2n**BigInt(d),rows=Array.from({length:3},()=>Array(k+1).fill(0));
  for(let l=1;l<=12;l++){
   const w=t**BigInt(l);
   if(l%2){
    rows[1][0]^=sq(1n-w);
    for(let j=0;j<=k;j++)if(bin(k,j)%2n)rows[2][j]^=sq(1n+w);
   }else rows[0][k]^=sq(1n+w);
  }
  const expected=Array.from({length:3},()=>Array(k+1).fill(0));
  if(d<=2){expected[1][0]=sq(1n-t);for(let j=0;j<=k;j++)if(bin(k,j)%2n)expected[2][j]=sq(1n+t);}
  if(d===1)expected[0][k]=2;
  for(let i=0;i<3;i++)for(let j=0;j<=k;j++){assert(rows[i][j]===expected[i][j],"dyadic finite moment row");dyadic++}
  const diff=rows[1].map((x,i)=>x^rows[2][i]);
  if(d===1)assert(diff[0]===2,"top square class at depth one");
  if(d===2)assert(diff.findIndex(x=>x!==0)===2**vp(BigInt(k),2),"first dyadic binomial grade");
  if(d>=3)assert(diff.every(x=>x===0),"dyadic deep mod-2 zero");
 }
 for(let k=1;k<=10;k++)for(let a=0;a<=k+2;a++)for(let b=0;b<=k+2;b++)for(let j=0;j<=k;j++){
  let E=j+1;
  for(let i=j+1;i<=k;i++){
   const r=i-j;
   const delta=Math.min(a*r,...Array.from({length:r},(_,m)=>a*(r-m-1)+b*(m+1)-j-m-1));
   E=Math.max(E,i+1-delta);
   for(let m=0;m<=r;m++){
    const v=m===0?a*r:a*(r-m)+b*m-j-m;
    assert(E+v>=i+1,"separate valuation-unit budget");
    directional++;
   }
  }
  if(a===b){const E0=Math.max(j+1,...Array.from({length:k-j},(_,i)=>2*(j+i+1)+1-a*(i+1)));assert(E===E0,"old bound recovered")}
  if(a>=1&&b>=k+1)assert(E===j+1,"diagonal sufficient condition");
  if(a===0&&b>=1)assert(E<=k+1+Math.max(0,j+1-b),"unit-independent improvement");
 }
 for(let d=2;d<=20;d++)for(let s=0;s<=d+2;s++){
  const len=Math.max(0,d-1-s);
  assert(s+len>=d-1&&(!len||s+len-1<d-1),"minimal carrying quotient");carrying++;
 }
 return {fourier,ordinary,thresholds,kernel,dyadic,directional,carrying,total:fourier+ordinary+thresholds+kernel+dyadic+directional+carrying}
}
console.log(checkA22());
