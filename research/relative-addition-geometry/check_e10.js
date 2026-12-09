// CP-E10 exact arithmetic checks, not cohomology/comparison theorem verification.
function run(){
 const cnt={bregmanLeading:0,ternaryException:0,ragNormalized:0,curvature:0,formalLeading:0,traceResidue:0,splitIndex:0,cutoff:0};
 const mod=(a,M)=>(a%M+M)%M;
 const ass=(x,s)=>{if(!x)throw Error(s)};
 function inv(a,M){let x=mod(a,M),y=M,r=1n,s=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[r,s]=[s,r-q*s]}ass(x===1n,"nonunit");return mod(r,M)}
 function pow(a,n,M){if(n<0n){a=inv(a,M);n=-n}let b=1n;for(a=mod(a,M);n;n>>=1n,a=a*a%M)if(n&1n)b=b*a%M;return b}
 function vp(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
 function divide(a,b,p,N){const e=vp(b,p),P=p**BigInt(e),M=p**BigInt(N);a=mod(a,M*P);ass(a%P===0n,"denominator");return mod(a/P*inv(b/P,M),M)}
 function breg(x,z,p,N){
  const M=p**BigInt(N);let val=0n;
  // x,z functions are residues of the indicated actual rational/principal unit values.
  for(let n=2;n<=N+10;n++){
   const den=BigInt(n*(n-1)),P=p**BigInt(vp(den,p)),R=M*P,X=x(R),Z=z(R);
   const term=mod((n%2===0?1n:-1n)*X*pow(Z,BigInt(n),R)+(1n-X)*pow(X*Z*inv(1n-X,R),BigInt(n),R),R);
   val=mod(val+divide(term,den,p,N),M)
  }
  return val;
 }
 for(let pp of [2,3,5,7,13,17,29]){const p=BigInt(pp);for(let d=1;d<=6;d++)for(let a=pp===2||pp===3?2:1;a<=5;a++)for(let u of [1n,2n,3n]){
  if(u%p===0n)continue;const X=p**BigInt(d)*u,Z=p**BigInt(a),e=d+2*a-vp(2n,p),N=e+2;
  const x=M=>mod(X,M),z=M=>mod(Z,M);
  let b=breg(x,z,p,N),M=p**BigInt(N+vp(2n,p));
  let lead=divide(mod(X*Z*Z*inv(1n-X,M),M),2n,p,N);
  ass(vp(b,p)===e&&mod(b-lead,p**BigInt(e+1))===0n,"Bregman depth");cnt.bregmanLeading++;
 }}
 for(let d=1;d<=10;d++){
  const p=3n,N=d+5,X=p**BigInt(d);
  let a=breg(M=>mod(X,M),M=>3n,p,N),b=breg(M=>mod(X,M),M=>6n,p,N);
  ass(vp(a,p)>d+2&&vp(b,p)===d+2,"shallow ternary equality");cnt.ternaryException+=2;
 }
 for(let pp of [7,13,17,29]){const p=BigInt(pp),s=p*(p-1n);for(let d=2;d<=25;d++){
  const A=p**BigInt(d),x=M=>mod(A*inv(3n*A+1n,M),M);
  const z=M=>{let U=pow(inv(2n*A+1n,M),s,M),X=x(M);return mod((1n-X)*(U-1n)*inv(1n+X*(U-1n),M),M)};
  const e=3*d+2;ass(vp(z(p**BigInt(d+3)),p)===d+1,"normalized odds depth");
  ass(vp(breg(x,z,p,e+2),p)===e,"actual normalized B depth");
  cnt.ragNormalized+=2;
 }}
 function log1p(w,p,N){const M=p**BigInt(N);let r=0n;for(let n=1;n<=N+10;n++){
  const den=BigInt(n),R=M*p**BigInt(vp(den,p));let a=pow(w(R),den,R);if(n%2===0)a=-a;r=mod(r+divide(a,den,p,N),M)}return r}
 for(let pp of [5,7,13,17]){const p=BigInt(pp);for(let d=1;d<=4;d++)for(let a=1;a<=3;a++){
  const X=p**BigInt(d),Y=X*(1n+p**BigInt(a)),Z=X*(1n+2n*p**BigInt(a)),N=d+2*a+3,M=p**BigInt(N);
  const C=(z,x)=>breg(R=>mod(x,R),R=>mod((z/p**BigInt(d))*inv(x/p**BigInt(d),R)-1n,R),p,N);
  const lhs=mod(C(Z,X)-C(Z,Y)-C(Y,X),M);
  const rhs=mod((Z-Y)*log1p(R=>mod((Y/p**BigInt(d))*inv(X/p**BigInt(d),R)*(1n-X)*inv(1n-Y,R)-1n,R),p,N),M);
  ass(lhs===rhs&&vp(lhs,p)===d+2*a,"triple curvature");cnt.curvature++;
 }}
 const factorial=n=>{let r=1n;for(let i=1;i<=n;i++)r*=BigInt(i);return r}
 const bin=(n,r)=>factorial(n)/(factorial(r)*factorial(n-r));
 let coeff=0n;for(let j=0;j<=3;j++)coeff+=( (6-j)%2===0?-1n:1n)*bin(3,j)*60n/BigInt(6-j);ass(coeff===1n,"non-Laurent witness");cnt.formalLeading++;
 for(let pp of [7,11,13,17,19,23,29,31]){const p=BigInt(pp);for(let k of [4,6,8,10]){
  const beta=(p+1n)*p**BigInt(k),lam=1n+p**BigInt(k+1),num=p*beta-lam;
  ass(num===p**BigInt(k+2)-1n&&vp(num,p)===0&&vp(beta,p)===k,"trace residual fraction");
  ass(beta-lam*p**BigInt(k+1)===-(p**BigInt(k))*num,"noncanonical residual");
  cnt.traceResidue+=2;
  ass(vp(beta,p)*(pp*(k+1))===k*pp*(k+1),"splitting index");cnt.splitIndex++;
 }}
 for(let r=12;r<=96;r++){const L=2n**BigInt(r),R=BigInt(r);let b=1n,hi=2n**BigInt(Math.ceil(r/3)+1);while(hi-b>1n){let m=(hi+b)/2n;if(m**3n*R<=L)b=m;else hi=m}ass(b**3n*R<=L&&(b+1n)**3n*R>L,"cutoff");cnt.cutoff++;}
 return cnt
}
console.log(JSON.stringify(run()));
