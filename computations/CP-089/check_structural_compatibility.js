// CP089: focused exact checks on the actual structural quotient kernel, refinement and depth chamber.
// This is an integer cyclic-basis model, not a higher-gauge or Lean calculation.
function check() {
  const ok=(x,m)=>{if(!x)throw Error(m)};
  const e=(n,i)=>Array.from({length:n},(_,j)=>BigInt(j===((i%n+n)%n)));
  const add=(a,b)=>a.map((v,i)=>v+b[i]), sub=(a,b)=>a.map((v,i)=>v-b[i]), mul=(a,c)=>a.map(v=>v*c);
  const same=(a,b)=>a.every((v,i)=>v===b[i]), zero=a=>a.every(v=>v===0n);
  const shift=a=>a.map((_,i)=>a[(i-1+a.length)%a.length]);
  function red(a,h){let v=Array(h).fill(0n);a.forEach((x,i)=>v[i%h]+=x);return v}
  function liftJ(a,h){ // coordinates of a in basis T^{i+h}-T^i, 0<=i<G-h
    let G=a.length, v=Array(G-h).fill(0n);
    for(let i=0;i<G-h;i++)v[i]=(i>=h?v[i-h]:0n)-a[i];
    let x=Array(G).fill(0n);
    v.forEach((c,i)=>{x[i+h]+=c;x[i]-=c});ok(same(x,a),"J basis");return v;
  }
  let stats={lowerBasis:0,relativeObservation:0,lowerDifferential:0,kernelRefinement:0,depthEquality:0,broadExamples:[]};
  for(let h of [2,3,5,9,25])for(let k of [2,3,5]){
    let G=h*k, j=Array.from({length:G-h},(_,i)=>sub(e(G,i+h),e(G,i)));
    let IJ=[mul(j[0],BigInt(k)),...j.slice(1).map(x=>sub(x,j[0]))];
    for(let i=0;i<j.length;i++){
      ok(zero(red(j[i],h)),"J -> target zero");
      ok(same(liftJ(j[i],h),e(G-h,i)),"J coordinates");stats.lowerBasis++;
      let x=sub(j[i],shift(j[i])), coeff=liftJ(x,h);
      ok(coeff.reduce((a,b)=>a+b,0n)%BigInt(k)===0n,"IJ observation");
      let coords=[coeff.reduce((a,b)=>a+b,0n)/BigInt(k),...coeff.slice(1)];
      let acc=Array(G).fill(0n);coords.forEach((c,i)=>acc=add(acc,mul(IJ[i],c)));ok(same(acc,x),"d lower in IJ");stats.lowerDifferential++;
      stats.relativeObservation++;
      for(let Q of [2,5]){
        let G1=G*Q,h1=h*Q;
        let phi=x=>{let y=Array(G1).fill(0n);x.forEach((c,j)=>y[Q*j]=c);return y};
        let j1=phi(j[i]);ok(zero(red(j1,h1)),"refine J");
        let p=liftJ(phi(x),h1);ok(p.reduce((a,b)=>a+b,0n)%BigInt(k)===0n,"refine IJ");
        // actual e refinement factor N_Q sends old J into new J
        let ej=Array(G1).fill(0n), y=j1;
        for(let q=0;q<Q;q++){ej=add(ej,y);y=shift(y)}
        ok(zero(red(ej,h1)),"refined Je");stats.kernelRefinement++;
      }
    }
  }
  for(let v=1;v<=40;v++)for(let b=1;b<=40;b++)for(let w=1;w<=40;w++){
    let old=Math.min(v,b,Math.max(w-v,0)),nw=Math.min(v,Math.max(Math.min(b,w)-v,0));
    ok(nw<=old,"residue no increase");
    ok((nw===old)===(w<=v||b>=Math.min(w,2*v)),"exact equality chamber");stats.depthEquality++;
  }
  for(let v of [1,5,2]){
    let M=125,h=5,G=25,N1=2,N2=1,b=M*(N1-N2),w=M*N1,C=b+v*(G-h);
    ok(C<w && 2*b>=w,"nonzero high image/broad");
    let old=Math.min(v,b,w-v),nw=Math.min(v,Math.max(Math.min(b,w)-v,0));
    ok(old===v&&nw===v,"phase residual retention");stats.broadExamples.push({v,C,w,b,old,nw,lowRanks:2*G+1,smallRanks:2*h+3,lostLowerRank:G-h});
  }
  return stats;
}
console.log(JSON.stringify(check(),null,2));
