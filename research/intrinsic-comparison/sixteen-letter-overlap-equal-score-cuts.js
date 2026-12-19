let tally={};
for(const x of [-3,-1])for(const y of [-3,-1])for(const z of [-3,-1])
for(const u of [0,1])for(const t of [0,1]){
 const q=(s,d)=>dIndex(s,u,t)>d;
 function dIndex(s,u,t){
   if(u===0)return s===-6?-6:s===-2?-4:(t?-4:-6);
   return s===-6?-4:s===-2?-2:(t?-2:-4);
 }
 for(const d of [-5,-3])for(const e of [-5,-3]){
  const key=d+","+e;tally[key]??=[0,0,0];
  tally[key][0]+=+(x+y>d&&x+z>e);
  tally[key][1]+=+(q(x+y,d)&&q(x+z,e));
  tally[key][2]++;
 }
}
const expected={"-5,-5":[20,22,32],"-5,-3":[8,8,32],"-3,-5":[8,8,32],"-3,-3":[4,6,32]};
for(const k of Object.keys(expected))if(JSON.stringify(tally[k])!==JSON.stringify(expected[k]))throw Error(k);
console.log(JSON.stringify(tally,null,2));
