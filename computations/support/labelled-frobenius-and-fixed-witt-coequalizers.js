function replay() {
  const ok = (b, s) => { if (!b) throw new Error(s); };
  const Z = n => Array(n).fill(0n);
  const M = [[0,0],[1,0],[0,1],[2,0],[1,1],[3,0],[2,1],[3,1]];
  const T = [[0,0,0],[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1],[1,1,1]];
  const ring = (ex, limits) => {
    const n = ex.length, at = new Map(ex.map((e,i) => [e.join(","),i]));
    const one = i => { const a=Z(n); a[i]=1n; return a; };
    const add=(a,b)=>a.map((v,i)=>v+b[i]), sub=(a,b)=>a.map((v,i)=>v-b[i]);
    const mul=(a,b)=>{
      const r=Z(n);
      for(let i=0;i<n;i++) for(let j=0;j<n;j++) {
        const e=ex[i].map((x,k)=>x+ex[j][k]);
        if(e.every((x,k)=>x<limits[k])) r[at.get(e.join(","))]+=a[i]*b[j];
      }
      return r;
    };
    const pow=(a,j)=>{let r=one(0); while(j-->0) r=mul(r,a);return r;};
    return {one, add, sub, mul, pow};
  };
  const eq=(x,y)=>x.length===y.length&&x.every((v,i)=>v===y[i]);
  const m=ring(M,[4,2]), t=ring(T,[2,2,2]), [u,v,w]=[1,2,3].map(t.one);
  const p=m.add(m.add(m.one(1),m.one(2)),m.one(4));
  const aaL=t.add(t.add(u,v),t.one(4)), aaR=t.add(t.add(v,w),t.one(6));
  const lift=(a,b,x)=>x.reduce((s,c,i)=>
    t.add(s,t.mul(t.pow(a,M[i][0]),t.pow(b,M[i][1])).map(v=>c*v)),Z(8));
  ok(eq(t.pow(aaL,4),Z(8))&&eq(t.pow(aaR,4),Z(8)),"algebra maps");
  const L=x=>lift(aaL,w,x), R=x=>lift(aaR,u,x);
  const dl=t.sub(u,w), dq=t.sub(t.one(4),t.one(6));
  const doubleEll=x=>2n*x[2]-2n*x[4]-2n*x[6]+x[5]+x[7];
  const delta=M.map((_,i)=>t.sub(L(m.one(i)),R(m.one(i))));
  const predicted=[Z(8),t.add(dl,dq),dl.map(x=>-x),dq.map(x=>2n*x),dq.map(x=>-x),Z(8),Z(8),Z(8)];
  ok(delta.every((x,i)=>eq(x,predicted[i])&&doubleEll(x)===0n),"linear difference table");
  ok(dl[1]===1n&&dq[4]===1n&&dl[4]===0n&&dq[1]===0n,"raw primitive span");
  const J=[dl,dq,t.one(5),t.one(7)];
  const jh=x=>x[0]===0n&&x[2]===0n&&x[1]===-x[3]&&x[4]===-x[6];
  ok(eq(t.mul(v,dl),dq)&&eq(t.mul(u,dl),t.one(5).map(x=>-x))&&
     eq(t.mul(t.one(4),dl),t.one(7).map(x=>-x)),"ideal span generated");
  ok(J.every(x=>[u,v,w].every(y=>jh(t.mul(x,y)))),"ideal closed");
  const tau=[0,3,2,1,6,5,4,7];
  ok(M.every((_,i)=>eq(L(m.one(i)).map((_,j)=>L(m.one(i))[tau[j]]),R(m.one(i)))),"swap");
  const fp=Array.from({length:6},(_,n)=>m.pow(p,n));
  ok(fp.every(x=>eq(L(x),R(x)))&&eq(fp[5],Z(8)),"true source composite");
  ok(eq(L(fp[3]),t.one(7).map(x=>6n*x))&&doubleEll(L(fp[3]))===6n&&jh(L(fp[3])),"cubic mark lost");
  ok(doubleEll(t.one(5))===1n&&doubleEll(t.one(7))===1n&&
     eq(L(m.one(6)),t.one(7).map(x=>2n*x)),"added generator launders digit");
  const det=A=>{
    if(A.length===1)return A[0][0];
    return A[0].reduce((s,a,i)=>s+(i%2?-1n:1n)*a*det(A.slice(1).map(z=>z.filter((_,j)=>j!==i))),0n);
  };
  const E=fp.slice(0,5).concat([m.one(6)]);
  const pivot=[0,1,3,5,7,6], minor=det(pivot.map(i=>E.map(x=>x[i])));
  ok(minor===4n&&E.every(x=>x[1]===x[2]&&x[4]===x[1]+2n*x[3]),"honest equalizer basis");
  let capChecks=0;
  for(let h=1;h<=8;h++) {
    const q=3n**BigInt(h), rem=x=>(x%q+q)%q;
    ok([delta[2][1],delta[4][4],minor].every(x=>rem(x)%3n!==0n),"split modulo cap");
    ok((rem(doubleEll(L(fp[3])))!==0n)===(h>1),"visible cubic digit depth");
    ok(rem(doubleEll(t.one(5)))===1n,"failed mark descent at each cap");
    capChecks++;
  }

  const mod5=x=>(x%5+5)%5;
  const fact=Z(4);
  [-3n,1n].forEach((a,i)=>[4n,3n,1n].forEach((b,j)=>fact[i+j]+=a*b));
  ok(fact.every((x,i)=>mod5(Number(x))===[3,0,0,1][i]),"mod5 factorization");
  const F25=Array.from({length:25},(_,i)=>[i%5,Math.floor(i/5)]);
  const fm=([a,b],[c,d])=>[mod5(a*c-4*b*d),mod5(a*d+b*c-3*b*d)];
  const feq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const fpow=(a,j)=>{let r=[1,0];while(j-->0)r=fm(r,a);return r;};
  ok(![0,1,2,3,4].some(x=>mod5(x*x+3*x+4)===0),"quadratic irreducible");
  ok(F25.filter(x=>feq(fpow(x,5),x)).length===5&&F25.every(x=>feq(fpow(x,25),x)),"F25 Frobenius");
  ok([0,1,2,3,4].filter(x=>mod5(x*x+1)===0).length===2&&
     [0,1,2,3,4].filter(x=>mod5(x*x-6)===0).length===2,"p5 splits both quadratic factors");
  const P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  const mult=(a,b)=>b.map(i=>a[i]);
  const inv=a=>[0,1,2].map(i=>a.indexOf(i));
  const id=P[0], tr=P[1], sign=[0,1], G=P.flatMap(g=>sign.flatMap(i=>sign.map(j=>[g,i,j])));
  const key=([g,i,j])=>g.join("")+":"+i+j;
  const times=([g,i,j],[k,l,m])=>[mult(g,k),i^l,j^m];
  const inverse=([g,i,j])=>[inv(g),i,j];
  const c=[tr,0,0], cBad=[id,0,1], unit=[id,0,0];
  const seen=new Set(), primes=[];
  for(const g of G) if(!seen.has(key(g))){
    seen.add(key(g)); seen.add(key(times(g,c)));
    primes.push(times(times(g,c),inverse(g)));
  }
  ok(G.length===24&&seen.size===24&&primes.length===12,"prime cosets");
  const fixed=(c,j)=>primes.filter(x=>key(j%2?x:unit)===key(c)).length;
  ok(fixed(c,1)===4&&fixed(cBad,1)===0&&fixed(unit,2)===12,"labelled coefficients");
  ok(new Set(primes.map(key)).size===3&&
     key(times(cBad,cBad))===key(unit)&&key(times(c,c))===key(unit),"noncentral action and equal order");
  let primeChecks=0;
  for(let j=1;j<=6;j++)for(let n=1;n<=6;n++)for(const g of G){
    const norm=2*n*fixed(g,j);
    const expected=j%2?(primes.some(x=>key(x)===key(g))?8*n:0):(key(g)===key(unit)?24*n:0);
    ok(norm===expected,"labelled coequalizer lengths");
    primeChecks++;
  }
  return {cubicLinearRank:2, cubicIdealRank:4, cubicEqualizerRank:6,
    cubicBasisMinor:String(minor), ellOfCubic:"3", cubicCapChecks:capChecks,
    fieldDegree:24, residueDegree:2, labelledPrimes:12, goodSurvivors:4,
    badSurvivors:0, distinctFrobenii:3, primeCosetLengthChecks:primeChecks};
}

console.log(JSON.stringify(replay()));
