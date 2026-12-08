// E06 exact arithmetic and interval model checks. No Galois/prismatic/syntomic cohomology computed.
function run() {
  const cnt={parityWeights:0,evenUnit:0,realBounds:0,realDeterminants:0,markedIndex:0,topPowering:0,rootCharts:0};
  const ass=(c,m)=>{if(!c)throw Error(m)};
  const mod=(a,M)=>(a%M+M)%M;
  function inv(a,M){let x=mod(a,M),y=M,r=1n,s=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[r,s]=[s,r-q*s]}ass(x===1n,"nonunit");return mod(r,M)}
  function fact(n){let a=1n;for(let i=1;i<=n;i++)a*=BigInt(i);return a}
  function comb(n,r){return fact(n)/(fact(r)*fact(n-r))}
  function vp(a,p){if(!a)return Infinity;let r=0;while(a%p===0n){a/=p;r++}return r}
  const sumdiv=n=>{let s=0n;for(let i=1;i<=n;i++)if(n%i===0)s+=BigInt(i)**5n;return s};
  for(const p of [7n,11n,13n,17n,19n])for(let n=1;n<=3;n++){
    const M=p**BigInt(n);
    const alpha=-24n,beta=252n*inv(5n,M),cI=alpha-beta,cM=-alpha*inv(2n,M)-beta;
    ass(mod(inv(16n,M)*cM-cI,M)===mod(-3n*alpha,M),"l=2 coefficient");
    cnt.parityWeights++;
    for(let j=0;j<=4;j++)for(let a=0n;a<M&&a<31n;a++){
      const l=BigInt(1+(j%3)),b=mod(2n*a,M);
      const old=comb(4,j)*(2n*l)**BigInt(4-j)*4n**BigInt(j)*a**BigInt(j);
      const newer=inv(16n,M)*comb(4,j)*(4n*l)**BigInt(4-j)*4n**BigInt(j)*b**BigInt(j);
      ass(mod(old-newer,M)===0n,"square coefficient");cnt.parityWeights++;
    }
  }
  // Exact truncated local algebra (Z/p^3)[z,U]/(z^p-1,U^p-t).
  // After Phi_p(z)=0 the monomials (z-1)^i U^j have distinct valuations mod p(p-1).
  class Ring{
    constructor(p,d){this.p=p;this.d=d;this.P=BigInt(p);this.M=this.P**3n;this.t=this.P**BigInt(d);this.e=p*(p-1);this.stride=2*p-1;this.bits=BigInt((BigInt(p*p)*(this.M-1n)**2n).toString(2).length+1);this.mask=(1n<<this.bits)-1n;this.zero=Array(p*p).fill(0n);this.one=this.mono(0,0);this.pi=this.sub(this.mono(1,0),this.one)}
    mono(i,j,c=1n){let a=this.zero.slice();a[(i%this.p)*this.p+j%this.p]=mod(c*this.t**BigInt(Math.floor(j/this.p)),this.M);return a}
    add(a,b){return a.map((v,i)=>mod(v+b[i],this.M))}
    sub(a,b){return a.map((v,i)=>mod(v-b[i],this.M))}
    scale(a,c){return a.map(v=>mod(v*c,this.M))}
    pack(a){let x=0n;for(let i=0;i<this.p;i++)for(let j=0;j<this.p;j++)x+=a[i*this.p+j]<<(this.bits*BigInt(i*this.stride+j));return x}
    mul(a,b){let C=this.pack(a)*this.pack(b),out=this.zero.slice();for(let i=0;i<this.stride;i++)for(let j=0;j<this.stride;j++){let v=C&this.mask;C>>=this.bits;const q=(i%this.p)*this.p+j%this.p;if(v)out[q]=mod(out[q]+v*(j>=this.p?this.t:1n),this.M)}ass(C===0n,"pack");return out}
    power(a,n){let r=this.one;while(n){if(n%2n)r=this.mul(r,a);n>>=1n;if(n)a=this.mul(a,a)}return r}
    weighted(l,j,eps){let z=this.mono(0,l,BigInt(eps)),b=this.one,c=this.zero;
      for(let a=0;a<this.p;a++){c=this.add(c,b);b=this.mul(b,z)}
      c=this.mul(z,this.scale(c,inv(1n-BigInt(eps)*this.t**BigInt(l),this.M)));
      let out=this.one;for(let a=0;a<this.p;a++){const f=this.sub(this.one,this.mul(c,this.sub(this.mono(a,0),this.one)));out=this.mul(out,this.power(f,mod(BigInt(a)**BigInt(j),this.P)))}return out}
    val(a){let best=3*this.e;for(let j=0;j<this.p;j++)for(let i=0;i<this.p-1;i++){let x=0n;for(let r=i;r<this.p-1;r++)x+=(a[r*this.p+j]-a[(this.p-1)*this.p+j])*comb(r,i);x=mod(x,this.M);if(x)best=Math.min(best,this.e*vp(x,this.P)+this.p*i+this.d*(this.p-1)*j)}return best}
  }
  for(const p of [7,11,13,17])for(let d=1;d<=2;d++){
    const R=new Ring(p,d),P=BigInt(p),alpha=-24n,beta=mod(252n*inv(5n,P),P);
    let ai=mod(alpha-beta,P),ap=mod(inv(16n,P)*(-alpha*inv(2n,P)-beta),P);
    for(let j=1;j<=4;j++){
      const Z=R.mul(R.power(R.weighted(2,j,-1),ai),R.power(R.weighted(2,j,1),ap));
      const D=R.sub(Z,R.one),expected=p*(p-1-j)+2*d*(p-1);
      if(2*d<=j+1){
        ass(R.val(D)===expected,"even row depth");
        const lead=R.scale(R.mul(R.mono(0,2),R.power(R.pi,BigInt(p-1-j))),mod((ap-ai)*inv(fact(p-1-j),R.M),R.M));
        ass(R.val(R.sub(D,lead))>expected,"even row leading coefficient");
      }else ass(R.val(D)>p*p,"deep even row");
      cnt.evenUnit++;
      if(j===2*d-1){for(const l of [4,6])for(const eps of [1,-1]){ass(R.val(R.sub(R.weighted(l,j,eps),R.one))>p*p,"later rows");cnt.evenUnit++}}
    }
  }
  // Certified intervals for raw real central and adjacent row sums.
  const scale=10n**18n;
  const fl=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d),ce=(n,d)=>-fl(-n,d);
  for(const r of [3,4,5])for(const [P,Q] of [[1,1],[5,4],[3,2],[2,1],[4,1],[8,1]]){
    const L=60,lb=Array(8).fill(0n),ub=Array(8).fill(0n),p=BigInt(P),q=BigInt(Q);
    for(let m=0;m<=L;m++)for(let n=0;n<=L;n++){
      if(!m&&!n)continue;const a=BigInt(m*m)*q*q,b=BigInt(n*n)*p*p,D=a+b;
      const den=D**BigInt(r+1),f=q**BigInt(2*r)*D*scale,g=q**BigInt(2*r)*(a-b)*scale;
      const mult=(m?2:1)*(n?2:1),sign=m%2?-1:1;
      const h=n%2?sign:0,u=n%2?-1:1-sign;
      const coeff=[n%2?mult:0,n>0&&n%2===0?mult:0,h*mult,h*mult,u*mult,u*mult];
      const nums=[f,f,f,g,f,g];
      for(let i=0;i<6;i++)if(coeff[i]){const v=BigInt(coeff[i])*nums[i];lb[i]+=fl(v,den);ub[i]+=ce(v,den)}
    }
    const tail=ce(16n*scale,BigInt(2*r-2)*BigInt(L)**BigInt(2*r-2));
    for(let i=0;i<6;i++){lb[i]-=tail;ub[i]+=tail}
    ass(ub[0]<3n*scale&&4n*ub[1]<scale&&16n*lb[4]>15n*scale&&16n*lb[5]>55n*scale,"real row bounds");cnt.realBounds++;
    if(P<=2*Q){ass(lb[2]>0n&&ub[3]<0n,"twisted row signs");ass(lb[2]*lb[5]-ub[3]*lb[4]>0n,"difference minor");cnt.realDeterminants++}
  }
  for(let m=0;m<=12;m++)for(let s=0;s<=m;s++)for(const p of [7n,13n,31n]){
    const idx=p**BigInt(m-s),detM=p**BigInt(m-s);
    ass(idx===detM&&vp(idx,p)===m-s,"index");
    if(m>s){const r=p**BigInt(s);ass(vp(r,p)===s&&mod(p**BigInt(m-s)*r,p**BigInt(m))===0n&&mod(p**BigInt(m-s-1)*r,p**BigInt(m))!==0n,"marked order")}
    cnt.markedIndex++;
  }
  function series(p,t,prec,odd){const M=p**BigInt(prec);let v=0n;for(let n=1;n<=prec+2;n++){if(odd&&!(n%2))continue;const j=vp(BigInt(n),p),div=p**BigInt(j);const x=t**BigInt(n);ass(x%div===0n,"log denominator");v=mod(v+sumdiv(n)*(x/div)*inv(BigInt(n)/div,M),M)}return v}
  for(const p of [7n,11n,13n,17n,19n])for(let d=1;d<=2;d++)for(let a=1n;a<=3n;a++)for(const eps of [1n,-1n]){
    const t=p**BigInt(d)*a,prec=2*d+1,M=p**BigInt(prec);
    const F=series(p,t,prec,true),H=series(p,t*t,prec,false),H4=series(p,t**4n,prec,false);
    const w=mod(-16n*F,M),v=mod(-8n*(-eps*F-48n*H+24n*H4),M);
    ass(vp(w,p)===d&&vp(v,p)===d&&vp(mod(v+eps*inv(2n,M)*w,M),p)===2*d,"top valuations");
    const P=p**BigInt(d),shear=mod(-(v/P)*inv(w/P,p),p);
    ass(shear===mod(eps*inv(2n,p),p),"powering shear");cnt.topPowering++;
  }
  // Monic root/ratio algebras: exponent maps and unique residual roots.
  for(const p of [2n,3n,5n])for(let l=1;l<=4;l++){const M=p**BigInt(l);for(let a=0n;a<p;a++){ass(mod(a**M,p)===a,"radicial mod p");cnt.rootCharts++}for(let a=0n;a<7n;a++){ass(mod(p*a,p*M)/p===mod(a,M),"root exponent transition");cnt.rootCharts++}}
  return cnt;
}
console.log(JSON.stringify(run()));

function jointAffineChecks(){
  const mod=(x,m)=>(x%m+m)%m;
  const inv=(x,m)=>{let a=mod(x,m),b=m,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("nonunit");return mod(u,m)};
  const pow=(x,n,m)=>{if(n<0n){x=inv(x,m);n=-n}let y=1n;while(n){if(n%2n)y=mod(y*x,m);x=mod(x*x,m);n>>=1n}return y};
  const comb=(n,k)=>{let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n+1-i)/BigInt(i);return a};
  const ass=(c,m)=>{if(!c)throw Error(m)};
  let counts={jointLeading:0,jointRank:0,jointIndex:0};
  for(let p0 of [7,11,13,17,19]){
    const p=BigInt(p0);
    for(let A=1;A<=4;A++){
      const rows=Array.from({length:10},()=>Array(10).fill(0n));
      for(let j=0;j<=4;j++)for(let n=1;n<=2;n++){
        const s=5-j,d=A*s,M=p**BigInt(d+1);
        let b=comb(4,j);for(let a=0;a<j;a++)b*=BigInt(5-a);
        for(let v=1;v<=5;v++){
          const u=1n+p**BigInt(A)*BigInt(v);
          let P=0n;for(let m=-2;m<=3;m++){const c=(3-m)%2?-comb(5,m+2):comb(5,m+2);P+=c*BigInt(m)**BigInt(j)*pow(u,BigInt(n*m),M);}
          P=mod(comb(4,j)*P,M);
          const pd=p**BigInt(d);
          ass(P%pd===0n&&mod(P/pd,p)===mod(b*BigInt(n*v)**BigInt(s),p),"joint leading");
          counts.jointLeading++;
          for(let t=1;t<=2;t++)rows[(n-1)*5+j][(t-1)*5+v-1]=mod(BigInt(t)**BigInt(n)*P/pd,p);
        }
      }
      let rank=0;
      for(let j=0;j<10;j++){let i=rank;while(i<10&&!rows[i][j])i++;if(i===10)continue;[rows[rank],rows[i]]=[rows[i],rows[rank]];const q=inv(rows[rank][j],p);for(let k=j;k<10;k++)rows[rank][k]=mod(q*rows[rank][k],p);for(let z=rank+1;z<10;z++){const c=rows[z][j];for(let k=j;k<10;k++)rows[z][k]=mod(rows[z][k]-c*rows[rank][k],p);}rank++}
      ass(rank===10,"joint rank");counts.jointRank++;
      for(let D=1;D<=5;D++){let I=0;for(let n=1;n<=2;n++)for(let l=0;l<=4;l++)for(let j=0;j<=4-l;j++){const e=n*D+A*(5-j)-1-l;ass(e>=0,"exponent");I+=e}ass(I===45*D+110*A-70,"joint index");counts.jointIndex++}
    }
  }
  return counts;
}
console.log(JSON.stringify(jointAffineChecks()));
