// CP088-A: independent binomial expansion and modular lifting replay of A277 on its pinned matrices.
function run() {
 const ok=(b,m)=>{if(!b)throw Error(m)};
 const mod=(x,n)=>((x%n)+n)%n;
 const mul=(g,h)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,16));
 function inv(g){let [a,b,c,d]=g;let u=0;for(let i=1;i<16;i+=2)if(mod(i*(a*d-b*c),16)===1)u=i;ok(u,"inverse");return[d*u,-b*u,-c*u,a*u].map(x=>mod(x,16))}
 const choose=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]];
 function matrix(g){let [a,b,c,d]=g;return Array.from({length:5},(_,j)=>Array.from({length:5},(_,k)=>{let r=0;for(let i=0;i<=4-j;i++){let l=k-i;if(l>=0&&l<=j)r+=choose[4-j][i]*choose[j][l]*a**(4-j-i)*c**i*b**(j-l)*d**l}return mod((a*d-b*c)*r,16)}))}
 const act=(m,x,n=16)=>m.map(r=>mod(r.reduce((a,t,i)=>a+t*x[i],0),n));
 const eq=(x,y)=>x.every((v,i)=>v===y[i]);
 const key=x=>x.join(",");
 let bits=Array.from({length:32},(_,k)=>Array.from({length:5},(_,i)=>(k>>i)&1));
 function lifts(m){let V=[[0,0,0,0,0]],checks=0;for(let n=1;n<16;n*=2){let W=[];for(let v of V)for(let u of bits){let w=v.map((x,i)=>x+n*u[i]);checks++;if(eq(act(m,w,2*n),w))W.push(w)}V=W}return [V,checks]}
 let G=[];for(let a=1;a<16;a+=2)for(let b=0;b<16;b+=2)for(let c=0;c<16;c+=2)for(let d=1;d<16;d+=4)G.push(matrix([a,b,c,d]));
 let w0=[0,0,0,1,4],J=G.filter(m=>eq(act(m,w0),w0)),orb=[...new Map(G.map(m=>{let v=act(m,w0);return[key(v),v]})).values()];
 ok(J.length===128&&orb.length===16,"K1");
 let e3=new Map(),fixed=[],checks=0;
 for(let s of [1,3]){let B=[0,s,1,mod(-s,16)],ib=inv(B);let [F,I]=[[43,0,0,1],[1,2,0,1]].map(g=>{g=mul(mul(ib,g),B);return g[3]%4===1?g:g.map(x=>mod(-x,16))});let g=F;
 for(let j=0;j<8;j++){let [V,k]=lifts(matrix(g));checks+=k;let counts={};for(let v of V){let mask=v.reduce((s,x,i)=>s+((x&1)<<i),0);counts[mask]=(counts[mask]||0)+1;ok([0,2,8].includes(mask),"residual");if(mask===8)e3.set(key(v),v)}ok(counts[0]===512&&(j%2?counts[2]===512&&!counts[8]:counts[8]===512&&!counts[2]),"counts");fixed.push({s,j,counts});g=mul(g,I)}
 ok(eq(g,F),"I order")}
 let stabilizerChecks=0,orbitWitnesses=0;
 for(let v of e3.values()){let H=G.filter(m=>eq(act(m,v),v));stabilizerChecks+=G.length;ok(H.length===128,"stabilizer size");ok(orb.some(w=>H.every(m=>eq(act(m,w),w))),"conjugate");orbitWitnesses++}
 ok(e3.size===1024,"count");
 return {fixedRows:fixed,modularLiftChecks:checks,stabilizerChecks,orbitWitnesses,groupOrder:G.length};
}
console.log(JSON.stringify(run(),null,2));
