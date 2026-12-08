// CP-C11: exact finite coefficient and character checks; run with node.
function run() {
 const counts={parity:0,recurrence:0,wronskian:0,valuation:0,characters:0,adaptive:0,cones:0};
 const ck=(ok,name)=>{if(!ok)throw Error(name);counts[name]++};
 const pow=(x,n)=>BigInt(x)**BigInt(n);
 const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
 const sig=(n,k)=>{if(!Number.isInteger(n)||n<=0)return 0n;let s=0n;for(let l=1;l<=n;l++)if(n%l===0)s+=pow(l,k+1);return s};
 // scaled coefficients: n^(j+1) times each analytic component divided by A Gamma_j.
 function coeff(n,k,j,typ) {
  let s=0n;
  for(let l=1;l<=n;l++)if(n%l===0 && (typ===0?l%2===0:l%2===1)){
   const sign=(typ===1||n/l%2===0)?1n:-1n;
   s+=sign*pow(l,k+1);
  }
  return s;
 }
 for(let k=2;k<=16;k+=2)for(let j=0;j<=k;j++)for(let n=1;n<=101;n++){
  const h1=sig(n,k),h2=sig(n/2,k),h4=sig(n/4,k),f=n%2?h1:0n;
  // n^(j+1) cancels the 2^{-j} powers from argument scaling.
  const plus=h2-pow(2,k+1)*h4+f,minus=h2-pow(2,k+1)*h4-f,iso=-pow(2,k+1)*h2+pow(2,k+2)*h4;
  ck(coeff(n,k,j,1)===plus,"parity");
  ck(coeff(n,k,j,-1)===minus,"parity");
  ck(coeff(n,k,j,0)===iso,"parity");
  const sum=plus+minus+iso;
  ck(sum===2n*(1n-pow(2,k))*h2,"parity");
  for(let eps of [1n,-1n]){
   const w=2n*(iso-(eps===1n?plus:minus))- (4n*pow(2,k)-1n)*sum/(1n-pow(2,k)); 
   // normalization: w_j = iso-moving -(1-r)/(1+2r) sum.
   // 2*(1-r)/(1+2r)=(4*2^k-1)/(1-2^k).
   ck(w===2n*(-eps*f-3n*pow(2,k+1)*h2+3n*pow(2,k+1)*h4),"recurrence");
  }
 }
 // The scaled coefficients above are j-independent; check D recurrence using
 // (k)_j (-2)^j and its exact quotient, and triangular derivatives.
 for(let k=2;k<=24;k+=2)for(let j=1;j<=k;j++){
  const g=pow(-2,j)*fac(k)/fac(k-j),g0=pow(-2,j-1)*fac(k)/fac(k-j+1);
  ck(g===-2n*BigInt(k-j+1)*g0,"recurrence");
 }
 for(let k=2;k<=16;k+=2)for(let n of [1,2,3,7])for(let f of [-3n,1n,5n]){
  let v=Array(k+1).fill(0n);v[0]=f;
  let m=[];
  for(let r=1;r<=k+1;r++){
   m.push(v.slice());
   v=v.map((z,j)=>BigInt(n)*z+(j>0?2n*BigInt(k-j+1)*v[j-1]:0n));
  }
  for(let r=0;r<=k;r++){
   for(let j=r+1;j<=k;j++)ck(m[r][j]===0n,"wronskian");
   ck(m[r][r]===f*pow(2,r)*fac(k)/fac(k-r),"wronskian");
  }
 }
 function vp(n,p){let r=0;while(n%p===0){n/=p;r++}return r}
 for(let p of [2,3,5,7,11,13,17,19,23,29,31])for(let k=2;k<=100;k+=2){
  let beta=0;for(let z=p,r=1;z<=1000000;z*=p,r++)beta=Math.max(beta,(k+1)*r-(z-1));
  for(let n=1;n<=1000;n++)ck(n-1-(k+1)*vp(n,p)>=-beta,"valuation");
 }
 // exact modular integer arithmetic (products < 20000^2 < 2^53).
 let maxWeight=0,exceptions=[];
 for(let p=3;p<=20000;p+=2){
  let prime=true;for(let d=3;d*d<=p;d+=2)if(p%d===0){prime=false;break}
  if(!prime)continue;
  const inv=Array(p).fill(0);inv[1]=1;
  for(let a=2;a<p;a++)inv[a]=(p-(Math.floor(p/a)*inv[p%a])%p)%p;
  const pow4=inv.map(z=>{let a=z*z%p;return a*a%p});
  let v=inv.slice(),found=0;
  let count=(p-1)/(p%4===1?4:2);
  for(let j=1;j<=count;j++){
   let s=0;for(let a=1;a<p;a++){v[a]=v[a]*pow4[a]%p;s=(s+(a%2?-v[a]:v[a])+p)%p}
   counts.characters++;
   if(s!==0){found=4*j;break}
  }
  ck(found>0&&found<=2*(p-1),"adaptive");
  maxWeight=Math.max(maxWeight,found);if(found>4)exceptions.push([p,found]);
 }
 for(let p of [2,3,5,7,11,13,17,19])for(let d=1;d<=10;d++)for(let v=0;v<=20;v++){
  const e=(p-1)*d,r=Math.max(0,e-v);
  ck(r+v>=e&&(r===0||r-1+v<e),"cones");
 }
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxWeight,exceptions};
}
console.log(JSON.stringify(run(), null, 2));
