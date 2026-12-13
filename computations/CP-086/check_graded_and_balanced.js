// CP-086: exact finite checks of graded-lattice convolution, duality, carries, refinement, and balanced wild comparison profiles.
// All profile arithmetic uses exact BigInt with denominator N(p-1).
function run() {
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const floor=(x,n)=>Math.floor(x/n);
 const mod=(x,n)=>(x%n+n)%n;
 let out={tensorConvolution:0,dual:0,refinement:0,carries:0,traceDualCarries:0,rootProfiles:0,variance:0,balancedPower:0,directPairChecks:0};
 for(let N=1;N<=20;N++){
  for(let d=0;d<N;d++){
   const r=mod(-d,N);
   ok(r+mod(d,N)===(d===0?0:N),"dual carry");out.traceDualCarries++;
   for(let j=-N;j<=2*N;j++){
    const vals=Array.from({length:N},(_,k)=>floor(k-d,N)-floor(j+k,N));
    ok(Math.max(...vals)===-floor(j+d,N),"dual lattice");out.dual++;
    for(let e=0;e<N;e++){
     let vals=Array.from({length:N},(_,k)=>-floor(k-d,N)-floor(j-k-e,N));
     ok(Math.min(...vals)===-floor(j-d-e,N),"tensor lattice");out.tensorConvolution++;
    }
   }
   for(let m=1;m<=6;m++)for(let j=-m*N;j<=2*m*N;j++){
    ok(floor(j-m*d,m*N)===floor(floor(j,m)-d,N),"refine");out.refinement++;
   }
  }
  for(let x=0;x<N;x++)for(let y=0;y<N;y++)for(let z=0;z<N;z++){
   ok(floor(x+y,N)+floor(mod(x+y,N)+z,N)===floor(x+y+z,N),"left carry");
   ok(floor(y+z,N)+floor(x+mod(y+z,N),N)===floor(x+y+z,N),"right carry");out.carries++;
  }
 }
 function convolution(A,B){
  const C=new Map();
  for(let [x,c] of A)for(let [y,d] of B)C.set(x+y,(C.get(x+y)||0n)+c*d);
  return C;
 }
 for(let p of [2,3,5,7,11])for(let a=1;p**a<=150;a++)for(let delta of [0,1]){
  const N=p**a,D=N*(p-1),scales=[];
  let s=0;for(let j=0;j<N;j++){
   if(j){let b=0,k=j;while(k%p===0){b++;k/=p};s+=p**(b+1)+delta*(p-1)}
   let k=j,t=0,h=0;while(k){h+=(k%p)*p**t*((p-1)*t+p+delta*(p-1));k=floor(k,p);t++}
   ok(h===s,"independent root valuation sum versus digit formula");scales.push(BigInt(s));out.rootProfiles++;
  }
  const n=BigInt(N),den=BigInt(D),R=BigInt(a+delta);
  const max=BigInt(a)*den+BigInt(delta*(N-1)*(p-1));
  ok(scales.at(-1)===max,"root max");
  for(let j=0;j<N;j++)ok(scales[j]+scales[N-1-j]===max,"mirror");
  const sum=scales.reduce((s,x)=>s+x,0n),ss=scales.reduce((s,x)=>s+x*x,0n);
  let rhs=0n;for(let t=0;t<a;t++){let b=BigInt(p**t*((p-1)*t+p+delta*(p-1)));rhs+=b*b}
  ok(12n*(n*ss-sum*sum)===n*n*BigInt(p*p-1)*rhs,"variance formula");
  ok(16n*(n*ss-sum*sum)>=n*n*den*den*R*R,"variance lower");
  ok(4n*(n*ss-sum*sum)<=n*n*den*den*R*R,"variance upper");out.variance++;
  const A=new Map();for(let x of scales)A.set(x,(A.get(x)||0n)+1n);
  let B=new Map([[0n,1n]]);
  // For larger orders limit the convolution count to keep the checker small.
  for(let q=1;q<=(N<=50?5:N<=100?3:2);q++){
   B=convolution(B,A);let points=[...B].sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
   let count=0n,m1=0n,m2=0n,m3=0n,m4=0n,P=0n;
   for(let [x,c] of points){
    P+=c*(x*count-m1);count+=c;m1+=x*c;m2+=x*x*c;m3+=x*x*x*c;m4+=x*x*x*x*c;
   }
   const pairs=count*count,Q=BigInt(q),D2=2n*(count*m2-m1*m1),D4=2n*count*m4-8n*m1*m3+6n*m2*m2;
   ok(count===n**Q,"tensor rank");
   ok(points.at(-1)[0]-points[0][0]===Q*max,"max balanced exponent");
   ok(D2*n*n===2n*Q*(n*ss-sum*sum)*pairs,"balanced variance");
   ok(D4*pairs<=11n*D2*D2,"fourth moment bound");
   ok(352n*P*P>=R*R*Q*pairs*pairs*den*den,"uniform positive mean lower");
   ok(8n*P*P<=R*R*Q*pairs*pairs*den*den,"uniform positive mean upper");
   if(N<=8&&q<=3){
    let raw=[0n];for(let i=0;i<q;i++)raw=raw.flatMap(x=>scales.map(y=>x+y));
    let brute=0n;for(let x of raw)for(let y of raw)if(x>y)brute+=x-y;
    ok(brute===P,"positive mass by direct pair enumeration");out.directPairChecks++;
   }
   out.balancedPower++;
  }
 }
 return out;
}
console.log(JSON.stringify(run(),null,2));
