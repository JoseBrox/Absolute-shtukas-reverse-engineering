// Run with Node. Exact integer replay of the zero-amplitude child control.
const assert=(x,msg)=>{if(!x)throw Error(msg);};
const bit=(w,k)=>(w>>k)&1; // i,j,k,l occupy 3,2,1,0.
const g=w=>bit(w,3)&&bit(w,2)!==bit(w,1)?w^6:w;
const P=w=>bit(w,3)?2:bit(w,2);
let moved=0, productWords=0, windows=0, coefficientPairs=0;
for(let w=0;w<16;w++){
  assert(g(g(w))===w&&P(g(w))===P(w),"physical branch");
  moved+=g(w)!==w;
}
assert(moved===4,"physical permutation moved four words");
for(let u=0;u<16;u++)for(let v=0;v<16;v++){
  const A=(x,y)=>[g(x),y], C=(x,y)=>[x,g(y)];
  const R=(x,y)=>A(...C(x,y)), actual=A(...R(u,v)), erased=A(...A(u,v));
  assert(actual[0]===u&&actual[1]===g(v),"actual joint word");
  assert(erased[0]===u&&erased[1]===v,"zero erased word");
  assert(R(u,v)[0]===A(u,v)[0],"active first word should agree");
  productWords++;
}
for(const p of [2,3,5,7])for(let n=1;n<=3;n++){
  const q=p**n, mod=x=>(x%q+q)%q,key=(a,b)=>a*q+b;
  for(let m=1;m<=4;m++){
    const u=(3**m+1)/2, v=1-u, seen=new Set(),diff=new Set();
    let kernel=0;
    for(let x=0;x<q;x++)for(let y=0;y<q;y++){
      const a=mod(u*x+v*y),b=mod(v*x+u*y);
      seen.add(key(a,b));diff.add(key(mod(x-y),mod(y-x)));
      if(a===0&&b===0)kernel++;
      coefficientPairs++;
    }
    const defect=p===3?Math.min(m,n):0;
    assert(seen.size===q*q/p**defect&&kernel===p**defect&&diff.size===q,"raw Smith/image/kernel");
    windows++;
  }
}
console.log({moved,productWords,windows,coefficientPairs});