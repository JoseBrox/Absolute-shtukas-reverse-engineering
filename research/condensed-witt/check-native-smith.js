"use strict";
// Native h-monomial calculation; no ghost-coordinate basis.
function partitions(n,low=1) {
  if (!n) return [[]];
  const out=[];
  for(let i=low;i<=n;i++) for(const p of partitions(n-i,i)) out.push([i,...p]);
  return out;
}
function profile(p,e,D) {
  p=BigInt(p);const N=p**24n, norm=x=>(x%N+N)%N;
  function pow(a,n){let r=1n;while(n){if(n%2n)r=norm(r*a);a=norm(a*a);n/=2n;}return r;}
  let q=1n;
  if(e>1){let g=2n;while(g<p && Array.from({length:e},(_,i)=>i+1).some(d=>d<e && pow(g,(p-1n)*BigInt(d)/BigInt(e))%p===1n))g++;
    if(g===p)throw Error("no root");
    q=pow(g,(p-1n)/BigInt(e)*p**23n);
    if(pow(q,BigInt(e))!==1n || Array.from({length:e-1},(_,i)=>i+1).some(d=>pow(q,BigInt(d))===1n))throw Error("bad root");
  }
  const add=(M,k,v)=>M.set(k,norm((M.get(k)||0n)+v));
  function prod(A,B){const C=new Map; for(const [a,x] of A) for(const [b,y] of B){
      let k=[...(a?a.split(",").map(Number):[]),...(b?b.split(",").map(Number):[])].sort((a,b)=>a-b).join(",");
      add(C,k,x*y);
    }return C;
  }
  const I=new Map([["",1n]]);
  let H=Array.from({length:D+1},(_,i)=>i?new Map:I);
  for(let a=0n;a<p;a++){const K=Array.from({length:D+1},()=>new Map);
    for(let i=0;i<=D;i++)for(let j=0;i+j<=D;j++) for(const [k,v] of prod(H[i],j?new Map([[String(j),pow(q,a*BigInt(j))]]):I))add(K[i+j],k,v);
    H=K;
  }
  let basis=partitions(D),A=basis.map(m=>{let u=I;for(const j of m)u=prod(u,H[j]);return basis.map(n=>u.get(n.join(","))||0n)});
  const vp=x=>{if(!x)return 24;let k=0;while(x%p===0n){x/=p;k++;}return k;};
  const ans=[];
  for(let j=0;j<A.length;j++){
    let b=24,r=j,c=j;
    for(let i=j;i<A.length;i++)for(let h=j;h<A.length;h++){let d=vp(A[i][h]);if(d<b){b=d;r=i;c=h;}}
    if(b===24)throw Error("raise modular precision");
    [A[j],A[r]]=[A[r],A[j]];
    for(let i=0;i<A.length;i++)[A[i][j],A[i][c]]=[A[i][c],A[i][j]];
    let u=p**BigInt(b), unit=A[j][j]/u, inv=pow(unit,N-N/p-1n);
    for(let i=j+1;i<A.length;i++){let f=norm(A[i][j]/u*inv);for(let h=j;h<A.length;h++) A[i][h]=norm(A[i][h]-f*A[j][h]); if(A[i][j])throw Error("pivot failure");}
    ans.push(b);
  }
  let m=BigInt(Math.floor(D/e)), expect=Number(m);for(let k=p;k<=m;k*=p)expect+=Number(m/k);
  if(ans.at(-1)!==expect)throw Error("exponent");
  let sum=basis.reduce((s,v)=>s+v.filter(j=>j%e===0).length,0);
  if(ans.reduce((s,k)=>s+k,0)!==sum)throw Error("determinant");
  return ans;
}
const tests=[];
for(const [p,e] of [[2,1],[3,1],[3,2],[5,1],[5,2],[5,4],[7,2],[7,3],[7,6]])for(let d=1;d<=8;d++) tests.push([p,e,d,profile(p,e,d)]);
for(const [p,e,d,want] of [[2,1,2,"0,3"],[2,1,3,"1,1,4"],[3,2,6,"0,0,0,0,0,1,1,1,2,2,4"]]){const a=tests.find(t=>t[0]===p&&t[1]===e&&t[2]===d);if(a[3].join()!==want)throw Error("unexpected hostile profile "+JSON.stringify(a));}
console.log(JSON.stringify({cases:tests.length,tests}));
