// Exact finite algebra checks for A18; no external packages.
// This does not compute comparison-period rings or Galois cohomology.
function checkA18(){
  const bin=(n,r)=>{if(r<0||r>n)return 0n;let v=1n;for(let i=1;i<=r;i++)v=v*BigInt(n+1-i)/BigInt(i);return v};
  const mat=(k,L)=>Array.from({length:k+1},(_,j)=>Array.from({length:k+1},(_,i)=>j>=i?bin(k-i,j-i)*L**BigInt(j-i):0n));
  const diag=xs=>xs.map((x,j)=>xs.map((_,i)=>j===i?x:0n));
  const mul=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((s,x,i)=>s+x*b[i][j],0n)));
  const eq=(a,b)=>a.every((row,j)=>row.every((x,i)=>x===b[j][i]));
  const assert=(b,msg)=>{if(!b)throw Error(msg)};
  let frame=0, pushforward=0,ghost=0,inertia=0,permutations=0,powers=0;
  for(const p of [2n,3n,5n,7n,11n,13n])for(let k=1;k<=12;k++)for(const L of [0n,p,2n*p,-p,p*p]){
    const I=mat(k,0n),P=diag(Array.from({length:k+1},(_,i)=>p**BigInt(k-i)));
    assert(eq(mul(mat(k,L),mat(k,-L)),I),"inverse shear");frame++;
    assert(eq(mul(P,mat(k,p*L)),mul(mat(k,L),P)),"Frobenius shear");frame++;
    assert(eq(mul(mat(k,(1n-p)*L/p),P),mul(mul(mat(k,-L),P),mat(k,L))),"lift eigenframe");frame++;
    for(const l of [1n,3n,5n,9n]){
      const D=diag(Array.from({length:k+1},(_,i)=>(2n*l)**BigInt(k-i)*4n**BigInt(i)));
      assert(eq(mul(D,mat(k,l*L)),mul(mat(k,2n*L),D)),"Tate pushforward");pushforward++;
    }
  }
  for(const p of [2,3,5,7,11])for(let s=0;s<=3;s++)for(const u of [-2n,-1n,0n,1n,3n]){
    const n=p**s,L=BigInt(p===2?4:p)*u;
    const values=Array.from({length:s+1},(_,i)=>BigInt(p)**BigInt(s-i)*L);
    const coeff=Array(n).fill(0n);
    for(let i=0;i<=s;i++){
      const delta=values[i]-(i<s?values[i+1]:0n);
      // e_{<=i} = sum_{j=0}^{p^{s-i}-1}Q^{p^i j}/p^{s-i}.
      for(let j=0;j<n;j+=p**i)coeff[j]+=BigInt(p**i)*delta;
    }
    assert(coeff.every(x=>x%BigInt(n)===0n),"integral ghost shear");ghost++;
    for(let i=0;i<=s;i++){
      let total=0n;for(let j=0;j<=s;j++)if(i<=j)total+=values[j]-(j<s?values[j+1]:0n);
      assert(total===values[i],"ghost value");ghost++;
    }
  }
  for(const ell of [5,7,11,13])for(let r=1;r<=2;r++)for(let k=2;k<ell-1;k++){
    const n=BigInt(ell)**BigInt(r);
    const c=a=>Array.from({length:k+1},(_,j)=>a**BigInt(j));
    const a=c(0n),b=c(1n),d=c(2n);
    assert(a[2]-2n*b[2]+d[2]===2n && 2n%n!==0n,"asymmetric triple commutator");inertia++;
    for(let j=0;j<=k;j++){
      let sum=0n;for(let i=0n;i<n;i++)sum+=i**BigInt(j);
      assert(sum%n===0n,"tame weighted moment sum");powers++;
    }
  }
  const S=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],compose=(a,b)=>b.map(i=>a[i]);
  for(const a of S)for(const b of S)for(const c of S){assert(compose(compose(a,b),c).join()===compose(a,compose(b,c)).join(),"six chart reindex");permutations++}
  return {frame,pushforward,ghost,inertia,powers,permutations,total:frame+pushforward+ghost+inertia+powers+permutations};
}
console.log(checkA18());
