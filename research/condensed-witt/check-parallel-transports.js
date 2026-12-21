"use strict";
// F_4 represented by two bits with x^2+x+1=0.
function mul(a,b){let r=0;while(b){if(b&1)r^=a;b>>=1;a<<=1;if(a&4)a^=7;}return r;}
const sig=x=>mul(x,x);
const U=sig,T=q=>x=>mul(q,sig(x));
let count=0;
for(const q of [1,2,3])for(let x=0;x<4;x++){
 if(T(q)(U(x))!==mul(q,x)||U(U(x))!==x||T(q)(T(q)(x))!==x)throw Error("rooted return");
 if(U(T(q)(x))!==mul(sig(q),x)||mul(q,q)!==sig(q))throw Error("tensor or conjugation");
 count++;
}
if(T(2)(U(1))===U(T(2)(1)))throw Error("fixed endpoint");
if(2**3%7!==1||4**3%7!==1||(1+2)%7===(1+4)%7)throw Error("odd control");
// F_2[e]/e^2: multiplication by 1+e is a linear involution after pullback.
const dual=(a,b)=>((a&1)*(b&1))|((((a&1)*(b>>1))^((b&1)*(a>>1)))<<1);
for(let x=0;x<4;x++){
 if(dual(3,dual(3,x))!==x||dual(x,x)!==(x&1))throw Error("pullback-linear unit");
 count++;
}
console.log(count+" finite comparison checks and the exact cubic-residue control");
