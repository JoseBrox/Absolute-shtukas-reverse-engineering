'use strict';
function check(ok,msg){if(!ok)throw new Error(msg);}
const C=5123047750n;
const out=[];
for(const H of [64,128,512,2048,8192]){
 const p=7n,q=Math.trunc(Math.sqrt(H))+2,e=BigInt(2*H);
 const lower=20n**e,upper=29n**e,dlo=7n**e,dhi=10n**e;
 const half=420n**BigInt(H),dh=49n**BigInt(H);
 let t=1n<<BigInt(q),r=C*t*t,m=0,total=0,k=0;
 const shift=p**BigInt(H);
 while(r*dhi<=upper){
  if(r*dlo>lower){
   check(r*dh<half,'the actual probe lies in first marked folded half');
   const moved=shift*(-t);
   check(C*moved*moved===r*shift*shift,'literal relative dilation square');
   const mu=Math.exp((q*Math.log(2)+m*Math.log(7)+0.5*Math.log(Number(C)))/H);
   total+=mu*Math.log(7)/H;k++;
  }
  t*=p;r*=p*p;m++;
 }
 const a=(5/4)*total,b=(9/8)*total;
 check(Math.abs(a-3/56)<20/H&&Math.abs(b-27/560)<20/H,'Riemann boundary error');
 out.push({H,markedNodes:k,early:a,swap:b});
}
for(const p of [7n,11n,19n,23n]){
 const H=16n,t=(1n<<9n)*p**9n,shift=p**H,y=-shift*t;
 check((y-t)%(1n<<9n)===0n&&(y-t)%p**9n===0n,'old raw guard congruence');
 check(y/(-shift)===t&&y%shift===0n,'integral inverse only on the moved image');
}
console.log(JSON.stringify({exactProbeInFirstHalf:29*29*49<420*10*10,out,exactLimits:['3/56','27/560'],exactGap:'3/560'}));

const A=[4n,2n,2n,2n,2n,0n],B=[4n,1n,3n,2n,1n,1n],sq=v=>v.reduce((a,x)=>a+x*x,0n);
check(sq(A)===32n&&sq(B)===32n,'constant-energy original-port tape vectors');
const p=7n,t=16n*p**9n,step=p**64n;
for(const a of [A,B]){
 const tape=a.map(z=>t*z), moved=tape.map(z=>step*z);
 check(moved.every((z,j)=>z/(t*step)===a[j]),'marked tape transported with full relative scale');
 check(C*(-step*t)**2n+sq(moved)===step**2n*(C*t*t+sq(tape)),'decorated clock exact dilation');
}
