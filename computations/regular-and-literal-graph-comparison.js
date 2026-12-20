// Run with Node. Exact arithmetic in regular two-copy windows.
let checks=0, windows=0;
for(const p of [2,3,5,7])for(let n=1;n<=3;n++){
  windows++;const q=p**n, key=(a,b)=>a*q+b;
  const mod=a=>(a%q+q)%q;
  const a=new Set(),b=new Set();
  for(let x=0;x<q;x++)for(let y=0;y<q;y++){
    checks++; a.add(key(mod(x-y),mod(y-x)));
    b.add(key(mod(2*x-y),mod(2*y-x)));
  }
  if(a.size!==q||b.size!==q*q/(p===3?3:1))throw Error("Smith test");
  for(const sign of [-1,1]){
    let intersection=0;
    for(let x=0;x<q;x++)for(let y=0;y<q;y++){
      checks++;
      if(mod(sign*x)===y && mod(sign*y)===x) intersection++;
    }
    if(intersection!==q)throw Error("old literal versus regular graph");
  }
}
console.log({windows,checks});