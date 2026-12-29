'use strict';
function ck(b,m){if(!b)throw Error(m);}
function trim(a){while(a.length&&a.at(-1)===0n)a.pop();return a;}
const add=(a,b,s=1n)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+s*(b[i]??0n)));
function mul(a,b){let r=Array(a.length+b.length).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return trim(r);}
const shift=(a,n)=>a.length?Array(n).fill(0n).concat(a):[];
function down(a,n){ck(a.slice(0,n).every(x=>x===0n),'unexpected Laurent term');return a.slice(n);}
function div(a,b){if(!a.length)return [];let r=a.slice(),c=Array(Math.max(0,a.length-b.length+1)).fill(0n);
 for(let j=c.length-1;j>=0;j--){c[j]=r[j+b.length-1];for(let i=0;i<b.length;i++)r[j+i]-=c[j]*b[i];}
 ck(r.every(x=>x===0n),'nonintegral division');return trim(c);}
const phi=[null];for(let n=1;n<8;n++){let f=Array(n+1).fill(0n);f[0]=-1n;f[n]=1n;for(let i=1;i<n;i++)if(n%i===0)f=div(f,phi[i]);phi.push(f);}
const bb=[[1n]];for(let i=1;i<8;i++)bb.push(mul(bb[i-1],phi[i]));
const G=[[[1n]]];for(let n=1;n<8;n++)G.push(Array.from({length:n+1},(_,k)=>add(G[n-1][k-1]??[],shift(G[n-1][k]??[],k))));
const N=(n,k)=>shift(G[n][k]??[],k*(k-1)/2);
const B=[-1n,0n,0n,0n,1n],hf=mul(B,phi[3]);
function v(f,q){return f.reduceRight((s,c)=>s*q+c,0n);}
const columns=[];
for(let k=0;k<8;k++){
 const delta=Array.from({length:4},(_,i)=>shift(mul(bb[k],add(N(i+4,k),N(i,k),-1n)),4));
 const z=[];
 for(let i=0;i<4;i++){let g=delta[i];for(let j=0;j<i;j++)g=add(g,mul(N(i,j),z[j]),-1n);z.push(down(g,i*(i-1)/2));}
 const f=[div(z[1],B),div(z[2],B),div(z[3],hf)];
 const vals=[v(f[0],1n)];for(let i=1;i<3;i++){let x=v(f[i],1n),y=v(f[i],-1n);ck((y-x)%2n===0n,'wrong target basis');vals.push(x,(y-x)/2n);}
 columns.push(vals);console.log(k,vals.join());
}
const q=c=>[c[0],c[1],-c[1]-c[2],c[3],-c[3]-c[4]];
function det(cs){if(cs.length===0)return 1n;return cs.reduce((d,c,i)=>d+(i%2?-1n:1n)*c[0]*det(cs.filter((_,j)=>i!==j).map(x=>x.slice(1))),0n);}
const a=det(columns.slice(2,7)),b=det([columns[3],columns[5],columns[6],columns[7],q(columns[7])]);ck(a===-312n&&b===-70875n,'minors');ck(columns.every(c=>c[1]%3n===0n&&q(c)[1]%3n===0n),'x2 ideal');
function gcd0(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
const raw=columns.slice(2), g0=raw.reduce((g,_,j)=>gcd0(g,det(raw.filter((_,k)=>k!==j))),0n);ck(g0===6n,'wrong raw lattice index');
console.log('minors',String(a),String(b),'unclosed source index',String(g0));

{
/* Cap utilities from the G2710 exact checker; target coefficients below are the composite ones. */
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
function test4(u,p,h){
 const M=p**BigInt(h),F=frame(4,u,M),G=frame(2,pow(u,4,M),M);
 const P=clusters(8,u,p,h), left=clusters(4,u,p,h),right=clusters(2,pow(u,4,M),p,h);
 const C=left.flatMap(c=>right.map(e=>tens(c,e))), H=[],J=[];
 const b=mod(pow(u,4,M)-1n,M), z=[b,b,b,mod(b*poly(cyclo[3],u,M),M)];
 let bi=1n;
 for(let i=0;i<4;i++){if(i>0)bi=mod(bi*poly(cyclo[i],u,M),M);const f=tens(F[i],G[0]).map(x=>x*bi),g=tens(F[i],G[1]).map(x=>x*z[i]);
  H.push(f,g);
  const c=i===2&&p===3n&&mod(u,3n)===1n?3n:1n;
  J.push(f,g.map(x=>x*c));
 }
 const actual=imageSize(P.concat(C),p,h), clipped=imageSize(H,p,h);
 check(actual===imageSize(J,p,h)&&actual===imageSize(P.concat(C,J),p,h),'named actual image mismatch');
 check(clipped===imageSize(H.concat(P,C),p,h),'clipped image does not contain actual');
 const expected=p===3n&&mod(u-1n,3n)===0n&&h>vp(b,p,h)?3n:1n;
 check(clipped===actual*expected,'composite repair ratio');
 return [actual,clipped];
}
let cases=0;
for(const u of [-3n,-2n,-1n,1n,2n,3n,4n,5n,7n,8n,12n])for(const p of [2n,3n,5n,7n])if(u%p!==0n)for(let h=1;h<=6;h++){test4(u,p,h);cases++;}
for(let h=1;h<=4;h++)console.log('q=4 at 3 depth',h,test4(4n,3n,h).join(','));
console.log('actual cap checks',cases);
}
