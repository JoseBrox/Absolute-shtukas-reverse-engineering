
function auditTailCube(kind){
 const L=Array.from({length:15},(_,j)=>j+1),H=L.slice(0,7),axes=[1,2,4],V=[1,2,4,8],
 I=Array.from({length:8},(_,j)=>Array.from({length:8},(_,i)=>+(i===j))), zero=()=>Array(8).fill(0);
 const dZ=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0),ap=(v,M)=>M[0].map((_,j)=>v.reduce((z,x,k)=>z+x*M[k][j],0)),
 Pm=(A,B)=>A.map(v=>ap(v,B)),sub=(A,B)=>A.map((v,j)=>v.map((x,k)=>x-B[j][k])),
 add=(A,B)=>A.map((v,j)=>v.map((x,k)=>x+B[j][k])),is0=A=>!A.some(v=>v.some(Boolean)),
 ident=d=>Array.from({length:d},(_,j)=>Array.from({length:d},(_,i)=>+(i===j))),H3=H.concat([0]);
 const choose=(A,k)=>k===0?[[]]:A.flatMap((x,i)=>choose(A.slice(i+1),k-1).map(z=>[x,...z]));
 const dot=(x,y)=>{let r=0;for(let z=x&y;z;z&=z-1)r^=1;return r;},tf=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
 const qm=(m)=>{let j=1;const a=L.find(x=>(x&m)===x);return V.map(x=>{const t=x&m?8:0;if(x===a)return t;const u=j;j*=2;return u|t;});};
 const gp=(g,x)=>g.reduce((z,t,j)=>z^((x&(1<<j))?t:0),0),q=x=>Array.from({length:8},(_,j)=>j?-dot(x&7,j):1);
 const comb=l=>l<8?H.filter(y=>dot(l,y)).map(y=>I[y]):[q(l)],an=l=>l<8?[0,...H.filter(y=>!dot(l,y))].map(y=>I[y]):H.map(y=>I[y].map((x,i)=>i===0?dot(l^8,y):x));
 function er(x,k){
  const E=[];
  if(x<8){const y0=k&7,s=(k&8)?-1:1;
    E.push(k&8?H.reduce((a,j)=>a.map((y,i)=>i===j&&dot(j,x)?1:y),zero()):zero());
    for(const y of H)E.push(dot(y,x)?I[y]:I[y^y0].map(t=>-s*t));
  }else{const a=comb(x)[0],y0=k&7; E.push(!y0||k&8?a:zero());for(const y of H)E.push(y===y0?a.map(t=>t*((k&8)?1:-1)):zero());}
  return E;}
 const T=choose(Array.from({length:8},(_,j)=>j),3),tens=(A,B)=>A.flatMap(u=>B.map(v=>tf(u,v))),
 wedge=(a,b,c)=>T.map(([i,j,k])=>a[i]*(b[j]*c[k]-b[k]*c[j])-a[j]*(b[i]*c[k]-b[k]*c[i])+a[k]*(b[i]*c[j]-b[j]*c[i])),
 r=l=>l<8?2:1, d=kind==="comb"?8:kind==="or"?64:56,Id=ident(d);
 function unitRows(A,k){
  const B=A.map(a=>[...a]);let h=0;
  for(let j=0;j<k;j++){let i=h;while(i<B.length&&Math.abs(B[i][j])!==1)i++;
   if(i===B.length){if(B.slice(h).some(a=>a[j]))throw Error('nonunit native cut');continue;}
   [B[h],B[i]]=[B[i],B[h]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
   for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const n=B[z][j];B[z]=B[z].map((x,k)=>x-n*B[h][k]);}h++;
  }return B.slice(0,h);
 }
 function occ(M,t){
  const N=sub(I,M);
  return T.map(J=>{let w=Array(56).fill(0);
   for(let s=0;s<8;s++){
    if((s&1)+((s>>1)&1)+((s>>2)&1)<t)continue;
    const v=wedge(...J.map((a,b)=>s&(1<<b)?M[a]:N[a]));w=w.map((x,j)=>x+v[j]);
   }
   return w;
  });
 }
 function fLift(M){if(kind==="comb")return M;if(kind==="or")return tens(M,M);return T.map(J=>wedge(...J.map(a=>M[a])));}
 function chart(m){
  const g=qm(m),p=Object.fromEntries(axes.map(h=>[h,er(gp(g,h),L.find(k=>L.every(l=>dot(k,gp(g,l))===+(!!(l&h)))))])),
    E=Object.fromEntries(axes.map(h=>[h,kind==="comb"?p[h]:kind==="or"?sub(Id,tens(sub(I,p[h]),sub(I,p[h]))):occ(p[h],r(gp(g,h)))])),
    Ac={},An={};
  for(const l of L){const x=gp(g,l),A=comb(x),B=an(x),k=r(x);
   if(kind==="comb"){Ac[l]=A;An[l]=B;continue;}
   if(kind==="or"){Ac[l]=unitRows(tens(A,I).concat(tens(I,A)),64);An[l]=unitRows(tens(B,B),64);continue;}
   Ac[l]=unitRows(choose(A,k).flatMap(v=>choose(I,3-k).map(w=>wedge(...v,...w))),56);
   An[l]=unitRows(choose(B,4-k).flatMap(v=>choose(I,k-1).map(w=>wedge(...v,...w))),56);
  }
  return {m,g,Ac,An,p,E};
 }
 const Ms=[8,9,10,11,12,13,14,15],W=Object.fromEntries(Ms.map(m=>[m,chart(m)]));
 function lift(g,n,h){
  const f=x=>{const y=L.find(y=>gp(g,y)===x);return gp(n,y^((y&h)?8:0));};
  const u=f(8)^8,A=H.map((_,j)=>j+1).map(y=>{if(y>=8)throw Error('bad index');return y;});
  const P=[q(u)];
  for(const y of H){
   const z=H.find(z=>H.every(x=>dot(z,f(x))===dot(y,x)));
   if(!z)throw Error('not legitimate affine chart lift');
   P.push(I[z].map(a=>dot(z,u)?-a:a));
  }
  return P;
 }
 const N={},G={};let labels=0,baseIntertwines=0,fullIntertwines=0,squares=0;
 for(const m of Ms){
  const A=W[m];N[m]={};G[m]={};
  for(const h of axes){
   const B=W[m^h],U=lift(A.g,B.g,h),V=fLift(U);G[m][h]=V;
   for(const j of axes)if(j!==h){
    if(!is0(sub(Pm(A.p[j],U),Pm(U,B.p[j]))))throw Error('base intertwine '+[m,h,j]);
    if(!is0(sub(Pm(A.E[j],V),Pm(V,B.E[j]))))throw Error('full intertwine '+[m,h,j]);
    baseIntertwines++;fullIntertwines++;
   }
   N[m][h]=kind==="quota"||Boolean(m&h)?Pm(Pm(sub(Id,A.E[h]),V),B.E[h]):Id.map(v=>v.map(()=>0));
   if(!is0(sub(Pm(N[m][h],B.E[h]),N[m][h]))||!is0(Pm(A.E[h],N[m][h])))throw Error('not actual first-order retraction');
   for(const l of L)if(!(l&h))for(const v of A.Ac[l]){
    const x=ap(v,A.E[h]),y=ap(v,N[m][h]);
    for(const w of A.An[l]){labels++;if(dZ(w,x))throw Error('natural carry failure '+[m,h,l]);}
    for(const w of B.An[l]){labels++;if(dZ(w,y))throw Error('cross carry failure '+[m,h,l]);}
   }
  }
 }
 for(const m of Ms)for(const [i,j]of choose(axes,2)){
  if(!is0(sub(Pm(W[m].E[i],W[m].E[j]),Pm(W[m].E[j],W[m].E[i]))))throw Error('natural noncommutation');
  if(!is0(sub(Pm(G[m][i],G[m^i][j]),Pm(G[m][j],G[m^j][i]))))throw Error('bad cube atlas transport');
  if(!is0(sub(Pm(N[m][i],N[m^i][j]),Pm(N[m][j],N[m^j][i]))))throw Error('actual bidirectional commutator');
  squares++;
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
 function coordinateRows(B){
  const d=B[0].length,R=B.map((v,j)=>v.concat(B.map((_,k)=>+(j===k))));let h=0,ps=[];
  for(let j=0;j<d;j++){let i=h;while(i<R.length&&Math.abs(R[i][j])!==1)i++;
   if(i===R.length){if(R.slice(h).some(a=>a[j]))throw Error('nonunit target coordinates');continue;}
   [R[h],R[i]]=[R[i],R[h]];if(R[h][j]===-1)R[h]=R[h].map(x=>-x);
   for(let z=0;z<R.length;z++)if(z!==h&&R[z][j]){const n=R[z][j];R[z]=R[z].map((x,k)=>x-n*R[h][k]);}h++;ps.push(j);
  }
  const M=R.map(v=>v.slice(d));return x=>ap(ps.map(j=>x[j]),M);
 }
 const tsp=M=>M[0].map((_,j)=>M.map(v=>v[j])), negate=M=>M.map(v=>v.map(x=>-x));
 const dets=[],dualDets=[];for(const h of axes)for(const m of Ms.filter(m=>!(m&h))){
  const A=W[m],B=W[m^h],aC=coordinateRows(A.Ac[h]),bC=coordinateRows(B.Ac[h]),aD=coordinateRows(A.An[h]),bD=coordinateRows(B.An[h]),
   E1=sub(Id,tsp(A.E[h])),E2=sub(Id,tsp(B.E[h])),F1=negate(tsp(N[m^h][h])),F2=negate(tsp(N[m][h]));
  for(const l of L)if(l&h&&l!==h){
   const P=A.Ac[l].map(v=>aC(ap(v,A.E[h])).concat(bC(ap(v,N[m][h])))).concat(
    B.Ac[l].map(v=>aC(ap(v,N[m^h][h])).concat(bC(ap(v,B.E[h])))));
   if(P.length!==A.Ac[h].length+B.Ac[h].length)throw Error('not balanced partner rank');
   const d=det0(P);if(d!==1n&&d!==-1n)throw Error('nonunit full partner '+[kind,h,m,l,d]);
   dets.push([h,m,l,P.length,String(d)]);
   const D=A.An[l].map(v=>aD(ap(v,E1)).concat(bD(ap(v,F1)))).concat(
    B.An[l].map(v=>aD(ap(v,F2)).concat(bD(ap(v,E2)))));
   if(D.length!==A.An[h].length+B.An[h].length)throw Error('not balanced dual partner rank');
   const e=det0(D);if(e!==1n&&e!==-1n)throw Error('nonunit full dual '+[kind,h,m,l,e]);
   dualDets.push([h,m,l,D.length,String(e)]);
  }
 }
 return {kind,d,labels,baseIntertwines,fullIntertwines,squares,dets,dualDets};
}

for(const kind of ["comb","or","quota"]){
 const R=auditTailCube(kind);
 if(R.dets.length!==84||R.dualDets.length!==84||R.squares!==24||R.fullIntertwines!==48)throw Error('wrong complete audit scope');
 console.log(JSON.stringify({kind,d:R.d,marks:R.labels,baseIntertwiners:R.baseIntertwines,fullIntertwiners:R.fullIntertwines,
  squares:R.squares,primal:{num:R.dets.length,rank:[...new Set(R.dets.map(w=>w[3]))],signs:R.dets.map(q=>q[4])},
  dual:{num:R.dualDets.length,rank:[...new Set(R.dualDets.map(w=>w[3]))],signs:R.dualDets.map(q=>q[4])}}));
}