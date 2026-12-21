"use strict";
function coeff(p,q,k,n){
 const x=q**BigInt(k), xp=x**p;
 function series(y){let t=0n;for(let i=0;i<n;i++)t=t*y+1n;return t;}
 const u=series(x),v=series(xp);
 if((v-u**p)%p)throw Error("nonintegral coefficient");
 return [u,v,(v-u**p)/p];
}
function choose(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x;}
function snf(A,p,N){
 const norm=x=>(x%N+N)%N;
 function val(x){if(!x)return Infinity;let j=0;while(x%p===0n){j++;x/=p;}return j;}
 function pow(x,n){let y=1n;while(n){if(n%2n)y=norm(y*x);x=norm(x*x);n/=2n;}return y;}
 const result=[];
 for(let i=0;i<A.length;i++){
  let b=Infinity,r=i,c=i;
  for(let j=i;j<A.length;j++)for(let k=i;k<A.length;k++)if(val(A[j][k])<b){b=val(A[j][k]);r=j;c=k;}
  if(!Number.isFinite(b))throw Error("insufficient precision");
  [A[r],A[i]]=[A[i],A[r]];
  for(let j=0;j<A.length;j++)[A[j][c],A[j][i]]=[A[j][i],A[j][c]];
  const base=p**BigInt(b), inv=pow(A[i][i]/base,N-N/p-1n);
  for(let j=i+1;j<A.length;j++){
    const f=norm((A[j][i]/base)*inv);
    for(let k=i;k<A.length;k++)A[j][k]=norm(A[j][k]-f*A[i][k]);
    if(A[j][i])throw Error("pivot failure");
  }
  result.push(b);
 }
 return result;
}
let raw=0;
for(const p of [3n,5n,7n])for(const s of [1n,2n])for(const b of [0n,1n])for(const k of [1,13]){
 const q=p**s-1n,n=Number(2n*p**b),N=p**210n,[u,v,c]=coeff(p,q,k,n);
 const P=Number(p),a=Number(s+b);
 for(let d=0;d<P*P;d++){
  const m=Math.floor(d/P),r=d%P;
  const A=Array.from({length:m+1},(_,j)=>Array.from({length:m+1},(_,i)=>
     i<j?0n:(choose(i,j)*u**BigInt(d-P*i)*v**BigInt(j)*c**BigInt(i-j))%N));
  const expected=Array.from({length:m+1},(_,j)=>a*(m+r)+j*(a*(P-1)+1));
  if(snf(A,p,N).join()!==expected.join())throw Error("literal sector profile");
  raw++;
 }
}
let formal=0;
for(const p of [3n,5n,7n,11n])for(const k of [1,3,5,7,13])if(BigInt(k)%p)
 for(let n=2;n<=12;n+=2)if(BigInt(n)%p){
  const mod=p*p, res=x=>(x%mod+mod)%mod,H=Number(p)+2;
  const trim=a=>Array.from({length:H},(_,i)=>res(a[i]||0n));
  function mul(a,b){const c=trim([]);for(let i=0;i<H;i++)for(let j=0;j<H-i;j++)c[i+j]=res(c[i+j]+a[i]*b[j]);return c;}
  function pow(a,n){let r=trim([1n]);for(let i=0;i<n;i++)r=mul(r,a);return r;}
  function geom(x){let t=trim([]);for(let i=0;i<n;i++){t=mul(t,x);t[0]=res(t[0]+1n);}return t;}
  const x=pow(trim([-1n,1n]),k),u=geom(x),v=geom(pow(x,Number(p))),up=pow(u,Number(p));
  const diff=v.map((z,i)=>res(z-up[i]));
  if(diff.some(z=>z%p)||u[0]||v[0]||diff[0]||u[1]%p===0n||diff[1]/p%p===0n||
     v.findIndex(z=>z%p!==0n)!==Number(p))throw Error("formal literal ghost controller");
  formal++;
 }
console.log(raw+" raw sector Smith profiles and "+formal+" formal literal coefficient checks");
