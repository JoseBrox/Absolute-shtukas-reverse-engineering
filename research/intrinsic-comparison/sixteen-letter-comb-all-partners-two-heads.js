
function combOrientedWedgeProjection(){
 const V=Array.from({length:16},(_,j)=>j),p=(A)=>A.flatMap((x,j)=>A.slice(j+1).map(y=>[x,y])),E=p(V),n=E.length;
 const I=new Map(E.map(([a,b],j)=>[16*a+b,j])),val=(a,b)=>a===b?[-1,0]:a<b?[I.get(16*a+b),1]:[I.get(16*b+a),-1];
 const Z=()=>Array(n).fill(0);
 function maps(h){
  const vs=V.filter(b=>!(b&h)),C=E.map(([a,b])=>{
   const w=Z();function add(a,b,z){const [j,s]=val(a,b);if(s)w[j]+=s*z;}
   if(Boolean(a&h)===Boolean(b&h)){
    if(a&h)add(a,b,2);else add(a|h,b|h,-2);
    return w;
   }
   const z=a&h?b:a,t=a&h?(a^h):(b^h),sign=a&h?-1:1,s=z^t;
   if(z===0||t===0){const c=(z===0)+(t===0);for(const b of vs)add(b,(b^s)|h,sign*c);}
   if(z!==t){
    if(z===0||t===0){for(const b of vs){const c=b^s;if(b&&c&&b<c)add(b|h,c|h,-2*sign);}}
    else add(Math.min(z,t)|h,Math.max(z,t)|h,2*sign);
   }
   return w;
  });
  return C;
 }
 const M=[1,2,4,8].map(maps),checks=[];
 const ap=(x,M)=>E.map((_,j)=>x.reduce((z,x,k)=>z+x*M[k][j],0));
 for(const [i,Q]of M.entries()){
  let idem=0;
  for(const [a,w]of Q.entries())if(ap(w,Q).some((z,k)=>z!==2*w[k]))idem++;
  const pair=[];
  for(let j=i+1;j<4;j++){let count=0,sample=null;for(let a=0;a<n;a++){
   const u=ap(Q[a],M[j]),v=ap(M[j][a],Q),d=u.map((x,k)=>x-v[k]);if(d.some(Boolean)){count++;if(!sample)sample=[E[a],d.map((x,j)=>x?[E[j],x]:null).filter(Boolean)];}
  }pair.push({j,count,sample});}
  checks.push({i,idem,pair});
 }
 return {checks,M};
}

function verifyCombSharedQ(M0) {
 const L=Array.from({length:15},(_,j)=>j+1),V=[0,...L],p=(A)=>A.flatMap((x,j)=>A.slice(j+1).map(y=>[x,y])),E=p(V),n=E.length,
   idx=new Map(E.map(([a,b],j)=>[16*a+b,j])), Z=k=>Array(k).fill(0);
 function dot(x,y){let s=0;for(let t=x&y;t;t&=t-1)s^=1;return s;}
 function app(w,M){return E.map((_,j)=>w.reduce((z,x,k)=>z+x*M[k][j],0)/2);}
 const D=Object.fromEntries(L.map(m=>[m,E.flatMap(([a,b],j)=>(a^b)===m?[j]:[])]));
 const B=L.flatMap(m=>[E.map(([a,b])=>+((a^b)===m)),...D[m].slice(1).map(t=>E.map((_,j)=>j===t?2:0))]);
 function mark(l){
  const A=[];
  for(const [a,b]of E)if(dot(a,l)&&dot(b,l)){
   const v=Z(n),j=idx.get(16*a+b);v[j]=2;A.push({v,j,scale:2});
  }
  for(const m of L)if(dot(m,l)){
   const v=Z(n);for(const j of D[m]){const [a,b]=E[j];v[j]=dot(a,l)?-1:1;}
   A.push({v,j:idx.get(m),scale:1});
  }
  return A;
 }
 const M=Object.fromEntries(L.map(l=>[l,mark(l)]));
 function inMark(x,A){
  const c=A.map(({j,scale})=>x[j]/scale);if(c.some(u=>!Number.isInteger(u)))return false;
  return E.every((_,j)=>x[j]===A.reduce((z,{v},k)=>z+c[k]*v[j],0));
 }
 function det0(W){
  const A=W.map(x=>x.map(BigInt)),n=A.length;let s=1n,d=1n;
  for(let k=0;k<n-1;k++){
   let t=k;while(t<n&&!A[t][k])t++;if(t===n)return 0n;
   if(t!==k){[A[t],A[k]]=[A[k],A[t]];s=-s;}
   const q=A[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
    const B=q*A[i][j]-A[i][k]*A[k][j];if(B%d)throw Error('division inexact');A[i][j]=B/d;
   }
   for(let i=k+1;i<n;i++)A[i][k]=0n;d=q;
  }
  return s*A[n-1][n-1];
 }
 const out=[];
 for(const [k,h]of [1,2,4,8].entries()){
  const U=M0[k],P=M[h],badL=[],badI=[],badCarry=[];
  for(const [j,w]of B.entries()){
   const x=app(w,U);
   if(x.some(a=>!Number.isInteger(a))||L.some(m=>D[m].some(j=>(x[j]-x[D[m][0]])%2!==0)))badL.push(j);
   if(!inMark(x,P))badI.push(j);
  }
  for(const [l,A] of L.filter(l=>!(l&h)).map(l=>[l,M[l]]))for(const [j,{v}]of A.entries())if(!inMark(app(v,U),A))badCarry.push([l,j]);
  const dets=[];for(const l of L)if(l&h){
   const B=M[l].map(({v})=>{const x=app(v,U);return P.map(({j,scale})=>x[j]/scale);});
   dets.push([l,M[l].length,B.some(v=>v.some(x=>!Number.isInteger(x)))?null:String(det0(B))]);
  }
  out.push({h,badL,badI,badCarry,dets,fixed:P.every(({v})=>app(v,U).every((x,j)=>x===v[j]))});
 }
 return out;
}

const Q=combOrientedWedgeProjection(),R=verifyCombSharedQ(Q.M);
if(R.some(x=>x.badL.length||x.badI.length||x.badCarry.length||!x.fixed||x.dets.some(([l,n,d])=>n!==36||!["1","-1"].includes(d))))throw Error("actual shared-head condition failed");
if(Q.checks[0].pair.find(x=>x.j===1).count!==0)throw Error("first pair does not commute");
console.log(JSON.stringify({perHead:R,commutation:Q.checks}));
