// CP-C14 exact finite arithmetic tests; node check_c14.js
function run() {
 const counts={distribution:0,dyadicParity:0,dyadicCocycle:0,commutator:0,rootRatios:0,markedCone:0};
 function check(ok,key){if(!ok)throw new Error(key);counts[key]++}
 function choose(n,j){if(j<0||j>n)return 0n;let c=1n;for(let i=1;i<=j;i++)c=c*BigInt(n+1-i)/BigInt(i);return c}
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
 function v2(a){if(a===0n)return Infinity;a=a<0n?-a:a;let r=0;while(a%2n===0n){a/=2n;r++}return r}
 for(let m=1;m<=31;m++)for(let n=1;n<=64;n++)for(let j=0;j<=12;j++){
  const num=BigInt(m)**BigInt(j+1),den=BigInt(m*n)**BigInt(j+1);
  check(num*BigInt(n)**BigInt(j+1)===den,"distribution")
 }
 for(let k=2;k<=48;k+=2){
  const R=Array.from({length:k+1},(_,j)=>j===0?0n:choose(k,j)%2n);
  for(let j=0;j<=k;j++){
   if(j===0||j%2)check(R[j]===0n,"dyadicParity");
   let shift=0n;for(let i=0;i<=j;i++)shift+=R[i]*choose(k-i,j-i);
   check(shift%2n===R[j],"dyadicParity")
  }
  check(R[k]===1n,"dyadicParity")
  const v=Array.from({length:k+1},(_,j)=>j<k?R[j+1]:0n); // numerator of half-integral torsion representative
  for(let chi=1;chi<=31;chi+=2)for(let c=0;c<=7;c++){
   const a=BigInt(chi),u=2n*BigInt(c);
   for(let j=0;j<=k;j++){
    let transformed=0n;
    for(let i=0;i<=j;i++)if(v[i])transformed+=v[i]*choose(k-i,j-i)*u**BigInt(j-i)*a**BigInt(i+1);
    let diff=transformed-v[j];
    check(diff%2n===0n && (diff/2n)%2n===BigInt(c%2)*R[j],"dyadicCocycle")
   }
  }
 }
 for(let a=-32;a<=32;a++)for(let b=-31;b<=31;b+=2)check(v2(-4n*BigInt(a)-2n*BigInt(b))===1,"commutator");
 for(let s=1;s<=6;s++){const M=2**s;
  for(let h=1;h<=s;h++){const mult=2**(s-h),mod=2**h;for(let i=0;i<M;i++)for(let j=0;j<M;j++){
   let k=(i*17+j*11)%M;
   const a=((j-i+M)*mult)%M,b=((k-j+M)*mult)%M,c=((k-i+M)*mult)%M;
   check((a+b-c)%M===0 && (a*mod)%M===0,"rootRatios");
   check((2*a)%(2*M)===((2*j-2*i+2*M)*mult)%(2*M),"rootRatios");
  }}
 }
 for(let p of [2,3,5,7])for(let m=0;m<=6;m++)for(let lambda=0;lambda<=9;lambda++)for(let extra=0;extra<=8;extra++){
  const s=Math.max(0,m-lambda),I=s+extra;
  const a=BigInt(p)**BigInt(m),b=BigInt(p)**BigInt(I),image=BigInt(p)**BigInt(s);
  check((a/image)*image===a&&(b/image)*image===b&&(b/image)*a===(a/image)*b,"markedCone");
  check(m-s>=0&&I-s>=0&&(I-s)-(m-s)===I-m,"markedCone");
 }
 return counts;
}
console.log(JSON.stringify(run(), null, 2));
