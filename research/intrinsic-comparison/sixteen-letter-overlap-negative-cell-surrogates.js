const result=(()=>{
const ts=[-5,-3], pair=[], ud=[];
const y=(a,b)=>-6+2*(a+b);
const U=(p,q,r)=>p+q>=1+r;
const H=Array.from({length:2},()=>Array(3).fill(0));
for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let r=0;r<2;r++)H[Number(U(a,b,r))][a+b]++;
if(JSON.stringify(H)!=='[[2,2,0],[0,2,2]]')throw Error('reference mismatch');
for(let i=0;i<2;i++)for(let j=0;j<2;j++){
 let source=0,aux=0;
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++)
 for(let p=0;p<2;p++)for(let q=0;q<2;q++)for(let r=0;r<2;r++){
  source+=Number(y(a,b)>ts[i]&&y(a,c)>ts[j]);aux+=Number(y(p,q)>ts[i]&&y(p,r)>ts[j]);
 }
 if(source!==aux)throw Error('D-only mismatch');pair.push([source,aux,64]);
}
for(let j=0;j<2;j++){
 let source=0,aux=0;
 for(let a=0;a<2;a++)for(let c=0;c<2;c++)for(let p=0;p<2;p++)for(let q=0;q<2;q++)for(let r=0;r<2;r++)for(let w=0;w<2;w++){
  source+=Number(U(p,q,w)&&y(a,c)>ts[j]);aux+=Number(U(p,q,w)&&y(p,r)>ts[j]);
 }
 ud.push([source,aux,64]);
}
if(JSON.stringify(ud)!=='[[24,28,64],[8,12,64]]')throw Error('U/D mismatch');
return {H,pair,ud};

})();
console.log(JSON.stringify(result,null,2));
