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
function raw(n,loc,j){
 const st=words(n), rr=st.filter(w=>w.filter(x=>x===0).length>=j),
   cc=st.filter(w=>loc.some(i=>w[i]!==0));
 let on=new Set(loc);
 let M=rr.map(w=>cc.map(v=>w.reduce((s,x,i)=>s*(on.has(i)?tri[x][v[i]]:BigInt(x===v[i])),1n)));
 return {M,nr:rr.length};
}
function predicted(n,r,j,p,h){
 let q=n-r, defect=0, drop=0;
 for(let b=0;b<=q;b++){
  let w=comb(q,b)*2**(q-b),k=j-b;
  if(k<=0){drop+=w;continue;}
  if(k>r)continue;
  defect+=w*Math.min(h,(r-k+1)*vp(14n,p,h));
 }
 return {defect,drop};
}
let layouts=0,caps=0,reported=[];
for(let n=2;n<=5;n++){
 let r=Math.floor(n/2), ats= n<=4 ? Array.from({length:(1<<n)},(_,i)=>Array.from({length:n},(_,k)=>k).filter(k=>((i>>k)&1)!==0)).filter(a=>a.length===r) : [[0,2],[0,1],[1,4]];
 for(const loc of ats)for(const j of new Set([Math.max(1,Math.ceil(n/3)-1),Math.ceil(n/3),Math.ceil(n/3)+1])){
  const {M,nr}=raw(n,loc,j);
  const a=predicted(n,r,j,2n,0);
  const g=nr-a.drop;
  assert(length(M,997n,1)===g,'independent generic rank witness');
  layouts++;
  for(const p of [2n,3n,7n])for(let h=1;h<=4;h++){
   const e=h*g-length(M,p,h),pred=predicted(n,r,j,p,h).defect;
   assert(e===pred,'actual raw length mismatch '+[n,loc,j,p,h,e,pred]);caps++;
   if(n===4&&loc.join(",")==="0,2"&&j===2&&p===2n)reported.push({h,g,e});
  }
 }
}
const n=6,r=3,j=2;
console.log(JSON.stringify({layouts,caps,reported,n6:{rank:473-predicted(n,r,j,2n,0).drop,e1:predicted(n,r,j,2n,1).defect,e2:predicted(n,r,j,2n,2).defect,e3:predicted(n,r,j,2n,3).defect,amplifier:r*comb(n-1,j-1)*2**(n-j)}}));

const gcd=(a,b)=>{if(a<0n)a=-a; if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
const bareiss=(A)=>{
 if(!A.length)return 1n;
 let M=A.map(a=>[...a]),d=1n;
 for(let k=0;k<M.length-1;k++){
  const p=M[k][k];assert(p!==0n,"zero Gram pivot");
  for(let i=k+1;i<M.length;i++){for(let j=k+1;j<M.length;j++){
    const a=p*M[i][j]-M[i][k]*M[k][j];
    assert(a%d===0n,"not exact Bareiss");M[i][j]=a/d;
  }M[i][k]=0n;}
  d=p;
 }
 return M.at(-1).at(-1);
};
function gross(n,loc,j){
 const st=words(n), rr=st.filter(w=>w.filter(x=>x===0).length>=j),
   cc=st, on=new Set(loc);
 let M=rr.map(w=>cc.map(v=>w.reduce((s,x,i)=>s*(on.has(i)?tri[x][v[i]]:BigInt(x===v[i])),1n)));
 let scores=cc.map(v=>loc.reduce((s,i)=>s+[0,3,5][v[i]],0));
 const max=5*loc.length,piv=new Array(rr.length).fill(null);let score=0,rank=0;
 for(const i of cc.map((_,i)=>i).sort((a,b)=>scores[b]-scores[a])){
  let a=M.map(r=>r[i]);
  for(let k=0;k<a.length;k++){
   if(!a[k])continue;
   if(piv[k]){const v=piv[k][k],w=a[k];
    for(let t=k;t<a.length;t++)a[t]=v*a[t]-w*piv[k][t];
    const c=a.reduce((r,s)=>gcd(r,s),0n);
    if(c>1n)for(let t=k;t<a.length;t++)a[t]/=c;
   } else {piv[k]=a;score+=scores[i];rank++;break;}
  }
 }
 assert(rank===rr.length,"not full rank");
 return {M,scores,score,max};
}
let real=0,prime=0,caseN4=null;
for(let n=2;n<=4;n++){
 let r=Math.floor(n/2);
 for(const loc of Array.from({length:1<<n},(_,i)=>Array.from({length:n},(_,k)=>k).filter(k=>((i>>k)&1)!==0)).filter(a=>a.length===r)){
   let j=Math.ceil(n/3),g=gross(n,loc,j),s=r*comb(n-1,j-1)*2**(n-j);
   const Gram=g.M.map(row=>g.M.map(col=>row.reduce((a,x,i)=>a+x*col[i],0n)));
   assert(bareiss(Gram)===981n**BigInt(s),"real determinant mismatch");
   real++;
   for(const p of [2n,7n]){
     const D=p===2n?2*s:s,T=D+1,H=T*g.max;
     const b=g.scores.map(k=>p**BigInt(H-T*k));
     const A=g.M.map(row=>row.map((x,i)=>x*b[i]));
     const f=length(A,p,H);
     assert(T*g.score-f===D,"whole score loss mismatch");
     prime++;
     if(n===4&&loc.join(",")==="0,2") caseN4={n,r,j,amp:s,weightedPrimeExponents:[2*s,s],gramBase:981};
   }
 }
}
console.log(JSON.stringify({real,prime,caseN4}));
