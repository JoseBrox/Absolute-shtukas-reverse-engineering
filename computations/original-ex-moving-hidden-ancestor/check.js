"use strict";
const assert = (p) => {if(!p) throw Error("failed check");};
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const f=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];};
const add=(a,b)=>f(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
const neg=a=>[-a[0],a[1]];
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]);
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const lt=(a,b)=>a[0]*b[1]<a[1]*b[0];
const M=[[1,-1,0,0,0,0],[1,0,-1,-1,0,0],[1,0,0,0,1,1]];
const B=(r,s)=>r.reduce((n,x,i)=>n+x*s[i],0);
const gramm=M.map(r=>M.map(s=>B(r,s)));
const det=A=>A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]);
assert(det(gramm)===12&&det(gramm.map((r,i)=>r.map((v,j)=>v+Number(i===j))))===39);
assert(Math.abs(det(M.map(r=>[r[1],r[2],r[4]])))===1);
const [a0,b0,e0,f0,k,s0]=[f(-3),f(4),f(5),f(-7),f(1,16),f(7,9)];
const a=(s,th)=>sub(add(a0,s),th), b=(s,th)=>add(add(b0,s),th);
const cuts=(u,v,th)=>[sub(sub(e0,mul(k,u)),th),neg(add(add(f0,mul(k,u)),th)),a(v,th),neg(b(u,th)),a(s0,th),neg(b(f(1),th))];
const slopes=[f(33,16),f(33,16),f(0),f(3),f(2),f(2)];
let endpointRows=0, containment=0, syntheticTorsionChecks=0, freshVerticalMismatches=0;
for(const ze of [f(-1,15),f(-2,81),f(0),f(1,97),f(1,32)]) {
  const bas=cuts(s0,s0,add(ze,s0));
  let prev=null;
  for(let i=1;i<=9;i++){
    const n=9n*3n**BigInt(i), d=f(1,n), u=add(s0,d), v=add(u,d), th=add(ze,v), row=cuts(u,v,th);
    assert(eq(mul(u,f(n)), f(7n*3n**BigInt(i)+1n))&&eq(mul(v,f(n)), f(7n*3n**BigInt(i)+2n)));
    assert(lt(a(v,th),a(f(8,9),th))&&lt(a(f(8,9),th),b(f(5,9),th))&&lt(b(f(5,9),th),b(s0,th))&&lt(b(s0,th),b(u,th))&&lt(b(u,th),b(f(1),th)));
    containment++;
    row.forEach((v,j)=>{assert(eq(v,sub(bas[j],mul(slopes[j],d))));if(prev)assert(j===2?eq(prev[j],v):lt(prev[j],v));endpointRows++;});
    prev=row;
  }
}
const mod=(a,m)=>(a%m+m)%m;
const vp=(a,p)=>{let r=0;while(a%p===0){a/=p;r++;}return r;};
for(const p of [2,3,5]) {
  for(let b=1;b<=8;b++)for(let d=0;d<=8;d++){
    const g=Number(gcd(BigInt(b),BigInt(d))), len=vp(g,p);
    for(let h=0;h<=4;h++) {
      const q=p**h;
      const x=new Set(), sat=new Set(), psat=new Set();
      for(let z=0;z<q;z++){
        x.add(mod(z*b,q)+q*mod(z*d,q));
        const y=mod(z*(b/g),q), r=mod(z*(d/g),q);
        sat.add(y+q*r);
        psat.add(mod(z*b,q));
      }
      assert(sat.size===q&&sat.size/x.size===p**Math.min(h,len));
      assert(psat.size===q/p**Math.min(h,vp(b,p)));
      assert(Math.min(h,len)+Math.max(0,len-h)===len);
      syntheticTorsionChecks++;
    }
  }
  // P and Q input in the common primitive line span((1,1,p^h,0,0));
  // zero-overlap requires third coordinate actually 0, so vertical slice
  // has zero internal coordinate integrally. Imposing verticality at this cap
  // admits all internal values, a genuinely different synthetic computation.
  for(let h=1;h<=3;h++){
    const q=p**h;
    const fresh=new Set(Array.from({length:q},(_,l)=>l).filter(l=>mod(l*q,q)===0));
    assert(fresh.size===q && fresh.size>1);
    freshVerticalMismatches++;
  }
}
console.log(JSON.stringify({detGram:12,detRegularized:39,containment,endpointRows,syntheticTorsionChecks,freshVerticalMismatches,
  scope:"exact endpoint and synthetic ordinary arithmetic only; no native strictness or valuation measured"},null,2));
