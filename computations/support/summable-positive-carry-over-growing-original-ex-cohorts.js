"use strict";
const A=(ok,msg)=>{if(!ok)throw Error(msg);};
const maxJ=7, base=2n**20n*9n**BigInt(maxJ), exR=1024n*base, omega=27n*base, eta=base/8n, a0=-3n*exR/2n;
const a=(s,t)=>a0+s-t,b=(s,t)=>-a0+s+t,e=(s,t)=>exR-s/16n-t,f=(s,t)=>-exR+s/16n+t;
const mk=j=>({j,n:27n*9n**BigInt(j),d:base/9n**BigInt(j),r:base/3n**BigInt(j)});
const checks={oldAndUpperActualPairs:0,originalAnchors:0,interstageConvexSlopeInequalities:0,axisPackets:0,exactNumericalUHostGuards:0,tangentNodeComparisons:0,boundaryAndWinnerChecks:0,priceCeilings:0};
for(let j=3;j<=maxJ;j++){
 const {n,d,r}=mk(j);
 if(j<maxJ){
  const inner=mk(j+1),xL=2n*inner.r,xR=r-d, gap=xR-xL, jump=d-inner.d;
  A(xL<xR,"disjoint old active stage intervals");
  for(const aN of [17n,32n]){
   const gapSlopeNumerator=-aN*gap+16n*jump;
   const gapSlopeDenominator=16n*gap*(xR+xL);
   const leftNum=-aN,leftDen=32n*xL,rightNum=-aN,rightDen=32n*xR;
   A(leftNum*gapSlopeDenominator<gapSlopeNumerator*leftDen,"left secant convex");
   A(gapSlopeNumerator*rightDen<rightNum*gapSlopeDenominator,"right secant convex");
   checks.interstageConvexSlopeInequalities+=2;
  }
 }
 for(const s0 of [22n*base,24n*base]){
  let count=0;
  for(let x=r;x<=2n*r;x+=d){
   const s=s0+x;
   A(s%d===0n&&s/d!==4n*n/9n&&s/d!==5n*n/9n&&s<omega&&s-d>s0,"actual distinct regular node and true predecessor");count++;
   for(const theta of [-eta/8n,-eta/16n,0n,eta/16n,eta/8n]){
    const u=a(s-d,theta),v=a(s,theta),thRef=a0+(s-d)-d-u;
    A(v-u===d&&thRef===theta-d,"same lower mark and exact numerical bridge shift");
    const child=[e(s-d,theta),-f(s-d,theta),u,-b(s-d,theta)];
    const ref=[e(s-d,thRef),-f(s-d,thRef),u,-b(s-d,thRef)];
    A(ref.every((y,k)=>y-child[k]===(k===2?0n:d)),"unchanged real old denominator and upper original child");
    A(a(omega,theta)<b(0n,theta)&&a(omega,theta)<b(omega,theta),"original complete paid right anchor host");checks.originalAnchors++;
    checks.oldAndUpperActualPairs++;
   }
  }
  A(count===Number(3n**BigInt(j))+1,"genuine growing cohort length");
  for(const u of [a0+s0-eta/8n,a0+s0+2n*mk(3).r+eta/8n])for(const x of [r-d,r,2n*r]){
   const th=a0+s0+x-d-u;
   A((th<0n?-th:th)<=2n*mk(3).r+eta/8n&&a(s0+x,th)===u+d&&a(s0+x,th)<b(s0+x,th)&&e(s0+x,th)>f(s0+x,th),"all common numeric u extreme nodes lawful");
   checks.exactNumericalUHostGuards++;
  }
  checks.axisPackets++;
 }
}
for(let L=3;L<=7;L++){
 const stages=Array.from({length:L-2},(_,q)=>mk(3+q));
 const xMin=stages.at(-1).r-stages.at(-1).d;
 const Q=3n**BigInt(2*L);
 let weightNum=2n*Q, entropyDen=3n**BigInt(L), entropy=0n;
 for(const {j,r,d} of stages){
  weightNum+=(3n**BigInt(j)+2n)*Q/3n**BigInt(2*j);
  entropy+=BigInt(j)*entropyDen/3n**BigInt(j);
  for(const aN of [17n,32n]){
   const outer=j===3?2n*r:mk(j-1).r-mk(j-1).d;
   const outerDelta=j===3?d:mk(j-1).d;
   A(outer<=3n*r&&(j===3||outer>2n*r),"stage winner price exception or true bigger neighboring head");
   for(let x=r-d;x<=2n*r;x+=d){
    A(16n*d*xMin+aN*(x*x-x*xMin)>=0n,"boundary ray does not enrich real exact node");
    A(32n*d-aN*x<0n,"boundary read suppresses S≥c");
    if(x!==outer){
     const scoreSlopeTangent=2n*x,scoreSlopeOuter=2n*outer;
     A(scoreSlopeOuter>scoreSlopeTangent,"outer tangent wins strictly below its own S");
     A(32n*x*(d-outerDelta)+aN*(2n*x*outer-x*x-outer*outer)<=0n,"outer tangent wins at its genuine own score");
    }
    checks.boundaryAndWinnerChecks++;
   }
  }
 }
 A(2n*weightNum<=5n*Q&&36n*entropy<=7n*entropyDen,"uniform weighted price and log budget");
 A(4n*(3n*weightNum*weightNum+2n*weightNum*Q)<=95n*Q*Q,"exact 2-row priced Gram");
 checks.priceCeilings++;
}
for(const aN of [17n,32n]){
 const nodes=[];
 for(let j=3;j<=5;j++){const {r,d}=mk(j);for(let x=r-d;x<=2n*r;x+=d)nodes.push([x,d]);}
 for(const [x,dx] of nodes)for(const [y,dy] of nodes){
  A(32n*y*(dx-dy)+aN*(x-y)*(x-y)>=0n,"genuine all-node cross-stage convex tangent support");
  checks.tangentNodeComparisons++;
 }
}
console.log(JSON.stringify(checks,null,2));
