"use strict";
function verify(EDGE){
const rc=j=>(j%6+6)%6, pos=j=>[0,1,5].includes(rc(j)), nu=j=>pos(j)?0:3;
const coords=48, D=24, e=EDGE,f=[0,3,3];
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

const A=j=>ii(0,3,j),a=j=>ii(0,2,j);
const one=(i)=>{let v=Array(coords).fill(0);v[i]=1;return v;};
const sum=(u,v,k=1)=>u.map((e,j)=>e+k*v[j]),eq=(u,v)=>u.every((e,j)=>e===v[j]), zero=Array(coords).fill(0);
const insist=(ok,what)=>{if(!ok)throw Error(what);};
const nearFar=(u,s)=>!!(s&2), onOld=(u,s)=>s===3, onAdj=(u,s)=>u&&!!(s&2);
const Pn=build([0],nearFar),Cn=build([0,1,5],nearFar),CnD=build([0,1,5],onOld),CnE=build([0,1,5],onAdj);
const rawOld=Array.from({length:6},(_,j)=>[raw(0,3,j),raw(1,3,j)]).flat();
const rawAdj=Array.from({length:6},(_,j)=>[raw(1,2,j),raw(1,3,j)]).flat();
function apply(R,v){return v.slice(0,D).reduce((w,c,i)=>sum(w,R[i],c),zero);}
const rank=(X,a,b)=>{const out=eliminate(X,a,b);insist(out.others.every(q=>q.raw.slice(a,b).every(v=>v===0)),"unit elimination residual");return out;};
const badcoord=rank(Cn,0,D);
const badSupport=Array.from({length:D},(_,i)=>i).filter(i=>Cn.some(o=>o.v[i]));
const gC=rank(Cn,D,coords),gP=rank(Pn,D,coords);
const wanted=[[],[2],[2,3],[2,3,4],[3,4],[4]][e[2]],faxes=[0,1,5,...wanted].map(A);
if(e[1]===0){
 insist(badSupport.length===badcoord.pivs.length&&badSupport.length===6+wanted.length,"primitive C spans whole tested coordinate support");
 insist(badSupport.every(i=>faxes.includes(i)||[a(0),a(1),a(5)].includes(i)),"literal phase support");
}
insist(gP.others.length===0,"P injects through good projection");
const top=one(A(5)),cor=[
  sum(one(a(5)),one(A(5))),sum(one(a(5)),one(A(0)),2),sum(one(a(5)),one(A(1)),2),
  null,sum(one(a(5)),one(A(3))),sum(one(a(5)),one(A(4)))
][e[2]];
if(e[1]===0){
 const zs=[top,...(cor?[cor]:[])],aux=zs.map((v,j)=>({v,label:"z"+j}));
 const actual=gC.others.map(x=>({v:x.raw,label:"v"+JSON.stringify(x.w)}));
 const zz=rank(actual.concat(aux),0,D);
 insist(rank(actual,0,D).pivs.length===zs.length,"unit lattice of actually eliminated vertical columns");
 insist(zs.length===gC.others.length&&zz.pivs.length===zs.length,"exact native vertical lattice");
}
const kill=Array.from({length:D},(_,i)=>zero);
if(e[2]===2||e[2]===4){
 const k=sum(one(A(2)),one(A(4)));
 kill[A(e[2]===2?4:2)]=k;
 for(let v of kill)insist(eq(apply(kill,v),v),"integral idempotent");
 insist(Pn.concat(Cn,CnD,CnE).every(o=>eq(apply(kill,o.v),zero)),"all original full and restricted P/C exactly");
 insist(rawOld.every(v=>apply(kill,v).every((c,i)=>!c||(i>=A(0)&&i<=A(5)))),"whole exact common face");
 insist(rawAdj.every(v=>eq(apply(kill,v),zero)),"whole exact adjacent face");
 insist(eq(apply(kill,k),k),"literal same K");
 const v=one(A(2)),lift=sum(v,apply(kill,v),-1);
 insist(eq(lift,e[2]===2?one(A(2)):one(A(4)).map(x=>-x)),"shared lift exact value");
 return {e,J:wanted,P:gP.pivs.length,Cgood:gC.pivs.length,Cbad:badcoord.pivs.length,vertical:gC.others.map(o=>o.v),lift:show(lift)};
}
return {e,J:wanted,P:gP.pivs.length,Cgood:gC.pivs.length,Cbad:badcoord.pivs.length,vertical:gC.others.map(o=>o.v)};

}
const cases=Array.from({length:6},(_,r)=>[0,0,r]).concat([[0,1,2]]);
console.log(JSON.stringify(cases.map(verify),null,2));
