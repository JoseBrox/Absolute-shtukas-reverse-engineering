function replay() {
  const ok=(b,s)=>{if(!b)throw Error(s);};
  const physicalL=n=>Number((4n*BigInt(n)*469n**2n+64n**2n-1n)/(64n**2n));
  const score=(r,k,first,later)=>{
    const seq=[first,...later].filter(p=>p && p[0]===r).map(p=>p[1]);
    return seq.slice(0,k).reduce((a,b)=>a+b,0);
  };
  function row(n,signs) {
    const later=signs.map(s=>[3,s]).concat([[0,-1]]);
    const L=physicalL(n);
    while(later.length<L) later.push(null);
    const hx=[3,-1], nx=null;
    const H=k=>score(3,k,hx,later);
    const N=k=>score(3,k,nx,later);
    const E=k=>score(0,k,null,later);
    const end=[E(n),H(n),N(n),score(3,n,[3,1],later)];
    const direct=D=>E(n)<0&&H(n)<0&&D.every(k=>H(k)===N(k));
    const formula=D=>E(n)<0&&H(n)<0&&D.every(k=>signs[k-1]===-1);
    const roster=[direct([1,n]),direct([2,n])];
    ok(roster[0]===formula([1,n])&&roster[1]===formula([2,n]),"stopped-score difference relation");
    return {L,end,H2:H(2),N2:N(2),roster};
  }
  const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const a=row(3,[-1,1,-1]), b=row(3,[1,-1,-1]);
  ok(eq(a.end,b.end)&&a.H2===-2&&b.H2===0&&
     eq(a.roster,[true,false])&&eq(b.roster,[false,true]),"actual endpoint failure and H-refinement separation");
  const c=row(5,[-1,-1,1,-1,-1]), d=row(5,[-1,1,-1,-1,-1]);
  ok(eq(c.end,d.end)&&c.H2===d.H2&&c.N2===-2&&d.N2===0&&
     eq(c.roster,[true,true])&&eq(d.roster,[true,false]),"actual single-partial refinement failure");
  let signControls=0;
  for(const n of [3,5,7]) for(let mask=0;mask<2**n; mask++){
    row(n,Array.from({length:n},(_,i)=>(mask>>i)&1?1:-1)); signControls++;
  }
  return {n3:[a,b],n5:[c,d],signControls};
}

console.log(JSON.stringify(replay()));
