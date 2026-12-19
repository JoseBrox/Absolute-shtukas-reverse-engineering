const result=(()=>{
let out=[];
for(const m of [1,2,3,4,5,6,7,8,9,10,12,16,19,24,31]){
 let tab=Array(m**3).fill(0);
 for(let a=0;a<m;++a)for(let b=0;b<m;++b)for(let c=0;c<m;++c)
 for(let s=0;s<8;++s){
  let x=s&1,y=(s>>1)&1,z=(s>>2)&1;
  let u=(a+b+x*y)%m,v=(a+c+x*z)%m,w=(b+c+y*z)%m;
  tab[(u*m+v)*m+w]++;
 }
 if(!tab.every(x=>x===8))throw Error('triangle not uniform '+m);
 out.push([m,tab.length,tab[0]]);
}
const sites=[[0,0],[0,1],[1,0],[1,1]];
const h=(a,b)=>1-2*((a[0]+b[0]+a[1]*b[1])%2);
let moment=0;
for(const a of sites)for(const b of sites)for(const c of sites)for(const d of sites)
 moment+=h(a,b)*h(b,c)*h(c,d)*h(d,a);
if(moment!==128)throw Error('degree-four centered product check');
return {out,cycle:[moment,4**4]};

})();
console.log(JSON.stringify(result,null,2));
