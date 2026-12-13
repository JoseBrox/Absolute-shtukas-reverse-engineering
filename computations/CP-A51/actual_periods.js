// Recompute the actual three local period columns (AKS22/23) at AT-1.
function actualPeriods(){
 const assert=(x,s)=>{if(!x)throw Error(s||"assertion failed")},mod=(x,m)=>(x%m+m)%m;
 function pow(a,n,m){a=mod(a,m);let r=1n;while(n){if(n&1n)r=r*a%m;a=a*a%m;n>>=1n}return r}
 function inv(a,m){let x=mod(a,m),y=m,u=1n,v=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}assert(x===1n);return mod(u,m)}
 function vp(a,p){if(!a)return [Infinity,0n];let v=0;while(a%p===0n){a/=p;v++}return[v,a]}
 const input={2:[96n,215n],3:[96n,215n],5:[215n,96n],7:[119n,215n],17:[119n,215n],43:[215n,96n]};
 function halfNome(a,b,p){
  let [va,au]=vp(a,p),[vb,bu]=vp(16n*b,p),d=va-vb;assert(d>0);
  let K=d+16,M=p**BigInt(K),unitMod=p**16n,unit=mod(au*inv(bu,unitMod),unitMod),P=p**BigInt(d);
  function f(t){let z=1n;for(let j=1;(2*j-1)*d<K;j++){z=z*(1n+pow(t,BigInt(2*j),M))%M*inv(1n+pow(t,BigInt(2*j-1),M),M)%M}return z}
  let t=mod(P*unit,M);
  for(let n=0;n<K+2;n++)t=mod(P*unit*inv(pow(f(t),8n,M),M),M);
  assert(mod(t-P*unit*inv(pow(f(t),8n,M),M),M)===0n);
  let z=t/P;assert(z%p!==0n);
  const bits=4,base=p===2n?5n:1n+p,s=p===2n?2:1,expMod=p**BigInt(bits),prec=p**BigInt(bits+s);
  let y=mod(z,prec),ell=p===2n?1n:p-1n;if(p===2n){if(y%4n===3n)y=mod(-y,prec)}else y=pow(y,p-1n,prec);
  let x=0n;
  for(let k=0;k<bits;k++){
   let step=p**BigInt(k),md=p**BigInt(k+s+1),found=-1;
   for(let j=0;j<Number(p);j++)if(pow(base,x+BigInt(j)*step,md)===y%md){assert(found<0);found=j}
   assert(found>=0);x+=BigInt(found)*step;
  }
  assert(pow(base,x,prec)===y);return {d,log:mod(x*inv(ell,expMod),expMod)}
 }
 let out={},checks=0;
 for(let p0 of [2,3,5,7,17,43]){
  let p=BigInt(p0),[a,b]=input[p0],bP=b**p,
      cols=[[a,b],[a**p,bP],[bP-(b-a)**p,bP]].map(([x,y])=>halfNome(x,y,p));
  let det=(i,j)=>BigInt(cols[i].d)*cols[j].log-BigInt(cols[j].d)*cols[i].log;
  let m=[det(1,2),-det(0,2),det(0,1)],vals=m.map(x=>vp(x,p)[0]),want={2:[1,0,2],3:[0,1,0],5:[0,0,0],7:[0,0,0],17:[0,0,0],43:[0,0,0]}[p0];
  assert(JSON.stringify(vals)===JSON.stringify(want),"actual minors "+p);
  let mod4=p**4n;assert(mod(m.reduce((s,x,i)=>s+x*BigInt(cols[i].d),0n),mod4)===0n&&mod(m.reduce((s,x,i)=>s+x*cols[i].log,0n),mod4)===0n);
  let pair=[];
  for(let [i,j,k] of [[1,2,0],[0,2,1],[0,1,2]]){
   let a0=p0===2?1:0,a1=a0+vals[k];
   assert(Math.min(vp(BigInt(cols[i].d),p)[0],vp(cols[i].log,p)[0],vp(BigInt(cols[j].d),p)[0],vp(cols[j].log,p)[0])===0);
   let counts=[];
   for(let n=1;n<=4;n++){
    let count=p**BigInt(Math.min(n,a0)+Math.min(n,a1));counts.push(count.toString());
    let P=p**BigInt(n);
    if(P<=49n){let c=0n;for(let a=0n;a<P;a++)for(let b=0n;b<P;b++){let f=p0===2?2n:1n;if(mod(f*(a*BigInt(cols[j].d)-b*BigInt(cols[i].d)),P)===0n&&mod(f*(a*cols[j].log-b*cols[i].log),P)===0n)c++;checks++}assert(c===count)}
   }
   pair.push({i,j,smith:[a0,a1],scalarPairCounts:counts})
  }
  out[p0]={depths:cols.map(x=>x.d),unitLogExponents:cols.map(x=>x.log.toString()),minorVals:vals,pair};
 }
 return {out,checks};
}
console.log(JSON.stringify(actualPeriods(),null,2));
