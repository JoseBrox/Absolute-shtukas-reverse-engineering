// CP-T07 additional exact entropy and deck-depth diagnostics.
function extra(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const prod=a=>a.reduce((z,x)=>z*BigInt(x)**BigInt(x),1n);
 // Exact entropy certificate, N=4, ell=3, c=3/20. Common denominator 360.
 const P=[138,99,72,51],Q=[136,104,68,52];
 ok(prod(P)<prod(Q),"strict shifted-type vs joint-Newton bound");
 // Mixture of actual shifted tuples 003,012,111 (cost 0), 023,113,122 (cost 1).
 const edges=[[0,0,3],[0,1,2],[1,1,1],[0,2,3],[1,1,3],[1,2,2]],weights=[13,18,3,2,2,2];
 let counts=[0,0,0,0];for(let j=0;j<edges.length;j++)for(let i of edges[j])counts[i]+=weights[j];
 ok(counts.every((x,i)=>3*x===P[i]),"actual marginal");
 ok(weights.slice(3).reduce((a,b)=>a+b,0)===6&&weights.reduce((a,b)=>a+b,0)===40,"cost");
 // Gibbs distribution Q: ratios e^{-t-u/2},e^{-t-u},e^{-t-u/2}.
 ok(Q[0]*Q[3]===Q[1]*Q[2]&&Q[1]**2>Q[0]*Q[2]&&Q[2]*Q[0]**2>Q[1]**3,"positive multipliers");
 ok(Q.reduce((a,x,i)=>a+x*i,0)*10===360*11,"digit moment");
 ok(Q.reduce((a,x,i)=>a+x*[0,1,3,4][i],0)*30===360*43,"Smith moment");
 let paths=0;
 for(let n=3;n<=10;n++){let M=5**n;for(let N2=1;N2<n-1;N2++)for(let N1=N2+1;N1<n;N1++){
  let h=5**(n-N1),G=5**(n-N2),s=N1-N2;
  for(let v of [1,2,5])if(G*v<=M){
   let d=h*v,Dhi=v*(2*M-1);
   ok(d<=M&&v<d&&Dhi*M>=d&&Dhi>d,"deck quotient");
   for(let c=s;c<=n;c++){let depth=M*c-d+v;ok(depth<M*c&&depth+M>=M*c,"finite detector order five");paths++}
  }
 }}
 return {entropy:6,paths}
}
console.log(JSON.stringify(extra()));
