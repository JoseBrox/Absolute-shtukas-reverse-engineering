// CP-S07: exact scheduling and finite-group checks (Node.js, no packages).
function checkS07(){
  const assert=(ok,m)=>{if(!ok)throw Error(m)};
  const isqrt=n=>{if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y}};
  const ceilSqrt=n=>{const x=isqrt(n);return x*x===n?x:x+1n};
  const ceilLog2=n=>n<=1n?0:(n-1n).toString(2).length;
  let seed=725177;
  function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
  let adaptive=0,steps=0,cyclo=0,levels=0,radical=0;
  // Exact aperture allocation with integer ceilings of square roots.
  for(let l of [0,1,2,3,7,16,64,128])for(let t=0;t<80;t++){
    const E=BigInt(1+rng(10000)),z=Array.from({length:l},(_,i)=>E+BigInt(rng(100000))*(i===0?10n**BigInt(rng(14)):1n));
    const v=z.map(ceilSqrt),S=ceilSqrt(E)+v.reduce((a,b)=>a+b,0n),L=BigInt(l+1);
    // alpha_i/c = (S+L*v_i)/(4 L S)
    const den=4n*L*S;
    let sum=0n;
    for(let i=0;i<l;i++){let num=S+L*v[i];sum+=num;assert(num*4n*L>=den,"aperture floor");assert(z[i]*den<=4n*S*v[i]*num,"weighted budget");steps++}
    assert(sum*2n<=den,"total aperture");adaptive++;
  }
  // Exact multiplicative node inclusion, including growing initial precision.
  for(let cexp of [1,2,5,20,100,300])for(let C of [16n,64n,1024n])
    for(let b of [...Array.from({length:220},(_,j)=>j+2),512,1024,4096,8192]){
      const cinv2=1n<<BigInt(2*cexp);
      const a0=Math.min(b,2*ceilLog2(C*BigInt(b)*cinv2)+6);
      let a=a0,sum=0;
      while(a<b){
        let ap=Math.min(b,Math.floor(3*a/2));assert(ap>a,"cyclotomic growth");
        let r=1n<<BigInt(ap-a);
        assert(C*BigInt(b)*cinv2*r<=BigInt(a)*(1n<<BigInt(a)),"nodes in old cyclotomic ring");
        assert(ap-a<=a/2,"relative degree");
        sum+=a;a=ap;levels++;
      }
      assert(sum<=4*b,"geometric scale sum");cyclo++;
    }
  for(let l of [0,1,2,5,20,80])for(let t=0;t<100;t++){
    let ds=Array.from({length:l},()=>BigInt(2+rng(1000000))),D=ds.reduce((a,b)=>a*b,1n),J=ds.map(ceilLog2);
    // The safe upper bound uses ceil(log2 D), not sum of ceilings.
    assert(J.reduce((a,b)=>a+b+1,0)<=3*ceilLog2(D),"radicand count");
    for(let i=0;i<l;i++){
      let m=BigInt(rng(1000000))%ds[i],u=m,exps=[];
      for(let j=0;j<J[i];j++){let next=(u+1n)/2n;exps.push(2n*next-u);u=next}
      let rec=u*(1n<<BigInt(J[i]));
      for(let j=0;j<exps.length;j++)rec-=exps[j]*(1n<<BigInt(j));
      assert(rec===m,"binary radicand reconstruction");
    }
    radical++;
  }

  const identity=n=>Array.from({length:n},(_,i)=>i);
  const compose=(a,b)=>b.map(x=>a[x]);
  const key=a=>a.join(",");
  function generated(gens,n){
    const e=identity(n),seen=new Map([[key(e),e]]),queue=[e];
    for(let i=0;i<queue.length;i++)for(let g of gens){let x=compose(queue[i],g),k=key(x);if(!seen.has(k)){seen.set(k,x);queue.push(x)}}
    return queue;
  }
  function cyc(n,...cycles){let a=identity(n);for(const c of cycles)for(let i=0;i<c.length;i++)a[c[i]]=c[(i+1)%c.length];return a}
  const groupData=[
    ["S3",3,[cyc(3,[0,1,2]),cyc(3,[0,1])]],
    ["A4",4,[cyc(4,[0,1,2]),cyc(4,[0,1],[2,3])]],
    ["S4",4,[cyc(4,[0,1,2,3]),cyc(4,[0,1])]],
    ["D8",4,[cyc(4,[0,1,2,3]),cyc(4,[1,3])]],
    ["AGL1(5)",5,[identity(5).map(x=>(x+1)%5),identity(5).map(x=>2*x%5)]],
    ["AGL1(7)",7,[identity(7).map(x=>(x+1)%7),identity(7).map(x=>3*x%7)]],
    ["S3xC5",8,[cyc(8,[0,1,2]),cyc(8,[0,1]),cyc(8,[3,4,5,6,7])]],
    ["S3wrC2",6,[cyc(6,[0,1,2]),cyc(6,[0,1]),cyc(6,[0,3],[1,4],[2,5])]],
    ["GL2(3)",9,[[0,1,2,3,4,5,6,7,8].map(x=>(3*(Math.floor(x/3)+x%3)%9)+x%3),[0,1,2,3,4,5,6,7,8].map(x=>3*(x%3)+Math.floor(x/3)),[0,1,2,3,4,5,6,7,8].map(x=>3*((2*Math.floor(x/3))%3)+x%3)]]
  ];
  let groups=0,subgroups=0,faithfulActions=0,pointwise=0,conductors=0,coprime=0;
  const details=[];
  function primes(n){let a=[];for(let p=2;p<=n;p++)if(n%p===0){a.push(p);while(n%p===0)n/=p}return a}
  function pPower(n,p){while(n%p===0)n/=p;return n===1}
  for(const [name,n,gens] of groupData){
    const G=generated(gens,n),N=G.length,idx=new Map(G.map((g,i)=>[key(g),i]));
    const mul=G.map(a=>G.map(b=>idx.get(key(compose(a,b)))));
    const inv=mul.map(row=>row.indexOf(0));
    const ord=G.map((_,g)=>{let x=g,k=1;while(x){x=mul[x][g];k++}return k});
    function close(gs){let seen=new Set([0]),q=[0];for(let i=0;i<q.length;i++)for(let g of gs){let x=mul[q[i]][g];if(!seen.has(x)){seen.add(x);q.push(x)}}return q.sort((a,b)=>a-b)}
    const subs=[[0]],sseen=new Set(["0"]);
    for(let i=0;i<subs.length;i++){
      const H=subs[i],hs=new Set(H);
      for(let g=1;g<N;g++)if(!hs.has(g)){let J=close([...H,g]),k=J.join(",");if(!sseen.has(k)){sseen.add(k);subs.push(J)}}
    }
    const normal=H=>{let s=new Set(H);return H.every(h=>G.every((_,g)=>s.has(mul[mul[g][h]][inv[g]])))};
    function nilpotent(H){
      for(let p of primes(H.length)){let t=H.filter(g=>pPower(ord[g],p)),size=1,m=H.length;while(m%p===0){m/=p;size*=p}if(t.length!==size||close(t).length!==size)return false}
      return true;
    }
    const normals=subs.filter(normal);
    const P=normals.filter(nilpotent).sort((a,b)=>b.length-a.length)[0],M=N/P.length;
    const Pset=new Set(P);
    const cores=primes(N).map(p=>{let Pp=normals.filter(H=>pPower(H.length,p)).sort((a,b)=>b.length-a.length)[0];return {p,Pp:new Set(Pp),Mp:N/Pp.length}});
    let na=0;
    for(let H of subs){
      const hs=new Set(H);
      const fixed=G.map((_,g)=>G.reduce((s,_,x)=>s+Number(hs.has(mul[mul[inv[x]][g]][x])),0));
      if(fixed.some((f,g)=>g!==0&&f===N))continue; // only faithful actions
      faithfulActions++;na++;
      const moved=fixed.map(f=>N-f);
      for(let g=1;g<N;g++){
        if(!Pset.has(g)){assert(moved[g]*2*M*M>=N,"nilpotent-quotient motion");pointwise++}
        for(let {p,Pp,Mp} of cores){
          if(!Pp.has(g)){assert(moved[g]*2*Mp*Mp>=N,"p-core quotient motion");pointwise++}
          if(ord[g]%p!==0){assert(moved[g]*2*Mp>=N,"coprime motion");coprime++}
        }
      }
      // Exact normalized permutation conductor comparison, termwise for any subgroup.
      for(let I of subs){
        const lhs=I.reduce((s,g)=>s+moved[g],0);
        const nonP=I.filter(g=>!Pset.has(g)).length;
        assert(2*M*M*lhs>=N*nonP,"quotient conductor");
        conductors++;
      }
    }
    groups++;subgroups+=subs.length;details.push({name,order:N,subgroups:subs.length,fittingIndex:M,faithfulCosetActions:na});
  }
  return {adaptiveSchedules:adaptive,adaptiveSteps:steps,cyclotomicSchedules:cyclo,largeCyclotomicSteps:levels,radicandRecurrenceCases:radical,groups,subgroups,faithfulCosetActions:faithfulActions,pointwiseMotionChecks:pointwise,coprimeMotionChecks:coprime,conductorTermChecks:conductors,details};
}
console.log(JSON.stringify(checkS07(),null,2));
