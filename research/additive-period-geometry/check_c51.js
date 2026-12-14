// Exact finite diagnostics for the released Witt polynomial operations and vertical jet rank theorem.
function checkC51(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,p)=>((a%p)+p)%p;
 const mpow=(a,n,p)=>{let r=1;a=mod(a,p);while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r};
 const choose=(n,k)=>{if(k<0||k>n)return 0n;let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n+1-i)/BigInt(i);return r};
 const pw=(a,n)=>BigInt(a)**BigInt(n);
 const count={witt_ring_pairs:0,translation_weight_terms:0,rank_instances:0,relation_checks:0,transport_instances:0,hermite_determinants:0,hermite_modular_ranks:0,factor_exponents:0};
 function digit(z,p){let x=mod(z,p);return [x,Number(((BigInt(z)-pw(x,p))/BigInt(p)%BigInt(p)+BigInt(p))%BigInt(p))]}
 function value(x,p){return Number((pw(x[0],p)+BigInt(p*x[1]))%BigInt(p*p))}
 function sum(x,y,p){let c=(pw(x[0]+y[0],p)-pw(x[0],p)-pw(y[0],p))/BigInt(p);return [mod(x[0]+y[0],p),mod(x[1]+y[1]-Number(c%BigInt(p)),p)]}
 function prod(x,y,p){return [x[0]*y[0]%p,mod(x[0]*y[1]+y[0]*x[1],p)]}
 for(const p of [3,5,7]){
  for(let a=0;a<p*p;a++)for(let b=0;b<p*p;b++){
   let x=digit(a,p),y=digit(b,p);
   assert(value(x,p)===a,"digits");assert(value(sum(x,y,p),p)===(a+b)%(p*p),"sum");assert(value(prod(x,y,p),p)===(a*b)%(p*p),"product");
   count.witt_ring_pairs++
  }
  for(let j=1;j<p;j++){
   assert(choose(p,j)%BigInt(p)===0n&&j<p,"carry coefficient");count.translation_weight_terms++
  }
 }
 function mons(ws,D){
  let a=[],x=[];
  function go(i,d){if(i===ws.length){a.push(x.slice());return}for(let e=0;e*ws[i]<=d;e++){x.push(e);go(i+1,d-e*ws[i]);x.pop()}}
  go(0,D);return a;
 }
 function rank(A,p,n){
  let B=A.map(a=>a.map(x=>mod(x,p))),r=0;
  for(let c=0;c<n&&r<B.length;c++){
   let i=r;while(i<B.length&&!B[i][c])i++;if(i===B.length)continue;
   [B[r],B[i]]=[B[i],B[r]];
   let v=mpow(B[r][c],p-2,p);
   for(let j=c;j<n;j++)B[r][j]=B[r][j]*v%p;
   for(let i=r+1;i<B.length;i++){let f=B[i][c];if(f)for(let j=c;j<n;j++)B[i][j]=mod(B[i][j]-f*B[r][j],p)}
   r++;
  }return r;
 }
 function joinRank(p,D,ts,Ts){
  const ws=[1,p,1,p],M=mons(ws,D),other=mons(ws.slice(0,3),D);
  let rows=[],formula=0;
  for(const beta of other){
   let l=beta[0]+p*beta[1]+beta[2],m=Math.floor((D-l)/p);
   let aa=Ts.map(T=>Math.max(0,Math.floor((T-l)/p)+1));
   formula+=Math.min(m+1,aa.reduce((a,b)=>a+b,0));
   for(let i=0;i<ts.length;i++)for(let r=0;r<aa[i]&&r<=m;r++){
    rows.push(M.map(x=>x[0]===beta[0]&&x[1]===beta[1]&&x[2]===beta[2]&&x[3]>=r?Number(choose(x[3],r)%BigInt(p))*mpow(ts[i],x[3]-r,p)%p:0));
   }
  }
  let rr=rank(rows,p,M.length);assert(rr===formula,"joint rank");count.rank_instances++;return {ambient:M.length,rank:rr}
 }
 const sample={};
 for(const p of [3,5,7])for(const D of [p,2*p])for(const T of [0,p-1,p,2*p-1])for(const ts of [[0],[0,1],[0,1,2]]){
  joinRank(p,D,ts,ts.map((_,i)=>Math.min(D,T+i)));
 }
 for(const D of [5,10]){
  const a=joinRank(5,D,[0],[4]),b=joinRank(5,D,[0,1],[4,4]);
  sample[D]={ambient:a.ambient,single:a.rank,join:b.rank,intersection:2*a.rank-b.rank};
 }
 const a=digit(1,5),b=digit(8,5),c=digit(9,5);
 assert(JSON.stringify(sum(a,b,5))===JSON.stringify(c),"abc relation");
 const rr0=digit(value(sum(a,b,5),5)-9,5),rr1=digit(value(sum(a,digit(13,5),5),5)-9,5);
 assert(rr0[0]===0&&rr0[1]===0&&rr1[0]===0&&rr1[1]===1,"upper digit");
 count.relation_checks+=3;
 // Centered relation span in P<=1: six weight-five low monomials and two top coordinates.
 const mm=mons([1,5,1,5],5);assert(mm.length===23&&mm.filter(x=>x[0]+5*x[1]+x[2]+5*x[3]===5).length===8,"R1");
 assert(mpow(3*4,5,5)===2,"lifted product");count.relation_checks+=2;
 // Exact factor algorithm and inequality.
 for(let v=1;v<=300;v++)for(let r=1;r<=30;r++){
  let q=Math.ceil(v/r),h=Math.floor(v/q);
  assert(h>=1&&h<=r&&q*h<=v&&r*(h-1)*q>=(r-2)*v-r,"factor");count.factor_exponents++
 }
 const labels=[1,8,1,1,1,1,1,1,1,1,2,1,3,1]; // separate explicit triple below
 const zv=[1,8,1,1,1,1,1,1,1,1,2,1,3,1];
 // order: a,b, W0,W1,W2,U00,U01,U02,U10,U11,U12,U20,U21,U22
 function rel(z,v){let x=v===0?z[0]:v===1?z[1]:z[0]+z[1];return BigInt(x)-BigInt(z[2+v])*[0,1,2].reduce((r,e)=>r*pw(z[5+3*v+e],e+1),1n)}
 assert([0,1,2].every(v=>rel(zv,v)===0n),"factor triple");
 const q=7,p=5,n=2,pm=25;
 for(let shift=-4;shift<=4;shift++){
  let ex=zv.map((_,i)=>mod(i+shift,3)),y=zv.map((z,i)=>z*7**ex[i]),zp=zv.map((z,i)=>z+pm*(shift+i));
  assert(zp.every((z,i)=>mod(7**ex[i]*z-y[i],pm)===0),"congruence");
  assert([0,1,2].every(v=>rel(zp,v)%25n===0n),"relations transported");count.transport_instances++
 }
 function det(A){let B=A.map(a=>a.slice()),n=B.length,s=1n,d=1n;for(let k=0;k<n-1;k++){let i=k;while(i<n&&B[i][k]===0n)i++;if(i===n)return 0n;if(i!==k){[B[i],B[k]]=[B[k],B[i]];s=-s}let v=B[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let t=B[i][j]*v-B[i][k]*B[k][j];assert(t%d===0n,"Bareiss");B[i][j]=t/d}for(let i=k+1;i<n;i++)B[i][k]=0n;d=v}return n?s*B[n-1][n-1]:1n}
 let detSample;
 for(const ts of [[0,1],[0,5],[1,6,11],[0,2,7]])for(let a=1;a<=3;a++)for(let b=1;b<=3;b++){
  let aa=ts.length===2?[a,b]:[a,b,2],A=aa.reduce((x,y)=>x+y,0),rows=[];
  for(let i=0;i<ts.length;i++)for(let r=0;r<aa[i];r++)rows.push(Array.from({length:A},(_,j)=>j<r?0n:choose(j,r)*pw(ts[i],j-r)));
  let expected=1n;
  for(let i=0;i<ts.length;i++)for(let j=i+1;j<ts.length;j++)expected*=pw(ts[j]-ts[i],aa[i]*aa[j]);
  let d=det(rows);assert(d===expected,"Hermite determinant");count.hermite_determinants++;
  for(const p of [3,5,7]){
   let rr=rank(rows.map(row=>row.map(x=>Number(x%BigInt(p)))),p,A);
   assert((rr===A)===(d%BigInt(p)!==0n),"local rank");count.hermite_modular_ranks++;
  }
  if(ts.length===2&&ts[1]===5&&a===2&&b===2)detSample=String(d);
 }
 return {count,sample,hermite_example:detSample,digits:{a,b,c,upper_digit_difference:rr1}};
}
console.log(JSON.stringify(checkC51(),null,2));
