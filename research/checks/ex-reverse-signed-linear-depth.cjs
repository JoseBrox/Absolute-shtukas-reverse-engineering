let charts=0, prefixPieces=0, rightAnchors=0, absoluteDepths=0;
function val(a,p){ let t=0n; while(a%p===0n){a/=p;t++;} return t; }
for(let q=0n;q<=8n;q++){
  const n=9n*3n**q;
  // Common integer scale for the original affine endpoints, with a_center=0.
  const r=65536n*n, lambda=r/256n;
  for(const ratio of [16n,32n,64n]){
    const omega=r/ratio, step=omega/n;
    if(!(omega<r/8n&&lambda<r/128n))throw Error("guard");
    for(const theta of [-r/65536n,0n,r/65536n]){
      if(!(-lambda/128n<theta&&theta<lambda/128n))throw Error("theta guard");
      const a=i=>-3n*r/2n+i*step-theta;
      const b=i=> 3n*r/2n+i*step+theta;
      const leafLeft=4n*n/9n, leafRight=5n*n/9n;
      if(!(leafLeft*step*9n===4n*omega&&leafRight*step*9n===5n*omega))throw Error("special address");
      if(!(a(n)<b(0n)&&b(0n)<=b(leafRight)&&b(leafRight)<b(n)))throw Error("whole right mark escaped the genuine anchor");
      rightAnchors++;
      let boundary=a(0n);
      for(let i=0n;i<n;i++){
        if(a(i)!==boundary || !(a(i)<a(i+1n)&&a(i+1n)<b(i)))throw Error("ordinary earlier prefix interval");
        boundary=a(i+1n);
        prefixPieces++;
      }
      if(boundary!==a(n))throw Error("last prefix must equal full B");
      for(const p of [2n,3n,7n]) {
        const shift=val(3n,p);
        for(const j of [0n,1n,n,n+1n,2n*n,7n*n]){
          const h=j+shift;
          if(h===0n) continue;
          if(h-(p===3n?1n:0n)!==j)throw Error("absolute versus intrinsic layer");
          if(j===0n && !(p===3n&&h===1n))throw Error("first paid layer incorrect");
          absoluteDepths++;
        }
      }
      charts++;
    }
  }
}
if(charts!==81||prefixPieces!==797121||rightAnchors!==81||absoluteDepths!==1296)throw Error("receipt");
console.log({charts,prefixPieces,rightAnchors,absoluteDepths});
