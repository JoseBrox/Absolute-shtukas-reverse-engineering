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

function buildQuotaSparse(G){
 const off=G.map((_,j)=>G.slice(0,j).reduce((z,w)=>z+w.WS.length,0)),WS=G.flatMap(W=>W.WS),n=WS.length,
 idx=(a,b)=>a*n+b, nz=(v)=>v.flatMap((x,j)=>x?[[j,x]]:[]);
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);for(;b;)[a,b]=[b,a%b];return a;}
 function normalize(v){let d=0n,k=Infinity;for(const [i,x]of v){d=gcd(x,d);k=Math.min(k,i);}
  if(k===Infinity)return k;const s=v.get(k)<0n?-d:d;
  if(s!==1n)for(const [i,x]of v)v.set(i,x/s);return k;
 }
 function sparseAdd(a,b,p=1n,q=1n){const d=new Map();for(const [k,v]of a)if(p*v)d.set(k,p*v);for(const [k,x]of b){const v=(d.get(k)??0n)+q*x;if(v)d.set(k,v);else d.delete(k);}return d;}
 function insert(B,v){let a=normalize(v);
  while(a!==Infinity){const b=B.get(a);if(!b){B.set(a,v);return;}const d=v.get(a);v=sparseAdd(v,b,1n,-d);a=normalize(v);}
 }
 function safe(z){const x=Number(z);if(!Number.isSafeInteger(x))throw Error('big exact coefficient');return x;}
 // The normalizer above gives a positive but not necessarily unit pivot.
 function put(B,v){let a=normalize(v);
  while(a!==Infinity){const b=B.get(a);if(!b){B.set(a,v);return;}const d=v.get(a),t=b.get(a),u=gcd(d,t);v=sparseAdd(v,b,t/u,-d/u);a=normalize(v);}
 }
 function nullB(B,n){
  const piv=[...B.keys()].sort((a,b)=>b-a),out=[];
  for(let f=0;f<n;f++)if(!B.has(f)){const x=new Map([[f,1n]]);
   for(const p of piv){const v=B.get(p), d=v.get(p);let c=0n;for(const [k,t]of v)c+=t*(x.get(k)??0n);
    if(c){const u=gcd(c,d);if(d/u!==1n)for(const [k,t] of x)x.set(k,t*d/u);x.set(p,-c/u);}
   }
   normalize(x);out.push(x);
  }
  return out;
 }
 function compact(G,kind){
  return Object.fromEntries(Array.from({length:15},(_,j)=>j+1).map(l=>{
   const B=new Map();for(const w of G[kind][l])put(B,new Map(nz(w).map(([j,x])=>[j,BigInt(x)])));
   return [l,[...B.values()].map(v=>[...v].map(([j,x])=>[j,safe(x)]))];
  }));
 }
 const Ac=G.map(W=>compact(W,"Ac")),An=G.map(W=>compact(W,"An"));
 function defs(h){
  const BA=[],profs=[];
  for(const [a,U]of G.entries())for(const [b,V]of G.entries()){
   const row=Array.from({length:U.WS.length},()=>Array(V.WS.length).fill(-1)),T=[];
   for(let x=0;x<U.WS.length;x++)if(!(U.WS[x]&h))for(let y=0;y<V.WS.length;y++)if((V.WS[y]&h)&&(U.WS[x]&V.WS[y])===U.WS[x]){
    const i=T.length;row[x][y]=i;T.push(idx(x+off[a],y+off[b]));
   }
   if(!T.length)continue;
   const B=new Map();
   for(let l=1;l<16;l++)if(!(l&h)){
    for(const s of Ac[a][l])for(const t of An[b][l]){
     const e=new Map();for(const [x,u]of s)for(const [y,v]of t)if(row[x][y]>=0)e.set(row[x][y],BigInt(u*v));
     if(e.size)put(B,e);
    }
   }
   const NS=nullB(B,T.length);
   for(const r of NS)BA.push([...r].map(([k,x])=>[T[k],safe(x)]));
   if(NS.length)profs.push([a,b,T.length,NS.length]);
  }
  return {h,B:BA,profs};
 }
 return {off,WS,n,X:defs(1),Y:defs(2)};
}

function quotaSoloCharacteristicZero(G,O){
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);for(;b;)[a,b]=[b,a%b];return a;}
 function normalize(v){let d=0n,k=Infinity;for(const [i,x]of v){d=gcd(x,d);k=Math.min(k,i);}
  if(k===Infinity)return k;const s=v.get(k)<0n?-d:d;for(const [i,x]of v)v.set(i,x/s);return k;
 }
 function plus(a,b,t=1n,u=1n){const d=new Map();for(const[k,v]of a)if(t*v)d.set(k,t*v);for(const[k,x]of b){const v=(d.get(k)??0n)+u*x;if(v)d.set(k,v);else d.delete(k);}return d;}
 function put(B,v){let a=normalize(v);
  while(a!==Infinity){const b=B.get(a);if(!b){B.set(a,v);return;}const d=v.get(a),t=b.get(a),u=gcd(d,t);v=plus(v,b,t/u,-d/u);a=normalize(v);}
 }
 function nullB(B,n){
  const piv=[...B.keys()].sort((a,b)=>b-a),out=[];
  for(let f=0;f<n;f++)if(!B.has(f)){const x=new Map([[f,1n]]);
   for(const p of piv){const v=B.get(p), d=v.get(p);let c=0n;for(const [k,t]of v)c+=t*(x.get(k)??0n);
    if(c){const u=gcd(c,d);if(d/u!==1n)for(const[k,t]of x)x.set(k,t*d/u);x.set(p,-c/u);}
   }
   normalize(x);out.push(x);
  }
  return out;
 }
 function unitRows(A,K){const B=A.map(a=>[...a]);let h=0;
  for(const j of K){let i=h;while(i<B.length&&Math.abs(B[i][j])!==1)i++;
   if(i===B.length){if(B.slice(h).some(a=>a[j]))throw Error('nonunit native P');continue;}
   [B[i],B[h]]=[B[h],B[i]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
   for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const n=B[z][j];B[z]=B[z].map((x,k)=>x-n*B[h][k]);}h++;
  }return B.slice(0,h);
 }
 function rankLe1(M){
  const a=M.findIndex(v=>v.some(Boolean));if(a<0)return true;const b=M[a].findIndex(x=>x),c=M[a][b];
  return M.every(v=>v.every((x,j)=>x*c===v[b]*M[a][j]));
 }
 const Q=[];
 for(const j of [1,2]){
  const i=3^j,H=G[0],Y=O[j===1?"X":"Y"].B,X=O[i===1?"X":"Y"].B;
  const F=Y.filter(v=>v.some(([k])=>Math.floor(k/O.n)<56&&k%O.n>=O.off[j]&&k%O.n<O.off[j]+56)).map(v=>v.map(([k,x])=>[Math.floor(k/O.n),k%O.n-O.off[j],BigInt(x)]));
  const R=X.find(v=>v.some(([k])=>Math.floor(k/O.n)>=O.off[i]&&Math.floor(k/O.n)<O.off[i]+56&&k%O.n<56)).map(([k,x])=>[Math.floor(k/O.n)-O.off[i],k%O.n,BigInt(x)]);
  const M=F.map(V=>{let T=new Map();for(const [a,b,x]of R)for(const [c,d,y]of V)if(b===c){
   const k=56*a+d,w=(T.get(k)??0n)+x*y;if(w)T.set(k,w);else T.delete(k);
  }return T;});
  let E=new Map();
  for(const k of new Set(M.flatMap(v=>[...v.keys()])))put(E,new Map(M.flatMap((v,j)=>v.has(k)?[[j,v.get(k)]]:[])));
  const N=nullB(E,F.length),A=H.WS.flatMap((x,k)=>x&j?[k]:[]),B=H.WS.flatMap((x,k)=>x&j?[]:[k]);
  const KP=unitRows(H.Ac[3],A.concat(B)).filter(v=>A.every(k=>!v[k])).map(v=>v.map(BigInt));
  const W=N.map(x=>{
   const M=KP.map(()=>Array(56).fill(0n));
   for(const [j,t]of x)for(const [a,b,v]of F[j])for(let s=0;s<KP.length;s++)M[s][b]+=t*v*KP[s][a];return M;
  });
  const control=W.every(rankLe1)&&W.every((A,a)=>W.slice(a+1).every(B=>rankLe1(A.map((v,j)=>v.map((x,k)=>x+B[j][k])))));
  Q.push({i,j,coefficientDim:N.length,partnerKernel:KP.length,pairSums:W.length*(W.length-1)/2,control,nonzero:W.map(A=>A.flat().filter(Boolean).length)});
 }
 return Q;
}

const G=[quotaData(3,1,false).U,quotaData(3,1,false).W,quotaData(3,2,false).W],O=buildQuotaSparse(G);
if(O.X.profs.map(x=>[x[0],x[1],x[3]].join()).join(";")!=="0,1,7;1,0,1"||
   O.Y.profs.map(x=>[x[0],x[1],x[3]].join()).join(";")!=="0,2,7;2,0,1")throw Error("unexpected rational carrier arrow space");
const R=quotaSoloCharacteristicZero(G,O);
if(R.some(x=>x.coefficientDim!==4||x.partnerKernel!==13||x.pairSums!==6||!x.control))throw Error("false rational rank-one certificate");
console.log(JSON.stringify({profile:[O.X.profs,O.Y.profs],tests:R}));
