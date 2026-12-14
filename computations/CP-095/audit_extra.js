// CP-095: independent finite controls of A60 subgroup/index and row, T31 entropy and E38 schedule.
function audit(){
const ass=(x,m)=>{if(!x)throw Error(m||"assert")},mod=(x,m)=>(x%m+m)%m;
function groups(m){let A=[];for(let a=1;a<m;a+=2)for(let b=0;b<m;b+=2)for(let c=0;c<m;c+=2)for(let d=1;d<m;d+=4)A.push([a,b,c,d]);return A}
function product(g,h,m){return [g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,m))}
const H=([a,b,c,d])=>c%16===0&&mod(a*(b+d),8)===1,J=([a,b,c,d])=>c%16===0&&[1,7].includes(a%8)&&d%8===1&&mod(b-a+1,8)===0;
let G16=groups(16),G32=groups(32),H32=G32.filter(H),J32=G32.filter(J),J16=G16.filter(J),closure=0;
ass(G16.length===2048&&H32.length===1024&&J32.length===256&&J16.length===16);
for(let [S,f] of [[H32,H],[J32,J]])for(let g of S)for(let h of S){ass(f(product(g,h,32)),"subgroup closure");closure++;}
for(let c of [4,8]){let row=[4*c**3+4*c**4,3*c*c+4*c**3,2*c+4*c*c,4*c,0].map(x=>x%256);ass(row.join(",")===(c===4?"0,48,72,16,0":"0,192,16,32,0"))}
const pow=(a,b)=>BigInt(a)**BigInt(b);
ass(pow(138,138)*pow(99,99)*pow(72,72)*pow(51,51)<pow(136,136)*pow(104,104)*pow(68,68)*pow(52,52),"entropy");
let e37=0,e38=0,e232=0,total=0;
for(let n=3;n<=24;n++)for(let N2=1;N2<n-1;N2++)for(let N1=N2+1;N1<n;N1++){let s=N1-N2,nu=n-N1;total++;if(N2>=2*(s+nu)+4)e37++;if(N2>=2*(s+nu)+3)e232++;if(N2>=2*(s+Math.ceil(nu/2))+3)e38++;}
ass(e37===105&&e232===126&&e38===187);
return {G16:G16.length,H32:H32.length,J32:J32.length,J16:J16.length,fieldIndex:G16.length/J16.length,subgroupClosureChecks:closure,commutatorRows:2,strictEntropyIntegerComparison:1,precisionSchedules:total,e37,e232,e38};
}
console.log(JSON.stringify(audit(),null,2));
