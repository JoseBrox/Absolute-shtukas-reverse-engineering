"use strict";
// AP162: exact truncated nome and rational root tests. See proof for precision.
function relationJets(){
 const N=96,M=1n<<BigInt(N),m=12;
 const mod=x=>(x%M+M)%M;
 const inv=x=>{let a=mod(x),b=M,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("inverse");return mod(u)};
 const constant=x=>[mod(x),...Array(m).fill(0n)],one=constant(1n),zero=constant(0n),z=[0n,1n,...Array(m-1).fill(0n)];
 const add=(a,b)=>a.map((x,i)=>mod(x+b[i])),scale=(a,c)=>a.map(x=>mod(c*x)),sub=(a,b)=>add(a,scale(b,-1n)),mul=(a,b)=>a.map((_,i)=>mod(a.slice(0,i+1).reduce((s,x,j)=>s+x*b[i-j],0n)));
 const ip=a=>{let b=constant(inv(a[0]));for(let i=1;i<=m;i++)b[i]=mod(-b[0]*a.slice(1,i+1).reduce((s,x,j)=>s+x*b[i-1-j],0n));return b};
 const pw=(a,n)=>{let b=one;for(;n>0n;n>>=1n,a=mul(a,a))if(n&1n)b=mul(a,b);return b};
 const vp=x=>{x=mod(x);if(!x)return N;let v=0;while(x%2n===0n){x/=2n;v++}return v};
 const eq=(a,b)=>a.every((x,i)=>x===b[i]);
 const u0=scale(add(one,z),3n*inv(215n));
 const us=[u0,mul(u0,u0),mul(u0,sub(one,scale(u0,16n)))],ds=[1,6,2];
 const nome=(u,d)=>{let y=u;for(let step=0;step<100;step++){
 let t=scale(y,1n<<BigInt(d)),f=one,tj=t,tsq=mul(t,t);
 for(let j=1;(2*j-1)*d<N;j++,tj=mul(tj,tsq))f=mul(f,mul(add(one,mul(tj,t)),ip(add(one,tj))));
 let v=mul(u,pw(ip(f),8n));if(eq(y,v))return y;y=v;}throw Error("nome")};
 const ys=us.map((u,i)=>nome(u,ds[i]));
 const logs=ys.map(y=>{let b=mod(y[0]%4n===1n?y[0]:-y[0]),v=1n,l=0n,p=5n;for(let j=0;j<N-2;j++){let mask=(1n<<BigInt(j+3))-1n;if((v&mask)!==(b&mask)){v=mod(v*p);l+=1n<<BigInt(j)}if((v&mask)!==(b&mask))throw Error("log digit");p=mod(p*p)}if(v!==b)throw Error("log");return l});
 const r=[6n*logs[2]-2n*logs[1],2n*logs[0]-logs[2],logs[1]-6n*logs[0]].map(x=>(x%(M/4n)+M/4n)%(M/4n));
 const U=ys.map(y=>pw(scale(y,inv(y[0])),2n));
 const T=U.reduce((p,a,i)=>mul(p,pw(a,r[i])),one);
 const v=T.map(vp);if(logs.map(x=>String(x%16384n)).join(",")!=="6741,5706,11489"||v[1]!==5)throw Error("AKS28 check");
 const W=sub(T,one),Wpow=[one];for(let j=1;j<=m;j++)Wpow.push(mul(Wpow[j-1],W));
 const roots=[];
 for(let n=1;n<=5;n++){
   let Mroot=1n<<BigInt(n),fac=1n,num=1n,terms=[];
   for(let j=1;j<=m;j++){fac*=BigInt(j);num=mod(num*(1n-BigInt(j-1)*Mroot));let f=vp(fac);terms.push([num*inv(fac>>BigInt(f)),n*j+f]);}
   let vv=[0];
   for(let i=1;i<=m;i++){let D=terms[i-1][1];if(D+6>=N-2-4)throw Error("precision");let x=0n;for(let j=1;j<=i;j++){let [a,b]=terms[j-1];x+=a*(1n<<BigInt(D-b))*Wpow[j][i]}vv.push(vp(x)-D)}
   let first=vv.findIndex(x=>x<0);roots.push({n,firstNonintegralCoefficient:first<0?null:first,coefficientValuations:vv});
 }
 return {N,m,logs:logs.map(x=>String(x%16384n)),relation:r.map(x=>String(x%16384n)),coefficientsMod65536:T.map(x=>String(x%65536n)),valuations:v,roots};
}
console.log(JSON.stringify(relationJets(),null,2));
