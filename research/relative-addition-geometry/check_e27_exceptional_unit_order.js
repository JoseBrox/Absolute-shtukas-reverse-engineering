// CP-E27: exact unit-order and coefficient-boundary tests for the actual unsplit thick exceptional chart.
// This is an arithmetic check of the proof, not an evaluation of syntomic stacks.
function check() {
  const ok=(x,m)=>{if(!x)throw Error(m||"check")};
  const vp=(x,p)=>{let n=0;if(!x)return Infinity;while(x%p===0n){x/=p;n++}return n};
  const minval=(p,n,v,s)=>Math.min(...Array.from({length:s+1},(_,i)=>p**n*(s-i)+v*p**i));
  let exact=0,table=[];
  for(let n of [1,2])for(let v of [1,5,2]){
    const p=5,M=p**n,L=M*v;
    let s=0;while(minval(p,n,v,s)<L)s++;
    for(let t=0;t<=s;t++){
      const N=p**t;
      let C=1n,min=Infinity;
      for(let j=1;j<=N;j++){
        C=C*BigInt(N-j+1)/BigInt(j);
        let b=vp(C,5n);
        ok(b===t-vp(BigInt(j),5n),"binomial valuation");
        min=Math.min(min,M*b+v*j);exact++;
      }
      ok(min===minval(p,n,v,t),"exact minimum");
      ok((min>=L)===(t>=s),"minimal order");
    }
    const h=Math.max(0,s-n),rawHodgeExponent=M*h+v-1;
    const projectedNonzero=(h<n&&v%5!==0&&rawHodgeExponent<M*Math.min(n,v));
    table.push({M,v,orderExponent:s,swapClearing:h,projectedNonzero});
  }
  let general=0;
  for(let p of [3,5,7,11])for(let n=1;n<=4;n++)for(let v=1;v<=20;v++){
    const M=p**n,L=M*v;
    let s=0;
    while(minval(p,n,v,s)<L){s++;ok(s<100)}
    ok(minval(p,n,v,s)>=L&&(s===0||minval(p,n,v,s-1)<L),"minimum");
    // Monotonicity and the scalar multiple needed for U^(p^h) to be M-torsion.
    for(let h=0;h<=Math.max(0,s-n)+1;h++){
      ok((minval(p,n,v,h+n)>=L)===(h>=Math.max(0,s-n)),"clearing");
      general++;
    }
  }
  // Exact elementary finite scalar model for the product-boundary matching path:
  // d(A)=M a, d(B)=M b implies d(AB)=M(aB+Ab) modulo M^2.
  // This tests the coefficient identity, not syntomic cohomology.
  let productChecks=0;
  for(let M of [5,25])for(let A=-3;A<=3;A++)for(let B=-3;B<=3;B++)
    for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){
      let m=BigInt(M),aa=BigInt(A),bb=BigInt(B),da=m*BigInt(a),db=m*BigInt(b);
      ok((da*bb+aa*db-m*(BigInt(a)*bb+aa*BigInt(b)))%(m*m)===0n);
      productChecks++;
    }
  return {table,exactBinomialChecks:exact,generalClearingChecks:general,productBoundaryArithmeticChecks:productChecks}
}
console.log(JSON.stringify(check(),null,2));
