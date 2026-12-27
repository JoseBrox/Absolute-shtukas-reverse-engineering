const assert=(ok,msg)=>{if(!ok) throw Error(msg)};
const max=(x,y)=>x>y?x:y;
const p3=k=>3n**BigInt(k);
const valu=x=>{if(x===0n)return Infinity;let v=0;while(x%3n===0n){x/=3n;v++}return v};
const pick=(n,k,start=0)=>k===0?[[]]:Array.from({length:n-k-start+1},(_,i)=>i+start).flatMap(i=>pick(n,k-1,i+1).map(a=>[i,...a]));
const det=A=>A.length===0?1n:A[0].reduce((z,x,j)=>z+(j%2?-1n:1n)*x*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const sv=(A,d)=>{
  let old=0,out=[];
  for(let k=1;k<=Math.min(d,A.length);k++){
    let best=Infinity;
    for(const r of pick(d,k))for(const c of pick(A.length,k))best=Math.min(best,valu(det(r.map(i=>c.map(j=>A[j][i])))));
    if(best===Infinity)break;out.push(best-old);old=best;
  }
  return out;
};
const w=(v,j)=>v.reduce((r,x)=>r+max(0,j-x),0);
const total=v=>v.reduce((r,x)=>r+x,0);
let controls={paidLayers:0,capContractions:0,strictOwnToAmbient:0,fixedHullTails:0,rawFreshErrors:0,signedCancellation:0,nativeEdges:0,wholeRightChecks:0};
for(let u=0;u<=5;u++)for(let v=0;v<=5;v++){
  const r=[2n*p3(u),-3n*p3(v),p3(1),0n];
  const a=[p3(u+3),0n,0n,0n],b=[0n,p3(v+2),0n,0n],g=[p3(u),p3(v),0n,0n];
  const P=[a,b],Y=[a,b,g],X=[a,b,g,r],Xn=[a,b,g.map(x=>3n*x),r.map(x=>3n*x)],L=[a.map(x=>3n*x),b.map(x=>3n*x)];
  const C=[1n,-1n,1n,p3((u+v)%4)];
  const [sP,sY,sX,sXn,sL,sFX,sFXn,sFP]=[P,Y,X,Xn,L,[...X,C],[...Xn,C],[...P,C]].map(Q=>sv(Q,4));
  const jt=total(sP)-total(sY);
  for(let j=0;j<=16;j++){
    const clip=w(sX,j)-w(sY,j), dc=w(sX,j)-w(sP,j), df=w(sFX,j)-w(sFXn,j);
    assert(0<=clip && clip<=j && 0<=df && df<=w(sFX,j)-w(sFP,j) && w(sFX,j)-w(sFP,j)<=dc && dc<=j+jt,"directed ordinary cap");
    if(clip<j)controls.strictOwnToAmbient++;
    controls.capContractions++;
    assert(jt<=total(sP.map(a=>max(0,a-j)))+w(sY,j)-w(sP,j) && w(sY,j)-w(sP,j)<=w(sX,j)-w(sL,j),"fixed hull residual");controls.fixedHullTails++;
  }
}
for(let a=0;a<=7;a++)for(let b=a;b<=8;b++)for(let u=0;u<=8;u++)for(let h=1;h<=18;h++){
  const outer=sv([[2n*p3(u),3n*p3(u)],[3n*p3(a),6n*p3(a)]],2);
  const inner=sv([[2n*p3(u),3n*p3(u)],[3n*p3(b),6n*p3(b)]],2);
  assert(w(outer,h)-w(inner,h)===w([a],h-1)-w([b],h-1),"paid shift");controls.paidLayers++;
}
for(let a=0;a<=5;a++)for(let b=0;b<=5;b++)for(let c=0;c<=4;c++)for(let d=0;d<=4;d++){
 const A=[a,b],G=sv([[p3(a),0n,1n],[0n,p3(b),p3(c)],[0n,0n,p3(d)]],3);
 const As=[1],Gs=[1,d+2]; // ordinary floor is 3^(d+2) times the unit output.
 for(let n=1;n<=12;n++){
  const f=z=>total(z.map(t=>Math.min(n,t)));
  const fA=f(A),fG=f(G),fAs=f(As),fGs=f(Gs);
  for(let j=0;j<=n;j++){
   const h=j+1, va=sv([[p3(max(0,n-a))],[p3(c+max(0,n-b))],[p3(d)]],1);
   const v=w(va,j),trueCap=w([d],j),r=v-trueCap;
   const shift=fA-total(A.map(t=>Math.min(n-j,t)));
   assert(0<=r&&r<=shift&&n*shift<=j*fA,"raw N to j");controls.rawFreshErrors++;
   const qTrue=trueCap-w([d+2],j),qHigh=v-w([d+2],j);
   assert(0<=qTrue&&qTrue<=qHigh&&qHigh-qTrue===r,"ordinary floor contained correctly");
   const rhoNumerator=w(G,n)-w(A,n)-w(Gs,n)+w(As,n);
   const entireError=h*rhoNumerator-n*(qHigh-qTrue);
   assert(entireError===h*(-fG+fA+fGs-fAs)-n*r,"signed numerator types");
   assert(entireError>=-h*(fG+fAs)&&entireError<=h*(fA+fGs),"rank and kernel cancellation");controls.signedCancellation++;
  }
 }
}
for(let k=2;k<=6;k++)for(let q=k;q<=k+2;q++){
 const m=3n**BigInt(k),n=3n**BigInt(q),step=n/m,unit=65536n*n;
 const special1=4n*n/9n,special2=5n*n/9n;
 assert(special1%step===0n&&special2%step===0n,"real leaf addresses");
 for(let i=0n;i<n;i++){
  const u=(i/step)*step,v=u+step;
  assert(u<=i&&i+1n<=v,"original cofinal bracketing");
  for(let o=-2n;o<=2n;o++){
   const theta=o*8n*n,a=s=>-24n*unit+65536n*s-theta,b=s=>24n*unit+65536n*s+theta;
   const f=s=>-16n*unit+4096n*s+theta,e=s=>16n*unit-4096n*s-theta;
   assert(a(v)>=a(i+1n)&&b(u)<=b(i)&&f(u)<=f(i)&&e(u)>=e(i),"whole zero and terminal inequalities");
   controls.nativeEdges++;
  }
 }
 for(let o=-2n;o<=2n;o++){
   const theta=o*8n*n,a=s=>-24n*unit+65536n*s-theta,b=s=>24n*unit+65536n*s+theta;
   const f=s=>-16n*unit+4096n*s+theta,e=s=>16n*unit-4096n*s-theta;
   const fThin=-(unit/32n)+theta,eThin=unit/32n-theta; // λ=1/16, r=16, ω=1.
   assert(a(n)<b(0n)&&b(0n)<b(special2)&&b(special2)<b(n)&&f(n)<fThin&&fThin<eThin&&eThin<e(n),"whole B_R and genuine thin terminal");
   controls.wholeRightChecks++;
 }
}
console.log(JSON.stringify(controls,null,2));
