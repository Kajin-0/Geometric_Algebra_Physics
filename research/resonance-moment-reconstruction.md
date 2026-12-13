# Count and reconstruct resonances from controlled field jumps

**Checkpoint 11; 2026-12-13.** An exact finite-data result for a positive
Lorentz mixture with common damping. The moment and polynomial tools are
classical; the purpose here is to derive the Maxwell data map, exact
derivative-order frontier and physical scope explicitly. No publication
priority claim is made. The accompanying exact certificates are in
[check_resonance_moments.py](check_resonance_moments.py).

## 1. What is counted by an electromagnetic resonance measurement?

Consider a homogeneous isotropic medium with

$$
P_j''+\gamma P_j'+a_jP_j=b_jE,\qquad
D=\varepsilon E+\sum_{j=1}^rP_j,
\tag{1}
$$

where \(\varepsilon,b_j,a_j>0\), \(\gamma\geq0\), and the coefficients
are constant. Merge identical \(a_j\) by adding their strengths and remove
zero-strength terms. Then \(r\) denotes the number of **distinct active
resonance stiffnesses**, not the microscopic number of bound charges.
The undamped resonance frequencies are \(\sqrt{a_j}\).

Use the calibrated uniform-current impulse experiment of the preceding
[impulse note](memory-impulse-reconstruction.md): a homogeneous periodic
Maxwell mode with \(B=H=0\), \(D'=-J_{\rm free}\), a prescribed impulse
\(J_{\rm free}=-Qn\delta(t)\), \(Q>0,|n|=1\), and no regular current
on an interval on either side. The observed electric step is \([E]=An\),
and \(\varepsilon=Q/A\). Every oscillator's position and velocity remain
continuous across the event, even when their initial values are unknown.

Define the normalized **regular one-sided derivative jumps**

$$H_k=\frac{n\cdot[E^{(k)}]}A,\qquad H_0=1,\quad H_1=0.$$

Distributional delta terms in derivatives of the step are excluded from
these quantities. Subtracting the analytically continued pre-impulse
solution removes all unknown initial states. The resulting zero-state
incremental field has Laplace transform

$$
G(s):=\frac{n\cdot E_{\rm inc}(s)}A
=\frac1{s[1+F(s^2+\gamma s)]},\qquad
F(x)=\sum_{j=1}^r\frac{\beta_j}{x+a_j},\quad
\beta_j=\frac{b_j}{\varepsilon}>0.
\tag{2}
$$

The incremental response is a device for proving the jump identities; its
entire future trajectory need not be observable without knowing the old
state. Only the measured differences across the event enter the inverse.
The ideal bulk-current impulse and internal field access are control
assumptions, not an external-electrode or finite bandwidth realization.

## 2. How does each new derivative reveal a resonance moment?

The positive stiffness measure and its moments are

$$\mu=\sum_j\beta_j\delta_{a_j},\qquad
m_k=\int a^k\,d\mu(a)=\sum_j\beta_ja_j^k.\tag{3}$$

They have physical dimensions \([m_k]=\mathrm{time}^{-2k-2}\).
For the inverse Laplace variable \(z=1/s\), let

$$h(z)=sG(s)=\sum_{n\geq0}H_nz^n,\qquad
c(z)=\frac1{h(z)}-1=\sum_{n\geq1}c_nz^n.$$

The expansion coefficients are derivatives, not Taylor coefficients:
\(G(s)\sim\sum H_n/s^{n+1}\), without factorials. Multiplication of
the two formal series gives the directly computable recursion

$$\boxed{c_n=-H_n-\sum_{j=1}^{n-1}H_jc_{n-j}.}\tag{4}$$

The material law independently gives

$$
c(z)=\sum_{k\geq0}(-1)^km_kz^{2k+2}(1+\gamma z)^{-k-1}.
\tag{5}
$$

Thus \(m_0=-H_2>0\), and the common damping is measured by

$$\boxed{\gamma=H_3/(-H_2).}\tag{6}$$

If \(H_2=0\), positivity gives \(m_0=0\) and hence no active resonance
measure. Damping is then unobservable and has no material response to act
on. The nontrivial reconstruction below concerns \(r\geq1\).

For \(n\geq2\),

$$
c_n=\sum_{k=0}^{\lfloor(n-2)/2\rfloor}
(-1)^{n-k-2}\binom{n-k-2}{k}\gamma^{n-2k-2}m_k.
\tag{7}
$$

In particular the even coefficient is triangular:

$$\boxed{
m_k=(-1)^k\left[
c_{2k+2}-\sum_{j=0}^{k-1}(-1)^j
\binom{2k-j}{j}\gamma^{2k-2j}m_j\right].
}\tag{8}
$$

The new moment \(m_k\) first occurs in \(H_{2k+2}\), with coefficient
\((-1)^{k+1}\). Once \(\gamma\) is known, the next odd jump
\(H_{2k+3}\) contains only \(m_0,\ldots,m_k\). Those odd jumps are
consistency data for the common-damping model, rather than new independent
stiffness moments.

For example,

$$m_0=-H_2,\qquad
m_1=H_4-m_0^2+\gamma^2m_0.$$

The sixth-jump variance formula in the preceding chapter is
\(m_2/m_0-(m_1/m_0)^2\). Equations (4) and (8) extend it to every order.

## 3. If the number of resonances is known, how much data reconstructs them?

Assume there are exactly \(r\geq1\) distinct positive stiffnesses with
positive strengths. Moments \(m_0,\ldots,m_{2r-1}\) suffice.
Form the \(r\)-by-\(r\) Hankel matrices

$$M_r=(m_{i+j})_{i,j=0}^{r-1},\qquad
K_r=(m_{i+j+1})_{i,j=0}^{r-1}.\tag{9}$$

Let \(V_{ij}=a_j^i\), \(0\leq i<r\). Then

$$M_r=V\operatorname{diag}(\beta_j)V^T,\qquad
K_r=V\operatorname{diag}(\beta_ja_j)V^T.$$

Distinct nodes and positive strengths imply \(M_r\succ0\). The
generalized eigenvalues of \(K_rx=aM_rx\) are exactly the stiffnesses:

$$\boxed{\det(K_r-aM_r)=\det(M_r)\prod_{j=1}^r(a_j-a).}\tag{10}$$

After sorting these roots, solve the Vandermonde system

$$\sum_j\beta_ja_j^k=m_k,\qquad 0\leq k<r,$$

and recover physical strengths \(b_j=\varepsilon\beta_j\).

An equivalent polynomial construction is useful for the order test below.
Put \(q=(m_r,\ldots,m_{2r-1})^T\), solve

$$M_rc=-q,$$

and define the monic polynomial

$$p_r(a)=a^r+\sum_{k=0}^{r-1}c_ka^k.\tag{11}$$

Its roots are exactly the active stiffnesses. Indeed the moment equations
give \(\sum_j\beta_ja_j^ip_r(a_j)=0\), \(0\leq i<r\), and invertibility
of \(V\operatorname{diag}\beta\) forces \(p_r(a_j)=0\).

By the triangular derivative map, the necessary moments are available
from jumps through order \(4r\). This includes the calibration of common
damping from order three and the background from the initial step.

### Why is order 4r minimal in this data class?

It is not enough to count parameters. Consider the moment map on the open
set of ordered positive nodes and positive strengths,

$$\Phi_L:(\beta_1,a_1,\ldots,\beta_r,a_r)
\longmapsto(m_0,\ldots,m_L).$$

For \(L=2r-1\), its Jacobian is a confluent Vandermonde matrix with

$$\boxed{\det D\Phi_{2r-1}
=\left(\prod_j\beta_j\right)
\prod_{i<j}(a_j-a_i)^4\neq0.}\tag{12}$$

With one fewer moment, the Jacobian still has full row rank \(2r-1\).
To see this, a dependence between its rows would give a polynomial of
degree at most \(2r-2\) with both value and derivative zero at each of
the \(r\) distinct nodes. It would have \(2r\) zeros counting
multiplicity, so it must be zero.

The implicit function theorem therefore produces a one-dimensional family
of distinct positive \(r\)-resonance models with the same moments through
\(m_{2r-2}\). Fix their common \(\gamma\) and \(\varepsilon\). They
then have exactly the same jumps through order \(4r-1\), since the last
odd jump adds no new moment. Positivity and distinctness persist in a
sufficiently small neighborhood. Hence no inverse based only on all these
lower jumps can identify every member of the known-\(r\) class.

The sharp statement is therefore

$$\boxed{\text{Known }r:\quad \text{jumps through order }4r
\text{ suffice and are necessary for a uniform guarantee}.}\tag{13}$$

## 4. If the number is unknown, what certifies that no resonance is missing?

An \(r\)-pole fit from \(2r\) moments does not certify that there are only
\(r\) poles. One more moment resolves that question exactly within the
positive-measure class.

Let \(\mu\) be any positive Borel measure on \((0,\infty)\), with finite
moments through \(m_{2r}\). It may be discrete, continuous or mixed.
Assume \(M_r\succ0\), form \(q,p_r\) as above, and define

$$\boxed{\Delta_r=m_{2r}-q^TM_r^{-1}q.}\tag{14}$$

Expanding the polynomial square and using \(M_rc=-q\) gives

$$\boxed{\Delta_r=\int p_r(a)^2\,d\mu(a)\geq0.}\tag{15}$$

It is also the Schur complement and determinant quotient
\(\det M_{r+1}=\det M_r\,\Delta_r\), with
\(M_{r+1}=(m_{i+j})_{i,j=0}^{r}\).

If \(\Delta_r=0\), positivity forces \(p_r=0\) almost everywhere with
respect to \(\mu\). Its support therefore lies in at most \(r\) roots.
But \(M_r\succ0\) requires at least \(r\) support points. Consequently
the measure has **exactly \(r\) distinct positive atoms**, at the roots of
\(p_r\); the first \(r\) moments uniquely determine their positive
weights. The same argument excludes a continuous component.

Conversely an \(r\)-atomic measure gives \(\Delta_r=0\). Positive
\(\Delta_r\) implies at least \(r+1\) support points. If an earlier
moment matrix is already singular, apply the argument at the first smaller
rank where it terminates. Since \(m_{2r}\) first enters \(H_{4r+2}\),
count certification requires one more even jump than known-count fitting.

### Why does order 4r+1 fail to certify the count?

Fix any positive \(r\)-atomic model and choose a new positive location
\(a_*\) outside its support. Add a positive atom of strength \(\eta\).
The first \(2r\) moments change by
\(\eta(1,a_*,\ldots,a_*^{2r-1})\).

The invertible Jacobian (12) lets the implicit function theorem adjust
the original \(r\) weights and nodes to compensate this change exactly,
for every sufficiently small \(\eta>0\). Positivity and distinctness
persist. The resulting \((r+1)\)-atomic model has the same
\(m_0,\ldots,m_{2r-1}\) as the original.

With the same \(\gamma,\varepsilon\), their jumps through
\(H_{4r+1}\) are identical. Their next moments differ, because the old
measure has \(\Delta_r=0\) and the new one has \(\Delta_r>0\).
This is an exact family of passive counterexamples, not a noise argument
or a parameter count. Therefore

$$\boxed{\text{Unknown order, true count }r:\quad
\text{jumps through }4r+2\text{ certify exactly }r;
\ 4r+1\text{ cannot do so uniformly}.}\tag{16}$$

Certification is relative to the common-damping positive Lorentz measure
class. It does not exclude arbitrary other constitutive laws. For the
continuum Maxwell map, the needed regular derivatives and high-frequency
asymptotics must exist. Appropriate finite spectral moments suffice for
the zero-state oscillator realization; the support argument (15) itself
requires only moments through \(2r\).

| Distinct active resonances | Highest jump order for reconstruction with known count | Highest jump order for count certification against positive mixtures |
|---|---:|---:|
| 1 | 4 | 6 |
| 2 | 8 | 10 |
| 3 | 12 | 14 |
| \(r\) | \(4r\) | \(4r+2\) |

These are highest derivative orders, including all lower jumps, in one
ideal impulse experiment. They are not counts of independent laboratory
measurements or claims of high-order derivative accuracy.

## 5. Can the extra order be seen in exact examples?

Take

$$\mu_2=\tfrac12\delta_3+\tfrac12\delta_5,\qquad
\mu_3=\tfrac18\delta_2+\tfrac34\delta_4+\tfrac18\delta_6.$$

Their first four moments agree:
\((m_0,m_1,m_2,m_3)=(1,4,17,76)\).
Their fourth moments are \(353\) and \(356\), respectively. Both give

$$M_2=\begin{pmatrix}1&4\\4&17\end{pmatrix},\quad
q=\binom{17}{76},\quad p_2(a)=a^2-8a+15.$$

The known-two-resonance inverse returns nodes \(3,5\) and equal strengths
from either data set through \(m_3\). The next moment gives
\(\Delta_2=0\) or \(3\), rejecting the two-resonance interpretation
in the latter case. With common \(\gamma=1\), the corresponding Maxwell
jumps agree through order nine and first differ at order ten.

The main chapter continues its earlier example at stiffnesses \(1,9\).
There \((\delta_1+\delta_9)/2\) and
\(32\delta_{1/2}/81+17\delta_5/81+32\delta_{19/2}/81\) share moments
\((1,5,41,365)\). Their fourth moments are \(3281\) and \(3349\),
so the two-resonance polynomial \(a^2-10a+9\) gives
\(\Delta_2=0\) or \(68\). Their same-damping tenth jumps differ by
\(-68\), after identical jumps through nine.

For the lower known-count frontier, set

$$\widetilde\mu_2=\tfrac45\delta_{7/2}+\tfrac15\delta_6.$$

It shares \((m_0,m_1,m_2)=(1,4,17)\) with \(\mu_2\), but its third
moment is \(155/2\), rather than \(76\). Their same-damping jumps agree
through order seven and first differ at order eight.

## 6. Which assumptions make this certificate meaningful?

The count refers to distinct **active** stiffnesses. Identical resonances
merge into one strength; zero-strength modes are absent from the transfer
function. Exact data cannot distinguish those microscopic decompositions.
The physical frequencies are \(\sqrt{a_j}\); taking a square root has
additional sensitivity near zero stiffness.

Positivity is essential. With signed strengths, \(\int p^2d\mu=0\)
can occur by cancellation and no longer forces support on polynomial roots.
A signed measure at \(2r+2\) distinct nodes can have all moments through
\(2r\) zero, illustrating the obstruction.

Common damping permits the single variable \(s^2+\gamma s\). Unequal
damping, gyroscopic coupling, spatial dispersion, nonlinear response or
time-dependent coefficients require another model and moment space.
Agreement of finitely many odd-jump relations does not establish the model.

Exact identifiability also differs from noise robustness. Close stiffnesses
or small strengths make reconstruction ill conditioned. A zero Schur
complement is a rank certificate, not a stable equality test under
arbitrary measurement error. The companion geometric and stability notes
treat those questions.

## 7. Advanced: can every derivative miss a positive resonance continuum?

Yes, without spectral support or moment-growth restrictions. This is a
physical specialization of classical Stieltjes moment indeterminacy.

Choose a reference stiffness \(a_*>0\), total normalized strength
\(\beta>0\), and dimensionless width \(\sigma>0\). Let
\(Y=\log(a/a_*)\) be normally distributed with mean zero and variance
\(\sigma^2\). The lognormal positive measure is

$$d\mu_0(a)=\frac{\beta}{a\sigma\sqrt{2\pi}}
\exp\!\left[-\frac{\log^2(a/a_*)}{2\sigma^2}\right]da.$$

Define

$$\boxed{d\mu_\rho(a)=\left[1+\rho\sin\!\left(
\frac{2\pi\log(a/a_*)}{\sigma^2}\right)\right]d\mu_0(a),
\qquad -1<\rho<1.}\tag{17}$$

These densities are strictly positive. Every nonnegative integer moment
is finite and independent of \(\rho\). With \(c=2\pi/\sigma^2\),

$$\begin{aligned}
\int a^k\sin(cY)\,d\mu_0
&=\beta a_*^k\operatorname{Im}
\exp\left[\tfrac12\sigma^2(k+ic)^2\right]\\
&=\beta a_*^k e^{\sigma^2k^2/2-2\pi^2/\sigma^2}
\sin(2\pi k)=0.
\end{aligned}$$

Consequently

$$\boxed{m_k=\beta a_*^k e^{\sigma^2k^2/2},\qquad
k=0,1,2,\ldots.}\tag{18}$$

The jump recursion makes all field derivative jumps identical, for the
same \(\varepsilon\) and any fixed common \(\gamma\geq0\). This holds
from **zero initial material state**. Prior hidden memory is not causing
the ambiguity.

### Why do these Maxwell responses have every derivative?

For each measure use the real Hilbert space \(\mathcal H=L^2(\mu_\rho)\),
the constant vector \(v(a)=1\), and the nonnegative self-adjoint
multiplication operator \((Kf)(a)=af(a)\). Write normalized displacement
and field as \(u,e\), and introduce the oscillator coordinate \(q\):

$$q''+\gamma q'+Kq=e\,v,\qquad e=u-\langle v,q\rangle.$$

The current-controlled equation is

$$q''+\gamma q'+Aq=u\,v,\qquad
A=K+|v\rangle\langle v|.\tag{19}$$

The rank-one term is bounded and positive, so \(A\) is self-adjoint and
nonnegative on \(D(K)\). All moments are finite, giving
\(\|K^nv\|^2=m_{2n}<\infty\). The rank-one term maps every vector to
a multiple of \(v\), so \(A^nv\) is a finite linear combination of
\(K^jv\); thus \(v\) belongs to every power domain of \(A\).

For the unit step \(u=1\), with \(q(0)=q'(0)=0\), the spectral solution
is smooth from the right to every order. Differentiated scalar oscillator
kernels grow only polynomially in the spectral variable on a bounded time
interval, and the stated power-domain bounds justify differentiation under
the spectral integral.

For regular driving the normalized energy is

$$\mathscr E=\frac{e^2}{2}
+\frac12\left(\|q'\|^2+\langle q,Kq\rangle\right),\qquad
e\,u'=\mathscr E'+\gamma\|q'\|^2.$$

This continuum is therefore passive. The rank-one resolvent identity gives

$$G_\rho(s)=\frac1{s[1+F_\rho(s^2+\gamma s)]},\qquad
F_\rho(x)=\int\frac{d\mu_\rho(a)}{x+a}.\tag{20}$$

Distinct \(\rho\) give distinct measures and therefore distinct Stieltjes
transforms. Injectivity follows, for example, by writing
\(F(x)=\int_0^\infty e^{-xt}[\int e^{-at}d\mu(a)]dt\) and using
Laplace-transform uniqueness twice. Since \(s^2+\gamma s\) covers
\((0,\infty)\) for \(s>0\), the causal field transforms and their full
responses differ.

Thus even all derivatives at the event fail to determine the complete
response in this unbounded-spectrum class. This is not a claim that equal
full time records hide these different transfer functions, or that the
media are indistinguishable on every finite observation interval.

### An explicit response difference beyond every derivative order

The difference has the exact expression, for \(x>0\),

$$\boxed{F_\rho(x)-F_0(x)
=-\frac{\rho\beta\sqrt{2\pi}}{\sigma x}
\exp\!\left[-\frac{\log^2(x/a_*)+3\pi^2}{2\sigma^2}\right]
\cos\!\left[\frac{\pi\log(x/a_*)}{\sigma^2}\right].}\tag{21}$$

Here \(x\) is a positive Stieltjes/Laplace variable, not a real temporal
frequency. For Maxwell, set \(x=s^2+\gamma s\) with real \(s>0\).

To prove the formula, put \(X=x/a_*\) and consider

$$J(X)=\frac1{\sigma\sqrt{2\pi}}\int_{\mathbb R}
\frac{e^{-y^2/(2\sigma^2)}e^{2\pi i y/\sigma^2}}{X+e^y}\,dy.$$

Complete the square and set \(z=y-2\pi i\):

$$J(X)=\frac{e^{-2\pi^2/\sigma^2}}{\sigma\sqrt{2\pi}}
\int_{\mathbb R-2\pi i}\frac{e^{-z^2/(2\sigma^2)}}{X+e^z}\,dz.$$

Moving the contour to the real axis crosses just the pole
\(z_0=\log X-i\pi\), with residue
\(-e^{-(\log X-i\pi)^2/(2\sigma^2)}/X\). The lower integral equals
the real-line integral plus \(2\pi i\) times this residue; the vertical
sides vanish by Gaussian decay. The real-line integral is real. Taking
the imaginary part and multiplying by \(\rho\beta/a_*\) proves (21),
including its sign and dimensional factor.

At \(x=a_*\), symmetry gives \(F_0(a_*)=\beta/(2a_*)\).
For \(\sigma=2,\beta=a_*=1\),

$$F_{1/2}(1)=0.4845238860370998637758322933,$$
$$F_{-1/2}(1)=0.5154761139629001362241677067.$$

The nonzero difference decays faster than every inverse power as
\(x\to\infty\), so it is invisible in the complete inverse-power
expansion. A calibrated Laplace-response value at \(x=a_*\) identifies
\(\rho\) within this specified family, although the sensitivity worsens
exponentially as \(\sigma\to0\).

### Where does analyticity fail?

Smoothness does not imply analyticity. At \(\gamma=0\),

$$H_{2k+2}=(-1)^{k+1}\langle v,A^kv\rangle.$$

Every word in \(K\) and \(|v\rangle\langle v|\) contributes a product
of positive moments. The all-\(K\) word alone gives

$$|H_{2k+2}|\geq m_k=\beta a_*^k e^{\sigma^2k^2/2}.$$

This outgrows \(CR^{-2k-2}(2k+2)!\) for every \(C,R>0\), so the time
Taylor series has zero radius of convergence. All derivatives exist, yet
they do not encode the response away from the event. The equal-jet
construction also holds for any fixed positive common damping; the
zero-damping member makes the nonanalytic mechanism especially explicit.

Bounded spectral support changes the conclusion. Polynomials are dense in
continuous functions on a compact interval, so equality of all moments
forces equality of positive measures there. Finite mixtures have rational
transfer functions and analytic impulse increments. The lognormal family
uses unbounded support and sufficiently rapid moment growth; it contradicts
neither the finite-rank certificate nor bounded-support uniqueness.

## 8. Which part is established mathematics?

Positive moment matrices, polynomial annihilators and finite-support
reconstruction are classical. Stieltjes develops positive-pole sums and
moment determinants in sections 8 and 24, and a moment-indeterminate
positive-density family in section 55 [1]. Curto and Fialkow give systematic
truncated Hamburger, Hausdorff and Stieltjes existence and uniqueness
results using recursive singular Hankel matrices [2]. The square-polynomial
certificate here is an elementary one-variable instance. State realization
from response coefficients has precedent in Ho and Kalman [3].

The result assembled here is the explicit Maxwell calibration and
jump-to-moment map, the sharp distinction between known-count fitting and
count certification, and a passive continuum realization of all-orders
local blindness. These moment methods do not originate in geometric
algebra. Their physical interpretation and precise measurement scope are
the purpose of this derivation.

1. T.-J. Stieltjes, *Recherches sur les fractions continues*, Annales de
   la Faculté des sciences de Toulouse **8**(4), J1–J122 (1894), especially
   sections 8, 24 and 55.
   [Original paper](https://www.numdam.org/item/AFST_1894_1_8_4_J1_0.pdf).
2. R. E. Curto and L. A. Fialkow, *Recursiveness, Positivity, and Truncated
   Moment Problems*, Houston Journal of Mathematics **17**(4), 603–635
   (1991). [Original paper](https://hjm.math.uzh.ch/v017n4/0603CURTO.pdf).
3. B. L. Ho and R. E. Kalman, *Effective construction of linear state-variable
   models from input/output functions* (1966).
   [Primary NASA record](https://ntrs.nasa.gov/citations/19670049337).
