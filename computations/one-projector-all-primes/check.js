function auditAllPrime() {
  const q = 14n;
  const words = ["LL","HL","LK","HK","MH","KH","MM","KM"];
  const move = [
    [2,3,8,15,16,27,29,31], [0,3,11,14,19,21,26,29]
  ];
  const gain = [
    [14,7,2,1,1,2,2,2], [2,7,1,14,14,2,1,14]
  ];
  const payingSecondBlock = [
    [0,1,2,3,6,8,12,13,20,21,25,26,27,29,30,31],
    [0,1,2,4,6,7,10,11,12,13,14,19,21,24,25,31]
  ];
  // Pair (x, y) means preferred coefficient x and literal companion coefficient y.
  const overrides = [
    new Map([
      [10,[21936658966017380398392097015867562609462964919969071101845383834581077247683205301708198977119668651n,2n*16129766054363885610709265402276832604965782901047446941297157752937941935868687707728159680886181205674377733n]],
      [20,[1n,-3n]]
    ]),
    new Map([
      [8,[-45066134843410259532265985761384673392955569634664116743656355448068158482480896865272547532866902735n,14n*111370395178095726677030063324842901485033774743702564721249462291712551603505759735126329229129363297060657088938n]],
      [30,[1n,-1n]]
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
    let exponent=0, volSquared=1n;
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
    const ceiling=[1n,612639n][B];
    need(1000000n*volSquared<ceiling*M*M,"original real price comparison failed");
    out.push({pair:patterns,normalizedDet:D.toString(),actualTargetDet:T.toString(),
      expenseRatioFloorBillion:Number(1000000000n*volSquared/(M*M)),
      expenseRatioCeilingMillion:Number(ceiling)});
  }
  need(used.size===64,"wrong original name total");
  return out;
}
console.log(JSON.stringify(auditAllPrime(), null, 2));
