'use strict';
/* G2840: rational guards for the profile-scale interval.
   The source proof supplies C=2 exp(-4)-4 exp(-5); this checks the
   elementary arithmetic margins, not the source theorem in Lean. */
function ck(ok,msg){if(!ok)throw Error(msg);}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function f(a,b=1n){const g=gcd(a,b);return[a/g,b/g];}
function add(a,b){return f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function gt(a,b){return a[0]*b[1]>a[1]*b[0];}
let t=1n,sum=f(0n);
for(let k=0n;k<=4n;k++){if(k)t*=k;sum=add(sum,f(1n,t));}
ck(gt(sum,f(8n,3n)),'Taylor lower e>8/3');
ck(gt(f(1n,20n),f(2n*3n**4n,8n**4n)),'C<1/20 via e>8/3');
ck(gt(f(1n,729n),f(21n,20000n)),'tail margin larger than common rescale error');
ck(gt(f(2n*8n-5n*3n,3n*3n**5n),f(0n)),'C−exp(-5) positive');
console.log('r in [999/1000,1]: exact rational tails guard passes');
