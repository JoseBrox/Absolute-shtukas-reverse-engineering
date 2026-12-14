\\ A-044 quartic subfield Bockstein constraints, with actual CRT ideles.
default(parisizemax,2000000000);default(realprecision,100);
main()={
 my(S=[2,3,5,7,17,43],mu=119/215,P,B,N,u,s,A0,eta,b8,M,R,C,ar,F,PS,L=List(),D=List(),pr,r,bits,rank=0,rows=List(),rhs=List(),loc=List(),n,x,sg,v,hil,mat,bb,rr,signs,cert);
 P=y^4-119*215^3; if(!polisirreducible(P),error("field reducible"));B=bnfinit(P,1);N=B.nf;
 if(#nfcertify(N),error("nf uncertified"));print("base disc ",N.disc," signature ",N.sign," class ",B.cyc);
 u=Mod(y,P)/215;s=u^2;if(u^4!=mu,error("field identity"));
 A0=2*(1+s)*(160+215*s);eta=30*u;b8=2*u*(1+s);
 M=32*3*5*7*17*43;ar=vector(N.sign[1],j,1);R=bnrinit(B,[M,ar],0,4);C=R.cyc;print("mod4 ray cyclic factors ",C);
 F=idealfactor(N,M);PS=Vec(F[,1]);n=#PS;
 for(i=1,n+N.sign[1],
   v=vector(n,j,if(j==i,-1,1));sg=vector(N.sign[1],j,if(n+j==i,-1,1));
   x=idealchinese(N,[F,sg],v);
   for(j=1,n,if(nfeltval(N,nfbasistoalg(N,x)-v[j],PS[j])<F[j,2],error("CRT mismatch")));
   if(nfeltsign(N,x)!=sg,error("CRT signs"));
   if(i<=n,hil=nfhilbert(N,b8,eta,PS[i]);listput(loc,[PS[i].p,PS[i].e,PS[i].f,hil]),hil=if(nfeltsign(N,b8,i-n)<0&&nfeltsign(N,eta,i-n)<0,-1,1);listput(loc,["real",i-n,hil]));
   r=bnrisprincipal(R,idealhnf(N,x),0);listput(rows,r);listput(rhs,1-hil)
 );
 print("local symbols ",Vec(loc));print("local ray columns ",Mat(Vec(rows)));print("local rhs ",Vec(rhs));
 forprime(p=11,500,if(M%p==0,next);
   F=idealprimedec(N,p);for(j=1,#F,pr=F[j];r=bnrisprincipal(R,pr,0);
    bits=[1-nfislocalpower(N,pr,6*A0,2),1-nfislocalpower(N,pr,15*A0,2)];
    listput(L,r);listput(D,[p,j,pr.f,bits]));
   rank=matrank(Mod(Mat(Vec(L)),2));if(rank==#C,break)
 );
 print("rank mod2 ",rank);print("prime data ",Vec(D));print("prime ray columns ",Mat(Vec(L)));
 mat=matconcat([matdiagonal(C);2*Mat(Vec(L))~;Mat(Vec(rows))~]);
 for(k=1,2,bb=concat(concat(vectorv(#C,j,0),vectorv(#D,j,2*D[j][4][k])),Vec(rhs)~);rr=matsolvemod(mat,4,bb);if(type(rr)=="t_COL",print("candidate ",if(k==1,6,15)," provisional solution ",lift(rr%4)),print("candidate ",if(k==1,6,15)," NO provisional solution")));
 cert=bnfcertify(B);print("BNF certification ",cert);
 if(cert!=1,error("BNF not certified"));
};
iferr(main(),err,print("FAIL ",err);quit(1));quit(0);
