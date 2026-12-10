// CP-071 finite exact checks. All Number arithmetic is bounded by the small listed moduli; BigInt for unbounded powers. No derived-category test.
function check(){
 const ps=[2,3,5,7,11,13], count={fw:0,relativeTransitions:0,relativeUnitPowers:0,chartLifts:0,markedAtlas:0};
 function assert(x,msg){if(!x)throw Error(msg)}
 function mod(x,p){return ((x%p)+p)%p}
 function pow(a,n,m){let x=1;for(;n;n=Math.floor(n/2),a=a*a%m)if(n%2)x=x*a%m;return x}
 function vp(n,p){let v=0;while(n%p===0){n/=p;v++}return v}
 for(const p of ps){
   const P=BigInt(p), delta=a=>(a-a**P)/P;
   for(let a=-12;a<=12;a++)for(let b=-12;b<=12;b++){
     let A=BigInt(a),B=BigInt(b),D=delta(A),E=delta(B);
     assert(delta(A*B)===A**P*E+B**P*D+P*D*E,"FW product");
     assert(delta(A+B)-D-E===(A**P+B**P-(A+B)**P)/P,"FW add");count.fw++;
   }
   for(let e=1;e<=40;e++)for(let r=2;r<=e;r++)if(e%r===0)for(let s=1;s<r;s++)if(r%s===0){
     let d=r/s,n=e/r,ns=e/s,images=new Set;
     for(let z=0;z<p;z++)for(let w=0;w<p;w++)if(mod(n*w,p)===0){
       assert(mod(ns*w,p)===0,"kernel map");images.add(w);
     }
     assert(images.size===(n%p===0?p:1),"H-1 image rank");
     let out=new Set;
     for(let b=0;b<p;b++)out.add(ns%p===0?mod(d*b,p):0);
     assert(out.size===(n%p===0&&d%p!==0?p:1),"H0 rank");
     assert((BigInt(d)*BigInt(p)**BigInt(r-s))%BigInt(p)===0n,"relation reduction");
     count.relativeTransitions++;
   }
   for(let N=1;N<=5&&p**N<=3000;N++){
     let M=p**N,U=[];for(let u=1;u<M;u+=p)U.push(u);
     for(let n=1;n<=40;n++){
       const v=vp(n,p),actual=new Set(U.map(u=>pow(u,n,M)));
       let exp=p===2&&n%2===0?Math.min(N,v+2):Math.min(N,v+1);
       const predicted=U.filter(u=>mod(u-1,p**exp)===0);
       assert(actual.size===predicted.length&&predicted.every(u=>actual.has(u)),"unit power image");
       let kernel=U.filter(u=>pow(u,n,M)===1).length;
       assert(kernel*actual.size===U.length,"kernel/image");
       let k=N===1?1:(p!==2?p**Math.min(v,N-1):n%2?1:2**(1+Math.min(v,Math.max(0,N-2))));
       assert(kernel===k,"unit kernel");count.relativeUnitPowers++;
     }
     for(let r=1;r<=6;r++)for(let s=1;s<=6;s++){
       let left=pow(p,r,M),right=pow(p,p*s,M),exists=U.some(u=>u*right%M===left);
       assert(exists===(Math.min(r,N)===Math.min(p*s,N)),"chart transport");
       count.chartLifts++;
     }
   }
 }
 for(const [p,e] of [[2,5],[3,1],[5,1],[7,1],[17,1],[43,1]]){assert(e%p!==0,"AT1 nonzero log contact");count.markedAtlas++}
 return count;
}
console.log(JSON.stringify(check()));
