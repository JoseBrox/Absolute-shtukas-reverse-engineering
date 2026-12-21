"use strict";
// Exact component-moment and native marked controls.
const need=(b,s)=>{if(!b)throw Error(s);};
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
function Q(a,b=1){a=BigInt(a);b=BigInt(b);need(b!==0n,'zero denominator');if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];}
const A=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const M=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
const neg=x=>[-x[0],x[1]];
const cmp=(x,y)=>x[0]*y[1]-y[0]*x[1];
const S=(x,y)=>A(x,neg(y));
const pow=(x,n)=>Q(x[0]**BigInt(n),x[1]**BigInt(n));
const show=x=>x.map(String).join('/');
function band(h,j,n){
 const zero=Q(0),one=Q(1), J=Q(j), K=Q(j+1);
 const edges=[J,...h.map(([x])=>x).filter(x=>cmp(x,J)>0n&&cmp(x,K)<0n)
   .sort((a,b)=>cmp(a,b)<0n?-1:cmp(a,b)>0n?1:0),K];
 const m=[one];
 for(let k=1;k<=n;k++){
  let z=zero;
  for(let i=0;i<edges.length-1;i++){
   const [u,v]=edges.slice(i,i+2);
   const p=h.reduce((a,[x,w])=>cmp(x,u)>0n?A(a,w):a,zero);
   z=A(z,M(S(v,u),pow(p,k)));
  }
  m.push(z);
 }
 return m;
}
function latticeResidual(m,d){
 const e=[Q(1)], p=m.map(x=>M(x,Q(d)));
 for(let i=1;i<=d;i++){
  let z=Q(0);
  for(let j=1;j<=i;j++)z=A(z,M(M(e[i-j],p[j]),Q(j%2?1:-1)));
  e.push(M(z,Q(1,i)));
 }
 // Descending coefficients of the monic Newton polynomial.
 const c=e.map((x,i)=>i%2?neg(x):x);
 let res=Q(0);
 for(let i=0;i<=d;i++)for(let j=0;j<=d;j++)res=A(res,M(M(c[i],c[j]),m[2*d-i-j]));
 need(res[0]>=0n,'square integral negative');return res;
}
function determinant(U){
 const n=U.length;if(!n)return 1n;const R=U.map(x=>x.map(BigInt));
 let sg=1n,d=1n;
 for(let j=0;j<n-1;j++){
  const i=R.findIndex((a,k)=>k>=j&&a[j]);if(i<0)return 0n;
  if(i!==j){[R[i],R[j]]=[R[j],R[i]];sg=-sg;}
  const p=R[j][j];
  for(let k=j+1;k<n;k++)for(let l=j+1;l<n;l++){
   const x=R[k][l]*p-R[k][j]*R[j][l];need(x%d===0n,'Bareiss division');R[k][l]=x/d;
  }
  for(let k=j+1;k<n;k++)R[k][j]=0n;
  d=p;
 }
 return sg*R[n-1][n-1];
}
function rankMod2(A){
 let rows=A.map(a=>a.reduce((r,x,j)=>r^((x&1)<<j),0)),rank=0;
 for(let j=0;j<A[0].length;j++){
  const k=rows.findIndex((r,k)=>k>=rank&&(r>>j&1));if(k<0)continue;
  [rows[k],rows[rank]]=[rows[rank],rows[k]];
  for(let i=rank+1;i<rows.length;i++)if(rows[i]>>j&1)rows[i]^=rows[rank];
  rank++;
 }
 return rank;
}
function threeCut(){
 const W=[1,1,1,1,2],I=Array.from({length:32},(_,i)=>i);
 const score=i=>W.reduce((s,w,k)=>s+((i>>k&1)?-w:w),0);
 const top=I.filter(i=>score(i)>0),bot=I.filter(i=>score(i)<0),mid=I.filter(i=>!score(i));
 need(top.length===12&&bot.length===12&&mid.length===8,'native axes');
 const C=mid.map(i=>top.map(j=>+((i&j)===j)));
 need(rankMod2(C)===7,'dyadic middle rank');
 let hit=null;
 function choose(J,n){
  if(hit)return;
  if(J.length===8){const v=determinant(C.map(a=>J.map(i=>a[i])));if(v===2n||v===-2n)hit=[J.map(i=>top[i]),String(v)];return;}
  for(let i=n;i<top.length;i++)choose([...J,i],i+1);
 }
 choose([],0);need(hit,'no exact Smith determinant-two minor');
 return {top,bot,mid,minor:hit,mod2rank:7,support:[['0','31/32'],['-1','1/32']],mean:'-1/32',swapSpread:'31/512'};
}
function twoProbe(){
 // The published receiver frame, original raw support rows, and true tester coordinates.
 const Z=[[23,31,39,44,45,46],[21,29,37,45]];
 const O=[[[12,36],[44]],[[33,36],[37]]];
 const d=Z.map(s=>O.map(([a,b])=>a.filter(i=>s.includes(i)).length-b.filter(i=>s.includes(i)).length));
 need(String(d)==='-1,0,0,-1','native probe/tester pairing');
 let witnesses=0,reductions=0;
 for(let h=1;h<=7;h++){
  const q=2**h,f=q/2,b=[0,f],Q2=b.flatMap(x=>b.map(y=>[x,y]));
  const raw=z=>Z.map((s,i)=>s.reduce((a,j)=>(a.set(j,(a.get(j)||0)+z[i]),a),new Map()))
     .reduce((a,r)=>{for(const [k,v]of r)a[k]+=v;return a;},Array(64).fill(0));
  const read=r=>O.map(([a,b])=>(a.reduce((s,i)=>s+r[i],0)-b.reduce((s,i)=>s+r[i],0)+q)%q);
  const values=Q2.map(x=>read(raw(x)));witnesses+=values.length;
  need(new Set(values.map(String)).size===4,'independent labelled top bits');
  const pairs=values.flatMap(x=>values.map(y=>[x,y]));
  need(pairs.length===16&&pairs.filter(([a,b])=>String(a)===String(b)).length===4,'same/separate labelled cardinality');
  for(let k=1;k<h;k++){
   need(values.every(x=>x.every(a=>a%2**k===0)),'direct reduction not zero');reductions++;
  }
 }
 return {pairing:d,witnesses,reductions,support:[['0','1/2'],['-1','1/2']],mean:'-1/2',swapSpread:'1/2'};
}
function main(){
 let tests=0;
 for(let d=1;d<=10;d++)for(let e=1;e<=10;e++)for(let h=0;h<=2*e;h++){
  const H=[[Q(0),Q(1,7)],[Q(h,e),Q(2,7)],[Q(h+1,e),Q(4,7)]];
  for(let j=0;j<3;j++){
   const u=band(H,j,2*d), inside=H.map(([x])=>x).filter(x=>cmp(x,Q(j))>0n&&cmp(x,Q(j+1))<0n);
   need((latticeResidual(u,d)[0]===0n)===inside.every(x=>M(x,Q(d))[1]===1n),'Newton grid test');
   tests++;
  }
 }
 const h0=[[Q(0),Q(3,4)],[Q(1),Q(1,4)]],h1=[[Q(0),Q(1,4)],[Q(1),Q(3,4)]],
    h2=[[Q(0),Q(1,4)],[Q(1,2),Q(1,2)],[Q(1),Q(1,4)]];
 const b0=band(h0,0,12),b1=band(h1,0,12),b2=band(h2,0,12);
 const mix=b0.map((v,i)=>M(A(v,b1[i]),Q(1,2)));
 need(mix.every((x,i)=>cmp(x,b2[i])===0n),'mixed moments differ');
 need(latticeResidual(b0,1)[0]===0n&&latticeResidual(b1,1)[0]===0n&&
      cmp(latticeResidual(b2,1),Q(1,16))===0n&&latticeResidual(b2,2)[0]===0n,'mixed-component false fractional signal');
 const off=band([[Q(1,8),Q(1,2)],[Q(7,8),Q(1,2)]],0,4);
 need(off.slice(0,4).every((x,i)=>cmp(x,b2[i])===0n)&&
      cmp(latticeResidual(off,2),Q(3,256))===0n,'order-four sharp control');
 const almost=Array.from({length:10},(_,i)=>{
  const d=2**(i+1),simple=[[Q(1,d),Q(1)]],min=band(simple,0,2*d);
  need(min[1][1]===BigInt(d),'coherent root mass');return show(min[1]);
 });
 return {tests,whyFourthMoment:{sharedFirstThree:off.slice(1,4).map(show),offGridResidual:'3/256',gridResidual:'0/1'},twoProbe:twoProbe(),threeCut:threeCut(),mixed:{sameThrough:12,apparentIntegerTestResidual:'1/16',componentResiduals:['0/1','0/1'],singleRamifiedGroup:'(1/2)Z'},rootControl:almost};
}
if(typeof require!=='undefined'&&require.main===module)process.stdout.write(JSON.stringify(main(),null,2)+'\n');
