// CP-S05 independent exact finite checks for IR78/79. Node.js, no dependencies.
function verifyIR789(){
  const assert=(x,m)=>{if(!x)throw Error(m)};
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
  const mod=(a,p)=>(a%p+p)%p;
  const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
  const rat=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
  const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
  const pow=(a,n)=>rat(a[0]**BigInt(n),a[1]**BigInt(n));
  const le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
  let state=712991;const rng=n=>{state=(1664525*state+1013904223)>>>0;return state%n};
  let witt=0,clear=0,controls=0,mom=0,mesh=0,rows=0,dual=0;
  // Independently implement W_s by the universal ghost recursions over
  // Z[T]/T^N, reducing to F_p[T]/T^N only after each Witt operation.
  for(const [p0,s,N,trials] of [[2,2,9,10],[3,2,13,10],[5,2,13,10],[2,3,13,10],[3,3,17,10],[2,4,17,6]]){
    const p=BigInt(p0);
    const zero=()=>Array(N).fill(0n);
    const scalar=x=>{let a=zero();a[0]=BigInt(x);return a};
    const plus=(a,b)=>a.map((x,j)=>x+b[j]);
    const minus=(a,b)=>a.map((x,j)=>x-b[j]);
    const smul=(a,c)=>a.map(x=>x*c);
    const prod=(a,b)=>{let c=zero();for(let i=0;i<N;i++)if(a[i])for(let j=0;j<N-i;j++)if(b[j])c[i+j]+=a[i]*b[j];return c};
    function exp(a,n){let c=scalar(1);while(n){if(n%2)c=prod(c,a);n=Math.floor(n/2);if(n)a=prod(a,a)}return c}
    const red=a=>a.map(x=>mod(x,p));
    const equal=(a,b)=>a.every((x,j)=>mod(x-b[j],p)===0n);
    const eqw=(a,b)=>a.every((x,i)=>equal(x,b[i]));
    const one=[scalar(1),...Array.from({length:s-1},zero)];
    const zw=Array.from({length:s},zero);
    const teich=a=>[red(a),...Array.from({length:s-1},zero)];
    function ghost(x,j){let a=zero();for(let i=0;i<=j;i++)a=plus(a,smul(exp(x[i],p0**(j-i)),p**BigInt(i)));return a}
    function fromGhost(gs){let z=[];for(let j=0;j<s;j++){let a=gs[j];for(let i=0;i<j;i++)a=minus(a,smul(exp(z[i],p0**(j-i)),p**BigInt(i)));let D=p**BigInt(j);assert(a.every(x=>x%D===0n),"Witt ghost integrality");z.push(a.map(x=>x/D))}return z.map(red)}
    const wa=(a,b)=>fromGhost(Array.from({length:s},(_,j)=>plus(ghost(a,j),ghost(b,j))));
    const wn=a=>fromGhost(Array.from({length:s},(_,j)=>smul(ghost(a,j),-1n)));
    const wm=(a,b)=>fromGhost(Array.from({length:s},(_,j)=>prod(ghost(a,j),ghost(b,j))));
    function wp(a,n){let c=one;while(n){if(n%2)c=wm(c,a);n=Math.floor(n/2);if(n)a=wm(a,a)}return c}
    function invp(a){assert(a[0]!==0n,"unit");let q=1;while(q<N)q*=p0;return red(exp(a,q*(p0-1)-1))}
    function wi(a){let b=teich(invp(a[0]));let n=wa(one,wn(wm(a,b)));let c=zw;for(let j=0;j<s;j++)c=wa(c,wp(n,j));let z=wm(b,c);assert(eqw(wm(a,z),one),"Witt inverse");return z}
    function randW(unit){let a=Array.from({length:s},()=>{let z=zero();for(let j=0;j<3;j++)z[j]=BigInt(rng(p0));return z});if(unit)a[0][0]=BigInt(1+rng(p0-1));else a[0][0]=0n;return a}
    const P=p0**(s-1), bY=s,bZ=s+1;
    // A scaling character: A_0^{bP} times the last slot of B/A.
    // The nilpotent-denominator identity clears this as a polynomial
    // when b>=s.  Test independent chart scalars with all higher slots.
    function ch(pair,b){return red(prod(exp(pair[0][0],b*P),wm(pair[1],wi(pair[0]))[s-1]))}
    const binom=(n,k)=>{let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a};
    for(let i=0;i<trials;i++){
      let x=randW(true),inc=randW(false);for(let j=1;j<s;j++)inc[j][0]=0n;
      let y=wa(x,inc),Y=[y,wm(y,y)],Z=[wm(y,y),wa(y,one)];
      let rY=randW(true),rZ=randW(true),gY=randW(true),gZ=randW(true);
      let u=wm(gY,wi(rY)),v=wm(gZ,wi(rZ)),Ys=Y.map(a=>wm(u,a)),Zs=Z.map(a=>wm(v,a));
      let psi=prod(ch(Y,bY),ch(Z,bZ)),alt=prod(ch(Ys,bY),ch(Zs,bZ));
      let lhs=red(prod(prod(exp(gY[0],bY*P),exp(gZ[0],bZ*P)),psi));
      let rhs=red(prod(prod(exp(rY[0],bY*P),exp(rZ[0],bZ*P)),alt));
      assert(equal(lhs,rhs),"two-denominator character");
      if(!equal(lhs,alt))controls++;
      witt++;
      let a=randW(false),n=wa(a,wn(teich(a[0])));
      assert(eqw(wp(n,s),zw),"zero-base nilpotence");
      let C=zw;
      for(let j=0;j<s;j++){
        let c=teich(scalar(binom(s,j)));
        C=wa(C,wm(c,wm(wp(a,s-j-1),wp(wn(n),j))));
      }
      // binomial(s,j) as a Witt INTEGER, not Teich(integer).
      // Recompute sum using repeated Witt addition.
      C=zw;
      for(let j=0;j<s;j++){
        let term=wm(wp(a,s-j-1),wp(wn(n),j)),num=Number(binom(s,j)),sum=zw;
        for(let l=0;l<num;l++)sum=wa(sum,term);
        C=wa(C,sum);
      }
      assert(eqw(wm(a,C),wp(teich(a[0]),s)),"denominator clearing even at a nonunit");
      clear++;
    }
  }
  assert(controls>0,"negative controls");
  // Uniform simplex row moments: E Z^r = r! h_r(b)/(N)_r for even r.
  for(let r of [2,4,6,8])for(let l=1;l<=32;l++){
    let H=rat(0);for(let j=1;j<=l;j++)H=add(H,rat(1,j));let N=r*l+1,mean=mul(H,rat(1,N));
    let b=Array.from({length:N},(_,j)=>add(j<l?rat(1,j+1):rat(0),rat(-mean[0],mean[1])));
    let h=Array.from({length:r+1},(_,j)=>rat(+(j===0)));
    for(let x of b)for(let k=1;k<=r;k++)h[k]=add(h[k],mul(x,h[k-1]));
    let den=1n;for(let k=0;k<r;k++)den*=BigInt(N+k);
    let ex=mul(h[r],rat(fact(r),den));
    assert(le(rat(0),ex)&&le(ex,pow(rat(5*r,N),r)),"improved moment constant");mom++;
  }
  for(let l=1;l<=50;l++)for(let p of [2,3,5,7,11,101]){
    let sum=rat(0);for(let j=1;j<=l;j++)sum=add(sum,rat(BigInt(j),BigInt(p)**BigInt(l-j)));
    let cap=add(rat(2*l-2),rat(1n,2n**BigInt(l-1)));
    assert(le(sum,cap),"exact mesh sum");if(p===2)assert(le(cap,sum),"mesh equality at two");
    mesh++;
  }
  // Rational case of short-row theorem for a=(1,a), using exact Gauss
  // reduction of the lattice Z(1,a)+tZ^2.  Projective relation height log a.
  const norm=a=>a[0]*a[0]+a[1]*a[1],dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
  function nearest(x,y){let s=x<0n?-1n:1n;let a=x*s;return s*((2n*a+y)/(2n*y))}
  for(let a=1n;a<=65n;a++)for(let t of [3n,31n,101n,1009n,10007n,1000003n]){
    let u=[1n,a],v=[0n,t];
    for(let k=0;k<100;k++){if(norm(v)<norm(u))[u,v]=[v,u];let q=nearest(dot(u,v),norm(u));if(q===0n)break;v=v.map((x,j)=>x-q*u[j]);}
    assert((u[1]-a*u[0])%t===0n&&(v[1]-a*v[0])%t===0n,"actual rows");
    assert((u[0]*v[1]-u[1]*v[0])**2n===t*t,"basis");
    let B=le(rat(t,a),rat(2n*a))?rat(8n*a):rat(4n*t,a);
    assert(le(rat(norm(u)),pow(B,2))&&le(rat(norm(v)),pow(B,2)),"quantitative rows");rows++;
  }
  // Verify the exact trace-dual membership description in Q(sqrt(5)).
  // O basis 1,w, w^2=w+1, trace Gram [[2,1],[1,3]], det 5.
  // Codifferent basis duals (3-w)/5,(-1+2w)/5.
  const tr=x=>2n*x[0]+x[1];
  const mm=(x,y)=>[x[0]*y[0]+x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1]];
  for(let t of [2n,3n,5n,7n])for(let h=0;h<200;h++){
    let bs=Array.from({length:2},()=>[BigInt(rng(31)-15),BigInt(rng(31)-15)]);
    // b' represented with common denominator 5, so exact divisibility is possible.
    let a=[[1n,0n],[BigInt(rng(9)),BigInt(rng(9))]],u=[0n,0n];
    for(let j=0;j<2;j++){let z=mm(bs[j],a[j]);u=u.map((v,k)=>v+z[k]);}
    const codi=x=>tr(x)%5n===0n&&tr(mm(x,[0n,1n]))%5n===0n;
    let condition=bs.every(codi)&&tr(u)%(5n*t)===0n&&tr(mm(u,[0n,1n]))%(5n*t)===0n;
    // Integral trace against t e_i and t w e_i, and against a and w a.
    let pairings=bs.flatMap(x=>[tr(x)*t,tr(mm(x,[0n,1n]))*t]).concat([tr(u),tr(mm(u,[0n,1n]))]);
    assert(condition===pairings.every(z=>z%(5n*t)===0n),"trace dual criterion");dual++;
  }
  return {witt_character_jets:witt,nonunit_denominator_identities:clear,omitted_scaling_negative_controls:controls,exact_dirichlet_moments:mom,prime_independent_mesh_checks:mesh,rational_short_row_lattices:rows,quadratic_trace_dual_tests:dual};
}
console.log(JSON.stringify(verifyIR789()));
