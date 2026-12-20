
const rc=j=>(j%6+6)%6, pos=j=>[0,1,5].includes(rc(j)), nu=j=>pos(j)?0:3;
const coords=48, D=24, e=[0,0,2],f=[0,3,3];
const newv=()=>Array(coords).fill(0);
const names=Array.from({length:coords},(_,i)=>(i<D?"A":"B")+(Math.floor((i%D)/6)).toString(2).padStart(2,'0')+"_"+i%6);
const ii=(side,s,j)=>D*side+6*s+rc(j);
const subsets=s=>Array.from({length:4},(_,t)=>t).filter(t=>(t&s)===s);
const off=(t,k)=>(t&1?e[k]:0)+(t&2?f[k]:0);
const raw=(side,s,j)=>{const a=newv();a[ii(side,s,j)]=1;if(side){const k=pos(j)?0:1;for(const t of subsets(s))a[ii(0,t,j-nu(j)+off(t^s,k))]--;}return a;};
const col=(u,s,j)=>{const a=newv();for(const t of subsets(s)){const v=raw(u,t,j+off(t^s,2));for(let i=0;i<coords;++i)a[i]+=v[i];}if(!u){const b=raw(1,s,j+2);for(let i=0;i<coords;++i)a[i]+=b[i];}return a;};
const build=(ls,allowed=(u,s)=>true)=>[0,1,2,3].flatMap(s=>ls.flatMap(j=>[1,0].filter(u=>allowed(u,s)).map(u=>({label:(u?"U":"V")+s+"_"+j,v:col(u,s,j)}))));
const P=build([0]), C=build([0,1,5]);
const union=(u,s)=>u||s!==0;
const Ed=(u,s)=>u, Ee=(u,s)=>!!(s&1), Ef=(u,s)=>!!(s&2);
const mkRows=C=>C.map(({label,v})=>({v,aux:{[label]:1}}));
function eliminate(C, a, b){
 const R=mkRows(C),pivs=[];let k=0;
 for(let j=a;j<b;++j) {
  const x=R.findIndex((r,i)=>i>=k&&Math.abs(r.v[j])===1);if(x<0)continue;
  [R[k],R[x]]=[R[x],R[k]];
  const p=R[k].v[j],r=R[k];
  for(let i=0;i<R.length;++i){if(i===k||!R[i].v[j])continue;const s=R[i].v[j]/p;
    R[i].v=R[i].v.map((v,k)=>v-s*r.v[k]);
    Object.entries(r.aux).forEach(([l,c])=>R[i].aux[l]=(R[i].aux[l]??0)-s*c);
  }
  pivs.push(j);k++;
 }
 return {pivs:pivs.map(i=>names[i]),columns:pivs,others:R.slice(k).map(({v,aux})=>({v:show(v),raw:v,w:Object.fromEntries(Object.entries(aux).filter(([l,c])=>c))}))};
}
const show=(v,a=0,b=coords)=>Object.fromEntries(v.flatMap((c,i)=>i>=a&&i<b&&c?[[names[i],c]]:[]));
const views=[['full',(u,s)=>true],['Union',union],['Ed',Ed],['Ee',Ee],['Ef',Ef],['Ede',(u,s)=>u&&!!(s&1)],['Edf',(u,s)=>u&&!!(s&2)],['Eef',(u,s)=>s===3]];

const ins=(q,k)=>{if(!q)throw Error(k);};
const e1=ii(0,2,1),e2=ii(0,2,2),e3=ii(0,2,3),e4=ii(0,2,4),g=ii(1,3,5),pivot=ii(1,3,0);
const banned=[2,3,4,8,9,10], full=L=>L.filter(o=>!banned.some(i=>o.v[i]));
const H_P=full(P),H_C=full(C);
ins(H_P.length===7&&H_C.length===22&&H_P.concat(H_C).every(o=>!o.v[e3]&&!o.v[e4]),"actual H42 cut counts and L support");
const u0=H_P.find(o=>o.label==="U3_0").v;
ins(u0[pivot]===1&&u0.every((z,i)=>!z||i===pivot||i===ii(0,3,0)),"actual old P pivot");
const root=i=>i<D?0:i%6===0?2:[1,5].includes(i%6)?1:i%6===3?3:0;
const proj=(i,q)=>i===e3?[e2,-q[0]]:i===e4?[e2,-q[1]]:[i,1];
const poly=(active,j,a,b)=>{
 const out={};for(let i=0;i<coords;++i)if(active[i]){
  let word=[a,b];word.splice(j,0,i); 
  let pow=[0,0],k=active[i];
  word=word.map(x=>{if(x===e3){pow[0]++;k=-k;return e2;}
    if(x===e4){pow[1]++;k=-k;return e2;}return x;});
  let key=root(i)+":"+word.join(":")+":"+pow.join(":");
  out[key]=(out[key]??0)+k;
 }
 return out;
};
const exact=(active,j,a,b,q)=>{
 const out={};for(let i=0;i<coords;++i)if(active[i]){
  let word=[a,b];word.splice(j,0,i);let k=active[i];
  word=word.map(x=>{const [w,c]=proj(x,q);k*=c;return w;});
  const key=root(i)+":"+word.join(":");out[key]=(out[key]??0)+k;
 }return out;
};
const evalp=(r,q)=>{
 const out={};for(let [key,c] of Object.entries(r)){
  const a=key.split(":"),t=Number(a.pop()),s=Number(a.pop()),w=a.join(":");
  out[w]=(out[w]??0)+c*q[0]**s*q[1]**t;
 }return out;
};
const eqD=(a,b)=>Object.keys({...a,...b}).every(k=>(a[k]??0)===(b[k]??0));
let expansion=0;
for(let j of [0,1,2])for(let o of (j===1?H_C:H_P))for(let a of [e1,e2,e3,e4,g])for(let b of [e1,e2,e3,e4,g]){
 const w=poly(o.v,j,a,b);
 ins(Object.keys(w).every(k=>{const l=k.split(":");return Number(l.at(-1))+Number(l.at(-2))<=2;}),"no cubic on actual original P/C spectator row");
 for(let q of [[0,0],[1,0],[0,1],[1,1],[2,0],[2,-3]]){ins(eqD(exact(o.v,j,a,b,q),evalp(w,q)),"literal polynomial evaluation");expansion++;}
}
const det=M=>M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
 -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
 +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]);
const rec=[[0,0],[1,0],[0,1],[1,1]], tri=[[0,0],[1,0],[2,0]];
const row=q=>[1,-q[0],-q[1]];
const ev=(q,x)=>row(q).reduce((a,c,j)=>a+c*x[j],0);
const S=[0,1,2,3];
const inv=(x,n)=>{x=((x%n)+n)%n;for(let i=1;i<n;i++)if(i*x%n===1)return i;throw Error("nonunit");};
const mm=(x,n)=>(x%n+n)%n;
let depthChecks=0, tripleAffineEquiv=0;
for(let p of [2,3,5,7])for(let h=1;h<=4;h++){
 const k=p**h,m=p*k, y=[0,0,0,k];
 for(let omit of S){
  const J=S.filter(i=>i!==omit), M=J.map(i=>row(rec[i]));
  const d=det(M);
  ins(Math.abs(d)===1,"unit triple of actual graph kernels");
  const x=[0,1,2].map(j=>det(M.map((v,t)=>v.map((a,b)=>b===j?y[J[t]]:a)))/d);
  ins(x.every(a=>a%k===0)&&J.every(i=>ev(rec[i],x)===y[i]),"fixed prior source, exact triple lift");
  depthChecks++;
 }
 ins(mm(y[0]-y[1]-y[2]+y[3],m)===k,"actual next-depth broken rectangle");
 if(p!==2){const z=[0,0,k];
 for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){
  const x3=mm((z[a]-z[b])*inv(tri[b][0]-tri[a][0],m),m);
  const x2=mm(z[a]+tri[a][0]*x3,m);
  ins(x2%k===0&&x3%k===0&&mm(ev(tri[a],[x2,x3,0]),m)===z[a]&&mm(ev(tri[b],[x2,x3,0]),m)===z[b],"fixed prior source exact odd pair lift");
  depthChecks++;
 }
 ins(mm(z[0]-2*z[1]+z[2],m)===k,"actual next-depth broken triangle");
 }
}
// Ordered triple affine conjugacy by integer M with unit determinant, reverse checked.
const perms=S.flatMap(i=>S.filter(j=>j!==i).flatMap(j=>S.filter(k=>k!==i&&k!==j).map(k=>[i,j,k])));
const csolve=(M,D)=>[0,1,2].map(j=>det(M.map((v,i)=>v.map((x,k)=>k===j?D[i]:x)))/det(M));
for(let a of perms)for(let b of perms){
 const M=a.map(j=>[1,...rec[j]]);
 const L=[0,1].map(c=>csolve(M,b.map(j=>rec[j][c])));
 ins(L[0][1]*L[1][2]-L[0][2]*L[1][1]===1||L[0][1]*L[1][2]-L[0][2]*L[1][1]===-1,"unit affine change");
 for(let j=0;j<3;j++)ins(L.every((c,k)=>c[0]+c[1]*rec[a[j]][0]+c[2]*rec[a[j]][1]===rec[b[j]][k]),"whole paired/triple maps equivalent by common spectator shear");
 tripleAffineEquiv++;
}
console.log({actualH42P:H_P.length,actualH42C:H_C.length,expansion,depthChecks,tripleAffineEquiv});
