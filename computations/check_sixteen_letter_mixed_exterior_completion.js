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
function quotaK5Bridge(j,known,verbose=false){
 const i=3^j,L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4,8],S=quotaData(3,i,false).W,T=quotaData(3,j,false).W;
 const slot=(W,s)=>W.WS.map((a,j)=>a===s?j:-1).filter(j=>j>=0),ss=slot(S,0),tt=slot(T,3),n0=ss.length,n1=tt.length,choose=(A,k)=>k===0?[[]]:A.flatMap((x,i)=>choose(A.slice(i+1),k-1).map(z=>[x,...z]));
 const I=H.map((_,j)=>H.map((_,i)=>+(i===j))),V=[0,...H],P=choose([0,1,2,3],2),E=new Map(choose(V,2).map(([a,b])=>[a^b,H.map(x=>+(x===b)-+(x===a))]));
 const I6=Array.from({length:6},(_,j)=>Array.from({length:6},(_,i)=>+(i===j)));
 const ex=(a,b)=>P.map(([i,j])=>a[i]*b[j]-a[j]*b[i]), dZ=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0);
 function w2(l){
  const u=E.get(l);
  if(!u)return (28672&(1<<(l-1)))?[[],I6]:[I6,[]];
  const k=u.findIndex(x=>x),an=I.filter((x,j)=>j!==k).map(w=>w.map((x,j)=>j===k?-dZ(u,w)/u[k]:x));
  return [choose(an,2).map(v=>ex(...v)),I.map(v=>ex(u,v)).filter(a=>a.some(Boolean))];
 }
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);for(;b;)[a,b]=[b,a%b];return a;}
 const prim=x=>{const g=x.reduce(gcd,0n),h=x.find(t=>t!==0n)??0n,d=h<0n?-g:g;return d?x.map(y=>y/d):x;};
 function er(A,d){
  const B=[];
  for(const a of A){let v=prim(a.map(BigInt));
   for(let j=0;j<d;j++)if(v[j]){
    if(B[j]){const t=v[j],u=B[j][j],g=gcd(t,u);v=prim(v.map((x,k)=>x*(u/g)-B[j][k]*(t/g)));}
    else{B[j]=v;break;}
   }
  }
  return B;
 }
 function ker(A,d){
  const B=er(A,d),P=Object.keys(B).map(Number);
  const F=Array.from({length:d},(_,j)=>j).filter(j=>!B[j]);
  return F.map(j=>{
   let x=Array(d).fill(0n);x[j]=1n;
   for(let z=P.length-1;z>=0;z--){const k=P[z],u=B[k][k],t=B[k].reduce((z,y,j)=>z+y*x[j],0n),g=gcd(t,u);
    x=x.map(y=>y*(u/g));x[k]=-t/g;x=prim(x);
   }
   return x.map(Number);
  });
 }
 function hm(U,src,W,tgt,h){
  const n=src.length,m=tgt.length,V=tgt.flatMap(y=>src.map(x=>[x,y]));
  const eq=[];
  for(const l of L)if(!(l&h))for(const a of U.Ac[l])for(const b of W.An[l]){
   const w=V.map(([x,y])=>a[x]*b[y]);if(w.some(Boolean))eq.push(w);
  }
  const X=ker(eq,V.length);return {rank:X.length,V,X,eq};
 }
 const bases=[ [13,7,6,8], [13,7,6,14], [13,7,8,6], [13,7,8,14], [13,7,14,6], [13,7,14,8]].map(A=>j===2?[A[1],A[0],A[2],A[3]]:A);
 const B=bases.map(g=>{
  const A=L.map(l=>w2(g.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0))),imm=[0,1,2,3,4,5];
  const M={WS:imm.map(()=>i),Ac:Object.fromEntries(L.map((l,k)=>[l,A[k][0]])),An:Object.fromEntries(L.map((l,k)=>[l,A[k][1]]))};
  if(M.Ac[i].length!==6||M.Ac[j].length!==0||M.Ac[3].length!==3)throw Error('helper status wrong');
  const U=hm(S,ss,M,imm,i),W=hm(M,imm,T,tt,j);
  const products=U.X.flatMap(a=>W.X.map(b=>tt.flatMap((_,r)=>ss.map((_,q)=>imm.reduce((z,_,u)=>z+b[r*6+u]*a[u*n0+q],0)))));
  return {g,U,W,products,M};
 });
 const U=hm(S,ss,T,tt,i),W=hm(S,ss,T,tt,j);
 const AUX=B.flatMap(x=>x.products),base=U.X.concat(W.X,AUX),
 C=U.V.map(([s,t])=>known.find(z=>z[0]===s&&z[1]===t)?.[2]??0);
 const cols=base.concat([C]),K=ker(U.V.map((_,r)=>cols.map(x=>x[r])),cols.length);
 const coeff=K.find(x=>x.at(-1)),marks=B.map(({g,U,W,products})=>[g,U.rank,W.rank,products.map(x=>x.filter(Boolean).length)]);
 return {i,j,ss,tt,marks,hom:[U.rank,W.rank],prod:AUX.length,span:er(U.V.map((_,r)=>base.map(x=>x[r])),base.length).filter(Boolean).length,middle:B.map(({M})=>M),
  denomin:coeff?.at(-1),coeff,high:B.map(({g,U,W})=>({g,U:U.X.map(x=>x.flatMap((v,k)=>v?[[...U.V[k],v]]:[])),W:W.X.map(x=>x.flatMap((v,k)=>v?[[...W.V[k],v]]:[]))})),
  D:W.X.map(x=>x.flatMap((v,k)=>v?[[...W.V[k],v]]:[])),E:U.X.map(x=>x.flatMap((v,k)=>v?[[...U.V[k],v]]:[])),C};
}

function assembledQuotaK5(known){
 const dims=[56,56,56,6,6,6,6,6,6],Ndim=dims.reduce((s,n)=>s+n,0),offset=dims.map((_,j)=>dims.slice(0,j).reduce((s,n)=>s+n,0));
 const Q=[quotaData(3,1,false).U,quotaData(3,1,false).W,quotaData(3,2,false).W];
 const atoms=empty=>Array.from({length:Ndim},()=>empty?[]:0),out=atoms(true),E=[],T=[[],[]],go=(s,t,x,y,c)=>out[offset[s]+x].push([offset[t]+y,c]);
 for(const j of [1,2]){
  for(const [rev,a,b] of [[false,0,j],[true,j,0]]){
   const U=Q[a],W=Q[b],vars=[];
   for(let x=0;x<56;x++)for(let y=0;y<56;y++)if(!(U.WS[x]&j)&&(W.WS[y]&j)&&(U.WS[x]&W.WS[y])===U.WS[x])vars.push([x,y]);
   for(const [k,c] of (rev?known[3^j].R:known[j].f)){const [x,y]=vars[k];go(a,b,x,y,c);}
  }
 }
 for(const j of [1,2]){
  const i=3^j,C=quotaK5Bridge(j,known[j].C);
  const c=C.coeff.at(-1),d=C.coeff.slice(0,-1).map(x=>x/c);
  for(const [k,t] of d.entries())if(t){
   const n=Q.length,w=C.high[k],mid=C.middle[k];
   Q.push(mid);
   for(const [x,y,v] of w.U[0])go(i,n,x,y,t*v);
   for(const [x,y,v] of w.W[0])go(n,j,x,y,v);
  }
  E.push([j,C.span,d]);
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
  if(target.length!==88||base.length!==88)throw Error('wrong projected P rank');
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
 if(CS.h!==2*d||KS.h!==2*d)throw Error('non-unit combined coker/ker maps '+[CS.h,KS.h]);
 const U=im(d).map(e=>{
  const y=ap(e.concat(e),CS.R).concat(zero(N-2*d));return ap(y,CS.L);
 });
 const VG=KS.L.map(v=>Array.from({length:d},(_,j)=>v[j]+v[j+d])).concat(Array.from({length:N-2*d},()=>zero(d)));
 const V=KS.R.map(v=>ap(v,VG));
 const signs=[];
 const subtract=(u,v)=>u.map((x,j)=>x-v[j]);
 const R=N+2*d;
 function newQ(a,w){
  const old=w.slice(0,N),donor=w.slice(N,N+d),sink=w.slice(N+d);
  const wake=ap(old,E[a]),du=ap(ap(donor,U),E[a]);
  const sv=ap(subtract(old,wake),V),dv=ap(du,V);
  return wake.map((x,j)=>x+du[j]).concat(zero(d),sink.map((x,j)=>x+sv[j]-dv[j]));
 }
 for(const w of im(R)){
  const t=newQ(0,w),z=newQ(1,w),cross0=newQ(0,z),cross1=newQ(1,t);
  if(newQ(0,t).some((x,j)=>x!==t[j])||newQ(1,z).some((x,j)=>x!==z[j]))throw Error('new Q not idempotent');
  if(cross0.some((x,j)=>x!==cross1[j]))throw Error('new Q did not commute');
  for(const a of [0,1]){
   const q=a?z:t, h=a+1, inX=(x,j)=>j>=N+d||(j<N&&Boolean(OLD.WS[j]&h));
   if(q.some((x,j)=>x&&!inX(x,j))||w.some((x,j)=>x&&inX(x,j))&&q.some((x,j)=>x!==w[j]))throw Error('actual positive image changed');
  }
 }
 for(const a of [0,1]){
  const T=OLD.ref[a],l=T.target.length;
  const M=mark.map(v=>{const x=ap(v,E[a]);return T.target.map(j=>x[j]).concat(ap(subtract(v,x),V));});
  for(const u of U){const x=ap(u,E[a]);M.push(T.target.map(j=>x[j]).concat(ap(x,V).map(t=>-t)));}
  if(M.length!==l+d)throw Error('wrong absorbed partner rank');
  const det=OLD.det0(M);if(det!==1n&&det!==-1n)throw Error('absorbed partner determinant '+det);
  signs.push(String(det));
 }
 return {N,d,ranks:dims.map(x=>88-x),combined:[CS.h,KS.h],signs,
  nonzeros:[U.flat().filter(Boolean).length,V.flat().filter(Boolean).length],
  max:[Math.max(...U.flat().map(Math.abs)),Math.max(...V.flat().map(Math.abs))],
  U,V};
}

const old=assembledQuotaK5(known),out=completeOld(old),sparse=M=>M.flatMap((v,i)=>v.flatMap((x,j)=>x?[[i,j,x]]:[]));
console.log(JSON.stringify({oldRank:out.N,newRank:out.N+2*out.d,scalarCopiesPerSide:out.d,oldPartnerRanks:out.ranks,combinedUnitPivots:out.combined,
 partnerDeterminants:out.signs,nonzeros:out.nonzeros,maxEntries:out.max,donorSupport:[3,7],U:sparse(out.U),V:sparse(out.V)}));
