"use strict";
// Exact finite checks of coefficient profiles, projectors and saturation bounds.
// These are algebraic models, not Galois or syntomic cohomology calculations.
function run(){
  function* tuples(n,lo,hi,prefix=[]){
    if(n===0){yield prefix;return;}
    for(let i=lo;i<=hi;i++)yield* tuples(n-1,lo,hi,[...prefix,i]);
  }
  function* monotone(n,lo,hi,prefix=[]){
    if(n===0){yield prefix;return;}
    for(let i=lo;i<=hi;i++)yield* monotone(n-1,i,hi,[...prefix,i]);
  }
  function binom(n,j){let x=1n;for(let i=1;i<=j;i++)x=x*BigInt(n+1-i)/BigInt(i);return x}
  function vp(x,p){let v=0;while(x%BigInt(p)===0n){x/=BigInt(p);v++;}return v}
  function assert(t){if(!t)throw Error("check failed")}
  const count={stability:0,spectral:0,profile:0,markedOrder:0,projectors:0,dyadicSaturation:0};
  for(const p of [5,7,11,13,17,19]){
    for(let k=2;k<=Math.min(6,p-3);k+=2){
      for(let a=0;a<=2;a++)for(const b of tuples(k+1,-1,2)){
        const adjacent=b.slice(1).every((v,j)=>v-b[j]+a>=0);
        let full=true;
        for(let j=0;j<=k;j++)for(let i=j;i<=k;i++){
          const v=vp(binom(k-j,i-j),p)+a*(i-j)+b[i]-b[j];
          if(v<0)full=false;
        }
        assert(adjacent===full);count.stability++;
      }
      const m=BigInt(p)**3n;
      const mod=x=>((x%m)+m)%m;
      let g=2n;
      while(new Set(Array.from({length:p-1},(_,i)=>String(g**BigInt(i)%BigInt(p)))).size!==p-1)g++;
      const eig=Array.from({length:k+1},(_,i)=>mod(g**BigInt(i+1)));
      for(let j=0;j<=k;j++){
        const d=eig.reduce((z,x,i)=>i===j?z:mod(z*(eig[j]-x)),1n);
        assert(d%BigInt(p)!==0n);
        for(let i=0;i<=k;i++){
          const n=eig.reduce((z,x,l)=>l===j?z:mod(z*(eig[i]-x)),1n);
          assert(n===(i===j?d:0n));count.spectral++;
        }
      }
    }
  }
  for(const k of [2,4,6])for(let m=0;m<=3;m++){
    const profiles=[...monotone(k,0,m)].map(b=>[0,...b]);
    for(const tail of tuples(k,0,m+1)){
      const v=[m,...tail];let min=Infinity;
      const bmin=v.map((_,j)=>{min=Math.min(min,v[j]);return Math.max(0,m-min)});
      assert(bmin[0]===0);
      let best=Infinity,eq=0;
      for(const b of profiles){
        const feasible=v.every((val,j)=>val+b[j]>=m);
        assert(feasible===b.every((val,j)=>val>=bmin[j]));
        if(feasible){const sum=b.reduce((s,x)=>s+x,0);if(sum<best){best=sum;eq=1}else if(sum===best)eq++;}
        count.profile++;
      }
      assert(best===bmin.reduce((s,x)=>s+x,0)&&eq===1);
      const quotientOrder=Math.max(...v.map((x,j)=>Math.max(0,m-x)));
      assert(quotientOrder===Math.max(0,m-Math.min(...v)));
      count.markedOrder++;
    }
  }
  // Multidegree projector: numerator on each cohomological degree 0,1,2 is 0,-2,0.
  for(let k=1;k<=8;k++)for(const q of tuples(k,0,2)){
    const numerator=q.reduce((z,j)=>z*(2n**BigInt(j)-1n)*(2n**BigInt(j)-4n),1n);
    assert(numerator===(q.every(x=>x===1)?(-2n)**BigInt(k):0n));count.projectors++;
  }
  // AP54's diagonal element 25 and the sharper dyadic tail threshold.
  for(let k=2;k<=256;k+=2){
    let A=0;for(let j=1;j<=k;j++)A=Math.max(A,vp(25n**BigInt(j)-1n,2));
    assert(A===3+Math.floor(Math.log2(k)));
    assert(2**A*(A+1)<=8*k*(4+Math.log2(k)));
    count.dyadicSaturation++;
  }
  return count;
}
const counts=run();console.log(JSON.stringify(counts));console.log("total",Object.values(counts).reduce((a,b)=>a+b,0));
