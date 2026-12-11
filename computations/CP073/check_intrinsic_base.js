// CP-073. Exact finite regression models, not log-prismatic or Galois-cohomology certificates.
function check() {
  const count={ramifiedTransition:0,uniformizerGauge:0,cyclotomicDifferent:0,markedLimit:0,cechContraction:0,crtBudget:0,roughExamples:0};
  const examples=[];
  const ok=(x,m)=>{if(!x)throw Error(m)};
  const mod=(a,m)=>(a%m+m)%m;
  function vp(a,p){if(a===0n)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
  function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
  function binom(n,j){let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n-i+1)/BigInt(i);return v}
  // Exact polynomial evaluation in Z/p^N[T]/(T^D-p). Unit gauge checks.
  for(const p of [2n,3n,5n,7n])for(let d=1;d<=4;d++)for(let r=1;r<=5;r++){
    const D=d*r,modulus=p**4n;
    const one=Array(D).fill(0n);one[0]=1n;
    const tpow=n=>{let a=Array(D).fill(0n);a[n%D]=mod(p**BigInt(Math.floor(n/D)),modulus);return a};
    const add=(a,b)=>a.map((v,i)=>mod(v+b[i],modulus));
    const scale=(a,s)=>a.map(v=>mod(v*s,modulus));
    const mul=(a,b)=>{const c=Array(D).fill(0n);for(let i=0;i<D;i++)for(let j=0;j<D;j++)c[(i+j)%D]+=a[i]*b[j]*(i+j>=D?p:1n);return c.map(v=>mod(v,modulus))};
    const eq=(a,b)=>a.every((v,i)=>v===b[i]);
    function unitInv(a){let x=add(one,scale(a,-1n)),s=one,q=one;for(let i=1;i<=4*D;i++){q=mul(q,x);s=add(s,q)}ok(eq(mul(a,s),one),"unit inverse");return s}
    for(let a=-2n;a<=2n;a++)for(let b=-2n;b<=2n;b++){
      const S=tpow(r),T=tpow(1);
      const u=add(one,scale(S,a)),v=add(one,scale(T,b));
      const ju=mul(add(one,scale(S,2n*a)),unitInv(u));
      const jv=mul(add(one,scale(T,2n*b)),unitInv(v));
      const j=scale(mul(ju,unitInv(jv)),BigInt(r));
      ok(eq(mul(j,jv),scale(ju,BigInt(r))),"log chain rule");
      ok(ju[0]%p===1n&&jv[0]%p===1n,"gauge is unit");
      count.uniformizerGauge++;
    }
  }
  for(const p of [2n,3n,5n,7n])for(let a=1;a<=5;a++)for(let b=a;b<=6;b++)for(let m=1;m<=a;m++){
    const A=p**BigInt(a),B=p**BigInt(b),P=p**BigInt(m);
    for(const u of [1n,p+1n,2n*p+1n]){
      const j=(B/A)*u;
      for(const x of [0n,1n,P-1n,P/2n]){
        const v=x*(A/P),w=mod(j*v,B);
        ok(w%(B/P)===0n&&mod(w/(B/P),P)===mod(u*x,P),"torsion transition");
        const qa=A/p,qb=B/p;
        ok(mod(j*v,qb)===mod(j*mod(v,qa),qb),"relative quotient");
        count.ramifiedTransition++;
      }
    }
  }
  for(const p of [2,3,5,7,11])for(let n=1;n<=3;n++){
    const q=p**(n-1),D=(p-1)*q, P=BigInt(p);
    const E=Array(D+1).fill(0n);
    for(let j=0;j<p;j++)for(let i=0;i<=j*q;i++)E[i]+=binom(j*q,i);
    ok(E[D]===1n&&vp(E[0],P)===1&&E.slice(0,D).every(c=>c%P===0n),"Eisenstein cyclotomic");
    const G=E.slice(0,D).map((c,i)=>BigInt(i-D)*c);
    const vg=Math.min(...G.map((c,i)=>D*vp(c,P)+i));
    const delta=n*D-q;
    ok(vg===delta+1,"cyclotomic logarithmic different");
    ok(vg-1===n*D-q,"dlog zeta annihilator");
    count.cyclotomicDifferent++;
  }
  for(const p of [2n,3n,5n,7n])for(let n=1;n<=5;n++)for(let e=0;e<=20;e++){
    const N=p**BigInt(n+1),prev=N/p;
    const m=mod(BigInt(e),N);
    ok(mod((N/p)*m,N)===mod(BigInt(e)*(N/p),N),"p^n lift");
    const w=mod(p*m,N);
    ok(w%p===0n&&mod(w/p,p)===BigInt(e)%p,"first coordinate");
    ok(mod(p*m,N)===mod(p*mod(m,prev),N),"transition m -> p m under inclusion");
    count.markedLimit++;
  }
  const key=w=>w.join(",");
  const unit=0, marked=3;
  const h=w=>w.length&&w[0]===unit?w.slice(1):null;
  const face=(w,i)=>w.slice(0,i).concat([unit],w.slice(i));
  for(let n=1;n<=7;n++)for(let pos=0;pos<n;pos++)for(let a=0;a<3**(n-1);a++){
    let j=a,w=[];for(let i=0;i<n;i++)if(i===pos)w.push(marked);else{w.push(j%3);j=Math.floor(j/3)}
    const sum=new Map(),add=(v,k)=>{if(v)sum.set(key(v),(sum.get(key(v))||0)+k)};
    for(let i=0;i<=n;i++)add(h(face(w,i)),i%2?-1:1);
    const hw=h(w);if(hw)for(let i=0;i<n;i++)add(face(hw,i),i%2?-1:1);
    ok(sum.get(key(w))===1&&[...sum].every(([k,v])=>k===key(w)?v===1:v===0),"marked Cech contraction");
    count.cechContraction++;
  }
  function factors(n){let out=[];for(let p=2;p*p<=n;p+=(p===2?1:2))if(n%p===0){let e=0;while(n%p===0){n/=p;e++}out.push([p,e])}if(n>1)out.push([n,1]);return out}
  const distNumer=(n,R)=>{let v=mod(n,R);return 2n*v>R?R-v:v};
  for(let b=2;b<=5000;b+=4){
    const c=b+1,B=factors(b),C=factors(c);
    if([...B,...C].some(([p,e])=>e!==1))continue;
    const R=BigInt(b)*BigInt(c);let s=0n;for(const [p] of B)s-=R/BigInt(p);for(const [p] of C)s+=R/BigInt(p);
    const H=BigInt(c);
    let best=null,actualBest=null;
    for(let q=1n;q<=45n;q++)if(gcd(q,R)===1n){
      let z=mod(q*s,R);if(2n*z>R)z-=R;
      const d=distNumer(q*s,R);
      const upper=q*R>H*d?q*R:H*d;
      const actualQ=q/gcd(q,z),actualNumer=z/gcd(q,z);
      const actual=actualQ*R>H*(actualNumer<0n?-actualNumer:actualNumer)?actualQ*R:H*(actualNumer<0n?-actualNumer:actualNumer);
      ok(actual<=upper,"denominator cancellation");
      ok(mod(z-q*s,R)===0n,"residue lift");
      if(best===null||upper<best)best=upper;
      if(actualBest===null||actual<actualBest)actualBest=actual;
      count.crtBudget++;
    }
    ok(best===actualBest,"bounded global minimizer formula");
    const odd=[...B,...C].filter(([p])=>p!==2).map(([p])=>p),z=Math.min(...odd);
    if(z>=11&&examples.length<12){examples.push({b,c,minOddPrime:z,centeredCRT:String(distNumer(s,R)),R:String(R),budgetExpNumer:String(best),budgetExpDen:String(R)});count.roughExamples++}
  }
  return {count,examples,total:Object.values(count).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(check(),null,2));
