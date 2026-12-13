\\ Verify only the explicit quadratic extension, not a class group.
default(parisizemax, 2000000000);
main()={
 my(P=y^16-2304*y^14+2547936*y^12-2155382784*y^10+1923627159936*y^8-721934430289920*y^6+102109223550597120*y^4+12028459768941772800*y^2+1482955601072505753600,
 T=x^2 + (-6856858129276898612863/23104156833377701049710352793600*y^15 - 2553357983734177157/223935805311486892053626880*y^14 + 9439302423805497882259253/15402771222251800699806901862400*y^13 + 166007300768394556057/6220439036430191445934080*y^12 - 20778311933265371096391151/35654563014471760879182643200*y^11 - 31065463803719651477063/1036739839405031907655680*y^10 + 31055901971910026005031905463/71309126028943521758365286400*y^9 + 734923764157399954967107/28798328872361997434880*y^8 - 64632796917008972557995448511/165067421363295189255475200*y^7 - 108907646344749941299849663/4799721478726999572480*y^6 + 84739574927131965056911297673/1535510896402745946562560*y^5 + 1187651333833354095742043899/133325596631305543680*y^4 + 39739318900443559481527707493/969388192173450723840*y^3 - 139938863057272901665092683/103353175683182592*y^2 - 623017492258298517152059552451/33064403453978164224*y - 419989482357575396051024361/2870921546755072),S=[2,3,5,7,17,43],N,C,PS,D,rad,vals,want,fac);
 addprimes([2,3,5,7,11,17,43,191,349,1069,47513]);
 if(!polisirreducible(P),error("base reducible"));N=nfinit(P);C=nfcertify(N);print("base disc ",N.disc," nf certificate ",C);if(#C,error("nf certificate failed"));
 if(N.sign!=[0,8],error("unexpected signature"));
 T=Polrev(vector(poldegree(T)+1,j,Mod(polcoeff(T,j-1,x),P)),x); if(poldegree(T)!=2,error("not quadratic"));
 fac=nffactor(N,T);if(matsize(fac)[1]!=1||poldegree(fac[1,1])!=2||fac[1,2]!=1,error("relative reducible"));
 D=rnfdisc(N,T);print("relative discriminant norm ",idealnorm(N,D[1]));if(idealnorm(N,D[1])!=1,error("ramified"));
 rad=-polcoeff(T,0,x);PS=concat(vector(#S,j,idealprimedec(N,S[j])));
 print("prime (p,e,f) ",vector(#PS,j,[PS[j].p,PS[j].e,PS[j].f]));
 vals=vector(#PS,j,nfislocalpower(N,PS[j],rad,2));want=vector(#PS,j,if(PS[j].p==5,0,1));
 print("local square flags ",vals);print("expected ",want);if(vals!=want,error("incorrect local flags"));
 print("VERIFIED explicit norm-parity certificate independently of BNF");
};
iferr(main(),err,print("FAIL ",err);quit(1));quit(0);
