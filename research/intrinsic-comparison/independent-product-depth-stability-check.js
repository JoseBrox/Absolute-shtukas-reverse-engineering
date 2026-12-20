
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
const rk=x=>{const n=pop(x);if(n===0||(n&(n-1)))throw Error('not a subspace size');return 31-Math.clz32(n)};
const spaces=[];
for(let m=1;m<256;m+=2){
 let ok=true;for(let i=0;i<8;i++)if(m&(1<<i))for(let j=0;j<8;j++)if((m&(1<<j))&&!(m&(1<<(i^j))))ok=false;
 if(ok)spaces.push(m);
}
const isSub=(x,y)=>(x&y)===x;
const chains=[];
for(const u of spaces)for(const v of spaces)if(isSub(v,u))chains.push([255,u,v,1]);
const dist=(u,v)=>rk(u)+rk(v)-2*rk(u&v);
function pair(a,b){const p=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++){
 const m=rk(a[i]&b[j])-rk(a[i+1]&b[j])-rk(a[i]&b[j+1])+rk(a[i+1]&b[j+1]);
 if(m<0)throw Error('nonnegative cells');
 p.push(m);
}if(p.reduce((a,b)=>a+b,0)!==3)throw Error('normalized mass sum');return p}
const laws=chains.map(a=>chains.map(b=>pair(a,b)));
let checks=0,sharpPositive=0;
for(let j=0;j<chains.length;j++)for(let i=0;i<chains.length;i++)for(let k=0;k<chains.length;k++){
 const bound=dist(chains[i][1],chains[k][1])+dist(chains[i][2],chains[k][2]);
 const sum=laws[i][j].reduce((z,v,t)=>z+Math.abs(v-laws[k][j][t]),0);
 if(sum>2*bound)throw Error('TV bound');
 if(sum===2*bound && bound>0)sharpPositive++;checks++;
}
text({spaces:spaces.length,chains:chains.length,checks,sharpPositive});