"use strict";
// AP171-172: actual p=5 square-zero nome and exact two-root exterior comparisons.
function checkC34(){
 const ok=(x,m)=>{if(!x)throw Error(m||"check")},mod=(x,m)=>(x%m+m)%m;
 function inv(a,m){let b=m,u=1n,v=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ok(a===1n,"inverse");return mod(u,m)}
 function vp(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
 function mp(a,n,m){let b=1n;for(a=mod(a,m);n;n>>=1n,a=a*a%m)if(n&1n)b=b*a%m;return b}
 // Work on the actual first-order disk x=215/96*(1+z), z^2=0.
 // Rational inputs for the three endpoint parameters and their z derivatives.
 const p=5n,N=12,m=p**BigInt(N),num=215n,den=96n;
 const inputs=[[num,den,num,den],[num**5n,den**5n,5n*num**5n,den**5n],[den**5n-(den-num)**5n,den**5n,5n*num*(den-num)**4n,den**5n]];
 const add=(a,b)=>a.map((x,i)=>mod(x+b[i],m)),mul=(a,b)=>[mod(a[0]*b[0],m),mod(a[0]*b[1]+a[1]*b[0],m)];
 const sc=(a,c)=>a.map(x=>mod(c*x,m)),one=[1n,0n],rec=a=>{let b=inv(a[0],m);return[b,mod(-b*b*a[1],m)]};
 const pow=(a,n)=>{let b=one;for(;n;n>>=1n,a=mul(a,a))if(n&1n)b=mul(b,a);return b};
 const eq=(a,b)=>a.every((x,i)=>x===b[i]);
 const rows=[];
 for(const [a,b,c,e] of inputs){
  let d=vp(a,p)-vp(b,p);
  ok(d>0&&vp(c,p)>=d);
  let u=[mod(a/p**BigInt(d)*inv(16n*b,m),m),mod(c/p**BigInt(d)*inv(16n*e,m),m)];
  function f(t){let z=one;for(let j=1;(2*j-1)*d<N;j++)z=mul(z,mul(add(one,pow(t,BigInt(2*j))),rec(add(one,pow(t,BigInt(2*j-1))))));return z}
  let y=u;for(let j=0;j<N+2;j++){let v=mul(u,pow(rec(f(sc(y,p**BigInt(d)))),8n));if(eq(y,v))break;y=v}
  ok(eq(y,mul(u,pow(rec(f(sc(y,p**BigInt(d)))),8n))),"nome fixed point");
  const cc=mod(y[1]*inv(y[0],m),m);
  let log=0n,M0=125n,target=mp(y[0],4n,M0),v=1n,g=mp(6n,4n,M0);
  while(v!==target&&log<25n){v=mod(v*g,M0);log++}
  ok(v===target,"unit exponent");
  rows.push({depth:d,unitMod125:Number(y[0]%125n),unitMod5p12:String(y[0]),unitDerivativeMod5p12:String(y[1]),dlogMod125:Number(cc%125n),dlogVal:vp(cc,p),unitExpMod25:Number(log)});
 }
 ok(rows.map(r=>r.depth).join()==="1,5,2","depths");ok(rows.map(r=>r.dlogVal).join()==="0,1,0","derivative orders");
 // Comparison of cohomology-length formulas with direct determinantal
 // computation of finite quotient complexes over Z_5[r]/(r^M-5).
 // A matrix entry is either zero or signed monomial ±r^e, represented [sign,e].
 function choose(n,k){if(k===0)return[[]];if(k>n)return[];let a=[];for(let i=0;i<n;i++)for(let b of choose(n-i-1,k-1))a.push([i,...b.map(x=>x+i+1)]);return a}
 function detval(A,rs,cs,M){
  let coeff=new Map();
  function rec(i,used,e,c){if(i===rs.length){coeff.set(e,(coeff.get(e)||0n)+c);return}for(let j=0;j<cs.length;j++)if(!(used>>j&1)){let v=A[rs[i]][cs[j]];if(!v)continue;let sign=1;for(let k=j+1;k<cs.length;k++)if(used>>k&1)sign=-sign;rec(i+1,used|(1<<j),e+v[1],c*BigInt(sign*v[0]))}}
  rec(0,0,0,1n);let a=Array(M).fill(0n);for(let[e,c]of coeff)a[e%M]+=c*5n**BigInt(Math.floor(e/M));return Math.min(...a.map((x,i)=>vp(x,5n)*M+i))
 }
 function imageLen(A,es,ns,M){
  if(!es.length||!ns)return 0;let total=es.reduce((s,x)=>s+x,0),min=total;
  for(let k=1;k<=Math.min(es.length,ns);k++)for(let rs of choose(es.length,k))for(let cs of choose(ns,k)){
   let v=detval(A,rs,cs,M);if(Number.isFinite(v))min=Math.min(min,total-rs.reduce((s,i)=>s+es[i],0)+v)
  }
  return total-min
 }
 // Divided-power basis gamma_j(f) gamma_(b-h-j)(g) with h ordinary exterior slots.
 // Quotient factor exponents M*j*v + v if the exterior contains dV.
 function calc(M,n,v,b){
  const mu=M*n,bs=[];
  for(let h=0;h<=Math.min(2,b);h++){
   let l=[];
   for(let j=0;j<=b-h;j++)for(let w of h===0?[0]:h===1?[1,2]:[3]){
    let e=M*j*v+(w&1?v:0);if(e)l.push({j,w,e});
   }
   bs.push(l);
  }
  let im=Array(bs.length).fill(0);
  for(let h=0;h+1<bs.length;h++){
   let A=bs[h+1].map(()=>bs[h].map(()=>null));
   for(let [i,s] of bs[h].entries()){
    function put(j,w,e){if(s.w&w)return;let r=bs[h+1].findIndex(x=>x.j===j&&x.w===(s.w|w));if(r>=0){ok(!A[r][i],"unexpected coefficient sum");A[r][i]=[w===2&&(s.w&1)?-1:1,e];ok(s.e+e>=bs[h+1][r].e,"map on quotient")}}
    if(s.j>0)put(s.j-1,1,mu);
    if(b-h-s.j>0){put(s.j,1,v);put(s.j,2,mu)}
   }
   // Direct check d^2=0 on the finite quotient (differentials on DP basis).
   im[h]=imageLen(A,bs[h+1].map(x=>x.e),bs[h].length,M);
  }
  const lens=bs.map((l,h)=>l.reduce((s,x)=>s+x.e,0)-im[h]-(h?im[h-1]:0));
  const m0=Math.min(mu,v),D2=2*mu-m0,e=(b-1)*((M-1)*v+m0),I=Math.max(D2-e,0);
  const pred=[2*mu+(M-1)*v-I,2*mu+(b-1)*m0-I];if(b>=2)pred.push((b-1)*m0);
  ok(lens.join()===pred.join(),[M,v,b,lens,pred].join(":"));
  return lens
 }
 const exterior=[];
 for(const n of [1,2]){let M=5**n;for(const row of rows)for(const l of [1,3,M+1])for(let b=1;b<=4;b++){
  let v=row.depth*l;exterior.push({M,d:row.depth,l,b,lengths:calc(M,n,v,b)});
 }}
 // Literal weighted-section projection: coefficient of A^3 B is 4(2l)^3.
 // Exponent of V in its root-of-unity section after multiplying by 5^e.
 let sectionTests=0;
 for(let n of [1,2]){let M=5**n;for(let l=1;l<=2*M+1;l++)for(let e=0;e<=n;e++){
  let c=4n*(2n*BigInt(l))**3n,ex=Number(mod(4n*c*5n**BigInt(e),BigInt(M)));
  ok((ex===0)===(e+3*vp(BigInt(l),5n)>=n),"section obstruction");sectionTests++;
 }}
 return{rows,exteriorCases:exterior.length,sectionTests,examples:exterior.filter(x=>x.l===1&&[1,4].includes(x.b))};
}
console.log(JSON.stringify(checkC34(),null,2));
