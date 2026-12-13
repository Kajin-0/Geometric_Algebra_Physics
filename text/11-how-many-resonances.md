# 11. How many resonances can a field reveal?

**Optional application study: finite descriptions and limits of local information.** Section 2 gives the geometric closure idea. The reconstruction, noise, quadrature and continuum sections are advanced branches with distinct data models. See the [concept map](../CONCEPT_MAP.md); they are not required to complete the core.

The preceding chapter showed how an electric-field derivative can expose
something missing from a proposed material model. A positive mixture of
Lorentz resonances can imitate one oscillator through five regular
derivative jumps. The sixth measures the variance of its restoring
stiffnesses.

What happens if we keep differentiating? Can we count the resonances,
reconstruct them, and decide when a simpler model is accurate enough?

These are three different questions. Exact counting concerns whether a
quantity is precisely zero. Approximation concerns how large an error
that quantity permits. Measurement concerns whether the error can be
distinguished from noise. A single geometric construction connects all
three.

There is also a more surprising endpoint: with an unrestricted positive
continuum of resonances, even every derivative at the initial event need
not determine the later response.

## 1. What material and experiment are we considering?

We restrict the material model deliberately. Each polarization obeys

$$
P_j''+\gamma P_j'+a_jP_j=b_jE,\qquad
D=\varepsilon E+\sum_jP_j,
\tag{1}
$$

with positive background \(\varepsilon\), positive stiffnesses \(a_j\),
positive strengths \(b_j\), and one common damping constant \(\gamma\ge0\).
There is no gyroscopic term in this chapter. The undamped material
frequency is \(\sqrt{a_j}\); \(a_j\) itself is a squared frequency.

Work with one spatial polarization in the ideal homogeneous, spatially
uniform Maxwell experiment. A periodic bulk realization has \(B=H=0\) and

$$D'=-J_{\rm free}.$$

The prescribed current is a bulk control. We are not assuming that an
arbitrary boundary illumination realizes it inside an unknown specimen.

A calibrated current impulse \(-Q\delta(t)\), with no regular current on
an interval immediately before and after it, gives \([D]=Q\).
The oscillator coordinates and velocities remain continuous, so the field
jump \(A=[E]\) calibrates \(\varepsilon=Q/A\). Define

$$
H_k=\frac{[E^{(k)}]}{A},\qquad H_0=1,\quad H_1=0.
\tag{2}
$$

The brackets denote differences of ordinary one-sided derivatives. They
are not distributional derivatives of the discontinuous field. An arbitrary
pre-existing finite oscillator state cancels from these jump differences.

Normalize the strengths and collect them into a positive measure:

$$
\beta_j=\frac{b_j}{\varepsilon},\qquad
d\mu(a)=\sum_j\beta_j\delta_{a_j}(da),\qquad
m_k=\int a^k\,d\mu(a).
\tag{3}
$$

Coincident stiffnesses are merged. Thus a resonance count means the number
of distinct active stiffnesses, not the number of microscopic constituents.
Write \(\beta=m_0\).

For a zero-state unit displacement step, or for the driven response minus
the undriven continuation from the same initial state, the normalized
field transform is

$$
G(s)=\frac{1}{s[1+F(s^2+\gamma s)]},\qquad
F(x)=\int\frac{d\mu(a)}{x+a},\quad x>0.
\tag{4}
$$

This distinction about initial state will matter later. Jump differences
can cancel unknown memory locally; an entire future trace contains its
undriven continuation unless that continuation is removed or the system
starts at rest.

### How do field derivatives become spectral moments?

Set \(z=1/s\), write the formal high-frequency expansion
\(h(z)=sG(s)=\sum_{n\ge0}H_nz^n\), and form

$$
c(z)=\frac1{h(z)}-1.
$$

Equation (4) gives

$$
c(z)=
\sum_{k\ge0}(-1)^km_kz^{2k+2}(1+\gamma z)^{-k-1}.
\tag{5}
$$

This can be used as a formal expansion; convergence is not assumed.
If \(c(z)=\sum c_nz^n\), then \(c_0=0\), and for \(n\ge1\) the coefficients satisfy

$$
c_n=-H_n-\sum_{j=1}^{n-1}H_jc_{n-j}.
\tag{6}
$$

The first recoveries are

$$
\boxed{
m_0=-H_2,\qquad
\gamma=\frac{H_3}{-H_2},\qquad
m_1=H_4-m_0^2+\gamma^2m_0.
}
\tag{7}
$$

Every new \(m_k\) first enters \(H_{2k+2}\), with coefficient
\((-1)^{k+1}\). Once \(\gamma\) is known, the intervening odd derivative
checks the common-damping model without adding another stiffness moment.
If \(H_2=0\), positivity forces \(\mu=0\); there is no active resonance,
and its damping cannot be inferred.

The complete recursion and an independent state-space derivation are in
the [reconstruction note](../research/resonance-moment-reconstruction.md).

## 2. What geometric object is hidden in the moments?

For a finite mixture, introduce vectors in the internal spectral space:

$$
f_k=(\sqrt{\beta_1}a_1^k,\ldots,\sqrt{\beta_N}a_N^k).
$$

Then

$$f_i\cdot f_j=m_{i+j}.$$

The matrix

$$M_r=[m_{i+j}]_{i,j=0}^{r-1}$$

is therefore a Gram matrix, and

$$
\boxed{\det M_r=|f_0\wedge f_1\wedge\cdots\wedge f_{r-1}|^2.}
\tag{8}
$$

The wedge product now measures volume in the space of internal spectral
features. It is not a spacetime bivector and is not limited to three
spatial directions. For a continuous spectrum the same construction uses
\(1,a,\ldots,a^{r-1}\) in \(L^2(\mu)\).

The physical question becomes geometric: does another power of stiffness
produce a new independent direction?

Suppose \(M_r\) is positive definite, and let

$$
q=(m_r,\ldots,m_{2r-1})^T,\qquad
p_r(a)=a^r+\sum_{k=0}^{r-1}c_ka^k,\qquad c=-M_r^{-1}q.
$$

This polynomial removes from \(f_r\) its projection onto the earlier
vectors. Its squared remaining height is

$$
\boxed{
\Delta_r
=m_{2r}-q^TM_r^{-1}q
=\int p_r(a)^2\,d\mu(a)
=\frac{\det M_{r+1}}{\det M_r}\ge0.
}
\tag{9}
$$

The integral explains why the sign matters. Every active resonance
contributes a nonnegative amount. If \(\Delta_r=0\), all the positive
spectral weight must lie at roots of \(p_r\). There are at most \(r\) such
roots. Positive definiteness of \(M_r\) requires at least \(r\) support
points. Hence

$$
\boxed{M_r>0,\quad\Delta_r=0
\quad\Longrightarrow\quad
\text{exactly }r\text{ distinct active resonances}.}
\tag{10}
$$

This also excludes an additional continuous component. Positivity is doing
essential work; signed spectral contributions could cancel in ways that
invalidate this argument.

### Why does the first area measure coupling into hidden motion?

Define

$$
y_j=\frac{P_j}{\varepsilon\sqrt{\beta_j}},\quad
v_j=\sqrt{\beta_j},\quad n=\frac{v}{\sqrt\beta},\quad
u=\frac D\varepsilon.
$$

Eliminating \(E\) from (1) gives

$$
y''+\gamma y'+Ay=vu,\qquad
A=\operatorname{diag}(a_j)+vv^T,\qquad E=u-v^Ty.
\tag{11}
$$

The field drives and reads the same internal direction \(n\). Coordinates
orthogonal to \(n\) have zero net polarization, but can influence that
direction through the stiffness operator. Write

$$
An=(\bar a+\beta)n+c,\qquad c\perp n,\qquad
\bar a=\frac{m_1}{\beta}.
$$

A direct calculation gives

$$
\boxed{
|c|^2=|n\wedge An|^2
=\frac{m_2}{\beta}-\bar a^2
={\rm Var}_w(a).
}
\tag{12}
$$

Thus the variance is the squared coupling out of the collective
polarization observed by Maxwell's equation. If the wedge vanishes, that
direction is invariant and its motion closes on one oscillator.
Correspondingly, \(\Delta_1=\beta\,{\rm Var}_w(a)\).

This is a useful geometric-algebra habit: interpret a vanishing exterior
product as closure of physically relevant directions. Ordinary matrix
methods express the same fact; the geometric picture makes the reason
for the cancellation visible.

## 3. How much ideal data reconstructs a finite spectrum?

When the resonance count \(r\) is known, the first \(2r\) moments suffice.
Set

$$K_r=[m_{i+j+1}]_{i,j=0}^{r-1}.$$

The stiffnesses are the generalized eigenvalues of

$$K_rx=aM_rx.$$

Equivalently, they are the roots of \(p_r\). Once those nodes are known,
the first \(r\) moment equations form a Vandermonde system for their
positive strengths.

Certifying the count needs one additional moment: the nonnegative
\(\Delta_r\) in (9).

| Question | Moments needed | Highest regular derivative jump |
|---|---|---:|
| Reconstruct a spectrum known to have \(r\) resonances | \(m_0,\ldots,m_{2r-1}\) | \(4r\) |
| Certify exactly \(r\) against unrestricted positive mixtures or measures | \(m_0,\ldots,m_{2r}\) | \(4r+2\) |

These are sharp derivative-prefix orders in this ideal calibrated
experiment. They are not numbers of independent sensors or noisy samples.

Why are lower orders insufficient? The Jacobian of the first \(2r\)
moments with respect to \((\beta_1,a_1,\ldots,\beta_r,a_r)\) has determinant

$$
\left(\prod_j\beta_j\right)
\prod_{i<j}(a_j-a_i)^4.
\tag{13}
$$

It is nonzero for distinct positive active nodes. Keeping one fewer moment
fixed leaves a genuine local one-parameter family of positive spectra.
Likewise, adding a small positive extra oscillator allows the original
nodes and strengths to adjust while preserving the first \(2r\) moments.
The proofs use the implicit function theorem, rather than parameter
counting alone.

### Can two and three resonances really look identical this far?

In fixed reference units, compare

$$
\mu_2=\tfrac12\delta_1+\tfrac12\delta_9
$$

with

$$
\mu_3=\tfrac{32}{81}\delta_{1/2}
+\tfrac{17}{81}\delta_5
+\tfrac{32}{81}\delta_{19/2}.
$$

They have exactly the same moments

$$
(m_0,m_1,m_2,m_3)=(1,5,41,365).
$$

Their fourth moments are \(3281\) and \(3349\). The common fitted
polynomial is \(p_2(a)=a^2-10a+9\), giving

$$\Delta_2(\mu_2)=0,\qquad\Delta_2(\mu_3)=68.$$

With common damping \(\gamma=1\), their field jumps agree through order
nine. Their tenth jumps are respectively \(-499\) and \(-567\). A
two-resonance reconstruction can fit the earlier data perfectly while
the true material contains three resonances.

## 4. If exact counting fails, can a reduced model still be useful?

A small \(\Delta_r\) cannot certify that extra modes are absent. It can
nevertheless certify an accurate response.

Let \(\mu_r\) be the positive \(r\)-node Gaussian quadrature measure of
\(\mu\): it matches \(m_0,\ldots,m_{2r-1}\). This construction replaces a
complicated positive spectrum with \(r\) effective resonances.
Here \(M_r\) is positive definite; if a moment matrix is singular, reduce
the order to the actual support rank.

For finite positive mixtures, or positive measures on a compact interval
of strictly positive stiffnesses, the following bound holds with common
\(\gamma\ge0\):

$$
\boxed{
\sup_{0\le t\le T}|E_\mu(t)-E_{\mu_r}(t)|
\le U\Delta_r\frac{T^{4r+2}}{(4r+2)!},
\qquad |u(t)|\le U.
}
\tag{14}
$$

Both models receive the same prescribed displacement input. Their
responses start at zero state, or are matched driven-minus-undriven
increments. Arbitrary unmatched initial memories are not covered.

For a unit step the first difference is exactly

$$
E_\mu(t)-E_{\mu_r}(t)
=-\Delta_r\frac{t^{4r+2}}{(4r+2)!}+O(t^{4r+3}).
\tag{15}
$$

The leading power and coefficient therefore cannot be improved uniformly
at short time. No claim is made that (14) is an optimal long-time estimate.
The dimensions also check: \(a\) and \(\beta\) have units of inverse time
squared, so \(\Delta_r\) has units of inverse time to the power \(4r+2\).

### Why does the same quantity govern both count and error?

Orthogonalizing \(1,a,a^2,\ldots\) turns the stiffness operator into a
tridiagonal chain. If its successive couplings are
\(\ell_1,\ldots,\ell_r\), orthogonal-polynomial norms give

$$\Delta_r=\beta(\ell_1\cdots\ell_r)^2.$$

The Maxwell feedback \(vv^T=\beta nn^T\) changes only the chain's first
diagonal entry. The couplings to further internal directions remain
unchanged. Cutting the chain after \(r\) sites is exactly the Gaussian
reduced model.

The scalar oscillator impulse kernel \(h_\kappa\) obeys
\(|h_\kappa(t)|\le t\), by positive energy and nonnegative damping.
Repeated differentiation in stiffness gives

$$
\partial_\kappa^k h_\kappa=(-1)^k k!h_\kappa^{*(k+1)},\qquad
|\partial_\kappa^k h_\kappa(t)|
\le k!\frac{t^{2k+1}}{(2k+1)!}.
$$

Hermite interpolation at the Gaussian nodes converts this bound into a
kernel error proportional to \(\Delta_r\). Convolution with the bounded
input gives (14). The
[resolution note](../research/resonance-resolution-and-noise.md)
contains the full argument.

For an absolute error tolerance \(\tau\), a sufficient time range is

$$
T\le
\left[\frac{(4r+2)!\tau}{U\Delta_r}\right]^{1/(4r+2)}.
\tag{16}
$$

If \(\Delta_r=0\), the reduction is exact. If current rather than
displacement is bounded, \(|J_{\rm free}|\le J_0\) with initial
displacement zero gives the distinct bound

$$
|E_\mu(t)-E_{\mu_r}(t)|
\le\frac{J_0}{\varepsilon}\Delta_r
\frac{t^{4r+3}}{(4r+3)!}.
$$

The excitation constraint belongs in any quantitative resolution claim.

## 5. What can measurements establish when the data have error?

Suppose the measured field has an unknown error bounded by \(\eta\) in
sup norm. Two exact traces separated by at most \(2\eta\) have a common
possible observation: their midpoint. No reconstruction algorithm can
always distinguish them from such data.

Equation (14) therefore supplies a sufficient ambiguity condition:

$$
U\Delta_r\frac{T^{4r+2}}{(4r+2)!}\le2\eta.
\tag{17}
$$

For equal strengths at \(a-\delta,a+\delta\),
\(\Delta_1=\beta\delta^2\). A single oscillator at their mean can then be
indistinguishable whenever

$$
\delta\le\sqrt{\frac{1440\eta}{U\beta T^6}}.
\tag{18}
$$

Here \(\delta\) is half the stiffness separation. The frequency separation
is \(\sqrt{a+\delta}-\sqrt{a-\delta}\), approximately
\(\delta/\sqrt a\) for a small split. This is a sufficient ambiguity
bound, not a universal optimal resolution threshold.

Weak oscillators create a second obstruction: at fixed separation their
effect tends to zero with their strength. Uniform stable counting needs
both strength and separation information. Equation (13) displays the
two degeneracies directly.

### Can we replace unstable counting with a robust statement?

Normalize stiffness by a fixed reference, \(x=a/a_*\), and strength to a
probability measure \(\nu\). For any chosen real centers
\(C=\{c_1,\ldots,c_r\}\), define

$$
p_C(x)=\prod_{j=1}^r(x-c_j),\qquad
\eta_C=\int p_C(x)^2\,d\nu(x).
$$

Every absolute factor \(|x-c_j|\) is at least the distance to the nearest
center. Therefore

$$
\boxed{
\nu\{x:\operatorname{dist}(x,C)\ge d\}
\le\min\{1,\eta_C/d^{2r}\}.
}
\tag{19}
$$

This bounds the fraction of oscillator strength far from the proposed
centers, even if there are infinitely many individual resonances.
Moving each point to its nearest center also gives a root mean square
stiffness displacement at most \(\eta_C^{1/(2r)}\).

For distinct centers, put

$$g_C=2^{1-r}\min_i\prod_{j\ne i}|c_i-c_j|.$$

Then the same transport has root mean square displacement at most
\(\sqrt{\eta_C}/g_C\), and the tail bound improves to
\(\eta_C/(g_C^2d^2)\) when this is smaller.

These claims survive validated moment intervals. If
\(|\widehat u_k-u_k|\le e_k\) and \(p_C(x)=\sum c_ix^i\), use

$$
\eta_C\le
\widehat\eta_C+\sum_{i,j}|c_ic_j|e_{i+j}.
\tag{20}
$$

The intervals must already account for normalization and measurement
calibration; converting raw noisy traces into them is a separate task.

For example, take centers \(1,3\) and the true spectrum
\(0.49\delta_1+0.02\delta_2+0.49\delta_3\). Here
\(\eta_C=0.02\), \(g_C=1\), and exactly \(2\%\) of the strength is a
distance one from the centers. If the measured residual is \(0.02\) and
each normalized moment error is at most \(10^{-6}\), the certified tail
is at most \(2.0064\%\). This is useful information
without claiming that the middle resonance does not exist.

The [geometry note](../research/resonance-geometry-and-prior-art.md)
gives the full transport and noisy-data estimates.

## 6. Can we bound a response without reconstructing the spectrum?

Yes. Positivity lets us turn a polynomial identity into an observable
inequality. For every real polynomial \(p\),

$$
\frac1{x+a}-[2p(a)-(x+a)p(a)^2]
=\frac{[1-(x+a)p(a)]^2}{x+a}\ge0.
\tag{21}
$$

The polynomial part can be integrated using finitely many moments.
Optimizing over polynomials of degree at most \(r-1\) gives

$$
F(x)\ge
v_r^T(xM_r+K_r)^{-1}v_r,\qquad
v_r=(m_0,\ldots,m_{r-1})^T.
\tag{22}
$$

This is attained by the Gaussian \(r\)-node model for the moment budget
through \(m_{2r-1}\). A known stiffness floor \(a\ge L\ge0\) supplies an
upper bound by applying the same construction to
\((a-L)d\mu(a)\).

At the first order, with mean \(\bar a\), variance \(\mathcal V\), and
\(d=\bar a-L>0\),

$$
\boxed{
\frac{\beta}{x+\bar a}
\le F(x)\le
\frac{\beta}{x+L}
\left[1-\frac{d^2}{d(x+\bar a)+\mathcal V}\right].
}
\tag{23}
$$

For \(\beta=1,\bar a=5,\mathcal V=16,x=1\), using \(L=0\) gives

$$\frac16\le F(1)\le\frac{21}{46}.$$

Knowing that \(a\ge1\) improves the upper bound to \(3/10\), attained by
the equal-strength resonances at \(1,9\). The stiffness floor contains
information that the first three moments do not supply.

These are real positive Laplace-axis inequalities. Through (4) they
bound a Laplace-weighted field integral. They are not pointwise bounds
on an oscillating time trace or ordering statements for complex
susceptibility at real temporal frequency.

The completed squares also give rigorous bounds with moment errors:
integrate their polynomial coefficients against the estimated moments,
then subtract or add the sum of absolute coefficients times the
corresponding error bounds. A noisy Hankel matrix need not be declared
positive or assigned an exact rank.

### Can the same early moments bound the static susceptibility?

Without a positive stiffness floor, a finite upper bound can fail.
Fix \(\beta,\bar a,\mathcal V>0\). For \(0<t<\bar a\), take stiffnesses

$$t,\qquad z_t=\bar a+\frac{\mathcal V}{\bar a-t}$$

with normalized weights

$$
w_t=\frac{\mathcal V}{\mathcal V+(\bar a-t)^2},
\qquad 1-w_t.
$$

Their strength, mean and variance are independent of \(t\), so their
field jumps agree through order seven. Yet

$$
F_t(0)=\beta\left(\frac{w_t}{t}+\frac{1-w_t}{z_t}\right)
\longrightarrow\infty\quad(t\downarrow0).
\tag{24}
$$

A restoring force can soften toward zero while the early moments stay
fixed. Every member remains a positive passive Lorentz model.
The [response-envelope note](../research/resonance-response-envelopes.md)
proves the general bounds, their sharpness for their stated moment
budgets, and the noisy square certificates.

## 7. Advanced: can every derivative still miss a physical difference?

For a finite number of resonances, the increment is analytic and the
finite reconstruction above applies. A positive continuum with unbounded
stiffness support permits a different phenomenon.

Let \(\log(a/a_*)\) have a Gaussian distribution of mean zero and variance
\(\sigma^2>0\),
and let the resulting lognormal measure \(\mu_0\) have total strength
\(\beta\). Define the family

$$
d\mu_\rho(a)=
\left[
1+\rho\sin\!\left(\frac{2\pi\log(a/a_*)}{\sigma^2}\right)
\right]d\mu_0(a),\qquad |\rho|<1.
\tag{25}
$$

Every member is positive. A Gaussian integral gives

$$
\boxed{
m_k(\rho)=\beta a_*^k e^{\sigma^2k^2/2}
\quad\text{for every integer }k\ge0,
}
\tag{26}
$$

independently of \(\rho\). The sine perturbation contributes a factor
\(\sin(2\pi k)=0\).

Hence these media, with the same background and common damping, have
identical field-jump derivatives of every order, even when each starts
at rest.

They nevertheless have different transforms \(F_\rho(x)\), and therefore
different complete causal responses. In reference units
\(\beta=a_*=1\), at \(\sigma=2,x=1\),

$$
F_{1/2}(1)\simeq0.48452388603710,\qquad
F_{-1/2}(1)\simeq0.51547611396290.
\tag{27}
$$

This is an explicit finite observable difference, despite equality of
every initial derivative.

### What assumption about differentiation failed?

Smoothness did not fail; analyticity failed.
The passive continuum realization uses \(Kf(a)=af(a)\) on \(L^2(\mu)\),
\(v=1\), and \(A=K+|v\rangle\langle v|\):

$$
q''+\gamma q'+Aq=uv,\qquad e=u-\langle v,q\rangle.
$$

All moments are finite, which places \(v\) in the domain of every
required operator power. Thus all right derivatives exist.
For \(\gamma=0\), however,

$$
|H_{2k+2}|=\langle v,A^kv\rangle\ge
\beta a_*^k e^{\sigma^2k^2/2}.
$$

The Taylor series has zero radius of convergence. It cannot reconstruct
the response away from the initial event.

For regular driving, away from the ideal impulse, the realization has
the positive energy balance

$$
e\,u'=
\frac{d}{dt}\left[
\frac{e^2}{2}
+\frac{\|q'\|^2+\langle q,Kq\rangle}{2}
\right]
+\gamma\|q'\|^2.
\tag{28}
$$

The ambiguity therefore survives causality and passivity. It exploits
unbounded spectral support and sufficiently rapid moment growth. On a
fixed compact support, equality of all moments forces equality of the
positive measure.

This result concerns equality of all derivatives at the event. It does
not say that the complete time records coincide, or that the two media
are indistinguishable on every finite observation interval. The
[advanced reconstruction proof](../research/resonance-moment-reconstruction.md)
provides the operator-domain argument and a closed formula for
\(F_\rho-F_0\).

## 8. What should we carry back to ordinary electromagnetism?

Differentiating Maxwell's equation can reveal a conservation law or a
wave equation. Here, differentiating a calibrated material response reveals
a sequence of geometric volumes.

An exactly vanishing volume gives a closed finite description. A small
nonzero height gives an error certificate for an effective description.
Positivity turns incomplete information into inequalities for spectral
weight and measurable response. The continuum example then shows why
complete local differential information can still require a global
assumption about the admissible material class.

The mathematical mechanisms are classical: positive moment theory,
orthogonal polynomials, Gaussian quadrature, and moment indeterminacy.
Their connection through this electromagnetic control model is the
subject of the chapter. The wedge interpretation belongs to geometric
algebra, but the conclusions are equally expressible in matrix and
spectral language. No exclusive capability or new law of electromagnetism
is being claimed.

## Exercises

1. Starting from (5)–(6), derive \(H_2,H_3,H_4\), then show that
   \(m_2\) first enters \(H_6\) with coefficient \(-1\).
2. Verify both spectra in section 3 have moments
   \((1,5,41,365)\). Evaluate \(\int(a^2-10a+9)^2d\mu\).
3. Derive (12) from (11). Which internal direction can the electric
   field observe directly, and why do the other directions matter?
4. For two equal-strength resonances, derive the \(T^6\) approximation
   bound and state precisely which frequency variable is separated.
5. Prove (19) without assuming finitely many resonances. Derive the
   improvement using \(g_C\).
6. Complete the square in (21), optimize its moment integral, and
   recover the one-node lower bound \(\beta/(x+\bar a)\).
7. Verify that the two-node family in section 6 has fixed mean and
   variance while its static susceptibility diverges.
8. Evaluate the Gaussian integral behind (26). Explain why the
   conclusion does not contradict uniqueness for compact support.

## Further reading and proof notes

The complete derivations and reproducible exact checks accompany this
chapter:

- [Moment reconstruction, sharp derivative orders, and the continuum obstruction](../research/resonance-moment-reconstruction.md).
- [Finite-time reduction, noise ambiguity, and inverse conditioning](../research/resonance-resolution-and-noise.md).
- [Exterior volumes and robust spectral localization](../research/resonance-geometry-and-prior-art.md).
- [Sharp response envelopes and noisy polynomial certificates](../research/resonance-response-envelopes.md).

Primary mathematical precedents include:

- T.-J. Stieltjes, [Recherches sur les fractions continues](https://www.numdam.org/item/AFST_1894_1_8_4_J1_0.pdf)
  (1894), especially sections 8, 24 and 55: positive poles, Hankel
  determinants, and moment-indeterminate positive distributions.
- R. E. Curto and L. A. Fialkow,
  [Recursiveness, Positivity, and Truncated Moment Problems](https://hjm.math.uzh.ch/v017n4/0603CURTO.pdf)
  (1991): singular positive moment matrices and finite-support recovery.
- G. H. Golub and J. H. Welsch,
  [Calculation of Gauss Quadrature Rules](https://web.stanford.edu/class/cme335/spr11/S0025-5718-69-99647-1.pdf)
  (1969): Jacobi matrices, nodes, weights and polynomial exactness.
- G. H. Golub and G. Meurant,
  [Matrices, moments and quadrature](https://www.gerard-meurant.fr/mmq_1993.pdf)
  (1994): positive matrix responses and quadrature bounds.

Previous: [How can we read a material's memory?](10-reading-material-memory.md)
