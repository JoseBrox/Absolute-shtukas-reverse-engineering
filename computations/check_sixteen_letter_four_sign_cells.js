console.log(JSON.stringify((()=>{
const vals=[-17,-10,-5,-2,2,5,10,17], t={"H":{"-34":[26,26],"-27":[61,65],"-22":[104,119],"-19":[138,171],"-20":[126,151],"-15":[195,279],"-12":[246,415],"-10":[283,555],"-7":[344,926],"-4":[409,1000]},"M":{"0":[500,500],"3":[500,500],"5":[500,500],"7":[500,500],"8":[500,500],"12":[500,500],"15":[500,500],"-15":[195,0],"-12":[246,0],"-7":[344,0],"-8":[323,0],"-5":[387,160],"-3":[431,320]},"Q":{"4":[914,914],"7":[918,918],"10":[923,923],"12":[927,927],"15":[934,934],"19":[945,945],"20":[948,948],"22":[953,953],"27":[967,967],"34":[983,983]}};
const sig=(a,b)=>a<0&&b<0?'H':a>0&&b>0?'Q':a<0?'M1':'M2';
const tabS=s=>s[0]==='M'?'M':s;
const rows=vals.flatMap(a=>vals.map(b=>[a,b,a+b,sig(a,b)]));
const modes=['H','M1','M2','Q'];
const get=(r,j)=>BigInt(t[tabS(r[3])][r[2]][j]);
const sum=(a)=>a.reduce((s,x)=>s+x,0n);
const assert=x=>{if(!x)throw Error('assertion');};
const diff=j=>sum(rows.filter(r=>r[3]==='H').map(r=>get(r,j)))-
               sum(rows.filter(r=>r[3]==='M1').map(r=>get(r,j)));
const low=diff(0),high=diff(1),ll=-low,dd=high-low;
assert(low<0n&&high>0n);
const raw=r=>(dd-ll)*get(r,0)+ll*get(r,1), denominator=1000n*dd;
const total=sum(rows.map(raw)), mass=BigInt(rows.length)*denominator;
assert(total*2n<mass);
const rate=r=>(mass-2n*total)*denominator+mass*raw(r);
const den=2n*(mass-total)*denominator;
assert(sum(rows.map(rate))*2n===BigInt(rows.length)*den);
assert(sum(rows.filter(r=>r[3]==='H').map(rate))===sum(rows.filter(r=>r[3]==='M1').map(rate)));
assert(sum(rows.filter(r=>r[3]==='H').map(rate))===sum(rows.filter(r=>r[3]==='M2').map(rate)));
let checks=0,strict=0, witness=null;
for(const s of modes){
 const cell=rows.filter(r=>r[3]===s).sort((a,b)=>a[2]-b[2]), n=BigInt(cell.length), targets=[...new Set(cell.map(r=>r[2]))];
 assert(cell.every((r,i)=>i===0||rate(cell[i-1])<=rate(r)));
 for(const d of targets){
   const upper=cell.filter(r=>r[2]>d), L=BigInt(upper.length);
   const gap=n*sum(upper.map(rate))-L*sum(cell.map(rate));
   assert(gap>=0n);checks++;strict+=+(gap>0n);
   if(s==='H'&&d===-10)witness=[gap,64n*n*den];
 }
}
let moves=0;for(const a of vals)for(const b of vals)for(const c of vals)for(const d of vals)for(const [i,j,k] of [[0,1,2],[1,0,2]]){
 const z=[a,b,c,d], y=z.slice();
 if(z[i]>0)[y[j],y[k]]=[y[k],y[j]];
 const t=(y[i]>0?y[k]:y[j]);
 assert(y[3]===d&&z[i]+z[j]===y[i]+t&&sig(z[i],z[j])===sig(y[i],t));moves++;
}
const gcd=(a,b)=>b?gcd(b,a%b):a;
return {endpoints:[low,high].map(String),lambda:[ll,dd].map(String),total:String(total),mass:String(mass),
 checks,strict,moves,smithGap:witness.map(x=>String(x/gcd(...witness)))};
})(),null,2));
