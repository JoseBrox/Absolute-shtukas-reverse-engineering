// Exact shell counts for CP397 G3110. Run with Node; no dependencies.
"use strict";
const need=7n**13n;
function counts(ports,cap,upper) {
  let tab=[1n,...Array(upper).fill(0n)];
  for(let i=0;i<ports;i++){
    const next=Array(upper+1).fill(0n);
    for(let s=0;s<=upper;s++) if(tab[s]) {
      next[s]+=tab[s];
      for(let j=1;j<=cap&&s+j*j<=upper;j++) next[s+j*j]+=2n*tab[s];
    }
    tab=next;
  }
  return tab;
}
function cutoff(tab){
  let below=0n,weighted=0n;
  for(let s=0;s<tab.length;s++){
    if(below+tab[s]>=need){
      const take=need-below;
      if(s>0&&take%2n!==0n)throw Error("partial shell not antipodal");
      return {cutoff:s,below:below.toString(),shell:tab[s].toString(),
        take:take.toString(),weighted:(weighted+BigInt(s)*take).toString()};
    }
    below+=tab[s];
    weighted+=BigInt(s)*tab[s];
  }
  throw Error("bound too small");
}
const tests=[
 [7,30,900,884,"66586425199458"],
 [7,24,900,890,"66720169857108"],
 [13,7,60,50,"4174901486280"],
 [24,3,14,14,"1246165923188"]
].map(([d,c,s,k,num])=>{
  const r=cutoff(counts(d,c,s));
  if(r.cutoff!==k||r.weighted!==num)throw Error("fixture mismatch");
  return {ports:d,cap:c,...r};
});
const prefix=counts(12,3,14).reduce((a,b)=>a+b,0n);
if(prefix!==12421433n)throw Error("prefix mismatch");
console.log(JSON.stringify({denominator:need.toString(),tests,thirdFactorPrefixCount:prefix.toString()}));
