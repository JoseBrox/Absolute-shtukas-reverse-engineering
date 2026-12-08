// AP77: exact cyclotomic residue certificates; no period approximations.
// Run node research/additive-period-geometry/check_c18.js
function check(){
const assert=(x)=>{if(!x)throw Error("assertion failed");};
const eq=(a,b)=>assert(JSON.stringify(a)===JSON.stringify(b));
const q=81n,e=6,F=[3n,9n,18n,21n,15n,6n,1n];
function mod(x){return (x%q+q)%q;}
function mul(a,b){const t=Array(2*e-1).fill(0n);
 for(let i=0;i<e;i++)for(let j=0;j<e;j++)t[i+j]+=a[i]*b[j];
 for(let i=t.length-1;i>=e;i--)for(let j=0;j<e;j++)t[i-e+j]-=t[i]*F[j];
 return t.slice(0,e).map(mod);
}
const one=[1n,0n,0n,0n,0n,0n], z=[1n,1n,0n,0n,0n,0n];
function pow(a,n){let r=one;while(n){if(n%2n)r=mul(r,a);a=mul(a,a);n/=2n;}return r;}
function v3(a){if(a===0n)return Infinity;let v=0;while(a%3n===0n){a/=3n;v++;}return v;}
function cert(k){let u=one;for(let a=1n;a<=8n;a++){let x=pow(z,a);x=x.slice();x[0]=mod(x[0]+1n);u=mul(u,pow(x,a**BigInt(k)%9n));}
 u=u.slice();u[0]=mod(u[0]-1n);
 return [u.map(String),Math.min(...u.map((v,i)=>6*v3(v)+i))];
}
const c2=cert(2),c4=cert(4);
eq(c2,[["72","18","72","27","51","42"],10]);
eq(c4,[["18","63","54","63","57","57"],10]);
let weights=0;for(let k=4;k<=160;k+=2)if(k%6!==0){eq(cert(k),k%6===2?c2:c4);weights++;}
let primes=0;
for(let p=5;p<=251;p+=2){let prime=true;for(let d=2;d*d<=p;d++)if(p%d===0){prime=false;break;}if(!prime)continue;
 const P=BigInt(p);let s0=0n,s1=0n,s2=0n;
 for(let a=1n;a<P;a++){const w=a**BigInt(p-3)%P;s0=(s0+w)%P;s1=(s1+w*a)%P;s2=(s2+w*a*a)%P;}
 assert(s0===0n);assert(s1===0n);assert(s2===P-1n);primes++;
}
// Lower-bound iteration for 2 in (z)^N on the torsion fiber.
let iterations=0;
for(let h=1;h<=12;h++){const M=2**h;let N=1;
 while(N<M){let a=1;for(let i=0;i<h;i++)a=Math.min(a+N,2*a);assert(a>=Math.min(N+1,M));N=Math.min(a,M);iterations++;}
 assert(N===M);
}
return {c2,c4,weights,primes,idealBoundChecks:12,iterations};
}
console.log(JSON.stringify(check()));
