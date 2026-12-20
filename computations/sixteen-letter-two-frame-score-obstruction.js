
"use strict";
const A=(q,msg)=>{if(!q)throw Error(msg);};
const words=Array.from({length:16},(_,i)=>i);
const b=(x,k)=>x>>k&1;
const S=x=>b(x,0)^b(x,1),K=x=>b(x,2)^b(x,3);
const C=x=>b(x,2)?0:1+b(x,3);
const P=x=>3*S(x)+C(x), R=x=>b(x,0)^b(x,2), T=x=>b(x,1)^b(x,3);
const W=x=>2*R(x)+T(x), D=x=>R(x)^T(x), g=x=>x^(S(x)<<3);
const remap=x=>3*S(x)+(S(x)===1&&C(x)>0?3-C(x):C(x));
const tab=(f,g)=>{
 const X=Array.from({length:1+Math.max(...words.map(f))},()=>Array(1+Math.max(...words.map(g))).fill(0));
 for(const x of words)X[f(x)][g(x)]++;
 return X;
};
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
A(words.every(x=>g(g(x))===x&&D(g(x))===K(x)&&P(g(x))===remap(x)),"literal carry and cell permutation");
const PW=tab(P,W), target=[[1,1,1,1],[1,0,0,1],[0,1,1,0],[1,1,1,1],[0,1,1,0],[1,0,0,1]];
A(eq(PW,target),"original two-frame table");
A(eq(tab(P,R),[[2,2],[1,1],[1,1],[2,2],[1,1],[1,1]])&&eq(tab(P,T),tab(P,R)),"individual crosses are independent");
A(eq(tab(R,T),[[4,4],[4,4]]),"true disjoint-factor product");
const bySCK=tab(x=>4*P(x)+2*K(x)+D(x),R);
A(bySCK.every(([n,m])=>n===m),"R uniform independent of all (S,C,K,D)");
A(eq(tab(C,K),[[4,4],[4,0],[0,4]]),"exact transverse C,K");
A(eq(tab(S,x=>2*C(x)+K(x)),[[2,2,2,0,0,2],[2,2,2,0,0,2]]),"unused independent original parity S");
A(eq(tab(P,D),tab(remap,K)),"exact paired law after physical carry");
console.log(JSON.stringify({PW,PR:tab(P,R),PT:tab(P,T),CK:tab(C,K),RT:tab(R,T),oneCopyWidth:16},null,2));
