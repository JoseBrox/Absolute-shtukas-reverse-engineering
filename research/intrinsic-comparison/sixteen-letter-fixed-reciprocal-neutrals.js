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

function auditCP408Packet(G,arrays,transforms){
 const off=G.map((_,j)=>G.slice(0,j).reduce((z,W)=>z+W.WS.length,0)),WS=G.flatMap(W=>W.WS),n=WS.length,
 I=WS.map((_,j)=>WS.map((_,i)=>+(i===j))),labels=Array.from({length:15},(_,j)=>j+1);
 if(n!==56)throw Error('wrong n');
 const R=arrays.map((A,r)=>{
  const h=r+1,rows=WS.map(()=>[]);
  for(const [a,b,x]of A){
   if(!(WS[b]&h)||(WS[a]&h)||(WS[a]&WS[b])!==WS[a])throw Error('arrow violates actual word '+[h,a,b,WS[a],WS[b]]);
   rows[a].push([b,x]);
  }
  return rows;
 });
 function apply(v,h){return v.reduce((w,x,j)=>{
  if(x){if(WS[j]&h)w[j]+=x;for(const [k,t]of R[h-1][j])w[k]+=x*t;}return w;
 },Array(n).fill(0));}
 const equal=(a,b)=>a.every((x,j)=>x===b[j]),dot=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0);
 for(const a of I){
  const u=apply(a,1),v=apply(a,2);
  if(!equal(apply(u,1),u)||!equal(apply(v,2),v)||!equal(apply(u,2),apply(v,1)))throw Error('noncommuting or not idempotent');
  for(const h of [1,2]){
   const w=h===1?u:v;if(w.some((x,j)=>x&&!(WS[j]&h))||a.some((x,j)=>x&&(WS[j]&h))&&!equal(a,w))throw Error('nonliteral head image');
  }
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
 function unitRows(A,k){
  const B=A.map(a=>[...a]);let h=0;
  for(let j=0;j<k;j++){let i=h;while(i<B.length&&Math.abs(B[i][j])!==1)i++;
   if(i===B.length){if(B.slice(h).some(a=>a[j]))throw Error('nonunit native P');continue;}
   [B[h],B[i]]=[B[i],B[h]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
   for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const n=B[z][j];B[z]=B[z].map((x,k)=>x-n*B[h][k]);}h++;
  }return B.slice(0,h);
 }
 const P=G.flatMap((W,a)=>unitRows(W.Ac[3],W.WS.length).map(v=>WS.map((_,j)=>v[j-off[a]]??0)));
 const dets=[1,2].map(h=>{
  const C=WS.flatMap((w,j)=>w&h?[j]:[]);
  if(C.length!==P.length)throw Error('not square');
  const v=det0(P.map(x=>{const y=apply(x,h);return C.map(j=>y[j]);}));
  if(v!==1n&&v!==-1n)throw Error('nonunit full partner '+v);
  return String(v);
 });
 const applyLabel=(t,l)=>t.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),checks=[];
 for(const T of transforms){
  let count=0,ann=0,fail=0,first=null;
  for(const h of [1,2])for(const l of labels)if(!(l&h)){
   const m=applyLabel(T,l);
   for(const [s,W]of G.entries())for(const [v,x]of W.Ac[m].entries()){
    const oldHead=applyLabel(T,h);if(oldHead!==1&&oldHead!==2)throw Error('not a physical reciprocal-pair relabel');const out=apply(WS.map((_,j)=>x[j-off[s]]??0),oldHead);count++;
    for(const [t,U]of G.entries())for(const [w,y]of U.An[m].entries()){
     const d=dot(out.slice(off[t],off[t]+U.WS.length),y);ann++;if(d){fail++;if(!first)first={h,l,m,s,t,v,w,d};}
    }
   }
  }
  checks.push({T,count,ann,fail,first});
 }
 return {n,dets,partnerRank:P.length,checks};
}


const out=[4,8,12].map(m=>{
 const W=quotaData(m,1,false).U,dual={WS:W.WS.map(x=>3^x),Ac:W.An,An:W.Ac},
       p=auditCP408Packet([W],[[],[]],[[1,2,4,8]]),d=auditCP408Packet([dual],[[],[]],[[1,2,4,8]]);
 if(p.partnerRank!==28||d.partnerRank!==28||p.checks.some(x=>x.fail)||d.checks.some(x=>x.fail))
  throw Error('neutral quota actual unit failed');
 return {m,p,d};
});
console.log(JSON.stringify(out));