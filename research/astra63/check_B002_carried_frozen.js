// Read-only replay for G-003 on the exact G-001 descriptor convention.
function perms(x) { return x.length ? x.flatMap((a,i)=>perms(x.filter((_,j)=>i!=j)).map(p=>[a,...p])) : [[]]; }
function assert(b,msg){if(!b)throw Error(msg);}
const D=perms([0,1,2,3]), mates=[[1,0,3,2],[2,3,0,1],[3,2,1,0]];
const ds=s=>D.filter(d=>d[0]==s);
const R=D.flatMap(d=>[[d,0,'s'],...mates.flatMap((_,i)=>[[d,i+1,'l'],[d,i+1,'h']])]);
const key=([d,i,k])=>d.join('')+':'+i+k, keys=new Set(R.map(key));
assert(keys.size==168,'168');
const word=([d,i,k])=>(1<<d[0]) | (i?(1<<mates[i-1][d[0]]):0);
const wordAct=(w,p)=>p.reduce((t,y,i)=>t+(((w>>i)&1)<<y),0);
const arm=(s,n)=>1+mates.findIndex(m=>m[s]==n);
const act=([d,i,k],p)=>{
  const e=d.map(a=>p[a]);
  return [e,i?arm(e[0],p[mates[i-1][d[0]]]):0,k];
};
const tag=([d,i,k])=>i>0&&k=='l'&&mates[i-1][d[0]]==d[1];
const reductions=[0,2,3,4,8,9,25];
const red=(a,q)=>q?(a%q+q)%q:a;
const equal=(a,b)=>JSON.stringify(a)==JSON.stringify(b);
function embed(s,u,h={}){
 return Object.fromEntries(R.map(r=>[key(r),r[0][0]!=s?0:r[2]=='h'?(h[key(r)]||0):(u[r[0].join('')]||0)]));
}
function read(s,x,mask,q){
 let out={};
 for(const r of R){
  const [d,i,k]=r;if(d[0]!=s || !mask(word(r)))continue;
  const a=x[key(r)];
  if(k=='h')out['high:'+key(r)]=red(a,q);
  else {
   const A='aggregate:'+i;out[A]=red((out[A]||0)+a,q);
   if(tag(r))out['tag:'+d.join('')]=red(a,q);
  }
 }
 return out;
}
let checkedRows=0,cocycle=0,cases=0;
for(const p of D) {
 assert(new Set(R.map(r=>key(act(r,p)))).size==168,'bijective');
 for(const r of R){
  const t=act(r,p);
  assert(keys.has(key(t))&&word(t)==wordAct(word(r),p)&&tag(r)==tag(t),'native rows');
  for(const z of D) {
   assert(key(act(t,z))==key(act(r,p.map(i=>z[i]))),'coherent group law');
   ++cocycle;
  }
  ++checkedRows;
 }
}
for(let s of [0,1,2,3])for(let f of [0,1,2,3])if(f!=s)for(let c of [0,1,2,3])if(c!=s&&c!=f){
 const a=[0,1,2,3];a[c]=f;a[f]=c;
 const mf=w=>Boolean((w>>s)&1)&&!((w>>f)&1);
 const mc=w=>Boolean((w>>s)&1)&&!((w>>c)&1);
 assert(R.filter(r=>r[0][0]==s).every(r=>mf(word(r))==mc(word(act(r,a)))),'literal chain');
 for(const q of reductions)for(const sg of [-1,1]){
  const pair=ds(s).filter(d=>d[1]==f), u={[pair[0].join('')]:sg,[pair[1].join('')]:-sg};
  const x=embed(s,u),z=embed(s,{});
  assert(equal(read(s,x,mf,q),read(s,z,mf,q)),'frozen contrast invisible');
  const moved=read(s,x,mc,q), mz=read(s,z,mc,q);
  assert(Object.keys(moved).filter(k=>k.startsWith('tag:')).length==4,'four tags');
  assert(Object.keys(moved).filter(k=>k.startsWith('high:')).length==12,'12 highs');
  assert(moved['tag:'+pair[0].join('')]==red(sg,q) && !equal(moved,mz),'carried contrast visible');
  assert(Object.keys(moved).filter(k=>k.startsWith('aggregate:')).every(k=>moved[k]===0),'all aggregates zero');
  ++cases;
 }
}
let whole=0;
for(let old of [0,1,2,3]) for(let s of [0,1,2,3])if(old!=s){
 const mc=w=>Boolean((w>>s)&1),mf=w=>Boolean((w>>old)&1);
 const hidden=ds(s).filter(d=>d[1]!=old);
 for(const q of reductions)for(const sign of [-1,1]){
  let u={[hidden[0].join('')]:sign},x=embed(s,u),y=embed(s,{});
  let wanted=read(s,x,mc,q);
  Object.keys(wanted).filter(k=>k.startsWith('aggregate:')).forEach(k=>wanted[k]=0);
  const ts=Object.keys(wanted).filter(k=>k.startsWith('tag:'));
  assert(ts.length==6&&red(ts.reduce((z,k)=>z+wanted[k],0),q)==red(sign,q),'carried impossible');
  const frozen=read(s,x,mf,q);Object.keys(frozen).filter(k=>k.startsWith('aggregate:')).forEach(k=>frozen[k]=0);
  assert(equal(frozen,read(s,y,mf,q)),'frozen view has actual zero lift');
  ++whole;
 }
}
console.log({row_actions:checkedRows,row_compositions:cocycle,ordered_negative_cut_signed_cases:cases,positive_cut_signed_obstructions:whole});
