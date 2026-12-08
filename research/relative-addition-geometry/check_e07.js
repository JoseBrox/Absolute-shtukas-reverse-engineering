// E07 exact modular/model checks only; no Galois or prismatic cohomology computed.
function run(){
 const cnt={powerMinor:0,iterationMinor:0,normalizedBridge:0,topIndex:0,relativeFinite:0,symbolFactors:0};
 const mod=(a,M)=>(a%M+M)%M;
 const ass=(x,s)=>{if(!x)throw Error(s)};
 function inv(a,M){let x=mod(a,M),y=M,r=1n,s=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[r,s]=[s,r-q*s]}ass(x===1n,"inverse");return mod(r,M)}
 function pow(a,n,M){a=mod(a,M);let r=1n;while(n){if(n%2n)r=r*a%M;n/=2n;a=a*a%M}return r}
 function vp(a,p){if(!a)return Infinity;let r=0;while(a%p===0n){a/=p;r++}return r}
 function det(A,M){if(A.length===1)return mod(A[0][0],M);let r=0n;for(let j=0;j<A.length;j++)r+=BigInt(j%2?-1:1)*A[0][j]*det(A.slice(1).map(row=>row.filter((_,k)=>k!==j)),M);return mod(r,M)}
 function sigma(n){let a=0n;for(let j=1;j<=n;j++)if(n%j===0)a+=BigInt(j)**5n;return a}
 const gamma=[1n,-8n,48n,-192n,384n],lamb=[-24n,-12n,-6n,-3n,-3n]; // lambda_4 is -3/2, implemented below
 function leadseries(p,d0,u0,n0,j,prec,even){
    const M=p**BigInt(prec),dm=BigInt(d0)*p**BigInt(n0)*(even?2n:1n),unitPow=p**BigInt(n0)*(even?2n:1n);
    let s=0n;
    for(let n=1;n<=prec+40;n++){
      if(!even&&n%2===0)continue;
      let a=0,m=n;
      if(even)while(m%2===0){a++;m/=2}
      const coeff=even?2n**BigInt(a*(4-j))*sigma(m):sigma(n);
      const den=BigInt(even?m:n)**BigInt(j+1),v=vp(den,p), exponent=dm*BigInt(n-1)-BigInt(v);
      ass(exponent>=0n,"negative normalized exponent");
      if(exponent>=BigInt(prec))continue;
      s=mod(s+coeff*pow(p,exponent,M)*pow(u0,unitPow*BigInt(n-1),M)*inv(den/p**BigInt(v),M),M);
    }
    return s
 }
 for(const p of [7n,11n,13n,17n,19n,23n])for(let d=1;d<=4;d++)for(let unit of [1n,2n,3n]){
   const prec=13,M=p**BigInt(prec);
   const C=p**5n*2n; 
   const lam=j=>j<4?lamb[j]:mod(-3n*inv(2n,M),M);
   const X=[],Zan=[],H=[];
   for(let n=0;n<=4;n++){
     const tm=mod(pow(p,BigInt(d)*p**BigInt(n),M)*pow(unit,p**BigInt(n),M),M);
     const Xn=[],Zn=[],Hn=[];
     for(let j=0;j<=4;j++){
       const f=mod(-16n*gamma[j]*leadseries(p,d,unit,n,j,prec,false),M);
       const g=mod(-16n*gamma[j]*lam(j)*leadseries(p,d,unit,n,j,prec,true),M);
       const m=p**BigInt(n*(4-j));
       Xn.push(mod(m*f,M));Zn.push(mod(m*g,M));
       Hn.push(mod(m*(f-BigInt(n+1)*(tm*tm*g+(j===4?C:0n))),M));
     } X.push(Xn);Zan.push(Zn);H.push(Hn);
   }
   const A4=Array.from({length:4},(_,j)=>[X[0][j],Zan[0][j],X[1][j],Zan[1][j]]);
   ass(vp(det(A4,M),p)===3,"rank-four minor");cnt.powerMinor++;
   const A5=Array.from({length:5},(_,j)=>H.map(v=>v[j]));
   ass(vp(det(A5,M),p)===10,"iteration minor");cnt.iterationMinor++;
   // D/t^2 = (t^(2p-2) normalized powered even) - normalized current even.
   const t=mod(pow(p,BigInt(d),M)*unit,M),ratio=pow(t,2n*p-2n,M);
   const D=Zan[1].map((x,j)=>mod(ratio*x-Zan[0][j],M));
   const Zs=Zan[1].map((x,j)=>mod(pow(t,2n*p,M)*x+(j===4?C:0n),M));
   const R3=[0,1,2].map(j=>[H[0][j],H[1][j],D[j]]);
   ass(vp(det(R3,M),p)===2,"three-relation minor");cnt.normalizedBridge++;
   const R4=[0,1,2,4].map(j=>[H[0][j],H[1][j],D[j],Zs[j]]);
   ass(vp(det(R4,M),p)===7,"nonzero primitive bottom quotient minor");cnt.normalizedBridge++;
 }
 for(let d=1;d<=20;d++)for(let A=1;A<=8;A++){
   let x=0,y=0,z=0;
   for(let j=0;j<=4;j++){x+=d+A*(5-j)-1;y+=2*d+A*(5-j)-1;for(let l=0;l<=4-j;l++)z+=2*d+A*(5-j)-1-l;}
   ass(x+y===15*d+30*A-10&&y===10*d+15*A-5&&z===30*d+55*A-35,"translation indices");cnt.topIndex++;
 }
 for(let p of [2n,3n,5n,7n])for(let n=1;n<=4;n++)for(let l=0;l<=n+1;l++){
    const m=p**BigInt(n),v=p**BigInt(l),g=p**BigInt(Math.min(n,l)),ord=m/g;
    ass(mod(ord*v,m)===0n,"relative boundary order");
    if(ord>1n)ass(mod((ord/p)*v,m)!==0n,"minimal relative boundary order");
    cnt.relativeFinite++;
 }
 for(let p of [2n,3n,5n])for(let n=1;n<=3;n++){
   const M=p**BigInt(n);for(let z=0n;z<M&&z<7n;z+=p)for(let a=0n;a<7n;a++){
      const f=mod(1n+z*a,M),a2=mod((a-1n)*inv(1n+z,M),M);
      ass(mod((1n+z)*(1n+z*a2),M)===f,"local unit factorization");cnt.symbolFactors++;
   }
 }
 return cnt
}
console.log(JSON.stringify(run()));

function supportChecks(){
 let c=0, rows=[];
 function r(h,j){let x=1;for(let i=0;i<j;i++)x=Math.min(h+1+x,2*x);return x}
 for(let h=1;h<=64;h++){
   let n=0;while(r(h,n)<24)n++;
   if(h>=7&&n>5)throw Error("large h recurrence");
   for(let k=4;k<=40;k+=2){
     const torsionAlpha=Math.max(0,Math.min(n,h+1)-2);
     const loss=h<=k?0:Math.max(0,torsionAlpha-(k-1));
     if(loss>(k===4&&[5,6].includes(h)?1:0))throw Error("bound");
     c++;
   }
   if(h<=8)rows.push({h,r4:r(h,4),r5:r(h,5),r6:r(h,6),n})
 }
 return {checks:c,rows}
}
console.log(JSON.stringify(supportChecks()));

function exactSupport(){
 let binomial=0,formalGroup=0,weight=0;
 for(let h=1;h<=12;h++){
   const n=2**h;let b=1n;
   for(let j=1;j<n;j++){b=b*BigInt(n-j+1)/BigInt(j);if(b%2n!==0n)throw Error("binomial parity");binomial++}
   if(h>=5&&n<24)throw Error("theta thickening");
   for(let k=4;k<=40;k+=2){
     const loss=h<=k?0:Math.max(0,3-(k-1));if(loss!==0)throw Error("weight factor");weight++;
   }
 }
 // The mod-2 composition of a zero-constant series of order >=2
 // has order >=2^h; truncated exact GF(2) polynomial models.
 const mul=(a,b)=>{let r=0n;for(let i=0n;i<64n;i++)if((b>>i)&1n)r^=(a<<i);return r&((1n<<64n)-1n)};
 const comp=(a,b)=>{let r=0n,x=1n;for(let i=0n;i<64n;i++){if((a>>i)&1n)r^=x;x=mul(x,b)}return r};
 for(let a=1n;a<=127n;a++){
   let f=a<<2n,x=2n;
   for(let h=1;h<=6;h++){x=comp(f,x);const m=2**h;if(m===64?x!==0n:(x&((1n<<BigInt(m))-1n))!==0n)throw Error("composition order");formalGroup++}
 }
 return {binomial,formalGroup,weight,total:binomial+formalGroup+weight};
}
console.log(JSON.stringify(exactSupport()));
