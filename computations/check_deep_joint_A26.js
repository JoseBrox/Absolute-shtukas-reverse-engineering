"use strict";
// Actual dyadic finite affine quotient tests, and odd bottom power sums (A136–A137).
const {classTest,verify}=require("./check_joint_finite_cohomology.js");
function run(classTest,verify){
 const mod=(a,m)=>(a%m+m)%m;
 function choose(k,j){let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(k-i+1)/BigInt(i);return v;}
 function val(a){let n=0;while(a%2===0){a/=2;n++;}return n;}
 let checks=0,examples=[];
 for(let k=4;k<=64;k+=2){
  const C=2+Math.floor(Math.log2(k+1));
  const gens=[[-1n,0n],[5n,0n],[1n,1n]];
  const actions=gens.map(([chi,c])=>Array.from({length:k+1},(_,i)=>Array.from({length:k+1},(_,j)=>i<j?0n:chi**BigInt(j+1)*choose(k-j,i-j)*(2n*c)**BigInt(i-j))));
  const bot=gens.map(([chi])=>Array.from({length:k+1},(_,i)=>i===k?mod((chi*chi-1n)/8n,2n):0n));
  function test(N,cocycles,want){const o=classTest(2,N,C,actions,cocycles);if(!verify(o.matrix,o.rhs,2,N+C,o)||o.ok!==want)throw Error(`k=${k},N=${N},want=${want},got=${o.ok}`);checks++;}
  test(1,bot,false);
  for(let d=2;d<=val(k)+2;d++)for(let sign=0;sign<2;sign++){
   const h=2n**BigInt(d-2), N=d-1;
   const raw=gens.map(([chi,c])=>Array.from({length:k+1},(_,i)=>i===0?0n:h*mod(c+BigInt(d%2)*(chi*chi-1n)/8n+BigInt(sign)*(chi-1n)/2n,2n)*mod(choose(k,i),2n)));
   test(N,raw,d%2===0);
   const joint=raw.map((row,g)=>row.map((a,i)=>a+h*bot[g][i]));
   const pow2=(k&(k-1))===0;
   test(N,joint,d%2===1&&pow2);
   if(sign===0&&(k===4||k===6||k===8||k===16))examples.push({k,d,nu:val(k+2),s:val(k+2)+d+Number(d%2===0),b:val(k+2)+Number(d%2===1&&pow2)});
  }
 }
 function power(a,n,m){let x=1n;for(;n;n/=2n,a=a*a%m)if(n%2n)x=x*a%m;return x;}
 const odd=[];
 for(const p of [11,13,37]){
  const P=BigInt(p),res=[];
  for(const n of [1,2]){
   const m=P**BigInt(n);let s=0n;for(let a=1n;a<m;a++)if(a%P!==0n){const x=power(a,(P-1n)*P**BigInt(n-1)-1n,m);s=mod(s+(a%2n?-1n:1n)*power(x,5n,m),m);}
   res.push(Number(s*(m+1n)/2n%m));
  }
  if(res[0]===0&&res[1]===0)throw Error("unresolved bottom order");
  odd.push({p,res,nu:res[0]===0?1:0,b:res[0]===0?2:1,depth:String(P**5n),s:String(P**5n-5n)});
 }
 return {checks,examples,odd};
}
console.log(JSON.stringify(run(classTest,verify),null,2));
