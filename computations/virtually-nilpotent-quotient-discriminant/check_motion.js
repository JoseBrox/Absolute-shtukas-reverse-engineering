// Focused finite-group replay of CP-S07 (PR #25; contributor JoseBrox).
// Exact coset motion and normalized conductor-term checks; no external packages.
// Source: 4d39ac0a589535681dd117daefca7a4d997e4a9c, Git blob e428665aed985de9eed42d25bb5f2a6b177e079d.
function checkMotion(){
  const assert=(ok,m)=>{if(!ok)throw Error(m)};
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
  return {groups,subgroups,faithfulCosetActions:faithfulActions,pointwiseMotionChecks:pointwise,coprimeMotionChecks:coprime,conductorTermChecks:conductors,details};
}
console.log(JSON.stringify(checkMotion(),null,2));
