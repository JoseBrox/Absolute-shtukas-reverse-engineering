// CP-075 exact finite regression; actual nome residues, not a higher-prismatic computation.
function verifyJets(){
 const mod=(a,m)=>(a%m+m)%m;
 function vp(x,p){if(!x)return Infinity;let t=0;while(x%p===0n){x/=p;t++}return t}
 const bin=(n,r)=>{if(r<0||r>n)return 0n;let v=1n;for(let i=1;i<=r;i++)v=v*BigInt(n-i+1)/BigInt(i);return v};
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
 const inv=(x,m)=>{let a=mod(x,m),b=m,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("inverse");return mod(u,m)};
 function pow(a,e,m){let z=1n;for(;e>0n;e>>=1n,a=mod(a*a,m))if(e&1n)z=mod(z*a,m);return z}
 const ok=(b,msg)=>{if(!b)throw Error(msg)};
 function frac(a,b=1n){let g=gcd(a,b);if(b<0n)g=-g;return[a/g,b/g]}
 function sub(a,b){return frac(a[0]*b[1]-b[0]*a[1],a[1]*b[1])}
 function split(x,p){let d=vp(x[0],p)-vp(x[1],p);return[d,d>=0?frac(x[0],x[1]*p**BigInt(d)):frac(x[0]*p**BigInt(-d),x[1])]}
 function nome(x,p,N){
  let [d,u]=split(frac(x[0],16n*x[1]),p);ok(d>0,"Tate");let m=p**BigInt(N);u=mod(u[0]*inv(u[1],m),m);
  function f(t){let z=1n;for(let j=1;(2*j-1)*d<N;j++)z=mod(z*(1n+pow(t,BigInt(2*j),m))*inv(1n+pow(t,BigInt(2*j-1),m),m),m);return z}
  let z=u;for(let i=0;i<N+2;i++){let w=mod(u*pow(inv(f(mod(p**BigInt(d)*z,m)),m),8n,m),m);if(w===z)return[d,z];z=w}
  throw Error("nome not stabilized")
 }
 function logunit(u,p,N){
  const m=p**BigInt(N);let z=p===2n?(u%4n===1n?u:-u):pow(u,p-1n,m);let w=mod(z-1n,m),s=0n;
  for(let j=1;j<=2*N+2;j++){let v=vp(BigInt(j),p),q=p**BigInt(v),num=pow(w,BigInt(j),m*q);ok(num%q===0n,"log divisibility");s=mod(s+(j%2?1n:-1n)*(num/q)*inv(BigInt(j)/q,m),m)}
  return p===2n?s:mod(s*inv(p-1n,m),m)
 }
 const count={nome:0,jetContent:0,oddSmith:0,phase:0,degreeBound:0};const results=[];
 function smith(A){
  const M=2n**48n;let a=A.map(r=>r.map(x=>mod(x,M))),v=[];
  for(let k=0;k<a.length;k++){
   let best=Infinity,bi=-1,bj=-1;for(let i=k;i<a.length;i++)for(let j=k;j<a.length;j++)if(vp(a[i][j],2n)<best){best=vp(a[i][j],2n);bi=i;bj=j;}
   if(!Number.isFinite(best))throw Error("precision");
   [a[k],a[bi]]=[a[bi],a[k]];for(let i=0;i<a.length;i++)[a[i][k],a[i][bj]]=[a[i][bj],a[i][k]];
   let d=2n**BigInt(best),u=inv(a[k][k]/d,M);for(let j=k;j<a.length;j++)a[k][j]=mod(a[k][j]*u,M);
   for(let i=k+1;i<a.length;i++){ok(a[i][k]%d===0n,"pivot");let c=a[i][k]/d;for(let j=k;j<a.length;j++)a[i][j]=mod(a[i][j]-c*a[k][j],M)}
   for(let j=k+1;j<a.length;j++){let c=a[k][j]/d;for(let i=k;i<a.length;i++)a[i][j]=mod(a[i][j]-c*a[i][k],M)}
   v.push(best);
  }return v;
 }
 function matrix(k,p,t){
  const n=1+3*k,A=Array.from({length:n},()=>Array(n).fill(0n));
  const idx=(j,i)=>j===0?0:1+3*(j-1)+i;
  A[0][0]=2n**BigInt(t*k);
  for(let j=1;j<=k;j++){
   let scale=2n**BigInt(t*(k-j)),a=BigInt(p);
   A[idx(j,0)][idx(j,0)]=scale;
   A[idx(j,0)][idx(j,1)]=scale*a**BigInt(j);A[idx(j,1)][idx(j,1)]=scale*BigInt(j)*a**BigInt(j-1);
   for(let l=0;l<=j;l++)A[idx(l,0)][idx(j,2)]=scale*bin(j,l)*2n**BigInt(l)*BigInt(t)**BigInt(j-l);
   for(let l=1;l<=j;l++)A[idx(l,2)][idx(j,2)]=scale*BigInt(j)*bin(j-1,l-1)*2n**BigInt(l-1)*BigInt(t)**BigInt(j-l);
  }
  return A;
 }
 const N=16;
 for(let [p,A,C] of [[2n,96n,215n],[3n,96n,215n],[5n,215n,96n],[7n,119n,215n],[17n,119n,215n],[43n,215n,96n]]){
  let x=frac(A,C),xx=frac(A**p,C**p),yy=sub(frac(1n),frac((C-A)**p,C**p));
  const s=p===2n?4n:p,M=p**BigInt(N),m=M/s;
  const cols=[x,xx,yy].map(t=>{let [d,u]=nome(t,p,N),l=logunit(u,p,N);ok(l%s===0n,"normalized log");count.nome++;return {d:BigInt(d),u,l:l/s}});
  const D=(i,j)=>mod(cols[i].d*cols[j].l-cols[j].d*cols[i].l,m);
  const vv=[D(1,2),-D(0,2),D(0,1)].map(z=>vp(mod(z,m),p));
  ok(vv.every(v=>Number.isFinite(v))&&Math.min(...vv)===0,"primitive relation");
  const j0=vv.findIndex(v=>v===0),others=vv.filter((_,i)=>i!==j0),a=Math.min(...others),b=Math.max(...others);
  let jets=[];
  for(let L=0;L<=4;L++){
   const exps=[];
   for(let j=2;j<=4;j++){let mn=Infinity;for(let i=1;i<j;i++)mn=Math.min(mn,vp(bin(j,i),p)+i*a+(j-i)*b);
    for(let l=1;l<=Math.min(L,j);l++)mn=Math.min(mn,vp(bin(j,l),p)+(j-l)*a);exps.push(mn);}
   jets.push({L,exps,sum:exps.reduce((a,b)=>a+b,0)});
  }
  let phase=null,smith4=null;
  if(p!==2n){
   const ord=p-1n,m2=2n**BigInt(vp(ord,2n)),odd=ord/m2;
   const root=cols[0].u%p;
   const d0=cols[1].d/cols[0].d,d1=cols[2].d/cols[0].d;ok(d0===p&&d1===2n,"odd contact");
   const u0=mod(pow(cols[1].u,2n,p)*inv(pow(root,2n*d0,p),p),p);
   const u1=mod(pow(cols[2].u,2n,p)*inv(pow(root,2n*d1,p),p),p);
   ok(pow(u0,odd,p)===1n,"first endpoint relative torsion");
   let w=pow(u1,odd,p),t=0;while(w!==1n){w=pow(w,2n,p);t++;ok(t<=vp(ord,2n),"phase order")}count.phase+=2;
   ok(t===([5n,17n].includes(p)?1:0),"phase order actual");
   for(let k=1;k<=8;k++){let v=smith(matrix(k,p,t));let expected=Array.from({length:k},(_,i)=>2*vp(BigInt(i+1),2n)+i).reduce((a,b)=>a+b,0)+t*(k+3*k*(k-1)/2);ok(v.reduce((a,b)=>a+b,0)===expected,"determinant");if(k===4)smith4=v;count.oddSmith++}
   phase={u0:String(u0),u1:String(u1),t};
  }
  results.push({p:String(p),minors:vv,jets,phase,smith4});
 }
 for(let p of [2n,3n,5n,7n])for(let a=0;a<=3;a++)for(let b=a;b<=4;b++)for(let j=2;j<=20;j++){
  const mn0=Math.min(...Array.from({length:j-1},(_,i)=>vp(bin(j,i+1),p)+(i+1)*a+(j-i-1)*b));
  for(let L=1;L<=j;L++){
   let m=mn0;for(let l=1;l<=L;l++)for(let u=0;u<=j-l;u++)m=Math.min(m,vp(bin(j,l)*bin(j-l,u),p)+u*a+(j-l-u)*b);
   let predicted=Math.min(mn0,...Array.from({length:L},(_,i)=>vp(bin(j,i+1),p)+(j-i-1)*a));
   ok(m===predicted,"jet content");if(L===j)ok(m===0,"all jets primitive");count.jetContent++;
  }
 }
 for(const p of [2n,3n,5n,7n,11n])for(let e=1;e<=48;e++)if(48%e===0)for(let N=1;N<=32;N++){
  const d=e-1+e*vp(BigInt(e),p);ok(N*d+N-1===N*(d+1)-1,"root refinement determinant");
  ok(d+1<=e*(1+(p===2n?4:p===3n?1:0)),"different bound");count.degreeBound++;
 }
 return {count,results,total:Object.values(count).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(verifyJets(),null,2));
