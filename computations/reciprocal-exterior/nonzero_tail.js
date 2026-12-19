// Node.js exact integer nonlinear signed quota replay. Saturated sparse kernel, actual q marks, full 70x70 unit determinants.
function quotaExactLocal(m,i,rev=false){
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
 const unknowns=[],lookup=Array.from({length:56},()=>Array(56).fill(-1));
 for(let a=0;a<56;a++)for(let b=0;b<56;b++)if(!(U.WS[a]&i)&&(W.WS[b]&i)&&(U.WS[a]&W.WS[b])===U.WS[a]){
  lookup[a][b]=unknowns.length;unknowns.push([a,b]);
 }

 const rows=[];
 for(const a of [1,2])for(const l of L)if(!(l&a)){
  const AA=U.Ac[l].map(v=>v.map((x,j)=>[j,x]).filter(([j,x])=>x&&!(U.WS[j]&a))),BB=W.An[l].map(v=>v.map((x,j)=>[j,x]).filter(([j,x])=>x&&(W.WS[j]&a)));
  for(const A of AA)for(const B of BB){
    const R=[];for(const [x,a] of A)for(const [y,b] of B){const k=lookup[x][y];if(k>=0)R.push([k,a*b]);}
    if(R.length)rows.push(R);
  }
 }
 return {m,i,rev,unknowns,rows,U,W};
}

const abs=a=>a<0n?-a:a,gcd=(a,b)=>b?gcd(b,a%b):abs(a),lcm=(a,b)=>a/gcd(a,b)*b;
function sparseKernel(E,n){
 const piv=x=>Math.min(...x.keys());
 function reduce(A){if(!A.size)return A;const d=[...A.values()].reduce(gcd,0n),sg=A.get(piv(A))<0n?-1n:1n;return d===1n&&sg===1n?A:new Map([...A].map(([i,v])=>[i,v*sg/d]));}
 const G=new Map();
 for(const a of E){let x=reduce(new Map(a.map(([i,v])=>[i,BigInt(v)]).filter(([i,v])=>v)));
  while(x.size){const j=piv(x),b=G.get(j);if(!b){G.set(j,x);break;}
    const u=x.get(j),v=b.get(j),g=gcd(u,v),r=u/g,s=v/g;
    x=new Map([...x].map(([i,z])=>[i,z*s]));for(const [i,z] of b){const a=(x.get(i)??0n)-z*r;if(a)x.set(i,a);else x.delete(i);}x=reduce(x);
  }
 }
 const P=[...G.keys()].sort((a,b)=>b-a),F=[];
 for(let i=0;i<n;i++)if(!G.has(i)){
  const a=Array(n).fill(0n);a[i]=1n;
  for(const j of P){const R=G.get(j);let s=0n;for(const [k,v] of R)if(k!==j)s+=v*a[k];if(!s)continue;
   const d=R.get(j),g=gcd(s,d),m=d/g;for(let t=0;t<a.length;t++)a[t]*=m;a[j]=-s/g;
  }
  const g=a.reduce(gcd,0n),z=a.map(x=>Number(x/g));
  if(E.some(r=>r.reduce((s,[j,c])=>s+c*z[j],0)))throw Error('kernel residual');
  F.push(z);
 }
 return F;
}
function unitRows(A,d){const B=A.map(a=>[...a]);let h=0,P=[];
 for(let j=0;j<d;j++){let i=h;while(i<B.length&&Math.abs(B[i][j])!==1)i++;
  if(i===B.length){if(B.slice(h).some(a=>a[j]))throw Error('nonunit base');continue;}
  [B[i],B[h]]=[B[h],B[i]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
  for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const k=B[z][j];B[z]=B[z].map((x,t)=>x-k*B[h][t]);}P.push(j);h++;
 }return {B:B.slice(0,h),P};}
function unitKernel(A,d){const {B,P}=unitRows(A,d),out=[];
 for(let j=0;j<d;j++)if(!P.includes(j)){const w=Array(d).fill(0);w[j]=1;P.forEach((v,i)=>w[v]=-B[i][j]);out.push(w);}return out;}
function det(A){
 const n=A.length,M=A.map(L=>L.map(BigInt));let d=1n,s=1n;
 for(let i=0;i<n-1;i++){let p=i;while(p<n&&M[p][i]===0n)p++;if(p===n)return 0n;
 if(p!==i){[M[p],M[i]]=[M[i],M[p]];s=-s;}
 const q=M[i][i];for(let j=i+1;j<n;j++){for(let k=i+1;k<n;k++){const a=q*M[j][k]-M[j][i]*M[i][k];if(a%d)throw Error('Bareiss');M[j][k]=a/d;}M[j][i]=0n;}d=q;
 }return s*M[n-1][n-1];
}
const appl=(fam,vars,v)=>{const a=Array(56).fill(0);vars.forEach(([s,t],k)=>a[t]+=fam[k]*v[s]);return a;};
const dZ=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0),ap=(A,v)=>Array.from({length:A[0].length},(_,i)=>A.reduce((s,x,j)=>s+x[i]*v[j],0));
function rankBlock(A){
 const p=A.i,ps=unitRows(A.U.Ac[3],56).B,pt=unitRows(A.W.Ac[3],56).B,coords=A.W.WS.map((a,j)=>a&p?j:-1).filter(j=>j>=0);
 const K=unitKernel(A.U.WS.map((a,j)=>[a,j]).filter(([a])=>a&p).map(([a,j])=>ps.map(v=>v[j])),ps.length).map(x=>ap(ps,x));
 const Y=unitRows(pt.map(v=>coords.map(j=>v[j])),coords.length).B;
 return {K,Y,r:f=>det(Y.concat(K.map(x=>{const a=appl(f,A.unknowns,x);return coords.map(j=>a[j]);})))};
}
function cross(m,j){
 const i=3^j,R=quotaExactLocal(m,i,true),F=quotaExactLocal(m,j,false),U=R.U,W=F.W,
   kr=sparseKernel(R.rows,R.unknowns.length),kf=sparseKernel(F.rows,F.unknowns.length);
 if(kr.length!==1)throw Error('reverse kernel not line');
 const dr=rankBlock(R).r(kr[0]);if(dr!==1n&&dr!==-1n)throw Error('reverse not unit');
 const D=[];for(let u=0;u<56;u++)for(let v=0;v<56;v++)if(U.WS[u]===0&&W.WS[v]===3)D.push([u,v]);
 const rows=[];
 for(const a of [i,j])for(let l=1;l<16;l++)if(!(l&a)){
  const rs=U.Ac[l].map(v=>appl(kr[0],R.unknowns,v));
  const comps=rs.map(w=>kf.map(f=>appl(f,F.unknowns,w)));
  for(let k=0;k<U.Ac[l].length;k++)for(const w of W.An[l]){
   const v=U.Ac[l][k],d=D.map(([s,t])=>v[s]*w[t]),e=kf.map((_,x)=>a===i?-dZ(w,comps[k][x]):0);
   const v0=e.concat(d).map((x,i)=>[i,x]).filter(([i,x])=>x);
   if(v0.length)rows.push(v0);
  }
 }
 const K=sparseKernel(rows,kf.length+D.length),n=kf.length,Wit=rankBlock(F);
 let found=null,largest=0,tested=0;
 for(let k=0;k<3**K.length;k++){
  const u=K.map((_,i)=>Math.floor(k/3**i)%3-1);
  const sol=Array(n+D.length).fill(0).map((_,j)=>K.reduce((s,w,k)=>s+u[k]*w[j],0));
  const f=F.unknowns.map((_,j)=>kf.reduce((s,v,i)=>s+sol[i]*v[j],0)),d=Wit.r(f);tested++;
  if(Math.abs(Number(d))>largest)largest=Math.abs(Number(d));
  if(d===1n||d===-1n){found={u,det:Number(d),f:f.map((x,i)=>x?[i,x]:null).filter(Boolean),D:sol.slice(n).map((x,i)=>x?[i,x]:null).filter(Boolean),R:kr[0].map((x,i)=>x?[i,x]:null).filter(Boolean),forwardCoeff:sol.slice(0,n)};break;}
 }
 return {m,i,j,reverseDet:Number(dr),revDim:kr.length,fwdDim:n,allowed:K.length,tested,largest,found};
}
function quotaAssemble(m){
 const witX=cross(m,1),witB=cross(m,2);
 if(!witX.found||!witB.found)throw Error('witness absent');
 const V=[quotaExactLocal(m,1,false).U,quotaExactLocal(m,1,false).W,quotaExactLocal(m,2,false).W];
 const arr=[];
 for(const i of [1,2]){
  const F=quotaExactLocal(m,i,false),R=quotaExactLocal(m,i,true),p=i===1?witX:witB,t=i===1?witB:witX;
  arr.push({s:0,t:i,L:p.found.f.map(([j,v])=>F.unknowns[j].concat(v))});
  arr.push({s:i,t:0,L:t.found.R.map(([j,v])=>R.unknowns[j].concat(v))});
  if(p.found.D.length)throw Error('nonzero D unexpected');
 }
 const z=()=>Array.from({length:3},()=>Array(56).fill(0));
 const N=v=>{const out=z();for(const a of arr)for(const [s,t,b] of a.L)out[a.t][t]+=b*v[a.s][s];return out;};
 const proj=(v,i)=>v.map((w,a)=>w.map((x,j)=>V[a].WS[j]&i?x:0));
 const comb=(...args)=>{const a=z();for(const [sg,v] of args)for(let y=0;y<3;y++)for(let j=0;j<56;j++)a[y][j]+=sg*v[y][j];return a;};
 const q=(v,i)=>{const v0=proj(v,i),Nv=N(v);
  return comb([1,v0],[1,proj(Nv,i)],[-1,N(v0)],[1,N(N(v0))],[-1,N(proj(Nv,i))]);
 };
 let marks=0,images=0;
 for(const i of [1,2])for(let a=0;a<3;a++)for(const l of [...Array(15)].map((_,j)=>j+1).filter(l=>!(l&i))){
  for(const w of V[a].Ac[l]){
   const v=z();v[a]=w;const u=q(v,i);
   for(let b=0;b<3;b++){
    if(V[b].An[l].some(t=>dZ(t,u[b])))throw Error('actual carried mark fails');
    if(u[b].some((x,j)=>x&&!(V[b].WS[j]&i)))throw Error('head image fails');images++;
   }
   marks++;
  }
 }
 const result=[1,2].map(i=>{
  const rows=V.flatMap((A,a)=>unitRows(A.Ac[3],56).B.map(w=>{
   const v=z();v[a]=w;return q(v,i).flatMap((t,b)=>t.filter((_,j)=>V[b].WS[j]&i));
  }));
  const d=det(rows);if(d!==1n&&d!==-1n)throw Error('assembled restriction determinant '+d);
  return{head:i,rank:rows.length,det:Number(d)};
 });
 return {m,marks,images,result,arrowSupports:arr.map(v=>v.L.length)};
}

console.log(JSON.stringify(quotaAssemble(7)));
