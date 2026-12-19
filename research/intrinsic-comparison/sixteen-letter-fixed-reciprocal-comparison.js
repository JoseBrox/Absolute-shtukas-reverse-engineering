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


function auditCP408Packet(G,arrays,transforms){
 const off=G.map((_,j)=>G.slice(0,j).reduce((z,W)=>z+W.WS.length,0)),WS=G.flatMap(W=>W.WS),n=WS.length,
 I=WS.map((_,j)=>WS.map((_,i)=>+(i===j))),labels=Array.from({length:15},(_,j)=>j+1);
 if(n!==234)throw Error('wrong n');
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

function alternativePacketInventory(){
 const old=[[5,1,2,12],[1,5,2,14],[5,1,2,14],[1,5,12,2],[5,1,12,2]],near=[4,11,5,8],
   bads=[[4,11,3,9],[4,11,3,5]],P=[0,1,2,4,8],F=[13,14,15];
 const per=A=>A.length?A.flatMap((x,i)=>per(A.filter(y=>y!==x)).map(l=>[x,...l])):[[]];
 const m=(g,l)=>g.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),co=(g,a)=>a.map(v=>m(g,v));
 const St=per(P).map(p=>p.slice(1).map(a=>a^p[0])).filter(h=>F.every(l=>F.includes(m(h,l)))),H=per([1,2,3]).map(a=>[a[0],a[1],4,8]),
    T=per([4,8,12]).map(a=>[1,2,a[0],a[1]]),Sh=[[1,2,4,8],[2,1,4,8]];
 const key=g=>St.map(s=>co(s,g).join(",")).sort()[0],
   bad=new Set(bads.flatMap(g=>T.flatMap(t=>H.map(h=>key(co(g,co(h,t)))))));

 const nearHeadClasses=T.map(t=>new Set(H.map(h=>key(co(near,co(h,t))))));
 if(nearHeadClasses.some(A=>A.size!==6)||new Set(nearHeadClasses.flatMap(A=>[...A])).size!==36)
  throw Error('near head dockets do not partition without repetitions');
 const A=new Map(),B=new Map(),pieces=[];
 for(const a of Sh)for(const t of T){
  const u=co(a,t),
    C=old.map(g=>key(co(g,u))),D=H.map(h=>key(co(near,co(h,u))));
  if(new Set(C).size!==5||new Set(D).size!==6||C.some(x=>D.includes(x)||bad.has(x))||D.some(x=>bad.has(x)))throw Error('reuse or exceptional consumed');
  if(!nearHeadClasses.some(R=>R.size===D.length&&D.every(x=>R.has(x))))throw Error('a near draw would disrupt an existing signed head docket');
  for(const x of C)A.set(x,(A.get(x)??0)+1);for(const x of D)B.set(x,(B.get(x)??0)+1);
  pieces.push([u,C,D]);
 }
 if(A.size!==12||B.size!==36||[...A.values()].some(n=>n!==5)||[...B.values()].some(n=>n!==2)||[...A.keys()].some(x=>B.has(x)))
  throw Error('wrong balanced averaging');
 const uG=2756,uQ=6575,den=12;
 if(5*uQ>den*uG||2*uQ>den*uG)throw Error('budget exceeded');
 return {left:St.length,heads:H.length,tails:T.length,placements:pieces.length,oldSlots:A.size,oldUsesPerSlot:[...new Set(A.values())][0],
   nearSlots:B.size,nearUsesPerSlot:[...new Set(B.values())][0],weightOld:[5*uQ,12],weightNear:[2*uQ,12],capacity:uG,
   oldMargin:[12*uG-5*uQ,12],nearMargin:[12*uG-2*uQ,12],noExceptional:true};
}

const cert={"old":[[1,4,2,12],[1,4,2,14],[1,4,12,2]],"near":[4,11,5,8],"kept":[4,7,10,13,16],"corrections":[[[0,71,-1],[1,71,-1],[2,72,-1],[3,72,-1],[6,86,1],[7,74,-2],[7,96,-2],[7,108,-1],[8,74,-2],[8,96,-1],[8,108,-1],[10,109,-1],[11,74,-2],[11,87,-1],[11,96,-2],[11,108,-1],[12,74,-2],[12,87,-1],[12,96,-1],[12,108,-1],[14,109,-1],[15,97,1],[17,110,-1],[19,110,-1],[21,86,1],[22,74,-1],[22,96,-2],[22,108,-1],[23,74,-1],[23,96,-1],[23,108,-1],[25,109,-1],[26,74,-1],[26,87,-1],[26,96,-2],[26,108,-1],[27,74,-1],[27,87,-1],[27,96,-1],[27,108,-1],[29,109,-1],[30,97,1],[32,110,-1],[34,110,-1],[36,89,-1],[37,89,-1],[40,99,1],[42,111,-1],[44,111,-1],[46,99,1],[48,111,-1],[50,111,-1],[57,9,-1],[57,13,1],[57,24,1],[57,28,-1],[57,176,4],[62,16,-1],[62,18,1],[62,31,1],[62,33,-1],[62,188,4],[70,20,-1],[70,35,1],[70,174,-4],[70,186,-4],[77,41,-1],[77,43,1],[77,47,1],[77,49,-1],[85,45,-1],[85,51,1],[85,174,4],[95,54,-1],[95,55,1],[95,186,4],[169,111,1],[173,74,1],[173,99,1],[181,109,1],[185,71,1],[185,96,1],[193,110,1],[197,87,1],[197,97,1],[206,217,-1],[208,216,1],[208,219,-1],[209,218,1],[209,221,1],[222,210,1],[223,211,1],[224,210,-2],[224,212,1],[224,216,1],[224,217,-1],[224,219,-1],[225,213,1],[226,214,1],[227,213,2],[227,215,1],[227,216,-1],[227,218,-1],[227,219,1],[227,221,-1],[228,198,1],[228,210,1],[229,198,-1],[229,210,-1],[230,199,-1],[230,210,-1],[230,213,1],[231,198,1],[231,210,1],[232,201,-1],[232,213,-1],[233,199,1],[233,201,1],[233,210,1],[77,217,2],[228,163,-1],[229,163,1],[231,163,-1],[195,210,1],[224,190,-2]],[[0,130,1],[1,130,-1],[2,131,1],[3,131,-1],[6,145,-1],[7,146,2],[7,167,1],[8,146,-2],[8,155,-1],[8,167,-1],[9,161,-1],[11,146,-1],[11,167,-1],[12,146,1],[12,155,1],[12,167,1],[13,161,1],[15,156,-1],[16,162,-1],[18,162,1],[21,145,1],[22,132,-1],[22,146,-2],[22,167,-1],[23,132,1],[23,146,2],[23,155,1],[23,167,1],[24,161,1],[26,132,1],[26,146,1],[26,167,1],[27,132,-1],[27,146,-1],[27,155,-1],[27,167,-1],[28,161,-1],[30,156,1],[31,162,1],[33,162,-1],[36,147,1],[37,147,-1],[40,157,-1],[41,163,-1],[43,163,1],[46,157,1],[47,163,1],[49,163,-1],[114,10,1],[114,14,1],[114,25,1],[114,29,1],[114,181,4],[119,17,1],[119,19,1],[119,32,1],[119,34,1],[119,193,4],[123,20,1],[123,35,1],[123,180,4],[123,192,4],[134,42,1],[134,44,1],[134,48,1],[134,50,1],[134,169,4],[138,45,1],[138,51,1],[138,168,4],[138,180,-4],[148,54,1],[148,55,1],[148,168,-4],[148,192,-4],[176,161,-1],[179,130,1],[179,155,1],[188,162,-1],[191,146,1],[191,156,1],[204,198,1],[205,199,1],[206,198,2],[206,200,1],[206,228,-1],[206,229,1],[206,231,1],[207,201,1],[208,202,1],[209,201,-2],[209,203,1],[209,228,1],[209,230,1],[209,231,-1],[209,233,1],[216,198,1],[216,210,1],[217,198,-1],[217,210,-1],[218,198,1],[218,201,-1],[218,211,-1],[219,198,1],[219,210,1],[220,201,1],[220,213,-1],[221,198,-1],[221,211,1],[221,213,1],[224,229,1],[226,228,1],[226,231,-1],[227,230,1],[227,233,1],[77,229,2],[216,163,1],[217,163,-1],[219,163,1],[206,195,2],[190,198,1]]]};

const per=A=>A.length?A.flatMap((x,i)=>per(A.filter(y=>y!==x)).map(l=>[x,...l])):[[]];
const evalM=(g,l)=>g.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),co=(g,a)=>a.map(v=>evalM(g,v)),
 H=per([1,2,3]).map(a=>[a[0],a[1],4,8]),T=per([4,8,12]).map(a=>[1,2,a[0],a[1]]);
const leftOld=cert.old.flatMap(g=>H.map(h=>co(g,h))),
 charts=cert.kept.map(j=>leftOld[j]).concat(H.map(h=>co(cert.near,h))),
 G=[quotaData(3,1,false).U,quotaData(3,1,false).W,quotaData(3,2,false).W].concat(k5ExactModels(charts,true)),
 placements=[[1,2,4,8],[2,1,4,8]].flatMap(h=>T.map(t=>co(h,t)));
const P=auditCP408Packet(G,cert.corrections,placements),
      D=auditCP408Packet(G.map(W=>({WS:W.WS.map(x=>3^x),Ac:W.An,An:W.Ac})),cert.corrections.map(V=>V.map(([a,b,x])=>[b,a,-x])),placements);
if(P.partnerRank!==103||D.partnerRank!==131||P.checks.some(x=>x.fail)||D.checks.some(x=>x.fail))
 throw Error('whole packet not signed on all 12 allowed placements');
console.log(JSON.stringify({primal:P,dual:D,charts,capacity:alternativePacketInventory()}));
