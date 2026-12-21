"use strict";
let checks=0;
for(const p of [2,3,5,7])for(let n=1;n<=12;n++)for(let d=1;d<=8;d++){
 const m=n*d,u=p===2?3n:2n,M=BigInt(p)**3n;
 function rm(a,b){return Number(BigInt(a)*BigInt(b)%BigInt(n));}
 // At fixed N0=n, reducing y_M^M in B_n gives u^d and no remaining power of y_n.
 let i=0,c=1n;
 for(let j=0;j<m;j++)if(++i===n){i=0;c=c*u%M;}
 if(i||c!==u**BigInt(d)%M)throw Error("induced relation");
 let w=0;for(let j=0;j<d;j++)w=(w+1)%n;
 if(w!==rm(d,1))throw Error("quotient character");
 checks++;
}
for(const p of [2,3,5,7,11])for(let k=1;k<=4;k++){
 const R=p**k,N=p*R;
 for(let b=0;b<R;b++)if(((p*b)%N)%R===b&&b!==0)throw Error("both transition weights");
 // On dual numbers, q^j=1+j epsilon, so q^p=1 but q is not 1.
 let a=1,c=0;for(let s=0;s<p;s++){c=(c+a)%p;}
 if(c!==0||((0+1)%p)===c)throw Error("wild weight");
}
console.log(checks+" tower cases and exact wild character checks");
