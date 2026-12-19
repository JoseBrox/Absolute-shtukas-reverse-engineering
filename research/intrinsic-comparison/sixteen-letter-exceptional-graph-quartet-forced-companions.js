
function runData(p=3){
const ax=[1,2,4],L=Array.from({length:15},(_,j)=>j+1),f=x=>(x%p+p)%p,inv=[0,...Array.from({length:p-1},(_,x)=>{let y=1;while(f((x+1)*y)!==1)y++;return y;})];
const vec=(n,fill)=>Array.from({length:n},(_,j)=>fill(j)),id=n=>vec(n,i=>vec(n,j=>+(i===j))),zero=n=>Array(n).fill(0);
const dot=(u,v)=>f(u.reduce((s,x,j)=>s+x*v[j],0));
const pivotR=(A,d)=>{
  const Q=Array(d).fill(null),P=[];
  for(const z of A){const w=z.map(f);for(let i=0;i<d;i++)if(w[i]){
   if(Q[i]){const k=p-w[i],v=Q[i];for(let j=i;j<d;j++)w[j]=(w[j]+k*v[j])%p;}
   else{const k=inv[w[i]];for(let j=i;j<d;j++)w[j]=(w[j]*k)%p;Q[i]=w;P.push(i);break;}
  }}return {Q,P:P.sort((a,b)=>a-b)};
};
function ns({Q,P},d){const V=[];for(let j=0;j<d;j++)if(!Q[j]){const v=zero(d);v[j]=1;
 for(let a=P.length-1;a>=0;a--){const i=P[a];v[i]=f(-dot(Q[i],v));}V.push(v);
}return V;}
const coordE=E=>{
 const d=E.length;const P=pivotR(E,d).Q.filter(Boolean),N=pivotR(id(d).map((w,j)=>w.map((x,k)=>x-E[j][k])),d).Q.filter(Boolean);
 const B=N.concat(P),I=id(d),Z=B.map((v,j)=>v.concat(I[j]));
 for(let i=0;i<d;i++){
  const j=Z.findIndex((v,j)=>j>=i&&v[i]);if(j<0)throw Error('not invertible');[Z[i],Z[j]]=[Z[j],Z[i]];
  Z[i]=Z[i].map(x=>f(x*inv[Z[i][i]]));for(let k=0;k<d;k++)if(k!==i&&Z[k][i]){const c=Z[k][i];Z[k]=Z[k].map((x,t)=>f(x-c*Z[i][t]));}
 }
 return {N,P,IX:Z.map(v=>v.slice(d))};
};
const sq=(A,d)=>A.map(v=>vec(d,j=>v[j]));
function transpose(A){return vec(A[0].length,i=>A.map(v=>v[i]));}
function sparseRow(v,offset=0){return v.flatMap((x,j)=>f(x)?[[offset+j,f(x)]]:[]);}
function sparse(A){return A.map(v=>sparseRow(v));}
function transSparse(A,d){
 const T=vec(d,()=>[]);for(let i=0;i<A.length;i++)for(const [j,x] of A[i])T[j].push([i,x]);return T;
}
const plusMap=(A,j,z)=>{const a=f((A.get(j)??0)+z);if(a)A.set(j,a);else A.delete(j);};
function stage(D,isComb=false,dual=false){
 const Ms=isComb?D.G.map(x=>x.m):D.Ms,d=isComb?8:D.d,n=Ms.length*d,I=id(d);
 const C=Ms.map((m,i)=>{
  const x=isComb?D.G[i]:D.W[m],E0=isComb?Object.fromEntries(ax.map(h=>[h,I.map((v,j)=>v.map(t=>t*+(!!(x.WS[j]&h))))])):x.E;
  const E=dual?Object.fromEntries(ax.map(h=>[h,transpose(E0[h]).map((v,j)=>v.map((t,k)=>I[j][k]-t))])):E0;
  let ac=isComb?x.ac:x.Ac,an=isComb?x.an:x.An;if(dual)[ac,an]=[an,ac];
  return {m,ac,an,E,B:{}};
 });
 const Q={};
 for(let a=0;a<3;a++){
  const h=ax[a];let rows;
  if(isComb)rows=D.Q[a];
  else rows=Ms.flatMap((m,i)=>D.W[m].E[h].map((v,k)=>vec(n,j=>{
   const t=j/d|0,z=j%d;return t===i?v[z]:Ms[t]===(m^h)?D.N[m][h][k][z]:0;
  })));
  if(dual)rows=transpose(rows).map((v,j)=>v.map((x,k)=>+(j===k)-x));
  const e=Ms.flatMap((m,i)=>C[i].E[h].map(v=>vec(n,j=>i===(j/d|0)?v[j%d]:0)));
  const N=rows.map((v,i)=>v.map((x,j)=>f(x-e[i][j])));
  const T=sparse(N.map((v,i)=>v.map((x,j)=>f(+(i===j)-x)))),Ti=sparse(N.map((v,i)=>v.map((x,j)=>f(+(i===j)+x))));
  Q[h]={r:sparse(rows),c:transSparse(sparse(rows),n),T,Ti,Tic:transSparse(Ti,n)};
 }
 return {n,d,Ms,C,Q,isComb,dual};
}
function fullArrows(S,T,h){
 const F=[],cc=[];
 for(let si=0;si<S.C.length;si++)for(let ti=0;ti<T.C.length;ti++){
  const A=S.C[si],B=T.C[ti],ias=si*S.d,iat=ti*T.d;
  const U=A.B[h]??=(coordE(A.E[h])),V=B.B[h]??=(coordE(B.E[h]));
  const n=U.N.length,m=V.P.length,R=[],Ut=transpose(U.IX).slice(0,n);
  if(!n||!m)continue;
  for(const l of L)if(!(l&h)){
   const u=pivotR(A.ac[l].map(v=>Ut.map(w=>dot(v,w))),n).Q.filter(Boolean),
    v=pivotR(B.an[l].map(v=>V.P.map(w=>dot(v,w))),m).Q.filter(Boolean);
   for(const a of u)for(const b of v)R.push(a.flatMap(x=>b.map(y=>f(x*y))));
  }
  const N=ns(pivotR(R,n*m),n*m);
  if(N.length)cc.push([A.m,B.m,N.length]);
  const U0=Ut.map(v=>{
   const a=new Map();for(let i=0;i<v.length;i++)if(v[i])for(const[j,x]of S.Q[h].Tic[ias+i])plusMap(a,j,x*v[i]);return [...a];
  });
  const V0=V.P.map(v=>{
   const a=new Map();for(let i=0;i<v.length;i++)if(v[i])for(const[j,x]of T.Q[h].T[iat+i])plusMap(a,j,x*v[i]);return [...a];
  });
  for(const z of N){
   const M=new Map();
   for(let k=0;k<z.length;k++)if(z[k])for(const [i,x]of U0[k/m|0])for(const [j,y]of V0[k%m])plusMap(M,i*T.n+j,x*y*z[k]);
   if(!M.size)throw Error('strict Hom lost conjugation');
   F.push(M);
  }
 }
 return {F,cc};
}
function addAR(M,A,F,n,m,O=0,c=1){
 for(const [k,x]of F){const i=k/m|0,j=k%m;for(const[t,y]of A[i])plusMap(M,O+t*m+j,c*x*y);}
}
function addRA(M,F,B,n,m,O=0,c=1){
 for(const [k,x]of F){const i=k/m|0,j=k%m;for(const[t,y]of B[j])plusMap(M,O+i*m+t,c*x*y);}
}
function rankCols(C){
 const P=new Map(),dep=[];
 for(let j=0;j<C.length;j++){
  const w=new Map(C[j]),v=new Map([[j,1]]);let done=false;
  while(w.size){
   let i=Infinity;for(const k of w.keys())if(k<i)i=k;const x=w.get(i);
   if(P.has(i)){
    const [u,t]=P.get(i);for(const[k,y]of u)plusMap(w,k,-x*y);for(const[k,y]of t)plusMap(v,k,-x*y);
   }else{
    const k=inv[x];if(k!==1){for(const [j,y]of w)w.set(j,f(y*k));for(const[j,y]of v)v.set(j,f(y*k));}
    P.set(i,[w,v]);done=true;break;}
  }
  if(!done)dep.push(v);
 }
 return {rank:P.size,dep,P};
}
function coupled(S,T){
 const rows=ax.map(h=>fullArrows(S,T,h)),A=[],C=[],bs=[[],[],[]],pairs=[[0,1],[0,2],[1,2]],O=S.n*T.n;
 for(let i=0;i<3;i++)for(const F of rows[i].F){const w=new Map();
  for(let k=0;k<3;k++){
   const [u,v]=pairs[k];if(i===u){addRA(w,F,T.Q[ax[v]].r,S.n,T.n,k*O,1);addAR(w,S.Q[ax[v]].c,F,S.n,T.n,k*O,-1);}
   if(i===v){addAR(w,S.Q[ax[u]].c,F,S.n,T.n,k*O,1);addRA(w,F,T.Q[ax[u]].r,S.n,T.n,k*O,-1);}
  }
  C.push(w);A.push([i,F]);
 }
 const Col=rankCols(C),B=Col.dep.map(d=>{const b=[new Map(),new Map(),new Map()];for(const[k,x]of d){const[i,F]=A[k];for(const[j,v]of F)plusMap(b[i],j,x*v);}return b;});
 return {rows,Col,B,A};
}

function path(F,G,n,m,donor=false){
 const pairs=[[0,1],[0,2],[1,2]],B=new Map();
 const F0=F.map(V=>{const U=vec(n,()=>[]);for(const[k,x]of V)U[k/m|0].push([k%m,x]);return U;}),
   G0=G.map(V=>{const U=vec(m,()=>[]);for(const[k,x]of V)U[k/n|0].push([k%n,x]);return U;});
 function dotadd(X,Y,a,b,off,c){
  for(const [k,x]of X){const i=k/b|0,j=k%b;for(const[t,y]of Y[j])plusMap(B,off+i*a+t,c*x*y);}
 }
 for(let k=0;k<3;k++){
  const [i,j]=pairs[k];
  dotadd(F[i],G0[j],n,m,k*n*n,1);dotadd(F[j],G0[i],n,m,k*n*n,-1);
  if(donor){dotadd(G[i],F0[j],m,n,3*n*n+k*m*m,1);dotadd(G[j],F0[i],m,n,3*n*n+k*m*m,-1);}
 }
 return B;
}
return {stage,fullArrows,coupled,rankCols,path,f};
}

function rawNativeCombFamily(kind,normals){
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

 const Ms=normals,W=Object.fromEntries(Ms.map(m=>[m,chart(m)]));
 const N=Object.fromEntries(Ms.map(m=>[m,Object.fromEntries(axes.map(h=>[h,Id.map(v=>v.map(()=>0))]))]));
 return {kind,d,Ms,W,N}; }
function ORSourceNaturalDonorSearch(allData,R,p=3){
const ax=[1,2,4],L=Array.from({length:15},(_,j)=>j+1),f=R.f;
const vec=(n,fn)=>Array.from({length:n},(_,j)=>fn(j)),id=n=>vec(n,i=>vec(n,j=>+(i===j))),I=id(8),Z=n=>Array(n).fill(0);
const dot=(u,v)=>f(u.reduce((s,x,j)=>s+x*v[j],0));
const ap=(v,A)=>A[0].map((_,j)=>f(v.reduce((s,x,k)=>s+x*A[k][j],0)));
const prod=(A,B)=>A.map(v=>ap(v,B));
const inv=[0,...vec(p-1,i=>{let j=1;while(f(j*(i+1))!==1)j++;return j;})];
function pivotR(A,d){
  const Q=Array(d).fill(null),P=[];
  for(const z of A){const w=z.map(f);for(let i=0;i<d;i++)if(w[i]){
   if(Q[i]){const k=p-w[i],v=Q[i];for(let j=i;j<d;j++)w[j]=(w[j]+k*v[j])%p;}
   else{const k=inv[w[i]];for(let j=i;j<d;j++)w[j]=(w[j]*k)%p;Q[i]=w;P.push(i);break;}
  }}return {Q,P:P.sort((a,b)=>a-b)};
};
function ns({Q,P},d){const V=[];for(let j=0;j<d;j++)if(!Q[j]){const v=Z(d);v[j]=1;
 for(let a=P.length-1;a>=0;a--){const i=P[a];v[i]=f(-dot(Q[i],v));}V.push(v);
}return V;}
const coord=A=>{
 const d=A.length,B=A.map((v,j)=>v.concat(id(d)[j]));
 for(let i=0;i<d;i++){
  const j=B.findIndex((v,j)=>j>=i&&v[i]);if(j<0)throw Error('not invertible');[B[i],B[j]]=[B[j],B[i]];
  B[i]=B[i].map(x=>f(x*inv[B[i][i]]));for(let k=0;k<d;k++)if(k!==i&&B[k][i]){const c=B[k][i];B[k]=B[k].map((x,t)=>f(x-c*B[i][t]));}
 }
 return B.map(v=>v.slice(d));
};
const tens=(A,B)=>A.flatMap(v=>B.map(w=>v.flatMap(x=>w.map(y=>f(x*y)))));

function exterior(a,b,c,ids){return ids.map(([i,j,k])=>f(a[i]*(b[j]*c[k]-b[k]*c[j])-a[j]*(b[i]*c[k]-b[k]*c[i])+a[k]*(b[i]*c[j]-b[j]*c[i])));}
function words(draw,m,kind,dual){
 const D=draw.W[m],Wa=[],A=[];
 for(let s=0;s<8;s++){
  const M=ax.reduce((V,h)=>V.map(v=>{const z=ap(v,D.p[h]);return s&h?z:v.map((x,j)=>x-z[j]);}),I);
  for(const x of pivotR(M,8).Q.filter(Boolean)){Wa.push(s);A.push(x);}
 }
 const IA=coord(A);let B,BI,W;
 if(kind==="comb"){B=A;BI=IA;W=Wa;}
 else if(kind==="or"){B=tens(A,A);BI=tens(IA,IA);W=Wa.flatMap(s=>Wa.map(t=>s|t));}
 else{
  const inds=[0,1,2,3,4,5,6,7],JJ=inds.flatMap((i,j)=>inds.slice(j+1).flatMap((t,k)=>inds.slice(j+k+2).map(u=>[i,t,u])));
  if(JJ.length!==56)throw Error('wedge indexing');
  B=JJ.map(s=>exterior(...s.map(j=>A[j]),JJ));BI=JJ.map(s=>exterior(...s.map(j=>IA[j]),JJ));
  W=JJ.map(s=>ax.reduce((r,h,j)=>r|(s.filter(k=>Wa[k]&h).length>=(D.g[j]<8?2:1)?h:0),0));
 }
 if(dual){[B,BI]=[transpose(BI),transpose(B)];W=W.map(v=>7^v);}
 const AC=dual?D.An:D.Ac,AN=dual?D.Ac:D.An,
  C=Object.fromEntries(L.map(l=>[l,AC[l].map(v=>ap(v,BI))])),An=Object.fromEntries(L.map(l=>[l,AN[l].map(v=>B.map(w=>dot(v,w)))]));
 return {m,W,C,An,B,BI,d:B.length,kind,dual};
}
function transpose(A){return A[0].map((_,j)=>A.map(v=>v[j]));}
function rowSparse(rows,n){
 const piv=new Map();
 for(const a of rows){let w=a;
  while(w.size){let i=n;for(const k of w.keys())if(k<i)i=k;const t=w.get(i);
   if(piv.has(i)){for(const[k,x]of piv.get(i)){const y=f((w.get(k)??0)-t*x);if(y)w.set(k,y);else w.delete(k);}}
   else{if(t!==1)for(const[k,x]of w)w.set(k,f(x*inv[t]));piv.set(i,w);break;}
  }
 }
 const Q=Array(n).fill(null),P=[...piv.keys()].sort((a,b)=>a-b);
 for(const i of P){Q[i]=Z(n);for(const[k,x]of piv.get(i))Q[i][k]=x;}
 return {Q,P};
}
function edge(A,B,h,mask=7^h){
 const NN=[],U=A.W.map((_,j)=>[]),V=B.W.map((_,j)=>[]);
 for(let i=0;i<A.d;i++)if(!(A.W[i]&h))for(let j=0;j<B.d;j++)if((B.W[j]&h)&&(B.W[j]&mask)===(A.W[i]&mask)){U[i].push([NN.length,j]);V[j].push([NN.length,i]);NN.push([i,j]);}
 const rows=[];
 for(const l of L)if(!(l&h)){
  const C=pivotR(A.C[l].map(v=>v.map((x,j)=>U[j].length?x:0)),A.d).Q.filter(Boolean),
   T=pivotR(B.An[l].map(v=>v.map((x,j)=>V[j].length?x:0)),B.d).Q.filter(Boolean);
  for(const c of C)for(const w of T){const r=new Map();for(let i=0;i<A.d;i++)if(c[i])for(const[k,j]of U[i])if(w[j])r.set(k,f(c[i]*w[j]));if(r.size)rows.push(r);}
 }
 const K=ns(rowSparse(rows,NN.length),NN.length).map(z=>new Map(NN.flatMap(([i,j],k)=>z[k]?[[i*B.d+j,z[k]]]:[])));
 return {K,NN};
}
const S=words(allData.or,7,"or",false),T=Object.entries(allData).flatMap(([k,A])=>A.Ms.flatMap(m=>[false,true].map(dual=>words(A,m,k,dual))));
function test(l){
 const U=S.C[l],dim=U.length,co={},space=S.W.flatMap((w,j)=>w&1?[U.map(u=>u[j])]:[]),base=[],list=[];
 for(const B of T){
  const key=[B.kind,B.m,B.dual].join(":"),F=edge(S,B,1),W=B.W.flatMap((w,j)=>w&1?[j]:[]),cols=[];
  for(const v of F.K){
   const Y=Array.from({length:B.d},()=>Array(dim).fill(0));
   for(const [k,x]of v)for(let i=0;i<dim;i++)Y[k%B.d][i]=R.f(Y[k%B.d][i]+U[i][k/B.d|0]*x);
   for(const j of W)if(Y[j].some(Boolean))cols.push(Y[j]);
  }
  const b=pivotR(cols,dim).Q.filter(Boolean);
  co[key]=[F.K.length,b.length];
  if(B.kind==="or"&&!B.dual&&[6,7].includes(B.m))base.push(...b);
  list.push([key,b]);
 }
 const out={base:pivotR(space.concat(base),dim).P.length,co};
 for(const name of ["comb","or","quota"]){
  const C=list.filter(([key,v])=>key.startsWith(name+":")).flatMap(x=>x[1]);
  out[name]=pivotR(space.concat(base,C),dim).P.length;
 }
 const all=pivotR(space.concat(...list.map(x=>x[1])),dim);out.whole=all.P.length;out.basis=all.Q.filter(Boolean);
 out.add=Object.fromEntries(list.map(([k,V])=>[k,pivotR(space.concat(base,V),dim).P.length]).filter(([k,a])=>a!==out.base));
 return out;
}

function targetFromRaw(d,g,raw,dual,name){
 const Id=id(d),es=raw.E,ac=raw.Ac,an=raw.An,A=[],W=[];
 for(let s=0;s<8;s++){
  const M=ax.reduce((V,h)=>V.map(v=>{const z=ap(v,es[h]);return s&h?z:v.map((x,j)=>x-z[j]);}),Id);
  for(const x of pivotR(M,d).Q.filter(Boolean)){W.push(s);A.push(x);}
 }
 if(W.length!==d)throw Error('not actual simultaneous native word split');
 const IA=coord(A);let B=A,BI=IA,C=ac,J=an,U=W;
 if(dual){B=transpose(IA);BI=transpose(A);C=an;J=ac;U=W.map(v=>7^v);}
 C=Object.fromEntries(L.map(l=>[l,C[l].map(v=>ap(v,BI))]));
 J=Object.fromEntries(L.map(l=>[l,J[l].map(v=>B.map(w=>dot(v,w)))]));
 return {d,W:U,C,An:J,B,BI,raw:g,name};
}
function accumulate(l,B){
 const U=S.C[l],dim=U.length,F=edge(S,B,1),W=B.W.flatMap((w,j)=>w&1?[j]:[]),cols=[];
 for(const a of F.K){
  const Y=Array.from({length:B.d},()=>Array(dim).fill(0));
  for(const [k,x]of a)for(let i=0;i<dim;i++)Y[k%B.d][i]=R.f(Y[k%B.d][i]+U[i][k/B.d|0]*x);
  for(const j of W)if(Y[j].some(Boolean))cols.push(Y[j]);
 }
 return {dim:F.K.length,fun:pivotR(cols,dim).Q.filter(Boolean)};
}

function quotient(B,l){
 const Y=B.C[l],pos=B.W.flatMap((w,j)=>w&1?[j]:[]),neg=B.W.flatMap((w,j)=>w&1?[]:[j]),d0=Y.length;
 const K=ns(pivotR(neg.map(j=>Y.map(v=>v[j])),d0),d0);
 const I=K.map(u=>pos.map(j=>dot(u,Y.map(v=>v[j])))),A=ns(pivotR(I,pos.length),pos.length);
 return {pos,A,i:K.length};
}
function accumulateQ(l,B){
 const U=S.C[l],dim=U.length,F=edge(S,B,1),H=quotient(B,l),cols=[];
 if(!H.A.length)return {dim:F.K.length,fun:[]};
 for(const a of F.K){
  const Y=Array.from({length:B.d},()=>Array(dim).fill(0));
  for(const [k,x]of a)for(let i=0;i<dim;i++)Y[k%B.d][i]=R.f(Y[k%B.d][i]+U[i][k/B.d|0]*x);
  for(const v of H.A){
   const z=vec(dim,j=>dot(v,H.pos.map(k=>Y[k][j])));
   if(z.some(Boolean))cols.push(z);
  }
 }
 return {dim:F.K.length,fun:pivotR(cols,dim).Q.filter(Boolean)};
}
function initQ(l){
 const {pos,A,i}=quotient(S,l),goal=S.C[l].length-i,Y=A.map(v=>S.C[l].map(u=>dot(v,pos.map(j=>u[j]))));
 return {Y,goal,i};
}
return {test,S,T,targetFromRaw,accumulate,pivotR,quotient,accumulateQ,initQ,edge,ns,coord,dot,ap};


}

function degreeOneNaturalCompanionQuartets(){
const L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],P=[3,5,7],V=[0,1,2,4,8],S=[0,2,4,6],d=4,n=16;
const v=(n,g)=>Array.from({length:n},(_,j)=>g(j)), id=n=>v(n,i=>v(n,j=>+(i===j))),I=id(4),I0=id(n),z=n=>Array(n).fill(0);
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
const ap=(x,M)=>{
 const u=z(M[0].length);for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<u.length;j++)u[j]+=x[i]*M[i][j];return u;
};
const tr=M=>v(M[0].length,j=>M.map(w=>w[j])),minus=(a,b)=>a.map((x,j)=>x-b[j]),is0=x=>x.every(y=>!y);
const gp=(f,x)=>f.reduce((s,a,j)=>s^((x&(1<<j))?a:0),0),bt=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;};
const avec=[z(4),...I],edges=new Map();
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)edges.set(V[i]^V[j],{v:minus(avec[j],avec[i]),ij:[i,j]});
function inv(A){
 const n=A.length,B=A.map((v,j)=>v.concat(id(n)[j]));
 for(let i=0;i<n;i++){
  const j=B.findIndex((v,j)=>j>=i&&Math.abs(v[i])===1);if(j<0)throw Error('not integral unit basis');[B[i],B[j]]=[B[j],B[i]];
  if(B[i][i]===-1)B[i]=B[i].map(x=>-x);
  for(let k=0;k<n;k++)if(k!==i&&B[k][i]){const c=B[k][i];B[k]=B[k].map((x,t)=>x-c*B[i][t]);}
 }return B.map(v=>v.slice(n));
}
const Pos={},Ann={};
for(const x of L)if(!edges.has(x)){
 Pos[x]=x===15?I:[];Ann[x]=x===15?[]:I;
}else{
 const a=edges.get(x).v,t=a.findIndex(v=>Math.abs(v)===1);
 const B=[a,...I.filter((_,j)=>j!==t)];
 Pos[x]=[a];Ann[x]=tr(inv(B)).slice(1);
}
function native(A){
 const mask=Object.fromEntries(H.map(h=>[h,L.find(k=>L.every(l=>bt(k,gp(A,l))===+(!!(l&h))))]));
 const ps=Object.fromEntries(H.map(h=>[h,V.slice(1).map(l=>bt(mask[h],l))]));
 const E=Object.fromEntries(H.map(h=>{
  const l=gp(A,h);
  if(!edges.has(l))return [h,I.map(u=>u.map(x=>(l===15?x:0)))];
  const a=edges.get(l).v,p=ps[h],den=dot(p,a);if(Math.abs(den)!==1)throw Error("not active vertex comparison");
  return [h,p.map(x=>a.map(y=>x*y*den))];
 }));
 const P=Object.fromEntries(L.map(l=>[l,Pos[gp(A,l)]])),Q=Object.fromEntries(L.map(l=>[l,Ann[gp(A,l)]]));
 return {A,mask,ps,E,P,Q};
}
function coords(B){
 if(!B.length)return _=>[];
 const R=B.map((v,j)=>v.concat(B.map((_,k)=>+(j===k))));let h=0,ps=[];
 for(let j=0;j<4;j++){let i=h;while(i<R.length&&Math.abs(R[i][j])!==1)i++;
  if(i===R.length){if(R.slice(h).some(a=>a[j]))throw Error('not unit target coordinates');continue;}
  [R[h],R[i]]=[R[i],R[h]];if(R[h][j]===-1)R[h]=R[h].map(x=>-x);
  for(let z=0;z<R.length;z++)if(z!==h&&R[z][j]){const c=R[z][j];R[z]=R[z].map((x,k)=>x-c*R[h][k]);}h++;ps.push(j);
 }
 if(h!==B.length)throw Error('target basis not full');
 const M=R.map(v=>v.slice(4));return x=>ap(ps.map(j=>x[j]),M);
}
function det0(A){
 const n=A.length;if(A.some(v=>v.length!==n))throw Error('not square');if(!n)return 1n;
 const R=A.map(v=>v.map(BigInt));let d=1n,s=1n;
 for(let k=0;k<n-1;k++){
  let j=k;while(j<n&&!R[j][k])j++;
  if(j===n)return 0n;if(j!==k){[R[k],R[j]]=[R[j],R[k]];s=-s;}
  const q=R[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
   const B=q*R[i][j]-R[i][k]*R[k][j];if(B%d)throw Error('not Bareiss divisible');R[i][j]=B/d;
  }
  for(let i=k+1;i<n;i++)R[i][k]=0n;d=q;
 }
 return s*R[n-1][n-1];
}
function atlas(A){
 const F=S.map(t=>[A[0]^gp(A,t),...A.slice(1)]),W=F.map(native),p=W[0].ps[1],parts=[0,...p],
  occ=S.map((s,i)=>W[i].P[1].length!==0),H0=occ.flatMap((x,j)=>x?[j]:[]),r=H0.length,q=occ.findIndex((_,j)=>W[j].P[1].length===4);
 if(W.some(T=>p.some((x,j)=>T.ps[1][j]!==x)))throw Error('not same phi1');
 function cross(h){
  const u=edges.get(gp(A,h));if(!u)return false;
  const r=parts[u.ij[0]],v=[0,...W[0].ps[h]].filter((_,j)=>parts[j]!==r);
  return new Set(v).size>1;
 }
 const effective=[2,4].filter(cross);
 const wasBad=q>=0&&effective.length===2;
 const u=W.map(T=>{
  const a=edges.get(gp(T.A,1));
  if(a){const z=dot(p,a.v);if(Math.abs(z)!==1)throw Error('head not transverse');return a.v.map(x=>x*z);}
  const b=[...edges.values()].find(v=>Math.abs(dot(p,v.v))===1);
  let u=b.v.map(x=>x*dot(p,b.v));
  for(const h of [2,4])if(edges.has(gp(T.A,h)))u=minus(u,ap(u,T.E[h]));
  if(dot(p,u)!==1)throw Error('no integral unit split');return u;
 });
 function M(s){
  if(occ[s])return v(4,j=>+(j===s));
  if(r===0)return z(4);
  if(r===1||r===3)return occ.map(Number);
  if(r===2){const m=occ.flatMap((x,j)=>!x?[j]:[]);return v(4,j=>+(j===H0[m.indexOf(s)]));}
  throw Error('unhandled scalar occupancy');
 }
 const d0=s=>effective.length?S[s]&effective[0]?-1:1:1;
 const Q1=I0.map((_,i)=>{
  const s=i/4|0,b=i%4,x=I[b],a=p[b],k=x.map((v,j)=>v-a*u[s][j]),R=M(s);
  return W.flatMap((T,t)=>u[t].map((v,j)=>a*R[t]*v+(t===q?k[j]*(p[j]?d0(s)*d0(q):1):0)));
 });
 const nativeMat=h=>I0.map((_,i)=>{
  const s=i/4|0,j=i%4;return W.flatMap((A,k)=>k===s?A.E[h][j]:z(4));
 });
 const R=[Q1,nativeMat(2),nativeMat(4)],tag=[];
 for(let i=0;i<3;i++){
  if(R[i].some((v,j)=>ap(v,R[i]).some((y,k)=>y!==v[k])))throw Error('not idempotent');
  for(let j=0;j<i;j++)if(!(wasBad&&i===2&&j===0)&&R[i].some((v,k)=>{const a=ap(v,R[j]),b=ap(R[j][k],R[i]);return a.some((x,m)=>x!==b[m]);}))throw Error('not commuting');
 }
 const compare=[],counter=[0,0],ident=[0,0],heads=[0,0];
 for(const dual of [false,true]){
  const ac=dual?"Q":"P",an=dual?"P":"Q",g=dual?1:0;
  const RR=dual?R.map(A=>tr(A).map((w,j)=>I0[j].map((a,k)=>a-w[k]))):R;
  function aa(a,x){return W.flatMap((_,j)=>a===j?x:z(4));}
  for(let i=0;i<3;i++){
   const h=H[i],Q=RR[i];
   for(let j=0;j<W.length;j++)for(const x of W[j][ac][h]){
    const v=aa(j,x);if(ap(v,Q).some((y,k)=>y!==v[k]))throw Error('not literally identity');ident[g]++;
   }
   for(const v of Q)for(let s=0;s<4;s++)for(const x of W[s][an][h]){
    if(dot(x,v.slice(4*s,4*s+4)))throw Error('not literal image');heads[g]++;
   }
   for(const l of L)if(!(l&h))for(let s=0;s<4;s++)for(const x of W[s][ac][l]){
    const u=ap(aa(s,x),Q);
    for(let t=0;t<4;t++)for(const y of W[t][an][l]){
     if(dot(y,u.slice(4*t,4*t+4)))throw Error('not genuine K carry');
     counter[g]++;
    }
   }
  }
  const C=W.map(T=>coords(T[ac][1]));
  for(const l of P){
   const M=W.flatMap((T,s)=>T[ac][l].map(x=>{const y=ap(aa(s,x),RR[0]);return C.flatMap((f,j)=>f(y.slice(4*j,4*j+4)));}));
   const rank=W.reduce((s,T)=>s+T[ac][1].length,0);
   if(M.length!==rank||M.some(v=>v.length!==rank))throw Error('wrong literal source/target ranks');const de=det0(M);
   if(de!==1n&&de!==-1n)throw Error('not exact unit comparison');
   compare.push([dual,l,rank,String(de)]);
  }
 }
 return {bad:wasBad,full:q,eff:effective.length,counter,ident,heads,compare,R,W};
}
return {atlas,native};
const seen=new Set(),histo={},carries=[0,0],ids=[0,0],ims=[0,0],scope={},reps=[];
let total=0,bad=0;
for(const a of L)for(const b of L)if(b!==a)for(const c of L)if(c!==a&&c!==b&&c!==(a^b)){
 const Z=[0,a,b,a^b,c,c^a,c^b,a^b^c];
 for(const d of L)if(!Z.includes(d)){
  const A=[a,b,c,d],k=A.join(",");if(seen.has(k))continue;
  for(const u of S)seen.add([a^gp(A,u),b,c,d].join(","));
  total++;
  const got=atlas(A);
  if(got.bad){bad++;if(reps.length<5)reps.push(A);continue;}
  const ty=(got.full>=0?"full":"none")+":"+got.eff;scope[ty]=(scope[ty]??0)+1;
  for(let i=0;i<2;i++){carries[i]+=got.counter[i];ids[i]+=got.ident[i];ims[i]+=got.heads[i];}
  for(const [dual,l,rank,de]of got.compare){
   const k=[dual,l,rank,de].join(":");histo[k]=(histo[k]??0)+1;
  }
 }
}
if(seen.size!==20160||total!==5040)throw Error('wrong regular raw calibrated atlas');
return {total,bad,good:total-bad,scope,carries,ids,ims,reps,histo};
}


function degreeTwoNaturalCompanionQuartets(){
const L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],P=[3,5,7],V=[0,1,2,4,8],S=[0,2,4,6],d=6,n=24,full=[13,14,15],Wedge=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const v=(n,g)=>Array.from({length:n},(_,j)=>g(j)), id=n=>v(n,i=>v(n,j=>+(i===j))),I=id(4),I6=id(6),I0=id(n),z=n=>Array(n).fill(0);
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
const ap=(x,M)=>{
 const u=z(M[0].length);for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<u.length;j++)u[j]+=x[i]*M[i][j];return u;
};
const tr=M=>v(M[0].length,j=>M.map(w=>w[j])),minus=(a,b)=>a.map((x,j)=>x-b[j]),is0=x=>x.every(y=>!y);
const gp=(f,x)=>f.reduce((s,a,j)=>s^((x&(1<<j))?a:0),0),bt=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;};
const avec=[z(4),...I],edges=new Map(),w=(a,b)=>Wedge.map(([i,j])=>a[i]*b[j]-a[j]*b[i]), wedgeM=A=>Wedge.map(([i,j])=>w(A[i],A[j]));
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)edges.set(V[i]^V[j],{v:minus(avec[j],avec[i]),ij:[i,j]});
function inv(A){
 const n=A.length,B=A.map((v,j)=>v.concat(id(n)[j]));
 for(let i=0;i<n;i++){
  const j=B.findIndex((v,j)=>j>=i&&Math.abs(v[i])===1);if(j<0)throw Error('not integral unit basis');[B[i],B[j]]=[B[j],B[i]];
  if(B[i][i]===-1)B[i]=B[i].map(x=>-x);
  for(let k=0;k<n;k++)if(k!==i&&B[k][i]){const c=B[k][i];B[k]=B[k].map((x,t)=>x-c*B[i][t]);}
 }return B.map(v=>v.slice(n));
}
const Pos={},Ann={};
for(const x of L)if(!edges.has(x)){
 Pos[x]=full.includes(x)?I6:[];Ann[x]=full.includes(x)?[]:I6;
}else{
 const a=edges.get(x).v,t=a.findIndex(v=>Math.abs(v)===1);
 const B=[a,...I.filter((_,j)=>j!==t)];
 const BB=wedgeM(B);Pos[x]=BB.slice(0,3);Ann[x]=tr(inv(BB)).slice(3);
}
function native(A){
 const mask=Object.fromEntries(H.map(h=>[h,L.find(k=>L.every(l=>bt(k,gp(A,l))===+(!!(l&h))))]));
 const ps=Object.fromEntries(H.map(h=>[h,V.slice(1).map(l=>bt(mask[h],l))]));
 const E=Object.fromEntries(H.map(h=>{
  const l=gp(A,h);
  if(!edges.has(l))return [h,I.map(u=>u.map(x=>(full.includes(l)?x:0)))];
  const a=edges.get(l).v,p=ps[h],den=dot(p,a);if(Math.abs(den)!==1)throw Error("not active vertex comparison");
  return [h,p.map(x=>a.map(y=>x*y*den))];
 }));
 const P=Object.fromEntries(L.map(l=>[l,Pos[gp(A,l)]])),Q=Object.fromEntries(L.map(l=>[l,Ann[gp(A,l)]]));
 const E6=Object.fromEntries(H.map(h=>[h,wedgeM(I.map((v,j)=>minus(v,E[h][j]))).map((w,j)=>minus(I6[j],w))]));
 return {A,mask,ps,E,E6,P,Q};
}
function coords(B){
 if(!B.length)return _=>[];
 const R=B.map((v,j)=>v.concat(B.map((_,k)=>+(j===k))));let h=0,ps=[];
 for(let j=0;j<6;j++){let i=h;while(i<R.length&&Math.abs(R[i][j])!==1)i++;
  if(i===R.length){if(R.slice(h).some(a=>a[j]))throw Error('not unit target coordinates');continue;}
  [R[h],R[i]]=[R[i],R[h]];if(R[h][j]===-1)R[h]=R[h].map(x=>-x);
  for(let z=0;z<R.length;z++)if(z!==h&&R[z][j]){const c=R[z][j];R[z]=R[z].map((x,k)=>x-c*R[h][k]);}h++;ps.push(j);
 }
 if(h!==B.length)throw Error('target basis not full');
 const M=R.map(v=>v.slice(6));return x=>ap(ps.map(j=>x[j]),M);
}
function det0(A){
 const n=A.length;if(A.some(v=>v.length!==n))throw Error('not square');if(!n)return 1n;
 const R=A.map(v=>v.map(BigInt));let d=1n,s=1n;
 for(let k=0;k<n-1;k++){
  let j=k;while(j<n&&!R[j][k])j++;
  if(j===n)return 0n;if(j!==k){[R[k],R[j]]=[R[j],R[k]];s=-s;}
  const q=R[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
   const B=q*R[i][j]-R[i][k]*R[k][j];if(B%d)throw Error('not Bareiss divisible');R[i][j]=B/d;
  }
  for(let i=k+1;i<n;i++)R[i][k]=0n;d=q;
 }
 return s*R[n-1][n-1];
}
function atlas(A){
 const F=S.map(t=>[A[0]^gp(A,t),...A.slice(1)]),W=F.map(native),p=W[0].ps[1],parts=[0,...p],
  occ=S.map((s,i)=>W[i].P[1].length!==0),fullOcc=S.map((s,i)=>W[i].P[1].length===6),q=fullOcc.filter(Boolean).length;
 if(W.some(T=>p.some((x,j)=>T.ps[1][j]!==x)))throw Error('not same phi1');
 function cross(h){
  const u=edges.get(gp(A,h));if(!u)return false;
  const r=parts[u.ij[0]],v=[0,...W[0].ps[h]].filter((_,j)=>parts[j]!==r);
  return new Set(v).size>1;
 }
 const effective=[2,4].filter(cross);
 
 const split=effective.length===2;
 const groups0=split?[[0,3],[1,2]]:[[0,1,2,3]],groups=[[0,1,2,3]];
 const imbalance=B=>groups0[0].filter(j=>B[j]).length!==groups0[1].filter(j=>B[j]).length;
 const wasBad=split&&(imbalance(occ)||imbalance(fullOcc));
 const u=W.map(T=>{
  const a=edges.get(gp(T.A,1));
  if(a){const z=dot(p,a.v);if(Math.abs(z)!==1)throw Error('head not transverse');return a.v.map(x=>x*z);}
  const b=[...edges.values()].find(v=>Math.abs(dot(p,v.v))===1);
  let u=b.v.map(x=>x*dot(p,b.v));
  for(const h of [2,4])if(edges.has(gp(T.A,h)))u=minus(u,ap(u,T.E[h]));
  if(dot(p,u)!==1)throw Error('no integral unit split');return u;
 });

 function M(s,occ){
  const grp=groups.find(g=>g.includes(s)),H0=grp.filter(j=>occ[j]),r=H0.length;
  if(occ[s])return v(4,j=>+(j===s));
  if(r===0)return z(4);
  if(r===1||r===3)return v(4,j=>+(grp.includes(j)&&occ[j]));
  if(r===2){const m=grp.filter(j=>!occ[j]);return v(4,j=>+(j===H0[m.indexOf(s)]));}
  throw Error('unhandled scalar occupancy');
 }
 const d0=s=>effective.length?S[s]&effective[0]?-1:1:1;
 const Q1=I0.map((_,i)=>{
  const s=i/6|0,b=i%6,[a,c]=Wedge[b],k=I[a].map((x,j)=>p[a]*I[c][j]-p[c]*I[a][j]);
  const c0=I6[b].map((x,j)=>x-w(u[s],k)[j]),R=M(s,occ),F=M(s,fullOcc);
  return W.flatMap((T,t)=>{
   const g=d0(s)*d0(t),N=w(u[t],k.map((x,j)=>x*(p[j]?g:1)));
   return N.map((x,j)=>R[t]*x+F[t]*c0[j]*((p[Wedge[j][0]]+p[Wedge[j][1]])%2?g:1));
  });
 });
 const nativeMat=h=>I0.map((_,i)=>{
  const s=i/6|0,j=i%6;return W.flatMap((A,k)=>k===s?A.E6[h][j]:z(6));
 });
 const R=[Q1,nativeMat(2),nativeMat(4)],tag=[];
 for(let i=0;i<3;i++){
  if(R[i].some((v,j)=>ap(v,R[i]).some((y,k)=>y!==v[k])))throw Error('not idempotent');
  for(let j=0;j<i;j++)if(!(wasBad&&i===2&&j===0)&&R[i].some((v,k)=>{const a=ap(v,R[j]),b=ap(R[j][k],R[i]);return a.some((x,m)=>x!==b[m]);}))throw Error('not commuting');
 }
 const compare=[],counter=[0,0],ident=[0,0],heads=[0,0];
 for(const dual of [false,true]){
  const ac=dual?"Q":"P",an=dual?"P":"Q",g=dual?1:0;
  const RR=dual?R.map(A=>tr(A).map((w,j)=>I0[j].map((a,k)=>a-w[k]))):R;
  function aa(a,x){return W.flatMap((_,j)=>a===j?x:z(6));}
  for(let i=0;i<3;i++){
   const h=H[i],Q=RR[i];
   for(let j=0;j<W.length;j++)for(const x of W[j][ac][h]){
    const v=aa(j,x);if(ap(v,Q).some((y,k)=>y!==v[k]))throw Error('not literally identity');ident[g]++;
   }
   for(const v of Q)for(let s=0;s<4;s++)for(const x of W[s][an][h]){
    if(dot(x,v.slice(6*s,6*s+6)))throw Error('not literal image');heads[g]++;
   }
   for(const l of L)if(!(l&h))for(let s=0;s<4;s++)for(const x of W[s][ac][l]){
    const u=ap(aa(s,x),Q);
    for(let t=0;t<4;t++)for(const y of W[t][an][l]){
     if(dot(y,u.slice(6*t,6*t+6)))throw Error('not genuine K carry');
     counter[g]++;
    }
   }
  }
  const C=W.map(T=>coords(T[ac][1]));
  for(const l of P){
   const M=W.flatMap((T,s)=>T[ac][l].map(x=>{const y=ap(aa(s,x),RR[0]);return C.flatMap((f,j)=>f(y.slice(6*j,6*j+6)));}));
   const rank=W.reduce((s,T)=>s+T[ac][1].length,0);
   if(M.length!==rank||M.some(v=>v.length!==rank))throw Error('wrong literal source/target ranks');const de=det0(M);
   if(de!==1n&&de!==-1n)throw Error('not exact unit comparison');
   compare.push([dual,l,rank,String(de)]);
  }
 }
 return {bad:wasBad,full:q,eff:effective.length,counter,ident,heads,compare,R,W};
}
return {atlas,native};
const seen=new Set(),histo={},carries=[0,0],ids=[0,0],ims=[0,0],scope={},reps=[];
let total=0,bad=0,why={};
for(const a of L)for(const b of L)if(b!==a)for(const c of L)if(c!==a&&c!==b&&c!==(a^b)){
 const Z=[0,a,b,a^b,c,c^a,c^b,a^b^c];
 for(const d of L)if(!Z.includes(d)){
  const A=[a,b,c,d],k=A.join(",");if(seen.has(k))continue;
  for(const u of S)seen.add([a^gp(A,u),b,c,d].join(","));
  total++;
  const got=atlas(A);
  if(got.bad){bad++;why[got.why.join()] = (why[got.why.join()]??0)+1;if(reps.length<5)reps.push(A);continue;}
  const ty=got.full+":"+got.eff;scope[ty]=(scope[ty]??0)+1;
  for(let i=0;i<2;i++){carries[i]+=got.counter[i];ids[i]+=got.ident[i];ims[i]+=got.heads[i];}
  for(const [dual,l,rank,de]of got.compare){
   const k=[dual,l,rank,de].join(":");histo[k]=(histo[k]??0)+1;
  }
 }
}
if(seen.size!==20160||total!==5040)throw Error('wrong regular raw calibrated atlas');
return {total,bad,good:total-bad,scope,carries,ids,ims,reps,histo,why};
}



function graphQuartetOrbitClasses(grade,GG){
 const L=Array.from({length:15},(_,j)=>j+1),V=[0,1,2,4,8],S=[0,2,4,6],G1=[15],G2=[13,14,15],Fl=grade===1?G1:G2,
   gp=(A,l)=>A.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),bt=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;},
   perm=v=>v.length?v.flatMap((x,j)=>perm(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
 const G=perm(V).map(v=>v.slice(1).map(x=>x^v[0])).filter(g=>Fl.every(l=>Fl.includes(gp(g,l))));
 const canon=f=>S.flatMap(s=>G.map(g=>[f[0]^gp(f,s),...f.slice(1)].map(a=>gp(g,a)).join(","))).sort()[0];
 const E=new Map();for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)E.set(V[i]^V[j],[i,j]);
 const seen=new Set(),bad=new Map(),good=new Map();
 for(const a of L)for(const b of L)if(a!==b)for(const c of L)if(c!==a&&c!==b&&c!==(a^b)){
  const Z=[0,a,b,a^b,c,c^a,c^b,a^b^c];for(const d of L)if(!Z.includes(d)){
   const f=[a,b,c,d],k=f.join(",");if(seen.has(k))continue;for(const s of S)seen.add([a^gp(f,s),b,c,d].join(","));
   const cx=GG.native(f),p=[0,...cx.ps[1]],z=S.map(s=>gp(f,1^s)),HH=z.map(v=>Fl.includes(v)),HF=z.map(v=>E.has(v)||Fl.includes(v)),
    eff=[2,4].filter(h=>{const r=E.get(gp(f,h));if(!r)return false;return new Set([0,...cx.ps[h]].filter((_,j)=>p[j]!==p[r[0]])).size>1;});
   function bal(A){return Number(A[0])+Number(A[3])===Number(A[1])+Number(A[2]);}
   const failure=grade===1?eff.length===2&&HH.some(Boolean):eff.length===2&&(!bal(HF)||!bal(HH)),c0=canon(f),M=failure?bad:good;
   (M.get(c0)??M.set(c0,[]).get(c0)).push(f);
  }
 }
 if(seen.size!==20160)throw Error('wrong raw atlas');
 return {grade,G:G.length,good:[...good].map(([k,v])=>[k,v[0],v.length]),bad:[...bad].map(([k,v])=>[k,v[0],v.length])};
}

function releaseSolve(S,R,Q,grade){
 const d=grade===1?4:6,n=4*d,f=R.f;
 const X=Q.W.map(w=>S.targetFromRaw(d,w.A,{E:grade===1?w.E:w.E6,Ac:w.P,An:w.Q},false,null));
 const A=X.flatMap((T,s)=>T.B.map(v=>{
  const b=X.flatMap((_,j)=>j===s?v:Array(d).fill(0));
  const y=S.ap(b,Q.R[0]);return new Map(X.flatMap((V,t)=>S.ap(y.slice(d*t,d*(t+1)),V.BI).flatMap((x,j)=>x?[[d*t+j,x]]:[])));
 }));
 const diag=new Map(X.flatMap((B,j)=>B.W.flatMap((w,i)=>w&4?[[n*(d*j+i)+d*j+i,1]]:[])));
 function plus(M,k,x){const h=f((M.get(k)??0)+x);if(h)M.set(k,h);else M.delete(k);}
 const Ac=Array.from({length:n},()=>[]);for(const [i,V]of A.entries())for(const[j,x]of V)Ac[j].push([i,x]);
 function cmt(M){
  const O=new Map();
  for(const[k,x]of M){const i=k/n|0,j=k%n;for(const[t,y]of A[j])plus(O,i*n+t,-x*y);for(const[s,y]of Ac[i])plus(O,s*n+j,x*y);}
  return O;
 }
 const U=[],cc=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const B=S.edge(X[i],X[j],4,0);
  if(B.K.length)cc.push([i,j,B.K.length]);
  for(const F of B.K)U.push(new Map([...F].map(([k,x])=>[(d*i+(k/d|0))*n+d*j+(k%d),x])));
 }
 const cols=U.map(cmt),b=cmt(diag),T=R.rankCols(cols.concat(b)),W=T.dep.find(w=>w.has(cols.length)),
   Y={sol:!!W,raw:U.length,cc,rank:T.rank,dim:T.dep.length,rhs:b.size};
 if(W){
  const a=W.get(cols.length),p=[...W].filter(([i,x])=>i<cols.length).map(([i,x])=>[i,f(a===1?x:2*x)]),Q=new Map(diag);
  for(const [i,x]of p)for(const[k,y]of U[i])plus(Q,k,x*y);
  if(cmt(Q).size)throw Error('wrong actual solution condition');
  Y.solCoefficients=p;
  Y.blocks=p.map(([i,x])=>[i,x,[...U[i]]]);
 }
 return Y;
}

const R=runData(3),S=ORSourceNaturalDonorSearch({or:rawNativeCombFamily("or",[6,7])},R,3),
 G=[degreeOneNaturalCompanionQuartets(),degreeTwoNaturalCompanionQuartets()],out=[];
for(const grade of [1,2])for(const[k,a,s]of graphQuartetOrbitClasses(grade,G[grade-1]).bad){
 const T=G[grade-1].atlas(a);if(!T.bad)throw Error('wrong removed class');
 const X=releaseSolve(S,R,T,grade),Q={grade,a,s,units:T.compare.filter(z=>!z[0]),raw:X.raw,sol:X.sol,rhs:X.rhs};
 if(X.raw||X.sol||!X.rhs||Q.units.length!==3)throw Error('unexpected isolated companion freedom');
 out.push(Q);
}
if(out.length!==11||out.filter(x=>x.grade===1).reduce((a,v)=>a+v.s,0)!==24||out.filter(x=>x.grade===2).reduce((a,v)=>a+v.s,0)!==120)throw Error('wrong original isolated companion census');
console.log(JSON.stringify(out,null,2));
