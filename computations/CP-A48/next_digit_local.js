// Independent exact replay of IR16/IR17 odd phase and mask computation.
// Inputs: IR79, 328e472550620b4750ca10b53ce7845e4556503f.
function nextDigitLocal() {
  const assert=(b,s)=>{if(!b)throw Error(s||"assertion failed")};
  const mod=(a,m)=>(a%m+m)%m;
  function pow(a,n,m){a=mod(a,m);let r=1;while(n>0){if(n%2)r=r*a%m;a=a*a%m;n=Math.floor(n/2)}return r}
  function inv(a,m){let x=mod(a,m),y=m,u=1,v=0;while(y){let q=Math.floor(x/y);[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}assert(x===1,"inverse");return mod(u,m)}
  const det=g=>g[0]*g[3]-g[1]*g[2],mm=(g,h,m)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,m));
  function mi(g,m){return [g[3],-g[1],-g[2],g[0]].map(x=>mod(x*inv(det(g),m),m))}
  function* group(m){for(let a=1;a<m;a+=2)for(let b=0;b<m;b+=2)for(let c=0;c<m;c+=2)for(let d=1;d<m;d+=4)yield[a,b,c,d]}
  const gens=[[1,0,2,1],[31,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1]], ct=g=>+(mod(det(g),8)===3||mod(det(g),8)===5);
  const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), mul=(A,B,m)=>A.map(r=>B[0].map((_,j)=>mod(dot(r,B.map(v=>v[j])),m)));
  function dual(g,m){const [a,b,c,d]=mi(g,m);return Array.from({length:5},(_,j)=>{let r=[1];for(let i=0;i<4;i++){let x=i<4-j?a:b,y=i<4-j?c:d,rr=Array(r.length+1).fill(0);r.forEach((v,k)=>{rr[k]=mod(rr[k]+x*v,m);rr[k+1]=mod(rr[k+1]+y*v,m)});r=rr}return r})}
  const rows=[[1,0,0,0,0],[0,0,0,0,1],[1,4,6,4,1],[0,4,0,0,0],[0,0,0,4,0]];
  // F_{2857^2}, encoded by a+2857*b for a+b sqrt(5).
  const p0=2857, enc=(a,b=0)=>mod(a,p0)+p0*mod(b,p0), dec=x=>[x%p0,Math.floor(x/p0)], plus=(x,y)=>{let[a,b]=dec(x),[c,d]=dec(y);return enc(a+c,b+d)}, neg=x=>{let[a,b]=dec(x);return enc(-a,-b)}, sub=(x,y)=>plus(x,neg(y)), times=(x,y)=>{let[a,b]=dec(x),[c,d]=dec(y);return enc(a*c+5*b*d,a*d+b*c)}, sq=x=>times(x,x);
  function fp(x,n){if(n<0)return fp(fp(x,p0*p0-2),-n);let r=1;while(n){if(n%2)r=times(r,x);x=sq(x);n=Math.floor(n/2)}return r}
  const div=(x,y)=>{assert(y!==0);return times(x,fp(y,p0*p0-2))}, prod=(...xs)=>xs.reduce(times,1);
  const lam=div(96,215),mu=sub(1,lam),zeta=1133,ii=896;
  assert(pow(5,(p0-1)/2,p0)===p0-1&&sq(zeta)===ii&&sq(ii)===p0-1);
  function add(P,Q){if(!P)return Q;if(!Q)return P;let[x,y]=P,[u,v]=Q;if(x===u&&plus(y,v)===0)return null;let s=x===u?div(plus(sub(prod(3,x,x),prod(2,plus(1,lam),x)),lam),prod(2,y)):div(sub(v,y),sub(u,x));let X=sub(sub(plus(sq(s),plus(1,lam)),x),u);return[X,sub(times(s,sub(x,X)),y)]}
  const A16=[enc(2721,503),enc(505,762)],B16=[enc(2112,735),enc(533,2118)],dbl=P=>add(P,P),eq=(a,b)=>String(a)===String(b);
  assert(eq(dbl(A16),[231,2726])&&eq(dbl(B16),[262,2508]));
  function multiples(P){let r=[null];for(let k=1;k<16;k++)r.push(add(r[k-1],P));assert(add(r[15],P)===null);return r}
  const aa=multiples(A16),bb=multiples(B16),point=(a,b)=>add(aa[mod(a,16)],bb[mod(b,16)]);
  const f0=P=>div(sub(sq(P[0]),lam),prod(2,P[1])),f1=P=>div(sub(sq(sub(P[0],1)),mu),prod(2,P[1]));
  function roots(P,Q,z){
    let A=dbl(P),B=dbl(Q),r=dbl(A)[0],s=sub(dbl(B)[0],1),i=sq(z),sqrt2=plus(z,fp(z,-1)),x=f0(A),y=f1(B);
    assert(sq(r)===lam&&sq(s)===mu&&sq(sqrt2)===2);
    function chain(a8,a16,a1,b1,u){assert(sq(a8)===b1&&plus(prod(2,a8),a1)===fp(plus(1,u),4));let v=div(sub(plus(plus(a16,a1),div(b1,a16)),fp(plus(1,u),4)),prod(2,sq(plus(1,u))));assert(sq(v)===prod(2,u,plus(1,sq(u))));return v}
    const ax=P=>div(sq(plus(neg(P[0]),r)),neg(P[0])), bx=P=>{let X=sub(P[0],1);return div(sq(sub(X,s)),X)};
    let u=neg(times(i,x)), v=chain(ax(A),ax(P),sub(plus(1,sq(r)),times(6,r)),neg(prod(4,r,sq(sub(1,r)))),u);
    let L=div(prod(fp(z,3),sqrt2,i,f1(A)),v);
    assert(div(bx(B),prod(2,plus(1,s)))===y);
    let w=chain(bx(B),bx(Q),plus(plus(1,sq(s)),times(6,s)),prod(4,s,sq(plus(1,s))),y), M=div(w,times(sqrt2,f0(B)));
    let h=times(i,f1(A)), hp=div(sq(y),h), xi=fp(L,-1);
    let fl=div(sub(sq(sub(P[0],lam)),times(lam,sub(lam,1))),times(2,P[1]));
    let W=div(prod(y,z,sub(plus(1,x),h),plus(1,times(i,x)),fl),prod(sqrt2,xi,sub(1,h),h,hp));
    assert(sq(L)===fp(x,-1)&&fp(L,8)===fp(lam,-1)&&sq(M)===y&&fp(M,8)===mu);
    assert(sq(W)===prod(hp,plus(1,x),plus(1,times(i,x))));
    return {L,M,h,hp,W,x,y,xi,r,s}
  }
  const base=roots(A16,B16,zeta),logs8=new Map(Array.from({length:8},(_,k)=>[fp(zeta,k),k])),logs4=new Map(Array.from({length:4},(_,k)=>[fp(ii,k),k])), phases=new Map;
  let defectChecks=0;
  for(let g of group(16)){
    let [a,b,c,d]=g,chi=mod(det(g),8),R=roots(point(a,c),point(b,d),fp(zeta,chi)),l=logs8.get(div(R.L,base.L)),m=logs8.get(div(R.M,base.M)),j=mod((d-1)/4+ct(g),2),A=c/2%2,B=b/2%2,C=mod((det(g)-1)/2,2),a0=mod((a*a-1)/8,2),u=mod(-l,4);
    assert(Number.isInteger(l)&&Number.isInteger(m));
    assert(div(A?R.hp:R.h,base.h)===(j?p0-1:1),"transfer sign");
    let divisor=prod(fp(base.W,chi),fp(base.y,-chi*u));
    for(let k=0;k<4;k++)divisor=times(divisor,fp(sub(1,prod(fp(ii,k),base.x)),-Math.floor(chi*(k-u)/4)));
    let S=mod(chi*logs4.get(div(R.W,divisor))+u*m,4);
    assert(S%2===mod(j+B,2),"S parity");
    assert(mod(a*b/2-det(g)*m-4*a0,8)===0);
    let Lg=mod(((d-b)*(a-c)**3-1)/2,8);
    assert(mod(Lg-det(g)*(-3*(det(g)-1)/2-l-m)-4*(a0+(l-A)/2+C),8)===0);
    const D=dual(g,64),P=mul(rows,D,64);
    for(let [jh,th,mh] of [[1,0,0],[0,1,0],[0,0,1]]){
      const bh=mh%2,Y=[0,4*jh,4*jh,mh+4*th,4*bh],expected=[32*A*bh,-4*b*a**3*(mh+4*th)+32*B*jh,8*Lg*mh+32*mod(C+A+B,2)*(jh+th),4*(4*(det(g)-1)*jh+8*A*jh-4*det(g)*A*mh),4*((det(g)-1)*(mh+4*th)+8*(a0*bh+B*jh+A*bh))];
      for(let k=0;k<5;k++){assert(mod(dot(P[k],Y)-dot(rows[k],Y)-expected[k],64)===0,"defect");defectChecks++}
    }
    phases.set(String(g),{l,m,j,S});
  }
  const phase=g=>phases.get(String(g.map(x=>mod(x,16))));
  for(let g of group(16))for(let h of gens){let x=phase(g),y=phase(h),z=phase(mm(g,h,16));assert(mod(z.S-x.S-y.S+det(g)*x.l*y.m,4)===0,"Steinberg law")}
  assert(eq(gens.map(g=>phase(g).S),[0,0,1,0,3]));
  // Check all mod-32 matrices against the closed A45 reference recurrence.
  function low(g){let {m,j,S}=phase(g),B=g[1]/2%2;return [0,-4*m*m,8*((3*m*m-m)/2+3*S+2*j-2*B),-16*j,4*m].map(x=>mod(x,32))}
  function ref(g){let {m,j}=phase(g),B=g[1]/2%2;return [0,mod(-4*m*m-16*B,32),mod(low(g)[2]-16*ct(g),32),mod(-16*j-16*ct(g),32),mod(4*m-16*ct(g),32)]}
  // The fifth component includes chi15=chi30+chi2, with chi30 set zero.
  let edgeCount=0;
  for(let g of group(32)){let D=dual(g,32),def=mul(rows,D,32).map((r,i)=>mod(r[3]-rows[i][3],32));for(let h of gens){let a=ref(g),b=ref(h),c=ref(mm(g,h,32));assert(c.every((x,i)=>mod(x-a[i]-b[i]-def[i]*(h[1]/2%4),32)===0),"old projection law");edgeCount++}}
  for(let [i,g] of gens.entries()){
    let a=ref(g),B=g[1]/2%2,r0=mod(Math.floor(g[1]/4)+(g[3]-1)/4,2);
    let expected=[0,12*B,8*mod(r0+ct(g),2)+16*(i===3?1:0),16*(i===3?1:0),4*(g[1]/2%4)+16*(i===3?1:0)];
    assert(a.every((x,k)=>mod(x-expected[k],32)===0),"A45 generator");
  }
  // Rational cusp valuations; exact rational numerator/denominator arithmetic.
  const cusps={3:[96,3440],5:[215,1536],7:[119,3440],17:[119,3440],43:[215,1536]};
  function vu(a,b,p){let v=0;while(a%p===0){a/=p;v++}while(b%p===0){b/=p;v--}return[v,mod(a*inv(b,p),p)]}
  const resg=p=>{for(let g=2;g<p;g++)if(new Set(Array.from({length:p-1},(_,k)=>pow(g,k,p))).size===p-1)return g;throw Error("primitive root")};
  function lc(a,b,p){if(!p)return[+(a*b<0)];let[v,u]=vu(a,b,p),[_,c]=vu(...cusps[p],p);return[+(pow(mod(u*pow(inv(c,p),mod(v,p-1),p),p),(p-1)/2,p)===p-1),mod(v,2)]}
  function hil2(a,b){let v=0,w=0;while(a%2===0){a/=2;v++}while(b%2===0){b/=2;w++}return mod((a-1)/2*((b-1)/2)+v*(b*b-1)/8+w*(a*a-1)/8,2)}
  const masks={3:[10,11],5:[12,4],7:[6,4],17:[6,0],43:[11,11],0:[2]},primes=[3,5,7,17,43,0],U=[-1,2,3,5,7,17,43];
  for(let i=0;i<5;i++)for(let u of U){assert(mod(primes.reduce((t,p)=>t+dot(lc(u,1,p),masks[p].map(x=>(x>>i)&1)),0),2)===hil2(u,[-10,1,-5,10,1][i]),"mask");}
  // Exact diagonalization over Z/1024, with transformed RHS and inverse column operation.
  function solve(A,b,M){A=A.map(r=>r.map(x=>mod(x,M)));b=b.map(x=>mod(x,M));let n=A[0].length,R=eye(n),r=0;
    for(;r<Math.min(n,A.length);r++){let q=-1,z=-1,d=M;for(let i=r;i<A.length;i++)for(let j=r;j<n;j++){let v=A[i][j],s=v&-v;if(v&&s<d){q=i;z=j;d=s}}if(q<0)break;
      [A[q],A[r]]=[A[r],A[q]];[b[q],b[r]]=[b[r],b[q]];
      for(let X of A)[X[z],X[r]]=[X[r],X[z]];for(let X of R)[X[z],X[r]]=[X[r],X[z]];
      let t=inv(A[r][r]/d,M);A[r]=A[r].map(x=>mod(x*t,M));b[r]=mod(b[r]*t,M);
      for(let i=r+1;i<A.length;i++){let t=A[i][r]/d;assert(Number.isInteger(t));A[i]=A[i].map((x,j)=>mod(x-t*A[r][j],M));b[i]=mod(b[i]-t*b[r],M)}
      for(let j=r+1;j<n;j++){let t=A[r][j]/d;for(let i=0;i<A.length;i++)A[i][j]=mod(A[i][j]-t*A[i][r],M);for(let i=0;i<n;i++)R[i][j]=mod(R[i][j]-t*R[i][r],M)}
    }
    if(b.slice(r).some(x=>x))return null;let x=Array(n).fill(0);for(let i=0;i<r;i++){if(b[i]%A[i][i])return null;x[i]=b[i]/A[i][i]}return R.map(row=>mod(dot(row,x),M));
  }
  function frame(p,s){if(!p)return [[1023,0,0,1]];let B=p===3?[0,1,1,0]:p===5||p===43?[0,1,1,-1]:[1,0,0,1];B=mm(B,[1,0,0,s],1024);return [[p,0,0,1],[1,2,0,1]].map(g=>{g=mm(mm(mi(B,1024),g,1024),B,1024);return g[3]%4===1?g:g.map(x=>mod(-x,1024))})}
  function localSystem(p,s){let gs=frame(p,s),n=5*gs.length,A=[],rhs=[];
    if(p){let F=dual(gs[0],1024),I=dual(gs[1],1024),T=eye(5),S=eye(5).map(r=>r.map(()=>0));for(let k=0;k<p;k++){S=S.map((r,i)=>r.map((v,j)=>mod(v+T[i][j],1024)));T=mul(T,I,1024)}A=eye(5).map((r,i)=>r.map((v,j)=>v-T[i][j]).concat(F[i].map((v,j)=>v-S[i][j])))}else{let D=dual(gs[0],1024);A=eye(5).map((r,i)=>r.map((v,j)=>v+D[i][j]))}
    rhs=[0,0,0,0,0];let homogeneous=rhs.slice();
    for(let i=0;i<gs.length;i++){let g=gs[i],{m,j}=phase(g),B=g[1]/2%2,t=lc(30,1,p)[i],Y=[0,4*j,4*j,m+4*t,4*B],P=low(g);P[4]=mod(P[4]+16*t,32);
      for(let [block,target,factor] of [[eye(5),Y,128],[rows,P,32]])for(let k=0;k<5;k++){let row=Array(n).fill(0);block[k].forEach((v,z)=>row[i*5+z]=factor*v);A.push(row);rhs.push(mod(factor*target[k],1024))}
    }
    let sol=solve(A,rhs,1024);assert(sol&&A.every((r,i)=>mod(dot(r,sol)-rhs[i],1024)===0),"local lift");
    let readings=gs.map((g,i)=>rows.map(r=>mod(dot(r,sol.slice(5*i,5*i+5)),64)));
    // A masked functional annihilates the kernel iff its row lies in row span mod 1024.
    let f=gs.flatMap((g,i)=>Array.from({length:5},(_,j)=>16*rows.reduce((z,r,k)=>z+((masks[p][i]>>k)&1)*r[j],0)));
    let transpose=Array.from({length:n},(_,j)=>A.map(r=>r[j])),cert=solve(transpose,f,1024);
    assert(cert&&transpose.every((r,i)=>mod(dot(r,cert)-f[i],1024)===0),"row annihilation");
    return {gs,readings};
  }
  // Tame monomials use a common denominator 128. All unit arithmetic is exact.
  const scale=128,one=[0,0], tm=(...x)=>[x.reduce((s,a)=>s+a[0],0),x.reduce((s,a)=>s+a[1],0)],tp=(a,n)=>a.map(v=>v*n),td=(a,b)=>tm(a,tp(b,-1));
  function tame(p){
    let N=p*p-1,G=resg(p),Glog=new Map(Array.from({length:p-1},(_,j)=>[pow(G,j,p),j])),ns=Array.from({length:p-2},(_,i)=>i+2).find(n=>pow(n,(p-1)/2,p)===p-1);
    const e=(a,b=0)=>mod(a,p)+p*mod(b,p),un=x=>[x%p,Math.floor(x/p)],m2=(x,y)=>{let[a,b]=un(x),[c,d]=un(y);return e(a*c+ns*b*d,a*d+b*c)};
    function p2(x,n){let r=1;n=mod(n,N);while(n){if(n%2)r=m2(r,x);x=m2(x,x);n=Math.floor(n/2)}return r}
    let H=0,Hlog;for(let x=1;x<p*p;x++){if(p2(x,p+1)!==G)continue;let map=new Map(Array.from({length:N},(_,i)=>[p2(x,i),i]));if(map.size===N){H=x;Hlog=map;break}}assert(H);
    let two=N&-N,odd=Number((BigInt(p)**16n-1n)/BigInt(two*8)%BigInt(8*N));
    const u=l=>[0,l*scale],rat=(a,b=1)=>{let[v,c]=vu(a,b,p),[_,z]=vu(...cusps[p],p);return[v*scale,Glog.get(mod(c*pow(inv(z,p),mod(v,p-1),p),p))*(p+1)*scale]}, minus=x=>tm(x,u(N/2)),zeta=(k,o)=>u(N*inv(o,k)/k),equal=(a,b,n=N)=>a[0]===b[0]&&mod(a[1]-b[1],n*scale)===0;
    function plus(a,b){if(a[0]!==b[0])return a[0]<b[0]?a:b;assert(a[1]%scale===0&&b[1]%scale===0,"fractional add");let[x,y]=un(p2(H,a[1]/scale)),[z,w]=un(p2(H,b[1]/scale)),l=Hlog.get(e(x+z,y+w));return l===undefined?null:[a[0],l*scale]}
    const sqrt2=o=>plus(zeta(8,o),tp(zeta(8,o),-1)), action=(a,i)=>[a[0],i===0?p*a[1]:a[1]+N*a[0]];
    function offset(a,b,k,o){assert(a[0]===b[0]);let v=(a[1]-b[1])*k/(two*scale);assert(Number.isInteger(v),"nonintegral phase "+[p,a,b,k,o,v]);return mod(v*inv(N/two,k)*o,k)}
    const kappa=(a,k,i,o)=>offset(action(a,i),a,k,o);
    const Fone=Array(16).fill(0);Fone[0]=1;const Fx=Array(16).fill(0);Fx[1]=1;
    function fm(a,b){let c=Array(31).fill(0);for(let i=0;i<16;i++)if(a[i])for(let j=0;j<16;j++)c[i+j]+=a[i]*b[j];for(let i=30;i>=16;i--){let x=mod(c[i],p);c[i-8]+=2*(H%p)*x;c[i-16]-=G*x}return c.slice(0,16).map(x=>mod(x,p))}
    function ff(a,n){let r=Fone;while(n){if(n%2)r=fm(r,a);a=fm(a,a);n=Math.floor(n/2)}return r}
    // Project the whole finite-field unit to its two-primary component with the full odd exponent.
    const bigOdd=(BigInt(p)**16n-1n)/BigInt(8*two);
    function fbig(a,n){let r=Fone;while(n){if(n&1n)r=fm(r,a);a=fm(a,a);n>>=1n}return r}
    let logs16=new Map(Array.from({length:8*two},(_,i)=>[String(ff(Fx,mod(i*odd,8*N))),i*scale/8]));
    assert(logs16.size===8*two);
    const cache=new Map;
    function oneMinus(a,b){if(a[0]<0)return minus(a);if(a[0]>0)return one;let k=mod(8*a[1]/scale,8*N);assert(Number.isInteger(k));if(k===0)return td(b,rat(8));if(!cache.has(k)){let x=ff(Fx,k),y=x.map((v,i)=>mod(Fone[i]-v,p));let l=logs16.get(String(fbig(y,bigOdd)));assert(l!==undefined,"unit log");cache.set(k,[0,l])}return cache.get(k)}
    function stein(a,b,i,o){let A=kappa(a,8,i,o),B=kappa(b,8,i,o),chi=i===0?p%8:1;let roots=Array.from({length:8},(_,j)=>tp(oneMinus(tm(a,tp(zeta(8,o),j)),tp(b,8)),1/8));roots[0]=td(b,tm(...roots.slice(1)));let t=roots.map((x,j)=>offset(action(x,i),roots[mod(chi*j+A,8)],8,o));assert(mod(t.reduce((a,b)=>a+b),8)===B);return mod(chi*t.reduce((a,b,j)=>a+b*j,0)+A*B,8)}
    function lead(s,o,hs=1,ms=1){if(p===3)return {r:null,s:one,xi:null,M:rat(ms),h:rat(hs)};
      let r,sq,w,i=zeta(4,o),z=zeta(8,o);
      if(p===7||p===17){r=rat(-1);sq=tm(rat(4),[scale/2,0]);w=rat(equal(sqrt2(o),sqrt2(1))?-1:1)}else{r=tm(rat(-1,4),[-scale/2,0]);sq=tm(rat(1,4),[-scale/2,N*scale/4]);w=td(tm(rat(-1),[-scale/8,0]),sqrt2(o))}
      let xi=td(w,tp(z,3)),x=tp(xi,2),sg=s===1?1:-1,M,h;
      if(p===7||p===17){h=tm(i,x,sqrt2(1));M=td(tm(rat(2*sg),[scale/8,0]),sqrt2(o))}
      else{h=tm(i,x);let y=tm(rat(-sg),x,tp(zeta(8,1),-1)),X=tm(rat(-1,4),tp(zeta(16,1),-s),[scale*(s/8-1),0]),main=s===1?X:td(tm(rat(4),tp(sq,3)),X);let V=td(main,tm(rat(2),tp(y,2)));M=td(V,tm(sqrt2(o),rat(sg),y));if(!equal(tp(M,2),y))return null}
      if(!equal(tp(M,4),sq))return null;return {r,s:sq,xi,M,h};
    }
    function norm(a,r,b,i,o){let z=plus(rat(a),r);if(!z)z=td(tp(b,2),plus(rat(a),minus(r)));let x=tp(z,1/2),y=td(b,x),sw=kappa(r,2,i,o);return offset(action(sw?y:x,i),x,2,o)}
    return {rat,plus,sqrt2,zeta,action,kappa,offset,stein,lead,norm};
  }

  const bit=(a,i)=>(a>>i)&1,par=x=>{let s=0;while(x){s^=1;x&=x-1}return s};
  const xorParity=(a,b)=>par(a&b),groupBits=(p,k)=>{let n=p?2:1,mask=0;for(let i=0;i<5;i++)for(let j=0;j<n;j++)if(lc(k[i],1,p)[j])mask|=1<<(5*j+i);return mask};
  function relation(gs,p,m){if(!p){let D=dual(gs[0],m);return eye(5).map((r,i)=>r.map((v,j)=>v+D[i][j]))}let F=dual(gs[0],m),I=dual(gs[1],m),T=eye(5),S=eye(5).map(r=>r.map(()=>0));for(let k=0;k<p;k++){S=S.map((r,i)=>r.map((v,j)=>mod(v+T[i][j],m)));T=mul(T,I,m)}return eye(5).map((r,i)=>r.map((v,j)=>v-T[i][j]).concat(F[i].map((v,j)=>v-S[i][j])))}
  function rho(g,m){return dual(mi(g,m),m).map((_,i,a)=>a.map(r=>mod(det(g)*r[i],m)))}
  let local=new Map,invariantExps={},dir=[1,10,6,15,1],witnesses={},count=0;
  for(let p of primes) {
    let n=p?2:1,patterns=[];
    for(let s of p?[1,3]:[1]){
      let gs=frame(p,s),A=relation(gs,p,128),rhs=[0,0,0,0,0];
      // Z locally at precision 128, project P_i Z modulo 8 to 4 times a bit.
      for(let j=0;j<n;j++)for(let r of rows){let a=Array(5*n).fill(0);r.forEach((v,k)=>a[j*5+k]=16*v);A.push(a)}
      let out=[];
      for(let x=0;x<2**(5*n);x++){let b=[...rhs,...Array.from({length:5*n},(_,i)=>64*bit(x,i))],v=solve(A,b,128);if(v){assert(A.every((r,i)=>mod(dot(r,v)-b[i],128)===0));out.push(x);if(x===groupBits(p,dir)){witnesses[p+"-"+s]=v}}count++}
      assert(out.length===(p?32:4),"homogeneous size "+p);patterns.push(out);
      // The exact exponent bound needed for local integral realization:
      // no primitive invariant modulo 32 in the primal coefficient.
      if(p){let A=gs.flatMap(g=>rho(g,32).map((r,i)=>r.map((x,j)=>mod(x-+(i===j),32)))),bad=[];
        for(let x=1;x<32;x++){let v=Array.from({length:5},(_,i)=>bit(x,i)),y=solve(A.map(r=>r.map(z=>2*z)),A.map(r=>-dot(r,v)),32);if(y)bad.push(x)}
        assert(!bad.length,"local H2 exponent");invariantExps[p+"-"+s]="divides 16";
      }
    }
    assert(patterns.every(x=>eq(x,patterns[0])));let K=patterns[0];assert(K.includes(groupBits(p,dir)));local.set(p,K);
  }
  // Recover all homogeneous global projection characters.
  function globalRow(p,mask){let z=0n;for(let k=0;k<5;k++)for(let i=0;i<7;i++){let b=0;for(let j=0;j<(p?2:1);j++)b^=bit(mask,5*j+k)*lc([-1,2,3,5,7,17,43][i],1,p)[j];if(b)z|=1n<<BigInt(7*k+i)}return z}
  const globalRows=[];for(let [p,K] of local){for(let a=1;a<2**(p?10:5);a++)if(K.every(x=>!par(a&x)))globalRows.push(globalRow(p,a))}
  function rref(A,n){let R=A.slice(),piv=[];for(let j=0,i=0;j<n;j++){let k=R.findIndex((x,t)=>t>=i&&((x>>BigInt(j))&1n));if(k<0)continue;[R[k],R[i]]=[R[i],R[k]];for(let l=0;l<R.length;l++)if(l!==i&&((R[l]>>BigInt(j))&1n))R[l]^=R[i];piv.push(j);i++}return{R:R.slice(0,piv.length),piv}}
  let {R,piv}=rref(globalRows,35),free=Array.from({length:35},(_,i)=>i).filter(i=>!piv.includes(i)),sols=[0n],basis=[];
  for(let j of free){let x=1n<<BigInt(j);for(let i=0;i<piv.length;i++)if((R[i]>>BigInt(j))&1n)x|=1n<<BigInt(piv[i]);basis.push(x);sols=sols.concat(sols.map(y=>y^x))}
  let residues=new Set(sols.map(x=>Number(x>>21n)));
  function squareMask(a){let x=0;if(a<0){x|=1;a=-a}for(let [i,p] of [2,3,5,7,17,43].entries())while(a%p===0){a/=p;x^=1<<(i+1)}assert(a===1);return x}
  let I5=[0];for(let [a,b] of [[1,-1190],[-34,1],[1,-714],[-510,1],[25585,1],[-1,1],[1290,25585],[1,-1],[1,1290]]){let x=squareMask(a)+(squareMask(b)<<7);I5=I5.concat(I5.map(y=>y^x))}
  assert(residues.size===512&&sols.length===512&&I5.every(x=>residues.has(x)));
  let dFunctional=0n,bFunctional=0n;
  for(let i=0;i<7;i++){let a=[-1,2,3,5,7,17,43][i];if(hil2(a,2))dFunctional|=1n<<BigInt(7+i);for(let [k,u] of [[0,-10],[2,-5],[3,10]])if(hil2(a,u))bFunctional|=1n<<BigInt(7*k+i)}
  const bigPar=x=>{let n=0;while(x){n^=1;x&=x-1n}return n};
  const vp23=squareMask(6);
  for(let x of sols){let r=Number(x>>21n);assert(bigPar(x&bFunctional)===0&&bigPar(x&dFunctional)===par((r^(r>>7))&vp23))}
  // Now find explicit affine offsets for d/4 using all four known reference slots
  // plus P3 with compatible 30 and 15 roots. At infinity retain all possibilities
  // compatible with the explicit formulas (overapproximation).
  let affineOffsets={},affineLabels={};
  for(let p of primes){let K=local.get(p),reps=new Set,labels={};function register(x,label){let v=Math.min(...K.map(h=>h^x));reps.add(v);(labels[v]??=[]).push(label)}
    if(!p){let {readings}=localSystem(p,1);let g=frame(p,1)[0];for(let m of [0,8])for(let J of [0,2])for(let S of [0])for(let q of [0,2])for(let h30 of [q/2]){
       let rr=[0,-4*m*m,8*((3*m*m-m)/2+3*S+2*J+4*h30),-16*J,4*m+16*q],x=0,ok=true;
       for(let i=0;i<5;i++){let z=readings[0][i]-rr[i];if(z%32){ok=false;break}x|=mod(z/32,2)<<i}if(ok)register(x,[m,J,S,q,h30])
     }}else{
      const T=tame(p);for(let s of [1,3]){let {gs,readings}=localSystem(p,s);
        for(let o=1;o<32;o+=2)for(let hs of (p===3?[1,-1]:[1]))for(let ms of (p===3?[1,-1]:[1]))for(let sqSign of [0,1]){
          let data=T.lead(s,o,hs,ms);if(!data)continue;let {r,s:sr,xi,M,h}=data,ht=tp(h,.5),hp=td(tp(M,2),ht),s15=tm(tp(T.rat(15),.5),T.rat(sqSign?-1:1)),s30=tm(T.sqrt2(o),s15),x=0,good=true;
          // At 3 the xi leading term has valuation 1/8; we need its exact phase
          // only modulo 8. Use the actual signed quartic congruences and retain
          // every eighth-root orientation compatible with both generators.
          let xis= p===3?Array.from({length:8},(_,k)=>tm(tp(T.rat(96,215),1/8),tp(T.zeta(8,o),k))):[xi];
          // At 3 r is determined by the chosen xi; y'= irrelevant here.
          for(let xi0 of xis){let r0=p===3?tp(xi0,4):r,x=0,good=true;
            for(let i=0;i<2;i++){let g=gs[i],A=g[2]/2%2,B=g[1]/2%2,{l,m:m0,j,S:S4}=phase(g),m=T.kappa(tp(M,.5),16,i,o),J=T.offset(T.action(A?hp:ht,i),ht,4,o);
              if(mod(T.kappa(xi0,8,i,o)+l,8)||mod(m-m0,8)||mod(J-j,2)){good=false;break}
              let h15=T.norm(160,tm(T.rat(215),sr),s15,i,o),z=tm(T.rat(215,4),T.zeta(4,o),r0,sr),h30=T.norm(6,z,tm(T.rat(5),s30),i,o),S=T.stein(xi0,M,i,o);
              if(S%4!==S4){good=false;break}
              let q=T.kappa(tp(s30,.5),4,i,o),rr=[32*j,-4*m*m+32*(j*B+j+ct(g)*B+h15),8*((3*m*m-m)/2+3*S+2*J-2*B+4*(j*B+j+h30)),-16*J,4*m+16*q+32*j*B];
              for(let k=0;k<5;k++){let d=readings[i][k]-rr[k];if(d%32){good=false;break}x|=mod(d/32,2)<<(5*i+k)}
            }
            if(good)register(x,[s,o,hs,ms,sqSign]);
          }
        }
      }
    }affineOffsets[p]=Array.from(reps).sort((a,b)=>a-b);affineLabels[p]=Object.fromEntries(Object.entries(labels).map(([v,l])=>[v,p?[...new Set(l.map(a=>a[0]*a[1]%16))].sort((a,b)=>a-b):l.length]));
  }
  // Linear affine global constraints can be combined without guessing individual
  // local signs. Enumerate the finite choices of affine cosets, retaining every
  // one that is consistent over rational squareclasses.
  let localRows={};for(let [p,K] of local){let masks=[];for(let a=1;a<2**(p?10:5);a++)if(K.every(x=>!par(a&x)))masks.push([a,globalRow(p,a)]);localRows[p]=masks}
  let affineSols=[],totalSystems=0,consistentSystems=0;
  function particular(A){let n=35,R=A.slice(),piv=[];for(let j=0,i=0;j<n;j++){let k=R.findIndex((x,t)=>t>=i&&((x>>BigInt(j))&1n));if(k<0)continue;[R[k],R[i]]=[R[i],R[k]];for(let l=0;l<R.length;l++)if(l!==i&&((R[l]>>BigInt(j))&1n))R[l]^=R[i];piv.push(j);i++}if(R.slice(piv.length).some(x=>x))return null;assert(piv.length===26);return piv.reduce((x,k,i)=>x|(((R[i]>>35n)&1n)<<BigInt(k)),0n)}
  function enumSys(i,A,choice){if(i===primes.length){totalSystems++;let [q3,q5,q7,q17,q43,qR]=choice;let L=affineLabels[5][q5][0];if(!affineLabels[43][q43].includes(L)||!affineLabels[3][q3].includes(L)||!affineLabels[7][q7].includes(mod(-L,16))||!affineLabels[17][q17].includes(mod(-L,16)))return;let x=particular(A);if(x===null)return;consistentSystems++;let odd=Number(x>>21n),canon=Math.min(...I5.map(v=>v^odd)),constant=bigPar(x&dFunctional)^par((odd^(odd>>7))&vp23);affineSols.push({canonicalOdd:canon,dOffset:constant,choices:choice,base:x.toString(16)});return}let p=primes[i];for(let b of affineOffsets[p])enumSys(i+1,A.concat(localRows[p].map(([a,r])=>r|(BigInt(par(a&b))<<35n))),choice.concat(b))}
  enumSys(0,[],[]);
  const affineSummary={};for(let a of affineSols){let k=a.canonicalOdd+","+a.dOffset;affineSummary[k]=(affineSummary[k]||0)+1}
  assert(eq(affineSummary,{"2308,0":2}));assert(2308===squareMask(3)+(squareMask(14)<<7));
  return {homogeneousPatternTests:count,localPatternSizes:Object.fromEntries([...local].map(([p,K])=>[p,K.length])),invariantExps,explicitDirection:dir,directionWitnesses:witnesses,globalRank:piv.length,globalDimension:free.length,oddResidualProjectionCount:residues.size,digitIdentityVerified:sols.length,affineOffsets,affineLabels,totalSystems,consistentSystems,affineSummary,affineSolutions:affineSols.slice(0,32)};
}
console.log(JSON.stringify(nextDigitLocal(),null,2));
