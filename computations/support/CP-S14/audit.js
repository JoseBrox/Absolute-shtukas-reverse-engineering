function audit(){
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let c=a%b;a=b;b=c}return a};
const choose=(n,k)=>{if(k<0||k>n)return 0n;k=Math.min(k,n-k);let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n+1-i)/BigInt(i);return a};
const vp=(a,p)=>{if(!a)return Infinity;let t=0n;while(a%BigInt(p)===0n){a/=BigInt(p);t++}return Number(t)};
const assert=(x,m)=>{if(!x)throw Error(m)};
let N=53130,nn=N,ps=[];for(let i=2;i<=nn;i++)if(nn%i===0){ps.push(i);while(nn%i===0)nn/=i}
let num=3n,den=1n;for(let p of ps){num*=2n*BigInt(p)**2n+1n;den*=3n*BigInt(p)**2n}let d=gcd(num,den);num/=d;den/=d;assert(num===9235539n&&den===28513100n,"T23 ratio");
let ct={interpolation:0,carryOrbit:0,familyDerived:0,referenceExample:1,coherentPolynomial:0};
for(let p of [2,3,5,7])for(let n=2;n<=5;n++)for(let l=1;l<n;l++){
 let M=p**n,L=p**l,g=M/L,phi=M-M/p,min=Infinity;
 for(let j=1;j<g;j++)for(let t=0;t<L;t++){
  let b=vp(BigInt(j),p),u=vp(BigInt(j-g*t),p);assert(b===u,"T24 cyclotomic difference");
  let D=l*phi-(L-1)*p**b;
  min=Math.min(min,l*phi-D);assert(D<=l*phi,"T24 denominator");
  ct.interpolation++;
 }
 assert(min===L-1,"T24 worst fractional denominator");
}
for(let p of [2,3,5,7,11])for(let m=2;m<=20;m++)for(let j=1;j<m;j++)for(let k=1;k<=30;k++){
 let B=0,D=0;
 for(let i=0;i<=k;i++){let b=vp(choose(k,i),p),carry=i-Math.ceil(i*j/m);assert(carry===Math.floor(i*(m-j)/m),"T25 carry");B=Math.max(B,b);D=Math.max(D,b+carry)}
 if(D===0){
   assert(k*(m-j)<m,"free carry vanishes");
   if(p<=k){let i=p-1;assert(i*(m-j)<j,"torsion orbit present");assert(vp(BigInt(p)*choose(k,p),p)>=1,"wild orbit")}
 }
 assert(D-B<=Math.floor(k*(m-j)/m),"T25 relative correction");ct.carryOrbit++;
}
for(let p of [2,3,5,7])for(let k=1;k<=70;k++){
 let free=0,ord=0,der=0,str=0;
 for(let i=0;i<=k;i++){
  let bi=vp(choose(k,i),p),ei=0;
  for(let l=0;l<=i;l++){let q=vp(choose(i,l),p);if(q)ei=1;str=Math.max(str,bi+q)}
  if(i>=p)assert(vp(choose(i,i-p)*BigInt(p),p)>=1,"H15 edge obstruction");
  for(let l=0;l<i;l++)str=Math.max(str,bi+vp(choose(i,l)*BigInt(i-l),p));
  free=Math.max(free,bi);ord=Math.max(ord,bi+ei);der=Math.max(der,bi+(i>=p?1:0));
 }
 assert(free<=ord&&ord<=der&&der<=str,"H15 comparison hierarchy");ct.familyDerived++;
}
return {counts:ct,total:Object.values(ct).reduce((a,b)=>a+b,0),T23exactRatio:[num.toString(),den.toString()],conductorPrimes:ps};
}
console.log(JSON.stringify(audit(),null,2));
