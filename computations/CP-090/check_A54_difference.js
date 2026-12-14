// CP090 independent finite replay of A54's archived ray matrix, finite field factor degrees, quadratic signs and affine projection.
// This does not independently execute PARI/BNF or certify the underlying actual representation.
function check(raw){
 const ok=(b,m)=>{if(!b)throw Error(m)};
 const take=p=>raw.split("\n").find(x=>x.startsWith(p)).slice(p.length).replace(/~$/,"");
 let C=JSON.parse(take("mod8 quartic ray cyclic ")),data=JSON.parse(take("prime data ")),w=JSON.parse(take("chi10 lift ")),L=take("ray log columns ").slice(1,-1).split(";").map(x=>JSON.parse("["+x+"]"));
 let masks=L.map(r=>r.reduce((s,x,j)=>s|((BigInt(x)&1n)<<BigInt(j)),0n)),rank=0;
 for(let j=0;j<data.length;j++){let i=masks.findIndex((x,k)=>k>=rank&&((x>>BigInt(j))&1n)!==0n);if(i<0)continue;[masks[rank],masks[i]]=[masks[i],masks[rank]];for(let k=rank+1;k<masks.length;k++)if((masks[k]>>BigInt(j))&1n)masks[k]^=masks[rank];rank++;}
 ok(rank===13,"rank");ok(C.every((x,i)=>x*w[i]%8===0),"orders");ok(take("BNF certification ")==="1","archived certificate");
 const mod=(a,p)=>(a%p+p)%p;
 const mpow=(a,e,p)=>{let r=1;for(;e;e=Math.floor(e/2),a=mod(a*a,p))if(e%2)r=mod(r*a,p);return r};
 const trim=a=>{while(a.length&&a[a.length-1]===0)a.pop();return a};
 function rem(a,b,p){a=a.slice();while(a.length>=b.length){let k=a.length-b.length,c=mod(a[a.length-1]*mpow(b[b.length-1],p-2,p),p);for(let i=0;i<b.length;i++)a[k+i]=mod(a[k+i]-c*b[i],p);trim(a)}return a}
 function gcd(a,b,p){while(b.length){[a,b]=[b,rem(a,b,p)]}return a}
 function mul(a,b,P,p){let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j],p);return rem(trim(c),P,p)}
 function pow(a,e,P,p){let r=[1];for(;e;e=Math.floor(e/2),a=mul(a,a,P,p))if(e%2)r=mul(r,a,P,p);return r}
 let primes=[...new Set(data.map(x=>x[0]))],factorChecks=0,parityChecks=0;
 for(let p of primes){let P=[mod(-119*215**3,p),0,0,0,1],x=[0,1],factors=[],counts=[0,0,0,0,0];for(let j=1;j<=4;j++){x=pow(x,p,P,p);let d=x.slice();while(d.length<2)d.push(0);d[1]=mod(d[1]-1,p);let deg=gcd(P,trim(d),p).length-1;for(let i=1;i<j;i++)if(j%i===0)deg-=i*counts[i];ok(deg%j===0,"factor count");counts[j]=deg/j;for(let i=0;i<counts[j];i++)factors.push(j)}let target=data.filter(x=>x[0]===p).map(x=>x[2]).sort((a,b)=>a-b);ok(factors.join(",")===target.join(","),"factor degrees "+p);factorChecks++}
 for(let j=0;j<data.length;j++){let [p,,f,v]=data[j],expected= f%2&&mpow(10,(p-1)/2,p)===p-1?1:0;ok(v===expected,"quadratic local character");ok((L.reduce((s,r,i)=>s+r[j]*w[i],0)&1)===expected,"parity "+j);parityChecks++}
 // replay affine projection from A54's pinned packed basis and two cosets
 let B=["2dc04e","1818500","284850c","4448542","841854e","100dfc00","c0018500","360003c00","420018500"].map(x=>BigInt("0x"+x)),bases=["120858602","1209bba02"].map(x=>BigInt("0x"+x)),P=new Set();for(let x of bases)for(let k=0;k<1<<B.length;k++){let y=x;for(let i=0;i<B.length;i++)if(k>>i&1)y^=B[i];P.add(Number((y>>7n)&127n))}
 let proj=[...P].sort((a,b)=>a-b);ok(proj.join(",")==="6,12,116,126","affine projection");
 return {rank,parityChecks,factorChecks,affineProjection:proj,actualArchivedCertificate:take("BNF certification ")};
}
console.log(JSON.stringify(check(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
