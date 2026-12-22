function audit() {
  const q = 14n, ps = [2n, 7n, 2221n, 4409n, 4801n];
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
  const expectResidues = [
    [1,2,514,4228,673], [1,5,1466,2438,3151]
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
    const patterns=[2*B,2*B+1], preferred=[], graph=[], paying=[];
    const bAt=new Map(move[B].map((n,i)=>[n,BigInt(gain[B][i])]));
    const otherTurn=new Set(payingSecondBlock[B]);
    let exponent=0, volSquared=1n;
    for(const s of patterns) for(const g of bits(4)) for(const r of bits(4)){
      let c=r^(3^s);
      if((g===s || g===(s^3)) && (bit(c,0)^bit(c,1))) c^=3;
      const ws=bits(2).map(j=>words[4*bit(g,j)+2*bit(r,j)+bit(c,j)]);
      const name=ws.join(",");
      need(!used.has(name),"original name repeated"); used.add(name);
      const n=graph.length, y=bAt.get(n)??0n;
      const p=patterns[+otherTurn.has(n)], v=patterns.map(h=>coeff(ws,h));
      exponent+=ws.reduce((a,w)=>a+low(w),0);
      volSquared*=1n+y*y;
      for(const h of patterns){
        const scale=h===s?1n:y;
        need(targetNumerator(ws,h).every(x=>x*scale % (q**4n)===0n),"not in the actual raw target");
      }
      preferred.push(v.flatMap((x,i)=>x.map(z=>patterns[i]===s?z:0n)));
      graph.push(v.flatMap((x,i)=>x.map(z=>z*(patterns[i]===s?1n:y))));
      paying.push(v.flatMap((x,i)=>x.map(z=>patterns[i]===p?z:0n)));
    }
    need(graph.length===32 && exponent===64,"wrong block size or true q scaling");
    const P=det(preferred), D=abs(det(graph)), M=abs(det(paying));
    need(P%2n!==0n && P%7n!==0n,"bad preferred normalization");
    const residues=ps.map(p=>Number(D%p));
    need(residues.every((x,j)=>x===expectResidues[B][j] && x!==0),"unexpected or nonunit selected determinant");
    const num=D*D*volSquared, den=M*M;
    need(num<den,"price comparison failed");
    out.push({pair:patterns,residues,sourceVolumeSquared:volSquared.toString(),
      ratioFloorMillion:Number(1000000n*num/den)});
  }
  need(used.size===64,"wrong original name total");
  return out;
}
console.log(JSON.stringify(audit(), null, 2));
