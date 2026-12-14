// CP091: exact depth/order, forced Bockstein coefficient and refinement controls for the selected Hodge summand.
function check(){
const ok=(b,m)=>{if(!b)throw Error(m)};
const min=(...xs)=>xs.reduce((a,b)=>a<b?a:b);
let cases=0,orders={},bockstein=0,refinementLoss=0,unitChecks=0,cutoff=0,first=[],smallHodgeRows=0;
for(let n=3;n<=8;n++){
  let M=5n**BigInt(n);
  for(let N1=2;N1<n;N1++)for(let N2=1;N2<N1;N2++){
    let G=5n**BigInt(n-N2),h=5n**BigInt(n-N1),s=N1-N2,k=5n**BigInt(s),L2=5n**BigInt(N2),L1=5n**BigInt(N1);
    ok(h*k===G&&G*L2===M&&L2*k===L1,"parameters");
    for(let v of [1n,2n,5n,11n,min(M-1n,L2),M-1n,M]){
      let depth=min(M*BigInt(s),G*v);
      let exponent=depth>v?Number((depth-v+M-1n)/M):0;
      // Exact minimal exponent p^a killing the selected q_T coefficient Z
      // modulo the two monomial ideals (5^s,Z^G), in a free root DVR module.
      let j=0;while(v+M*BigInt(j)<depth)j++;
      ok(j===exponent,"order");
      if(v<M)ok(j>=1,"nonzero");
      cases++;orders[j]=(orders[j]||0)+1;
      if(v<=L2){ok(G*v<=M&&j===1,"low order5");smallHodgeRows++;
        let a=M*BigInt(N2)-(G-1n)*v;
        ok(a>=v&&a<M*BigInt(N2),"Bockstein depth");
        // q_R -> (Z^G,-G Z^(G-1)); proposed coefficient of q_R
        // has exactly the leading depth of (L2 Z)/(Z^G).
        ok(a+G*v===M*BigInt(N2)+v,"first component");
        ok(a+(G-1n)*v+M*BigInt(n-N2)===M*BigInt(n),"second component");
        ok((G%k)===0n,"second Bockstein term zero");
        bockstein++;
        for(let r=1;r<=3;r++){let Q=5n**BigInt(r),Mp=Q*M,Gp=Q*G;
           ok(Mp*BigInt(r)+Q*v>=Gp*v,"inherited dlog loss");refinementLoss++}
      }
    }
    // AP210 cutoff contradicts AP209 direct phase visibility on the same forward unit.
    ok(5n*L1<4n*M*BigInt(N2),"forward exclusion");cutoff++;
  }
}
function fac(n){let a=1;for(let i=2;i<=n;i++)a*=i;return a}
function C(n,j){return fac(n)/fac(j)/fac(n-j)}
for(let ell=1;ell<=40;ell++)if(ell%5)for(let j=1;j<=4;j++){
  let c=C(4,j)*(2*ell)**(4-j)*j*fac(j-1)*4**j;
  ok(c%5!==0,"mixed unit");unitChecks++;
}
return {scope:"exact scalar valuation and unit checks; actual derived Hodge and syntomic classes justified symbolically",cases,orders,smallHodgeRows,bockstein,refinementLoss,unitChecks,cutoff};
}
console.log(JSON.stringify(check(),null,2));
