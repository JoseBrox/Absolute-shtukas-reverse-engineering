// CP087: independent checks of S11 sharper balanced moment and Hodge weight dependence.
function run(){let cases=0, q1=0, grade=0;const ok=(b)=>{if(!b)throw Error("check")};for(let p of [2,3,5,7,11])for(let a=1;p**a<=150;a++)for(let d of [0,1]){
 let n=p**a,N=BigInt(n),D=N*BigInt(p-1),s=0n,arr=[0n];
 for(let j=1;j<n;j++){let v=j,r=0;while(v%p===0){v/=p;r++}s+=BigInt(p**(r+1)+d*(p-1));arr.push(s)}
 let m1=0n,m2=0n,m3=0n,m4=0n,J=0n;
 for(let j=0;j<n;j++){let x=arr[j];m1+=x;m2+=x*x;m3+=x*x*x;m4+=x*x*x*x;J+=BigInt(2*j-n+1)*x;}
 let m=2n*(N*m2-m1*m1),four=2n*N*m4-8n*m1*m3+6n*m2*m2;ok(four*N*N<=3n*m*m);cases++;
 let rhs=0n;for(let t=0;t<a;t++)rhs+=BigInt(p**(2*t))*BigInt((p-1)*t+p+d*(p-1));
 ok(6n*J===N*BigInt(p*p-1)*rhs);q1++;
 }
 for(let N=2;N<=20;N++)for(let j=1;j<N;j++)for(let k=1;k<=30;k++){let a=0,b=0;for(let i=0;i<=k;i++){let c=Math.ceil(i*j/N);a+=c;b+=N*c-i*j}ok(N*a-b===j*k*(k+1)/2);grade++}
 return {fourthMomentChecks:cases,exactQ1Checks:q1,hodgeWeightDegreeChecks:grade};
}
console.log(JSON.stringify(run(),null,2));
