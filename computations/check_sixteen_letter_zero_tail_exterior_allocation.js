function quotaData(m,i,rev=false){
 const choose=(s,k)=>k===0?[[]]:s.flatMap((x,i)=>choose(s.slice(i+1),k-1).map(z=>[x,...z]));
 const triples=choose(Array.from({length:8},(_,j)=>j),3);
 function wedge(a,b,c){return triples.map(([i,j,k])=>a[i]*(b[j]*c[k]-b[k]*c[j])-a[j]*(b[i]*c[k]-b[k]*c[i])+a[k]*(b[i]*c[j]-b[j]*c[i]));}
 const uniq=A=>[...new Map(A.filter(v=>v.some(x=>x)).map(x=>[x.join(','),x])).values()];
 const L=Array.from({length:15},(_,j)=>j+1),H=L.slice(0,7),e=j=>1n<<BigInt(j),low=x=>x&-x;
 const dot=(x,y)=>{let r=0;for(let z=x&y;z;z&=z-1)r^=1;return r;};
 const mod=x=>(x%3+3)%3, inv=x=>mod(x);
 const I=Array.from({length:8},(_,j)=>Array.from({length:8},(_,i)=>+(i===j))), zero=()=>Array(8).fill(0);
 const comb=l=>l<8?H.filter(y=>dot(l,y)).map(y=>I[y]):[Array.from({length:8},(_,i)=>i?-dot(l^8,i):1)];
 const an=l=>l<8?[0,...H.filter(y=>!dot(l,y))].map(y=>I[y]):H.map(y=>I[y].map((x,i)=>i===0?dot(l^8,y):x));
 const tf=(a,b)=>a.flatMap(x=>b.map(y=>x*y)),ap=(A,v)=>Array.from({length:A[0].length},(_,i)=>A.reduce((s,x,j)=>s+x[i]*v[j],0));
 const dZ=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),ts=A=>A[0].map((_,i)=>A.map(x=>x[i]));
 function row(A,d){
  const B=[];for(const z of A){const w=z.map(mod);for(let i=0;i<d;i++)if(w[i]){
   if(B[i]){const k=w[i];for(let j=i;j<d;j++)w[j]=mod(w[j]-k*B[i][j]);}
   else{const k=inv(w[i]);B[i]=w.map(x=>mod(x*k));break;}
  }}return B;
 }
 function nullS(A,d){const B=row(A,d),P=[];for(let j=0;j<d;j++)if(B[j])P.push(j);
  const out=[];for(let j=0;j<d;j++)if(!B[j]){const w=Array(d).fill(0);w[j]=1;
   for(let a=P.length-1;a>=0;a--){const i=P[a];w[i]=mod(-B[i].reduce((s,x,k)=>s+x*w[k],0));}
   out.push(w);
  }return out;}
 function unitRows(A,d){
   const B=A.map(a=>[...a]);let h=0,P=[];
   for(let j=0;j<d;j++){let i=h;while(i<B.length&&Math.abs(B[i][j])!==1)i++;
    if(i===B.length){if(B.slice(h).some(a=>a[j]))throw Error('nonunit base');continue;}
    [B[i],B[h]]=[B[h],B[i]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
    for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const k=B[z][j];B[z]=B[z].map((x,t)=>x-k*B[h][t]);}P.push(j);h++;
   }return {B:B.slice(0,h),P};
 }
 function qm(m){
  let j=1;const a=L.find(x=>(x&m)===x);const A=[1,2,4,8].map(x=>{const t=x&m?8:0;if(x===a)return t;const u=j;j*=2;return u|t;});return x=>A.reduce((s,j,k)=>s^((x&(1<<k))?j:0),0);
 }
 function er(x,k){
  const E=[];
  if(x<8){const y0=k&7,s=(k&8)?-1:1;
    E.push(k&8?H.reduce((a,j)=>a.map((y,i)=>i===j&&dot(j,x)?1:y),zero()):zero());
    for(const y of H)E.push(dot(y,x)?I[y]:I[y^y0].map(t=>-s*t));
  }else{const a=comb(x)[0],y0=k&7; E.push(!y0||k&8?a:zero());for(const y of H)E.push(y===y0?a.map(t=>t*((k&8)?1:-1)):zero());}
  return E;}
 function data(g){
  const es=[1,2].map(i=>{const k=L.find(k=>L.every(l=>dot(k,g(l))===Number(Boolean(l&i))));return er(g(i),k);});
  const A=[],ws=[];for(let s=0;s<4;s++){
   const C=I.map(x=>es.reduce((y,E,j)=>s&(1<<j)?ap(E,y):y.map((v,k)=>v-ap(E,y)[k]),x));
   const z=unitRows(C,8).B;for(const x of z){A.push(x);ws.push(s);}
  }
  const X=ts(A).map((w,j)=>w.concat(I[j])), Y=unitRows(X,8).B,coords=x=>Y.map(v=>dZ(v.slice(8),x));

  const r=l=>g(l)<8?2:1,WS=triples.map(J=>[1,2].reduce((s,l)=>s|((J.filter(j=>ws[j]&l).length>=r(l))?l:0),0));
  const Ac=Object.fromEntries(L.map(l=>[l,uniq(choose(comb(g(l)).map(coords),r(l)).flatMap(v=>choose(I,3-r(l)).map(u=>wedge(...v,...u))))]));
  const An=Object.fromEntries(L.map(l=>[l,uniq(choose(an(g(l)).map(x=>A.map(v=>dZ(v,x))),4-r(l)).flatMap(v=>choose(I,r(l)-1).map(u=>wedge(...v,...u))))]));
  return {WS,Ac,An,A};
 }
 const S=qm(m),T=x=>S(x^((x&i)?(3^i):0)),U=data(rev?T:S),W=data(rev?S:T);

 return {U,W};
}
// Node.js: stdout exact OR strict-raise equations in integer-adapted bases. Args geometry=3/7/11/15, repaired target head=1/2.
function assembleForwardQuota(known){
 const dims=[56,56,56],Ndim=dims.reduce((s,n)=>s+n,0),offset=dims.map((_,j)=>dims.slice(0,j).reduce((s,n)=>s+n,0));
 const Q=[quotaData(3,1,false).U,quotaData(3,1,false).W,quotaData(3,2,false).W];
 const atoms=empty=>Array.from({length:Ndim},()=>empty?[]:0),out=atoms(true),E=[],T=[[],[]],go=(s,t,x,y,c)=>out[offset[s]+x].push([offset[t]+y,c]);
 for(const j of [1,2]){
  for(const [rev,a,b] of [[false,0,j]]){
   const U=Q[a],W=Q[b],vars=[];
   for(let x=0;x<56;x++)for(let y=0;y<56;y++)if(!(U.WS[x]&j)&&(W.WS[y]&j)&&(U.WS[x]&W.WS[y])===U.WS[x])vars.push([x,y]);
   for(const [k,c] of (rev?known[3^j].R:known[j].f)){const [x,y]=vars[k];go(a,b,x,y,c);}
  }
 }

 const WS=Q.flatMap(w=>w.WS);if(WS.length!==Ndim)throw Error('wrong rank');
 const branch=[];
 for(const a of [0,1,2]){
  const count=Array(3).fill(0);
  for(let n=0;n<Ndim;n++){const v=atoms(false);for(const [x,s] of out[n])if(a===0||(WS[x]&a))for(const [y,t] of out[x])v[y]+=s*t;
   if(v.some(Boolean))throw Error('nonzero degree two');count[a]+=out[n].length;}
  branch.push(count[a]);
 }
 const dZ=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0);
 function apply(a,v,h){
  const w=atoms(false);
  v.forEach((s,j)=>{if(!s)return;const x=offset[a]+j,head=+(!!(WS[x]&h));w[x]+=head*s;for(const [y,t] of out[x])w[y]+=t*s*(+(!!(WS[y]&h))-head);});
  return w;
 }
 function unitRows(A,d){
   const B=A.map(a=>[...a]);let h=0;
   for(let j=0;j<d;j++){let i=h;while(i<B.length&&Math.abs(B[i][j])!==1)i++;
    if(i===B.length){if(B.slice(h).some(a=>a[j]))throw Error('nonunit primitive P base');continue;}
    [B[i],B[h]]=[B[h],B[i]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
    for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const k=B[z][j];B[z]=B[z].map((x,t)=>x-k*B[h][t]);}h++;
   }return B.slice(0,h);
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
 const expected=[1,1],ref=[];
 for(const h of [1,2]){
  let count=0;
  for(let a=0;a<Q.length;a++)for(let l=1;l<16;l++)if(!(l&h))for(const v of Q[a].Ac[l]){
   const w=apply(a,v,h);count++;
   for(let b=0;b<Q.length;b++)for(const f of Q[b].An[l])if(dZ(w.slice(offset[b],offset[b]+dims[b]),f))throw Error('actual carried failure '+[h,a,b,l]);
  }
  let base=[];for(let a=0;a<Q.length;a++)for(const v of unitRows(Q[a].Ac[3],56))base.push([a,v]);
  let target=WS.map((a,j)=>a&h?j:-1).filter(j=>j>=0);
  if(target.length!==70||base.length!==70)throw Error('wrong projected P rank');
  const C=base.map(([a,v])=>{const y=apply(a,v,h);return target.map(x=>y[x]);});
  ref.push({h,base,target,C});
 }
 return {Ndim,arrows:out.flat().length,branch,T,E,ref,Q,WS,dims,offset,out,apply,det0};
}

const known=[null,{"f":[[3,-1],[31,-1],[60,-1],[88,-1],[127,1],[151,-2],[161,-2],[170,-1],[179,-2],[189,-1],[198,-1],[205,-1],[213,-2],[218,-1],[223,-2],[232,-1],[241,-2],[246,-1],[251,-1],[260,-1],[267,-1],[286,1],[302,-1],[308,-1],[319,1],[343,-1],[353,-2],[362,-1],[371,-1],[381,-1],[390,-1],[397,-1],[405,-1],[410,-1],[415,-2],[424,-1],[433,-1],[438,-1],[443,-1],[452,-1],[459,-1],[478,1],[494,-1],[500,-1],[513,-1],[541,-1],[581,1],[597,-1],[603,-1],[621,1],[637,-1],[643,-1]],"R":[[28,1],[29,1],[33,1],[34,1],[120,1],[121,1],[125,1],[126,1],[201,1],[202,1],[243,1],[244,1],[246,1],[247,1],[317,1],[318,1],[343,1],[344,1]],"C":[[2,53,-4],[7,54,-4],[22,55,-4]]},{"f":[[3,1],[31,-1],[60,1],[88,-1],[127,-1],[156,2],[173,1],[184,-2],[189,-1],[201,-1],[205,-1],[218,-1],[235,-1],[246,1],[251,1],[263,1],[267,1],[286,-1],[302,-1],[308,1],[319,1],[343,-1],[348,-2],[365,-1],[371,1],[376,2],[381,1],[393,1],[397,1],[405,1],[410,1],[427,1],[433,-1],[438,-1],[443,-1],[455,-1],[459,-1],[478,1],[494,1],[500,-1],[513,1],[541,-1],[581,-1],[597,-1],[603,1],[621,1],[637,1],[643,-1]],"R":[[22,-1],[23,1],[27,1],[28,-1],[114,-1],[115,1],[119,1],[120,-1],[201,-1],[202,1],[237,-1],[238,1],[240,1],[241,-1],[317,-1],[318,1],[343,-1],[344,1]],"C":[[1,49,4],[6,50,4],[21,51,4]]}];

function completeOld(OLD){
 const im=(m,n=m)=>Array.from({length:m},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), zero=n=>Array(n).fill(0);
 function reduceUnit(A,full=true){
  const n=A.length,m=A[0].length,C=A.map(v=>[...v]),L=im(n),R=im(m);
  const t=(C,i,j)=>{[C[i],C[j]]=[C[j],C[i]];},tc=(C,i,j)=>{for(const r of C)[r[i],r[j]]=[r[j],r[i]];};
  let h=0;
  top: for(;h<Math.min(n,m);h++){
   let x=h,y=h;
   outer:for(;x<n;x++)for(y=h;y<m;y++)if(Math.abs(C[x][y])===1)break outer;
   if(x===n)break;
   t(C,h,x);t(L,h,x);tc(C,h,y);tc(R,h,y);
   if(C[h][h]===-1){C[h]=C[h].map(x=>-x);L[h]=L[h].map(x=>-x);}
   for(let i=0;i<n;i++)if(i!==h&&C[i][h]){
    const z=C[i][h];for(let j=0;j<m;j++)C[i][j]-=z*C[h][j];for(let j=0;j<n;j++)L[i][j]-=z*L[h][j];
   }
   for(let j=0;j<m;j++)if(j!==h&&C[h][j]){
    const z=C[h][j];for(let i=0;i<n;i++)C[i][j]-=z*C[i][h];for(let i=0;i<m;i++)R[i][j]-=z*R[i][h];
   }
  }
  if(full&&C.slice(h).some(v=>v.slice(h).some(Boolean)))throw Error('nonunit residual '+h);
  return {h,C,L,R};
 }
 const ap=(x,M)=>Array.from({length:M[0].length},(_,i)=>x.reduce((z,a,j)=>z+a*M[j][i],0));
 const N=OLD.Ndim;
 const E=OLD.ref.map(({h})=>OLD.Q.flatMap((G,a)=>im(G.WS.length).map(x=>OLD.apply(a,x,h))));
 const mark=OLD.ref[0].base.map(([a,v])=>zero(N).map((_,j)=>v[j-OLD.offset[a]]??0));
 const C=[],K=[],dims=[];
 for(const a of [0,1]){
  const T=OLD.ref[a],D=reduceUnit(T.C),s=T.C.length-D.h;dims.push(s);
  for(const x of D.L.slice(D.h))K.push(ap(x,mark));
  const A=E[a].map(v=>T.target.map(j=>v[j]));
  const F=A.map(v=>ap(v,D.R).slice(D.h));C.push(F);
 }
 if(dims[0]!==dims[1])throw Error('unequal coranks');
 const d=dims[0],Cs=C[0].map((x,j)=>x.concat(C[1][j])),CS=reduceUnit(Cs),KS=reduceUnit(K);
 if(KS.h!==2*d)throw Error('non-unit combined old kernel map '+KS.h);
 const A=reduceUnit(C[0]),K0=A.L.slice(d),M=K0.map(v=>ap(v,C[1])),Z=reduceUnit(M),r=Z.h;
 const kBasis=Z.L.slice(0,r).map(v=>ap(v,K0));
 let U0=A.L.slice(0,d),YU=U0.map(v=>ap(ap(v,C[1]),Z.R)),W=reduceUnit(YU.map(a=>a.slice(r))),b=W.h;
 if(b!==d-r)throw Error('second coker repeat rank '+b);
 U0=W.L.map(w=>ap(w,U0));YU=U0.map(v=>ap(ap(v,C[1]),Z.R));
 const U=U0.map((v,k)=>{
  const change=Array.from({length:r},(_,j)=>+(k===b+j)-YU[k][j]);
  const z=r?ap(change,kBasis):zero(N);return v.map((w,j)=>w+z[j]);
 });
 const VG=KS.L.map(v=>Array.from({length:d},(_,j)=>v[j]+v[j+d])).concat(Array.from({length:N-2*d},()=>zero(d)));
 const V=KS.R.map(v=>ap(v,VG));
 const signs=[];
 const subtract=(u,v)=>u.map((x,j)=>x-v[j]);
 for(const a of [0,1]){
  const T=OLD.ref[a],l=T.target.length;
  const M=mark.map(v=>{const x=ap(v,E[a]);return T.target.map(j=>x[j]).concat(ap(subtract(v,x),V));});
  for(const u of U){const x=ap(u,E[a]);M.push(T.target.map(j=>x[j]).concat(ap(x,V).map(t=>-t)));}
  if(M.length!==l+d)throw Error('wrong absorbed partner rank');
  const det=OLD.det0(M);if(det!==1n&&det!==-1n)throw Error('absorbed partner determinant '+det);
  signs.push(String(det));
 }
 return {N,d,ranks:dims.map(x=>70-x),combined:[CS.h,KS.h],signs,
  nonzeros:[U.flat().filter(Boolean).length,V.flat().filter(Boolean).length],
  max:[Math.max(...U.flat().map(Math.abs)),Math.max(...V.flat().map(Math.abs))],
  U,V};
}

function maskExcursions(OLD,AB){
 const {U,V,d}=AB,E=OLD.ref.map(({h})=>OLD.Q.flatMap((G,a)=>Array.from({length:G.WS.length},(_,j)=>OLD.apply(a,G.WS.map((_,k)=>+(k===j)),h))));
 const dZ=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0);
 const ap=(x,M)=>Array.from({length:M[0].length},(_,i)=>x.reduce((z,a,j)=>z+a*M[j][i],0));
 const K=Array.from({length:12},(_,i)=>i+4);
 const oldIm=U.map(u=>E.map(P=>ap(u,P))),pairs=oldIm.map(M=>M.map(z=>ap(z,V)));
 function inCut(w,l){return OLD.Q.every((G,k)=>G.An[l].every(f=>!dZ(f,w.slice(OLD.offset[k],OLD.offset[k]+G.WS.length))));}
 const okD=oldIm.map(W=>K.filter(l=>[1,2].every(h=>l&h||inCut(W[h-1],l))));
 const okS=Array.from({length:d},(_,s)=>K.filter(l=>[1,2].every(h=>l&h||OLD.Q.every((G,k)=>G.Ac[l].every(w=>{
  const v=Array.from({length:OLD.Ndim},(_,j)=>w[j-OLD.offset[k]]??0),q=OLD.apply(k,w,h);return v.reduce((z,x,j)=>z+(x-q[j])*V[j][s],0)===0;
 })))));
 const conflict=(a,b,l)=>!(l&3)&&pairs[a][0][b]!==pairs[a][1][b];
 function alloc(maxCand,disjoint=false){
  const ansD=Array(d).fill(0),ansS=Array(d).fill(0),ND=Array(16).fill(0),NS=Array(16).fill(0);
  const vars=okD.map((x,j)=>[0,j,x]).concat(okS.map((x,j)=>[1,j,x])).sort((a,b)=>a[2].length-b[2].length);
  function bt(t){
   if(t===vars.length)return true;
   const [q,i,L]=vars[t],his=q?ansS:ansD,old=q?ansD:ansS,n=q?NS:ND;
   for(const l of [...L].sort((a,b)=>n[a]-n[b]||(Boolean(a&3)?1:0)-(Boolean(b&3)?1:0))){
    if(n[l]>=maxCand||old.some((w,j)=>w===l&&(disjoint||conflict(q?j:i,q?i:j,l))))continue;
    n[l]++;his[i]=l;if(bt(t+1))return true;his[i]=0;n[l]--;
   }
   return false;
  }
  return bt(0)?{ansD,ansS,ND,NS}:null;
 }
 return {okD,okS,alloc2:alloc(2),alloc1:alloc(1),alloc3:alloc(3),pairs};
}
const old=assembleForwardQuota(known),AB=completeOld(old),R=maskExcursions(old,AB);

const donor=[7,11,15,7,4,11],sink=[8,4,12,8,4,7];
for(let a=0;a<AB.d;a++){
 if(!R.okD[a].includes(donor[a])||!R.okS[a].includes(sink[a]))throw Error('nonliteral absorber mark');
 for(let h=0;h<2;h++)for(let b=0;b<AB.d;b++)if(R.pairs[a][h][b])throw Error('B=0 needs a scalar correction');
}
const sps=A=>A.flatMap((v,i)=>v.flatMap((x,j)=>x?[[i,j,x]]:[]));
console.log(JSON.stringify({rank:AB.N+2*AB.d,nativePartnerRanks:AB.ranks,d:AB.d,partnerDeterminants:AB.signs,combined:AB.combined,
 nonzero:AB.nonzeros,donorSupport:donor.map(x=>[3,x]),sinkMissing:sink.map(x=>[3,x]),U:sps(AB.U),V:sps(AB.V)}));
