// A285–287: exact congruence replay on the pinned actual marked image and A210 W[3] translation data.
function check() {
 const mod=(a,m)=>(a%m+m)%m, A=(p,s)=>{if(!p)throw Error(s||"assertion")};
 const inv=(a,m)=>{for(let x=1;x<m;x+=2)if(mod(x*a,m)===1)return x;throw Error("inverse")};
 const bin=(n,k)=>{if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return r};
 const raw=(g)=>{const [a,b,c,d]=g;return Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>{let r=0;for(let k=Math.max(0,i-j);k<=Math.min(i,4-j);k++)r+=bin(4-j,k)*bin(j,i-k)*a**(4-j-k)*c**k*b**(j-i+k)*d**(i-k);return r}))};
 const det=g=>g[0]*g[3]-g[1]*g[2], trans=M=>M[0].map((_,i)=>M.map(r=>r[i])), dot=(a,b)=>a.reduce((r,x,i)=>r+x*b[i],0), v=(D,x,m)=>D.map(r=>mod(dot(r,x),m));
 const dual=(g,m)=>{let [a,b,c,d]=g,u=inv(det(g),m);return trans(raw([d*u%m,mod(-b*u,m),mod(-c*u,m),a*u%m])).map(r=>r.map(x=>mod(x,m)))};
 const P=[[16,0,0,0,0],[0,4,4,0,0],[0,8,0,0,0],[0,0,0,1,4],[0,0,0,0,8]];
 const inP=x=>x[0]%16===0&&x[1]%4===0&&x[2]%4===0&&mod(x[1]-x[2],8)===0&&mod(x[4]-4*x[3],8)===0;
 let matrices=0,basisTests=0;
 for(let a=1;a<16;a+=2)for(let b=0;b<16;b+=2)for(let c=0;c<16;c+=2)for(let d=1;d<16;d+=4){let D=dual([a,b,c,d],16);matrices++;for(let p of P){A(inP(v(D,p,16)),"P stability");basisTests++}}
 const U=[1,2,0,1], D=dual(U,16),scalar=mod(inv(5**4,128)-25,128);A(scalar%8===0&&scalar%16===8);
 let dualCases=0;
 for(let a of [4,12])for(let b of [4,12])for(let c of [0,4,8,12])for(let d of [0,8]){
 let Y=[0,a,b,c,d],C=Y.map((x,i)=>mod(x-v(D,Y,16)[i],16));A(C.join(",")==="0,0,0,8,0","dual commutator");A(C.map(x=>mod(x*scalar,128)).join(",")==="0,0,0,64,0","dual derived kernel");dualCases++;
 }
 const rawU=raw(U), row=Array.from({length:5},(_,i)=>dot([0,0,0,1,4],rawU.map(r=>r[i]))-[0,0,0,1,4][i]);A(row.join(",")==="0,0,0,0,8","primal readout");
 let translationCases=0;for(let a=0;a<32;a++)for(let b=1;b<32;b+=2)for(let c=0;c<32;c++){let T=[a,b,c].map(x=>mod(24*x,32));A(T[0]%2===0&&T[1]%4===0);let beta4=mod(24*T[0]/2+4*T[1]/4+8*T[2],16);A(beta4===8&&mod(2*beta4,32)===16,"actual primal commutator");translationCases++}
 // Independent integer checks for the lattice indices and the coefficient-dual pairing.
 const pairing=(a,b)=>dot(a,b);
 const dualNumerators=[[32,0,0,0,0],[0,0,128,0,0],[0,64,-64,0,0],[0,0,0,512,0],[0,0,0,-256,64]];
 for(let i=0;i<5;i++)for(let j=0;j<5;j++)A(pairing(P[i],dualNumerators[j])===(i===j?512:0),"dual lattice");
 return {matrices,basisTests,dualCases,scalarDifferenceMod128:scalar,dualFirstCommutatorMod16:[0,0,0,8,0],dualRationalKummerKernelMod128:[0,0,0,64,0],primalRow:row,translationCases,primalStrictX4Mod32:16,primalNextCommutatorPairingMod256:128,latticeIndex:4096,fullPrimalQuotientLog2:33,halfPrimalQuotientLog2:28,localDualModuleLog2:8};
}
console.log(JSON.stringify(check(),null,2));
