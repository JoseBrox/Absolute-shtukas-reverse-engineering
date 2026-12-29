"use strict";
const eq=(a,b)=>{if(a!==b) throw Error(`${a} != ${b}`);};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
const val=(x,p)=>{if(!x) throw Error("nonzero only");let n=0;for(;x%p===0n;x/=p)n++;return n;};
const mod=(a,p)=>(a%p+p)%p;
const vpi=(a,b)=>val(a*a+b*b,2n);
eq(vpi(6n,-6n),3);eq(vpi(4n,0n),4);
eq(vpi(14n,-14n)-vpi(4n,0n),-1);
for(let h=1n;h<=8n;h++) {
 const z=7n+2n*7n**h;
 eq(mod(z,4n),1n);eq(mod(z-7n,7n**h),0n);
}
eq(7n+2n*7n**4n,4809n);eq((4809n+7n)/4n,1204n);
const p4=2401n, oldx=44n*343n,newx=16n*343n;
eq(mod(oldx-newx,p4),0n);eq(mod(oldx-newx,4n),0n);
for(const x of [oldx,newx]){eq(mod(4n*x,p4),343n);eq(val(x,7n),3);}
eq(Math.min(3,val(oldx,2n)),2);eq(Math.min(3,val(newx,2n)),3);
const runs=[];
for(let s=2n;s<=7n;s++)for(const p of [17n,47n,101n,1009n]){
 const M=2n**s*p4,x0=2n*343n;
 let j=1n;for(;j<p&&mod(x0+j*M,p)!==0n;j++);
 if(j>=p)throw Error("no residue");
 const x1=x0+j*M,C=M*p*(p+1n);
 if(!(0n<x0&&x0<x1&&x1<C))throw Error("sign");
 eq(mod(x1-x0,M),0n);eq(mod((C-x1)-(C-x0),M),0n);
 const g0=gcd(x0,C),g1=gcd(x1,C);
 eq(g0,x0);eq(val(g0,p),0);eq(val(g1,p),1);
 for(const g of [g0,g1]){eq(val(g,2n),1);eq(val(g,7n),3);}
 eq(mod(4n*x0,p4),343n);eq(mod(4n*x1,p4),343n);
 runs.push([String(p),String(s),String(j)]);
}

// One nonzero fixed-prime test, with all lengths in units of 1/7.
// Low and high intervals have lengths 1/7 and 1; target length 7.
const prime7=1,lowInner7=2,highInner7=8,mass7=9;
eq(prime7+mass7,lowInner7+highInner7);
for(let a=0;a<7;a++)for(let b=0;b<7;b++){
 let r=1,t=0;
 for(let k=0;k<7;k++) [r,t]=[Number(mod(BigInt(r*a-t*b),7n)),Number(mod(BigInt(r*b+t*a),7n))];
 eq(r,a);eq(t,(7-b)%7);
}
console.log(JSON.stringify({dyadicOrders:[2,4],gaussianDyadicObstruction:[3,4],heldOutPrimeCases:runs.length,sourcePrime:'1/7',sourceProfileMass:'9/7'}));
