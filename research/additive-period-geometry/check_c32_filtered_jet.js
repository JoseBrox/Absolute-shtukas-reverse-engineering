"use strict";
// AP161: AT-1 original joint coefficient, mixed-degree truncations. Actual AP155/A219–220 phases retained. Dyadic nome exponents certified mod 2^14 by check_c31_full_jet.js; their shears are certified mod 2^15, hence sufficient at the working precision 2^14.
function filteredJet(){
 const M=1n<<14n,mod=x=>(x%M+M)%M,ok=(b,s)=>{if(!b)throw Error(s)},pow=(a,n)=>{let r=1n;for(;n>0;n>>=1,a=mod(a*a))if(n&1)r=mod(r*a);return r},vp=x=>{if(!x)return Infinity;let t=0;while(!(x&1n)){x/=2n;t++;}return t;};
 function inv(a){a=mod(a);let b=M,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ok(a===1n,"inverse");return mod(u)}
 function mons(k){let a=[];for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++)for(let l=0;l<=k-i-j;l++)a.push([i,j,l]);return a}
 const bin=(n,r)=>{let v=1n;for(let i=1;i<=r;i++)v=v*BigInt(n-i+1)/BigInt(i);return v};
 function expMat(basis,k,chi,shear){
   return basis.map(beta=>basis.map(alpha=>{
      if(beta.some((x,i)=>x>alpha[i]))return 0n;
      let v=pow(chi,k-alpha.reduce((a,b)=>a+b,0)+1);
      for(let i=0;i<3;i++)v=mod(v*bin(alpha[i],beta[i])*pow(shear[i],alpha[i]-beta[i]));
      if(beta.every((v,i)=>v===alpha[i]))v=mod(v-1n);
      return v;
   }))
 }
 function smithRect(A,n,track=false){let a=A.map(r=>r.map(mod)),v=[],V=track?Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(+(i===j)))):null;
  for(let k=0;k<Math.min(n,a.length);k++){let best=Infinity,bi=-1,bj=-1;for(let i=k;i<a.length;i++)for(let j=k;j<n;j++)if(vp(a[i][j])<best){best=vp(a[i][j]);bi=i;bj=j;}
   if(best>=14){if(track)throw Error("full rank at sufficient precision");break;}[a[k],a[bi]]=[a[bi],a[k]];for(let r of a)[r[k],r[bj]]=[r[bj],r[k]];if(V)for(let r of V)[r[k],r[bj]]=[r[bj],r[k]];
   let d=1n<<BigInt(best),u=inv(a[k][k]/d);for(let j=k;j<n;j++)a[k][j]=mod(a[k][j]*u);
   for(let i=k+1;i<a.length;i++){ok(a[i][k]%d===0n,"pivot");let c=a[i][k]/d;for(let j=k;j<n;j++)a[i][j]=mod(a[i][j]-c*a[k][j]);}
   for(let j=k+1;j<n;j++){let c=a[k][j]/d;ok(a[k][j]%d===0n,"column pivot");for(let i=k;i<a.length;i++)a[i][j]=mod(a[i][j]-c*a[i][k]);if(V)for(let i=0;i<n;i++)V[i][j]=mod(V[i][j]-c*V[i][k]);}
   v.push(best);
  }return {v,V};
 }
 let k=4,full=mons(k),U=full.filter(a=>a.filter(x=>x>0).length<=1);
 let out=[];
 for(let p of [2,3,5,7,17,43])for(let t of [2,3,4]){
   let J=full.filter(a=>a.filter(x=>x>0).length<=1||a.reduce((s,x)=>s+x,0)<=t),Q=J.filter(a=>a.filter(x=>x>0).length>=2);
   let m=[5,17].includes(p)?2:1, gens=[[BigInt(p),[0n,0n,BigInt((p-1)*(m-1)/m)]],[1n,[2n,2n*BigInt(p),4n]]];
   if(p===2){let cols=[[1n,6741n],[6n,5706n],[2n,11489n]]; gens=[[-1n,0n,0n],[5n,1n,0n],[1n,2n,0n],[1n,0n,1n]].map(([c,x,y])=>[mod(c),cols.map(([d,l])=>mod(2n*(d*x+l*y)))]);}
   const ker=b=>{let A=gens.flatMap(([c,s])=>expMat(b,k,c,s)),{v,V}=smithRect(A,b.length,true);ok(v.length===b.length,"rank");let K=v.map((e,j)=>V.map(r=>mod(r[j]*(1n<<BigInt(14-e)))));for(let x of K)for(let row of A)ok(mod(row.reduce((s,v,i)=>s+v*x[i],0n))===0n,"kernel generator");return {v,K};};
   let [u,j,q]=[U,J,Q].map(ker),l=[u,j,q].map(x=>x.v.reduce((s,v)=>s+v,0));
   let ids=Q.map(b=>J.findIndex(a=>String(a)===String(b))),I=j.K.map(x=>ids.map(i=>x[i]));
   const size=G=>smithRect(G,Q.length).v.reduce((s,v)=>s+14-v,0);
   let sz=size(I);ok(sz===l[1]-l[0],"projected invariant size");let sizes=[];for(let a=0;a<=7;a++)sizes.push(size(I.concat(q.K.map(v=>v.map(x=>mod(x*(1n<<BigInt(a)))))))-sz);
   ok(sizes[0]===l[0]+l[2]-l[1]&&sizes[7]===0,"quotient size");
   out.push({p,t,rank:J.length,lengths:l,quotientPowerLengths:sizes});
 }
 return out;
}
console.log(JSON.stringify(filteredJet(),null,2));
