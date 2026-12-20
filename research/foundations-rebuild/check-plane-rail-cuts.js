"use strict";
const seq=n=>Array.from({length:n},(_,i)=>i);
const check=(x,s)=>{if(!x)throw Error(s);};
const abs=x=>x<0n?-x:x;
function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a);}
function rank(M) {
  const A=M.map(r=>r.slice());let r=0;
  for(let col=0;col<A[0].length&&r<A.length;col++){
    let j=r;while(j<A.length&&!A[j][col])j++;
    if(j===A.length)continue;
    [A[j],A[r]]=[A[r],A[j]];
    for(let i=r+1;i<A.length;i++) if(A[i][col]){
      const a=A[r][col],b=A[i][col], d=gcd(a,b);
      for(let k=col;k<A[i].length;k++)A[i][k]=(a/d)*A[i][k]-(b/d)*A[r][k];
      const q=A[i].slice(col+1).reduce((s,a)=>gcd(s,a),0n);
      if(q>1n)for(let k=col+1;k<A[i].length;k++)A[i][k]/=q;
    }
    r++;
  }
  return r;
}
function det(M) {
  const A=M.map(r=>r.slice()); let s=1n,d=1n;
  for(let i=0;i<A.length-1;i++){
    let j=i;while(j<A.length&&!A[j][i])j++;
    if(j===A.length)return 0n;
    if(j!==i){[A[j],A[i]]=[A[i],A[j]];s=-s;}
    const v=A[i][i];
    for(let j=i+1;j<A.length;j++)for(let k=i+1;k<A.length;k++){
      const n=v*A[j][k]-A[j][i]*A[i][k];check(n%d===0n,"Bareiss");A[j][k]=n/d;
    }
    for(let j=i+1;j<A.length;j++)A[j][i]=0n;
    d=v;
  }
  return s*A.at(-1).at(-1);
}
function mul(A,B) {
  return A.map(row=>B[0].map((x,k)=>row.reduce((s,a,j)=>s+a*B[j][k],0n)));
}
function kron(A,B){return A.flatMap(a=>B.map(b=>a.flatMap(x=>b.map(y=>x*y))));}
const eye=n=>seq(n).map(i=>seq(n).map(j=>i===j?1n:0n));
const digit=(i,j)=>(i>>j)&1;
const on=(a,S)=>S.reduce((s,x,i)=>s|digit(a,x)<<i,0);
let rng=0x40b33e65;
const rnd=n=>{rng=(Math.imul(rng,1664525)+1013904223)|0;return(rng>>>0)%n;};
const signed=()=>BigInt(rnd(7)-3);
function row(N,seed){
  const n=1<<N;let F=eye(n), base=eye(n); const bounds=[],rc=[],homes=[];let tests=0,repeated=0,baseEntries=0;
  const seen=new Set();
  for(let j=0;j<N;j++) {
    // All rails except j are eligible. Multiple cells can and do select the same rail.
    const S=seq(N).filter(k=>k!==j).sort((a,b)=>((a*5+j*7+seed*3)%11)-((b*5+j*7+seed*3)%11)).slice(0,1+(seed+j)%Math.min(3,N-1));
    for(const k of S){if(seen.has(k))repeated++;seen.add(k);}
    const S0=[...S,j], b=1<<S.length;
    const c=3, rm=1+(seed+j)%b, rp=1+(2*seed+j+1)%b;
    const A=seq(b).map(()=>seq(rm).map(signed)),B=seq(b).map(()=>seq(rp).map(signed));
    const W=seq(c).map(()=>seq(rm).map(()=>seq(rp).map(signed)));
    const home=seq(2).map(()=>seq(2).map(()=>seq(c).map(signed)));
    const D=seq(b).map(x=>seq(b).map(y=>seq(c).map(z=>
      seq(rm).reduce((s,a)=>s+seq(rp).reduce((s2,b)=>s2+A[x][a]*B[y][b]*W[z][a][b],0n),0n))));
    const dm=rank(D.map(xs=>xs.flat())),dp=rank(seq(b).map(y=>seq(b).flatMap(x=>D[x][y])));
    const C=seq(n).map(x=>seq(n).map(y=>{
      if((x^y)&~S0.reduce((s,a)=>s|1<<a,0))return 0n;
      const a=on(x,S),b=on(y,S);
      return D[a][b].reduce((s,v,t)=>s+v*home[digit(x,j)][digit(y,j)][t],0n);
    }));
    const B0=seq(n).map(x=>seq(n).map(y=>{
      // Insert independent identity on each of this cell's selected reserve rails.
      const untouched=seq(N).filter(z=>!S0.includes(z));
      if(on(x,S)!==on(y,S)||on(x,untouched)!==on(y,untouched))return 0n;
      return home[digit(x,j)][digit(y,j)].reduce((s,v)=>s+v,0n);
    }));
    homes.push(home.map(x=>x.map(y=>y.reduce((a,b)=>a+b,0n))));
    const r=rank(C), m0=1<<(N-S.length);
    check(r<=m0*dm&&r<=m0*dp,"both marked rank cuts");
    bounds.push([m0*dm,m0*dp]);rc.push([dm,dp]);F=mul(F,C);base=mul(base,B0);tests+=2;
  }
  const f=rank(F);
  for(const [a,b] of bounds){check(f<=a&&f<=b,"later exact composition");tests+=2;}
  for(let x=0;x<n;x++)for(let y=0;y<n;y++){
    const expected=homes.reduce((z,H,j)=>z*H[digit(x,j)][digit(y,j)],1n);
    check(base[x][y]===expected,"identities preserve independent home pins");
    baseEntries++;
  }
  return {bounds,f,tests,repeated,rc,baseEntries};
}
function railTests(){
  let tests=0,reuses=0,rows=0,paired=0,floorDiff=0,base=0;
  for(const N of [2,3,4])for(let s=0;s<24;s++){
    const a=row(N,s),b=row(N,s+1);tests+=a.tests+b.tests;reuses+=a.repeated+b.repeated;rows+=2;base+=a.baseEntries+b.baseEntries;
    for(let j=0;j<N;j++)for(let sign=0;sign<2;sign++){
      check(a.f*b.f<=a.bounds[j][sign]*b.bounds[j][sign],"same column-and-side cut across all rows");paired++;
    }
    for(const [l,r] of [...a.rc,...b.rc])if(l!==r)floorDiff++;
  }
  return {tests,reuses,rows,paired,floorDiff,base};
}
function denom() {
  let tests=0;
  for(const E of [1,2,3,4])for(const extra of [0,5,39]){
    const z=18*E,n=2**E,K=2n**BigInt(z+extra),b=z+extra,clearing=K;
    const C0=[[K,1n],[K*K,K]];
    const C=seq(n).map(i=>seq(n).map(j=>Math.floor(i/2)===Math.floor(j/2)?C0[i%2][j%2]:0n));
    const G=seq(n).map(i=>seq(n).map(j=>i===j+1&&j%2===0?-K:0n));
    const L=seq(n).map(i=>seq(n).map(j=>j===i+1&&i%2===0?-1n:0n)); // = 2^b times low error
    const D=C.map((r,i)=>r.map((v,j)=>v+clearing*G[i][j]));
    check(D.every((r,i)=>r.every((v,j)=>v===(i===j?clearing:0n)-L[i][j])),"exact scaled error identity");
    const v=rank(C), d=det(D), div=2n**BigInt((b+z)*(n-v));
    check(v===n/2&&d!==0n&&d%div===0n,"column divisibility");
    check(d===K**BigInt(n),"determinant stabilization");
    if (extra===0)check(d===div,"sharp denominator accounting");
    tests++;
  }
  return tests;
}
function errorWindows(){
  let cases=0;
  for(const C1 of [0,1,71,10011])for(const E of [1,19,213])for(const ratio of [1,64,1000])
    for(const jBulk of [0,1,100]){
      const W=E*ratio,U=W+jBulk,c=C1+5001,z=2048*E;
      const jmin=-z-(C1+2)*W,jmax=z-1;
      check(c*U+jmin>=z,"entering-exponent worst high tail");
      check(C1*W+jmax-c*U<=-z,"entering-exponent worst low propagation");
      check(C1*W+jmin-1<=-z,"negative exponent tail");
      cases++;
    }
  return cases;
}
console.log(JSON.stringify({rail:railTests(),denom:denom(),errorWindows:errorWindows()}));