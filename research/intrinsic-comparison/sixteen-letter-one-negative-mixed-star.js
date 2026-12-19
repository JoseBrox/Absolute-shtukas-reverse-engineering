// Exact finite star and addressed-root enumeration. Run with Node.js.
const result=(()=>{
const E=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]], labels=[0,1,2,3];
const b=(n,j)=>(n>>j)&1;
const k=(i,j)=>E.findIndex(([a,c])=>a===Math.min(i,j)&&c===Math.max(i,j));
const rows=[];
for(let n=0;n<4;n++){
 const pos=labels.filter(i=>i!==n), lit=Array(27).fill(0),aux=Array(27).fill(0),typed=Array.from({length:3},()=>[0,0,0]);
 const encode=(v)=>v[0]+3*v[1]+9*v[2];
 for(let r=0;r<16;r++){
  const y=pos.map(i=>b(r,n)+b(r,i));
  lit[encode(y)]++;
 }
 for(let r=0;r<16;r++){
  const y=pos.map((_,j)=>b(r,0)+b(r,j+1));
  aux[encode(y)]++;
  for(let e=0;e<3;e++)for(let t=0;t<8;t++)typed[e][y[e]]+=Number(t<(3+y[e]));
 }
 if(lit.some((v,i)=>v!==aux[i])||typed.some(v=>JSON.stringify(v)!=='[12,32,20]'))throw Error('wrong D or U table');
 rows.push({negative:n,positiveJointCells:lit.filter(v=>v>0).length,typed});
}
let carries=0;
for(let n=0;n<4;n++)for(const a of labels)for(const j of labels)for(const c of labels){
 if(a===j||j===c||a===c)continue;
 const tx=i=>i===j?c:i===c?j:i, n2=a===n?n:tx(n);
 const sourceMixed=a===n||j===n, targetMixed=a===n2||c===n2;
 if(sourceMixed!==targetMixed||k(tx(a),tx(j))!==k(a,c))throw Error('wrong actual carried cell or slot');
 carries++;
}
return {rows,carries};

})();
console.log(JSON.stringify(result,null,2));
