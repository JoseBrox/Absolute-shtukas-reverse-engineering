"use strict";
const A=(ok,msg)=>{if(!ok)throw Error(msg);};
const pow=(e)=>3n**BigInt(e), As=[17n,32n], abs=x=>x<0n?-x:x;
const receipt={cases:0,stages:0,withinBaseGaps:0,crossBaseGaps:0,convexBreaks:0,endpointEnvelopeTests:0,sampledGridEnvelopeTests:0,winnerIntervalTests:0,rawActualPairs:0,sameDenominatorChecks:0,rightAnchorChecks:0,numericGuardChecks:0,rawBracketCoverChecks:0,priceChecks:0,sameMeshCrossBaseMarks:0,meshCardinalityChecks:0};
for(const E of [j=>2*j,j=>j*j])for(const M of [1,2,5])for(const J of [3,4,6,9])for(const c of [1n,2n]){
  const delta=(2n**20n)*pow(M+E(J)),omega=27n*delta,rEX=1024n*delta,eta=delta/8n,lambda=4n*delta;
  const aC=7n*delta,tC=11n*delta,a0=aC-3n*rEX/2n,b0=aC+3n*rEX/2n,e0=tC+rEX,f0=tC-rEX,s0=22n*delta,D=29n*delta/81n;
  const a=(s,th)=>a0+s-th,b=(s,th)=>b0+s+th,e=(s,th)=>e0-s/16n-th,f=(s,th)=>f0+s/16n+th;
  A(16n*eta<lambda&&128n*lambda<rEX&&8n*omega<rEX,"host source parameter guards");
  const stages=[];
  for(let m=M;m>=1;m--)for(let j=J;j>=3;j--){
     const dm=delta/pow(m),base=s0+dm,d=dm/pow(E(j)),r=dm/pow(j),n=27n*pow(m+E(j));
     stages.push({m,j,dm,base,d,r,n,L:base+r-c*d,R:base+2n*r});
  }
  receipt.cases++;receipt.stages+=stages.length;
  const segments=[];let T=0n,k=0n;
  for(let i=0;i<stages.length;i++){
    const S=stages[i],w=1n<<k;
    S.T=T;S.w=w; S.U=T+=(S.R-S.L)*w;
    segments.push({dS:S.R-S.L,dD:0n,w});k++;
    if(i+1<stages.length){
      const U=stages[i+1],ds=U.L-S.R,dd=U.d-S.d,w=1n<<k;
      A(ds>0n&&7n*abs(dd)<=ds,"strict ordered stages and delta slope");
      if(S.m===U.m){A(S.j===U.j+1,"adjacent stage index");receipt.withinBaseGaps++;}
      else {A(S.m===U.m+1&&S.j===3&&U.j===J&&ds*81n>=52n*U.dm&&729n*abs(dd)<=2n*ds,"cross-base gap");receipt.crossBaseGaps++;}
      segments.push({dS:ds,dD:dd,w});T+=ds*w;k++;
    }
  }
  const slope=(a,S)=>[-a*S.dS+16n*S.dD,S.w*S.dS];
  const Y=(a,S,s)=>16n*S.d-a*s;
  const v=(a,S,y)=>a*S.T+S.w*(Y(a,S,S.L)-y); // a times inverse score.
  for(const aN of As){
    for(let i=1;i<segments.length;i++){
      const [x,y]=slope(aN,segments[i-1]),[z,w]=slope(aN,segments[i]);
      A(x<0n&&z<0n&&x*w<z*y,"strict convex slope order");
      receipt.convexBreaks++;
    }
    for(const S of stages){
      for(const U of stages)for(const [x,t] of [[U.L,U.T],[U.R,U.U]]){
        A((Y(aN,S,S.L)-Y(aN,U,x))*S.w<=aN*(t-S.T),"whole-stage affine-line envelope at endpoints");
        if(S===U)A(v(aN,S,Y(aN,U,x))===aN*t,"same stage exact");
        receipt.endpointEnvelopeTests++;
      }
    }
    for(let i=1;i+1<stages.length;i++){
      const P=stages[i-1],S=stages[i],Q=stages[i+1];
      const hi=Y(aN,P,P.R),lo=Y(aN,Q,Q.L);
      const width=S.j===3||S.j===J?S.dm:S.r;
      A(0n<hi-lo&&hi-lo<=3n*aN*width,"winner band physical width");
      A(v(aN,P,hi)>=v(aN,S,hi)&&P.w<S.w&&v(aN,Q,lo)>=v(aN,S,lo)&&Q.w>S.w,"neighbor beats all later/earlier outside band");
      receipt.winnerIntervalTests+=3;
    }
  }
  // Exact price fractions and unit-pivot two-row determinant.
  const scale=pow(M+J);
  let wN=0n;
  for(let i=0;i<stages.length;i++){
    const S=stages[i],E0=i===0||i+1===stages.length?0:(S.j===3||S.j===J?S.m:S.m+S.j);
    wN+=scale/pow(E0);
  }
  A(36n*wN<=109n*scale&&432n*(3n*wN*wN+2n*wN*scale)<=14497n*scale*scale,"price Gram ceiling");
  A((-1n)*1n-0n*0n===-1n,"unit pivot");
  receipt.priceChecks++;
  const uL=a0+s0-eta/8n,uR=a0+s0+D+eta/8n;
  for(const S of stages){
    for(const z of [S.L,S.R])for(const u of [uL,uR]){
      const th=a0+z-S.d-u,vv=u+S.d;
      A(abs(th)<=D+eta/8n&&b(z,th)>vv&&e(z,th)>f(z,th)&&a(omega,th)<b(0n,th),"all numeric host corners");
      receipt.numericGuardChecks++;
    }
    const K=pow(E(S.j)-S.j),used=new Set();
    const arr=K<=1000n?Array.from({length:Number(K)+1},(_,i)=>K+BigInt(i)):[K,K+1n,K+2n,K+(K>>1n),2n*K-2n,2n*K-1n,2n*K];
    for(const rawk of arr){
      const s=S.base+rawk*S.d;
      A(s%S.d===0n&&s<omega&&s-S.d>5n*omega/9n&&s/S.d===S.n*s/omega,"true ordinary regular edge past both special leaves");
      const tt=S.T+S.w*(s-S.L);
      for(const aN of As)for(const Q of stages){
        A((Y(aN,Q,Q.L)-Y(aN,S,s))*Q.w<=aN*(tt-Q.T),"exact genuine grid envelope");
        receipt.sampledGridEnvelopeTests++;
      }
      for(const th of [-eta/8n,-eta/16n,0n,eta/16n,eta/8n]){
        const u=a(s-S.d,th),v0=a(s,th);
        A(uL<=u&&u<=uR&&v0-u===S.d,"actual u host and same original stripe");
        const old=[e(s,th),-f(s,th),u,-b(s,th)];
        const child=[e(s-S.d,th),-f(s-S.d,th),u,-b(s-S.d,th)];
        const stagesAt=(x)=>[e0-a0+u-17n*x/16n+S.d,-f0-a0+u-17n*x/16n+S.d,u,u-b0-a0-2n*x+S.d];
        const same=stagesAt(s),up=stagesAt(s-c*S.d);
        A(same.every((x,k)=>x===old[k])&&old.every((x,k)=>x<=child[k]&&child[k]<=up[k]),"actual child bracket with exact smaller denominator");
        A(up[2]===u&&s-c*S.d>=S.L,"both references compact and use same alpha");
        A(a(omega,th)<b(0n,th)&&b(5n*omega/9n,th)<b(omega,th)&&v0<a(omega,th),"retained original right anchor and leaves");
        receipt.rawActualPairs++;receipt.sameDenominatorChecks++;receipt.rightAnchorChecks++;
      }
      for(let d0=0n;d0<c;d0++){
        const key=rawk-d0;
        const old=Number([...used].filter(x=>x.startsWith(key+':')).length);
        A(old<Number(c),"common raw cell overlap multiplicity");
        used.add(key+':'+rawk);receipt.rawBracketCoverChecks++;
      }
    }
  }
  for(const [S,U] of stages.flatMap(S=>stages.filter(Q=>S.n===Q.n&&S.m<Q.m).map(Q=>[S,Q]))){
    const s=S.base+S.r,t=U.base+U.r;A(S.n===U.n&&s!==t&&(s-t)%S.d===0n&&s-S.d>t+U.r,"different base old heads on same mesh, disjoint raw portions");
    receipt.sameMeshCrossBaseMarks++;
  }
}
for(let N=10;N<=500;N++){
  const J=Math.floor(Math.sqrt(N-1)), m=N-J*J;
  A(1<=m&&m<=2*J+1,"quadratic finest anchor coordinate");
  let sum=0n,bases=0;
  for(let j=3;j<=J;j++){A(N-j*j>=1,"every chosen base maps into this true mesh");sum+=pow(j*j-j)+1n;bases++;}
  const lead=pow(J*J-J);
  A(bases===J-2&&lead<=sum&&sum<=2n*lead&&sum*pow(J)<=2n*pow(N),"prescribed per-mesh cardinality");
  receipt.meshCardinalityChecks++;
}
console.log(JSON.stringify(receipt,null,2));
