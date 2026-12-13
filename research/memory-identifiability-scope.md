# What does identifying a material with memory actually determine?

**Checkpoint 10; 2026-12-13.** Scope, exact obstructions, and auxiliary
constructions for the passive gyroscopic Lorentz model. These are derived
results with unverified individual publication priority. The underlying
ideas of state observability and modulating-function identification are
established; no general novelty claim is made. The symbolic checks are in
[check_memory_scope.py](check_memory_scope.py).

## 1. Which internal variable is physically measured?

At a fixed material point, use physical time and SI-style Maxwell signs:

\[
P''+\gamma P'+aP+\Omega\times P'=bE,
\qquad
D=\varepsilon_\infty E+P,
\qquad H=\mu^{-1}B.
\tag{1}
\]

Here \(a,b,\gamma,\varepsilon_\infty>0\), \(\Omega\in\mathbb R^3\),
and the coefficients are constant over the observation interval. Assume
the magnetic law is known and instantaneous. No spatial homogeneity is
needed to extract the local polarization current, provided the actual
\(\nabla\times H\) is measured. The local oscillator model contains no
spatial derivatives of \(P\).

Ampère–Maxwell gives the observable

\[
R:=\nabla\times H-J_{\rm free}=D',
\qquad
\boxed{V:=R-\varepsilon_\infty E'=P'.}
\tag{2}
\]

This requires calibrated free current, the magnetic response, and the
stated background permittivity. A residual of an abstract constitutive
equation is not automatically this physical current.

Integrating \(R\) alone gives

\[
D(t)=D(t_0)+\int_{t_0}^{t}R(s)\,ds.
\tag{3}
\]

The initial vector is not determined by this integration. Gauss's law
constrains its spatial divergence, and does not determine an arbitrary
spatially constant offset. Consequently, prescribing a source history does
not by itself establish \(D(t_0)=0\) or \(P(t_0)=0\).

The physically normalized variable is \(P\), rather than an arbitrarily
normalized microscopic oscillator coordinate. If an alternative description
uses \(P=gp\) and an oscillator drive \(gE\), then \(b=g^2\). The
replacement \((g,p)\mapsto(-g,-p)\) preserves every electromagnetic
observable. There is no extra measurable sign of \(g\) to reconstruct.

## 2. Does an unknown initial state prevent reconstruction?

Not once the model coefficients have been identified. Define

\[
G_\Omega:=\gamma I+[\Omega]_\times,
\qquad [\Omega]_\times x=\Omega\times x.
\]

Equation (1) itself reconstructs the missing state:

\[
\boxed{P(t)=\frac{bE(t)-V'(t)-G_\Omega V(t)}{a}.}
\tag{4}
\]

Thus \((P,V)\) is observable from \(E,V,V'\) for known coefficients and
\(a>0\). A prior reset is unnecessary. This is a model-dependent
reconstruction, rather than a direct measurement of \(P\).

There is also a useful sufficiency statement. Let \(E\in C^1\) and
\(V\in C^2\) satisfy the differentiated input-output equation

\[
\boxed{V''+G_\Omega V'+aV=bE'.}
\tag{5}
\]

Define \(P\) by (4). Differentiation and (5) give

\[
P'=(bE'-V''-G_\Omega V')/a=V.
\]

Substituting into (1) then verifies the original oscillator law. This is
the unique compatible \(P\). In particular, differentiating the original
law has not introduced an additional ambiguity when \(a>0\): the
constitutive equation determines the otherwise free integration constant.
The gyroscopic term in (5) is \(\Omega\times V'\), not
\(\Omega\times V\).

In the observer's Euclidean norm,

\[
G_\Omega^TG_\Omega
=(\gamma^2+|\Omega|^2)I-\Omega\Omega^T,
\qquad
\|G_\Omega\|_2=\sqrt{\gamma^2+|\Omega|^2}.
\]

For exact coefficients, (4) therefore has the error estimate

\[
\boxed{
\|\delta P\|\le
\frac{b\|\delta E\|+\|\delta V'\|
+\sqrt{\gamma^2+|\Omega|^2}\,\|\delta V\|}{a}.
}
\tag{6}
\]

This is a bound on errors in the declared observables, not a guarantee that
numerical differentiation of noisy data is well conditioned. Integral
test functions provide a separate route to coefficient identification.

### What changes at zero restoring force?

The limit \(a=0\) is singular. The original law becomes

\[
V'+G_\Omega V=bE,
\]

and no longer contains \(P\). Adding any constant to \(P\) preserves all
local electric-field and polarization-current histories. Furthermore, the
differentiated equation only says that
\(V'+G_\Omega V-bE\) is constant; it need not vanish. To recover the
original law one must impose that residual at one time, and even then the
constant polarization offset remains free. Equation (6) correctly warns
of deteriorating conditioning as \(a\to0\).

## 3. Can passivity justify waiting until memory is exactly gone?

Dot (1) with \(V/b\). The gyroscopic term vanishes because
\(V\cdot(\Omega\times V)=0\). The stored material energy is

\[
\mathscr E=\frac{|V|^2+a|P|^2}{2b},
\qquad
\mathscr E'=E\cdot V-\frac{\gamma}{b}|V|^2.
\tag{7}
\]

The cross product is the spatial dual of an exterior product. Its
orthogonality makes the physical separation visible: the gyroscopic term
turns the material velocity; the scalar damping term removes energy.

Even under the idealized condition of perfectly clamped \(E=0\), no
finite waiting time resets a nonzero state exactly. Write

\[
x=\binom{P}{V},\qquad
x'=\mathcal A x,\qquad
\mathcal A=
\begin{pmatrix}0&I\\-aI&-G_\Omega\end{pmatrix}.
\]

Its finite-time propagator is invertible:

\[
\boxed{\det e^{T\mathcal A}=e^{T\operatorname{tr}\mathcal A}
=e^{-3\gamma T}>0.}
\tag{8}
\]

Consequently \(x(T)=0\) implies \(x(0)=0\). The statement concerns
waiting under zero electric drive; deliberately controlled driving can
change the preparation problem. Clamping \(E=0\) is also different from
turning off free current. A relaxing polarization can itself generate an
electric field if that field is not controlled.

For each fixed \(a>0,\gamma>0,\Omega\), the unforced oscillator does
relax asymptotically. But positivity alone gives no uniform settling time
over the whole parameter class:

- As \(\gamma\to0\), an underdamped mode's envelope decays arbitrarily
  slowly.
- As \(a\to0\), the slow scalar pole is asymptotically \(-a/\gamma\).
- As \(\gamma\to\infty\) with \(a\) fixed, overdamping again produces
  a slow pole asymptotic to \(-a/\gamma\).
- In a circular polarization sector, the characteristic polynomial is
  \(\lambda^2+(\gamma\pm i|\Omega|)\lambda+a\). At large
  \(|\Omega|\), its slow root is approximately
  \(-a/(\gamma\pm i|\Omega|)\), whose real decay rate approaches
  \(a\gamma/(\gamma^2+|\Omega|^2)\).

An absolute residual-energy tolerance additionally requires a bound on
the initial energy. Homogeneity allows any initial state to be multiplied
by an arbitrary amplitude.

### A certified approximate reset for a bounded material class

Suppose the preparation class has known bounds

\[
a\ge a_{\min}>0,\qquad
0<\gamma_{\min}\le\gamma\le\gamma_{\max},\qquad
|\Omega|\le\Omega_{\max}.
\tag{9}
\]

No upper bound on \(a\) or bound on \(b>0\) is needed for the following
relative-energy statement. Choose

\[
\eta=\frac{\gamma_{\min}a_{\min}}
{2a_{\min}+\Omega_{\max}^2},
\qquad
C=1+\max\left\{
\frac{2\eta\gamma_{\max}}{a_{\min}},
\frac{\eta}{\gamma_{\min}}\right\}.
\tag{10}
\]

For zero electric drive, define the modified energy

\[
\mathscr L=\mathscr E+
\frac{\eta}{b}P\cdot V+
\frac{\eta\gamma}{2b}|P|^2.
\]

Completing a square and applying Young's inequality give

\[
\tfrac12\mathscr E\le\mathscr L\le C\mathscr E.
\tag{11}
\]

Direct differentiation yields

\[
\mathscr L'=-\frac1b\left[
(\gamma-\eta)|V|^2+\eta a|P|^2+
\eta P\cdot(\Omega\times V)\right].
\]

Since

\[
|P\cdot(\Omega\times V)|
\le\frac a2|P|^2+\frac{|\Omega|^2}{2a}|V|^2,
\]

the choice (10) gives

\[
\mathscr L'\le
-\frac{\gamma_{\min}}{2b}|V|^2
-\frac{\eta a}{2b}|P|^2
\le-\eta\mathscr E\le-\frac\eta C\mathscr L.
\]

Therefore

\[
\boxed{\mathscr E(t)\le
2C e^{-(\eta/C)t}\mathscr E(0).}
\tag{12}
\]

This is a conservative certificate, not an optimal decay rate. If
\(\mathscr E(0)\le E_{\max}\), a sufficient wait for
\(\mathscr E(T)\le E_{\rm tol}\) is

\[
T\ge\max\left\{0,\frac C\eta
\log\frac{2CE_{\max}}{E_{\rm tol}}\right\}.
\tag{13}
\]

The need for a lower stiffness bound and upper gyroscopic/damping bounds
has a physical origin in the slow modes just described.

## 4. Is the instantaneous background independently measurable?

Equations (2) and the minimal current-controlled reconstruction assume
known \(\varepsilon_\infty\). An unknown background is a distinct
identification problem. There is, however, an exact additional result if
one measures the **complete complex dielectric tensor** at one nonzero
frequency, using the convention \(e^{-i\omega t}\).

Let

\[
Y(\omega)=\varepsilon_\infty I+\chi(\omega),\qquad
\chi(\omega)=b\left[zI-i\omega[\Omega]_\times\right]^{-1},
\quad z=a-\omega^2-i\gamma\omega.
\tag{14}
\]

Assume \(\Omega\ne0\), and let \(n=\Omega/|\Omega|\). The measured
tensor decomposes as

\[
Y=sI+t\,nn^T+h[n]_\times,
\tag{15}
\]

where \(s,t,h\) are ordinary complex scalars. Its skew part determines
the real axis \(n\) up to sign. The axial and transverse symmetric
eigenvalues give \(s+t\) and \(s\). With
\(q=z^2-\omega^2|\Omega|^2\), the coefficients are

\[
s=\varepsilon_\infty+\frac{bz}{q},\qquad
t=-\frac{b\omega^2|\Omega|^2}{zq},\qquad
h=\frac{ib\omega|\Omega|}{q}.
\tag{16}
\]

Strict damping keeps \(z\) and \(q\) nonzero for real
\(\omega\ne0\). Under the stated assumptions, \(t\ne0\), and

\[
\boxed{\varepsilon_\infty=s-\frac{h^2}{t}.}
\tag{17}
\]

The square is \(h^2\), not \(|h|^2\). A direct geometric derivation is
to require the symmetric part of \((Y-\varepsilon_\infty I)^{-1}\) to
be isotropic. Its transverse and axial symmetric eigenvalues are

\[
\frac{s-\varepsilon_\infty}
{(s-\varepsilon_\infty)^2+h^2},
\qquad
\frac1{s+t-\varepsilon_\infty}.
\]

Equating them gives \((s-\varepsilon_\infty)t=h^2\).
Equivalently, for \(Y_{\rm sk}=(Y-Y^T)/2\),
\(h^2=-\tfrac12\operatorname{tr}(Y_{\rm sk}^2)\). No choice of the
axis sign changes (17). The inferred number must be real and positive in
this model, which supplies a consistency test.

This result needs more data than a single vector illumination. It does
not remove the remaining one-frequency scaling ambiguity. For known
\(\varepsilon_\infty\), all of \(\chi(\omega)\) is unchanged by

\[
(b,\gamma,\Omega,a)\mapsto
(\lambda b,\lambda\gamma,\lambda\Omega,
\omega^2+\lambda(a-\omega^2)),
\tag{18}
\]

for positive \(\lambda\) sufficiently near one to retain \(a>0\).

The isotropic limit \(\Omega=0\) has \(t=h=0\), so (17) becomes
undefined. Its loss of conditioning is also real: \(h=O(|\Omega|)\)
and \(t=O(|\Omega|^2)\). Linear error propagation gives terms

\[
\delta\varepsilon_\infty
\simeq\delta s-\frac{2h}{t}\delta h
+\frac{h^2}{t^2}\delta t,
\]

whose coefficients can grow as \(|\Omega|^{-1}\) and
\(|\Omega|^{-2}\). Exact identifiability does not imply a useful
measurement near zero gyroscopic coupling.

### Why does calibration enter the uniqueness claim?

For spatially uniform fields with \(B=H=0\), source control gives
\(J_{\rm free}=-D'\). If both the absolute current gain and
\(\varepsilon_\infty\) are unknown, there is a genuine scale gauge:

\[
(\varepsilon_\infty,b,P,J_{\rm free})\mapsto
(\lambda\varepsilon_\infty,\lambda b,
\lambda P,\lambda J_{\rm free})
\tag{19}
\]

preserves the same electric field for \(\lambda>0\). The coefficients
\(a,\gamma,\Omega\) are unchanged. An uncalibrated source readout can
therefore preserve all reported field data while changing the absolute
material response. This is why an experiment must specify what is
controlled and calibrated before counting recoverable parameters.

## 5. Can a finite history identify arbitrary passive memory?

A finite-dimensional constitutive hypothesis is substantive. Passivity
and causality alone do not make an arbitrary memory law recoverable from
one finite record, even from zero initial memory.

Here is an exact counterfamily outside the Lorentz class. Fix a record
length \(T\), choose \(\tau>T\), \(|r|<1\), and a conductance scale
\(\sigma>0\). Give all functions zero prehistory and define

\[
w(t)=E(t)+r w(t-\tau),\qquad
V(t)=\sigma[w(t)+r w(t-\tau)].
\tag{20}
\]

Here \(V=P'\) is the polarization-current or conduction response. The
delay recursion is causal and has summable coefficients. It has the
nonnegative stored energy

\[
\mathscr S(t)=\sigma r^2\int_{t-\tau}^{t}|w(u)|^2\,du,
\qquad
E\cdot V=\mathscr S'+\sigma(1-r^2)|w|^2.
\]

Its integrated work from zero prehistory obeys

\[
\int_0^t E\cdot V\,ds
=\sigma\left[\int_0^t|w(s)|^2ds
-r^2\int_0^{t-\tau}|w(s)|^2ds\right]\ge0,
\tag{21}
\]

where an integral with a negative upper limit denotes zero because of
the zero prehistory. Thus every member is passive, with the displayed
storage also covering nonzero delay histories.
Yet every member gives \(V=\sigma E\) throughout \([0,T]\), for any
input supported after time zero. The operators differ only later:

\[
\frac{V(s)}{E(s)}=
\sigma\frac{1+r e^{-s\tau}}{1-r e^{-s\tau}},
\qquad
V(t)=\sigma E(t)+2\sigma\sum_{k\ge1}r^k E(t-k\tau).
\tag{22}
\]

The transfer notation in (22) uses the Laplace variable \(s\). Different
\(r\) values are indistinguishable on the entire finite record and for
every allowed input on that record. This is stronger than failure of one
poorly chosen probe. It does not contradict identification of the stated
six-parameter Lorentz family, which excludes delayed responses of this
form.

## 6. Which part of the finite-record method has prior art?

Multiplying an ODE by known test functions, integrating by parts, and
choosing the test functions and their needed derivatives to vanish at
both endpoints is an established identification method. Shinbrot's
original NACA report develops the common multiply-and-integrate
construction on pp. 7–9, removes unknown initial conditions on pp. 13–14,
and removes final-condition terms for finite records on pp. 15–16,
equations (21)–(24) [1]. Pearson and Lee later formulated Fourier-based
modulating functions for finite-record linear identification without
estimating unknown initial or boundary conditions [2].

The application here combines that established tool with the physically
measured Maxwell current (2), the geometry of gyroscopic coupling, and
explicit identifiability conditions for this constitutive class. It
should be taught and assessed at that level. No claim that integration by
parts, state elimination, or finite-record identification originates in
geometric algebra is supported by these sources.

### Primary references

1. Marvin Shinbrot, *On the Analysis of Linear and Nonlinear Dynamical
   Systems from Transient-Response Data*, NACA Technical Note 3288,
   December 1954. [NASA bibliographic record](https://ntrs.nasa.gov/citations/19930084000)
   and [original report scan](https://digital.library.unt.edu/ark:/67531/metadc57235/m2/1/high_res_d/19930084000.pdf).
2. A. E. Pearson and F. C. Lee, *Parameter Identification of Linear
   Differential Systems via Fourier Based Modulating Functions*,
   *Control–Theory and Advanced Technology* **1**(4), 239–266 (1985).
   [NTIS record and authors' abstract, ADA170169](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/ADA170169.xhtml).

