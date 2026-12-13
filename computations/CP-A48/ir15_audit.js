// Independent exact replay of IR16/IR17 odd phase and mask computation.
// Inputs: IR79, 328e472550620b4750ca10b53ce7845e4556503f.
function audit119() {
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
    function pPow(v,m){return v>=0?pow(p,v,m):pow(inv(p,m),-v,m)}
    function actWord(a,v,k){return [a[0],mod(pPow(v,N*scale)*mod(a[1]+N*k*a[0],N*scale),N*scale)]}
    function kw(a,n,v,k,o){return offset(actWord(a,v,k),a,n,o)}
    function sw(a,b,v,k,o){let A=kw(a,8,v,k,o),B=kw(b,8,v,k,o),chi=pPow(v,8);let roots=Array.from({length:8},(_,j)=>tp(oneMinus(tm(a,tp(zeta(8,o),j)),tp(b,8)),1/8));roots[0]=td(b,tm(...roots.slice(1)));let t=roots.map((x,j)=>offset(actWord(x,v,k),roots[mod(chi*j+A,8)],8,o));assert(mod(t.reduce((a,b)=>a+b),8)===B);return mod(chi*t.reduce((a,b,j)=>a+b*j,0)+A*B,8)}
    function pm(r,norm){let x=plus(one,r),y=plus(one,minus(r));assert(x||y);if(!x)x=td(norm,y);if(!y)y=td(norm,x);return [x,y]}
    function argument(r){let [a,b]=pm(r,rat(119,215)),[d,e]=pm(tm(rat(5,12),r),rat(119,129));return [b,tm(a,tp(td(e,d),10),tp(rat(5),-20))]}
    function word(m){let e=(p===5||p===43)?2:1,v=e*m[0]/scale,l=m[1]/((p+1)*scale);assert(Number.isInteger(v)&&Number.isInteger(l),"Artin word");return[v,e*(v*(p-1)/2-l)]}
    function markedLeads(o){let r,s,w;if(p===7||p===17){r=rat(-1);s=tm(rat(4),[scale/2,0]);w=rat(equal(sqrt2(o),sqrt2(1))?-1:1)}else{r=tm(rat(-1,4),[-scale/2,0]);s=tm(rat(1,4),[-scale/2,N*scale/4]);w=td(tm(rat(-1),[-scale/8,0]),sqrt2(o))}
      let L=td(tp(zeta(8,o),3),w);assert(equal(tp(r,2),rat(96,215))&&equal(tp(s,2),rat(119,215))&&equal(tp(L,8),rat(215,96)));return[r,s,L]}
    function exactOffset(x,a,b,n,o){let y=tp(rat(a,b),1/n);return Array.from({length:n},(_,i)=>i).find(i=>equal(x,tm(y,tp(zeta(n,o),i))))}
    return {N,rat,plus,sqrt2,zeta,action,kappa,offset,stein,lead,norm,equal,minus,kw,sw,argument,word,markedLeads,exactOffset,pPow};
  }

  const I=[1,0,0,1],tau=gens[0],zero5=()=>Array(5).fill(0);
  function rho(g,m){return dual(mi(g,m),m).map((_,i,a)=>a.map(r=>mod(det(g)*r[i],m)))}
  function diff(g,m){return rho(g,m).map((r,i)=>r.map((v,j)=>mod(v-+(i===j),m)))}
  function row(g,i,d,m){return diff(g,m*d)[i].map(x=>{assert(x%d===0);return x/d})}
  function mp(g,n){if(n<0)return mp(mi(g,1024),-n);let r=I;while(n){if(n%2)r=mm(r,g,1024);g=mm(g,g,1024);n=Math.floor(n/2)}return r}
  const addv=(a,b)=>a.map((x,i)=>x+b[i]),sc=(a,n)=>a.map(x=>n*x),invTau=mi(tau,1024);
  function rowTimes(r,A,m){return A[0].map((_,i)=>mod(dot(r,A.map(x=>x[i])),m))}
  const F2=[[-1,0,0],[5,1,0],[1,2,0],[1,0,1]];
  function frameAt(p,s){if(p!==2)return frame(p,s);let B=mm([0,1,1,0],[1,0,0,s],1024);return F2.map(([chi,a,b])=>{let g=mm(mm(mi(B,1024),[chi,2*(a+85*b),0,1],1024),B,1024);return g[3]%4===1?g:g.map(x=>mod(-x,1024))})}
  function tameLog(a,b,p){let [v,u]=vu(a,b,p),[_,c]=vu(...cusps[p],p),G=resg(p),h=mod(u*pow(inv(c,p),mod(v,p-1),p),p);let l=Array.from({length:p-1},(_,k)=>k).find(k=>pow(G,k,p)===h);assert(l!==undefined);return[l,v]}
  function dyad(a,b,g){let v=0;while(a%2===0){a/=2;v++}while(b%2===0){b/=2;v--}let u=mod(a*inv(b,128),128),e=+(u%4===3),l=Array.from({length:32},(_,i)=>i).find(i=>pow(5,i,128)===mod((e?-1:1)*u,128));return mod(e*(g[0]-1)/2+v*g[1]+l*g[2],32)}
  function rawK(p,pars){return p===2?F2.map(g=>pars.map(([a,b])=>dyad(a,b,g))):[0,1].map(i=>pars.map(([a,b])=>tameLog(a,b,p)[i]))}
  function rword(a,b,p){let [l,v]=tameLog(a,b,p);return[v,v*(p-1)/2-l]}
  function checkSolve(A,b,m){let x=solve(A,b,m);assert(x&&A.every((r,i)=>mod(dot(r,x)-b[i],m)===0),"local primitive");return x}
  function weightCheck(A,w,m){checkSolve(A[0].map((_,i)=>A.map(r=>r[i])),w,m)}
  function binaryTerm(gs,v,bet,i,word,m){let rows=gs.map(g=>row(g,i,2,m)),q=rows.map((r,j)=>mod(bet[j][i]-dot(r,v),m));assert(q.every(x=>x%(m/2)===0),"binary term");return[mod(dot(q,word),m),rows[0].map((_,k)=>-dot(rows.map(r=>r[k]),word))]}
  const BAS=[-1,2,3,5,7,17,43];
  function ev(n){return Array.from({length:7},(_,i)=>+(i===n))}
  function rv(a,b=1){let r=Array(7).fill(0);assert(a);r[0]=+(a*b<0);a=Math.abs(a);b=Math.abs(b);for(let i=1;i<7;i++){let p=BAS[i];while(a%p===0){a/=p;r[i]++}while(b%p===0){b/=p;r[i]--}}assert(a===1&&b===1,"rational unit");return r}
  const X119=[[1,4,2],[2,4,2],[2,6,2],[4,6,1]],S119=[[25,43,2],[28,43,1],[36,43,1],[17,20,-1]].map(([a,b,c])=>[c,rv(a,b),rv(b-a,b)]);
  let terms119=[...S119,...X119.flatMap(([i,j,c])=>[[c,ev(i),ev(j)],[c,ev(j),ev(i)]])];for(let i=0;i<7;i++)for(let j=0;j<7;j++)assert(mod(terms119.reduce((s,[c,a,b])=>s+c*a[i]*b[j],0)-rv(119,215)[i]*rv(540)[j],4)===0);
  const vjoin=(a,b)=>tm(...b.map((r,i)=>tp(r,a[i])));let tables={},offsets={};
  let checkN=0;for(let g of group(16)){let t3=row(g,3,2,128),t4=row(g,4,2,128),{m}=phase(g),chi=det(g);assert([16*t3[0],64*t3[2],32*t3[4],16*t4[0],64*t4[2],32*t4[4]-16*(chi-1)].every(x=>mod(x,128)===0));if(g[2]%4===0){let t=row(g,3,8,128);assert(16*t[0]%128===0&&mod(t[4]-chi*m,4)===0)}checkN++}
  for(let p of [2,3]){let raw=rawK(p,[[-119,1],[64715,1],[540,1],[1290,1]]),word=p===2?[1,0,0,1]:rword(30,1,p),counts={};
    for(let s of [1,3]){let gs=frameAt(p,s),A=gs.flatMap(g=>diff(g,128)),rows=gs.map(g=>row(g,3,2,128)),w=rows[0].map((_,j)=>dot(word,rows.map(r=>r[j])));weightCheck(A,w,128);for(let o=1;o<8;o+=2){let b=raw.flatMap(([a,b,c,d])=>[16*o*(a+2*b),0,64*d,0,32*o*c]),v=checkSolve(A,b,128),q=rows.map(r=>mod(-dot(r,v),128));assert(mod(dot(q,word),128)===64);counts[64]=(counts[64]||0)+1;}}
    tables[p]=counts;
  }
  for(let p of [5,7,17,43]){
    let T=tame(p);
    function actual(a,b,n,o,off){return tm(tp(T.rat(a,b),1/n),tp(T.zeta(n,o),off))}
    const raw=rawK(p,[[-119,1],[64715,1],[540,1],[1290,1]]),cache=new Map,cs={},fail=[];
    function scalar(v,k,o){let key=[v,k,o].join(",");if(cache.has(key))return cache.get(key);
      let roots=BAS.map(a=>tp(T.rat(a),1/8));roots[0]=T.zeta(16,o);let ph=roots.map(r=>T.kw(r,8,v,k,o)),f=X119.reduce((s,[i,j,c])=>s+32*c*ph[i]*ph[j],0)+S119.reduce((s,[c,a,b])=>s+32*c*T.sw(vjoin(a,roots),vjoin(b,roots),v,k,o),0),a=rv(540),right=dot(a,ph)%4,off=T.offset(tp(T.rat(540),1/8),vjoin(a,roots),8,o),mr=vjoin(rv(119,215),roots);let ans={f,right,off,mr};cache.set(key,ans);return ans}
    for(let s of [1,3]){let gs=frameAt(p,s),A=gs.flatMap(g=>diff(g,128));for(let o=1;o<16;o+=2){if((p===5||p===43)&&s*o%8!==7)continue;let [r,sr,L]=T.markedLeads(o),mu4=tm(tp(L,-2),tp(T.zeta(8,1),-1));if(s===1)mu4=T.minus(mu4);
      let oms=p===5||p===43?[T.exactOffset(mu4,119,215,4,o)]:Array.from({length:4},(_,i)=>i).filter(i=>i%2===T.exactOffset(sr,119,215,2,o));
      oms=oms.filter(om=>Number.isInteger(om)&&gs.every((g,i)=>g[2]%4!==0||mod(o*tameLog(119,215,p)[i]+(det(g)-1)*om-det(g)*row(g,3,8,128)[4],4)===0));
      for(let om of oms){let mr=actual(119,215,8,o,om),vals=[];
        for(let shift=0;shift<8;shift++){let b4=[],rhs=raw.flatMap(([a,b,c,d],i)=>{let e=o*c+(det(gs[i])-1)*shift;b4.push(16*e);return[16*o*(a+2*b),0,64*(gs[i][2]/2%2),0,32*e]}),prim=checkSolve(A,rhs,128),terms=[],good=true;
          for(let swap=0;swap<1+ +(p===7||p===17);swap++){let [z,y]=T.argument(swap?T.minus(r):r),[v,k]=T.word(y),g=mm(mp(gs[0],v),mp(gs[1],k),1024),chi=mod(det(g),8),{f,right,off,mr:baseMr}=scalar(v,k,o),dl=T.offset(mr,baseMr,8,o),m=T.kw(mr,8,v,k,o)%4,t=row(g,3,8,128);
            if(mod(chi*m-t[4],4)){good=false;break}
            f+=32*(-dl*right+chi*m*(off+shift));if(swap){g=mm(mm(invTau,g,1024),tau,1024);t=row(g,3,8,128);assert(mod(chi*m-t[4],4)===0);f-=64*t[2];t=rowTimes(t,rho(invTau,128),128)}terms.push([mod(f-dot(t,prim),128),sc(t,-1)]);
          }
          if(!good)continue;
          let b=gs.map((g,i)=>[0,0,0,0,b4[i]]);terms.push(binaryTerm(gs,prim,b,3,rword(30,1,p),128),binaryTerm(gs,prim,b,4,rword(119,215,p),128));weightCheck(A,terms.reduce((a,x)=>addv(a,x[1]),zero5()),128);let v=mod(terms.reduce((a,x)=>a+x[0],0),128);vals.push(v);
        }
        if(vals.length){if(vals.length!==8||vals.some(x=>x!==vals[0]))fail.push({p,s,o,om,vals});cs[vals[0]]=(cs[vals[0]]||0)+1;}
      }
    }}
    tables[p]=cs;offsets[p]=fail;
  }
  return {tensorEntries:49,contractionMatrices:checkN,tables,offsetFailures:offsets};
}
console.log(JSON.stringify(audit119(),null,2));
