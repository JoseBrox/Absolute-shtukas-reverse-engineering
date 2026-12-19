// Exact restricted-growth walk certificate. Run with Node.js. No dependencies.

const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;};
const norm=r=>{let g=r.reduce(gcd,0n);if(!g)return r;const s=r.find(x=>x);return r.map(x=>s<0n?-x/g:x/g);};
const elim=(rows,n)=>{
 let r=0, a=rows.map(norm);
 for(let c=0;c<n;c++){let t=a.findIndex((x,i)=>i>=r&&x[c]);if(t<0)continue;[a[r],a[t]]=[a[t],a[r]];
 for(let j=0;j<a.length;j++)if(j!==r&&a[j][c]){const v=a[r][c],w=a[j][c];a[j]=norm(a[j].map((x,k)=>v*x-w*a[r][k]));}
 r++;}
 if(a.some(x=>x.slice(0,n).every(y=>!y)&&x[n]))return null;
 if(a.some(x=>x.slice(0,n).filter(Boolean).length===1&&x[n]>=x.slice(0,n).find(Boolean)))return null;
 return a.slice(0,r);
};
function run(K,limit){
 const m=Array.from({length:K},()=>[]);let n=0;for(let i=0;i<K;i++)for(let j=i+1;j<K;j++)m[i][j]=m[j][i]=n++;

 const vecs=[];
 function rec(c,s){if(c.length===K){if(s===0&&c.some(Boolean)&&c.find(x=>x)>0)vecs.push(c);return;}
 for(let x=-3;x<=3;x++)rec([...c,x],s+x);}
 rec([],0);
 const conditions=vecs.map(c=>{
  const lin=Array(n+1).fill(0n);
  for(let i=0;i<K;i++){lin[n]+=BigInt(c[i]*c[i]);for(let j=i+1;j<K;j++)lin[m[i][j]]=BigInt(2*c[i]*c[j]);}
  const nulls=Array.from({length:K},(_,i)=>{const a=Array(n+1).fill(0n);a[n]=BigInt(c[i]);for(let j=0;j<K;j++)if(i!==j)a[m[i][j]]=BigInt(c[j]);return a;});
  return [lin,nulls];
 });
 const force=(f,a)=>{
  f=f.slice();
  for(const z of a){const p=z.slice(0,n).findIndex(Boolean);const t=f[p];if(!t)continue;const k=z[p];
   for(let i=0;i<n;i++)f[i]=k*f[i]-t*z[i];
   f[n]=k*f[n]+t*z[n];
  }
  return f.slice(0,n).some(Boolean)?null:f[n];
 };
 const psd=a=>{
  for(const [f,d] of conditions){const w=force(f,a);if(w!==null && (w<0n||(w===0n&&d.some(x=>{const y=force(x,a);return y!==null&&y!==0n;}))))return false;}
  return true;
 };
 let states=[{w:[0],C:[1,...Array(K-1).fill(0)],U:1,a:[]}];
 let rounds=[];
 for(let len=2;len<=limit;len++){
 let b=[];for(const {w,C,U,a} of states)for(let k=0;k<Math.min(U+1,K);k++){
  if(k===w.at(-1))continue;
  const r=Array(n+1).fill(0n);
  for(let i=0;i<U;i++)if(i!==k)r[m[i][k]]=BigInt(C[i]);r[n]=-BigInt(C[k]);
  const z=elim([...a,r],n);if(!z||!psd(z))continue;
  const v=C.slice();v[k]++;b.push({w:[...w,k],C:v,U:Math.max(U,k+1),a:z});
 }
 states=b;rounds.push([len,b.length]);if(!b.length)break;
 }
 return {rounds,examples:states.map(s=>({w:s.w,rows:s.a.map(r=>r.map(String))}))};
}

const assert=(x,msg="verification failed")=>{if(!x)throw new Error(msg);};
const upper5={
 "0123024021":[[-12,2,-10,8,12],[-12,1,3,-4,12]],
 "0123024032":[[-2,-12,5,5,4],[-2,-12,5,6,3]],
 "0123024302":[[0,-11,5,4,2],[0,-12,5,5,2]],
 "0123024320":[[-5,-12,5,7,5],[-6,12,-4,-7,5]],
 "0123024321":[[-12,-2,0,2,12],[-12,-10,12,12,-2]],
 "0123041304":[[-12,9,12,-12,3],[-12,10,-12,2,12]],
 "0123042032":[[-2,-12,5,5,4],[-2,-12,5,6,3]],
 "0123042041":[[-12,-2,12,-10,12],[-12,-3,12,12,-9]],
 "0123042302":[[0,-11,5,4,2],[0,-12,5,5,2]],
 "0123124120":[[-12,-2,12,-1,3],[-12,-2,11,4,-1]],
 "0123124132":[[-12,-2,5,5,4],[-12,-2,5,6,3]],
 "0123124312":[[-11,0,5,4,2],[-12,0,5,5,2]],
 "0123124320":[[-12,-1,11,2,0],[-12,-1,11,3,-1]],
 "0123124321":[[-12,-4,4,8,4],[-12,-4,4,9,3]],
 "0123140314":[[-12,7,10,7,-12],[-12,7,11,5,-11]],
 "0123142132":[[-12,-2,5,5,4],[-12,-2,5,6,3]],
 "0123142140":[[-12,-4,12,-8,12],[-12,-4,11,12,-7]],
 "0123142312":[[-11,0,5,4,2],[-12,0,5,5,2]],
 "0123402302":[[0,-11,5,4,2],[0,-12,5,5,2]],
 "0123403413":[[-8,-2,-12,10,12],[-9,9,12,-4,-8]],
 "0123412312":[[-11,0,5,4,2],[-12,0,5,5,2]],
 "0123413403":[[-11,9,12,-4,-6],[-10,0,-12,10,12]],
 "0123420320":[[-5,-12,5,7,5],[-6,12,-4,-7,5]],
 "0123420324":[[-7,-12,3,8,8],[-7,-12,3,9,7]],
 "0123421321":[[-12,-4,4,8,4],[-12,-4,4,9,3]],
 "0123421324":[[-12,-7,3,8,8],[-12,-7,3,9,7]]
};
const correction=(x,rows,n)=>{
 const f=x.slice();
 for(const r of rows){
  const i=r.slice(0,n).findIndex(Boolean), t=f[i], p=r[i];if(!t)continue;
  for(let j=0;j<n;j++)f[j]=p*f[j]-t*r[j];
  f[n]=p*f[n]+t*r[n];
 }
 return f;
};
function addPoly(a,b,sgn=1n){return Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+sgn*(b[i]??0n));}
function mulPoly(a,b){const out=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)out[i+j]+=a[i]*b[j];return out;}
function detPoly(a){if(a.length===1)return a[0][0];return a[0].reduce((r,x,i)=>addPoly(r,mulPoly(x,detPoly(a.slice(1).map(z=>z.filter((_,j)=>j!==i)))),i%2?-1n:1n),[]);}
const choose=(n,k)=>{if(k>n)return 0n;let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x;};
function negativeOn(a,n,t,L,U,D){
 const scale=a.reduce((s,r)=>s*r[r.slice(0,n).findIndex(Boolean)],1n)*D;
 const A=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?[scale,0n]:null));
 let k=0;
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
  if(k===t)A[i][j]=A[j][i]=[L*(scale/D),(U-L)*(scale/D)];
  else {const r=a.find(r=>r.slice(0,n).findIndex(Boolean)===k), F=scale/(D*r[k]);
   A[i][j]=A[j][i]=[(r[n]*D-r[t]*L)*F,-r[t]*(U-L)*F];}
  k++;
 }
 const H=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>addPoly(addPoly(addPoly(A[i][j],A[i][4],-1n),A[4][j],-1n),A[4][4])));
 const d=detPoly(H);
 return Array.from({length:5},(_,j)=>d.reduce((s,p,i)=>s+p*choose(j,i)*(12n/choose(4,i)),0n)).every(x=>x<0n);
}
const K5=run(5,10).examples;assert(K5.length===26);
assert(Object.keys(upper5).sort().join()===K5.map(x=>x.w.join("")).sort().join());
for(const {w,rows} of K5){
 const n=10,a=rows.map(r=>r.map(BigInt));
 const p=a.map(r=>r.slice(0,n).findIndex(Boolean));
 const free=Array.from({length:n},(_,i)=>i).filter(i=>!p.includes(i));
 assert(free.length===1);
 const bounds=upper5[w.join("")].map(c=>{
  assert(c.reduce((s,x)=>s+x,0)===0);
  const f=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)f.push(BigInt(2*c[i]*c[j]));
  f.push(BigInt(c.reduce((s,x)=>s+x*x,0)));
  const g=correction(f,a,n), t=free[0];
  assert(g.slice(0,n).every((x,i)=>i===t||x===0n));return [g[t],g[n]];
 }).sort((x,y)=>x[0]>y[0]?-1:1);
 const [[p0,c0],[p1,c1]]=bounds;
 assert(p0>0n && p1<0n,w.join(""));
 const L=(-c0)*(-p1), U=c1*p0;
 assert(L>U || negativeOn(a,n,free[0],L,U,p0*(-p1)),w.join(""));
}
assert(run(4,7).examples.length===0);
assert(run(3,4).examples.length===0);
function det(a){
 if(a.length===1)return a[0][0];
 return a[0].reduce((r,x,i)=>r+(i%2?-1n:1n)*x*det(a.slice(1).map(z=>z.filter((_,j)=>j!==i))),0n);
}
function witness(matrix,q,p,w){
 const G=matrix.map(r=>r.map(BigInt)), k=G.length;
 assert(G.every((r,i)=>r[i]===BigInt(q)&&r.every((x,j)=>x===G[j][i]&&(j===i||x<BigInt(q)))));
 const minors=G.map((_,i)=>det(G.slice(0,i+1).map(r=>r.slice(0,i+1))));
 assert(minors.every(x=>x>0n));
 assert(w.every((x,j)=>w.slice(0,j).reduce((s,y)=>s+G[x][y],0n)===BigInt(p*j)));
 return minors.map(String);
}
const w4=witness([[16,12,9,11],[12,16,15,14],[9,15,16,11],[11,14,11,16]],16,12,[0,1,2,3,0,2]);
const w5=witness([[256,212,179,201,201],[212,256,245,234,234],[179,245,256,201,201],[201,234,201,256,234],[201,234,201,234,256]],256,212,[0,1,2,3,0,2,4,0,2]);
console.log(JSON.stringify({K3max:3,K4max:6,K5max:9,length10Excluded:K5.length,leadingMinors4:w4,leadingMinors5:w5}));
