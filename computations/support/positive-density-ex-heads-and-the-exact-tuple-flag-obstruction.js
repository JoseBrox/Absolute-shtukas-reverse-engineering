"use strict";
const A=(ok,why)=>{if(!ok)throw Error(why);};
const pow=e=>3n**BigInt(e), abs=x=>x<0n?-x:x;
const receipt={cofinalBaseMeshes:0,manyScaleBatches:0,nativeParentAndNeighborAddresses:0,physicalGuardChecks:0,
  parentNeighborPhaseComparisons:0,compatibleForcedPhases:0,postForceAntichainChecks:0,
  lowerPhaseGridComparisons:0,lowerPhaseCrossings:0,adjacentRatioThreeComparisons:0,
  holeIntervals:0,holeDisjointnessChecks:0,strictNativeHoleMembershipChecks:0};
for(let k=3;k<=9;k++){
  const n0=9n*pow(2*k+1);
  receipt.cofinalBaseMeshes++;
  for(const J of [2,3,7,12]){
    const omega=4n*n0*pow(Math.max(2*J+1,9))*(2n**20n), R=16n*omega, lam=R/256n, eta=lam/32n;
    const a0=4n*R-3n*R/2n,b0=4n*R+3n*R/2n,e0=12n*R+R,f0=12n*R-R;
    const P=(s,theta)=>a0+s-theta, upper=(s,theta)=>b0+s+theta;
    const f=(s,theta)=>f0+s/16n+theta,e=(s,theta)=>e0-s/16n-theta;
    const D=omega/n0, s0=3n*omega/4n, mins=D/pow(2*(J-1)), eps=mins/3n;
    const X=a0+s0, T=n0*pow(2*(J-1)+1);
    const geom=(s,step,d,xi)=>{
      const theta=a0+s-d-xi, u=P(s-step,theta), v=P(s,theta);
      const tuple=[e(s,theta),-f(s,theta),u,-upper(s,theta)];
      const target=[e0-a0+xi-17n*s/16n+d,-f0-a0+xi-17n*s/16n+d,xi-step+d,xi-b0-a0-2n*s+d];
      A(tuple.every((x,j)=>x===target[j])&&v-u===step,"literal endpoint identity");
      return {tuple,theta,u,v};
    };
    const comparable=(x,y)=>x.every((z,j)=>z<=y[j])||x.every((z,j)=>z>=y[j]);
    const mesh=(s,step)=>A(s%step===0n&&s-step>5n*omega/9n&&s<omega,"original head and predecessor after both leaves");
    const phases=d=>Array.from({length:17},(_,j)=>BigInt(j)*d/16n);
    A(8n*omega<R&&lam<R/128n&&eta<lam/16n&&omega/T===eps&&n0%4n===3n,"original schedule and guards");
    receipt.manyScaleBatches++;
    const list=[];
    for(let j=0;j<J;j++){
      const delta=D/pow(2*j), s=s0+3n*delta/4n;
      mesh(s,delta);mesh(s+eps,eps);
      receipt.nativeParentAndNeighborAddresses+=2;
      list.push({s,delta});
      for(const d of [0n,delta/4n,delta/2n,delta]){
        for(const dN of [0n,eps/4n,eps/2n,eps]){
          for(const xi of [X-eta/32n,X,X+eta/32n]){
            const a=geom(s,delta,d,xi), b=geom(s+eps,eps,dN,xi);
            for(const z of [a,b]){
              A(abs(z.theta)<=eta/8n&&P(omega,z.theta)<upper(0n,z.theta)&&upper(5n*omega/9n,z.theta)<=upper(omega,z.theta)&&z.v<P(omega,z.theta),"actual common physical guard and full right anchor");
              A(e(s,z.theta)>f(s,z.theta)&&upper(s,z.theta)>z.v,"actual terminal and earlier primitive ordering");
              receipt.physicalGuardChecks++;
            }
          }
        }
      }
      for(const d of phases(delta))for(const dN of phases(eps)){
        const ca=geom(s,delta,d,X), nb=geom(s+eps,eps,dN,X);
        A([0,1,3].every(z=>ca.tuple[z]>nb.tuple[z]),"three strict nonalpha differences");
        if(comparable(ca.tuple,nb.tuple)){
          A(delta-d<=eps-dN&&delta-d<=eps,"ordinary phase forced by alpha");
          receipt.compatibleForcedPhases++;
        }
        receipt.parentNeighborPhaseComparisons++;
      }
    }
    for(let i=0;i<list.length;i++)for(let j=i+1;j<list.length;j++){
      const C=list[i],F=list[j],dd=C.delta-F.delta;
      A(C.s-F.s===3n*dd/4n&&dd>=8n*F.delta,"genuine cofinal knot");
      for(const a of [0n,eps/2n,eps])for(const b of [0n,eps/2n,eps]){
        const x=geom(C.s,C.delta,C.delta-a,X).tuple,y=geom(F.s,F.delta,F.delta-b,X).tuple;
        A(64n*(x[0]-y[0])===13n*dd+64n*(b-a)&&2n*(x[3]-y[3])===-dd+2n*(b-a),"exact terminal/right crossing margins");
        A(x[0]>y[0]&&x[3]<y[3]&&!comparable(x,y),"genuine forced-phase antichain");
        receipt.postForceAntichainChecks++;
      }
    }
    const coarse=s0+3n*D/4n;
    for(let j=1;j<=6;j++){
      const Q=pow(j),delta=D/Q;
      // Exact replay uses a common rescaled integral unit if this narrower grid was not an antichain level.
      if(D%delta!==0n)throw Error("nonintegral exact finer mesh");
      mesh(coarse,D);
      const C=geom(coarse,D,D,X).tuple;
      let cross=0;
      for(let d=-1n;d<=Q+1n;d++){
        const s=coarse-d*delta;mesh(s,delta);
        const F=geom(s,delta,delta,X).tuple;
        const expect=2n*d>Q-1n&&17n*d<16n*(Q-1n);
        if(!comparable(C,F))cross++;
        A((!comparable(C,F))===expect,"open crossed interval in actual finer grid");
        if(j===1){A(!expect,"consecutive triadic orders do not cross");receipt.adjacentRatioThreeComparisons++;}
        if(j===2)A(expect===(d===5n||d===6n||d===7n),"exact ratio-nine crossed addresses");
        receipt.lowerPhaseGridComparisons++;
      }
      receipt.lowerPhaseCrossings+=cross;
    }
    for(let i=0n;i<64n;i++){
      const s=coarse+i*D,lo=34n*s-32n*D,hi=34n*s-17n*D;
      mesh(s,D);
      A(hi-lo===15n*D&&34n*(s-D)<lo&&hi<34n*s,"actual predecessor cell and exact hole fraction");
      if(i){A(hi-34n*D<lo,"disjoint limiting holes on one true mesh");receipt.holeDisjointnessChecks++;}
      receipt.holeIntervals++;
      const fine=D/pow(6),C=geom(s,D,D,X).tuple;
      for(const b of [380n,420n,500n,620n,660n]){
        const t=s-b*fine;
        mesh(t,fine);
        A(lo<34n*t&&34n*t<hi&&!comparable(C,geom(t,fine,fine,X).tuple),"strict compact hole witnessed by actual fine grid");
        receipt.strictNativeHoleMembershipChecks++;
      }
    }
  }
}
console.log(JSON.stringify(receipt,null,2));
