"use strict";
// AT-1 full matching-place relation jet and exact local invariant quotient, BigInt arithmetic.
function exactFullJet(){
 const mod=(a,m)=>(a%m+m)%m,ok=(b,s)=>{if(!b)throw Error(s)},pow=(a,n,m)=>{let r=1n;for(;n>0n;n>>=1n,a=mod(a*a,m))if(n&1n)r=mod(r*a,m);return r},vp=x=>{if(!x)return Infinity;let t=0;while(!(x&1n)){x/=2n;t++;}return t;};
 function inv(a,m){a=mod(a,m);let b=m,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ok(a===1n,"inverse");return mod(u,m)}
 const N=16,unitM=1n<<BigInt(N), M=1n<<12n;
 function nome(a,c){let d=vp(a)-vp(16n*c);ok(d>0,"Tate depth");let u=mod((a/(1n<<BigInt(vp(a))))*inv((16n*c)/(1n<<BigInt(vp(16n*c))),unitM),unitM);
  function f(t){let z=1n;for(let j=1;(2*j-1)*d<N;j++)z=mod(z*(1n+pow(t,BigInt(2*j),unitM))*inv(1n+pow(t,BigInt(2*j-1),unitM),unitM),unitM);return z;}
  let z=u;for(let i=0;i<N+2;i++){let w=mod(u*pow(inv(f(mod((1n<<BigInt(d))*z,unitM)),unitM),8n,unitM),unitM);if(w===z){let b=mod(z%4n===1n?z:-z,unitM),v=1n,l=0n;while(v!==b&&l<(unitM/4n)){v=mod(v*5n,unitM);l++;}ok(v===b,"unit log");return [BigInt(d),l,z]}z=w;}throw Error("nome");
 }
 const cols=[nome(96n,215n),nome(96n**2n,215n**2n),nome(215n**2n-119n**2n,215n**2n)];
 ok(cols[0][0]===1n&&cols[0][1]%128n===85n,"AT-1 root");
 function mons(k){let a=[];for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++)for(let l=0;l<=k-i-j;l++)a.push([i,j,l]);return a}
 const bin=(n,r)=>{let v=1n;for(let i=1;i<=r;i++)v=v*BigInt(n-i+1)/BigInt(i);return v};
 function expMat(basis,k,chi,c2,c5){
   let shear=cols.map(([d,l])=>mod(2n*(d*c2+l*c5),M));
   return basis.map(beta=>basis.map(alpha=>{
      if(beta.some((x,i)=>x>alpha[i]))return 0n;
      let v=pow(chi,BigInt(k-alpha.reduce((a,b)=>a+b,0)+1),M);
      for(let i=0;i<3;i++)v=mod(v*bin(alpha[i],beta[i])*pow(shear[i],BigInt(alpha[i]-beta[i]),M),M);
      if(beta.every((v,i)=>v===alpha[i]))v=mod(v-1n,M);
      return v;
   }))
 }
 function smithRect(A,n,track=false){let a=A.map(r=>r.map(x=>mod(x,M))),v=[],V=track?Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(+(i===j)))):null;
  for(let k=0;k<Math.min(n,a.length);k++){let best=Infinity,bi=-1,bj=-1;for(let i=k;i<a.length;i++)for(let j=k;j<n;j++)if(vp(a[i][j])<best){best=vp(a[i][j]);bi=i;bj=j;}
   if(best>=12){if(track)throw Error("full rank at sufficient precision");break;}[a[k],a[bi]]=[a[bi],a[k]];for(let r of a)[r[k],r[bj]]=[r[bj],r[k]];if(V)for(let r of V)[r[k],r[bj]]=[r[bj],r[k]];
   let d=1n<<BigInt(best),u=inv(a[k][k]/d,M);for(let j=k;j<n;j++)a[k][j]=mod(a[k][j]*u,M);
   for(let i=k+1;i<a.length;i++){ok(a[i][k]%d===0n,"pivot");let c=a[i][k]/d;for(let j=k;j<n;j++)a[i][j]=mod(a[i][j]-c*a[k][j],M);}
   for(let j=k+1;j<n;j++){let c=a[k][j]/d;ok(a[k][j]%d===0n,"column pivot");for(let i=k;i<a.length;i++)a[i][j]=mod(a[i][j]-c*a[i][k],M);if(V)for(let i=0;i<n;i++)V[i][j]=mod(V[i][j]-c*V[i][k],M);}
   v.push(best);
  }return {v,V};
 }
 const gens=[[-1n,0n,0n],[5n,1n,0n],[1n,2n,0n],[1n,0n,1n]];
 const out=[];for(let k of [2,4,6,8]){let J=mons(k),U=J.filter(a=>a.filter(x=>x>0).length<=1),Q=J.filter(a=>a.filter(x=>x>0).length>=2);
 let exps=[U,J,Q].map(b=>smithRect(gens.flatMap(([c,x,y])=>expMat(b,k,c,x,y)),b.length).v);let l=exps.map(x=>x.reduce((s,v)=>s+v,0));let o={k,ranks:[U.length,J.length,Q.length],lengths:l,dualRestrictionCoker:l[0]+l[2]-l[1],invariants:exps.map(x=>Object.fromEntries([...new Set(x)].map(i=>[i,x.filter(y=>y===i).length])))};
 if(k<=4){const ker=b=>{let A=gens.flatMap(([c,x,y])=>expMat(b,k,c,x,y)),{v,V}=smithRect(A,b.length,true);ok(v.length===b.length,"rank");let K=v.map((e,j)=>V.map(r=>mod(r[j]*(1n<<BigInt(12-e)),M)));for(let x of K)for(let row of A)ok(mod(row.reduce((s,v,i)=>s+v*x[i],0n),M)===0n,"kernel generator");return K;};
 const Jker=ker(J),Qker=ker(Q),ids=Q.map(b=>J.findIndex(a=>String(a)===String(b))),I=Jker.map(x=>ids.map(i=>x[i]));
 const size=G=>smithRect(G,Q.length).v.reduce((s,v)=>s+12-v,0);
 let sz=size(I);ok(sz===l[1]-l[0],"projected invariant size");let sizes=[];for(let a=0;a<=5;a++)sizes.push(size(I.concat(Qker.map(v=>v.map(x=>mod(x*(1n<<BigInt(a)),M)))))-sz);
 ok(sizes[0]===o.dualRestrictionCoker&&sizes[5]===0,"quotient size");o.quotientPowerLengths=sizes;
 }out.push(o)}
 return {columns:cols.map(a=>a.map(String)),out}
}
console.log(JSON.stringify(exactFullJet(),null,2));
