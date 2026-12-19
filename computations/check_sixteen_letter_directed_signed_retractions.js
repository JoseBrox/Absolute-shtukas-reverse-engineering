// Exact Node replay for primitive comb commutation, physical head-tail shears, and one-partner determinant.
function exactCombSignedReplay(){
const labs=Array.from({length:15},(_,i)=>i+1),H=labs.slice(0,7);
const dot=(x,y)=>{let r=0;for(let z=x&y;z;z&=z-1)r^=1;return r;};
const std=(i)=>Array.from({length:8},(_,j)=>+(i===j));
const z=()=>Array(8).fill(0);
const comb=l=>l<8?H.filter(y=>dot(l,y)).map(std):[Array.from({length:8},(_,i)=>i?-dot(l^8,i):1)];
const eq=(a,b)=>a.every((x,j)=>x===b[j]);
const apply=(e,x)=>Array.from({length:8},(_,j)=>x.reduce((s,t,k)=>s+t*e[k][j],0));
const inside=(l,x)=>l<8?x[0]===0&&H.every(y=>dot(l,y)||x[y]===0):eq(x,comb(l)[0].map(t=>t*x[0]));
const E=new Map();let cuts=0,images=0,id=0,comp=0;
for(const x of labs)for(const k of labs)if(dot(x,k)){
 const e=[];
 if(x<8){
  const y0=k&7,s=(k&8)?-1:1;
  e.push(k&8?Array.from({length:8},(_,i)=>dot(i,x)):z());
  for(const y of H)e.push(dot(y,x)?std(y):std(y^y0).map(t=>-s*t));
 }else{
   const a=comb(x)[0],y0=k&7;
   if(!y0)e.push(a);else e.push(k&8?a:z());
   for(const y of H)e.push(y===y0?a.map(t=>t*((k&8)?1:-1)):z());
 }
 for(const v of e){if(!inside(x,v))throw Error('image');images++;}
 for(const a of comb(x)){if(!eq(apply(e,a),a))throw Error('identity');id++;}
 for(const l of labs)if(!dot(l,k))for(const a of comb(l)){if(!inside(l,apply(e,a)))throw Error('K cut');cuts++;}
 E.set(x+':'+k,e);
}
for(const [x,b,u,d] of labs.flatMap(x=>labs.filter(b=>b!==x).flatMap(b=>{
 const l=[0,x,b,x^b];return labs.filter(u=>!l.includes(u)).flatMap(u=>labs.filter(d=>!l.includes(d)&&!l.includes(d^u)).map(d=>[x,b,u,d]));
}))){
 const [k]=labs.filter(a=>dot(a,x)&&!dot(a,b)&&!dot(a,u)&&!dot(a,d));
 const [l]=labs.filter(a=>dot(a,u)&&!dot(a,x)&&!dot(a,b)&&!dot(a,d));
 const e=E.get(x+':'+k),f=E.get(u+':'+l);
 for(const i of [0,...H])if(!eq(apply(e,f[i]),apply(f,e[i])))throw Error('commutator');
 comp++;
}
return {retractions:E.size,images,id,cuts,commutingOrderedFrames:comp,integerCommutatorColumns:comp*8};
}
const basis=[1,2,4,8],headL=Array.from({length:14},(_,j)=>j+1);
const op=(x,i,b)=>x^(x&(1<<i)?b:0);
let shearPairs=0,pairsLabels=0;
for(const I of headL){
 const J=15^I,tail=Array.from({length:15},(_,i)=>i+1).filter(x=>!(x&I));
 for(let i=0;i<4;i++)if(I&(1<<i))for(let j=i+1;j<4;j++)if(I&(1<<j))for(const b of tail)for(const c of tail){
  for(let x=0;x<16;x++){
   if(op(op(x,i,b),j,c)!==op(op(x,j,c),i,b))throw Error('shear commute');
   if((x&(1<<j))!==(op(x,i,b)&(1<<j)))throw Error('other hyperplane');
   if((x&(1<<i))!==(op(x,j,c)&(1<<i)))throw Error('other hyperplane');
   if(op(1<<j,i,b)!==(1<<j)||op(1<<i,j,c)!==(1<<i))throw Error('other image');
   pairsLabels++;
  }
  shearPairs++;
 }
}
// Univariate Z[A] polynomials verify f|X=I and companion determinant=1.
const add=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0)+(b[i]??0));
const neg=a=>a.map(x=>-x),mul=(a,b)=>{let r=Array(a.length+b.length-1).fill(0);a.forEach((v,i)=>b.forEach((w,j)=>r[i+j]+=v*w));return r;};
const one=[1], zero=[0], x=[0,1], xm2=[1,0,-1];
const V=[[zero,[-1]],[one,x]];
const U=V.map((r,i)=>r.map((v,j)=>add(i===j?one:zero,neg(mul(x,v)))));
const W=V.map((r,i)=>r.map((v,j)=>add(add(U[i][j],mul(x,v)),i===j?[-1]:zero)));
if(W.flat(1).some(z=>z.some(c=>c!==0)))throw Error('restriction I');
const T=V.map((r,i)=>r.map((v,j)=>add(mul(x,U[i][j]),v))), answer=[[x,neg(xm2)],[xm2,[0,2,0,-1]]];
if(T.some((r,i)=>r.some((v,j)=>add(v,neg(answer[i][j])).some(c=>c))))throw Error('companion coefficients');
const det=add(mul(T[0][0],T[1][1]),neg(mul(T[0][1],T[1][0])));
if(det[0]!==1||det.slice(1).some(x=>x))throw Error('nonunit');
console.log(JSON.stringify({exactComb:exactCombSignedReplay(),shearPairs,pairsLabels,polynomialDeterminant:det}));
