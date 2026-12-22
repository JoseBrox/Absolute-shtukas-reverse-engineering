function auditSparse() {
  const q = 14n;
  const words = ["LL","HL","LK","HK","MH","KH","MM","KM"];
  const move = [[2,8,16,27,29,31], [0,11,14,19,21,26]];
  const gain = [[14,2,1,2,2,2], [2,1,14,14,2,1]];
  const payingSecondBlock = [
    [0,1,2,3,6,8,12,13,20,21,25,26,27,29,30,31],
    [0,1,2,4,6,7,10,11,12,13,14,19,21,24,25,31]
  ];
  // Pair (x, y) means preferred coefficient x and literal companion coefficient y.
  const overrides = [
    new Map([
      [3,[-240164091741317932006145846296738545431664350502302005229129297253670889294337884421700809563288398544143n,7n*(-12448293755018141187113886568299115676437652338352834625832346626252316850776906285109404942366483038714534929n)]],
      [10,[1n,2n]]
    ]),
    new Map([
      [2,[18792613495317380055402395272572363519516786078836024757738597159959006062309138624771930000997897933n,2n*10757681616219472855263658600247906307670018179378520845328823731155044855269389107097460418670330761393792407274n]],
      [30,[3n,1n]]
    ])
  ];
  const abs = a => a < 0n ? -a : a;
  const need = (condition, label) => {if (!condition) throw Error(label);};
  const bits = n => Array.from({length:n}, (_,i) => i);
  const bit = (s,j) => (s >> j)&1;
  const tp = (v,w) => v.flatMap(x => w.map(y => x*y));
  function letter(s,z) {
    if (z==="L") return [1n,0n];
    if (z==="M") return [0n,1n];
    if (z==="H") return [7n,2n];
    return [2n,7n*(s ? -4441n : 1n)];
  }
  function plain(w,s) {
    return tp(letter(s,w[0]),letter(1-s,w[1]));
  }
  const low = w => [...w].filter(z=>z==="L" || z==="M").length;
  function markedNumerator(w,s) {
    let [a,c,d,e] = plain(w,s);
    // For B undo the physical transposition before using its printed target basis.
    if (s) [c,d] = [d,c];
    const v = s ? [a-28n*c-14n*d,98n*c,28n*d,14n*e]
                : [14n*a,14n*c-4n*e,14n*d-7n*e,14n*e];
    return v.map(t => t*q**BigInt(low(w)));
  }
  function coeff(ws,s){return ws.reduce((x,w,j)=>tp(x,plain(w,bit(s,j))),[1n]);}
  function targetNumerator(ws,s){
    return ws.reduce((x,w,j)=>tp(x,markedNumerator(w,bit(s,j))),[1n]);
  }
  // With columns entered as rows, Bareiss computes the same determinant.
  function det(M) {
    const A=M.map(v=>v.slice()), n=A.length;
    let prev=1n,sign=1n;
    for(let i=0;i<n-1;i++){
      if(!A[i][i]){
        const j=A.findIndex((v,k)=>k>i && v[i]!==0n);
        if(j<0) return 0n;
        [A[i],A[j]]=[A[j],A[i]]; sign=-sign;
      }
      const z=A[i][i];
      for(let j=i+1;j<n;j++){
        for(let k=i+1;k<n;k++){
          const v=z*A[j][k]-A[j][i]*A[i][k];
          need(v%prev===0n,"Bareiss exact division");
          A[j][k]=v/prev;
        }
        A[j][i]=0n;
      }
      prev=z;
    }
    return sign*A[n-1][n-1];
  }
  const used=new Set(), out=[];
  for(let B=0;B<2;B++){
    const patterns=[2*B,2*B+1], graph=[], inTarget=[], paying=[];
    const bAt=new Map(move[B].map((n,i)=>[n,BigInt(gain[B][i])]));
    const otherTurn=new Set(payingSecondBlock[B]);
    let exponent=0, volSquared=1n, mixed=0;
    for(const s of patterns) for(const g of bits(4)) for(const r of bits(4)){
      let c=r^(3^s);
      if((g===s || g===(s^3)) && (bit(c,0)^bit(c,1))) c^=3;
      const ws=bits(2).map(j=>words[4*bit(g,j)+2*bit(r,j)+bit(c,j)]);
      const name=ws.join(",");
      need(!used.has(name),"original name repeated"); used.add(name);
      const n=graph.length, [x,y]=overrides[B].get(n)??[1n,bAt.get(n)??0n];
      const p=patterns[+otherTurn.has(n)], v=patterns.map(h=>coeff(ws,h));
      exponent+=ws.reduce((a,w)=>a+low(w),0);
      volSquared*=x*x+y*y;
      if(x!==0n&&y!==0n) mixed++;
      inTarget.push(patterns.flatMap(h=>targetNumerator(ws,h).map(t=>{
        const z=t*(h===s?x:y), d=q**4n;
        need(z%d===0n,"not in the actual raw target");
        return z/d;
      })));
      graph.push(v.flatMap((u,i)=>u.map(z=>z*(patterns[i]===s?x:y))));
      paying.push(v.flatMap((x,i)=>x.map(z=>patterns[i]===p?z:0n)));
    }
    need(graph.length===32 && exponent===64,"wrong block size or true q scaling");
    const D=det(graph), T=det(inTarget), M=abs(det(paying));
    need(D===1n && abs(T)===1n,"not an exact unit determinant");
    need(mixed===8,"wrong sparsity");
    const ceiling=[2n,60n][B];
    need(1000000000n*volSquared<ceiling*M*M,"original real price comparison failed");
    out.push({pair:patterns,normalizedDet:D.toString(),actualTargetDet:T.toString(),
      expenseRatioFloorBillion:Number(1000000000n*volSquared/(M*M)),
      expenseRatioCeilingBillion:Number(ceiling),mixed});
  }
  need(used.size===64,"wrong original name total");
  const p=2221n, mod=x=>(x%p+p)%p;
  const grade=[
    {LL:[1,1],LK:[0,0],MM:[0,0],MH:[1,-1],HL:[0,0],HK:[-1,-1],KM:[-1,1],KH:[0,0]},
    {LL:[0,0],LK:[1,-1],MM:[1,1],MH:[0,0],HL:[-1,1],HK:[0,0],KM:[0,0],KH:[-1,-1]}
  ];
  function rank(A) {
    A=A.map(a=>a.map(mod));let r=0;
    for(let j=0;j<A[0].length;j++){
      const i=A.findIndex((a,k)=>k>=r && a[j]!==0n);
      if(i<0)continue;
      [A[r],A[i]]=[A[i],A[r]];
      const x=A[r][j];
      for(let k=r+1;k<A.length;k++)if(A[k][j]!==0n){
        const y=A[k][j];
        for(let l=j;l<A[0].length;l++)A[k][l]=mod(x*A[k][l]-y*A[r][l]);
      }
      r++;
    }
    return r;
  }
  const adjacentUnionRanks=bits(4).map(s=>{
    const G=words.flatMap(a=>words.filter(b=>grade[bit(s,0)][a].every((v,k)=>
       v+grade[bit(s,1)][b][k]===0)).map(b=>coeff([a,b],s)));
    need(G.length===20&&rank(G)===12,"native zero-surplus union rank");
    return rank(G);
  });
  return {out,adjacentUnionRanks};
}
console.log(JSON.stringify(auditSparse(), null, 2));
