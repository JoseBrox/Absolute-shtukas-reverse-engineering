'use strict';
/* Prime-width face repair, exact BigInt replay. Run: node computations/support/prime-width-face-repair.js */
const mod=(x,M)=>(x%M+M)%M;
function check(ok,msg){if(!ok)throw new Error(msg);}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function inv(x,M){let a=M,b=mod(x,M),u=0n,v=1n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v];}check(a===1n,'nonunit');return mod(u,M);}
function pow(x,n,M){let a=1n;for(let i=0;i<n;i++)a=mod(a*x,M);return a;}
function vp(x,p,h){for(let i=0;i<h;i++){if(x%p)return i;x/=p;}return h;}
function imageSize(cols,p,h){
  const M=p**BigInt(h); let C=cols.map(c=>c.map(x=>mod(x,M))), z=1n;
  while(C.length&&C[0].length){
    let best=h,J=0,I=0;
    for(let j=0;j<C.length;j++)for(let i=0;i<C[j].length;i++){const e=vp(C[j][i],p,h);if(e<best){best=e;J=j;I=i;}}
    if(best===h)break;
    const d=p**BigInt(best), U=M/d, w=C[J], iw=inv(w[I]/d,U);
    C=C.filter((_,j)=>j!==J).map(c=>{const f=mod((c[I]/d)*iw,U);return c.map((v,i)=>mod(v-f*w[i],M)).filter((_,i)=>i!==I);});
    z*=U;
  } return z;
}
function divideMonic(f,g){
  let r=f.slice(),a=Array(f.length-g.length+1).fill(0n);
  for(let i=a.length-1;i>=0;i--){const x=r[i+g.length-1];a[i]=x;for(let j=0;j<g.length;j++)r[i+j]-=x*g[j];}
  check(r.every(x=>x===0n),'nonintegral polynomial division');return a;
}
const cyclo=[null];
for(let n=1;n<=13;n++){let f=Array(n+1).fill(0n);f[0]=-1n;f[n]=1n;for(let i=1;i<n;i++)if(n%i===0)f=divideMonic(f,cyclo[i]);cyclo[n]=f;}
function poly(f,u,M){let y=0n;for(let j=f.length-1;j>=0;j--)y=mod(u*y+f[j],M);return y;}
function clusters(n,u,p,h){
  const out=[];
  for(let d=0;d<h;d++){const v=p**BigInt(d), M=v*p, vals=Array.from({length:n},(_,i)=>pow(u,i,M));
    for(const a of new Set(vals))out.push(vals.map(x=>x===a?v:0n));}
  return out;
}
function frame(n,u,M){
  let B=[[1n]];
  for(let x=1;x<n;x++)B.push(Array.from({length:x+1},(_,i)=>mod((B[x-1][i-1]??0n)+pow(u,i,M)*(B[x-1][i]??0n),M)));
  return Array.from({length:n},(_,i)=>B.map(row=>mod(pow(u,i*(i-1)/2,M)*(row[i]??0n),M)));
}
function tens(c,e){return e.flatMap(a=>c.map(b=>a*b));}
function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true;}
function rowPrime(n){for(let d=2;d<=n;d++)if(prime(d)&&n%d===0){while(n%d===0)n/=d;return n===1?BigInt(d):1n;}return 1n;}
function test(m,u,p,h){
  const M=p**BigInt(h);
  const P=clusters(2*m,u,p,h), left=clusters(m,u,p,h), right=clusters(2,pow(u,m,M),p,h);
  const C=left.flatMap(c=>right.map(e=>tens(c,e)));
  const F=frame(m,u,M), G=frame(2,pow(u,m,M),M), H=[], J=[];
  let bi=1n, predicted=1n;
  for(let i=0;i<m;i++){
    if(i>0)bi=mod(bi*poly(cyclo[i],u,M),M);
    const z=mod(bi*poly(cyclo[m],u,M)*(i===0?u-1n:1n),M);
    const d=i>0&&i<m-1?rowPrime(i+1):1n;
    const s=p**BigInt(Math.min(vp(d,p,h),vp(u-1n,p,h)));
    const e0=tens(F[i],G[0]).map(x=>x*bi),e1=tens(F[i],G[1]).map(x=>x*z);
    H.push(e0,e1);J.push(e0,e1.map(x=>x*s));
    const b=vp(z,p,h);predicted*=p**BigInt(Math.min(h,b+vp(s,p,h))-b);
  }
  const PC=P.concat(C), sz=imageSize(PC,p,h), szH=imageSize(H,p,h);
  check(sz===imageSize(J,p,h)&&sz===imageSize(PC.concat(J),p,h),'named actual image mismatch');
  check(szH===imageSize(H.concat(PC),p,h)&&szH===sz*predicted,'clipped quotient mismatch');
  return [imageSize(P,p,h),imageSize(C,p,h),sz,szH];
}
const shown=[[5,3n,2n,2,'8,16,16,32'],[5,3n,2n,3,null],[5,3n,2n,4,'512,16384,32768,131072'],[5,4n,3n,2,'81,243,729,2187'],[5,67n,2n,4,'512,16384,32768,131072'],[5,67n,3n,2,'81,243,729,2187']];
for(const [m,u,p,h,want] of shown){const z=test(m,u,p,h);if(want)check(z.join()===want,'named check');console.log(m,String(u),String(p),h,z.join());}
let cases=0;
for(const m of [3,5,7,11,13])for(const u of [-1n,1n,3n,4n,6n,8n,12n])for(const p of [2n,3n,5n,7n])if(gcd((u<0n?-u:u),p)===1n)for(let h=1;h<=5;h++){test(m,u,p,h);cases++;}
console.log('ambient checks:',cases);
