const assert=(x,m)=>{if(!x)throw Error(m)};
const comb=(n,k)=>{if(k<0||k>n)return 0;let x=1;for(let i=1;i<=k;i++)x=x*(n-i+1)/i;return Math.round(x)};
const vp=(x,p,h)=>{if(x===0n)return h;let t=0;while(t<h&&x%p===0n){x/=p;t++}return t;};
const inv=(x,q)=>{let r=q,s=x,t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}assert(r===1n,"not a unit");return (t%q+q)%q;};
const mod=(a,q)=>(a%q+q)%q;
const length=(rows,p,h)=>{
 if(!rows.length||!rows[0].length)return 0;
 const Q=p**BigInt(h),M=rows.map(row=>row.map(x=>mod(x,Q)));let out=0;
 for(let k=0;k<Math.min(M.length,M[0].length);k++){
  let b=h,ri=-1,ci=-1;
  for(let i=k;i<M.length&&b>0;i++)for(let j=k;j<M[0].length&&b>0;j++){let v=vp(M[i][j],p,b);if(v<b){b=v;ri=i;ci=j}}
  if(b===h)break;
  [M[ri],M[k]]=[M[k],M[ri]];
  if(ci!==k) for(let row of M)[row[k],row[ci]]=[row[ci],row[k]];
  const D=p**BigInt(b),Z=Q/D,w=inv(M[k][k]/D,Z);
  for(let i=k+1;i<M.length;i++) if(M[i][k]) {
   const c=mod((M[i][k]/D)*w,Z);
   M[i][k]=0n;
   for(let j=k+1;j<M[0].length;j++)M[i][j]=mod(M[i][j]-c*M[k][j],Q);
  }
  out+=h-b;
 }
 return out;
};
const words=n=>Array.from({length:3**n},(_,idx)=>Array.from({length:n},()=>{let a=idx%3;idx=Math.floor(idx/3);return a}));
const tri=[[1n,14n,28n],[0n,1n,0n],[0n,0n,1n]];


const s=[0,3,5], val=w=>w.reduce((a,x)=>a+s[x],0), cnt=(w,z)=>w.filter(x=>x===z).length;
const gcd=(a,b)=>{if(a<0n)a=-a; if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
function rationalRank(A){
 if(!A.length||!A[0].length)return 0;
 let M=A.map(a=>[...a]),r=0;
 for(let j=0;j<M[0].length && r<M.length;j++){
  const k=M.findIndex((a,i)=>i>=r&&a[j]!==0n); if(k<0)continue;
  [M[k],M[r]]=[M[r],M[k]];
  for(let i=r+1;i<M.length;i++) if(M[i][j]){
   const x=M[r][j],y=M[i][j]; let g=0n;
   for(let z=j;z<M[0].length;z++) {M[i][z]=x*M[i][z]-y*M[r][z];g=gcd(g,M[i][z]);}
   if(g>1n)for(let z=j+1;z<M[0].length;z++)M[i][z]/=g;
  }
  r++;
 }
 return r;
}
let rankChecks=0, caps=0, rowChecks=0, strict=0, hitN4=[];
function audit(A, rrows, rpk, t, label){
 const g=rationalRank(A); assert(g===rpk,'generic rank '+label);rankChecks++;
 for(const p of [2n,3n,7n,11n])for(let h=1;h<=3;h++){
  const k=BigInt(h), Q=p**k,L=length(A,p,h),e=h*g-L;
  assert(e>=0,'negative defect');caps++;
  if(14n%p!==0n)assert(e===0,'nonexceptional impurity '+label);
  else {
   const d=rrows.filter(x=>x<=t-5*h).length;
   for(let i=0;i<rrows.length;i++) if(rrows[i]<=t-5*h) for(const entry of A[i]){
    assert(entry%Q===0n,'wrong raw zero row');rowChecks++;
   }
   const lower=h*(g-rrows.length+d);
   assert(e>=lower,'raw bound '+label);
   if(lower>0)strict++;
  }
  if(label==="4:0,2:2:6"&&p!==11n)hitN4.push([Number(p),h,g,e]);
 }
}
for(let r=1;r<=4;r++){
 const W=words(r);
 for(let m=-1;m<=r;m++)for(let t=-1;t<=5*r+1;t++){
  const R=W.filter(w=>cnt(w,0)>=r-m), C=W.filter(w=>val(w)>=t);
  const A=R.map(a=>C.map(b=>a.reduce((z,x,i)=>z*tri[x][b[i]],1n)));
  audit(A,R.map(val),C.filter(w=>cnt(w,2)>=r-m).length,t,["block",r,m,t].join(":"));
 }
}
for(let n of [2,4]){
 let r=n/2, W=words(n),loc=Array.from({length:r},(_,i)=>2*i),on=new Set(loc);
 let bv=w=>w.reduce((z,x,i)=>z+Number(!on.has(i)&&x===0),0);
 let av=w=>loc.reduce((z,i)=>z+s[w[i]],0);
 let ac=(w,k)=>loc.reduce((z,i)=>z+Number(w[i]===k),0);
 for(let j of new Set([1,Math.ceil(n/3)]))for(let t=-1;t<=5*r+1;t++){
  const R=W.filter(w=>bv(w)+ac(w,0)>=j), C=W.filter(w=>av(w)>=t);
  const A=R.map(a=>C.map(b=>a.reduce((z,x,i)=>z*(on.has(i)?tri[x][b[i]]:BigInt(x===b[i])),1n)));
  audit(A,R.map(av),C.filter(w=>bv(w)+ac(w,2)>=j).length,t,[n,loc,j,t].join(":"));
 }
}
function asymptoticCounts(r,t,h){
 const j=Math.ceil(2*r/3), tail=Array(r+2).fill(0n);
 let b=1n;
 for(let i=0;i<=r;i++){
  tail[i]=b*2n**BigInt(r-i);
  if(i<r)b=b*BigInt(r-i)/BigInt(i+1);
 }
 for(let i=r-1;i>=0;i--)tail[i]+=tail[i+1];
 const at=x=>tail[x<=0?0:x>r?r+1:x];
 let w2=1n, miss=0n, zero=0n, M=0n;
 for(let a2=0;a2<=r;a2++){
  let rem=r-a2, w1=1n; const b2=at(j-a2);
  for(let a1=0;a1<=rem;a1++){
   let a0=rem-a1,score=3*a1+5*a2, w=w1*w2,b0=at(j-a0);
   M+=w*b0;
   if(score<t)miss+=w*b2;
   if(score<=t-5*h)zero+=w*b0;
   if(a1<rem)w1=w1*BigInt(rem-a1)/BigInt(a1+1);
  }
  if(a2<r)w2=w2*BigInt(r-a2)/BigInt(a2+1);
 }
 const D=3n**BigInt(2*r);
 assert(zero>miss,'negative exact lower count');
 const ppm=(a,b)=>Number(1000000n*a/b);
 return {r,t,h,retainedPpm:ppm(M,D),relativeGenericPpm:ppm(M-miss,M),rawLowerDivDhPpm:ppm(zero-miss,D)};
}
const exactCounts=[];
for(let r of [400,1600]){
 const h=Math.floor(Math.sqrt(r)/20), tc=Math.ceil(8*r/3);
 exactCounts.push(asymptoticCounts(r,tc,h));
 exactCounts.push(asymptoticCounts(r,Math.ceil(8*r/3-4*Math.sqrt(r)),h));
}
console.log(JSON.stringify({rankChecks,caps,rowChecks,strict,hitN4,exactCounts}));
