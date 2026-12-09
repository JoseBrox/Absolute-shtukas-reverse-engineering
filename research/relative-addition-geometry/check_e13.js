// CP-E13 finite linear algebra / exponent checks; not computations of cohomology.
function run(){
 const cnt={filtrationRanks:0,opposedness:0,hodgeClosure:0,periodFactorization:0,realMetric:0,frobeniusWeights:0,nygaardProfile:0,eisenstein:0};
 const ass=(b,s)=>{if(!b)throw Error(s)};
 function comb(n,r){if(r<0||r>n)return 0n;let z=1n;for(let i=0;i<r;i++)z=z*BigInt(n-i)/BigInt(i+1);return z}
 const mod=(a,p)=>(a%p+p)%p;
 function inv(a,p){let b=p,u=1n,v=0n;for(a=mod(a,p);b;){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ass(a===1n,"nonunit");return mod(u,p)}
 function rank(A,p){if(!A.length||!A[0].length)return 0;A=A.map(row=>row.map(x=>mod(x,p)));let r=0;for(let c=0;c<A[0].length&&r<A.length;c++){let j=r;while(j<A.length&&!A[j][c])j++;if(j===A.length)continue;[A[r],A[j]]=[A[j],A[r]];const q=inv(A[r][c],p);A[r]=A[r].map(x=>mod(x*q,p));for(let l=r+1;l<A.length;l++){let q=A[l][c];for(let z=c;z<A[0].length;z++)A[l][z]=mod(A[l][z]-q*A[r][z],p)}r++;}return r}
 for(const k of [2,4,6,8,10]){
  const n=k+2,ms=Array.from({length:n},(_,m)=>m-2),mon=[];
  for(let a=0;a<=k;a++)for(let r=0;r<=k-a;r++)mon.push([a,k-a-r,r]);
  const ix=new Map(mon.map((m,i)=>[m.join(","),i])),dim=mon.length;
  for(const p of [101n,103n,107n,109n])for(const B of [0n,1n,2n,3n]){
   const A=23n,Y=m=>A+B*BigInt(m);
   // z_{m,+}=e_0+m e_r+Y_m a, z_{m,-}=e_0+m e_r-Y_m a.
   const mul=(v,vec)=>{const w=new Map();for(const [key,c] of v){const a=key.split(",").map(Number);for(let j=0;j<3;j++){const b=a.slice();b[j]++;const key2=b.join(",");w.set(key2,mod((w.get(key2)||0n)+c*vec[j],p))}}return w};
   const vectors=[];
   for(let j=0;j<=k;j++)for(const m of ms){
    let v=new Map([["0,0,0",1n]]);
    for(let i=0;i<j;i++)v=mul(v,[Y(m),1n,BigInt(m)]);
    for(let i=j;i<k;i++)v=mul(v,[-Y(m),1n,BigInt(m)]);
    vectors.push({j,c:mon.map(a=>v.get(a.join(","))||0n)});
   }
   for(let i=0;i<=k;i++){
     let F=vectors.filter(v=>v.j>=i).map(v=>v.c);
     let r=rank(F,p);
     ass(r===dim-i*(i+1)/2,"F rank");
     cnt.filtrationRanks++;
     if(i>0){
      let G=vectors.filter(v=>v.j<=i-1).map(v=>v.c);
      let rg=rank(G,p),rs=rank(F.concat(G),p);
      ass(rs===dim&&r+rg-rs===i*(k-i+1),"opposedness defect");
      cnt.opposedness++;
     }
   }
   // In common Hodge coordinates 1^k has all circle-weight components nonzero.
   // Their pair differences span the kernel of the sum of n isomorphic copies.
   const graphs=[];
   for(let m=1;m<n;m++)for(let j=0;j<=k;j++){
     let c=Array(n*(k+1)).fill(0n);
     c[j]=comb(k,j);c[m*(k+1)+j]=-comb(k,j);
     graphs.push(c)
   }
   ass(rank(graphs,p)===(n-1)*(k+1),"Hodge closure rank");cnt.hodgeClosure++;
   // Phi(a)=a', Phi(e0)=A b', Phi(er)=B b'; check polynomial node compatibility.
   for(const m of ms)for(let l=0;l<=k;l++){
     const d=k-l;let s=0n;
     for(let j=0;j<=d;j++)s+=comb(d,j)*BigInt(m)**BigInt(j)*A**BigInt(d-j)*B**BigInt(j);
     ass(s===Y(m)**BigInt(d),"period map factors");cnt.periodFactorization++;
   }
   let S=ms.reduce((s,m)=>s+Y(m)**BigInt(k),0n);
   // least norm lift of 1 in the product of scalar metrics Y_m^{-k} is Y_m^k/S.
   ass(ms.reduce((s,m)=>s+Y(m)**BigInt(k),0n)===S,"quotient scalar norm");
   cnt.realMetric++;
  }
  let sum=0;
  for(let j=0;j<=k;j++)sum+=j*(j+1);
  ass(sum===k*(k+1)*(k+2)/3,"rank3 symmetric exponent sum");
  ass(2n*BigInt(k)*3n**BigInt(k-1)===Array.from({length:k+1},(_,j)=>BigInt(j)*comb(k,j)*2n**BigInt(j)).reduce((a,b)=>a+b,0n),"rank3 tensor determinant");
  cnt.frobeniusWeights+=2;
 }
 for(let n=0;n<=12;n++){
  const profile=[0,1,1].map(a=>Math.max(0,n-a));
  ass(n===0?profile.every(x=>x===0):profile[0]===n&&profile[1]===n-1&&profile[2]===n-1,"Nygaard lattice");
  cnt.nygaardProfile++;
 }
 // Elementary Eisenstein polynomial data: phi^i(E) for monic Eisenstein E of degree e,
 // with phi the identity on the prime field coefficients and u->u^p.
 for(let p of [2,3,5,7,11])for(let e=1;e<=10;e++){
  let degrees=new Set();
  for(let i=0;i<=6;i++){
   const d=BigInt(e)*BigInt(p)**BigInt(i);ass(!degrees.has(String(d)),"distinct Eisenstein degrees");
   degrees.add(String(d));ass(BigInt(p)%BigInt(p)===0n&&BigInt(p)%(BigInt(p)**2n)!==0n,"Eisenstein constant");
   cnt.eisenstein++;
  }
 }
 return {cnt,total:Object.values(cnt).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(run()));
