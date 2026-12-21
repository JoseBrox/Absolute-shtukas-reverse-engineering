# BRIDGE-001: Marked composition at the \(q=1\) Witt collision

**Substantial, scoped result.** At \(q=1\), the native three-factor composition of the finite algebras for the Witt maps is an exact system of marked coefficient rows in AP-007. The two legs in either parenthesization have no finite \(3\)-index individually. Their composite has one factor of \(3\). The extra solution at depth \(h\) is visible on the actual named input \(3^{h-1}w^3\), and its divided output reads the same named torsion class in both parenthesizations. The two middle images are canonically isomorphic on the common source, not interchangeable as whole middle algebras over the fixed target.

This calculation supplies a finite, non-split composition benchmark for the rebuild. The marked native coefficient charts are inputs. It does not construct those charts on the original physical words or on the conjectural condensed absolute-shtuka overlap.

## 1. The native maps on the named rows

We use the existing [marked algebra homomorphism and its \(q=1\) fiber](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/condensed-witt/algebra-composition.md#L5-L13), [including its full collision-fiber computation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/condensed-witt/algebra-composition.md#L29-L40). Use the integral fiber \(A_n=\mathbb Z[w]/(w^n)\), where the distinguished original generator is \(1+w\). Let \(S=A_8\) and fix the terminal ring once and for all:
\[
 T=\mathbb Z[u,v,t]/(u^2,v^2,t^2).
\]
The marks on the three factors are \(1+u,1+v,1+t\), respectively. The two middle rings and maps are
\[
\begin{array}{ll}
 M_L=\mathbb Z[s,t]/(s^4,t^2),&
 \alpha_L(w)=s+t+st,\quad \beta_L(s)=u+v+uv,\quad\beta_L(t)=t,\\
 M_R=\mathbb Z[u,s']/(u^2,{s'}^4),&
 \alpha_R(w)=u+s'+us',\quad\beta_R(s')=v+t+vt,\quad\beta_R(u)=u.
\end{array}
\]
Thus \(\gamma=\beta_L\alpha_L=\beta_R\alpha_R\) sends \(1+w\) to \((1+u)(1+v)(1+t)\) in the *same* terminal ring. Each column of each map below is the image of its named monomial. In particular these are the actual matrices, not coordinate changes made to homogenize the formulas.

For the left bracket the \(\alpha\)-columns are:
\[
\begin{array}{c|l}
1&1\\
w&s+t+st\\
w^2&s^2+2st+2s^2t\\
w^3&s^3+3s^2t+3s^3t\\
w^4&4s^3t\\
w^5,w^6,w^7&0.
\end{array}
\]
The \(\beta\)-columns on \(1,s,s^2,s^3\) are respectively \(1,\ u+v+uv,\ 2uv,\ 0\); the four columns on \(t,st,s^2t,s^3t\) are those same columns multiplied by \(t\). The right-bracket columns are obtained by substituting \(s\mapsto s'\), middle \(t\mapsto u\), and terminal \((u,v,t)\mapsto(v,t,u)\) in these lists. This device writes the right-hand formulas; it is not the identification between the two middle images. Both composite matrices have columns
\[
\begin{array}{c|l}
1&1\\
w&u+v+t+uv+ut+vt+uvt\\
w^2&2(uv+ut+vt)+6uvt\\
w^3&6uvt\\
w^4,w^5,w^6,w^7&0.
\end{array}
\]
All lists follow by taking powers in the indicated truncated rings. They retain the three names \(w,w^2,w^3\) including their terms above lowest degree.

The integer Smith factors for \(\alpha,\beta,\gamma\), valid on both brackets, are respectively
\[
 (1,1,1,1,4,0,0,0),\quad (1,1,1,1,2,2,0,0),\quad
 (1,1,2,6,0,0,0,0).
\]
For \(\alpha\) use the unit pivots on \(1,s,s^2,s^3\) and then \(4s^3t\). For \(\beta\) the two \(t\)-blocks each have two unit pivots and a \(2uv\)-column. For \(\gamma\) use \(1,u\) as unit pivots; after clearing the \(u\)-column, \(uv\) reads \(2\) in the \(w^2\)-column and \(uvt\) reads \(6\) in the last nonzero column. The \(6uvt\)-term in the \(w^2\)-column is cleared by an integral row operation using the \(2uv\)-coefficient. The other degree-two rows clear by subtracting that pivot row. All of these operations only certify the Smith lists; the columns above, not the Smith forms, define the comparison.

## 2. The actual middle and the two depth operations

Write \(I=\operatorname{im}\alpha_L\), \(K=\ker\beta_L\). For \(R_h=\mathbb Z/p^h\), a subscript on a map denotes its reduction, and let \(I_h=\operatorname{im}\alpha_{L,h}\), \(K_h=\ker\beta_{L,h}\). The image in \(M_L/p^hM_L\) of an *integrally solved* submodule \(D\) is denoted \(\overline D_h\); this means the indicated image, not the abstract module \(D/p^h D\). A *fresh* submodule is instead solved using the depth-\(h\) matrix, without first solving over \(\mathbb Z\).

One has \(K=\mathbb Zs^3+\mathbb Zs^3t\) and
\[
 I\cap K=4\mathbb Zs^3t,\qquad
 I+K\ \text{has nonzero Smith factors }1,1,1,1,1,3.
\]
Indeed, meeting \(K\) kills the first three pivot coordinates of \(\alpha\); the only possible remaining contribution outside \(K\) is then \(3s^2t\) from \(w^3\). Over \(\mathbb Z\), vanishing there forces its coefficient to be zero. In the sum with \(K\), the two named unit directions \(s^3,s^3t\), the first three pivots of \(\alpha\), and this residual \(3s^2t\) give the asserted six factors. In particular the \(3\) in the composite comes from the actual projected image through the second leg's kernel, not from either leg separately. Saturating \(I+K\) would erase it.

Over \(\mathbb Z\), \(\ker\alpha=\langle w^5,w^6,w^7\rangle\) and \(\ker\gamma=\langle w^4,\ldots,w^7\rangle\). At \(p=3\) the fresh kernels of \(\alpha,\beta\) agree with the reduced integral kernels, but \(\ker\gamma_h\) adds the named line \(3^{h-1}R_hw^3\). In the actual middle,
\[
 \overline{I\cap K}_h=R_hs^3t,\qquad
 I_h\cap K_h=R_hs^3t+3^{h-1}R_hs^3 .
\]
This follows either by reducing the columns or by \(\alpha_h(\ker\gamma_h)=I_h\cap K_h\). The fresh extra generator reduces to zero at every smaller depth, even though a new generator is present when solving there.

At \(p=2\), let \(d=(h-2)_+=\max(h-2,0)\). The fresh kernels of the first leg, of the second leg, and of the composite add the following terms to their respective reduced integral kernels:
\[
 2^dR_hw^4,\qquad 2^{h-1}R_h\langle s^2,s^2t\rangle,\qquad
 2^{h-1}R_h\langle w^2,w^3\rangle.
\]
These descriptions use the actual columns, since each named added term has exactly the indicated annihilator and the Smith list gives the combined length. The marked intersection is
\[
\begin{split}
 \overline{I\cap K}_h&=4R_hs^3t,\\
 I_h\cap K_h&=4R_hs^3t+
   2^{h-1}R_hs^2+
   2^{h-1}R_h(s^3+3s^2t+3s^3t).
\end{split}
\]
The expression comes by applying \(\alpha_h\) to the fresh composite kernel; the two added cyclic submodules are independent modulo \(4R_hs^3t\) by their different unit pivot rows. The last two summands reduce to zero at a smaller depth. At depth \(3\) in characteristic \(2\), the named input \(4w^2\) maps to \(4s^2\) and is newly killed by the second leg modulo \(8\). The old intersection there contains \(4s^3t\), not \(4s^2\). Thus the first two depths, where that older summand vanishes, do not suffice to test the marked distinction.

Use length \(\log_p\#\) for the finite arithmetic model. The same results apply in the right bracket with the indicated middle marks replaced:
\[
\begin{array}{c|c|rrrrr}
p & h & I_h & K_h & \overline{I\cap K}_h & I_h\cap K_h & \operatorname{im}\gamma_h\\ \hline
2&1&4&4&0&2&2\\
2&2&8&6&0&2&6\\
2&3&13&8&1&3&10\\
3&1&5&2&1&2&3\\
3&2&10&4&2&3&7\\
3&3&15&6&3&4&11
\end{array}
\]
For every \(h\ge1\) the five lengths at \(2\) are \((5h-\min(h,2),\,2h+2,\,h-\min(h,2),\,h+2-\min(h,2),\,4h-2)\), and at \(3\) they are \((5h,\,2h,\,h,\,h+1,\,4h-1)\). The image and kernel lengths follow from the Smith factors and the intersection lengths from the actual descriptions; equivalently the fresh intersection has length \(\ell(I_h)-\ell(\operatorname{im}\gamma_h)\). This latter identity is for the fresh, not the reduced integral, intersection.

The graph
\[
 \{(\alpha_Lx,\alpha_Rx):x\in S\}\ \subset M_L\oplus M_R
\]
is the graph of an isomorphism between the images: both maps have equal kernels. This isomorphism also holds after fresh solution in every window, by equality of the two kernels at each prime and depth, with the displayed prime-\(2\) clause accounting for all possible nonunit first-leg factors. It carries the named image of each \(w^j\) to its counterpart, and it intertwines the restrictions of \(\beta_L,\beta_R\) over the fixed \(T\). The graph preserves the raw and fresh intersections just computed. It does **not** give a whole-middle isomorphism commuting with the two arrows to \(T\): \(t\) belongs to \(\operatorname{im}\beta_L\) and does not belong to \(\operatorname{im}\beta_R\). To see the latter, set \(u=0\) in \(T\); every element of the remaining image has equal coefficients on \(v\) and \(t\). This test holds also in each finite window.

## 3. The marked divided read

Put \(C_s=T_s/\gamma_s(S_s)\) for \(s\ge1\), where \(S_s=S/p^sS\), \(T_s=T/p^sT\). For \(\bar x\in\ker\gamma_h\), take any integral lift \(x\) and define
\[
 \delta_{h,s}(\bar x)=[\,p^{-h}\gamma(x)\,]\in C_s .
\]
Here \(p^{-h}\gamma(x)\) is integral by definition of the kernel. A change of lift by \(p^hz\) changes the divided value by \(\gamma(z)\), so the output is unambiguous in \(C_s\). In finite equations, use the common window \(h+s\): a witness \(X\) reducing to \(\bar x\) satisfies \(\gamma X=p^hY\) there; recover \(Y\) to depth \(s\) and take its class. No lift of a fractional operator is required. This read is identical for the two brackets because their actual \(\gamma\)-columns coincide in \(T\).

At \(3\) the new input \(3^{h-1}w^3\) reads the class of \(2uvt\), a nonzero order-three class. At \(2\) the two new inputs \(2^{h-1}w^2,2^{h-1}w^3\) respectively read the classes of \(uv+ut+vt+3uvt\) and \(3uvt\). These have order two and are independent: doubling gives the corresponding composite columns, and their reductions in \(T_1/\operatorname{im}\gamma_1\) are independent since the two image pivots are in \(1,u\) while the two displayed vectors have independent \(uv,uvt\) reads. The same check using the pivots \(1,u,uv\) works at \(3\), where \(2uvt\) survives at depth one. The reduced integral kernel reads zero at every depth.

For \(h'\ge h\), the same integral lift gives the exact compatibility
\[
 \delta_{h,s}(\operatorname{red}_{h'\to h}\bar x)
     =p^{h'-h}\,\delta_{h',s}(\bar x).
\]
Depth in the output instead has ordinary quotient compatibility \(C_{s'}\to C_s\) for \(s'\ge s\). In particular the input-depth law is not a claim that the divided values stay unchanged. These are marked reads, not just counts of torsion generators.

## 4. Realization by AP-007 exact systems and scope

Take the supplied monomials as the coordinates of finite powers of the AP unit row (on empty original support; the separate factor rows may be grouped as disjoint products). Multiplication by a generator minus one is a named integer shift matrix on these rows. On a disjoint product the corresponding maps commute, and multiplication by the product of the two distinguished generators minus one is
\[
 (1+N_1)(1+N_2)-1
\]
for the padded shift matrices \(N_1,N_2\). On the row of the product unit, the first \(n\) powers give exactly the columns for the map from the size-\(n\) source. This only uses fixed integer-coefficient linear maps: it never multiplies two free witness variables in an equation. The legitimate graph operations are the matrix graphs, floor-aware composition by a common witness, and projection in [AP-007.19a §§1–2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/foundations-rebuild/the-valued-field-of-scalar-graphs.md#L7-L26), and the disjoint graph-product and interchange in [AP-007.14b §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/foundations-rebuild/derived-products-of-integral-relations.md#L38-L48).

In each bracket use \(y=\alpha x,\ z=\beta y\) with **one** middle variable \(y\). Keeping or projecting that same witness realizes the marked middle and terminal comparison. The raw middle image and its intersection with the second kernel are the indicated images of integral subobjects in the window. Using the window equations without the integral constraint gives the fresh intersections and kernels separately. No primitive join, independent witness split, or saturation is part of the construction. The floor in a window is the usual adjoined floor, not saturation. The finite equation \(\gamma X=p^hY\) uses the actual shift identification \(U_s\simeq P_h/P_{h+s}\) in [AP-007.19a §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/foundations-rebuild/the-valued-field-of-scalar-graphs.md#L37-L50), and its quotient is the actual composite image. Thus the exact system derives the finite-depth distinction and the divided read on the supplied rows without postulating an extra arrow.

This realization is **at the marked, free coefficient-row level**. It does not identify any such row with a physical sixteen-letter word, derive a Witt chart from an AP scalar law, or construct the original condensed overlap. The next comparison would have to provide an independently marked physical/overlap chart carrying the unit and the actual shift graphs, with compatibility of the middle witness and divided output. Equality of scalar laws or Smith lengths would not furnish those marks.

## 5. Exact replay

The following Python 3 code uses no external packages. It builds each matrix by multiplication in its original truncated ring, tests literal equality of the composites, and computes lengths by unit-normalized minimum-valuation elimination modulo \(p^h\). For the fresh and integral-solved intersections it also tests the lengths of the explicit generators above and verifies that the fresh generators are killed by the indicated \(\beta_h\). Finally it evaluates the exact divided named inputs for both brackets.

```python
from itertools import product

def basis(bounds):
    return list(product(*map(range, bounds)))

def add(*polys):
    r = {}
    for g in polys:
        for i, a in g.items():
            r[i] = r.get(i, 0) + a
    return {i:a for i,a in r.items() if a}

def mul(f, g, bounds):
    r = {}
    for i, a in f.items():
        for j, b in g.items():
            k = tuple(x+y for x,y in zip(i,j))
            if all(x<B for x,B in zip(k,bounds)):
                r[k] = r.get(k, 0) + a*b
    return {i:a for i,a in r.items() if a}

def col(polynomial, bounds):
    return [polynomial.get(e,0) for e in basis(bounds)]

def matrix(src, dst, images):
    out = []
    for exps in basis(src):
        f = {(0,)*len(dst):1}
        for e, g in zip(exps, images):
            for _ in range(e):
                f = mul(f,g,dst)
        out.append(col(f,dst))
    return out

def apply(A, x):
    return [sum(c*a for c,a in zip(x,row)) for row in zip(*A)]

def imlength(A, p, h):
    q = p**h
    rows = [[x%q for x in row] for row in zip(*A)]
    def val(x):
        if not x:
            return h
        n = 0
        while x%p == 0:
            x //= p
            n += 1
        return n
    ans = 0
    for i in range(min(len(rows), len(A))):
        e,r,c = min((val(rows[r][c]),r,c)
                    for r in range(i,len(rows))
                    for c in range(i,len(A)))
        if e == h:
            break
        rows[i],rows[r] = rows[r],rows[i]
        for row in rows:
            row[i],row[c] = row[c],row[i]
        d = p**e
        unit = pow(rows[i][i]//d,-1,q)
        rows[i] = [unit*x%q for x in rows[i]]
        for j in range(i+1,len(rows)):
            b = rows[j][i]//d
            rows[j] = [(x-b*y)%q for x,y in zip(rows[j],rows[i])]
        for j in range(i+1,len(A)):
            b = rows[i][j]//d
            for row in rows:
                row[j] = (row[j]-b*row[i])%q
        ans += h-e
    return ans

S,T,L,R = (8,), (2,2,2), (4,2), (2,4)
u,v,t = [{e:1} for e in [(1,0,0),(0,1,0),(0,0,1)]]
sL,tL = {(1,0):1},{(0,1):1}
uR,sR = {(1,0):1},{(0,1):1}
def plus(f,g,B):
    return add(f,g,mul(f,g,B))

alphaL = matrix(S,L,[plus(sL,tL,L)])
alphaR = matrix(S,R,[plus(uR,sR,R)])
betaL = matrix(L,T,[plus(u,v,T),t])
betaR = matrix(R,T,[u,plus(v,t,T)])
gamma = matrix(S,T,[plus(plus(u,v,T),t,T)])
checks = 0
for alpha,beta,mid,k in [(alphaL,betaL,L,(3,0)),
                         (alphaR,betaR,R,(0,3))]:
    assert [apply(beta,c) for c in alpha] == gamma
    # The two original integral kernel rows of beta.
    kt = (3,1) if mid==L else (1,3)
    K = [col({k:1},mid),col({kt:1},mid)]
    assert all(not any(apply(beta,c)) for c in K)
    for p in (2,3):
        deltas = []
        for j in ((2,3) if p==2 else (3,)):
            c = apply(beta,alpha[j])
            assert all(x%p == 0 for x in c)
            deltas.append([x//p for x in c])
        assert imlength(gamma+deltas,p,1)-imlength(gamma,p,1)==len(deltas)
        for h in (1,2,3):
            q = p**h
            old = [alpha[4]]
            jlist = (2,3) if p==2 else (3,)
            fresh = old+[[p**(h-1)*x for x in alpha[j]] for j in jlist]
            assert all(all(x%q==0 for x in apply(beta,c)) for c in fresh)
            lens = (imlength(alpha,p,h),8*h-imlength(beta,p,h),
                    imlength(old,p,h),imlength(fresh,p,h),
                    imlength(gamma,p,h))
            if p==2:
                m = min(h,2)
                expected = (5*h-m,2*h+2,h-m,h+2-m,4*h-2)
            else:
                expected = (5*h,2*h,h,h+1,4*h-1)
            assert lens==expected and lens[3]==lens[0]-lens[4]
            assert imlength(alpha+K,p,h)==6*h-(p==3)
            for d,j in zip(deltas,jlist):
                assert [p**h*x for x in d] == [
                    p**(h-1)*x for x in apply(beta,alpha[j])]
            checks += 1
assert checks==12
print("OK: 12 bracket/prime/depth fixtures, marked divided reads and middle checks")
```
