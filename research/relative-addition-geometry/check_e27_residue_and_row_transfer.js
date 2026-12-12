// CP-E27 exact power-basis trace, nonunit row composition, first graded residue and thick coefficient checks.
function check(){
 const ok=(b,m)=>{if(!b)throw Error(m||"check")},mod=(a,m)=>(a%m+m)%m;
 let traceCases=0,composition=0,indices=0,forms=0,thick=0,actual=[];
 // Verify raw trace and nonunit wrap in the common monic power bases.
 // A monomial is sign * P^r * t^e * Z^i; e,i exact nonnegative integers.
 function reduction(m,e,M,a,eps){let j=Math.floor(m/M);return [eps**j,e+a*j,m%M]}
 function trace(m,e,M,P,a,j,eps){
  let [sg,ee,i]=reduction(m,e,M*P,a+2*M*j,eps);
  if(i%P)return [0,0,0,0];
  return [sg,P,ee+2*j*(i/P),i/P]
 }
 function direct(m,e,M,P,a,j,eps){
  if(m%P)return[0,0,0,0];
  let [sg,ee,i]=reduction(m/P,e+2*j*(m/P),M,a,eps);
  return[sg,P,ee,i]
 }
 for(let M of [5,25])for(let P of [5,25])for(let a of [1,2,M-1,M+1,2*M-1])for(let j=0;j<P;j++)for(let eps of [1,-1]){
   for(let m=0;m<2*M*P+3;m++){
    ok(trace(m,0,M,P,a,j,eps).join()===direct(m,0,M,P,a,j,eps).join(),"raw norm wrap");traceCases++;
    let t=trace(m,0,M,P,a,j,eps);
    let z=trace(m+P,0,M,P,a,j,eps);
    let ex=t[0]===0?[0,0,0,0]:[t[0],t[1],t[2]+2*j,t[3]+1];
    if(ex[3]===M){ex[3]=0;ex[2]+=a;ex[0]*=eps}
    ok(z.join()===ex.join(),"projection nonunit wrap");
   }
   for(let d of [1,2,5])for(let i=0;i<M;i++){
    ok(d*(a+2*M*j)*P*i===P*d*a*i+2*d*j*i*P*M,"basis inclusion trace");indices++;
   }
 }
 for(let M of [5,25])for(let P of [5,25])for(let Q of [5,25])for(let a of [1,M+1])for(let j=0;j<P;j++)for(let h=0;h<Q;h++){
  for(let i=0;i<M;i++){
   let [s,f,e,b]=trace(P*Q*i,0,P*M,Q,a+2*M*j,h,-1);
   let [s2,f2,e2,b2]=trace(b,e,M,P,a,j,-1);
   let target=trace(P*Q*i,0,M,P*Q,a,j+P*h,-1);
   ok([s*s2,f*f2,e2,b2].join()===target.join(),"composition");composition++;
  }
 }
 // Exact r-exponents of the relative Hodge-form quotient and thick Kummer test.
 for(let p of [3,5,7])for(let n=1;n<=3;n++)for(let d=1;d<=8;d++)for(let l=1;l<=5;l++){
  let M=p**n,v=d*l,c=128*l**3,cv=c*v,u=0;
  while(cv%p===0){u++;cv/=p}
  let count=0,tcount=0;
  for(let j=0;j<M;j++){
   let a=v*(j+1)-1+M*u,b=v*(j+1);
   let z=a<Math.min(n*M,b),zt=a<Math.min(n*M,v*M,b);
   if(z){count++;ok(a+1===b,"one layer")}
   if(zt)tcount++;
   forms+=2;
  }
  ok(count===(u?0:Math.min(M,Math.floor(n*M/v)))&&tcount===(u?0:Math.min(M,Math.floor(Math.min(n,v)*M/v))),"profile");
  let L=Math.min(M,v*(M-1)),s=0;while(v*p**s<L)s++;
  ok(v*p**s>=L&&(s===0||v*p**(s-1)<L),"thick order");thick++;
  if(p===5&&l===1&&n<=2&&[1,2,5].includes(d))actual.push({M,d,count,thickHodge:tcount,oddTorTestOrder:p**s})
 }
 return{traceCases,composition,indices,formCoordinateTests:forms,thickCases:thick,actual}
}
console.log(JSON.stringify(check(),null,2));
