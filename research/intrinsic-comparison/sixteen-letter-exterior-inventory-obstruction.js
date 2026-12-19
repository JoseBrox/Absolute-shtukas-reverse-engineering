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

function independentSixSlotCrossSign(G,XS){
 const r=(A,p)=>{const mod=x=>(x%p+p)%p,U=new Map();for(const v of A){
  let x=new Map(v.map(([k,a])=>[k,mod(a)]).filter(([k,a])=>a)),a;
  while(x.size){a=Math.min(...x.keys());const w=U.get(a);if(!w){let q=1;while(mod(x.get(a)*q)!==1)q++;for(const[k,v]of x)x.set(k,mod(v*q));U.set(a,x);break;}
   const q=x.get(a);for(const[k,v]of w){const t=mod((x.get(k)??0)-q*v);if(t)x.set(k,t);else x.delete(k);}
  }
 }return U.size;};
 const mod=(A,L,p)=>{
  const mod=x=>(x%p+p)%p,U=new Map();for(const v of A){
   let x=new Map(L.flatMap(j=>mod(v[j])?[[j,mod(v[j])]]:[]));
   while(x.size){const a=Math.min(...x.keys()),w=U.get(a);if(!w){let q=1;while(mod(x.get(a)*q)!==1)q++;for(const[k,v]of x)x.set(k,mod(v*q));U.set(a,x);break;}
    const q=x.get(a);for(const[k,v]of w){const t=mod((x.get(k)??0)-q*v);if(t)x.set(k,t);else x.delete(k);}
   }
  }return [...U.values()].map(v=>[...v]);};
 const L=Array.from({length:56},(_,i)=>i),K=Array.from({length:15},(_,j)=>j+1),O=[];
 for(const h of [1,2])for(const [a,G0]of XS.entries())for(const [b,H]of G.entries()){
  const U=G0,src=L.filter(s=>!(U.WS[s]&h)),tgt=L.filter(s=>H.WS[s]&h),
        V=[],W=Array.from({length:56},()=>Array(56).fill(-1));
  for(const s of src)for(const t of tgt)if((U.WS[s]&H.WS[t])===U.WS[s]){W[s][t]=V.length;V.push([s,t]);}
  const out=[];
  for(const p of [2,3,5,7]){
   const A=[];
   for(const l of K)if(!(l&h)){
    const S=mod(U.Ac[l],src,p),T=mod(H.An[l],tgt,p);
    for(const v of S)for(const w of T){
     const x=v.flatMap(([s,i])=>w.flatMap(([t,j])=>W[s][t]>=0?[[W[s][t],i*j]]:[]));if(x.length)A.push(x);
    }
   }
   const rank=r(A,p);out.push([p,rank]);if(rank===V.length)break;
  }
  O.push({h,a,b,vars:V.length,rank:out});
 }
 const dims=G.map(w=>[1,2,3].map(l=>r(w.Ac[l].map(v=>v.flatMap((x,j)=>x?[[j,x]]:[])),3)));
 return {O,dims};
}

const targets=[quotaData(3,1,false).U,quotaData(3,1,false).W,quotaData(3,2,false).W],
 dual=W=>({WS:W.WS.map(x=>3^x),Ac:W.An,An:W.Ac});
const specs=[[4,false],[5,false],[6,false],[7,false],...[1,2,3,4,5,6,7].map(m=>[m,true])],sources=specs.map(([m,d])=>d?dual(quotaData(m,1,false).U):quotaData(m,1,false).U);
const O=independentSixSlotCrossSign(targets,sources);
if(O.O.length!==66||O.O.some(v=>!v.rank.some(([p,r])=>r===v.vars)))throw Error('nonzero incoming space');
console.log(JSON.stringify({specs,...O}));
