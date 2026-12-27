#!/usr/bin/env python3
"""Verify two AP26p full-source local covariance certificates. Requires NumPy.
Only exact integer array operations are used; each modular 5-term matrix
product is bounded in absolute value by 5(p-1)^2 for p <= 37.
"""
import hashlib
from itertools import combinations, combinations_with_replacement, permutations, product
import numpy as np

P = np.array([[0,-1,0,1],[0,1,0,0],[-1,0,-1,0],[0,0,-1,-1],[0,0,0,0]], dtype=np.int64)
Q = np.array([[0,1,0,0],[1,0,0,1],[0,0,0,-1],[0,0,0,0],[0,0,-1,1]], dtype=np.int64)
arms = (P, Q, P+Q)
coframe = np.array([[0,1,0,0,0],[0,0,1,0,0],[0,0,0,0,1],[0,0,0,1,0],[-2,0,0,-1,1]])
def det(A):
    if not len(A): return 1
    return sum((-1)**i * int(A[0,i]) * det(np.delete(np.delete(A,0,axis=0),i,axis=1)) for i in range(len(A)))
assert abs(det(coframe)) == 2
for i,A in enumerate(arms):
    assert not np.any((coframe @ A)[i+2])
    assert abs(det(np.delete(coframe @ A,i+2,axis=0))) == 2
U,W,V,X,Y=np.eye(5,dtype=np.int64)
assert (P @ np.array([1,0,-1,0]) == X).all()
assert (P @ np.array([1,1,-1,1]) == W).all()
assert (Q @ np.array([0,0,-1,0]) == Y).all()
assert (Q @ np.array([1,0,0,0]) == W).all()
assert ((P+Q) @ np.array([0,1,0,0]) == W).all()
delta=np.kron(Y,Y-X-2*U)
d=[np.kron(A,A).T @ delta for A in arms]
assert tuple(np.count_nonzero(v) for v in d)==(0,6,0)
assert int(delta @ np.kron(Y,Y))==1

alpha="0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
def verify(p, pi, anti, expected_eval, cert, digest):
    B=np.kron([[2,1],[1,2]],[[2,1],[1,2]])[np.ix_(pi,pi)]
    G=np.kron([[2,-1],[-1,2]],[[2,-1],[-1,2]])[np.ix_(pi,pi)]
    assert det(G)==81 and np.array_equal(G@B,9*np.eye(4,dtype=np.int64))
    K=[A@B@A.T%p for A in arms]
    rare=list((combinations if anti else combinations_with_replacement)(range(5),2))
    free={w:i for i,w in enumerate(combinations_with_replacement(range(5),6))}
    z=np.fromiter((alpha.index(ch) for ch in cert),dtype=np.int64)
    assert len(z)==len(rare)*len(free) and np.all(z<p)
    assert hashlib.sha256(z.astype("<i8").tobytes()).hexdigest()==digest
    C=np.zeros((5,)*8,dtype=np.int64)
    for w in product(range(5),repeat=6):
        j=free[tuple(sorted(w))]
        for i,(a,b) in enumerate(rare):
            C[(a,b)+w]=z[i*len(free)+j]
            C[(b,a)+w]=(-1 if anti else 1)*z[i*len(free)+j]
    ev=int(C[(3,1)+(1,)*6]%p)
    assert ev==expected_eval and ev

    def apply(A,axis,M):
        v=np.moveaxis(A,axis,0).copy()
        return np.moveaxis((M @ v.reshape(5,-1)%p).reshape(v.shape),0,axis)

    # Act on all physical axes, without a compressed normal-equation matrix.
    # The array at score s after j steps is the sum over all s-scored prefixes.
    states,freq={0:C%p},{0:1}
    for j in range(2,8):
        new,number={},{}
        for s,A in states.items():
            for r,M in zip((-1,0,1),K):
                u=s+r
                v=apply(A,j,M)
                new[u]=v if u not in new else (new[u]+v)%p
                number[u]=number.get(u,0)+freq[s]
        states,freq=new,number
    T=sum(apply(apply(states[-r],0,M),1,M) for r,M in zip((-1,0,1),K))%p
    assert T.size==390625 and not np.any(T)

    bands=tuple(freq[-r] for r in (-1,0,1))
    count=sum(freq[-r-2*i-2*j] for r,i,j in product((-1,0,1),repeat=3))
    independent=sum(1 for r,i,j in product((-1,0,1),repeat=3)
                    for w in product((-1,0,1),repeat=6) if r+2*i+2*j+sum(w)==0)
    assert bands==(126,141,126) and count==independent==2397
    assert -1+sum((1,1,-1,0,0,0))==0  # named omitted word is in the rare-minus bin
    print(f"p={p} layout={pi} rare={'alternating' if anti else 'symmetric'}: "
          f"{T.size} zero covariance entries, mark evaluation {ev}")
    print(f"  complete balanced words: {count}; two-pair contrast survivors: {bands} (total {sum(bands)})")


verify(5, (0,3,1,2), True, 1, "242300234101220214312423222301104342433332343311100430223210201103422443134241130413204241044402030443012033242414111302032240341011221001211323004412300013434310430213214430330040200001320132103142043100113400434322422440103313233042314430331304123442334044041310203142204210213130401211023222441331224211444202201000411233040403332240131414024324124220100202312323212420330111104421033213000001301441131340341302122400400302130114230033043423221113131430224004243442204431124302140243132123314420030243422302442211002104141044011314401104224313003320034410343141114400241141443200414203422004141443400002343230234032334400041341441100420111400402224430013133000421301412134213230323012413342032402134131020341221421100322244230242303001414013203201012430323012401202244124341114430334244200204403341331242114200001431200222020444301312410232433214003024022022304020120134140310420411031141120211102430004041340123323341023441020201013031213314041201024231130211040143112203411434043323422121031403240202044223333203344200002114331233101213204421300322134403122424210224433402421313311344040403103024212104320334422123111242303034201013404444033242242200014304414410214043120442122244423213412112221022232403340331132434100212204300004300120311432241100320200412414303242142042023001434321404222221200040104413123420443313401332432201233001412403131310244140304243043330132311340432230243230020230112030422223413112120210312033043041012430300001103121203311231001230200444424230331310400310141131111123200033013224323203113400343224241413030432302430011243013140043133113212030020034420442214220333424320042012333223430210232230040423300402024312434300004402124031300300300211000410103340403210012001443122303434302140120321140210134410204231130302432302210313131203140242442203023204043102244114242014010202034241202012000120101442341311010244213421321012101300004441310130041031404203300444124211214111331011213323142311214033240404100234440441030312104421301401312212111133302320133243222124032111410110214411214331402213330213401000000000000000000000000000000000000000000000000000000000000000000", "5a447a2118301b28d337d0d296df52ce560cd37f3afbfea37022cd086a9ff994")
verify(37, (0,1,3,2), False, 3, "w90knz5Ays2fzsnwc58mzctw04jp5w6gz9dauz1cdbAdjeAjbq8lsb81tyf72etoe104gfs7yfcd49wtgddk9tbcgs1dn7c7j6kvfqhv27v3dne95zo7g1qhAhuAeozmvagysqdAvixr5zfou4bphtAjxnnsrfk1avgye0zef88hckjjhptiync01f8vacA4ae6vgnqn80098j4aleplm2033nwd7gz6p85mzltb0vj0krcwp2g3oupp49pdwozh1225v4slfxAvp273yxqhxhh647kjsetx30wy7s89zuuA9v4m76roi876b7kwkpf8icp1xtp9q3v733xpife62to85Aqih56cwmawryshcnip130A23w0AvqxdjxAy1klg0s3eobq6tmj560nh32q2e779s4stro4s9e8vzi938tyk6aptmwcb626ns3AAllejl7ng52cvuadzi9taof4zaq3lu8ydulejqksheclk7z51omatdls8kznq46nh7zAt8rk6hnn659rhpkyg6fA1c23qk2bx9e0t82y8zhyy8jjoohipuuzy6j3sj3tA3m9nu4ajc48x4zhkgx7vctcbAh3nemruc3qyo89rbyAo88bnblusbauxe4Ano8qjsa5oea2pnrund2j8kf4A2sulm04k8emap24ucn7qazt343m15p57uhml5i23q1iv68bkwlwibpl443mbgebab2djuAu4kph37zsssxee0ke3pzzqubx4cccqwju8297cw7vqb8jkfvua3dvovegctAva1ekfv9pldaq6fm97yj384l8ttaezhwkhcmk0m06hjjcg0f11g5nw67nyfhs2koyrt7v1k4mfbtvn4yglazejucu16xoumd33zrtAgwqgzwniocaseypbymq328br8es76q5qo2d26zbAsye05twm8tkd8beplrx7eneuvuyd4iz5o4uwq4hkdlby3i1g7Apq37rp6264b18irdn351485ucsycx5jg0pAp6Azph5uzcAlzdewskqn9i2sxAwo4nu4bmul7znb71fzzd85u2by2dpgsAq9qm554wnodc6hnak9prwrb8ndpmqngcht4mmmyjzm7frtfw95peqAdoi6mun6whpq9er2s3d53mq62nqjogbt63ekg4zij5dbmn585Axv1w1uvjmabu6znu1b0emx5gj6wv2cq60mmblm1r7cmbmq6b77tijyyfv1g48k5orgj1l7avf3xrjlazl6xibv608zvebnc2efqfldApnvx9iabumfxysyhta63dt83qbideaoyup4b9gm4506eee2yyxo20reiy2hpltfxe3yi6naphs3ewcqlug625hr9xol6f6qwe46pg3ok0ax1jou0wwb28bxd7e1ovs97zah9zj8gyfls78jy2618odh2nae8tAdllAf1jcz464l18huda98k2g2ktn83ltzzAelm613stzzkyvpm22j0xfkwo3lymlvhyAcx07m81iqoy9gAojqw3g4tus5ehzeb1879l9vmfc7eonel9aifz6xyzqi8vc2lxkta3k77cAq5j5f30ptbjp64hdd5y3gwv51suhu298md5ahemeb5hnve5us2A43hl9nxc3owzuelish3vpgt5zocg0et21jotd4jlxqkl906sxp38bneiiczvj93g4sda7qk51vuhi2Aqh1aA15f33bbxctgxj1qz66dAvpvtk7088c70xgb5sdpgjv1fcb1deg65mdah7tudsrrmnl7212ht0ou2u8xwo4kno6ko20ia5wqxmit04sbwo1lzv7uquh78ub0tz1dfx9c00anybouhv90e4u2cowykrn0xacw3zkxu8l38Amkxlffxw0n9lbd4xk6l0ld4qwczmgf9592gmdp9uyazeA3rkie24zb9yn9yq4rrxfaqocjAaehxo7aexfic65cAh74Aynrta5qv1ep2eeomg7xobA3h715b4fcrmAgue5ud8dxopybyg5f11zkfcwlw1xsfksladv8k8rcmp0zvt2zlw7wpe0fsei4jdkhke38105sxla371n9Ai7nnmqt97Acxhd4gr33ivelnsixj37vlzvpsv930e9mx8wahbzte3r9g3742ji8cou00l0ji8ykmrroliils1fmvlri17gx2wsu5whc0ebsl09n07dkxwlch8f2zf9lgshwlajnyA7basscmgawjb8fgvq11Avsqhwkglra7h1f57jt3l0ktngmldyxiwu1sa2yajzAddv8h0g12fxo4wtnpcc70o3so7sopAkz0e0s74n4bypu8c28c1dtdd0fuvyxrody68vrqqc2i2od8gfehivl7b5749jigb7gbpelmcy4mzxjqpwyAbb4suz24mgi6f12asbos6jwbsxaftxti1qdk592y5fh8omc8lth6ncfq8akln6gbtnjnexcadc5okglv3kjyy1830kldj3ab50dndvkeaagip68iz9Avb252q0a988mmbxzbycarsu5ionxuo3a9sdvajcozgkr5qlpqj5kqeb0wyzvok1fqd94dm34og0Ae81baylbyg5yih6ie4r9rgh2Aqupf0chA0zhgsnph7wstj3r9bvxy6zotaqlpgAbtzmdmn2wlgi9yly0fil158osokxv4gtdr8pllrl2vauwowe1psvjp7gyqAddlsmytlt2vny70jqar1kp39z90preulki44vlmhvd7ams1ttv60ydaq0r3b7am8axsjAh7wwkk27hwbhg9cg6oy80e4qzzhvb2fc2x9gA490hk3vnwa0w12gixjkwmpem2fjc12myjfs9k7pn5aqptue2lzAscxss2poohkeine0drwksqaeheycon5dqcn1bx9l1g67cth5nzqbczt1uvwpslaAs9w0adgb004eaxg8xlw15nxggecmp01i98tk7nihwltfvxa7blmkr4egs1s2f21tgiAx509c6o4agAwuwy2joiqbk1hv0lg930ce72mryd948wvwddud13ts5n9ubjnr8tfuya150v1c2fxmj9j2068r7fvixjqbmtwAd7elAa9ynmalhqeimwb2v6ig0l1o0v9a6n2gum0hb8kA4yan178hbgb1", "6654ddf09c5e77f707022bc3235caa552ce1cd9e1109cbaa920aff5dd01ace51")
