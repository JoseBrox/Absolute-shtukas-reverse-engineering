
const range=n=>Array.from({length:n},(_,i)=>i);
const labels=range(16).slice(1),y=range(8);
const parity=x=>x.toString(2).split("1").length%2===0 ? 1:0;
const dot=(x,y)=>parity(x&y);
const basis=j=>y.map(i=>+(i===j));
const choose=(L,k)=>k===0?[[]]:L.flatMap((x,i)=>choose(L.slice(i+1),k-1).map(z=>[x,...z]));
const perms=L=>L.length?L.flatMap(x=>perms(L.filter(t=>t!==x)).map(l=>[x,...l])):[[]];
const reps=new Map();
for(const g of choose(labels,4))if(new Set(g.reduce((S,x)=>S.concat(S.map(m=>m^x)),[0])).size===16)
 for(const f of perms(g)){
  const s=f.reduce((a,x,i)=>a|((x>>3)<<i),0);if(!reps.has(s))reps.set(s,f);
 }
const local=(s,l)=>reps.get(s).reduce((a,b,i)=>a^((l>>i&1)?b:0),0);
const ann=(s,L)=>{
 const l=local(s,L);
 return l<8?y.filter(j=>!dot(l,j)).map(basis):
 y.slice(1).map(j=>basis(j).map((x,i)=>i===0?dot(l&7,j):x));
};
const ten=(v,w)=>v.flatMap(x=>w.map(y=>x*y));
const AA=new Map();
for(const s of labels)for(const l of [1,4,5,9])AA.set(s+","+l,ann(s,l));
const A=(s,l)=>AA.get(s+","+l);
let nUnits=0,maxZ=0;
function rank(A){
 let rows=A.map(a=>a.slice()),q=0;
 while(rows.length&&rows[0].length){
  let i=-1,j=-1;
  for(let k=0;k<rows[0].length;k++){
   const h=rows.findIndex(r=>Math.abs(r[k])===1);
   if(h>=0){i=h;j=k;break;}
  }
  if(i<0){if(rows.some(r=>r.some(Boolean)))throw Error("nonunit remainder");break;}
  const a=rows.splice(i,1)[0],c=a[j];q++;nUnits++;
  rows=rows.map(r=>{
    const t=c*r[j],z=r.flatMap((x,k)=>k===j?[]:[x-t*a[k]]);
    maxZ=Math.max(maxZ,...z.map(Math.abs));return z;
  }).filter(r=>r.some(Boolean));
 }
 return q;
}
const groups=[[3,2,1],[7,6,5,4],[8,9,10,11,12,13,14,15]];
const table=[];
for(let g=0;g<groups.length;g++){
 const G=groups[g];
 for(const p of [4,5]){
  const T=[];
  for(const S of [[1],[9],[1,9]]){
   const LR=S.concat(p);let pr=0,or=0;
   for(const s of G){
    pr+=8-rank(LR.flatMap(l=>A(s,l)));
    for(const t of G)or+=64-rank(LR.flatMap(l=>A(s,l).flatMap(a=>A(t,l).map(b=>ten(a,b)))));
   }
   T.push({S,pr,or,total:pr+or});
  }
  table.push({g,p,T,join:T[0].total+T[1].total-T[2].total});
 }
}
console.log(JSON.stringify({table,nUnits,maxZ},null,2));

