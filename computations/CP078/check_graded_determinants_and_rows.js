// CP-078 finite exact determinant-coordinate arithmetic, row identities, and small matrix kernels.
// Does not verify the FKM or prismatic comparison theorems or solve the global lifting problem.
function checkDetAndRows(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const norm=(a,b)=>{let g=gcd(a,b);return[a/g,b/g]};
 const mul=(a,b)=>norm(a[0]*b[0],a[1]*b[1]);
 const vp=(a,p)=>{if(a===0n)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n};
 const fact=n=>{let r=1n;for(let i=2;i<=n;i++)r*=BigInt(i);return r};
 const factor=x=>{let m=new Map();for(let p=2n;p*p<=x;p+=(p===2n?1n:2n))if(x%p===0n){let e=0;while(x%p===0n){e++;x/=p}m.set(p,e)}if(x>1n)m.set(x,1);return m};
 const mod=(a,m)=>(a%m+m)%m;
 const choose=(n,j)=>{let z=1n;for(let i=1;i<=j;i++)z=z*BigInt(n+1-i)/BigInt(i);return z};
 let counts={determinantFactors:0,fullTelescoping:0,weightFourFormula:0,ratioRingMultiplication:0,crossTermIdentities:0,ellipticKernelMatrices:0};
 for(let p of [2n,3n,5n,7n,11n,17n,23n,43n]){
  let facts=new Map();for(let n=1;n<=7;n++)facts.set(n,factor(p**BigInt(n)-1n));
  for(let k=2;k<=8;k++)for(let t=2;t<=k;t++){
   let F=[1n,1n],exp=new Map(),add=(l,s)=>exp.set(l,(exp.get(l)||0)+s);
   for(let j=2;j<=t;j++){
    let m=(j+2)*(j+1)/2-3,n=k-j+1,d=n+vp(fact(n-1),p);
    const den=n===1?1n:p**BigInt(n-1)-1n;
    F=mul(F,norm((p**BigInt(n)-1n)**BigInt(m),(den*p**BigInt(d))**BigInt(m)));
    add(p,-m*d);
    for(let [ell,v] of facts.get(n))add(ell,m*v);
    if(n>1)for(let [ell,v] of facts.get(n-1))add(ell,-m*v);
   }
   let num=1n,den=1n;
   for(let [l,v] of exp){if(v>=0)num*=l**BigInt(v);else den*=l**BigInt(-v)}
   ok(F[0]*den===F[1]*num,"exact finite intersection");
   counts.determinantFactors++;
   if(t===k){
    let tel=new Map();
    for(let j=2;j<=k;j++)for(let [ell,v] of facts.get(k+1-j))tel.set(ell,(tel.get(ell)||0)+(j+1)*v);
    for(let [ell,v] of exp)if(ell!==p)ok(v===(tel.get(ell)||0),"RA181 telescope");
    for(let [ell,v] of tel)ok(v===(exp.get(ell)||0),"RA181 support");
    counts.fullTelescoping++;
   }
   if(k===4&&[2,4].includes(t)){
    let m=t===4?norm((p**3n-1n)**3n*(p**2n-1n)**4n*(p-1n)**5n,p**BigInt(35+3*vp(2n,p))):norm((p**3n-1n)**3n,((p**2n-1n)*p**BigInt(3+vp(2n,p)))**3n);
    ok(m[0]*F[1]===m[1]*F[0],"weight-four expression");counts.weightFourFormula++;
   }
  }
 }
 // The diagonal ratio map Z1 -> Z0 V, after a specialization Z0 = p^d
 // to an exact DVR model; check on every pair of monomials.
 for(let p of [2n,3n,5n])for(let d=1;d<=4;d++)for(let M=2;M<=12;M++)for(let U of [1n,1n+p,1n+p*p]){
  let z=p**BigInt(d),w=z**BigInt(M)*U;
  for(let i=0;i<M;i++)for(let j=0;j<M;j++){
   let f=Math.floor((i+j)/M),r=(i+j)%M;
   ok(z**BigInt(i+j)*U**BigInt(f)===z**BigInt(r)*w**BigInt(f),"ratio map multiplication");
   counts.ratioRingMultiplication++;
  }
 }
 for(let M of [2n,3n,4n,8n,9n,16n])for(let k=1;k<=8;k++)for(let a0=0n;a0<5n;a0++)for(let a1=0n;a1<5n;a1++)for(let a2=0n;a2<5n;a2++){
  let A=[a0,a1,a2].map(a=>mod(a**BigInt(k),M)),K=[2n*a1+a0,a2+3n*a0,a1+2n*a2].map(x=>mod(x,M));
  let B=(i,j)=>A[j]*(K[j]-K[i]),C=(i,j)=>(A[j]-A[i])*K[i];
  ok(mod(B(0,1)+C(0,1)-A[1]*K[1]+A[0]*K[0],M)===0n,"weighted row difference");
  let sum=0n;for(let j=0;j<k;j++)sum+=a1**BigInt(j)*a0**BigInt(k-1-j);
  ok(mod(A[1]-A[0]-(a1-a0)*sum,M)===0n,"weight difference");
  ok(mod(B(0,1)+B(1,2)-B(0,2)-(A[1]-A[2])*(K[1]-K[0]),M)===0n,"secondary B");
  ok(mod(C(0,1)+C(1,2)-C(0,2)+(A[1]-A[2])*(K[1]-K[0]),M)===0n,"secondary C");
  counts.crossTermIdentities++;
 }
 // Complete small-modulus kernel checks for the genuine CB77 matrix image.
 let kernels=[];
 for(let n of [4,5]){
  let M=1n<<BigInt(n),ker=[],joint=[];
  for(let a=1n;a<M;a+=2n)for(let b=0n;b<M;b+=2n)for(let c=0n;c<M;c+=2n)for(let d=1n;d<M;d+=4n){
   counts.ellipticKernelMatrices++;
   if(mod(a*a*a*b,M)!==0n||mod(c*d*d*d,M)!==0n)continue;
   let all=true;
   for(let j=0;j<=4;j++){
    let v=Array(5).fill(0n);
    for(let i=0;i<=4-j;i++)for(let l=0;l<=j;l++)v[i+l]+=choose(4-j,i)*a**BigInt(4-j-i)*c**BigInt(i)*choose(j,l)*b**BigInt(j-l)*d**BigInt(l);
    if(v.some((x,i)=>mod(x-BigInt(i===j),M)!==0n)){all=false;break}
   }
   if(all){ok(b===0n&&c===0n&&a===d&&mod(a**4n,M)===1n,"scalar kernel");ker.push(String(a));if(mod(a*d-b*c,M)===1n)joint.push(String(a))}
  }
  ok(joint.length===2&&ker.length===4,"kernel size");kernels.push({n,ker,joint});
 }
 return {counts,kernels,total:Object.values(counts).reduce((a,b)=>a+b,0)}
}
console.log(JSON.stringify(checkDetAndRows(),null,2));
