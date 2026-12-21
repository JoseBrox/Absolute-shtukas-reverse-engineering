"use strict";
function weight(N){let t=1,m=N;while(m%2===0){m/=2;t*=2;}
 for(let j=0;j<N;j+=t)if(j%m===1%m)return j;throw Error("CRT");}
let checks=0;
for(let N=1;N<=90;N++)for(let M=N;M<=150;M+=N){
 if(weight(M)%N!==weight(N))throw Error("restriction");
 for(let s=1;s<=4;s++)if((s*weight(M)%M)%N!==s*weight(N)%N)throw Error("power");
 checks++;
}
if(weight(2)!==0||weight(3)!==1)throw Error("noninteger example");
const residue=(i,N)=>(i%N+N)%N;
let support=0;
for(let w=0;w<=18;w++)for(let left=-22;left<=8;left++)for(let k=2;k<=11;k++){
 const N=w+1, f=Array.from({length:N},(_,i)=>(i*i+3*left)%37),r=Array(N).fill(0);
 for(let i=0;i<N;i++)r[residue(left+i,N)]+=f[i];
 if(r.some(c=>c%k!==0)!==f.some(c=>c%k!==0))throw Error("denominator");support++;
}
console.log(checks+" compatible stage pairs and "+support+" denominator tests");
