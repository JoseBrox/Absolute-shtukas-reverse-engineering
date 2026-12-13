// CP-S03 independent exact checks; Node.js, no dependencies.
function verify(){
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const v=(a,p)=>{let r=0;while(a!==0n&&a%p===0n){a/=p;r++}return r};
 let cubic=0,rank=0,parities=0,energy=0,cap=0;
 for(let n=4;n<=116;n+=8){
   let D=3n**BigInt(n),A=(D-1n)/2n,B=(D+1n)/2n,C=(D*D+3n)/4n,L=B**3n,R=A**3n,H=L+R,m0=A*B;
   assert(H===D*C&&L-m0===B*C&&H-(L-m0)===A*C,"cubic identity");
   assert(gcd(A,B)===1n&&gcd(A,C)===1n&&gcd(B,C)===1n&&v(C,3n)===1&&v(R,2n)===9,"coprimality/valuation");
   assert((L-R-1n)%4n===0n&&L*R%16n===0n&&m0%8n===0n,"integral dyadic model/lift");
   let a2=(L-R-1n)/4n,a4=-L*R/16n,b2=1n+4n*a2,b4=2n*a4,b8=-a4*a4;
   let c4=b2*b2-24n*b4,delta=-b2*b2*b8-8n*b4**3n;
   assert(c4===L*L+L*R+R*R&&delta===(L*R*H)**2n/256n&&gcd(c4,delta)===1n,"invariants");
   assert(m0%A===0n&&m0%B===0n&&(m0-L)%C===0n,"odd node congruences");
   cubic++;
 }
 for(let d=2;d<=100;d++)for(let r=1;r<=d;r++)for(let l=0;l<=d;l++){
   assert(d*Math.min(r,l)>=r*l,"full-spark rank budget");rank++;
 }
 const mod2=x=>((x%2)+2)%2;
 for(let a=-2;a<=2;a++)for(let c=-2;c<=2;c++)for(let u of [-3,-1,1,3])for(let v0=-2;v0<=2;v0++)
 for(let e=-4;e<=4;e++)for(let f=-4;f<=4;f++)for(let g=-4;g<=4;g++){
   // unstable column eta=4e, H'=(1+2a)eta+8f, Z'=2c eta+8g.
   let eta=4*e,h=(1+2*a)*eta+8*f,z=2*c*eta+8*g;
   let eps=mod2(g-v0*f),lhs=mod2(u*((z-2*c*eta)/8)-v0*((h-(1+2*a)*eta)/8));
   assert(lhs===eps,"binary determinant");parities++;
 }
 // Exact coefficientwise incidence inequality for mixed (overlapping) exponent lists.
 let ratios=[];
 for(let c=2;c<=24;c++)for(let a=1;a<c;a++)if(gcd(BigInt(a),BigInt(c))===1n)ratios.push([BigInt(a),BigInt(c)]);
 let N=ratios.length,exponents=[6,10,14,30,42],primes=[29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
 function order(a,c,p){let x=c%p;let inv=1n;while(x*inv%p!==1n)inv++;let y=a*inv%p,t=y,m=1;while(t!==1n){t=t*y%p;m++}return m}
 function phi(m){let z=0;for(let i=1;i<=m;i++)if(gcd(BigInt(i),BigInt(m))===1n)z++;return z}
 for(let p0 of primes){let p=BigInt(p0);let orders=ratios.map(([a,c])=>order(a,c,p));
  let multip=0;for(let m=1;m<p0;m++)if((p0-1)%m===0)multip=Math.max(multip,exponents.filter(u=>u%m===0).length);
  let all=0n;for(let i=0;i<N;i++)for(let j=0;j<N;j++)if(i!==j){let [a,c]=ratios[i],[b,d]=ratios[j];all+=BigInt(v(a*d-b*c,p))}
  let sumNum=0n,sumDen=1n,diagonal=0n;
  for(let u of exponents){let depths=ratios.map(([a,c],i)=>u%orders[i]===0?v(c**BigInt(u)-a**BigInt(u),p):0);
   diagonal+=BigInt(depths.reduce((x,y)=>x+y,0));
   for(let r=1;r<=Math.max(...depths);r++)for(let m=1;m<=u;m++)if(u%m===0&&(p0-1)%m===0){
     let count=BigInt(depths.filter((d,i)=>d>=r&&orders[i]===m).length),den=BigInt(phi(m));
     if(count){sumNum=sumNum*den+count*count*sumDen;sumDen*=den;let gg=gcd(sumNum,sumDen);sumNum/=gg;sumDen/=gg;energy++;}
   }
   // Threshold p^r>maximum cross determinant: at most u roots can hit.
   let maxDet=0n;for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){let [a,c]=ratios[i],[b,d]=ratios[j],x=a*d-b*c;x=x<0n?-x:x;if(x>maxDet)maxDet=x}
   let q=p,r=1;while(q<=maxDet){q*=p;r++}
   assert(depths.filter(d=>d>=r).length<=u,"distinct root cap");cap++;
  }
  assert(sumNum<=(BigInt(multip)*all+diagonal)*sumDen,"shared order energy");
 }
 return {cubic,rank,parities,energy,cap,ratios:N};
}
console.log(JSON.stringify(verify()));
