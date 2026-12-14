\\ A-044 actual mixed projected readout with deck conjugation.
default(parisizemax,2000000000);default(realprecision,100);
main()={
 my(S=[2,3,5,7,17,43],mu=119/215,P,B,N,w,v,s,u,A,M,R,C,fac,pr,bits,sg,z,d,i,q,rows,ar,eta,ta,gen,T,mat,b,Sol);
 P=y^8-119*215^3*y^4-119*576*215^5; B=bnfinit(P,1);N=B.nf;
 if(#nfcertify(N),error("nf uncertified"));
 w=Mod(y,P);v=2*w/215;s=(v^4-8*mu)/(4*(1+mu));u=v^2/(2*(1+s));
 if(s^2!=mu||u^2!=s,error("field identity"));
 A=u*(160+215*s);eta=30*u;
 M=32*3*5*7*17*43; ar=vector(N.sign[1],j,1);
 R=bnrinit(B,[M,ar],1);C=R.cyc;print("ray cyclic factors ",C);print("class cyclic factors ",B.cyc);
 ta=Mod(-y,P);gen=R.gen;
 T=matrix(#C,#C,i,j,0);rows=matrix(#C,3,i,j,0);
 for(i=1,#C,
  if(valuation(C[i],2)==0,next);
  fac=idealfactor(N,gen[i]);
  for(k=1,matsize(fac)[1],pr=fac[k,1];if(M%pr.p==0,error("not coprime"));
   if(fac[k,2]%2,
    rows[i,1]=(rows[i,1]+1-nfislocalpower(N,pr,6*A,2))%2;
    rows[i,2]=(rows[i,2]+1-nfislocalpower(N,pr,15*A,2))%2;
    rows[i,3]=(rows[i,3]+1-nfislocalpower(N,pr,eta,2))%2
   )
  );
  T[,i]=bnrisprincipal(R,nfgaloisapply(N,ta,gen[i]),0);
  print("raygen ",i," order ",C[i]," bits ",rows[i,]," tau ",T[,i]~);
 );
 \\ Every odd-order generator has trivial psi, so its conjugation equation follows from that of the even-order generators.
 mat=matconcat([matdiagonal(C);4*matid(#C);T~-matid(#C)]);
 print("binary rows ",rows);print("tau mod8 ",lift(T%8));
 for(k=1,2,b=concat(concat(vectorv(#C,j,0),4*rows[,k]),4*rows[,3]);Sol=matsolvemod(mat,8,b);
  if(type(Sol)=="t_COL",print("candidate ",if(k==1,6,15)," provisional solution ",lift(Sol%8)),print("candidate ",if(k==1,6,15)," NO provisional solution"))
 );
 print("diagnostic only: exact principal relations needed to certify exclusion");
};
iferr(main(),err,print("FAIL ",err);quit(1));quit(0);
