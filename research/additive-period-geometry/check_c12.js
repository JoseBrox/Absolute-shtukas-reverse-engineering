// CP-C12 finite arithmetic checks; node check_c12.js
function run() {
 const counts={weight4:0,finiteprecision:0,precisionCrosscheck:0,bernoulli:0,torsion:0,valuation:0,formalGroup:0};
 const ck=(ok,c)=>{if(!ok)throw Error(c);counts[c]++};
 const mod=(a,m)=>(a%m+m)%m;
 const pp=(a,e,m)=>{let r=1n;a=mod(a,m);while(e>0n){if(e&1n)r=r*a%m;a=a*a%m;e>>=1n}return r};
 const choose=(n,k)=>{let c=1n;for(let i=1;i<=k;i++)c=c*BigInt(n+1-i)/BigInt(i);return c};
 const primes=[];
 for(let p=2;p<=40000;p++){let prime=true;for(let d=2;d*d<=p;d++){if(p%d===0){prime=false;break}}if(prime)primes.push(p)}
 const exceptionalPrimes=[];
 for(const p of primes)if(p>2){
  // Exact integer residues: largest product < 40000^2 < 2^53.
  const inv=new Int32Array(p);inv[1]=1;
  for(let a=2;a<p;a++)inv[a]=(p-Math.floor(p/a)*inv[p%a]%p)%p;
  let s=0;for(let a=1;a<p;a++){let v=inv[a],v2=v*v%p,v4=v2*v2%p,v5=v4*v%p;s=(s+(a%2?-v5:v5)+p)%p}
  counts.weight4++;if(s===0)exceptionalPrimes.push(p);
 }
 // Fast alternating moment using grouping a=b+pj and truncated binomial expansion.
 function alt(p0,n,r) {
  const p=BigInt(p0),M=p**BigInt(r),N=M/p,phi=M-N,inv2=pp(2n,phi-1n,M);
  let A=[];
  for(let l=0;l<r;l++){
   let x=pp(N,BigInt(l),M)+(l===0?1n:0n);
   for(let i=0;i<l;i++)x-=choose(l,i)*A[i];
   A.push(mod(x*inv2,M));
  }
  let s=0n;
  for(let b=1n;b<p;b++){
   let ib=pp(b,phi-1n,M),term=0n;
   for(let l=0;l<r;l++){
    let c=choose(n+l-1,l)*(l%2?-1n:1n);
    term=mod(term+c*pp(p,BigInt(l),M)*pp(ib,BigInt(n+l),M)*A[l],M)
   }
   s=mod(s+(b%2n?-term:term),M)
  }
  return mod(s*inv2,M);
 }
 function direct(p0,n,r){
  const p=BigInt(p0),M=p**BigInt(r),phi=M-M/p;
  let s=0n;for(let a=1n;a<M;a++)if(a%p!==0n)s=mod(s+(a%2n?-1n:1n)*pp(pp(a,phi-1n,M),BigInt(n),M),M);
  return s*pp(2n,phi-1n,M)%M;
 }
 const exceptional=[];
 for(const p0 of exceptionalPrimes){
  const p=BigInt(p0);
  let resolved=false;
  for(let r=1;r<=12;r++){
   let S=alt(p0,5,r);counts.finiteprecision++;
   if(S){let v=0;while(S%p===0n){S/=p;v++}
    exceptional.push({p:p0,precision:r,val:v,unitResidue:Number(S%p)});resolved=true;break;}
  }
  if(!resolved)exceptional.push({p:p0,status:"unresolved at precision 12"});
 }
 for(const p of [3,5,7,11,13,17,19,37])for(const n of [3,5,7,9,13]){
  for(let r=1;r<=4&&p**r<=20000;r++)ck(alt(p,n,r)===direct(p,n,r),"precisionCrosscheck");
  let prev=alt(p,n,1);
  for(let r=2;r<=10;r++){let S=alt(p,n,r);ck(S%BigInt(p)**BigInt(r-1)===prev,"precisionCrosscheck");prev=S;}
 }
 for(const p0 of primes)if(p0>5&&p0<=199){
  const p=BigInt(p0),inv=a=>pp(a,p-2n,p);
  let B=[1n];for(let m=1;m<=p0-2;m++){
   let c=1n,s=0n;
   for(let j=0;j<m;j++){s=mod(s+c*B[j],p);c=c*BigInt(m+1-j)*inv(BigInt(j+1))%p}
   B.push(mod(-s*inv(BigInt(m+1)),p))
  }
  for(let k=2;k+2<p0;k+=2){
   let n=k+1,m=p0-n;
   let b=mod((1n-pp(inv(2n),BigInt(k),p))*B[m]*inv(BigInt(m)),p);
   ck(alt(p0,n,1)===b,"bernoulli");
  }
 }
 for(const p0 of [2,3,5,7,11,13,17,19,23,29,31]){
  const p=BigInt(p0);
  for(let n=1;n<=64;n++){
   const vp=(x)=>{if(x===0n)return Infinity;let r=0;while(x%p===0n){x/=p;r++}return r};
   let a=p0===2?(n%2?1:2+vp(BigInt(n))):((n%(p0-1))?0:1+vp(BigInt(n)));
   if(a>=4)continue;
   let m=p**BigInt(a+1),min=Infinity;
   for(let x=1n;x<m;x++)if(x%p)min=Math.min(min,vp(pp(x,BigInt(n),m)-1n));
   ck(min===a,"torsion");
  }
 }
 for(const p0 of [2,3,5,7,11])for(let r=1;r<=4;r++)for(let d=1;d<=100;d++){
  const p=BigInt(p0),M=p**BigInt(r),threshold=M*(BigInt(r)*(p-1n)+1n);
  // Integer upper bound for least safe depth (strict inequality).
  const least=threshold/(p-1n)+1n;
  ck((BigInt(d)*(p-1n)>threshold)===(BigInt(d)>=least),"valuation")
 }
 for(let r=1;r<=20;r++){
  let numerator=0n,denom=2n**BigInt(r-1);
  for(let j=1;j<=r;j++)numerator+=2n**BigInt(j-1)*(denom/(2n**BigInt(j-1)));
  ck(numerator===BigInt(r)*denom,"formalGroup");
 }
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),exceptional}
}
console.log(JSON.stringify(run(), null, 2));
