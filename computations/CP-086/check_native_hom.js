// CP086-G native Hom/chain and End index checks, exact integer arithmetic.
function run() {
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,n)=>(a%n+n)%n;
 let out={homPairs:0,homChainInequalities:0,homRefinements:0,tensorDegreeCarries:0,endProfiles:0,uniformRegularGrades:0};
 for(let N=1;N<=40;N++){
  for(let d=0;d<N;d++)for(let e=0;e<N;e++){
   const r=mod(-d,N),s=mod(-e,N);
   let minimum=0;
   for(let j=0;j<N;j++){
    const u=-Math.floor((j-d)/N)+Math.floor(-d/N),v=-Math.floor((j-e)/N)+Math.floor(-e/N);
    minimum=Math.max(minimum,v-u);out.homChainInequalities++;
   }
   ok(minimum===+(r>s),"chain versus homogeneous map");
   ok(r+mod(s-r,N)-s===N*minimum,"native Hom exponent");
   out.homPairs++;
   for(let m=1;m<=5;m++){ok((m*r>m*s)===(r>s),"refinement");out.homRefinements++}
   ok(r+s===N*Math.floor((r+s)/N)+mod(r+s,N),"tensor degree carry");out.tensorDegreeCarries++;
  }
  let R=Array.from({length:N},(_,i)=>i);
  let k=0;for(let r of R)for(let s of R)k+=+(r>s);
  ok(2*k===N*N-N,"regular grades");out.uniformRegularGrades++;
 }
 for(let N=1;N<=6;N++)for(let n=1;n<=5;n++)for(let code=0;code<N**n;code++){
  let t=code,R=Array.from({length:n},()=>{let r=t%N;t=Math.floor(t/N);return r});
  let c=Array(N).fill(0);for(let r of R)c[r]++;
  let idx=0;for(let r of R)for(let s of R)idx+=+(r>s);
  ok(2*idx===n*n-c.reduce((v,m)=>v+m*m,0),"End index");
  ok(idx<=(n*n-n)/2,"uniform bound");out.endProfiles++;
 }
 return out;
}
console.log(JSON.stringify(run(),null,2));
