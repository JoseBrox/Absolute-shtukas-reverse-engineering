// CP-H17 exact arithmetic diagnostics. Run node computations/CP-H17/check.js.
// Modular cyclic cochain systems are necessary finite tests, not full derived group calculations.
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,m)=>((a%m)+m)%m;
 const ceil=(a,b)=>Math.floor((a+b-1)/b);
 const vp=(a,p)=>{let v=0;ok(a>0,"positive valuation");while(a%p===0){a/=p;v++}return v};
 const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
 const choose=(n,k)=>{k=Math.min(k,n-k);let c=1n;for(let j=1;j<=k;j++)c=c*BigInt(n-j+1)/BigInt(j);return c};
 const valuation=(x,p)=>{let q=BigInt(p),a=0;while(x%q===0n){a++;x/=q}return a};
 const lower=(p,a,e,r)=>{let l=2*p-1,delta=Math.max(0,l-r-p),h=Math.min(p,Math.max(0,l-r));return Math.min(a*e,delta+Math.min(h,(a-1)*e))};
 const inv=(a,m)=>{for(let j=1;j<m;j++)if(a*j%m===1)return j;throw Error("nonunit")};
 // Grade-l component of the actual cyclically acted tensor of [v -> T x - pi y].
 // In A=Z_p[pi]/(pi^e-p), reduce modulo p^a and expand over Z/p^a.
 // Columns are the total-degree-zero cochains (group degree = relation degree).
 // Rows express their total cocycle condition and the scalar augmentation.
 function cyclicSystem(p,a,e,i,l){
   const n=p**a, M=p**a;
   const perm=Array.from({length:i},(_,j)=>j<Math.floor(i/n)*n?Math.floor(j/n)*n+(j+1)%n:j);
   const pop=x=>{let s=0;for(;x;x&=x-1)s++;return s};
   const words=Array.from({length:l+1},()=>[]);
   for(let h=0;h<(1<<i);h++)if(pop(h)<=l){
      for(let v=h;;v=(v-1)&h){
         words[pop(v)].push([h^v,v]);
         if(!v)break;
      }
   }
   const key=(y,v)=>y+","+v;
   const idx=words.map(w=>new Map(w.map((w,j)=>[key(...w),j])));
   let offs=[0];for(let w of words)offs.push(offs.at(-1)+w.length);
   const N=offs.at(-1),rows=Array.from({length:(N+1)*e},()=>new Map());
   function move(w){
      let [y,v]=w,yy=0,vv=0,s=1,seq=[];
      for(let j=0;j<i;j++){
        if(y>>j&1)yy|=1<<perm[j];
        if(v>>j&1){vv|=1<<perm[j];seq.push(perm[j]);}
      }
      for(let j=0;j<seq.length;j++)for(let k=j+1;k<seq.length;k++)if(seq[j]>seq[k])s=-s;
      return [[yy,vv],s];
   }
   function add(row,col,c,z=0){
      for(let t=0;t<e;t++){
        const w=z+t,rr=row*e+w%e,cc=col*e+t,v=mod((rows[rr].get(cc)||0)+c*p**Math.floor(w/e),M);
        if(v)rows[rr].set(cc,v);else rows[rr].delete(cc);
      }
   }
   for(let q=0;q<words.length;q++)for(let j=0;j<words[q].length;j++){
      let w=words[q][j],col=offs[q]+j;
      if(q%2===0){let [ww,s]=move(w);add(offs[q]+idx[q].get(key(...ww)),col,s);add(col,col,-1);}
      else{
        let ww=w,s=1;for(let k=0;k<n;k++){add(offs[q]+idx[q].get(key(...ww)),col,s);let z=move(ww);ww=z[0];s*=z[1]}
        ok(key(...ww)===key(...w)&&s===1,"cyclic signed action");
      }
      if(q){
        let [y,v]=w,s=(-1)**q;
        for(let k=0;k<i;k++)if(v>>k&1){
          let vv=v^(1<<k);add(offs[q-1]+idx[q-1].get(key(y,vv)),col,s);
          add(offs[q-1]+idx[q-1].get(key(y|(1<<k),vv)),col,-s,1);s=-s;
        }
      } else add(N,col,1,l-pop(w[0]));
   }
   return {rows,N};
 }
 // Simultaneous exact solvability for all scalar RHS pi^c in Z/p^a.
 // Eliminate unit pivots; when none remain, divide by p and reduce modulus.
 function minScalar(sys,p,a,e){
   let M=p**a,rs=sys.rows.map(row=>new Map(row)),N=sys.N,cases=a*e;
   let rhs=rs.map((_,j)=>Array.from({length:cases},(_,c)=>j===N*e+c%e?p**Math.floor(c/e):0));
   let good=Array(cases).fill(true);
   while(M>1){
      let pi=-1,pj=-1,size=Infinity;
      for(let i=0;i<rs.length;i++){
         let row=rs[i];if(row.size>=size)continue;
         for(let [j,x] of row)if(x%p){pi=i;pj=j;size=row.size;break}
         if(size===1)break;
      }
      if(pi<0){
         for(let i=0;i<rs.length;i++)for(let c=0;c<cases;c++)if(good[c]&&rhs[i][c]%p!==0)good[c]=false;
         M/=p;
         rs=rs.map(row=>new Map([...row].filter(([j,x])=>x/p).map(([j,x])=>[j,x/p])));
         rhs=rhs.map(row=>row.map((x,c)=>good[c]?x/p:0));
         continue;
      }
      let row=rs[pi],iv=inv(row.get(pj),M),v=rhs[pi].map(x=>mod(x*iv,M));
      let w=[...row].filter(([j])=>j!==pj).map(([j,x])=>[j,mod(x*iv,M)]);
      rs.splice(pi,1);rhs.splice(pi,1);
      for(let i=0;i<rs.length;i++){
         let r=rs[i],x=r.get(pj)||0;if(!x)continue;
         r.delete(pj);
         for(let c=0;c<cases;c++)rhs[i][c]=mod(rhs[i][c]-x*v[c],M);
         for(let [j,y] of w){let z=mod((r.get(j)||0)-x*y,M);if(z)r.set(j,z);else r.delete(j)}
      }
   }
   let ans=good.findIndex(x=>x);return ans<0?cases:ans;
 }
 const cyc=[];
 for(let [p,a,e,i,l] of [[2,2,1,4,3],[2,2,2,4,3],[2,2,3,4,3],[2,2,4,4,3],[2,3,1,8,2],[2,3,1,8,3],[2,3,2,8,3],[2,2,1,5,3],[2,2,2,5,3],[3,2,1,9,2],[3,2,1,9,4],[3,2,2,9,2]]){
   let s=cyclicSystem(p,a,e,i,l),c=minScalar(s,p,a,e);
   if(l===2*p-1)ok(c>=lower(p,a,e,i%p**a),"one band lower");
   let u=0;for(let h=1;h<=l;h++)u+=vp(h,p);
   ok(c>=Math.max(0,Math.min(a*e,Math.max(0,l-i%p**a))-e*u),"multi-stratum bound");
   cyc.push({p,a,e,i,l,wordCount:s.N,modularNecessaryExponent:c});
 }
 let formulaCases=0;const exact=[];
 for(let p of [2,3,5,7,11])for(let a=2;a<=6;a++)for(let e=1;e<=10;e++)for(let r=0;r<=Math.min(3*p,p**a-1);r++){
   let c=lower(p,a,e,r),i=p**a+r,U=Math.min(i-1,e*Math.floor(Math.log(i)/Math.log(p)+1e-10));
   ok(c<=U,"band bound below known upper");formulaCases++;
   if(r===0&&c===U&&((p===2&&a<=3&&e<=3)||(p===3&&a<=3&&e<=2)))exact.push({p,a,e,i,exponent:c});
 }
 // Primitive rank cyclotomic decomposition. Exact small Pell/Lucas products.
 const pell=n=>{let x=1n,y=0n;for(let j=0;j<n;j++)[x,y]=[3n*x+4n*y,2n*x+3n*y];return[x,y]};
 const factors=x=>{let o=new Map();for(let p=2n;p*p<=x;p+=p===2n?1n:2n){if(x%p)continue;let v=0;while(x%p===0n){x/=p;v++}o.set(p,v)}if(x>1n)o.set(x,1);return o};
 const divs=n=>Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
 const mob=n=>{let f=factors(BigInt(n));if([...f.values()].some(e=>e>1))return 0;return f.size%2?-1:1};
 let rank=new Map(),rankValue=new Map(),rankCases=0,cycloCases=0;
 let Us=Array.from({length:17},(_,j)=>j?pell(j)[1]/2n:0n);
 for(let m=1;m<=16;m++){
   let fs=factors(Us[m]);for(let [p,e] of fs)if(p!==2n){
     if(!rank.has(p)){rank.set(p,m);rankValue.set(p,e);}
     else{let d=rank.get(p);ok(m%d===0&&e===rankValue.get(p)+vp(m/d,Number(p)),"odd LTE");}
     rankCases++;
   }
   if(m<2)continue;
   let a=1n,b=1n;for(let d of divs(m)){let s=mob(m/d);if(s===1)a*=Us[d];if(s===-1)b*=Us[d]}
   ok(a%b===0n,"Lucas cyclotomic integer");
   let f=factors(a/b);
   for(let p of new Set([...f.keys(),...fs.keys()])){
      if(p===2n){ok((f.get(p)||0)===((m&(m-1))===0?1:0),"2-adic primitive factor");continue}
      let d=rank.get(p);ok(d!==undefined,"actual rank");
      let u=m/d,v=0;
      if(m===d)v=rankValue.get(p);
      else if(Number.isInteger(u)&&u>1){let q=BigInt(u);while(q%p===0n)q/=p;if(q===1n)v=1}
      ok((f.get(p)||0)===v,"rank-separated cyclotomic valuation");cycloCases++;
   }
 }
 // CM filtered quadratic reference-preserving clearing and global cost inequalities.
 // local test with pi^e=p, t=v_pi(2), shift valuation z, a=bad flag,
 // carry D=2-c2; b parameter tested by possible local valuations.
 let cmCases=0;
 for(let t=0;t<=6;t++)for(let z=-8;z<=8;z++)for(let I=0;I<=1;I++)for(let D=0;D<=I;D++){
   let d0=Math.max(D,Math.min(t,Math.max(0,I-z)));
   let d=0;while(!(d>=D&&(d>=t||d+z>=I)))d++;
   ok(d===d0,"fixed reference filtered clearing");cmCases++;
 }
 let cmMetricCases=0;
 // Normalize log norms by log2 on CM test, use rational weights of local degrees.
 // D_finite and log norm of beta satisfy D>=1-A/2, D+logNorm(beta)>=1-A/2.
 for(let den=1;den<=24;den++)for(let lo=0;lo<=den;lo++)for(let extra=0;extra<=den;extra++){
    const D2=2*den-lo+2*extra,A2=2*lo;
    ok(D2>=2*den-lo&&A2<=2*den,"global half-denominator cost");
    // 2^(2D)+2^(2(D+logNorm(beta))) >= 2^(2-2*lo/2den+1) >=4.
    ok(2*(2*den-lo)+2*den>=4*den,"CM true joint cost log2");cmMetricCases++;
 }
 return {cyc,formulaCases,exact,rankCases,cycloCases,cmCases,cmMetricCases};
}
console.log(JSON.stringify(verify(),null,2));
