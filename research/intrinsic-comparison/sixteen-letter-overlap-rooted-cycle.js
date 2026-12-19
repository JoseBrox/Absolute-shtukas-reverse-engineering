const result=(()=>{
const signs=[[0,0,0],[1,0,0],[0,1,0],[1,1,0],[0,0,1],[1,0,1],[0,1,1],[1,1,1]];
const sw=(a,i,j)=>{const b=a.slice();[b[i],b[j]]=[b[j],b[i]];return b};
const T=(s,p)=>{for(const root of [0,2,1]){const [j,k]=[0,1,2].filter(v=>v!==root);if(s[p[root]])p=sw(p,j,k)}return p};
const names=s=>s.join('');
const read=(p,x)=>x[p[0]]+x[p[1]]>0;
const cell=(p,s)=>s[p[0]]*2+s[p[1]];
const rows=signs.map(s=>[names(s),names(T(s,[0,1,2]))]);
if(JSON.stringify(rows.map(r=>r[1]))!==JSON.stringify(['012','021','210','102','102','120','102','102']))throw Error('wrong physical loop');
let checked=[];
for(const L of [1,2,3,4,5,8,11,17,29]){
 let d=0,fixedM=0,swapM=0;
 for(const s of signs){
  const e=[0,1,2], p=T(s,e),i=cell(e,s),j=cell(p,s),jSwap=[0,2,1,3][j];
  if((i===0)!==(j===0)||(i===3)!==(j===3))throw Error('H or Q changed');
  fixedM+=(Number((i===1)!==(j===1)))*L**3;
  swapM+=(Number((i===1)!==(jSwap===1)))*L**3;
  for(let a=1;a<=L;++a)for(let b=1;b<=L;++b)for(let c=1;c<=L;++c){
   const x=[a,b,c].map((v,id)=>s[id]?v:-v);
   d+=Number(read(e,x)!==read(p,x));
  }
 }
 if(d!==L**3-L||fixedM!==2*L**3||swapM!==2*L**3)throw Error('bad rank count '+L);
 checked.push({L,literalDelta:d,mixedDelta:fixedM,total:8*L**3});
}
return {rows,checked};

})();
console.log(JSON.stringify(result,null,2));
