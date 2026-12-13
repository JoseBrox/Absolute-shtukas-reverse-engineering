// Check RA204's integral row weights, parity enumeration and two-column trace.
// The survival and raw vanishing are mathematical statements, not numerical tests.
const p=5,mod=(a,m)=>(a%m+m)%m;
let rows=0,weights=0;
for(const M of [5,25]){
 const n=2*M, C=13;
 for(let a=0;a<n;a++)for(let b=0;b<M;b++){
  const a1=C*a%n,b1=C*b%M;
  if(a1%2!==a%2||mod(a1**3*b1-C**4*a**3*b,5)!==0)throw Error('reindex');
  const ar=mod(-a,n),br=mod(-b,M);
  if(mod(ar**3*br-a**3*b,5)!==0)throw Error('reciprocal');
  weights++;
 }
 for(let ell=1;ell<=8*M;ell++){
  let ct=0;
  for(let a=0;a<n;a++)for(let m=0;m<=5;m++){
   if(a+n*m===ell)ct++;
   if(m>=1&&n*m-a===ell)ct++;
  }
  if(ct!==2)throw Error('row count');
  rows++;
 }
}
// 13^2-13^(-4)=3 mod5; -4*4!=4 mod5.
if(mod(13**2-1,5)!==3||mod(-4*24,5)!==4)throw Error('smoothing');
let ranks=[];
for(const [np,nm] of [[96,119],[119,96]]){
 let trace=mod(64*(np-nm),5);
 if(trace===0)throw Error('mark');
 let kernel=0;
 for(let a=0;a<5;a++)for(let b=0;b<5;b++){
  if(mod(b*trace,5)===0){kernel++;if(b!==0)throw Error('kernel')}
 }
 if(kernel!==5)throw Error('rank');
 ranks.push({trace,kernel});
}
console.log(JSON.stringify({rowMultiplicityChecks:rows,weightedIndexChecks:weights,markCases:ranks}));