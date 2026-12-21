"use strict";
function det(a){
 a=a.map(r=>r.slice());let prev=1n,sgn=1n;
 for(let k=0;k<a.length-1;k++){
  let j=k;while(j<a.length&&!a[j][k])j++;if(j===a.length)return 0n;
  if(j!==k){[a[j],a[k]]=[a[k],a[j]];sgn=-sgn;}
  const b=a[k][k];for(let i=k+1;i<a.length;i++)for(let j=k+1;j<a.length;j++){
    const c=b*a[i][j]-a[i][k]*a[k][j];if(c%prev)throw Error("division");a[i][j]=c/prev;
  }prev=b;
 }return sgn*a.at(-1).at(-1);
}
function mul(a,b){const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c;}
function powers(q,n,N){let f=[1n];for(let i=0;i<n;i++)f=mul(f,[-(q**BigInt(i)),1n]);let v=Array(n).fill(0n);v[0]=1n;const V=[];
 for(let i=0;i<N;i++){V.push(v);const a=v.at(-1);v=[0n,...v.slice(0,n-1)].map((x,j)=>x-a*f[j]);}return V;
}
function abs(a){return a<0n?-a:a;}
function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a);}
function choose(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x;}
const c3=n=>n*(n-1)*(n-2)/6;
let gen=0,fiber=0;
for(const q of [-3n,-2n,2n,3n])for(let m=1;m<=5;m++)for(let n=1;n<=5;n++){
 const N=m*n, X=powers(q,m,N),Y=powers(q**BigInt(m),n,N);
 const M=X.map((r,j)=>r.flatMap(x=>Y[j].map(y=>x*y)));
 let expect=1n;for(let d=1;d<N;d++)if(d%m)expect*=(q**BigInt(d)-1n)**BigInt(d<m?(n-1)*d:N-d);
 let e=c3(N)-n*c3(m)-m*m*c3(n);
 const got=det(M);
 if(abs(got*q**BigInt(Math.max(-e,0)))!==abs(expect*q**BigInt(Math.max(e,0))))throw Error("generic determinant");gen++;
}
for(let m=1;m<=12;m++)for(let n=1;n<=12;n++){
 let A=Array(m*n).fill(0n);A[0]=1n;
 for(let d=0;d<m+n;d++){
  let want=0n;for(let i=0;i<=d;i++)if(i<m&&d-i<n)want=gcd(want,choose(d,i));
  if(A.reduce(gcd,0n)!==want)throw Error("fiber gcd");
  const C=Array(m*n).fill(0n);
  for(let i=0;i<m;i++)for(let j=0;j<n;j++)
   for(const [a,b] of [[1,0],[0,1],[1,1]])if(i+a<m&&j+b<n)C[(i+a)*n+j+b]+=A[i*n+j];
  A=C;fiber++;
 }
}
console.log(gen+" generic determinants and "+fiber+" integral fiber columns");
