"use strict";
const {f,q,add,mul,neg,gcd,tr,mm,show,inverse,Gi,Frows,provisional,Wsrc}
 =require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),fmt=M=>M.map(r=>r.map(show));
function check(ok,label){if(!ok)throw Error(label);}
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(+(i===j))));
const sub=(x,y)=>add(x,neg(y)),div=(x,y)=>mul(x,q(y[1],y[0]));
const den=M=>M.flat().map(x=>x[1]).reduce((a,b)=>a*b/gcd(a,b),1n);
const regular=(M,p)=>gcd(den(M),p)===1n, zero=M=>M.flat().every(x=>x[0]===0n);
function egcd(a,b){if(b===0n)return [a,1n,0n];const [g,u,v]=egcd(b,a%b);return [g,v,u-(a/b)*v];}
function mod(x,p){return (x%p+p)%p;}
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>k!==i)).map(r=>[x,...r])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const core=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"],names=[...tags,...core];
const U={"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59,[core[0]]:28,[core[1]]:-28};
const V={"1320":1,"2031":-2,"3021":-29172,"3210":29176,"0132":1428,"0321":-1428,[core[0]]:-17,[core[1]]:17};
const UV=names.map(k=>[f(U[k]??0),f(V[k]??0)]);
const tagsOnly=(a,b)=>names.map(t=>[f(+(t===a)-+(t===b))]);
const kU=tagsOnly("2103","2130"),kV=tagsOnly("2031","2130");
const WX=Gi.map((r,i)=>r.map((v,j)=>i===j?q(v[1],v[0]):f(0)));
const spare=["0213/2/0","0213/2/1","0231/2/0","0231/2/1","0312/2/0","0312/2/1","0321/2/0","0321/2/1","1023/3/0"];
check(new Set(spare).size===9&&spare.every(k=>{const [w,j]=k.split("/");return Number(j)===(Number(w[0])+2)%4&&!core.includes(k);}),"nine original free axes");
const X=ids.map(i=>names.map((p,j)=>f(j<24&&Number(p[0])===i?1:0)));
const H=[...provisional,Wsrc],A=[Frows[1],Frows[2]],C=[Frows[0],Frows[3]];
const as=[A,C],A0=[[0,2,1,0],[0,0,2,1]].map(r=>r.map(f)),C0=[[2,1,0,0],[1,0,0,1]].map(r=>r.map(f));
function least(B,invG){const Z=mm(invG,tr(B));return mm(Z,inverse(mm(B,Z)));}
function pairing(B,D){return mm(tr(B),mm(WX,D));}
const T=least(X.concat(H),Gi).map(r=>r.slice(0,4)), r0=least(A.concat(H),Gi).map(r=>r.slice(0,2));
const x11=mm(inverse(A0.concat(C0)),[[1,0],[0,1],[1,0],[0,1]].map(r=>r.map(f)));
const u=mm(T,x11), spears=kU.map((r,i)=>[r[0],kV[i][0]]);
check(eq(fmt(pairing(UV,spears)),[["16/1","0/1"],["0/1","-8/1"]])&&zero(mm(X.concat(H),spears)),"original tag correctors");
const correction=mm(spears,mm([[q(-1,16),f(0)],[f(0),q(1,8)]],pairing(UV,u)));
const r11=u.map((r,i)=>r.map((x,j)=>add(x,correction[i][j])));
check(regular(r11,11n)&&zero(pairing(UV,r11))&&eq(fmt(mm(C,r11)),fmt(I(2)))&&eq(fmt(mm(A,r11)),fmt(I(2))),"exact 11 anchor");
const L=(2n*7n*19n*23n)**16n, JN=11n**16n, M=L*JN;
const [unit,invL]=egcd(L,JN);check(unit===1n,"CRT");
const t=q(L*mod(invL,JN),1n+1000000n*M), one=sub(f(1),t);
const r=r0.map((v,i)=>v.map((a,j)=>add(mul(one,a),mul(t,r11[i][j]))));
const protectedP=2n*7n*11n*19n*23n, required=2n*7n*11n*19n;
check(regular(r,protectedP)&&zero(mm(H,r))&&zero(pairing(UV,r)),"one interpolated held anchor");
const J=mm(C,UV), Kh=pairing(UV,UV), P=mm(J,mm(inverse(Kh),tr(J))), Q=mm(C,r);
const oldg=add(q(145062,790075),f(100000000)), g=mul(one,oldg), b=q(-1,17);
const det=B=>sub(mul(B[0][0],B[1][1]),mul(B[0][1],B[1][0])),adj=B=>[[B[1][1],neg(B[0][1])],[neg(B[1][0]),B[0][0]]];
function F(h){
 const B=[[g,b],[b,h]], d=det(B),Z=mm(Q,mm(adj(B),tr(Q))),V=mm(adj(P),Z),
  bottom=add(add(mul(d,det(P)),add(V[0][0],V[1][1])),mul(det(Q),det(Q)));
 return sub(mul(f(23),add(mul(d,P[0][1]),Z[0][1])),mul(f(4),bottom));
}
const v0=F(f(0)), slope=sub(F(f(1)),v0), h=div(neg(v0),slope), B=[[g,b],[b,h]];
check(F(h)[0]===0n&&regular(B,protectedP),"exact common crossed-form equation");
const D=B.map((r0,i)=>r0.map((x,j)=>sub(x,pairing(r,r)[i][j]))), z=D[0][1];
const rem=[sub(D[0][0],f(1)),sub(D[1][1],mul(z,z))];
check(rem.every(x=>x[0]>0n)&&regular([rem,[z]],protectedP),"nine real unit-port padding inputs");
const block=B.map(row=>row.concat([f(0),f(0)])).concat(Kh.map(row=>[f(0),f(0),...row]));
const R=r.map((row,i)=>row.concat(UV[i]));
const XB=mm(X,R), AG=mm(A,R),CG=mm(C,R);
check(regular(inverse(XB),protectedP),"literal split graph basis at all protected primes");
const LA=least(AG,inverse(block)),LC=least(CG,inverse(block));
check(regular(LA,protectedP)&&regular(LC,required)&&!regular(LC,23n),"A at every protected place; both least sections at 2,7,11,19 only");
check(show(mm(tr(LC),mm(block,LC))[0][1])==="-4/23","actual inherited C cross");
const subI=B=>B.map((r,i)=>r.map((v,j)=>sub(f(+(i===j)),v)));
const DA=subI(mm(mm(AG,LC),mm(CG,LA))),DC=subI(mm(mm(CG,LA),mm(AG,LC)));
function mp([a,b],p){const [g,x]=egcd(mod(b,p),p);if(g!==1n)throw Error("nonintegral");return Number(mod(a*x,p));}
const reduce=(B,p)=>B.map(row=>row.map(x=>mp(x,p)));
for(const D of [DA,DC])check(eq(reduce(D,2n),[[1,0],[0,1]])&&det(D)[0]%49n===0n&&det(D)[0]%343n!==0n&&det(D)[1]%7n!==0n,"old two-prime defect behavior");
check(eq(reduce(DA,7n),[[4,2],[1,4]])&&eq(reduce(DC,7n),[[3,3],[5,5]]),"old named hidden lines");
check(eq(reduce(LC.map(row=>row.map(x=>mul(f(23),x))),23n),[[7,6],[21,18],[14,12],[13,21]]),"exact missing least-arrow digit at 23");
const cGram=mm(tr(LC),mm(block,LC));
check(eq(reduce(cGram.map(row=>row.map(x=>mul(f(23),x))),23n),[[3,19],[19,13]]),"23 metric's one-dimensional radical");
console.log(JSON.stringify({interpolation:show(t),local11:reduce(B,11n),positivePadding:true,exactCross:"-4/23",graphPlaces:[2,7,11,19,23],leastPlaces:[2,7,11,19]}));
