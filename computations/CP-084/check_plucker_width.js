// CP-084: finite independent checks of Pluecker width, deletion-shift lemma and full-spark constant-subspace criterion.
// This verifies finite-field linear algebra only, not geometric/arithmetic semistability.
function check() {
  const assert=(b,s)=>{if(!b)throw Error(s||"assertion failed")};
  const mod=(a,p)=>(a%p+p)%p;
  const inv=(a,p)=>{for(let i=1;i<p;i++)if(mod(i*a,p)===1)return i;throw Error("zero divisor")};
  function rank(A,p) {
    if(!A.length || !A[0].length)return 0;
    let B=A.map(r=>r.map(v=>mod(v,p))), k=0;
    for(let j=0;j<B[0].length && k<B.length;j++){
      let i=B.findIndex((r,i)=>i>=k&&r[j]!==0); if(i<0)continue;
      [B[i],B[k]]=[B[k],B[i]];
      const x=inv(B[k][j],p); B[k]=B[k].map(a=>mod(a*x,p));
      for(i=k+1;i<B.length;i++){let c=B[i][j];B[i]=B[i].map((v,j)=>mod(v-c*B[k][j],p))}
      k++;
    } return k;
  }
  function* subsets(n,r,start=0,prefix=[]) {
    if(!r){yield prefix;return;}
    for(let i=start;i<=n-r;i++) yield* subsets(n,r-1,i+1,prefix.concat(i));
  }
  function* spaces(d,r,p) {
    for(let J of subsets(d,r)){
      let A=Array.from({length:r},(_,i)=>Array.from({length:d},(_,j)=>+(J[i]===j)));
      let cells=[]; for(let i=0;i<r;i++)for(let j=J[i]+1;j<d;j++)if(!J.includes(j))cells.push([i,j]);
      let count=p**cells.length;
      for(let k=0;k<count;k++){let x=k;for(let [i,j] of cells){A[i][j]=x%p;x=Math.floor(x/p)}yield A.map(r=>r.slice());}
    }
  }
  function basisData(A,p,w) {
    let r=A.length,d=A[0].length, bases=[];
    for(let J of subsets(d,r))if(rank(A.map(row=>J.map(j=>row[j])),p)===r)bases.push(J);
    assert(bases.length,"no basis");
    const wt=J=>J.reduce((s,j)=>s+w[j],0);
    let lo=bases.reduce((a,b)=>wt(b)<wt(a)?b:a),hi=bases.reduce((a,b)=>wt(b)>wt(a)?b:a);
    // Greedy bases, with the largest chosen in descending order.
    function greedy(order){let J=[];for(let j of order){let K=J.concat(j);if(rank(A.map(row=>K.map(k=>row[k])),p)>J.length)J.push(j)}return J.sort((a,b)=>a-b)}
    const g0=greedy(Array.from({length:d},(_,i)=>i)),g1=greedy(Array.from({length:d},(_,i)=>d-1-i));
    let spread=wt(hi)-wt(lo);
    assert(wt(g1)-wt(g0)===spread,"greedy");
    let formula=0;
    for(let i=1;i<d;i++)formula+=(w[i]-w[i-1])*(rank(A.map(x=>x.slice(0,i)),p)+rank(A.map(x=>x.slice(i)),p)-r);
    assert(formula===spread,"rank width formula");
    return {spread,g0,g1,bases};
  }
  let stats={widthSpaces:0,deletionCases:0,cauchySubspaces:0,sharpWitnesses:0};
  for(let d=2;d<=5;d++)for(let r=1;r<d;r++)for(let U of spaces(d,r,3)){
    let w=Array.from({length:d},(_,i)=>i*i+2*i);
    let {spread,g0,g1}=basisData(U,3,w);
    stats.widthSpaces++;
    for(let q=1;q<=d-r;q++){
      let survives=true;
      for(let S of subsets(d,q))if(rank(U.map(row=>row.filter((_,j)=>!S.includes(j))),3)<r){survives=false;break}
      if(survives){
        assert(g1.every((j,k)=>j>=g0[k]+q),"deletion shift");
        assert(spread>=r*q*3,"spread lower bound");
        stats.deletionCases++;
      }
    }
  }
  // Constant-subspace inequality for an actual totally nonsingular Cauchy row family.
  let p=11;
  for(let d=2;d<=4;d++)for(let m=1;m<=d;m++){
    const A=Array.from({length:m},(_,i)=>Array.from({length:d},(_,j)=>inv(mod(i-(m+j),p),p)));
    for(let q=1;q<=Math.min(d,m);q++)for(let I of subsets(m,q))for(let J of subsets(d,q))
      assert(rank(I.map(i=>J.map(j=>A[i][j])),p)===q,"Cauchy full spark");
    let sharp=false;
    for(let r=1;r<d;r++)for(let U of spaces(d,r,p)){
      const q=A.filter(row=>U.every(u=>mod(row.reduce((s,v,j)=>s+v*u[j],0),p)===0)).length;
      // Exact spread for equally spaced theta_i, in index units. 
      const {spread}=basisData(U,p,Array.from({length:d},(_,i)=>i));
      assert(spread+d*(m-q)>=m*r,"equal weight criterion");
      if(m===d)assert(d*(m-q)>=m*r,"zero spacing criterion");
      if(m<d && r===1 && q===m && spread===m)sharp=true;
      stats.cauchySubspaces++;
    }
    if(m<d){assert(sharp,"sharp witness");stats.sharpWitnesses++;}
  }
  return stats;
}
console.log(JSON.stringify(check(),null,2));
