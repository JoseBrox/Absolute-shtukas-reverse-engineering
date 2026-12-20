const assert=(x,m)=>{if(!x)throw Error(m)};
const vals=n=>Array.from({length:n},(_,i)=>i);
function sqrtMinusOne(k){
 let i=3n,p=5n;
 for(let j=1;j<k;j++){
  const pp=5n*p;
  i=vals(5).map(a=>i+BigInt(a)*p).find(x=>(x*x+1n)%pp===0n);
  assert(i!==undefined,'actual oriented i lift');p=pp;
 }
 return i;
}
let tests=0;const anchor=[];
for(let k=1;k<=8;k++){
 const M=5n**BigInt(k),mod=x=>(x%M+M)%M;
 const delta=mod(1n-2n*sqrtMinusOne(k)),c=mod(4n*delta);
 function v(x){x=mod(x);if(x===0n)return k;let j=0;while(x%5n===0n){j++;x/=5n}return j;}
 if(k>1)assert(v(c)===1,'actual kernel uniformizer coefficient');
 const basisPower=(e)=>{
   let C=1n;
   while(e>=6){e-=4;C=mod(-c*C)}
   return [e,C];
 };
 for(let h=1;h<=38;h++){
   const ideals=Array(6).fill(k);
   for(let r=0;r<6;r++){
    const [e,C]=basisPower(h+r);
    ideals[e]=Math.min(ideals[e],v(C));
   }
   let order=0;
   while(order<=k){
    const a=5n**BigInt(order);
    if(v(a*c)>=ideals[1]&&v(a)>=ideals[5]) break;
    order++;
   }
   const q=Math.max(0,Math.ceil((h-5)/4));
   const predicted=h===1?0:Math.max(k-1,Math.min(k,q));
   assert(order===predicted,'mixed-cap exact witness');
   if(h===4*k+1||h===4*k+2) anchor.push([k,h,order]);tests++;
 }
}
console.log(JSON.stringify({exactMixedCaps:tests,firstFullCap:anchor}));