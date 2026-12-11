// AP169: simultaneous exact high-depth reciprocal-sum tests.
// Node.js BigInt, no external dependencies. Coefficients are canonical residues.
"use strict";
const assert=(x,msg="assert")=>{if(!x)throw Error(msg)};
const mod=(a,M)=>(a%M+M)%M;
function inv(a,M){let b=M,u=1n,v=0n;a=mod(a,M);while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}assert(a===1n,"nonunit");return mod(u,M)}
function pow(a,n,M){let x=1n;for(a=mod(a,M);n;n>>=1n,a=a*a%M)if(n&1n)x=x*a%M;return x}
function batchInv(xs,M){let P=[1n];for(let x of xs)P.push(P[P.length-1]*x%M);let u=inv(P[P.length-1],M),ys=Array(xs.length);for(let i=xs.length-1;i>=0;i--){ys[i]=u*P[i]%M;u=u*xs[i]%M}return ys}
function conv(A,B,M,n=A.length+B.length-1){
 A=A.slice(0,n);B=B.slice(0,n);if(!A.length||!B.length||!n)return[];
 let N=Math.min(n,A.length+B.length-1),bits=BigInt(2*M.toString(2).length+Math.min(A.length,B.length).toString(2).length+2);
 let X=0n,Y=0n;for(let i=A.length-1;i>=0;i--)X=(X<<bits)+mod(A[i],M);
 for(let i=B.length-1;i>=0;i--)Y=(Y<<bits)+mod(B[i],M);
 let Z=X*Y,mask=(1n<<bits)-1n,C=[];for(let i=0;i<N;i++){C.push((Z&mask)%M);Z>>=bits}return C;
}
function pinv(A,M,n){assert(A[0]===1n);let B=[1n];while(B.length<n){let d=Math.min(2*B.length,n),C=conv(A,B,M,d);while(C.length<d)C.push(0n);C=C.map(x=>mod(-x,M));C[0]=mod(C[0]+2n,M);B=conv(B,C,M,d);while(B.length<d)B.push(0n)}return B}
function product(ps,M,n){if(!ps.length)return[1n];if(ps.length===1)return ps[0].slice(0,n);let d=Math.floor(ps.length/2);return conv(product(ps.slice(0,d),M,n),product(ps.slice(d),M,n),M,n)}
function factorials(n,M){let f=[1n];for(let i=1;i<=n;i++)f.push(f[i-1]*BigInt(i)%M);let g=Array(n+1);g[n]=inv(f[n],M);for(let i=n;i>=1;i--)g[i-1]=g[i]*BigInt(i)%M;return[f,g]}
function batch(p,K,r){
 assert(p>=5&&p%2&&K>=2&&K%2===0&&r>=1&&r<=p-3&&K+r<p);
 let P=BigInt(p),M=P**BigInt(r+1),D=Math.floor((K+r)/2),J=Math.floor(r/2);
 let a=Array.from({length:(p-1)/2},(_,i)=>BigInt(2*i+1)),v=batchInv(a,M);
 let F=product(v.map(x=>[1n,mod(-x*x,M)]),M,D+1),dF=F.map((x,j)=>mod(-BigInt(j)*x,M)),S=conv(dF,pinv(F,M,D+1),M,D+1);
 while(S.length<D+1)S.push(0n);
 let [fac,ifac]=factorials(Math.max(K+r,r+1),M),twoinv=inv(2n,M),B=conv(Array.from({length:r+1},(_,i)=>ifac[i]*pow(twoinv,BigInt(i),M)%M),pinv(ifac.slice(1,r+2),M,r+1),M,r+1);
 for(let i=1;i<=r;i+=2)assert(B[i]===0n,"centered odd");
 let W=[0n,...S.slice(1).map((x,i)=>x*fac[2*i+1]%M)],C=Array.from({length:J+1},(_,j)=>B[2*j]*pow(2n*P,BigInt(2*j),M)%M).reverse();
 let V=conv(W,C,M,Math.floor(K/2)+J+1),out=[];
 for(let k=2;k<=K;k+=2)out.push(V[k/2+J]*ifac[k-1]%M*pow(2n,BigInt(k+1),M)%M);
 return{M,out,S,B};
}
function direct(p,K,r){
 const P=BigInt(p),M=P**BigInt(r+1);
 let bin=(n,k)=>{let b=1n;for(let j=1;j<=k;j++)b=b*BigInt(n-j+1)/BigInt(j);return b};
 let B=[1n];for(let i=1;i<=r;i++){let s=0n;for(let j=0;j<i;j++)s+=bin(i+1,j)*B[j];B.push(mod(-s*inv(BigInt(i+1),M),M))}
 let H=Array(K+r+1).fill(0n);for(let x=1n;x<P;x++){let q=inv(x,M),u=1n;for(let s=1;s<=K+r;s++){u=u*q%M;H[s]=(H[s]+u)%M}}
 let out=[];for(let k=2;k<=K;k+=2){let z=0n;for(let i=0;i<=r;i++)z+=(i%2?-1n:1n)*bin(k+i-1,i)*pow(P,BigInt(i),M)*B[i]*H[k+i];out.push(mod(z,M))}
 return out;
}
function isPrime(p){for(let d=2;d*d<=p;d++)if(p%d===0)return false;return p>1}
let checks=0,bands=0,deep=0,firsts=0,seconds=0;
for(let p=5;p<=151;p++)if(isPrime(p)){
 let rs=[...new Set([...Array.from({length:Math.min(8,p-3)},(_,i)=>i+1),Math.floor(p/4),Math.floor(p/2),p-3])].filter(r=>r>=1&&r<=p-3);
 for(let r of rs){let K=2*Math.floor((p-r-1)/2),a=batch(p,K,r),b=direct(p,K,r);assert(a.out.length===b.length);bands++;for(let j=0;j<b.length;j++){assert(a.out[j]===b[j],p+":"+r+":"+j);checks++;if(r>=p/4)deep++;if(r===1&&b[j]===0n)firsts++;if(r===2&&2*(j+1)+2<p-1&&b[j]===0n)seconds++}}
}
console.log(JSON.stringify({bands,checks,deep,firsts,seconds}));