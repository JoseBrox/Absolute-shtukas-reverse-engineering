"use strict";
// Native h-monomial calculation; no ghost-coordinate basis.
function partitions(n,low=1) {
  if (!n) return [[]];
  const out=[];
  for(let i=low;i<=n;i++) for(const p of partitions(n-i,i)) out.push([i,...p]);
  return out;
}
function profile(p,e,D,r=1, n0=null, q0=null) {
  p=BigInt(p);const count=n0===null?p**BigInt(r):BigInt(n0);const N=p**48n, norm=x=>(x%N+N)%N;
  function pow(a,n){let r=1n;while(n){if(n%2n)r=norm(r*a);a=norm(a*a);n/=2n;}return r;}
  let q=1n;
  if(e>1){let g=2n;while(g<p && Array.from({length:e},(_,i)=>i+1).some(d=>d<e && pow(g,(p-1n)*BigInt(d)/BigInt(e))%p===1n))g++;
    if(g===p)throw Error("no root");
    q=pow(g,(p-1n)/BigInt(e)*p**47n);
    if(pow(q,BigInt(e))!==1n || Array.from({length:e-1},(_,i)=>i+1).some(d=>pow(q,BigInt(d))===1n))throw Error("bad root");
  }
  if(q0!==null)q=norm(BigInt(q0));
  const add=(M,k,v)=>M.set(k,norm((M.get(k)||0n)+v));
  function prod(A,B){const C=new Map; for(const [a,x] of A) for(const [b,y] of B){
      let k=[...(a?a.split(",").map(Number):[]),...(b?b.split(",").map(Number):[])].sort((a,b)=>a-b).join(",");
      add(C,k,x*y);
    }return C;
  }
  const I=new Map([["",1n]]);
  let H=Array.from({length:D+1},(_,i)=>i?new Map:I);
  for(let a=0n;a<count;a++){const K=Array.from({length:D+1},()=>new Map);
    for(let i=0;i<=D;i++)for(let j=0;i+j<=D;j++) for(const [k,v] of prod(H[i],j?new Map([[String(j),pow(q,a*BigInt(j))]]):I))add(K[i+j],k,v);
    H=K;
  }
  let basis=partitions(D),A=basis.map(m=>{let u=I;for(const j of m)u=prod(u,H[j]);return basis.map(n=>u.get(n.join(","))||0n)});
  const vp=x=>{if(!x)return 48;let k=0;while(x%p===0n){x/=p;k++;}return k;};
  const ans=[];
  for(let j=0;j<A.length;j++){
    let b=48,r=j,c=j;
    for(let i=j;i<A.length;i++)for(let h=j;h<A.length;h++){let d=vp(A[i][h]);if(d<b){b=d;r=i;c=h;}}
    if(b===48){if(n0===null)throw Error("raise modular precision");ans.push(...Array(A.length-j).fill(48));break;}
    [A[j],A[r]]=[A[r],A[j]];
    for(let i=0;i<A.length;i++)[A[i][j],A[i][c]]=[A[i][c],A[i][j]];
    let u=p**BigInt(b), unit=A[j][j]/u, inv=pow(unit,N-N/p-1n);
    for(let i=j+1;i<A.length;i++){let f=norm(A[i][j]/u*inv);for(let h=j;h<A.length;h++) A[i][h]=norm(A[i][h]-f*A[j][h]); if(A[i][j])throw Error("pivot failure");}
    ans.push(b);
  }
  let m=BigInt(Math.floor(D/e)), expect=Number(m);for(let k=p;k<=m;k*=p)expect+=Number(m/k);
  if(n0===null&&r===1&&ans.at(-1)!==expect)throw Error("exponent");
  let sum=basis.reduce((s,v)=>s+v.filter(j=>j%e===0).length,0);
  if(n0===null&&ans.reduce((s,k)=>s+k,0)!==r*sum)throw Error("determinant");
  return ans;
}

// Formula is indexed by the original partition (active parts rescaled by e).
function prediction(p,e,D,r,n0=null){
  return partitions(D).map(parts=>{
    if(n0!==null && parts.some(i=>i%e!==0 && (i*n0)%e===0))return 48;
    const counts=new Map;
    for(const i of parts)if(i%e===0)counts.set(i,(counts.get(i)||0)+1);
    let ans=0;
    for(let [i,m] of counts){let v=0;while(i%p===0){i/=p;v++;}
      if(v<r){ans+=(r-v)*m;while(m){m=Math.floor(m/p);ans+=m;}}
    }
    return ans;
  }).sort((a,b)=>a-b);
}
let n=0;
for(const [p,e] of [[2,1],[3,1],[3,2],[5,1],[5,2],[5,4],[7,2],[7,3],[7,6]]) {
 for(let r=1;r<=(p<=3?3:p===5?2:1);r++)for(let d=1;d<=8;d++){
   const a=profile(p,e,d,r),b=prediction(p,e,d,r);
   if(a.join()!==b.join())throw Error(JSON.stringify({p,e,d,r,a,b}));
   n++;
 }
}
console.log(n+" original-matrix profiles agree with the all-weight formula");
let extra=0;
for(const [p,e] of [[3,2],[5,4],[7,3],[7,6]])for(const m of [2,3,4,5,6,9,10,12,15])for(let d=1;d<=6;d++){
 let t=m,r=0;while(t%p===0){r++;t/=p;}
 const a=profile(p,e,d,r,m),b=prediction(p,e,d,r,m);
 if(a.join()!==b.join())throw Error(JSON.stringify({p,e,d,m,a,b}));
 extra++;
}
console.log(extra+" further semilinear specializations checked, including zero factors");
let varying=0;
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
for(const [p,qs] of [[2,[5,9,13]],[3,[2,4,5,7,8]],[5,[2,3,6,9,11]],[7,[2,3,4,6,8,10]]])
 for(const q of qs){let e=1,t=q%p;while(t!==1){t=t*q%p;e++;}
  for(const n of [2,3,4,5,6,9,10,12,15])if(gcd(n,e)===1)for(let D=1;D<=6;D++){
   let x=n,r=0;while(x%p===0){x/=p;r++;}
   let a=profile(p,e,D,r,n,q),b=prediction(p,e,D,r,n);
   if(a.join()!==b.join())throw Error(JSON.stringify({p,q,e,n,D,a,b}));varying++;
  }
 }
if(profile(2,1,1,1,2,3).join()!=="2")throw Error("lost the dyadic exception");
console.log(varying+" varying-parameter checks and dyadic exception");
let collisions=0;
for(const [p0,qs] of [[3,[2,5,8]],[5,[2,3,4,9]],[7,[2,3,4,6,10]]])
 for(const q0 of qs){
  let e=1,t=q0%p0;while(t!==1){t=t*q0%p0;e++;}
  const p=BigInt(p0),q=BigInt(q0), E=q**BigInt(e)-1n;
  const v=x=>{if(!x)return Infinity;let a=0;while(x%p===0n){x/=p;a++;}return a;};
  for(let k=1;k<=5;k++)if(k%p0!==0&&k%e!==0) for(let n=2;n<=12;n++)if(k*n%e===0){
    let A0=0n,B0=1n;
    for(let j=0;j<=3;j++){
      const pj=p**BigInt(j),x=q**(BigInt(k)*pj);
      const A=x**BigInt(n)-1n,B=(x-1n)*BigInt(n)*E*pj;
      if(v(A)!==v(B)||j>0&&v(A*B0-A0*B)<v(B)+v(B0)+j)throw Error("collision congruence");
      A0=A;B0=B;collisions++;
    }
  }
 }
console.log(collisions+" exact colliding-sector unit congruences");

function val(p,x){if(!x)return 48;let a=0;while(x%p===0n){x/=p;a++;}return a;}
function series(x,n){let s=0n;for(let i=0;i<n;i++)s=1n+s*x;return s;}
function order(p,q){const u=(q%p+p)%p;let a=u,e=1;while(a!==1n){a=a*u%p;e++;}return e;}
function model(p,q,k,j,n){
 const N=BigInt(n);
 if(p===2n){
  if(j || (q%4n+4n)%4n===1n)return [N,1n];
  return n%2 ? [N,series(-q,n)] : [N*(q+1n)/2n,1n];
 }
 const e=order(p,q),ep=e/gcd(e,n),z=q**BigInt(e);
 if(k%e===0)return [N,1n];
 if(k%ep===0)return [N*(z-1n)*p**BigInt(j),1n];
 return [N,series(z,n*ep/e)];
}
let overlap=0;
for(const [p,qs] of [[2n,[-1,3,7,5]],[3n,[-1,2,4,8]],[5n,[-1,2,4,7]],[7n,[2,3,6,8]]])
 for(const q0 of qs)for(const k of [1,2,3,4,5,6,7])if(BigInt(k)%p)
 for(let m=1;m<=6;m++)for(let n=1;n<=6;n++)for(let j=0;j<=2;j++){
  const q=BigInt(q0);
  const [a,b]=model(p,q,k,j,m),[c,d]=model(p,q**BigInt(m),k,j,n),[u,v]=model(p,q,k,j,m*n);
  if(!b||!d||!v||a*c*v!==b*d*u)throw Error("model cocycle");
  if(val(p,u)-val(p,v)!==val(p,series(q**(BigInt(k)*p**BigInt(j)),m*n)))throw Error("model valuation");
  overlap++;
 }
console.log(overlap+" exact cocycle and native ghost valuation checks");
let native=0;
for(const q of [-1,3,7,15,23,-5,31])for(let n=2;n<=12;n+=2){
 const r=val(2n,BigInt(n)),w=val(2n,BigInt(q+1));
 const target=[r-1,q===-1?48:2*w+2*r-1], got=profile(2,1,2,r,n,q);
 if(got.join()!==target.join())throw Error(JSON.stringify({q,n,got,target}));native++;
}
for(const [p,qs] of [[3,[-1,2,5,8,26]],[5,[-1,2,3,4,9,24]],[7,[-1,2,3,6,8,48]]])
 for(const q0 of qs)for(let n=2;n<=21;n++){
  const q=BigInt(q0),P=BigInt(p),e=order(P,q);
  if(e===1||n%e)continue;
  const r=val(P,BigInt(n)),a=val(P,BigInt(n)*(q**BigInt(e)-1n));
  const target=partitions(p).map(parts=>parts.reduce((s,k)=>s+(k%e===0?r:a),0));
  if(target[0]!==p*a||target.at(-1)!==a)throw Error("test basis");
  target[0]=a;target[target.length-1]=a===48?48:p*a+1;
  for(let i=0;i<target.length;i++)target[i]=Math.min(48,target[i]);
  target.sort((x,y)=>x-y);
  const got=profile(p,e,p,r,n,q0);
  if(got.join()!==target.join())throw Error(JSON.stringify({p,q0,n,got,target}));native++;
 }
console.log(native+" new native complete weight profiles");
