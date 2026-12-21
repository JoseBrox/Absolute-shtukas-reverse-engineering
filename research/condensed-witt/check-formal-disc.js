"use strict";
// F_2[s] polynomials encoded by coefficient bits.
function mul(a,b){let out=0n;while(b){if(b&1n)out^=a;b>>=1n;a<<=1n;}return out;}
function ord(a){if(!a)return Infinity;let j=0;while(!(a&1n)){j++;a>>=1n;}return j;}
for(let n=2;n<=256;n+=2){
 let q=1n,H=0n,C=0n,E=0n;
 for(let a=0;a<n;a++){
  C^=mul(H,q); E^=mul(q,q); H^=q; q=mul(q,3n);
 }
 const A=mul(H,H),det=ord(mul(A,E)),small=Math.min(ord(A),ord(E),ord(C));
 let power=1,m=n;while(m%2===0){power*=2;m/=2;}
 const t=power-1;
 if(small!==t-1||det-small!==3*t+1||ord(A)!==2*t)throw Error("index "+n);
}
console.log("128 native characteristic-two polynomial matrices verified");
