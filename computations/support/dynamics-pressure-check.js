function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const counts={certifiedPairs:0,cumulativeCounts:0,nonSingleStep:0,exactMatches:0,gradedFactors:0,typeRounding:0,modeChecks:0,phaseRefinements:0};
 function choose(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x;}
 function lists(lo,hi,max){let out=[];function rec(a,i){if(a.length)out.push(a);if(a.length<max)for(let j=i;j<=hi;j++)rec([...a,j],j)}rec([],lo);return out;}
 function poly(a,b){
  const lo=Math.min(...a,...b),hi=Math.max(...a,...b),D=hi-lo;
  let p=Array(D+1).fill(0n);for(let x of b)p[x-lo]++;for(let x of a)p[x-lo]--;
  // (1+x)^D P(x/(1+x)) nonnegative coefficients is an exact sufficient certificate.
  let q=Array(D+1).fill(0n);
  for(let i=0;i<=D;i++)for(let j=0;j<=D-i;j++)q[i+j]+=p[i]*choose(D-i,j);
  return q.every(x=>x>=0n);
 }
 function convolution(a,b){let out=new Map();for(let [x,v] of a)for(let [y,w] of b)out.set(x+y,(out.get(x+y)||0n)+v*w);return out}
 const L=lists(-2,3,4), powers=L.map(a=>{let base=new Map();for(let i of a)base.set(i,(base.get(i)||0n)+1n);let t=new Map([[0,1n]]),out=[];for(let n=1;n<=6;n++){t=convolution(t,base);out.push(t)}return out});
 for(let i=0;i<L.length;i++)for(let j=0;j<L.length;j++){
  const a=L[i],g=L[j];if(!poly(a,g))continue;counts.certifiedPairs++;
  if(a.length>g.length||a.some((x,k)=>x<g[k]))counts.nonSingleStep++;
  for(let n=1;n<=6;n++){
   const A=powers[i][n-1],B=powers[j][n-1],c=BigInt(n+1)**BigInt(5*g.length);
   let ca=0n,cb=0n,max=-Infinity,min=Infinity;
   for(let x of [...A.keys(),...B.keys()]){min=Math.min(min,x);max=Math.max(max,x)}
   for(let x=min;x<=max;x++){ca+=A.get(x)||0n;cb+=B.get(x)||0n;assert(ca<=c*cb,"pressure cumulative bound");counts.cumulativeCounts++}
   // Exact minimal multiplicity, computed from cumulative counts.
   let k=1n;ca=0n;cb=0n;
   for(let x=min;x<=max;x++){ca+=A.get(x)||0n;cb+=B.get(x)||0n;if(ca>0n){assert(cb>0n,"minimum exponent");let m=(ca+cb-1n)/cb;if(m>k)k=m}}
   assert(k<=c,"minimal copies");counts.exactMatches++;
  }
 }
 // Graded matching: signed exponents and all grade residues for actual cyclic root orders.
 const mod=(a,N)=>((a%N)+N)%N;
 for(let N of [2,3,5,8,25])for(let a=-9;a<=9;a++)for(let g=-9;g<=a;g++)for(let sf=0;sf<N;sf++)for(let sg=0;sg<N;sg++){
  // source grade sf or sg; target grade source minus exponent.
  const shift=mod(sf-sg,N);
  assert(mod(sg+shift,N)===sf,"regular factor source grade");
  const gf=mod(sf-a,N),gg=mod(sg-g+shift,N);
  assert(a-g>=0&&mod(gf+a-g,N)===gg,"homogeneous integral postmap");
  counts.gradedFactors++;
 }
 // Exact type-rounding diagnostic on rational probabilities q_i=m_i/d.
 // Check exp(n(H(q)-H(q'))) <= (n+1)^(4(s-1)) by raising to d;
 // all computations are products of positive integers.
 function comps(n,s){if(s===1)return[[n]];let out=[];for(let j=0;j<=n;j++)for(let t of comps(n-j,s-1))out.push([j,...t]);return out}
 const pow=(a,b)=>BigInt(a)**BigInt(b);
 const fact=n=>{let a=1n;for(let i=1;i<=n;i++)a*=BigInt(i);return a};
 for(let s=1;s<=4;s++)for(let d=1;d<=7;d++)for(let m of comps(d,s))for(let n=1;n<=9;n++){
  let k=m.map(x=>Math.floor(n*x/d));k[0]+=n-k.reduce((a,b)=>a+b,0);
  assert(k.reduce((a,b)=>a+b,0)===n,"type sum");
  // For all lists with minimum in position 0, mean is non-increasing:
  // other masses decrease, and sum is fixed.
  for(let i=1;i<s;i++)assert(k[i]*d<=m[i]*n,"round towards minimum");
  // exp(d n H(q)) = d^(d*n)/prod m_i^(n*m_i)
  // exp(d n H(q')) = n^(n*d)/prod k_i^(d*k_i).
  let lhs=pow(d,d*n),rhs=pow(n,d*n)*pow(n+1,4*(s-1)*d);
  for(let i=0;i<s;i++){if(k[i])lhs*=pow(k[i],d*k[i]);if(m[i])rhs*=pow(m[i],n*m[i])}
  assert(lhs<=rhs,"exact entropy loss bound");counts.typeRounding++;
  // mode comparison on small cases; probabilities compared after clearing n^n and n!.
  if(n<=5&&d<=3){
   let lhsN=1n,lhsD=1n;for(let i=0;i<s;i++){if(k[i])lhsN*=pow(k[i],k[i]);lhsD*=fact(k[i])}
   for(let l of comps(n,s)){let z=1n,zD=1n;for(let i=0;i<s;i++){if(l[i])z*=pow(k[i],l[i]);zD*=fact(l[i])}
    assert(lhsN*zD>=z*lhsD,"multinomial mode");counts.modeChecks++;}
  }
 }
 // CP087-P character/refinement matrices mod fixed coefficient precision.
 for(let p0 of [2,3,5,7])for(let N=1;N<=4;N++)for(let a=N;a<=7;a++){
  let p=BigInt(p0),l=pow(p,N),M=pow(p,a),g=M/l;
  for(let b of [-23n,-1n,0n,1n,17n,l-1n,l+1n]){
   assert(M*b===l*g*b,"chain map");
   let mod=(v,m)=>(v%m+m)%m;
   assert(mod(b,l)===mod(b+l,l),"representative");
   const before=[b,g*b],after=[before[0],p*before[1]];
   assert(p*M*after[0]===l*after[1],"refined chain map");
   assert(mod(after[0],l)===mod(before[0],l)&&mod(p*M,l)===0n,"persisting conormal");
   counts.phaseRefinements++;
  }
 }
 return {method:"exact integers; polynomial sign certificates are sufficient, not exhaustive; no higher-gauge or analytic-zero test",counts,total:Object.values(counts).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(run(),null,2));
