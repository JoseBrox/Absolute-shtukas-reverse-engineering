// Node.js exact F3 obstruction for the isolated tail-zero Lambda^3 quota cone (all 3^4 affine forward choices).
function quotaRelaxPacked(m,i,rev=false){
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
 const ids=new Map(unknowns.map((_,j)=>[e(j),j])),N=unknowns.length;
 function add([u,v],[c,d]){return[(u&~(c|d))|(c&~(u|v))|(v&d),(v&~(c|d))|(d&~(u|v))|(u&c)];}
 const b2=new Map(),b3=new Map();
 function put2(u){while(u){const k=low(u);if(!b2.has(k)){b2.set(k,u);return;}u^=b2.get(k);}}
 function put3(u,v){while(u|v){const k=low(u|v),Q=b3.get(k);if(!Q){b3.set(k,u&k?[u,v]:[v,u]);return;}
  const a=u&k?[Q[1],Q[0]]:Q;[u,v]=add([u,v],a);
 }}
 let count=0;
 for(const a of [1,2])for(const l of L)if(!(l&a)){
  const AA=U.Ac[l].map(v=>v.map((x,j)=>[j,x]).filter(([j,x])=>x&&!(U.WS[j]&a))),BB=W.An[l].map(v=>v.map((x,j)=>[j,x]).filter(([j,x])=>x&&(W.WS[j]&a)));
  for(const A of AA)for(const B of BB){
   let u=0n,v=0n,f=0n;
   for(const [x,a] of A)for(const [y,b] of B){const k=lookup[x][y];if(k<0)continue;const c=a*b,r=mod(c);if(r===1)u|=e(k);if(r===2)v|=e(k);if(c%2)f|=e(k);}
   if(u|v||f)count++;put2(f);put3(u,v);
  }
 }
 const ranks=[b2.size,b3.size],Z=Array(N).fill(null),pci=[...b3.keys()].sort((a,b)=>a>b?-1:1),free=Array.from({length:N},(_,j)=>j).filter(j=>!b3.has(e(j)));
 free.forEach((v,j)=>Z[v]=[e(j),0n]);
 for(const k of pci){const i=ids.get(k),[u,v]=b3.get(k);let a=u^k,b=v,out=[0n,0n];
  for(;a;a^=low(a)){const [x,y]=Z[ids.get(low(a))];out=add(out,[y,x]);}
  for(;b;b^=low(b)){out=add(out,Z[ids.get(low(b))]);}
  Z[i]=out;
 }
 const KS=U.Ac[3],a=KS.map(v=>v.map((x,j)=>U.WS[j]&i?x:0)),
 K=nullS(Array.from({length:56},(_,j)=>a.map(x=>x[j])),KS.length).map(x=>ap(KS,x));
 const B=W.Ac[3].map(v=>v.map((x,j)=>W.WS[j]&i?x:0)),rank0=row(B,56).filter(Boolean).length;

 const family=free.map((_,k)=>Z.map(([a,b])=>a&e(k)?1:b&e(k)?2:0));
 return {m,i,rev,U,W,unknowns,family,K,B,rank0};

}
function quotaCross(m,forward){
 const j=forward,i=3^j,p=3, mod=x=>(x%3+3)%3;
 const A=quotaRelaxPacked(m,i,true),B=quotaRelaxPacked(m,j,false),U=A.U,W=B.W;
 if(A.family.length!==1)throw Error('reverse dim');
 const appl=(fam,vars,v)=>{const a=Array(56).fill(0);vars.forEach(([s,t],k)=>a[t]+=fam[k]*v[s]);return a.map(mod);};
 const dZ=(a,b)=>mod(a.reduce((s,x,k)=>s+x*b[k],0));
 function row(A,d){const B=[];for(const z of A){const w=z.map(mod);for(let i=0;i<d;i++)if(w[i]){
   if(B[i]){const k=w[i];for(let j=i;j<d;j++)w[j]=mod(w[j]-k*B[i][j]);}
   else{const k=w[i];B[i]=w.map(x=>mod(x*k));break;}
 }}return B;}
 function nullS(A,d){const B=row(A,d),P=[];for(let j=0;j<d;j++)if(B[j])P.push(j);
  const out=[];for(let j=0;j<d;j++)if(!B[j]){const w=Array(d).fill(0);w[j]=1;
   for(let a=P.length-1;a>=0;a--){const i=P[a];w[i]=mod(-B[i].reduce((s,x,k)=>s+x*w[k],0));}
   out.push(w);
  }return out;}
 const D=[];for(let u=0;u<56;u++)for(let v=0;v<56;v++)if(U.WS[u]===0&&W.WS[v]===3)D.push([u,v]);
 const rows=[];
 for(const a of [i,j])for(let l=1;l<16;l++)if(!(l&a)){
  const rs=U.Ac[l].map(v=>appl(A.family[0],A.unknowns,v));
  const comps=rs.map(w=>B.family.map(f=>appl(f,B.unknowns,w)));
  for(let k=0;k<U.Ac[l].length;k++)for(const w of W.An[l]){
   const v=U.Ac[l][k],d=D.map(([s,t])=>mod(v[s]*w[t])),e=B.family.map((_,x)=>a===i?mod(-dZ(w,comps[k][x])):0);
   rows.push(e.concat(d));
  }
 }
 const F=nullS(rows,B.family.length+D.length),n=B.family.length;
 const Hor=F.map(v=>v.slice(0,n)),pd=Hor.filter(x=>x.some(Boolean));
 let best=0;
 const Fp=row(pd,n).filter(Boolean);for(let z=0;z<3**Fp.length;z++){const w=Array.from({length:n},(_,i)=>mod(Fp.reduce((s,v,j)=>s+Math.floor(z/3**j)%3*v[i],0)));
  const f=B.unknowns.map((_,j)=>mod(B.family.reduce((s,v,i)=>s+w[i]*v[j],0)));
  const out=B.K.map(v=>appl(f,B.unknowns,v).map((x,z)=>W.WS[z]&j?x:0));
  best=Math.max(best,row(B.B.concat(out),56).filter(Boolean).length-B.rank0);
 }
return {m,i,j,vars:n+D.length,D:D.length,rank:row(rows,n+D.length).filter(Boolean).length,forwardDim:n,allowed:F.length,forwardProjectionRank:row(pd,n).filter(Boolean).length,best};
}
for(const j of [1,2]){const r=quotaCross(3,j);if(r.allowed!==4||r.best!==1)throw Error('wrong quota boundary');console.log(JSON.stringify(r));}
