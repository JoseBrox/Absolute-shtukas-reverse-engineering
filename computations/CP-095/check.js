// CP-095: exact type-graph, bounded syzygy rounding, principal ideal factorization and Q(sqrt2) checks.
function audit(){
const assert=(x,msg="assert")=>{if(!x)throw Error(msg)};
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
function eg(a,b){if(!b)return [a,1n,0n];let [g,x,y]=eg(b,a%b);return [g,y,x-(a/b)*y]}
function F(a,b=1n){assert(b!==0n);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]), sub=(x,y)=>add(x,[-y[0],y[1]]), mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]), div=(x,y)=>F(x[0]*y[1],x[1]*y[0]), eq=(x,y)=>x[0]===y[0]&&x[1]===y[1], zero=F(0n), one=F(1n);
function round(x){return x[0]<0n?-round([-x[0],x[1]]):(2n*x[0]+x[1])/(2n*x[1])}
const le=(x,y)=>x[0]*y[1]<=y[0]*x[1], af=x=>F(abs(x[0]),x[1]);
const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
function types(a,n){let out=[];function rec(k,left,t){if(k===a.length-1){let u=[...t,left], x=1n,den=1n;for(let i=0;i<u.length;i++){x*=BigInt(a[i])**BigInt(u[i]);den*=fact(u[i])}out.push({t:u,x,m:fact(n)/den})}else for(let j=0;j<=left;j++)rec(k+1,left-j,[...t,j])}rec(0,n,[]);return out}
function v(a,p){let x=0;p=BigInt(p);while(a%p===0n){a/=p;x++}return x}
const ceil=(a,b)=>(a+b-1n)/b;
function primes(a){let s=new Set;for(let z of a){for(let p=2;p<=z;p++)if(z%p===0){s.add(p);while(z%p===0)z/=p}}return [...s]}
const totals={comparisons:0,targetTypes:0,adjacentEdges:0,syzygyIdentities:0,coefficientBounds:0,distributedFactorizations:0,quadraticSimultaneousEmbeddings:0};
function bezout(xs,y){let g=xs[0],c=[1n];for(let j=1;j<xs.length;j++){let [G,a,b]=eg(g,xs[j]);c=c.map(z=>z*a);c.push(b);g=G}assert(y%g===0n,"gcd");return c.map(z=>z*(y/g))}
function tree(ts,a,root){
 let map=new Map(ts.map((o,i)=>[o.t.join(","),i])), seen=new Set([root]),order=[root],parent=new Map;
 for(let k=0;k<order.length;k++){let j=order[k],t=ts[j].t;for(let u=0;u<t.length;u++)for(let v=0;v<t.length;v++)if(u!==v&&t[v]){let t2=t.slice();t2[u]++;t2[v]--;let i=map.get(t2.join(","));if(i===undefined||seen.has(i))continue;seen.add(i);order.push(i);parent.set(i,{j,u,v});assert(ts[i].x*BigInt(a[v])===ts[j].x*BigInt(a[u]),"adjacent");totals.adjacentEdges++}}
 assert(seen.size===ts.length,"connected multiplicity superlevel");return {order,parent}
}
function verifyCase(a,b,n,ds,bs){
 const src=types(a,n),tgt=types(b,n),D=ds.reduce((x,y)=>x*BigInt(y),1n),B=bs.reduce((x,y)=>x*BigInt(y),1n),ps=primes([...a,...b,...ds]);let h=1n;
 for(const y of tgt){
  let cnt=src.filter(t=>B*t.x>=y.x).reduce((s,t)=>s+t.m,0n);if(!cnt)return;
  h=h>ceil(y.m,cnt)?h:ceil(y.m,cnt);
  for(let p of ps){cnt=src.filter(t=>v(t.x,p)<=v(y.x*D,p)).reduce((s,t)=>s+t.m,0n);if(!cnt)return;h=h>ceil(y.m,cnt)?h:ceil(y.m,cnt)}
 }
 totals.comparisons++;
 for(const y of tgt){const ts=src.filter(t=>h*BigInt(src.length)*t.m>=y.m);
 let root=0;for(let j=1;j<ts.length;j++)if(ts[j].x>ts[root].x)root=j;
 assert(B*ts[root].x>=y.x,"arch witness");const {order,parent}=tree(ts,a,root);
 const xs=ts.map(t=>t.x),c0=bezout(xs,D*y.x).map(z=>F(z,D));
 let diff=c0.map((v,i)=>sub(i===root?F(y.x,xs[root]):zero,v)),c=c0.slice();
 for(let k=order.length-1;k>=1;k--){let j=order[k],{j:p,u,v}=parent.get(j);
 // syzygy a_u e_p - a_v e_j
 let t=div(diff[j],F(-BigInt(a[v]))),q=round(t);
 diff[j]=sub(diff[j],mul(t,F(-BigInt(a[v]))));diff[p]=sub(diff[p],mul(t,F(BigInt(a[u]))));
 c[j]=add(c[j],F(-q*BigInt(a[v])));c[p]=add(c[p],F(q*BigInt(a[u])));
 assert(eq(diff[j],zero));totals.syzygyIdentities++;}
 assert(eq(diff[root],zero));assert(eq(c.reduce((s,t,j)=>add(s,mul(t,F(xs[j]))),zero),F(y.x)));
 const C=BigInt(a.length*(a.length-1)*Math.max(...a));
 for(let j=0;j<c.length;j++){
  assert(le(af(c[j]),F(B+C)),"rounding bound");assert(D%c[j][1]===0n,"ideal membership");totals.coefficientBounds++;
  // Principal fractional ideals (1/d_i)Z. Scale to integer and perform exact rounded digit split.
  let t=c[j][0]*(D/c[j][1]), factors=ds.map((d,i)=>BigInt(d)*BigInt(bs[i])),prefix=1n,check=0n;
  for(let i=0;i<ds.length-1;i++){let q=round(F(t,factors[i])),r=t-factors[i]*q;
    assert(2n*abs(r)<=factors[i]);check+=prefix*r;prefix*=factors[i];t=q}
  check+=prefix*t;assert(check===c[j][0]*(D/c[j][1]));
  assert(abs(t)<=BigInt(bs.at(-1))*BigInt(ds.at(-1))*(C+3n));totals.distributedFactorizations++;
 }
 totals.targetTypes++;
 }
}
const lists=[[1,2],[2,3],[6,10,15],[2,4,8],[1,1,6],[3,5,7],[1,6,35],[4,9]];
for(let a of lists)for(let b of lists)for(let n=1;n<=5;n++)for(const ds of [[1,1],[2,3],[1,1,5]])for(const bs of (ds.length===2?[[1,1],[2,3],[5,1]]:[[1,2,3],[2,1,1]]))verifyCase(a,b,n,ds,bs);
// Q(sqrt2) exact arithmetic in Q(sqrt2) for the two real components separately.
// A pair of Q(sqrt2) values represents an element of K⊗R, each evaluated at the positive sqrt2.
const Q=(a,b=0n)=>[F(a),F(b)], qa=(x,y)=>[add(x[0],y[0]),add(x[1],y[1])], qs=(x,y)=>[sub(x[0],y[0]),sub(x[1],y[1])], qm=(x,y)=>[add(mul(x[0],y[0]),mul(F(2n),mul(x[1],y[1]))),add(mul(x[0],y[1]),mul(x[1],y[0]))], conj=x=>[x[0],F(-x[1][0],x[1][1])], qd=(x,y)=>{let z=qm(x,conj(y)),n=qm(y,conj(y))[0];return [div(z[0],n),div(z[1],n)]}, qe=(x,y)=>eq(x[0],y[0])&&eq(x[1],y[1]);
function qpow(x,n){let z=Q(1n);while(n--)z=qm(z,x);return z}
function qsign(x){const [a,b]=x;if(a[0]===0n)return b[0]>0n?1:b[0]<0n?-1:0;if(b[0]===0n||a[0]*b[0]>0n)return a[0]>0n?1:-1;let A=mul(a,a),B=mul(F(2n),mul(b,b));if(eq(A,B))return 0;return le(B,A)?(a[0]>0n?1:-1):(b[0]>0n?1:-1)}
function qround(x){let bound=abs(x[0][0])/x[0][1]+2n*abs(x[1][0])/x[1][1]+4n,lo=-bound,hi=bound;
 while(lo<hi){let m=(lo+hi+1n)>>1n;if(qsign(qs(x,Q(m)))>=0)lo=m;else hi=m-1n}
 return qsign(qs(x,[F(2n*lo+1n,2n),zero]))>=0?lo+1n:lo}
const qz=Q(0n),qa1=Q(1n),sqrt2=Q(0n,1n);
const pair=x=>[x,conj(x)], pa=(x,y)=>x.map((a,i)=>qa(a,y[i])),psub=(x,y)=>x.map((a,i)=>qs(a,y[i])),pm=(x,y)=>x.map((a,i)=>qm(a,y[i])),pd=(x,y)=>x.map((a,i)=>qd(a,y[i]));
function pround(x){const U=qd(qa(x[0],x[1]),Q(2n)),V=qd(qs(x[0],x[1]),qm(Q(2n),sqrt2));return pair(Q(qround(U),qround(V)))}
const choose=(n,k)=>fact(n)/(fact(k)*fact(n-k));
let ax=Q(2n,1n),by=Q(3n,-1n),ca=qm(Q(4n),conj(ax)),cb=qm(Q(-1n),conj(by));
assert(qe(qa(qm(ca,ax),qm(cb,by)),qa1));
for(let n=1;n<=22;n++){const xs=Array.from({length:n+1},(_,j)=>qm(qpow(ax,n-j),qpow(by,j)));
 let xcoef=qz,ycoef=qz;for(let j=0;j<2*n;j++){let l=2*n-1-j,term=qm(Q(choose(2*n-1,j)),qm(qpow(ca,j),qpow(cb,l)));if(j>=n)xcoef=qa(xcoef,qm(term,qm(qpow(ax,j-n),qpow(by,l))));else ycoef=qa(ycoef,qm(term,qm(qpow(ax,j),qpow(by,l-n))))}
 assert(qe(qa(qm(xcoef,xs[0]),qm(ycoef,xs[n])),qa1));
 // The largest source label is different at the two embeddings.
 let c=Array.from({length:n+1},(_,j)=>pair(j===0?xcoef:j===n?ycoef:qz));
 let diff=c.map((u,j)=>psub(j===0?[qd(qa1,xs[0]),qz]:j===n?[qz,qd(qa1,conj(xs[n]))]:[qz,qz],u));
 for(let j=n;j>=1;j--){let t=pd(diff[j],pair(qm(Q(-1n),ax))),u=pround(t);
 diff[j]=psub(diff[j],pm(t,pair(qm(Q(-1n),ax))));diff[j-1]=psub(diff[j-1],pm(t,pair(by)));
 c[j]=pa(c[j],pm(u,pair(qm(Q(-1n),ax))));c[j-1]=pa(c[j-1],pm(u,pair(by)));
 assert(diff[j].every(v=>qe(v,qz)));}
 assert(diff[0].every(v=>qe(v,qz)));
 let sum=[qz,qz];for(let j=0;j<=n;j++){assert(qe(c[j][1],conj(c[j][0]))&&c[j][0].every(v=>v[1]===1n),"integral coefficient");
 sum=pa(sum,pm(c[j],pair(xs[j])));for(let z of c[j]){assert(qsign(qs(Q(16n),z))>=0&&qsign(qa(Q(16n),z))>=0,"bounded across embeddings");totals.quadraticSimultaneousEmbeddings++}}
 assert(sum.every(v=>qe(v,qa1)));
}
return totals
}
console.log(JSON.stringify(audit(),null,2));
