// Run with Node. Exact arithmetic on one literal CP123 split-coordinate shear block.
// Coordinates in the module: A_lo, A_hi, B_lo, B_hi.
const lo=[10,1,-10,-10], hi=[10,30,-10,-10];
const swap = ([i,j,k,l]) => [i,k,j,l];
const scores=[swap(lo),swap(hi),lo,hi];
function ck(a,msg){if(!a)throw Error(msg);}
let positiveLists=0,gridCuts=0,windows=0,coefficientChecks=0;
for(const a of [0,1,2])for(const b of [0,1,2])for(const c of [0,1,2])for(const d of [0,1,2]){
  positiveLists++;
  const v=scores.map(([i,j,k,l])=>a*i+b*j+c*k+d*l);
  for(const t of new Set(v.flatMap(x=>[2*x,2*x+1]))){
    gridCuts++;
    const included = v.map(x=>2*x>=t);
    ck(!included[2]||included[3],"unipotent shear would not preserve a cut");
  }
}
ck(scores[0].reduce((a,b)=>a+b)<0 && scores[2].reduce((a,b)=>a+b)<0,"low needs negative D");
ck(scores[1].reduce((a,b)=>a+b)>0 && scores[3].reduce((a,b)=>a+b)>0,"high needs positive D");
for(const p of [2,3,5,7])for(let n=1;n<=3;n++){
  windows++;const q=p**n;
  let meet=0,meetShear=0,b0=0,b1=0;
  let lowToHigh=new Set(),highToLow=new Set();
  for(let x=0;x<q;x++)for(let y=0;y<q;y++){
    coefficientChecks++;
    const h=(x+y)%q; // original [x,y,x,y]; sheared [x,y,x,x+y]
    if(y===0)meet++;
    if(y===0&&h===0)meetShear++;
    if(x===0)b0++;
    if(y===0)b1++;
    if(y===0)lowToHigh.add(h);
    if(x===0)highToLow.add(x);
    ck((h+q-x)%q===y,"graph inverse failed");
  }
  ck(meet===q && meetShear===1 && b0===q && b1===q,"raw band/kernel cardinality failed");
  ck(lowToHigh.size===q && highToLow.size===1,"off-diagonal read cardinality failed");
}
console.log({positiveLists,gridCuts,windows,coefficientChecks});