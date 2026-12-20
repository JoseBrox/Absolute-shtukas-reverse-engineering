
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

const root=(i)=>i<D?0:i%6===0?2:[1,5].includes(i%6)?1:i%6===3?3:0;

const banned=[2,3,4,8,9,10];
const kill=[15,16];
const e2=14;
function makeL(){
 const kept=Array.from({length:48},(_,i)=>i).filter(i=>!banned.includes(i)&&!kill.includes(i)), ix=new Map(kept.map((i,j)=>[i,j]));
 const read=flag=>build(flag).filter(o=>banned.every(i=>o.v[i]===0)).map(({v})=>v.flatMap((c,i)=>c&&ix.has(i)?[[ix.get(i),root(i),c]]:[]));
 return {n:kept.length, P:read([0]), C:read([0,1,5]),u:ix.get(e2)};
}
function generate({n,P,C,u},l,m,only=-1,oneE=false){
 const cols=[],N=n**3;
 for(let j=0;j<l;++j){
  const other=[0,1,2].filter(i=>i!==j); 
  for(let subset of (m===0?[[]]:m===1?[[other[0]],[other[1]]]:[other])){
   if(only>=0&&!subset.includes(only))continue;
   const steps=other.map(x=>subset.includes(x)?[u]:Array.from({length:n},(_,i)=>i));
   for(let a of steps[0])for(let b of steps[1])for(let o of (j===1?C:P)){
    const z=new Map(),c0=j===0?n*a+b:j===1?a*n*n+b:a*n*n+b*n,s=j===0?n*n:j===1?n:1;
    for(let [i,r,c] of o){if(oneE&&Number(i===u)+Number(a===u)+Number(b===u)!==1)continue;const row = r*N+c0+s*i;z.set(row,c);}cols.push(z);
   }
  }
 }
 return [cols,N*4];
}
function smithUnit([cols,nr]){
 const R=Array.from({length:nr},()=>null),bucket=[];const m=cols.length,score=new Int32Array(m);
 let max=0,lo=Infinity;const dirty=new Set();
 const update=(j)=>{
  const o=score[j];if(o)bucket[o].delete(j);
  score[j]=0;if(!cols[j].size||![...cols[j].values()].some(x=>Math.abs(x)===1))return;
  const n=cols[j].size;score[j]=n;(bucket[n]??=new Set()).add(j);lo=Math.min(lo,n);
 };
 const set=(i,j,x)=>{
  if(!Number.isSafeInteger(x))throw Error("overflow");
  max=Math.max(max,Math.abs(x));
  if(!x){cols[j].delete(i);R[i].delete(j);return}
  if(!R[i])R[i]=new Set();
  cols[j].set(i,x);R[i].add(j);
 };
 for(let j=0;j<m;j++){for(let [i,x] of cols[j])set(i,j,x);update(j);}
 let rank=0;
 while(lo<bucket.length){
   if(!bucket[lo]?.size){lo++;continue;}
   const j=bucket[lo].values().next().value;
   bucket[lo].delete(j);score[j]=0;
   let selected=-1, d=Infinity;
   for(let [i,p] of cols[j])if(Math.abs(p)===1&&R[i].size<d){selected=i;d=R[i].size;if(d===1)break;}
   if(selected<0)throw Error("missing prechecked unit");
   const p=cols[j].get(selected);
   for(let k of Array.from(R[selected]))if(k!==j){
    const b=cols[k].get(selected)*p;
    for(let [r,c] of cols[j])set(r,k,(cols[k].get(r)||0)-b*c);
    dirty.add(k);
   }
   for(let r of cols[j].keys())R[r].delete(j);
   cols[j].clear();rank++;
   for(let k of dirty)update(k);dirty.clear();
 }
 return {rank,nontrivial:cols.reduce((s,x)=>s+x.size,0),max};
}



const L=makeL(),checks=[], full=[[45560,55531],[2270,2793],[29,36]];
for(let j of [0,1,2]){
 const U=smithUnit(generate(L,2,j)),V=smithUnit(generate(L,3,j));
 if(U.nontrivial||V.nontrivial||U.rank!==full[j][0]||V.rank!==full[j][1])throw Error("actual B"+j+" pivot certificate");
 checks.push({B:j,U:U.rank,V:V.rank});
}
const local=[[858,1110],[273,537],[1110,1110]];
for(let j of [0,1,2]){
 const U=smithUnit(generate(L,2,1,j,true)),V=smithUnit(generate(L,3,1,j,true));
 if(U.nontrivial||V.nontrivial||U.rank!==local[j][0]||V.rank!==local[j][1])throw Error("one E2 projected slot "+j);
 checks.push({slot:j+1,U:U.rank,V:V.rank});
}
const [u1,nr]=generate(L,2,1),[v2]=generate(L,3,2);
const uv=smithUnit([u1.concat(v2),nr]);
if(uv.nontrivial||uv.rank!==2277)throw Error("primitive original U1 plus V2 rank");
console.log(JSON.stringify({checks,U1plusV2:uv.rank},null,2));
