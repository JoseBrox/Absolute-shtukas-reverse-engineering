// CP091 independent A55 binomial row and ray-distribution audit; A54 archive is input.
function audit(raw){
 const ok=(b,m)=>{if(!b)throw Error(m)};
 const mod=(a,m)=>((a%m)+m)%m;
 const choose=[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]];
 const inv=(a,m)=>{for(let x=1;x<m;x+=2)if(mod(x*a,m)===1)return x;throw Error("inverse")};
 const dual=(a,b,c,d)=>{let z=inv(mod(a*d-b*c,32),32);return Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>{let sum=0;for(let u=0;u<=4-i;u++){let v=j-u;if(v>=0&&v<=i)sum=mod(sum+choose[4-i][u]*choose[i][v]*d**(4-i-u)*(-c)**u*(-b)**(i-v)*a**v,32)}return mod(mod(z**4,32)*sum,32)}))};
 let matrices=0,basisTests=0;
 const scale=[4,1,2,1,4];
 for(let a=1;a<32;a+=2)for(let b=0;b<32;b+=2)for(let c=0;c<32;c+=2)for(let d=1;d<32;d+=4){
  let D=dual(a,b,c,d),chi=mod(a*d-b*c,4),k=mod(a*b/2,4);matrices++;
  for(let j=0;j<5;j++){let v=D.map(r=>mod(r[j]*scale[j],32));ok(v[0]%4===0&&v[4]%4===0&&v[2]%2===0,"stable");
    let q0=+(j===4),t0=j===2?2:j===3?-1:0;
    ok(mod(v[4]/4-q0-2*k*t0,8)===0,"q");ok(mod(v[2]-v[3]-chi*t0,4)===0,"t");basisTests++}
 }
 const take=p=>raw.split("\n").find(x=>x.startsWith(p)).slice(p.length).replace(/~$/,"");
 let data=JSON.parse(take("prime data ")),w=JSON.parse(take("chi10 lift ")),L=take("ray log columns ").slice(1,-1).split(";").map(x=>JSON.parse("["+x+"]"));
 let vals=data.slice(0,2).map((_,j)=>mod(L.reduce((s,r,i)=>s+r[j]*w[i],0),8));ok(vals.join(",")==="4,0","p11");
 const primes=[...new Set(data.map(x=>x[0]))],pairs=[];
 for(let p of primes){let idx=data.map((x,j)=>x[0]===p?j:-1).filter(j=>j>=0),f=idx.map(j=>data[j][2]);if(f.join(",")==="1,1,2"||f.join(",")==="2,2"&&p%4===3)pairs.push({p,i:idx[0],j:idx[1],f:f[0]})}
 const masks=["2dc04e","1818500","284850c","4448542","841854e","100dfc00","c0018500","360003c00","420018500"].map(x=>BigInt("0x"+x));let H=[0n];for(let x of masks)H=H.concat(H.map(y=>y^x));
 const pow=(a,e,p)=>{let v=1;for(a=mod(a,p);e;e>>=1,a=mod(a*a,p))if(e&1)v=mod(v*a,p);return v};
 const squareclasses=[-1,2,3,5,7,17,43];
 function bit(mask,p){let a=squareclasses.reduce((x,v,i)=>((mask>>i)&1)?mod(x*v,p):x,1);return +(pow(a,(p-1)/2,p)===p-1)}
 const allowed=new Set(H.filter(x=>[10,114].includes(Number((x>>7n)&127n))).map(x=>pairs.map(a=>a.f===1?4*bit(Number((x>>28n)&127n),a.p):0).join(",")));
 // Convolve difference-reading distributions in Z/8^9; each character is
 // independently chosen subject to parity, using the actual archived columns.
 let dist=new Map([["0,0,0,0,0,0,0,0,0",1]]);
 for(let i=0;i<13;i++){
   let step=pairs.map(a=>mod(L[i][a.j]-L[i][a.i],8)),opts=i<6?[w[i]%2,w[i]%2+2,w[i]%2+4,w[i]%2+6]:[0,4],next=new Map();
   for(let [key,count] of dist){let u=key.split(",").map(Number);for(let z of opts){let k=u.map((x,j)=>mod(x+step[j]*z,8)).join(",");next.set(k,(next.get(k)||0)+count)}}
   dist=next;
 }
 let n=0,n2=0,n9=0;
 for(let [key,count] of dist){n+=count;let u=key.split(",").map(Number);if(pairs.every((a,j)=>a.f!==2||u[j]===0))n2+=count;if(allowed.has(key))n9+=count}
 ok(n===524288&&n2===131072&&n9===32768,"ray counts");
 // Independent Hilbert and minus-one checks using rational valuations.
 let hilbert=[2,3,5,7,17,43,0].map(p=>{if(p===2){ok(mod(119*7,8)===1,"mu square mod8");return 0}if(p===0)return 0;let a=119,b=215,v=0;while(a%p===0){a/=p;v++}while(b%p===0){b/=p;v--}return mod(v,2)&&pow(2,(p-1)/2,p)===p-1?1:0});
 ok(hilbert.join(",")==="0,0,1,0,0,1,0","hilbert");
 return {matrices,basisTests,p11:vals,rayCharacters:n,distinctDifferenceVectors:dist.size,degreeTwoPairSurvivors:n2,allNinePairSurvivors:n9,hilbert};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
