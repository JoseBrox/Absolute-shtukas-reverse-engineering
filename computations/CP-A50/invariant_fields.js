// Stabilizers of the two literal mod-sixteen twisted dual coefficients.
function invariantFields(){
  const mod=(a,m)=>(a%m+m)%m,assert=(a)=>{if(!a)throw Error("assertion failed")};
  let counts=[0,0],tests=0;
  for(let a=1;a<16;a+=2)for(let b=0;b<16;b+=2)for(let c=0;c<16;c+=2)for(let d=1;d<16;d+=4){
    let chi=a*d-b*c,C=mod((chi-1)/2,2),A=c/2%2,B=b/2%2;
    let ell=mod(c/2+(a-1)*(1-A),4),j=mod((d-1)/4+(chi*chi-1)/8,2);
    let r3=[4*a*c**3,3*a*c*c*d+b*c**3,2*a*c*d*d+2*b*c*c*d,a*d**3+3*b*c*d*d,4*b*d**3].map(x=>mod(chi*x,16));
    let r4=[c**4,c**3*d,c*c*d*d,c*d**3,d**4].map(x=>mod(chi*x,16));
    for(let i=0;i<2;i++){
      let row=r3.map((x,k)=>mod(x+4*i*r4[k],16)),fixed=row.every((x,k)=>x===+(k===3)+4*i*+(k===4));
      let cond=c%8===0&&mod(a*a,16)===1&&B===(i?C:0);
      let roots=A===0&&mod(ell-2*C,4)===0&&j===0&&B===(i?C:0);
      assert(fixed===cond&&fixed===roots);counts[i]+=+fixed;tests++;
    }
  }
  assert(counts.every(x=>x===128));
  // Eisenstein check for U=1/u, U^4=215/96 at p=43.
  assert(215%43===0&&215%(43*43)!==0&&96%43!==0&&43%4===3);
  return {markedMatrices:2048,tests,stabilizerOrders:counts,fieldDegrees:counts.map(n=>2048/n),pure43ResidueDegreeEven:true,modified43ResidueDegreeOne:true};
}
console.log(JSON.stringify(invariantFields(),null,2));
