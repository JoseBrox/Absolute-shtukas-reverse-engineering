"use strict";
const assert = (o,msg) => {if(!o)throw Error(msg);};
const mat=(k)=>{
  const X=Array.from({length:2*k+1},()=>Array(4*k+2).fill(0));
  for(let i=0;i<k;i++){X[2*i][4*i]=1;X[2*i][4*i+1]=-1;X[2*i+1][4*i]=1;X[2*i+1][4*i+2]=X[2*i+1][4*i+3]=-1;X[2*k][4*i]=1;}
  X[2*k][4*k]=X[2*k][4*k+1]=1; return X;
};
const gram=(M,reg=0)=>M.map((r,i)=>M.map((s,j)=>BigInt(r.reduce((a,x,l)=>a+x*s[l],reg*Number(i===j)))));
function det(A){
  A=A.map(r=>r.slice()); const n=A.length; let a=1n,d=1n;
  for(let k=0;k+1<n;k++){
    let i=k;while(i<n&&A[i][k]===0n)i++;if(i===n)return 0n;
    if(i>k){[A[i],A[k]]=[A[k],A[i]];a=-a;}
    for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
      const v=A[i][j]*A[k][k]-A[i][k]*A[k][j];assert(v%d===0n,"Bareiss exact");A[i][j]=v/d;
    }
    for(let i=k+1;i<n;i++)A[i][k]=0n;
    d=A[k][k];
  }
  return a*A[n-1][n-1];
}
let gramChecks=0, unitChecks=0;
for(let k=1;k<=20;k++){
  const M=mat(k), j=BigInt(k);
  assert(det(gram(M))===5n**(j-1n)*(2n*j+10n),"raw Gram");
  assert(det(gram(M,1))===11n**(j-1n)*(6n*j+33n),"regularized Gram");
  const unit=Array.from({length:2*k},(_,h)=>4*Math.floor(h/2)+1+h%2).concat(4*k);
  assert(det(M.map(r=>unit.map(i=>BigInt(r[i]))))===1n,"unit basis");
  gramChecks+=2;unitChecks++;
}
const head=[[1,-1,0,0],[1,0,1,1]];
assert(det(gram(head))===5n && det(gram(head,1))===11n,"two-row head");
gramChecks+=2;
assert(det(head.map(r=>[BigInt(r[1]),BigInt(r[2])]))===-1n,"head unit basis");unitChecks++;
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const f=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];};
const add=(a,b)=>f(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
const neg=a=>[-a[0],a[1]];
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]);
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const lt=(a,b)=>a[0]*b[1]<a[1]*b[0];
const a0=f(-3), b0=f(4), e0=f(5), f0=f(-7), c=f(1,16), s0=f(7,9), v0=f(8,9), one=f(1), bstart=f(5,9);
const a=(s,th)=>sub(add(a0,s),th), b=(s,th)=>add(add(b0,s),th);
const cuts=(u,v,th)=>[sub(sub(e0,mul(c,u)),th),neg(add(add(f0,mul(c,u)),th)),a(v,th),neg(b(u,th)),a(s0,th),neg(b(one,th))];
let physicalEdges=0, consecutiveCrossings=0, affineRows=0, terminalCollars=0;
for(const th of [f(-1,15),f(-2,81),f(0),f(1,97),f(1,32)]) {
  for(let j=1;j<=6;j++){
    const n=9n*3n**BigInt(j), d=f(1,n), cohort=Number(n/9n)-1;
    for(let i=1;i<=cohort;i++){
      const u=add(s0,mul(f(i),d)),v=add(u,d),up=sub(u,d);
      assert(eq(mul(u,f(n)),f(7n*(n/9n)+BigInt(i))),"old regular addresses");
      assert(!lt(v0,v)&&lt(a(v,th),b(u,th))&&lt(a(v0,th),b(bstart,th))&&lt(b(bstart,th),b(up,th))&&lt(b(u,th),b(one,th)),"true observer/terminal order");
      const cur=cuts(u,v,th), old=cuts(up,u,th);
      assert(eq(sub(old[0],cur[0]),mul(c,d))&&eq(sub(old[1],cur[1]),mul(c,d)),"both actual terminal collar widths");
      terminalCollars+=2;physicalEdges++;
      if(i<cohort){
        const nxt=cuts(v,add(v,d),th);
        assert(lt(cur[2],nxt[2])&&lt(nxt[3],cur[3]),"two incomparable actual stripe endpoints");
        consecutiveCrossings++;
      }
    }
    for(let k=1;k<=Math.min(cohort,7);k++) {
      const shifted=add(add(th,s0),mul(f(k+1),d)), base=cuts(s0,s0,add(th,s0));
      for(let i=1;i<=k;i++){
        const u=add(s0,mul(f(i),d)),v=add(u,d);
        const row=cuts(u,v,shifted), slopes=[add(f(k+1),mul(c,f(i))),add(f(k+1),mul(c,f(i))),f(k-i),f(k+1+i),f(k+1),f(k+1)];
        row.forEach((v,l)=>{assert(eq(v,sub(base[l],mul(slopes[l],d))),"all fixed-k affine starts");affineRows++;});
      }
    }
  }
}
let telescopeCases=0, subdivisionDepthCases=0;
const opts=[0,1,2,3,Infinity];
const abc=[];
for(const u of opts)for(const v of opts)for(const w of opts)if(u>=v&&v>=w)abc.push([u,v,w]);
const O=(A,B)=>A.map((a,i)=>Number.isFinite(a)?a-B[i]:0);
const E=(A,B)=>A.map((a,i)=>!Number.isFinite(a)&&Number.isFinite(B[i])?B[i]:0);
const tau=A=>A.reduce((s,x)=>s+(Number.isFinite(x)?x:0),0);
const sum=A=>A.reduce((s,x)=>s+x,0), tail=(A,h)=>sum(A.map(e=>Math.max(0,e-h)));
for(const t1 of abc)for(const t2 of abc){
  const A=[t1[0],t2[0]],B=[t1[1],t2[1]],C=[t1[2],t2[2]], left=O(A,B), right=O(B,C), coarse=O(A,C);
  const a=sum(left),b=sum(right),c=sum(coarse);
  assert(a===tau(A)-tau(B)+sum(E(A,B))&&b===tau(B)-tau(C)+sum(E(B,C))&&c===tau(A)-tau(C)+sum(E(A,C)),"ordinary absolute/relative telescope");
  assert(a+b>=c && a+b-c===sum(E(A,B))+sum(E(B,C))-sum(E(A,C)),"shared refinement loss");
  telescopeCases++;
  for(let h=0;h<=4;h++){
    assert(tail(coarse,2*h)<=tail(left,h)+tail(right,h),"ordinary intrinsic extension tail");
    assert(c-tail(coarse,h)<=a-tail(left,h)+b-tail(right,h),"true own cap refinement");
    subdivisionDepthCases++;
  }
}
console.log(JSON.stringify({gramChecks,unitChecks,physicalEdges,consecutiveCrossings,terminalCollars,affineRows,telescopeCases,subdivisionDepthCases,
  scope:"exact endpoint and synthetic ordinary arithmetic controls only; no native nonzero charge measured"},null,2));
