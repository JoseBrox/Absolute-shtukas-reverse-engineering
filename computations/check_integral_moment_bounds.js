// Exact finite arithmetic checks for CP-A19; no external packages.
// This does not compute Fontaine period rings or Galois cohomology.
function checkA19(){
 const assert=(b,s)=>{if(!b)throw Error(s)};
 const abs=x=>x<0n?-x:x;
 const vp=(x,p)=>{x=abs(x);if(x===0n)return Infinity;let r=0;while(x%BigInt(p)===0n){x/=BigInt(p);r++}return r};
 const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
 const bin=(a,b)=>b<0||b>a?0n:fac(a)/fac(b)/fac(a-b);
 const add=(a,b)=>a.map((x,i)=>x+b[i]);
 const mul=(a,b,p,K)=>{let c=a.map(()=>0n);for(let i=0;i<=K;i++)for(let j=0;j<=K-i;j++)c[i+j]+=bin(i+j,i)*a[i]*b[j];return c};
 let pd=0, kernel=0, dual=0, determinant=0, marking=0;
 // p^m times the coefficient of X^[m] in log(1+X/p) is (-1)^(m+1)(m-1)!.
 // Store in the divided-power basis scaled by p^degree. Compare independently to ordinary powers using a common denominator.
 for(const p of [2,3,5,7,11,17])for(let K=1;K<=9;K++)for(const d of [1n,2n,7n,101n]){
  let L=Array(K+1).fill(0n);
  for(let m=1;m<=K;m++)L[m]=(-1n)**BigInt(m+1)*fac(m-1)*(d+BigInt(p)**BigInt(m)); 
  // This is d*log(1+X/p)+log(1+X), with denominators scaled by p^degree.
  let U=Array(K+1).fill(0n);U[0]=1n;
  const scale=fac(K)**BigInt(K);
  for(let j=0;j<=K;j++){
   // independently expand using integer ordinary-power coefficients of fac(K)*L(X), where X already denotes the scaled variable.
   let l=Array(K+1).fill(0n);
   for(let m=1;m<=K;m++)l[m]=(-1n)**BigInt(m+1)*(fac(K)/BigInt(m))*(d+BigInt(p)**BigInt(m));
   let W=Array(K+1).fill(0n);W[0]=1n;
   for(let a=0;a<j;a++){let v=W.map(()=>0n);for(let b=0;b<=K;b++)for(let c=0;c<=K-b;c++)v[b+c]+=W[b]*l[c];W=v}
   for(let i=0;i<=K;i++){assert(U[i]*fac(K)**BigInt(j)===fac(i)*W[i],"DP multiplication");pd++}
   U=mul(U,L,p,K);
  }
  for(let r=1;r<=K+1;r++){
    const a=Math.floor(r/(p-1))+vp(fac(r),p);
    assert(a<=2*r,"kernel bound");assert((p-1)*a<=r+(p-1)*vp(fac(r),p),"rounding");
    kernel++;
  }
 }
 for(const p of [2,3,5,7,11,13,17,19,23,29,31])for(let k=1;k<=20;k++){
  const u=BigInt(p===2?5:1+p);
  let a=0;
  for(let j=1;j<=k;j++){const v=vp(u**BigInt(j)-1n,p);assert(v===(p===2?2:1)+vp(BigInt(j),p),"LTE");a+=v;dual++}
  assert(a===(p===2?2:1)*k+vp(fac(k),p),"sum LTE");
  if(p>k+2){const m=(k+1)*(k+2)/2;
    let prod=1n;for(let j=1;j<=k+1;j++)prod*=BigInt(p)**BigInt(j);
    assert(vp(prod,p)===m,"Tate determinant");
    assert(m<=(k+1)*(k+1),"bottom stronger than volume");
    determinant++;
  }
 }
 for(let j=1;j<=20;j++){
   const ram=4*j; const sym=vp(fac(j),2);assert(ram+j+sym<=6*j,"tensor+sym budgets");marking++;
 }
 return {pd,kernel,dual,determinant,marking,total:pd+kernel+dual+determinant+marking};
}
console.log(checkA19());
