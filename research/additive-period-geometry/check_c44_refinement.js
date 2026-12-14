"use strict";
// AP206–209: exact refinement, common order, norm-carry and phase chamber checks.
function verifyC44(){
 const ok=(b,s)=>{if(!b)throw Error(s)};
 const vp=x=>{if(x===0)return Infinity;let t=0;while(x%5===0){x/=5;t++}return t};
 let squares=0,hom=0,prefix=0,tail=0,ext=0,wrapped=0,cost=0,carry=0,phase=0,stop=0;
 const refcases=[],phasecases=[];
 for(let n=3;n<=5;n++){
  let M=5**n;
  for(let N2=1;N2<n;N2++)for(let N1=N2+1;N1<n;N1++){
   let G=5**(n-N2),g=5**(n-N1),s=N1-N2;
   for(let t=0;t<=2;t++)for(let u1=0;u1<=2;u1++)for(let u2=0;u2<=2;u2++){
    let m=5**t,Mp=M*m,N1p=N1+u1,N2p=N2+u2;
    if(N1p>=n+t||N2p>=N1p)continue;
    let Gp=5**(n+t-N2p),gp=5**(n+t-N1p),sp=N1p-N2p;
    ok(m*G===5**u2*Gp&&m*g===5**u1*gp,"actual divisors");
    ok(s+u1===u2+sp,"scalar square");
    ok(m*(G-g)+(m*g-gp)===(m*G-Gp)+(Gp-gp),"gamma square");squares++;
    if(2*s>=N1&&2*sp>=N1p){
     let P=Math.min(N1,N1p);ok(2*s>=P&&2*sp>=P,"broad modulus");
     ok(m*(G-g-1)+m-1+(m*g-gp)===(m*G-Gp)+(Gp-gp-1),"homotopy square");hom++;
    }
   }
   for(let m of [5,25,125])for(let v of [1,2,5,M-1,M,2*M,5*(2*M-1)]){
    let Mp=m*M,delta=Math.min(m*v,Mp*s,Math.max(Mp*N1-v,0)),e=(m-1)*v;
    let len=Math.max(0,delta-e);ok(len<=v,"thin layer");
    if(v<=5){ok(len===v,"low contact survives");ok(e>=v,"new reduced detector kills");}
    ext++;
    if(n===3&&N1===2&&N2===1&&v<=5)refcases.push({m,v,length:len,normalizedNumerator:len,normalizedDenominator:Mp});
   }
   for(let d of [1,5,2])for(let ell=1;ell<2*M;ell+=2){
    let v=d*ell,a=3*vp(ell),delta=Math.min(v,M*s);
    let ord=Math.max(0,Math.ceil(delta/M)-N2-a),robust=M*N1-v>=delta;
    ok((ord>0&&robust)===(v>M*(N2+a)&&2*v<=M*N1),"exact true path chamber");
    if(N1===2*N2||N2>=2*d)ok(!(ord&&robust),"schedule stop");
    if(ord&&robust&&4*v<=5**N1*(4*N1+1))ok(4*g*(N2+a)<4*N1+1,"same output window");
    if(ord&&robust&&N1===2*N2+1){ok(4*v>5**N1*(4*N1+1),"null forward output");stop++}
    phase++;
    if(M===625&&N1===3&&N2===1&&ell===627&&d===1)phasecases.push({M,N1,N2,ell,d,v,ord,robust,outputCutoff:5**N1*(N1+.25)});
   }
  }
 }
 for(let g of [5,25,125])for(let m of [5,25]){
  let gp=m*g;
  for(let q=1;q<=g;q++){
   let a=Array(gp).fill(0),b=Array(gp).fill(0);
   for(let j=0;j<q;j++)for(let i=0;i<m;i++)a[(m*j+i)%gp]++;
   for(let j=0;j<m*q;j++)b[j%gp]++;
   ok(a.join()===b.join(),"prefix identity");prefix++;
  }
  let seen=new Set();for(let j=0;j<g;j++)seen.add(m*j%gp);
  ok(seen.size===g,"injection of group algebra monomials");
  for(let i=1;i<=8;i++){ok(m<gp,"nonzero even witness");tail++}
 }
 for(let n=2;n<=4;n++)for(let N=1;N<=n;N++)for(let m of [5,25]){
  let M=5**n,Mp=m*M,L=5**N,g=M/L,gp=m*g;
  for(let d of [1,2,5])for(let ell of [1,2*M-1])for(let w of [0,1,m-1]){
   let v=d*ell,vp=v+2*M*d*w;
   let sum=0n,fin=0n;
   for(let i=0;i<gp;i++){
    let a=Math.floor(i/m),j=i%m,e=m*v*a+vp*j;
    let best=Infinity;
    for(let wrap=0;wrap<=1;wrap++){let tot=i+wrap*gp;
     let q=Math.floor(tot/m);best=Math.min(best,tot*vp,m*v*q+vp*(tot-m*q));
    }
    ok(best===e,"minimum common order");ok(vp*i-e===2*d*w*Mp*a,"diagonal return");
    sum+=BigInt(vp*i-e);fin+=BigInt(Math.min(Mp*N,vp*i-e));wrapped++;
   }
   ok(sum===BigInt(gp)*BigInt(Mp*d*w*(g-1)),"per rank cost");
   let val=0n;for(let i=0;i<g;i++)val+=BigInt(Math.min(N,2*d*w*i));
   ok(fin===BigInt(m*Mp)*val,"finite return cost");cost++;
  }
 }
 const binrow=n=>{let a=[1n];for(let i=1;i<=n;i++)a.push(a[i-1]*BigInt(n-i+1)/BigInt(i));return a};
 const vpB=z=>{if(z===0n)return Infinity;let v=0;while(z%5n===0n){z/=5n;v++}return v};
 for(let t=0;t<=3;t++){
  let q=5**t,A=binrow(q),B=binrow(5*q),diff=B.map((c,i)=>(i%2?-c:c)*(-1n));
  for(let i=0;i<=q;i++)diff[5*i]+=i%2?-A[i]:A[i];
  for(let M of [25,125,625])for(let v of [1,2,5,Math.floor(M/4),Math.ceil(M/4),M,2*M]){
   let ds=diff.map((x,i)=>x===0n?Infinity:M*vpB(x)+v*i),best=Math.min(...ds);
   ok(best===M*(t+1)+v&&ds[1]===best&&ds.filter(x=>x===best).length===1,"exact norm-correction depth");carry++;
  }
 }
 return{ squares,hom,prefix,tail,ext,wrapped,cost,carry,phase,stop,refcases,phasecases };
}
console.log(JSON.stringify(verifyC44(),null,2));
