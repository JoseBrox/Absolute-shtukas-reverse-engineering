// CP-E28: exact actual five-adic nome residues, thick Cartier mixed-conormal and coefficient-section tests.
// This verifies finite polynomial/relative Hodge coordinates, not arbitrary higher prismatic mapping spectra.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m||"check")};
 const p=5n,prec=12,modulus=p**BigInt(prec);
 const mod=(a,m=modulus)=>(a%m+m)%m;
 function pow(a,n,m=modulus){let z=1n;a=mod(a,m);while(n){if(n&1n)z=z*a%m;a=a*a%m;n>>=1n}return z}
 function inv(a,m=modulus){let b=m,u=1n,v=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}assert(a===1n,"unit");return mod(u,m)}
 function vp(a){if(a===0n)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
 function bin(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n+1-i)/BigInt(i);return z}
 function fact(k){let z=1n;for(let i=1;i<=k;i++)z*=BigInt(i);return z}
 function nome(num,den){
  let d=vp(num)-vp(den);assert(d>0,"small chart");
  let u=mod((num/p**BigInt(vp(num)))*inv(16n*(den/p**BigInt(vp(den))))),z=u;
  function f(t){let x=1n;for(let j=1;d*(2*j-1)<prec;j++)x=mod(x*(1n+pow(t,BigInt(2*j)))*inv(1n+pow(t,BigInt(2*j-1))));return x}
  for(let i=0;i<prec+4;i++){let w=mod(u*inv(pow(f(p**BigInt(d)*z),8n)));if(w===z)return[d,z];z=w}
  throw Error("contraction");
 }
 const x=215n,y=96n;
 const periods=[[x,y],[x**p,y**p],[y**p-(y-x)**p,y**p]].map(([a,b])=>nome(a,b));
 assert(periods.map(z=>z[0]).join()==="1,5,2");
 assert(periods.every(z=>z[1]%25n===23n));
 let binomialChecks=0,monomialChecks=0,sectorChecks=0,coefficientTests=0,rows=[];
 for(let n of [1,2])for(let [v,u] of periods)for(let eps of [1n,-1n]){
  let M=5**n,L=M*v,N=Math.min(n,v),m=p**BigInt(N),minval=s=>Math.min(...Array.from({length:s+1},(_,i)=>M*(s-i)+v*5**i));
  let s=0;while(minval(s)<L)s++;
  const h=Math.max(0,s-n),a=mod(eps*u,m);
  const mk=()=>Array.from({length:M*M},()=>0n);
  function put(X,R,V,c){
   // r^M=5 and V^M=a; R nonnegative, V may be -1 in differential factors.
   let k=Math.floor(R/M),j=Math.floor(V/M),index=R%M*M+((V%M)+M)%M;
   let A=j>=0?pow(a,BigInt(j),m):pow(inv(a,m),BigInt(-j),m);
   X[index]=mod(X[index]+c*pow(p,BigInt(k),m)*A,m);
  }
  function mulMon(X,R,V,c){
   let Y=mk();for(let i=0;i<M*M;i++)if(X[i])put(Y,Math.floor(i/M)+R,i%M+V,X[i]*c);
   return Y
  }
  function add(X,Y){return X.map((z,i)=>mod(z+Y[i],m))}
  function rval(X){let z=Infinity;for(let i=0;i<X.length;i++)if(X[i])z=Math.min(z,M*vp(X[i])+Math.floor(i/M));return z}
  function order(X){let q=rval(X);return q===Infinity?0:Math.ceil((M*N-q)/M)}
  let Q=mk(),C=1n,Npower=5**s,rawmin=Infinity,mincount=0;
  for(let j=1;j<=Npower;j++){
   C=C*BigInt(Npower-j+1)/BigInt(j);assert(vp(C)===s-vp(BigInt(j)),"binomial order");binomialChecks++;
   let e=M*vp(C)+v*j;
   if(e<rawmin){rawmin=e;mincount=1}else if(e===rawmin)mincount++;
   let div=v-Math.floor(v*j/M),z=C;
   if(div>0){assert(z%p**BigInt(div)===0n,"integral Q");z/=p**BigInt(div)}
   else z=mod(z*pow(p,BigInt(-div),m),m);
   put(Q,v*j%M,j,(j%2?-1n:1n)*z);monomialChecks++;
  }
  assert(rawmin===minval(s)&&mincount===1,"unique leading term");
  assert(rval(Q)===rawmin-L,"Q valuation survives strict intersection");
  let Uinv=mk();for(let j=0;j<M;j++)put(Uinv,v*j,j,1n);
  let UU=add(Uinv,mulMon(Uinv,v,1,-1n));let one=mk();put(one,0,0,1n);assert(UU.every((z,i)=>z===one[i]),"unit inverse");
  let sector=[];
  for(let j=1;j<=4;j++){
   const Cj=bin(4,j)*2n**BigInt(4-j),fj=Cj*fact(j)*pow(4n*inv(a,m),BigInt(j),m);
   assert(vp(fj)===0,"sector coefficient");
   let strict=mulMon(Uinv,v,0,-fj),path=mulMon(Q,0,0,fj);
   // Exceptional Leibniz term: j*[eta]^(j-1)*K(eta)*[U_h].
   let swap=mulMon(Q,0,-1,Cj*BigInt(j)*fact(j-1)*pow(4n*inv(a,m),BigInt(j-1),m)*4n);
   assert(order(strict)===(v<M*N?Math.ceil((M*N-v)/M):0),"strict Hodge order");
   assert(order(path)===order(Q)&&order(swap)===order(Q),"path and swap");
   // Every proper conormal coefficient has zero image from the other branch.
   // These are direct free-basis coordinates of the projected complexes, not all syntomic groups.
   assert(order(path)>0,"mixed path survives");
   sector.push({j,strictOrderExponent:order(strict),secondaryOrderExponent:order(path),exceptionalSwapOrderExponent:j>=2?order(swap):0});
   sectorChecks++;
  }
  for(let e=0;e<=N;e++){
   let scaled=mulMon(Q,0,0,p**BigInt(e));assert((rval(scaled)===Infinity)===(e>=order(Q)));coefficientTests++;
  }
  rows.push({M,v,eps:String(eps),unitMod125:String(u%125n),s,h,leadingQ:rval(Q),QOrderExponent:order(Q),sectors:sector});
 }
 // Relative finite-flat section obstruction: residual ring (1+X)^M=1, source F5[V^+-1] has only identity torsion unit.
 // Multiplication by p^e on (1+X)^c tests the exact order M; use binomial Frobenius, c=2,4,128 units.
 let residual=0;
 for(let M of [5,25])for(let k of [2,4,128])for(let e=0;e<=vp(BigInt(M));e++){
  let exponent=k*5**e,coeff=1n,first=Infinity;
  for(let j=1;j<M&&j<=exponent;j++){coeff=coeff*BigInt(exponent-j+1)/BigInt(j);if(coeff%5n!==0n)first=Math.min(first,j)}
  assert(first===(5**e<M?5**e:Infinity),"residual section order");residual++;
 }
 return{periods:periods.map(([d,u])=>[d,String(u)]),rows,binomialChecks,monomialChecks,sectorChecks,coefficientTests,residual}
}
console.log(JSON.stringify(run(),null,2));
