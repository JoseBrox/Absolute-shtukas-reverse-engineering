// CP-E27: independent tangent-root construction, exhaustive candidate selection, exact Artin sign audit.
// CP-E27 actual eighth-root functions of sixteen-division points in the A42 marked good-reduction frame.
function rootMap(){
 const assert=(x,m)=>{if(!x)throw Error(m||"check")},mod=(x,m)=>((x%m)+m)%m;
 const p=2857;
 function powInt(a,n,m){let z=1;while(n){if(n%2)z=mod(z*a,m);a=mod(a*a,m);n=Math.floor(n/2)}return z}
 let G=2;while(powInt(G,(p-1)/2,p)!==p-1)G++;
 const f=x=>[mod(x,p),0],one=f(1),zero=f(0),minus=f(-1),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],add=(a,b)=>[mod(a[0]+b[0],p),mod(a[1]+b[1],p)],neg=a=>a.map(x=>mod(-x,p)),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>[mod(a[0]*b[0]+G*a[1]*b[1],p),mod(a[0]*b[1]+a[1]*b[0],p)];
 function pw(a,n){let z=one;while(n){if(n%2)z=mul(z,a);a=mul(a,a);n=Math.floor(n/2)}return z}
 const invF=a=>{assert(!eq(a,zero),"field inverse");return pw(a,p*p-2)},div=(a,b)=>mul(a,invF(b)),sq=a=>mul(a,a);
 let s=0,q=p*p-1;while(q%2===0){q/=2;s++}
 let non;outer:for(let i=0;i<20;i++)for(let j=0;j<20;j++)if(eq(pw([i,j],(p*p-1)/2),minus)){non=[i,j];break outer}
 assert(non,"nonsquare");
 function sqrt(x){if(eq(x,zero))return zero;assert(eq(pw(x,(p*p-1)/2),one),"nonsquare root");let c=pw(non,q),t=pw(x,q),r=pw(x,(q+1)/2),m=s;while(!eq(t,one)){let i=0,z=t;while(!eq(z,one)&&i<m){z=sq(z);i++}assert(i<m&&i>0);let b=pw(c,2**(m-i-1));r=mul(r,b);c=sq(b);t=mul(t,c);m=i}assert(eq(sq(r),x));return r}
 const lam=f(96*powInt(215,p-2,p)),mu=sub(one,lam),ii=f(896),two=f(2),r2=f(Array.from({length:p},(_,i)=>i).find(i=>i*i%p===2));assert(eq(sq(ii),minus));
 let zeta=sqrt(ii);if(!eq(add(zeta,invF(zeta)),r2))zeta=neg(zeta);assert(eq(add(zeta,invF(zeta)),r2),"zeta8 orientation");
 const A8=[f(231),f(2726)],B8=[f(262),f(2508)];
 function EC(P,Q){if(!P)return Q;if(!Q)return P;let[x,y]=P,[u,v]=Q;if(eq(x,u)&&eq(add(y,v),zero))return null;
 let m=eq(x,u)?div(add(sub(mul(f(3),sq(x)),mul(mul(two,add(one,lam)),x)),lam),mul(two,y)):div(sub(v,y),sub(u,x));
 let z=sub(sub(add(sq(m),add(one,lam)),x),u);return[z,sub(mul(m,sub(x,z)),y)]}
 const eqP=(a,b)=>a===null?b===null:b!==null&&eq(a[0],b[0])&&eq(a[1],b[1]);
 function halve(P){let[x,y]=P,r=[sqrt(x),sqrt(sub(x,one)),sqrt(sub(x,lam))];if(!eq(mul(mul(r[0],r[1]),r[2]),neg(y)))r[2]=neg(r[2]);
 assert(eq(mul(mul(r[0],r[1]),r[2]),neg(y)),"halving product");let h=add(add(mul(r[0],r[1]),mul(r[0],r[2])),mul(r[1],r[2])),z=add(x,h),w=sub(neg(y),mul(add(add(r[0],r[1]),r[2]),h));let Q=[z,w];assert(eqP(EC(Q,Q),P),"halving");return Q}
 const A=halve(A8),B=halve(B8);
 const Ap=[null],Bp=[null];for(let i=0;i<16;i++){Ap.push(EC(Ap.at(-1),A));Bp.push(EC(Bp.at(-1),B))}
 assert(Ap[16]===null&&Bp[16]===null,"order16");
 const pts=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>EC(Ap[i],Bp[j])));
 const pt=(a,b)=>pts[mod(a,16)][mod(b,16)];
 assert(new Set(pts.flat().map(x=>JSON.stringify(x))).size===256,"basis");
 function fs(P){let [x,y]=P,m=div(add(sub(mul(f(3),sq(x)),mul(mul(two,add(one,lam)),x)),lam),mul(two,y));return [sub(m,div(y,x)),sub(m,div(y,sub(x,one))),sub(m,div(y,sub(x,lam)))]}
 function sign(x){assert(eq(x,one)||eq(x,minus),"sign");return eq(x,minus)?-1:1}
 function lambda8(P,Q,ii,z,r2){let [a,b,c]=fs(P),eps=sign(div(c,mul(ii,mul(a,b)))),eta=add(a,b),s=mul(div(eps===1?z:invF(z),r2),sub(eta,mul(f(eps),ii)));
 assert(eq(sq(s),div(P[0],a)),"lambda square factor");
 let w=invF(div(fs(Q)[0],s));assert(eq(sq(w),invF(a)),"lambda eighth square");return w}
 function mu8(P,Q,ii,r2){let [b,a,c]=fs(P),eps=sign(div(c,mul(a,b))),eta=add(a,b),s=mul(div(eps===1?one:ii,r2),add(eta,f(eps)));
 assert(eq(sq(s),div(sub(P[0],one),a)),"mu square factor");let w=div(fs(Q)[1],s);assert(eq(sq(w),a),"mu eighth square");return w}
 const wl=lambda8(A8,A,ii,zeta,r2),wm=mu8(B8,B,ii,r2);
 assert(eq(pw(wl,8),invF(lam))&&eq(pw(wm,8),mu),"root identity");
 const mm=(g,h,m)=>[mod(g[0]*h[0]+g[1]*h[2],m),mod(g[0]*h[1]+g[1]*h[3],m),mod(g[2]*h[0]+g[3]*h[2],m),mod(g[2]*h[1]+g[3]*h[3],m)];
 const det=(g,m)=>mod(g[0]*g[3]-g[1]*g[2],m);
 const zpow=Array.from({length:8},(_,i)=>pw(zeta,i));let maps=new Map(),num=0;
 for(let a=1;a<16;a+=2)for(let b=0;b<16;b+=2)for(let c=0;c<16;c+=2)for(let d=1;d<16;d+=4){
  let g=[a,b,c,d],ch=det(g,8),i=pw(ii,ch),z=zpow[ch],s=add(z,invF(z));
  let l=lambda8(pt(2*a,2*c),pt(a,c),i,z,s),m=mu8(pt(2*b,2*d),pt(b,d),i,s);
  let u=zpow.findIndex(x=>eq(x,div(l,wl))),v=zpow.findIndex(x=>eq(x,div(m,wm)));assert(u>=0&&v>=0,"eighth root action");maps.set(g.join(),[u,v]);num++;
 }
 const eps=g=>{let[a,b,c,d]=g,ch=det(g,8);return [+(ch===3||ch===5),mod(c/2+2*((a-1)/2)*(1-mod(c/2,2)),4),mod(b/2+2*((d-1)/2)*(1-mod(b/2,2)),4),0,0,0]};
 let es=0;for(let [s,[u,v]] of maps){let g=s.split(",").map(Number),e=eps(g);assert(u%4===e[1]&&v%4===e[2],"A210 quartic compatibility");es++}
 // Check cocycle law using five generating matrices.
 const gens=[[1,0,2,1],[15,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1]];let cc=0;
 for(let [s,[u,v]] of maps){let g=s.split(",").map(Number);for(let h of gens){let [a,b]=maps.get(h.join()),[c,d]=maps.get(mm(g,h,16).join());assert(c===mod(u+det(g,8)*a,8)&&d===mod(v+det(g,8)*b,8),"Kummer cocycle");cc++}}
 return {prime:p,nonsquare:G,extensionNon:non,A16:A,B16:B,zeta,r2,wl,wm,num,quarticChecks:es,cocycleChecks:cc,maps:[...maps]};
}


function audit(root){
 const assert=(x,m)=>{if(!x)throw Error(m||"check")},mod=(x,m)=>((x%m)+m)%m;
 const mm=(g,h,m)=>[mod(g[0]*h[0]+g[1]*h[2],m),mod(g[0]*h[1]+g[1]*h[3],m),mod(g[2]*h[0]+g[3]*h[2],m),mod(g[2]*h[1]+g[3]*h[3],m)];
 const det=(g,m)=>mod(g[0]*g[3]-g[1]*g[2],m);
 function inv(a,m){if(m===1)return 0;let b=m,u=1,v=0;a=mod(a,m);while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}assert(a===1,"inverse");return mod(u,m)}
 const mi=(g,m)=>[g[3],-g[1],-g[2],g[0]].map(x=>mod(x*inv(det(g,m),m),m));
 const bin=(n,k)=>k<0||k>n?0:k===0||k===n?1:bin(n-1,k-1)+bin(n-1,k);
 const rho=(g,m)=>Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>{let s=0;for(let h=Math.max(0,i-j);h<=Math.min(i,4-j);h++)s+=bin(4-j,h)*bin(j,i-h)*g[0]**(4-j-h)*g[2]**h*g[1]**(j-i+h)*g[3]**(i-h);return mod(det(g,m)*mod(s,m),m)}));
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),proj=X=>{assert(X[4]%2===0&&X[0]%2===0&&(X[1]+X[2])%16===0,"W");return[mod(X[4]/2,8),mod(X[0]/2+(X[1]+X[2])/16,2)]};
 function eps(g){let [a,b,c,d]=g,q=det(g,8);return [+(q===3||q===5),mod(c/2+2*((a-1)/2)*(1-mod(c/2,2)),4),mod(b/2+2*((d-1)/2)*(1-mod(b/2,2)),4),0,0,0]}
 const W=[
 [0,0,16,0,24,0,16,8,16,4,4,0,8,0,0,0,0,0,0,0,8,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,8,0,1,0,0,0,0,0,0,0,0,1],
 [8,0,0,0,24,0,16,8,16,4,4,0,8,0,0,4,0,8,0,0,8,0,0,0,8,4,0,8,0,0,0,0,0,0,0,4,8,8,0,0,4,0,8,8,0,5,0,0,0,0,4,0,0,0,1]];
 const gs=[[1,0,2,1],[31,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1]],ords=[16,2,8,8,16],STEP=[2,4,4,1,1,1],logs=new Map(Array.from({length:8},(_,i)=>[mod(5**i,32),i]));
 const F0=g=>logs.get(mod(g[0]%4===3?-g[0]:g[0],32));
 const one0=[[1,0,0,1],Array(6).fill(0),Array(5).fill(0)];
 function mult(X,Y){let [g,k,x]=X,[h,l,y]=Y;return[mm(g,h,32),k.map((z,i)=>mod(z+det(g,32)*l[i],32)),x.map((z,i)=>mod(z+dot(rho(g,32)[i],y),32))]}
 function makeCoc(caseid){
  const w=W[caseid-2],A=Array.from({length:6},(_,i)=>w.slice(5*i,5*i+5).map(x=>2*x%32)),B=[4,0,1,2,3].map(j=>w.slice(30+5*j,35+5*j).map(x=>2*x%32));
  let powers=gs.map((g,i)=>{let out=[one0],h=[g,eps(g),B[i]];for(let j=0;j<ords[i];j++)out.push(mult(out.at(-1),h));return out});
  function normal(g){let [a,b,c,d]=g,ai=inv(a,32),sg=+(a%4===3),u=logs.get(mod(sg?-a:a,32)),v=logs.get(mod(det(g,32)*ai,32)),i=mod(c*ai,32)/2,j=mod(b*ai,32)/2;let x=one0;[i,sg,u,v,j].forEach((a,i)=>{x=mult(x,powers[i][a])});assert(x[0].join()===g.join(),"normal");return x}
  function coc(g,k){let [,l,x]=normal(g.map(a=>a%32)),d=k.map((z,i)=>mod(z-l[i],32));assert(d.every((z,i)=>z%STEP[i]===0),"cochain residue");return x.map((z,i)=>mod(z+d.reduce((s,a,j)=>s+(a/STEP[j])*A[j][i],0),32))}
  return {normal,coc,A}
 }
 const p0=2857,lam0=mod(96*inv(215,p0),p0),mu0=mod(1-lam0,p0),i4=896,s2=200,A8=[231,2726],B8=[262,2508];
 function ec(P,Q){if(!P)return Q;if(!Q)return P;let[x,y]=P,[u,v]=Q;if(x===u&&mod(y+v,p0)===0)return null;let t=x===u?mod((3*x*x-2*(1+lam0)*x+lam0)*inv(mod(2*y,p0),p0),p0):mod((v-y)*inv(mod(u-x,p0),p0),p0);let z=mod(t*t+1+lam0-x-u,p0);return[z,mod(t*(x-z)-y,p0)]}
 const Ap=[null],Bp=[null];for(let j=0;j<8;j++){Ap.push(ec(Ap.at(-1),A8));Bp.push(ec(Bp.at(-1),B8))}
 const pts=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>ec(Ap[i],Bp[j]))),pt=(a,b)=>pts[mod(a,8)][mod(b,8)];
 function f0([x,y]){return mod((x*x-lam0)*inv(mod(2*y,p0),p0),p0)}function f1([x,y]){return mod(((x-1)**2-mu0)*inv(mod(2*y,p0),p0),p0)}
 const ur=[0,1].map(j=>mod(s2*f0(pt(2*j,1))*f1(pt(2*j,1)),p0)),vr=[0,1].map(j=>mod(s2*f0(pt(1,2*j))*i4*f1(pt(1,2*(1-j))),p0)),vs=[1,1];
 if(mod(ur[0]*ur[1]-vr[0]*vr[1],p0)){vr[1]=mod(-vr[1],p0);vs[1]=-1}assert(mod(ur[0]*ur[1]-vr[0]*vr[1],p0)===0,"row column product");
 assert(ur.join()==="954,1087"&&vr.join()==="1026,309","actual signs");
 const chiA=g=>g[2]/2%2,chiB=g=>g[1]/2%2,chiS=g=>(g[0]-1)/2%2,chi2=g=>+([3,5].includes(det(g,8)));
 function rowcol(g){let[a,b,c,d]=g,A=chiA(g),B=chiB(g),q=pt(b+2*B*a,d+2*B*c),gu=mod((-1)**chi2(g)*s2*f0(q)*f1(q),p0);
 let q0=pt(a+2*A*b,c+2*A*d),q1=pt(a+2*(1-A)*b,c+2*(1-A)*d),gv=mod(vs[A]*(-1)**(chi2(g)+chiS(g))*s2*f0(q0)*i4*f1(q1),p0);
 let rr=mod(gu*inv(ur[0],p0),p0),ss=mod(gv*inv(vr[0],p0),p0);assert([1,p0-1].includes(rr)&&[1,p0-1].includes(ss),"rowcol");return[+(rr===p0-1),+(ss===p0-1)]}
 function alphabeta(g,X){let [Y,Z]=proj(X),A=chiA(g),B=chiB(g),S=chiS(g),C=A^B^S,R=mod(g[1]/2*inv(g[0],8),8),L=mod(g[2]/2*inv(g[0],8),8);
 assert((Y-L)%4===0,"Y mod4");let [RR,SS]=rowcol(g);return[mod((Y-L)/4+Math.floor(L/2),2)^SS^(A*C),mod(Math.floor(R/2)+Z,2)^RR]}
 const maps=new Map(root.maps);let selection=[];
 for(let caseid of [2,3]){
  const c=caseid-2,{normal,coc,A}=makeCoc(caseid);
  const expected=[[0,0],[4,1],[0,1],[0,c],[0,0],[0,c]];
  assert(A.map(proj).every((v,i)=>v.join()===expected[i].join()),"translation");
  let checks=0;
  for(let a=1;a<32;a+=2)for(let b=0;b<32;b+=2)for(let cc=0;cc<32;cc+=2)for(let d=1;d<32;d+=4){
   let g=[a,b,cc,d],k=eps(g),[kl,km]=maps.get(g.map(x=>x%16).join());k[1]=kl;k[2]=km;
   let [al,be]=alphabeta(g,coc(g,k));
   assert(al===(chiS(g)^chi2(g)^chiB(g))&&be===c*chi2(g),"candidate "+g+" "+caseid);
   checks++;
  }selection.push({case:caseid,checks,alpha:-51170,beta:caseid===2?1:42});
 }
 const {coc,A}=makeCoc(3);
 function solve(A,b,m){let n=A[0].length,R=A.map((r,i)=>[...r,b[i]].map(x=>mod(x,m))),perm=Array.from({length:n},(_,i)=>i),k=0;
 for(;k<Math.min(n,R.length);k++){let best=m,ri=-1,ci=-1;for(let i=k;i<R.length;i++)for(let j=k;j<n;j++){let v=R[i][j];if(v){let d=v&-v;if(d<best){best=d;ri=i;ci=j}}}if(ri<0)break;
 [R[k],R[ri]]=[R[ri],R[k]];for(let r of R)[r[k],r[ci]]=[r[ci],r[k]];[perm[k],perm[ci]]=[perm[ci],perm[k]];
 let a=inv(R[k][k]/best,m/best);R[k]=R[k].map(x=>mod(x*a,m));assert(R[k][n]%best===0,"local primitive");
 for(let i=k+1;i<R.length;i++){assert(R[i][k]%best===0);let q=R[i][k]/best;R[i]=R[i].map((x,j)=>mod(x-q*R[k][j],m))}}
 assert(R.slice(k).every(r=>r[n]===0),"local solution");let x=Array(n).fill(0);
 for(let i=k-1;i>=0;i--){let a=mod(R[i][n]-dot(R[i].slice(0,n),x),m);assert(a%R[i][i]===0);x[i]=a/R[i][i]}
 let y=Array(n).fill(0);for(let i=0;i<n;i++)y[perm[i]]=x[i];assert(A.every((r,i)=>mod(dot(r,y)-b[i],m)===0),"primitive check");return y
 }
 const trans=M=>M[0].map((_,i)=>M.map(r=>r[i]));
 function powpair(X,n,m){function mul(X,Y){let[g,k]=X,[h,l]=Y;return[mm(g,h,m),k.map((z,i)=>mod(z+det(g,32)*l[i],32))]}
 if(n<0){let gi=mi(X[0],m);X=[gi,X[1].map(z=>mod(-det(gi,32)*z,32))];n=-n}
 let z=[[1,0,0,1],Array(X[1].length).fill(0)];while(n){if(n%2)z=mul(z,X);X=mul(X,X);n=Math.floor(n/2)}return z}
 function trow(g,M){let r=rho(g.map(x=>mod(x,4*M)),4*M)[3].map((x,i)=>x- +(i===3));assert(r.every(x=>x%4===0),"row");return r.map(x=>mod(x/4,M))}
 function gcd(a,b){if(a<0)a=-a;if(b<0)b=-b;while(b)[a,b]=[b,a%b];return a}
 function rat(a,b=1){let g=gcd(a,b);if(b<0)g=-g;return[a/g,b/g]}
 function vp(a,p){let n=0;assert(a!==0,"zero");while(a%p===0){a/=p;n++}return[n,a]}
 function pow(a,n,p){let z=1;a=mod(a,p);while(n){if(n%2)z=z*a%p;a=a*a%p;n=Math.floor(n/2)}return z}
 const params=[[2,1],[96,215],[119,215],[3,1],[5,1],[7,1]],mu=params[2],lam=params[1];
 function uval(x,p){let [a,u]=vp(x[0],p),[b,v]=vp(x[1],p);return[a-b,mod(u*pow(v,p-2,p),p)]}
 function makeTame(p,pi){
  let G=2;while(new Set(Array.from({length:p-1},(_,i)=>pow(G,i,p))).size<p-1)G++;
  let ns=2;while(pow(ns,(p-1)/2,p)!==p-1)ns++;
  const mul=([a,b],[c,d])=>[mod(a*c+ns*b*d,p),mod(a*d+b*c,p)],add=([a,b],[c,d])=>[mod(a+c,p),mod(b+d,p)],eq=(x,y)=>x.join()===y.join(),N=p*p-1;
  function pw(x,n){let z=[1,0];n=mod(n,N);while(n){if(n%2)z=mul(z,x);x=mul(x,x);n=Math.floor(n/2)}return z}
  let H;outer:for(let a=0;a<p;a++)for(let b=0;b<p;b++){let x=[a,b];if(!eq(pw(x,p+1),[G,0]))continue;let v=[1,0],seen=new Set();for(let i=0;i<N;i++){seen.add(v.join());v=mul(v,x)}if(seen.size===N){H=x;break outer}}
  assert(H,"primitive residue norm");const table=new Map();let w=[1,0];for(let i=0;i<N;i++){table.set(w.join(),i);w=mul(w,H)}
  let [dpi,up]=uval(pi,p);assert(dpi===1,"pi");
  function kodd(x){let [v,u]=uval(x,p);u=mod(u*pow(up,mod(-v,p-1),p),p);let L=0;while(pow(G,L,p)!==u&&L<p-1)L++;assert(L<p-1,"log");return [L,v]}
  // Integer exponents in eighths of t and H.  Use mod 8N on unit exponent.
  const prod=(x,y)=>[x[0]+y[0],mod(x[1]+y[1],8*N)],quot=(x,y)=>[x[0]-y[0],mod(x[1]-y[1],8*N)],power=(x,n)=>[x[0]*n,mod(x[1]*n,8*N)];
  const root=(x,m=2)=>{assert(x[0]%m===0&&x[1]%m===0,"fractional exponent grid");return[x[0]/m,x[1]/m]};
  const unit=(j)=>[0,mod(j,8*N)],neg=x=>prod(x,unit(4*N)),equal=(x,y)=>x[0]===y[0]&&mod(x[1]-y[1],8*N)===0;
  function mono(x){let [L,v]=kodd(x);return[8*v,8*L*(p+1)]}
  function addm(x,y){if(x[0]<y[0])return x;if(y[0]<x[0])return y;assert(x[1]%8===0&&y[1]%8===0,"addition");let z=add(pw(H,x[1]/8),pw(H,y[1]/8));if(eq(z,[0,0]))return null;return[x[0],8*table.get(z.join())]}
  function act(x,v,k){let z=mod(x[1]+k*N*x[0],8*N),scale=v===-1?inv(p,8*N):p**v;return[x[0],mod(z*scale,8*N)]}
  function sign(x,y){let v=mod(x[1]-y[1],8*N);assert(x[0]===y[0]&&(v===0||v===4*N),"sign "+p+" "+x+" "+y);return +(v!==0)}
  function leads(ori){let zg=mod(inv(ori,8)*N,8*N),ig=2*zg,s2g=addm(unit(zg),unit(-zg)),s2t=addm(unit(N),unit(-N));assert(equal(power(s2g,2),mono([2,1])),"sqrt2");
   let r,s,col,w,eps2=sign(s2g,s2t);
   if(p===7||p===17){r=mono([-1,1]);s=prod(mono([4,1]),[4,0]);col=prod(mono([-4,1]),[4,ig+eps2*4*N]);w=mono([eps2?1:-1,1])}
   else{r=prod(mono([-1,4]),[-4,0]);s=prod(mono([1,4]),[-4,2*N]);col=prod(mono([-1,4]),[-4,s2g[1]+ig+2*N]);w=prod(mono([-1,1]),[-1,-s2g[1]])}
   let d0=p===7||p===17?s:addm(r,s),d1=p===7||p===17?neg(s):addm(r,neg(s));
   assert(equal(power(col,2),prod(d0,d1))&&equal(power(w,8),mono(lam)),"lead squares");
   let r8=quot(unit(3*zg),w);assert(equal(power(r8,8),mono([215,96])),"lambda8");
   return{r,s,col,d0,d1,r8,ig,s2g,zg}
  }
  function offset(r,x,m,ori,reverse=false){let can=root(mono(x),m);if(reverse)can=power(can,-1);for(let j=0;j<m;j++)if(equal(r,prod(can,unit(8*N/m*j*inv(ori,m)))))return j;throw Error("offset")}
  // CB106 sparse pair implementation: roots express via the actual r,s.
  function steinberg(x,R,T,v,k){
   let y=[x[1]-x[0],x[1]];assert(equal(power(R,2),mono(x))&&equal(power(T,2),mono(y)),"Steinberg square");
   let C=addm(unit(0),T);if(C===null){let D=addm(unit(0),neg(T));C=quot(mono(x),D)}
   let w=root(C),swap=sign(act(T,v,k),T),gW=act(w,v,k);
   return sign(gW,swap?quot(R,w):w);
  }
  function binary(L,v,k){let {r,s,ig,s2g}=L,root42=root(mono([42,1])),rootAlpha=prod(prod(unit(ig),s2g),s);
   // sqrt(-51170)=215 i sqrt2 s, since s^2=119/215.
   rootAlpha=prod(rootAlpha,mono([215,1]));
   let R1=prod(mono([49,34]),s),T1=prod(mono([27,4*7*17*215]),prod(rootAlpha,root42));
   let R2=prod(mono([215,168]),prod(r,s)),T2=prod(mono([5,42]),root42);
   let h1=steinberg([16807,14620],R1,T1,v,k),h2=steinberg([17,42],R2,T2,v,k);
   let swap=sign(act(r,v,k),r)*sign(act(root42,v,k),root42);
   return h1^h2^swap
  }
  return{kodd,prod,quot,power,root,unit,neg,equal,mono,addm,act,sign,leads,offset,binary,N}
 }
 function matgen(p,s,m){let B0=p===5||p===43?[0,1,1,-1]:[1,0,0,1],B=mm(B0,[1,0,0,s],m),Bi=mi(B,m);return [[p,0,0,1],[1,2,0,1]].map(g=>{g=mm(mm(Bi,g,m),B,m);return g[3]%4===3?g.map(x=>mod(-x,m)):g})}
 const local=[];for(let p of [5,7,17,43]){
  let pi=p===5||p===43?[215,1536]:[119,3440],Tm=makeTame(p,pi),[ell,v]=Tm.kodd(mu),k=v*(p-1)/2-ell;
  const {root,mono,prod,quot,act,sign,leads,offset,power,unit,equal,N}=Tm;
  const base=params.map(x=>Tm.kodd(x)),char=x=>Tm.kodd(x).map(a=>mod(a,2));let wantAlpha=char([-51170,1]),wantBeta=char([42,1]);
  let rows=[],replay119=[],actual8Checks=0,allPrimitiveChecks=0;
  for(let sw of [1,3]){
   let g0=matgen(p,sw,128);
   for(let ori=1;ori<32;ori+=2){
    let L=leads(ori),ol=offset(L.r8,lam,8,ori,true),om0=offset(L.s,mu,2,ori),o2=offset(L.s2g,[2,1],2,ori);
    for(let om of [om0,om0+2]){
     let os=[o2,ol,om,0,0,0],sgns=[1,-1,1,1,1,1];
     let Ks=g0.map((g,i)=>base.map((z,j)=>mod(ori*z[i]*sgns[j]+(det(g,32)-1)*os[j],32)));
     if(g0.some((g,i)=>eps(g).some((z,j)=>mod(Ks[i][j]-z,STEP[j]))))continue;
     if(p===5&&(ol%2||om%2!==1))continue;
     let Xs=g0.map((g,i)=>coc(g,Ks[i]));
     if(g0.some((g,i)=>alphabeta(g,Xs[i]).join()!==[wantAlpha[i],wantBeta[i]].join()))continue;
     // Independent eighth-root action check; mu sign may differ by the allowed global root normalization.
     for(let i=0;i<2;i++){let g=g0[i],kl=maps.get(g.map(x=>x%16).join())[0];assert(kl===Ks[i][1]%8,"actual lambda eighth character");actual8Checks++}
     let D=g0.flatMap(g=>rho(g,32).map((r,i)=>r.map((x,j)=>x- +(i===j)))),vl=solve(D,Xs.flat(),32);
     let [gf,kf]=powpair([g0[0],Ks[0]],v,128),[gi,ki]=powpair([g0[1],Ks[1]],k,128),g=mm(gf,gi,128),K=kf.map((a,i)=>mod(a+det(gf,32)*ki[i],32)),X=coc(g,K),[Y,Z]=proj(X);
     assert(rho(g,32).every((r,i)=>mod(dot(r,vl)-vl[i]-X[i],32)===0),"strict word");
     let tr=trow(g,32);solve(trans(D),tr,32);allPrimitiveChecks++;
     for(let j=0;j<6;j++){let w=A[j].map(x=>mod(x*(j===1?2:1),32));assert(dot(tr,w)%32===0,"offset contraction");for(let gg of g0)assert(proj(rho(gg,32).map((r,i)=>mod(dot(r,w)-w[i],32))).join()==="0,0","offset projection")}
     assert(chiA(g)===0,"Artin lambda");
     let w=root(L.d0),h00=sign(act(chiB(g)?quot(L.col,w):w,v,k),w),xi=Tm.binary(L,v,k),f=mod(F0(g)+4*(h00^Z^xi),8),t=mod(dot(tr,vl),32);assert(t%4===0,"primitive /4");
     let q=mod(f-t/4,8);rows.push({sw,ori,ol,om,q,f,f0:t/4,h00,xi,Z})
    }
   }
   // Independent strict order-eight pairing of A205/A239.
   const g1=matgen(p,sw,512),D=g1.flatMap(g=>rho(g,128).map((r,i)=>r.map((x,j)=>x- +(i===j))));
   let [gf]=powpair([g1[0],[]],v,512),[gi]=powpair([g1[1],[]],k,512),g=mm(gf,gi,512),tr=trow(g,128);
   assert(chiA(g)===0&&16*tr[0]%128===0&&64*tr[4]%128===0,"119 contractions");solve(trans(D),tr,128);
   let b119=[[-119,1],[64715,1],[540,1],[1290,1]].map(x=>Tm.kodd(x));
   for(let ori of [1,3,5,7]){
    let L=leads(ori),r15=root(mono([15,1])),r540=prod(mono([6,1]),r15),off=offset(r540,[540,1],2,ori);
    let K=g1.map((g,i)=>b119.map((a,j)=>mod(ori*a[i]+(det(g,32)-1)*(j===2?off:0),8)));
    let X=K.map(([a,b,c,d])=>[16*(a+2*b)%128,0,64*(d%2),0,32*c%128]),vl=solve(D,X.flat(),128);
    let sa=prod(mono([215,1]),L.s),C=Tm.addm(mono([160,1]),sa);if(C===null)C=quot(mono([15,1]),Tm.addm(mono([160,1]),Tm.neg(sa)));
    let h0=root(C),h1=quot(r15,h0);assert(equal(power(h0,2),C)&&equal(power(h1,2),quot(mono([15,1]),C)),"119 norm");
    let h=sign(act(sign(act(sa,v,k),sa)?h1:h0,v,k),h0),q=mod(64*h-dot(tr,vl),128);
    replay119.push({sw,ori,q})
   }
  }
  let vals=[...new Set(rows.map(r=>r.q))],v119=[...new Set(replay119.map(r=>r.q))];
  assert(rows.length==={5:16,7:8,17:16,43:8}[p]&&vals.length===1,"714 singleton "+p+" "+JSON.stringify(vals));
  assert(replay119.length===8&&v119.length===1,"119 singleton");
  local.push({p,v,k,actual8Checks,allPrimitiveChecks,vals,v119,rows,replay119})
 }
 const sum714=mod(local.reduce((s,x)=>s+x.vals[0],0),8),sum119=mod(local.reduce((s,x)=>s+x.v119[0],0),128);
 assert(sum714===0&&sum119===0,"both pairings");
 return{selection,local,sum714,sum119}
}
console.log(JSON.stringify(audit(rootMap()),null,2));
