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

function k5ExactModels(bases,dual=false){
 const H=[1,2,4,8],L=Array.from({length:15},(_,j)=>j+1),Vs=[0,...H],p=(A)=>A.flatMap((x,j)=>A.slice(j+1).map(y=>[x,y]));
 const Edge=new Map(p(Vs).map(([a,b])=>[a^b,H.map(v=>+(v===b)-+(v===a))]));
 const I=H.map((_,j)=>H.map((_,i)=>+(i===j))),I6=p([0,1,2,3]).map((_,j)=>p([0,1,2,3]).map((_,i)=>+(i===j)));
 const ex=(x,y)=>p([0,1,2,3]).map(([a,b])=>x[a]*y[b]-x[b]*y[a]),dotZ=(x,y)=>x.reduce((s,v,j)=>s+v*y[j],0);
 const m=(g,l)=>g.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0), f=l=>[13,14,15].includes(l);
 const dot=(x,y)=>{let r=0;for(let z=x&y;z;z&=z-1)r^=1;return r;};
 function unit(A,d){
  const B=A.map(a=>[...a]);let h=0;
  for(let j=0;j<d;j++){
   let k=h;while(k<B.length&&Math.abs(B[k][j])!==1)k++;
   if(k===B.length){if(B.slice(h).some(v=>v[j]))throw Error('nonunit basis pivot');continue;}
   [B[h],B[k]]=[B[k],B[h]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
   for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const n=B[z][j];B[z]=B[z].map((x,k)=>x-n*B[h][k]);}
   h++;
  }
  return B.slice(0,h);
 }
 function charts(g){
  const E=[];
  for(const i of [1,2]){
   const x=m(g,i),u=Edge.get(x);
   if(!u){E.push(f(x)?I:I.map(w=>w.map(()=>0)));continue;}
   const q=L.find(k=>L.every(l=>dot(k,m(g,l))===+(!!(l&i)))),v=H.map(x=>dot(q,x)),z=dotZ(v,u);
   if(Math.abs(z)!==1)throw Error('K normal not unit');
   E.push(v.map(x=>u.map(t=>t*z*x)));
  }
  const ap=(x,M)=>H.map((_,j)=>x.reduce((y,v,i)=>y+v*M[i][j],0));
  const A=[],WS=[];
  for(let w=0;w<4;w++){
   const C=I.map(u=>E.reduce((v,X,j)=>w&(1<<j)?ap(v,X):v.map((x,k)=>x-ap(v,X)[k]),u));
   for(const u of unit(C,4)){A.push(u);WS.push(w);}
  }
  const inv0=unit(I.map((row,j)=>A.map(v=>v[j]).concat(row)),4).map(v=>v.slice(4));
  const coords=u=>inv0.map(w=>dotZ(w,u)),anCoords=u=>A.map(w=>dotZ(w,u));
  const word=p(WS).map(([a,b])=>a|b),Ac={},An={};
  for(const l of L){
   const x=m(g,l),u=Edge.get(x);
   if(!u){Ac[l]=f(x)?I6:[];An[l]=f(x)?[]:I6;continue;}
   Ac[l]=unit(I.map(v=>ex(coords(u),v)),6);
   const k=u.findIndex(v=>Math.abs(v)===1);
   const dis=I.filter((_,j)=>j!==k).map(w=>w.map((x,j)=>j===k?-dotZ(u,w)/u[k]:x)).map(anCoords);
   An[l]=unit(p(dis).map(([a,b])=>ex(a,b)),6);
   if(Ac[l].length!==3||An[l].length!==3||Ac[l].some(v=>An[l].some(w=>dotZ(v,w))))throw Error('bad wedge annihilator');
  }
  return dual?{g,WS:word.map(w=>3^w),Ac:An,An:Ac}:{g,WS:word,Ac,An};
 }
 const heads=[1,2,3].flatMap(a=>[1,2,3].filter(b=>b!==a).map(b=>[a,b,4,8]));
 return bases.map(charts);
}


function donorGauge(c,Q,G){
 const H=[1,2],L=Array.from({length:15},(_,j)=>j+1),V=[0,1,2,4,8],F=[13,14,15],pos=[1,4,7,10,13,16],Z=k=>Array(k).fill(0);
 const per=A=>A.length?A.flatMap((x,i)=>per(A.filter(y=>y!==x)).map(l=>[x,...l])):[[]];
 const m=(g,l)=>g.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),co=(g,a)=>a.map(v=>m(g,v));
 const St=per(V).map(p=>p.slice(1).map(a=>a^p[0])).filter(h=>F.every(l=>F.includes(m(h,l)))),T=per([4,8,12]).map(a=>[1,2,a[0],a[1]]);
 const key=g=>St.map(s=>co(s,g).join(",")).sort()[0],edge=new Set(V.flatMap((x,i)=>V.slice(i+1).map(y=>x^y)));
 const used=new Set(pos.flatMap(j=>T.map(t=>key(co(G[j].g,t))))),invA=new Map();
 for(const a of L)for(const b of L)if(a!==b&&[a,b,a^b].every(x=>edge.has(x))){
  const P=[0,a,b,a^b];for(const u of L)if(!P.includes(u))for(const v of L)if(!P.includes(v)&&!P.includes(v^u)){
   const g=[a,b,u,v],s=key(g);if(!invA.has(s))invA.set(s,g);
  }
 }
 const candidates=[false,true].flatMap(d=>[...invA].map(([key,g])=>({g,key,d,W:k5ExactModels([g],d)[0]})));
 function structure(W){
  const A=[0,1,2,3].map(w=>W.WS.flatMap((v,j)=>v===w?[j]:[]));
  if(A.map(l=>l.length).join()!=="1,2,2,1")throw Error('wrong graph word ranks');
  const C=W.Ac[3].map(v=>A[1].concat(A[2],A[3]).map(j=>v[j]));let h=0;
  for(let j=0;j<5;j++){
   let k=h;while(k<C.length&&Math.abs(C[k][j])!==1)k++;
   if(k===C.length){if(C.slice(h).some(v=>v[j]))throw Error('nonunit graph P');continue;}
   [C[h],C[k]]=[C[k],C[h]];if(C[h][j]===-1)C[h]=C[h].map(x=>-x);
   for(let z=0;z<C.length;z++)if(z!==h&&C[z][j]){const n=C[z][j];C[z]=C[z].map((x,k)=>x-n*C[h][k]);}h++;
  }
  if(C.length!==3||C[0][0]!==1||C[1][1]!==1||C[2].join()!=="0,0,0,0,1"||W.Ac[3].some(v=>v[A[0][0]]))throw Error('P not graph');
  return {A,J:C.slice(0,2).map(v=>v.slice(2,4))};
 }
 let ms=[];
 for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++)if(Math.abs(a*d-b*c)===1)ms.push([[a,b],[c,d]]);
 ms=[...new Map(ms.map(A=>[A.flat().map(x=>(x%3+3)%3).join(),A])).values()];if(ms.length!==48)throw Error('wrong GL2 mod3 inventory');
 const inv=([[a,b],[c,d]])=>{const x=a*d-b*c;if(Math.abs(x)!==1)throw Error('nonunit two');return [[d*x,-b*x],[-c*x,a*x]];},
 mm=(A,B)=>A.map(v=>B[0].map((_,j)=>v.reduce((z,x,k)=>z+x*B[k][j],0))),dot=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0);
 function maps(A,J,B,K,X,s,t){
  const y=mm(mm(inv(J),X),K),M=Array.from({length:6},()=>Z(6)),N=M.map(v=>[...v]);
  for(const [w,u]of [[0,s],[3,t]]){M[A[w][0]][B[w][0]]=u;N[B[w][0]][A[w][0]]=u;}
  for(const [w,U]of [[1,X],[2,y]]){const z=inv(U);for(let a=0;a<2;a++)for(let b=0;b<2;b++){M[A[w][a]][B[w][b]]=U[a][b];N[B[w][a]][A[w][b]]=z[a][b];}}
  return [M,N];
 }
 const AA=c.globalCorrections.map(V=>V.filter(([a,b])=>a>=168||b>=168));
 const result=[];
 for(const a of pos){
  const old=168+6*a,I={},O={};
  for(const h of H)for(const l of L)if(!(l&h)){
   const g=AA[h-1].filter(([a,b])=>a<168&&b>=old&&b<old+6),v=AA[h-1].filter(([a,b])=>b<168&&a>=old&&a<old+6);
   const Fi=new Map(),Fo=new Map();
   for(const [j,W]of Q.entries()){
    for(const x of W.Ac[l]){const w=Z(6);for(const [a,b,t]of g)if((a/56|0)===j)w[b-old]+=t*x[a%56];if(w.some(Boolean))Fi.set(w.join(),w);}
    for(const x of W.An[l]){const w=Z(6);for(const [a,b,t]of v)if((b/56|0)===j)w[a-old]+=t*x[b%56];if(w.some(Boolean))Fo.set(w.join(),w);}
   }
   if(Fi.size)I[l]=[...(I[l]??[]),...Fi.values()];if(Fo.size)O[l]=[...(O[l]??[]),...Fo.values()];
  }
  const C=structure(G[a]),out=[];
  for(const x of candidates){const D=structure(x.W);let ok=null;
   loop:for(const [X,s,t]of ms.flatMap(X=>[[-1,-1],[-1,1],[1,-1],[1,1]].map(([s,t])=>[X,s,t]))){
    const [A,B]=maps(C.A,C.J,D.A,D.J,X,s,t);
    for(const l of L){
     if(I[l]&&I[l].some(v=>{const w=mm([v],A)[0];return x.W.An[l].some(z=>dot(w,z)%3);}))continue loop;
     if(O[l]&&x.W.Ac[l].some(v=>{const w=mm([v],B)[0];return O[l].some(z=>dot(w,z)%3);}))continue loop;
    }
    ok={A,B};break;
   }
   if(ok)out.push({g:x.g,d:x.d,key:x.key,used:x.d&&used.has(x.key),...ok});
  }
  result.push({a,n:out.length,fresh:out.filter(x=>!x.used).length,orig:G[a].g,choices:out});
 }
 return {candidates:candidates.length,used:used.size,nGL2:ms.length,result};
}

const auditSource={"dockets":[[1,4,2,12],[1,4,2,14],[1,4,12,2]],"globalCorrections":[[[0,71,-1],[1,71,-1],[2,72,-1],[3,72,-1],[6,86,1],[7,74,-2],[7,96,-2],[7,108,-1],[8,74,-2],[8,96,-1],[8,108,-1],[10,109,-1],[11,74,-2],[11,87,-1],[11,96,-2],[11,108,-1],[12,74,-2],[12,87,-1],[12,96,-1],[12,108,-1],[14,109,-1],[15,97,1],[17,110,-1],[19,110,-1],[21,86,1],[22,74,-1],[22,96,-2],[22,108,-1],[23,74,-1],[23,96,-1],[23,108,-1],[25,109,-1],[26,74,-1],[26,87,-1],[26,96,-2],[26,108,-1],[27,74,-1],[27,87,-1],[27,96,-1],[27,108,-1],[29,109,-1],[30,97,1],[32,110,-1],[34,110,-1],[36,89,-1],[37,89,-1],[40,99,1],[42,111,-1],[44,111,-1],[46,99,1],[48,111,-1],[50,111,-1],[57,9,-1],[57,13,1],[57,24,1],[57,28,-1],[57,212,4],[62,16,-1],[62,18,1],[62,31,1],[62,33,-1],[62,248,4],[70,20,-1],[70,35,1],[70,210,-4],[70,246,-4],[77,41,-1],[77,43,1],[77,47,1],[77,49,-1],[77,176,4],[85,45,-1],[85,51,1],[85,174,-4],[85,210,4],[95,54,-1],[95,55,1],[95,174,4],[95,246,4],[193,111,1],[197,74,1],[197,99,1],[229,109,1],[233,71,1],[233,96,1],[265,110,1],[269,87,1],[269,97,1]],[[0,130,1],[1,130,-1],[2,131,1],[3,131,-1],[6,145,-1],[7,146,2],[7,167,1],[8,146,-2],[8,155,-1],[8,167,-1],[9,161,-1],[11,146,-1],[11,167,-1],[12,146,1],[12,155,1],[12,167,1],[13,161,1],[15,156,-1],[16,162,-1],[18,162,1],[21,145,1],[22,132,-1],[22,146,-2],[22,167,-1],[23,132,1],[23,146,2],[23,155,1],[23,167,1],[24,161,1],[26,132,1],[26,146,1],[26,167,1],[27,132,-1],[27,146,-1],[27,155,-1],[27,167,-1],[28,161,-1],[30,156,1],[31,162,1],[33,162,-1],[36,147,1],[37,147,-1],[40,157,-1],[41,163,-1],[43,163,1],[46,157,1],[47,163,1],[49,163,-1],[114,10,1],[114,14,1],[114,25,1],[114,29,1],[114,229,4],[119,17,1],[119,19,1],[119,32,1],[119,34,1],[119,265,4],[123,20,1],[123,35,1],[123,228,4],[123,264,4],[134,42,1],[134,44,1],[134,48,1],[134,50,1],[134,193,4],[138,45,1],[138,51,1],[138,192,4],[138,228,-4],[148,54,1],[148,55,1],[148,192,-4],[148,264,-4],[176,163,-1],[179,132,1],[179,157,1],[212,161,-1],[215,130,1],[215,155,1],[248,162,-1],[251,146,1],[251,156,1]]]};

const m=(g,l)=>g.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),H=[1,2,3].flatMap(a=>[1,2,3].filter(b=>a!==b).map(b=>[a,b,4,8])),
 old= k5ExactModels(auditSource.dockets.flatMap(g=>H.map(h=>h.map(l=>m(g,l)))),true),Q=[quotaData(3,1,false).U,quotaData(3,1,false).W,quotaData(3,2,false).W];
const R=donorGauge(auditSource,Q,old);
if(R.candidates!==960||R.nGL2!==48||R.result.some(q=>q.n!==1||q.fresh))throw Error('new donor chart replacement found');
console.log(JSON.stringify({candidates:R.candidates,bases:R.nGL2,judgments:R.result.map(q=>({role:q.a,original:q.orig,compatible:q.choices.map(T=>[T.g,T.d,T.used])}))}));