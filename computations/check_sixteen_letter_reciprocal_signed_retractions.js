// Exact Node.js unit Hom, two reciprocal determinant witnesses, and vanishing boundary.
function exactReciprocalComb(initial){
 const L=Array.from({length:15},(_,i)=>i+1),H=L.slice(0,7);
 const dot=(x,y)=>{let r=0;for(let z=x&y;z;z&=z-1)r^=1;return r;};
 const eye=Array.from({length:8},(_,j)=>Array.from({length:8},(_,i)=>+(i===j))), zero=()=>Array(8).fill(0);
 const comb=l=>l<8?H.filter(y=>dot(l,y)).map(y=>eye[y]):[Array.from({length:8},(_,i)=>i?-dot(l^8,i):1)];
 const an=l=>l<8?[0,...H.filter(y=>!dot(l,y))].map(y=>eye[y]):H.map(y=>eye[y].map((x,i)=>i===0?dot(l^8,y):x));
 function unitNull(A,d){
  const B=A.map(a=>[...a]),P=[];let h=0;
  for(let j=0;j<d;j++){let i=h;while(i<B.length&&Math.abs(B[i][j])!==1)i++;
   if(i===B.length){if(B.slice(h).some(a=>a[j]))throw Error('nonunit pivot');continue;}
   [B[i],B[h]]=[B[h],B[i]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
   for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const k=B[z][j];B[z]=B[z].map((x,t)=>x-k*B[h][t]);}
   P.push(j);h++;
  }
  const out=[];for(let j=0;j<d;j++)if(!P.includes(j)){const w=Array(d).fill(0);w[j]=1;P.forEach((v,i)=>w[v]=-B[i][j]);out.push(w);}
  return out;
 }
 const gp=[];
 for(const a of [1,2,3])for(const b of [1,2,3])if(a!==b){
  const V=[a,b,4,8],g=x=>V.reduce((s,j,k)=>s^((x&(1<<k))?j:0),0),u=x=>initial.reduce((s,j,k)=>s^((x&(1<<k))?j:0),0);
  gp.push(x=>u(g(x)));
 }
 const Ks=L.filter(x=>(x&3)!==3), C=gp.map(g=>Object.fromEntries(L.map(x=>[x,comb(g(x))]))),jHigh=C.map((D,i)=>D[3].length===4?i:-1).filter(i=>i>=0);
 function eBase(x,k){
  const E=[];
  if(x<8){const y0=k&7,s=(k&8)?-1:1;
    E.push(k&8?Array.from({length:8},(_,i)=>dot(i,x)):zero());
    for(const y of H)E.push(dot(y,x)?eye[y]:eye[y^y0].map(t=>-s*t));
  }else{const a=comb(x)[0],y0=k&7;
    E.push(!y0||k&8?a:zero());for(const y of H)E.push(y===y0?a.map(t=>t*((k&8)?1:-1)):zero());
  }return E;
 }
 const E=[1,2].map(x=>gp.map((g,j)=>{
 const k=L.find(k=>L.every(l=>dot(k,g(l))===+!!(l&x)));
 return eBase(g(x),k);
 }));
 const tr=(A,v)=>Array.from({length:8},(_,i)=>A.reduce((s,a,j)=>s+a[i]*v[j],0));
 const call=(i,j,v)=>{
  const x=gp[j](1<<i),z=tr(E[i][j],v);
  return x<8?H.filter(y=>dot(x,y)).map(y=>z[y]):[z[0]];
 };
 function det(A){
  const n=A.length,M=A.map(L=>L.map(BigInt));let d=1n,s=1n;
  for(let i=0;i<n-1;i++){let p=i;while(p<n&&M[p][i]===0n)p++;if(p===n)return 0n;
   if(p!==i){[M[p],M[i]]=[M[i],M[p]];s=-s;}
   const q=M[i][i];for(let j=i+1;j<n;j++){for(let k=i+1;k<n;k++){const a=q*M[j][k]-M[j][i]*M[i][k];if(a%d)throw Error('nonexact Bareiss');M[j][k]=a/d;}M[j][i]=0n;}d=q;
  }return s*M[n-1][n-1];
 }
 const Hom={};for(const j of jHigh)for(let k=0;k<6;k++)if(!jHigh.includes(k)){
   const eq=Ks.flatMap(x=>C[j][x].flatMap(a=>an(gp[k](x)).map(b=>b.flatMap(y=>a.map(t=>y*t)))));
   Hom[j+':'+k]=unitNull(eq,64);
 }
 const mat=(B,v)=>Array.from({length:8},(_,i)=>v.reduce((s,x,j)=>s+B[8*i+j]*x,0));
 const witnesses=[];
 for(let i=0;i<2;i++){
  const ts=C.map((D,j)=>D[1<<i].length===4&&!jHigh.includes(j)?j:-1).filter(j=>j>=0);
  if(ts.length!==2)throw Error('target geometry');
  let done=false;
  for(const order of [ts,[ts[1],ts[0]]]){
   const w=[];
   for(let q=0;q<2;q++){
    const [j,k]=[jHigh[q],order[q]],A=Hom[j+':'+k],im=C[k][3].map(v=>call(i,k,v)),ker=unitNull([C[j][3].map(v=>call(i,j,v)[0])],4);
    if(ker.length!==3||im.length!==1)throw Error('incidence dimensions');
    let best=null,cur=Array(A.length).fill(0),walk=d=>{
     if(best)return;
     if(d===A.length){const B=Array.from({length:64},(_,i)=>A.reduce((s,t,j)=>s+cur[j]*t[i],0));
      const K=ker.map(a=>Array.from({length:8},(_,j)=>a.reduce((s,x,o)=>s+x*C[jHigh[q]][3][o][j],0)));
      const t=det(im.concat(K.map(v=>call(i,k,mat(B,v)))));if(t===1n||t===-1n)best={j,k,coef:[...cur],B,det:Number(t)};return;
     }
     for(const z of [0,1,-1]){cur[d]=z;walk(d+1);}
    };walk(0);
    if(best)w.push(best);else break;
   }
   if(w.length===2){witnesses.push(...w);done=true;break;}
  }
  if(!done)return {initial,i,failure:true,hom:Object.fromEntries(Object.entries(Hom).map(([z,X])=>[z,X.length]))};
 }
 const n=48,Q=s=>Array.from({length:48},(_,i)=>+(i===s));
 function sApply(j,v){
  const out=Array(n).fill(0);for(let z=0;z<8;z++)out[8*j+z]=v[z];
  for(const w of witnesses)if(w.j===j){const a=mat(w.B,v);for(let z=0;z<8;z++)out[8*w.k+z]+=a[z];}return out;
 }
 const maps=[0,1].map(i=>C.flatMap((D,j)=>D[3].map(v=>{
    const a=sApply(j,v);return Array.from({length:6},(_,k)=>call(i,k,a.slice(8*k,8*k+8))).flat();
 })));
 const ds=maps.map(a=>det(a));if(ds.some(z=>z!==1n&&z!==-1n))throw Error('full reciprocal failed');
 return {initial,jHigh,determinants:ds.map(Number),witnesses:witnesses.map(({j,k,coef,det})=>({j,k,coef,det}))};
}
const first=exactReciprocalComb([8,9,2,4]),second=exactReciprocalComb([8,1,2,4]),boundary=exactReciprocalComb([8,9,10,4]);
function exact(a,b){return JSON.stringify(a)===JSON.stringify(b);}
if(!exact(first.determinants,[-1,1])||!exact(second.determinants,[1,1])||!boundary.failure||
 !Object.values(boundary.hom).every(x=>x===0)||Object.keys(boundary.hom).length!==8)
 throw Error('reciprocal witness checks');
console.log(JSON.stringify({physicalHeads:[1,2],physicalPartner:3,carriedUnion:[1,2,4,5,6,8,9,10,12,13,14],first,second,boundary}));
