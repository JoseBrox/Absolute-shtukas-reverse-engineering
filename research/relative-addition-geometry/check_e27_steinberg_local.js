// CP-E27 local leading-coefficient evaluation of the CB106 Steinberg primitive on the actual A235 tame Artin arguments.
// Output conditional on compatible local root orientations; not a computation of d.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m||"check")},mod=(x,p)=>(x%p+p)%p;
 function gcd(a,b){if(a<0)a=-a;if(b<0)b=-b;while(b)[a,b]=[b,a%b];return a}
 function rat(a,b=1){let g=gcd(a,b);if(b<0)g=-g;return[a/g,b/g]}
 function parse(s){let [a,b="1"]=s.split("/");return rat(Number(a),Number(b))}
 function vp(a,p){let n=0;assert(a!==0,"zero");while(a%p===0){a/=p;n++}return[n,a]}
 function pow(a,n,p){let z=1;a=mod(a,p);while(n){if(n%2)z=z*a%p;a=a*a%p;n=Math.floor(n/2)}return z}
 function uval(x,p){let [a,u]=vp(x[0],p),[b,v]=vp(x[1],p);return[a-b,mod(u*pow(v,p-2,p),p)]}
 function hil(x,y,p){let [a,u]=uval(x,p),[b,v]=uval(y,p);return mod(a*b*(p-1)/2+b*+(pow(u,(p-1)/2,p)===p-1)+a*+(pow(v,(p-1)/2,p)===p-1),2)}
 const tab=[
 [2,-51170,-17,1,["128/1505","42/17"]],
 [2,-51170,17,129,["1/10","1505/1377","17/42"]],
 [2,51170,-17,301,["21/17","306/5","301/256"]],
 [2,51170,17,21,["8/17","28/243","96/215"]],
 [2,-357,-42,129,["1/10","128/1505","42/17"]],
 [2,-357,42,1,["1505/1377","17/42"]],
 [2,357,-42,21,["8/17","28/243","215/96"]],
 [2,357,42,301,["4/21","5/306","45/301"]],
 [3,-51170,-42,129,["1/10","243/28","18/17"]],
 [3,-51170,42,1,["16807/14620","17/42"]],
 [3,51170,-42,21,["9/8","243/215","8/17"]],
 [3,51170,42,301,["1/10","28/243","8/17"]],
 [3,-357,-17,1,["243/28","18/17"]],
 [3,-357,17,129,["1/10","16807/14620","17/42"]],
 [3,357,-17,301,["18","243/215","36/85"]],
 [3,357,17,21,["28/243","8/17"]]];
 const pairs=[...new Set(tab.flatMap(r=>r[4]))].sort();
 const mu=rat(119,215),rows=[],results=[];let evals=0,signchecks=0,fieldchecks=0;
 for(let [p,pi,v,k] of [[5,rat(215,1536),-1,-4],[7,rat(119,3440),1,1],[17,rat(119,3440),1,0],[43,rat(215,1536),-1,-60]]){
  // F_{p^4} = F_{p^2}[b]/(b^2-W), with F_{p^2}=F_p[a]/(a^2-G).
  let G=2;while(new Set(Array.from({length:p-1},(_,i)=>pow(G,i,p))).size<p-1)G++;
  const f=(a)=>[mod(a,p),0,0,0],zero=f(0),one=f(1),negone=f(-1);
  const eq=(x,y)=>x.every((a,i)=>a===y[i]),add=(x,y)=>x.map((a,i)=>mod(a+y[i],p)),neg=x=>x.map(a=>mod(-a,p));
  const m2=(x,y)=>[mod(x[0]*y[0]+G*x[1]*y[1],p),mod(x[0]*y[1]+x[1]*y[0],p)];
  const a2=(x,y)=>x.map((a,i)=>mod(a+y[i],p));
  function pw2(x,n){let z=[1,0];while(n){if(n%2)z=m2(z,x);x=m2(x,x);n=Math.floor(n/2)}return z}
  let W;outer:for(let i=0;i<p;i++)for(let j=0;j<p;j++)if(pw2([i,j],(p*p-1)/2).join()===(p-1)+",0"){W=[i,j];break outer}
  assert(W,"nonsquare in Fp2");
  function mul(x,y){let a=x.slice(0,2),b=x.slice(2),c=y.slice(0,2),d=y.slice(2);return a2(m2(a,c),m2(W,m2(b,d))).concat(a2(m2(a,d),m2(b,c)))}
  const size=p**4;
  function pw(x,n){let z=one;while(n){if(n%2)z=mul(z,x);x=mul(x,x);n=Math.floor(n/2)}return z}
  const inv=x=>{assert(!eq(x,zero),"field inverse");return pw(x,size-2)};
  const div=(x,y)=>mul(x,inv(y));const sign=x=>{assert(eq(x,one)||eq(x,negone),"not a sign "+p+" "+x);return +eq(x,negone)}
  // Tonelli–Shanks with the tower generator beta as nonsquare (norm -W is a nonsquare in Fp2).
  const non=[0,0,1,0];assert(eq(pw(non,(size-1)/2),negone),"tower nonsquare");
  let s=0,q=size-1;while(q%2===0){q/=2;s++}
  function sqrt(x){
   if(eq(x,zero))return zero;assert(eq(pw(x,(size-1)/2),one),"not square in Fp4");
   let c=pw(non,q),t=pw(x,q),r=pw(x,(q+1)/2),m=s;
   while(!eq(t,one)){let i=0,z=t;while(!eq(z,one)&&i<m){z=mul(z,z);i++}assert(i<m&&i>0,"Tonelli");let b=pw(c,2**(m-i-1));r=mul(r,b);c=mul(b,b);t=mul(t,c);m=i}
   assert(eq(mul(r,r),x),"sqrt verification");fieldchecks++;return r
  }
  let zeta=p%4===1?f(pow(G,(p-1)/4,p)):sqrt(negone);
  assert(eq(mul(zeta,zeta),negone),"zeta4");
  let [dpi,up]=uval(pi,p);assert(dpi===1,"uniformizer");
  function leading(x){let [n,u]=uval(x,p);return[n,f(mod(u*pow(up,mod(-n,p-1),p),p))]}
  const [vmu,umu]=leading(mu);assert(vmu===v,"mu valuation");let L=0;while(!eq(f(pow(G,L,p)),umu)&&L<p-1)L++;
  assert(L<p-1&&v*(p-1)/2-L===k,"A235 actual Artin");
  function act(c,e,zz){return pw(mul(c,pw(zz,mod(e*k,4))),p**mod(v,4))}
  for(let xstr of pairs){
   let x=parse(xstr),y=rat(x[1]-x[0],x[1]),[a,ux]=leading(x),[b,uy]=leading(y),R0=sqrt(ux),T0=sqrt(uy);
   let cx=hil(mu,x,p),cy=hil(mu,y,p),vals=[];
   for(let z of [0,1])for(let sr of [0,1])for(let st of [0,1]){
    let zz=z?neg(zeta):zeta,R=sr?neg(R0):R0,T=st?neg(T0):T0;
    assert(sign(div(act(R,2*a,zz),R))===cx&&sign(div(act(T,2*b,zz),T))===cy,"actual quadratic Artin values");
    // 2*nu is the exponent of w in the common fourth root of pi.
    let ew,U;
    if(b>0){ew=0;U=one}
    else if(b<0){ew=b;U=T}
    else if(eq(T,negone)){assert(a>0,"cancellation");ew=2*a;U=div(ux,f(2))}
    else{ew=0;U=add(one,T)}
    let root=sqrt(U),gW=act(root,ew,zz);
    if(cy)assert(2*ew===2*a,"conjugate valuations");
    let h=sign(cy?div(mul(gW,root),R):div(gW,root));
    // Sign of w itself does not change h.
    let root2=neg(root),gW2=act(root2,ew,zz);
    assert(h===sign(cy?div(mul(gW2,root2),R):div(gW2,root2)),"w-sign independence");
    vals.push(h);evals++;
   }
   for(let z=0;z<2;z++)for(let sr=0;sr<2;sr++)for(let st=0;st<2;st++){
    assert(vals[z*4+2*sr+st]===(vals[z*4]^(sr*cy)^(st*cx)),"root sign law");signchecks++
   }
   rows.push({p,x:xstr,chiX:cx,chiY:cy,valuationX:a,valuationY:b,rootResidues:{R:R0,T:T0},h00:vals[0],h00inverseZeta:vals[4],hByOrientation:vals});
  }
  results.push({p,G,W,zeta,L,v,k})
 }
 const candidates=tab.map(([caseid,alpha,beta,gamma,xs])=>{
  let signSensitive=0,insensitive=0,zetaSensitive=0;
  let constant={};
  for(let p of [5,7,17,43]){
   let a=rows.filter(r=>r.p===p&&xs.includes(r.x));
   signSensitive+=a.filter(r=>r.chiX||r.chiY).length;
   insensitive+=a.filter(r=>!r.chiX&&!r.chiY).length;
   zetaSensitive+=a.filter(r=>r.h00!==r.h00inverseZeta).length;
   constant[p]=a.filter(r=>!r.chiX&&!r.chiY).map(r=>[r.x,r.h00,r.h00inverseZeta])
  }
  return{case:caseid,alpha,beta,gamma,pairs:xs,signSensitive,insensitive,zetaSensitive,constant}
 });
 // For a fixed x,y, simultaneous global root sign changes cancel from sum over four places.
 for(let x of pairs){let a=rows.filter(r=>r.x===x);assert(a.reduce((s,r)=>s^r.chiX,0)===0&&a.reduce((s,r)=>s^r.chiY,0)===0,"four-place quadratic reciprocity")}
 return {distinctPairs:pairs.length,fieldchecks,evals,signchecks,places:results,rows,candidates};
}
console.log(JSON.stringify(run(),null,2));
