const out=[];
for (let n of [1,2]) for(let v of [1,5,2]){
 let M=5**n,s=0,minDepth;
 do {minDepth=Math.min(...Array.from({length:s+1},(_,i)=>M*(s-i)+v*5**i));if(minDepth<M*v)s++;else break;}while(true);
 let nu=minDepth-M*v,g=Math.max(0,Math.min(v,2*n)-n);
 if(nu<0||nu>=M||g>Math.min(v,n))throw Error('range');
 let order=5**Math.max(0,Math.ceil((M*g-nu)/M));
 if(order!==5**g)throw Error('order');
 out.push({M,v,s,h:s-n,nu,g,detectorOrder:order});
}
console.log(JSON.stringify(out));