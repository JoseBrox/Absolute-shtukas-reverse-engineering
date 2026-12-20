# Actual three-cut comparison on both second-score exteriors

This companion to the first genuinely adjacent comparison treats \(U_Q>t,U_M>s,D_Q>d\), **without** an additional mixed D cut. The mixed first threshold \(s\) is arbitrary. It uses the actual accepted quarter profile and actual mixed one-edge comparison. Write \(\sigma(d)=1-F(d)\), \(h=1-g\), \(r(x)=P(U_M>s\mid S=x)\), and \(\bar r=\int r\,dF\). The already proved one-first comparison gives \(\int_{x>d}r\,dF\ge\sigma(d)\bar r\) for every \(d\). There is nothing to prove if \(\bar r=0\).

## Small d: \(0\le d\le.01\)

The above weighted tail inequality means every nonincreasing nonnegative function of \(X\) integrates under \(r\,dF\) to at most \(\bar r\) times its original integral. Apply it to the decreasing left envelope \(A{\bf1}_{x\le d}/\sqrt{F(x)}\), where \(A=T_{\rm N}((t-\rho d)/\tau)\), to keep the original small-cut adverse bound with a factor \(\bar r\): at most \(2A\sqrt b\,\bar r\). The favorable original band can be widened from \([2,3]\) to \([2,\infty)\), whose weighted mass is at least \(.078\bar r\). Its \(g_5\) pointwise floor \(2\cdot10^{-7}\) follows from the actual high-exterior monotonicity on \(x\ge1/4\). Its \(g_{3.8}\) floor \(>.000064\) extends to \([2,6]\): for \(u\in[3.8,5]\), \(n_x/(q_MG)\) increases in \(x\) on this whole band and already exceeds 20 at \(x=2\). The bound \(r_{\rm native}/q_M\le4.51\) for the *template multiplier* (distinct from the tilt \(r\)) leaves a fraction \(>.77n_x\). Also \(n_x\ge n_2\) there, since \(|u-\rho x|\le|u-2\rho|\). The same fixed normal interval has mass \(>.00046\), yielding the stated floor. At \(x\ge6\), \(g_5>.019\). Thus the original exact small-cut constants and overlaps for \([3.1,3.8]\), \([3.8,5]\) transfer unchanged after multiplication by \(\bar r\). The cases in that proof where \(g\ge b\) on the whole right transfer by the elementary saturation criterion. The lower central thresholds there are all such saturated cases. Exterior first thresholds have already been proved, even with the extra mixed second cutoff.

## Large d: \(d\ge5\)

We use the following sufficient test, with separate conditions even if \(\bar r\) vanishes. Suppose \(h_t(x)\ge c\,\sigma(d)\) on \([a,d]\), \(0<c\le1\), and \(h_t(x)\le\eta\) on \(x>d\), with \(1-\eta-c\sigma(d)\ge0\). The favorable weighted \(h\) term is at least \(c\sigma(d)\{\sigma(a)\bar r-\int_{x>d}r\}\) and its adverse term is at most \(\eta\int_{x>d}r\). Add the baseline \(\int_{x>d}r-\sigma(d)\bar r\). The actual comparator is bounded below by
\[
   \sigma(d)\bar r\,[c(\sigma(a)-\sigma(d))-\eta].
\]
This follows using the nonnegative coefficient \(1-\eta-c\sigma(d)\) of the right tail before using its lower bound.

### Three ranges \(t\ge-.5\) within the central U window

Use the old large-\(d\) \(\eta\)'s and old lower bands, widened up to \(d\). For \(-.5\le t\le0\), use \(a=2.2\), \(c=.03\), \(\eta=.000021\), and \(u\in[-.55,-.5]\). The original lower band is \(2.2\le x\le3\). On \(x\ge3\), the Gaussian-branch ratio \(n_x/(q_MG)\) increases in \(x\); its exact lower values at \(x=3,4\) and \(u=-.55\) exceed 2.631 and 5.707. The original multiplier cap \(1.18\) on \([.25,4]\) and cap 3 above 4 leave at least .25 of native. For \(3\le x\le d\) the native density on this band is bounded below by \(\phi((.55+.638d)/.770)/.772\). Dividing its retained mass lower bound by \(\sigma(d)\le4\phi(d)/d\) gives a ratio increasing in \(d\ge5\), with lower endpoint \(>.0409>.03\). The sign test follows from \(\sigma(2.2)>.045\) and \(\sigma(d)<1.2\cdot10^{-6}\).

For \(0\le t\le3\), use \(a=1.1\), \(c=1\), \(\eta=.42\), and \(u\in[-.05,0]\). At \(x=3,4\) the analogous ratios at \(-.05\) exceed 13.127 and 48.659, so at least .75 of native remains. The analogous ratio to \(\sigma(d)\) is increasing and at \(d=5\) exceeds 2.329. The original favorable bound on \([1.1,3]\) is unchanged and \(\sigma(1.1)>.45\).

For \(3\le t\le5\), use \(a=.001\), \(c=1\), \(\eta=.993\), and \(u\in[2.8,3]\). The old band \([.001,3]\) is unchanged. For \(x\ge3\), \(n_x/(q_MG)\) increases and already exceeds 12 at \(x=3\), by the old capped hazard ratio \(R_0>2.6\) and \(n_3/n_0>e^2\), so at least .75 native remains. For \(3\le x\le d\), the arguments of the native normal density have magnitude at most \(\max(1.092,.638d-2.8)/.770\). The ratio of either resulting density lower bound to \(4\phi(d)/d\) is increasing in \(d\ge5\), and at \(5\) each respective .20-width .75-native mass lower bound exceeds \(\sigma(5)\). Also \(\sigma(.001)>.9999993\). All three triples meet the sufficient sign test.

### Remaining \(-5\le t\le-.5\): a new large-d estimate

Put \(p=-t\), \(a=7(p+.05)=7p+.35\), and
\[
 z_0=(p+.636d)/.772,\qquad z_1=(p+.05+.638d)/.770,\qquad
 \eta=T_{\rm N}(z_0)/q_Q(d).
\]
The right normal cap gives \(h_t(x)\le\eta\) for \(x>d\).

If \(d\le a+.75\), then \(z_0\ge(1+k)d-c_0\), with \(k=(.636+1/7)/.772-1>.00888\) and \(c_0=(.05+.75/7)/.772<.204\). If \(z_0\ge d\), the bound \(\eta<\sigma(d)\) is immediate. Otherwise Mills gives
\[
 T_{\rm N}(z_0)/T_{\rm N}(d)
 \le \frac{1+.04}{1-.204/5}\exp\!\left(c_0^2/(4k)\right)
 < \frac{1.04}{1-.204/5}\,3.22 < 4(.999)^2.
\]
Use \(c_0^2/(4k)<1.167\), \(q_Q(d)>.999\) and \(1-T_{\rm N}(d)>.999\). Consequently \(\eta<\sigma(d)\) as well, so the weighted structural criterion holds.

If \(d\ge a+.75\), for \(x\in[a,d]\) and \(u\in[t-.05,t]\) the central Gaussian-branch ratio (on the part \(u\ge-5\)) satisfies
\[
 n_x(u)/(q_MG(u))\ \ge\
 \frac{\sqrt{2\pi}\,x}{2(1.114)}
 \exp\left[\left(\tfrac12-\frac{.638^2}{2(.770)^2}\right)x^2
       -\frac{.638}{(.770)^2}(p+.05)x\right]>4.
\]
Indeed \(x\ge7(p+.05)\), \(7(\tfrac12-.638^2/(2(.770)^2))>.638/(.770)^2\), and \(x\ge3.85\). The accepted multiplier bound leaves at least .25 of native. On the part \(u<-5\) the original low patch is exactly native since \(\alpha=1\). Hence \(h_t(x)\ge H=.0125\phi(z_1)/.772\) throughout \([a,d]\). Take \(c=\min(1,H/\sigma(d))\).

The elementary comparisons
\[
 \sigma(a)/\sigma(d)>19,\qquad \sigma(a)/\eta>40,\qquad
 H\sigma(a)/(\eta\,\sigma(d))>1.5
\]
show \(c(\sigma(a)-\sigma(d))>\eta\) in both cases for \(c\). For completeness, the first is Mills with \(d-a\ge.75\), \(a\ge3.85\); the second uses \(z_0-a>.58\) and \(z_0>a+1/a\). For the third, Mills gives the lower bound
\[
 \frac{.0125}{.772}(.999)^2
 \frac{z_0d}{a+1/a}\,\exp E(p,d),\qquad
 E(p,d)=\tfrac12(d^2-a^2-z_1^2+z_0^2).
\]
It is enough that \(d/(a+1/a)\ge1\), \(z_0\ge(0.5+.636\cdot5)/.772\), and \(E>3\). The derivative in \(d\) is positive throughout. On \(d=5\), \(E\) decreases with \(p\); on \(d=a+.75\), its derivative decreases with \(p\) but is positive even at \(p=5\). Thus the minimum is at the seam \(p=39/70,\ d=5\), where \(E=1048079014743/346291735328>3\). The companion replay checks the rational derivative signs, all scalar comparisons, and the stricter Gaussian ratios above. Finally \(1-\eta-c\sigma(d)>0\) holds throughout this negative range by the original large-d upper bound \(\eta<1.02\cdot10^{-6}\).

The upper first-score exterior already covers \(t\ge5\), and the lower one covers \(t\le-5\). Thus both \(d\)-exteriors are now verified for the actual three-cut comparator, for every mixed first cut. The compact center is not completely resolved, and no new actual four-cut claim in these \(d\)-strips follows from this argument.