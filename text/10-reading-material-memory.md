# 10. How can we read a material's memory?

**Optional application study: material memory.** Start with §§10.1–10.2 for positive energy, hidden state, and what differentiation removes. The impulse, polynomial-current and frequency protocols are advanced applications. See the [concept map](../CONCEPT_MAP.md).

The previous chapter ended with a difficulty: setting the electromagnetic
field to zero does not set a material's internal state to zero. A polarized
medium can continue to supply current after the applied field disappears.
Even an entire sequence of field derivatives can miss what happened earlier.

We can now ask a more useful question. **Can we design a measurement that
reveals the material law even when we do not know its current internal state?**

For a specified Lorentz polarization model, the answer is constructive.
One operation eliminates the unobserved state from a differential equation.
Another cancels it across a controlled field jump. Dot products and oriented
areas then separate damping from gyroscopic rotation. The formulas also
tell us which measurements fail and how to choose better ones.

The finite-record theorem goes beyond a generic parameter fit: one
prescribed cubic current identifies the model for every admissible material
and every initial state. A matching counterexample shows why quadratic
polynomial currents cannot provide the same uniform guarantee.

## 10.1 What is the smallest useful model of material memory?

Imagine bound charges that can oscillate, lose energy, and have their
velocity turned by a bias. Their observable polarization \(P\) obeys

$$\boxed{P''+\gamma P'+aP+\Omega\times P'=bE,
\qquad D=\varepsilon_\infty E+P.}\tag{10.1}$$

Primes denote physical time derivatives. The constants satisfy
\(a,b,\varepsilon_\infty>0\), \(\gamma\geq0\), and
\(\Omega\in\mathbb R^3\). The unbiased, undamped resonance frequency is
\(\sqrt a\); \(b\) is oscillator strength in the chosen units;
\(\gamma\) is damping; \(\Omega\) describes gyroscopic turning.
The instantaneous background is \(\varepsilon_\infty\).

The state is \((P,P')\), not just the electric field. Two samples with the
same present \(E\) can respond differently because their states differ.
Dot the material equation with \(P'/b\). Since
\(P'\cdot(\Omega\times P')=0\),

$$E\cdot D'=\frac d{dt}\left[
\frac{\varepsilon_\infty|E|^2}{2}
+\frac{|P'|^2+a|P|^2}{2b}\right]
+\frac\gamma b|P'|^2.\tag{10.2}$$

The bracket is stored energy; the final term is nonnegative dissipation.
An initially excited sample can release stored energy without violating
passivity. Gyroscopic turning contributes no power by itself.

In the observer's Euclidean spatial algebra, write \(I_3=e_1e_2e_3\).
Then \(\Omega\times v=-I_3(\Omega\wedge v)\). The bivector records
the oriented plane of the turning operation. Scalar contraction and
oriented area will become separately measurable below. Vector formulas
provide convenient translations of the same geometry.

This chapter assumes constant coefficients and one oscillator. Later
sections investigate precisely what changes when that assumption is relaxed.

## 10.2 Can differentiation remove an unobserved state?

Maxwell supplies the polarization current,

$$V:=P'=\nabla\times H-J_{\rm free}-\varepsilon_\infty E'.\tag{10.3}$$

For this reconstruction take \(\varepsilon_\infty\) as known; the magnetic
measurements must also determine \(\nabla\times H\). The polarization
current can then be inferred from calibrated source and field data.
Differentiate the material equation once:

$$\boxed{V''+\gamma V'+aV+\Omega\times V'=bE'.}\tag{10.4}$$

The unobserved position \(P\) has disappeared. The equation is linear in
the six material parameters \((\gamma,a,b,\Omega)\). No initial reset
was assumed.

Does differentiation lose a physical constant? Once the coefficients are
known and \(a>0\), the original equation recovers it:

$$\boxed{P=\frac{bE-V'-\gamma V-\Omega\times V}{a}.}\tag{10.5}$$

Differentiating this expression and using (10.4) gives \(P'=V\), so the
reconstruction satisfies the original law. Stiffness ties a static
polarization to an electric force and fixes the missing offset. At
\(a=0\), that force is absent and a constant polarization becomes
unobservable through these current data.

The geometry also simplifies parameter fitting. Write a measured vector
equation as

$$y_s=\gamma u_s+a v_s-bw_s+\Omega\times u_s.$$

Dotting with \(u_s\) removes the gyroscopic term. For two data sets, the
mixed contraction \(u_2\cdot y_1+u_1\cdot y_2\) removes it too.
These three scalar equations determine the scalar coefficients when their
three-by-three matrix is invertible. The remaining vector equations then
reconstruct \(\Omega\), with \(u_1\wedge u_2\neq0\) providing the
necessary directional information. The
[complete proof](../research/memory-time-reconstruction.md) gives the exact
determinant criterion, inverse and noise bound.

## 10.3 Can a controlled kick remove memory from a measurement?

Take uniform fields in a homogeneous periodic volume, with \(B=H=0\)
and prescribed distributed free current. This exact ideal Maxwell model
gives \(D'=-J_{\rm free}\). It assumes internal vector-field readout and
bulk-current control; a finite-electrode realization needs additional work.

Apply a calibrated current impulse \(J_{\rm free}=-q\delta(t-t_0)\),
with regular current zero just before and after it. Write \([f]\) for a
change across the event. Displacement jumps by \(q\), while \(P,P'\)
remain continuous. Thus \([E]=q/\varepsilon_\infty\).

The polarization keeps its past. Its continuity allows that past to cancel
when the two sides are subtracted. Put \(\beta=b/\varepsilon_\infty\),
\(\Gamma=\gamma I+[\Omega]_\times\). Successive differences give

$$\boxed{\begin{aligned}
[E']&=0,\\
[E'']&=-\beta[E],\\
[E''']&=\beta\Gamma[E],\\
[E^{(4)}]&=\beta[(a+\beta)I-\Gamma^2][E].
\end{aligned}}\tag{10.6}$$

These are ordinary one-sided derivative jumps. They exclude the delta
distributions in distributional derivatives of the discontinuous field.

Let \([E]=An\), \(|n|=1\), and normalize

$$z=\frac{[E''']}{\beta A},\qquad
w=\frac{[E^{(4)}]}{\beta A}.$$

The physical meaning follows from a few operations:

$$\boxed{\begin{aligned}
\gamma&=n\cdot z,\\
h:=\Omega_\perp&=n\times z,\\
a&=n\cdot w+\gamma^2-|h|^2-\beta.
\end{aligned}}\tag{10.7}$$

If \(h\neq0\), the remaining gyroscopic component is

$$\boxed{\Omega=h-\frac{h\cdot w}{|h|^2}n.}\tag{10.8}$$

The impulse and field step give \(\varepsilon_\infty=|q|/A\); the
second derivative gives \(\beta\), hence \(b\). **One impulse identifies
seven coefficients generically**, including the background permittivity.

Why can it fail? A kick along the gyroscopic axis cannot feel rotation
around that axis. The missing component is absent from all purely axial
response data. Two nonparallel fixed kick directions remove the exception
for every material and every initial state, including memory left by an
earlier kick.

For the normalized rotation/damping problem, use
\(\|\delta\Gamma\|_F^2=3\delta\gamma^2+2|\delta\Omega|^2\).
The exact condition number is

$$\kappa=\sqrt{\frac2{1-|n_1\cdot n_2|}}.$$

Orthogonal kicks minimize it: \(\kappa=\sqrt2\). Three orthonormal
kicks give \(\kappa=1\), with the extra excitation and observation
included. These numbers concern normalized derivative data. Estimating
fourth derivatives from noisy, finite bandwidth measurements is another
problem.

The [impulse note](../research/memory-impulse-reconstruction.md) supplies
the proof and an extension: three independent impulses recover twelve
coefficients when the positive definite background is also anisotropic.

## 10.4 Can a smooth finite experiment do the same job?

Ideal impulses make cancellation transparent. For smooth data, use the same
uniform model and set \(R=-J_{\rm free}\). Then
\(\varepsilon_\infty E'+V=R\). With known scalar
\(\varepsilon_\infty\), (10.4) becomes

$$V''+\Gamma V'+\lambda V=\beta R,
\qquad\lambda=a+\beta>\beta>0.\tag{10.9}$$

Use known time and current units and prescribe

$$\boxed{R(t)=t^3e_1+t e_2.}\tag{10.10}$$

Dimensionally this is \(R_0[(t/T)^3e_1+(t/T)e_2]\). The input is
chosen before the unknown material is measured.

**Finite-record theorem.** An exact vector electric-field record on any
nonempty open interval identifies all six coefficients and the internal
state, for every admissible model and every initial state.

This concerns a whole time record. It does not say six scalar samples
always suffice or that an arbitrarily short noisy record is useful.

### Why is a cubic current enough?

There is a unique cubic polynomial particular response plus homogeneous
transients. Those transients have no zero characteristic exponent because
\(\lambda>0\). They cannot cancel a nonzero polynomial on an open interval.

In the stated reference units the coefficients are
\(\gamma T,\Omega T,\lambda T^2,\beta T^2\); use their normalized
symbols in the following calculation. Write
\(V_{\rm pol}=v_3t^3+v_2t^2+v_1t+v_0\), and let
\(s=\beta/\lambda,C=\Gamma/\lambda,d=1/\lambda\). Coefficient matching
gives

$$v_3=se_1,\qquad v_2=-3sCe_1,\qquad
v_1=se_2+6sC^2e_1-6sd\,e_1.$$

The leading coefficients reveal \(s\) and \(k=Ce_1\). The geometric
identity \(e_1\cdot C^2e_1=2k_1^2-|k|^2\) then gives

$$d=2k_1^2-|k|^2-\frac{e_1\cdot v_1}{6s}.$$

This fixes \(\lambda,\beta,\gamma\) and transverse components of
\(\Omega\). The second input direction exposes the remaining component,
including alignment with \(e_1\). The
[time note](../research/memory-time-reconstruction.md) proves both cases.
This separation proves uniqueness; it does not prescribe fitting a cubic
directly to a raw transient record.

### Why can no quadratic current give the same guarantee?

For any fixed quadratic \(R_2t^2+R_1t+R_0\), one can choose an admissible
gyroscopic vector so the polynomial response has \(V'\parallel R_2\).
Its component along \(R_2\) then has no action on \(V'\). Changing that
component leaves the full measured \(E,V\) record unchanged; only the
unknown constant initial polarization changes. Linear and constant drives
have corresponding ambiguities.

Thus **degree three is minimal among single fixed polynomial currents**
for this unrestricted material class and a guarantee covering every
initial state. This does not impose a minimum on segmented, nonpolynomial,
multiple-experiment or more narrowly constrained designs.

### How can reconstruction avoid differentiating noisy electric data?

Choose known smooth weights \(\phi\) with
\(\phi=\phi'=\phi''=0\) at their window endpoints. Multiply (10.9) by
\(\phi\), integrate, and move derivatives onto the weight. For example,

$$\int\phi V=\int\phi R+\varepsilon_\infty\int\phi'E,$$
$$\int\phi V'=-\int\phi'R-\varepsilon_\infty\int\phi''E.$$

Every coefficient is obtained from integrals of measured \(E\) and known
\(R\). Derivatives act on the chosen weight. This strategy has clear
prior art in Shinbrot's 1954 report and Pearson–Lee's modulating-function
formulation [1,2].

Two vector windows suffice when the exact geometric rank criterion holds.
For the cubic drive, at most four adaptively selected windows can attain
rank six. Arbitrary preselected windows need not work. In fixed reference
units, if the exact design has smallest singular value \(s_{\min}\), its
error is at most \(\epsilon_A<s_{\min}\), and the right-side error is
at most \(\eta_y\), ordinary least squares for
\(\theta=(\gamma,\lambda,\beta,\Omega)\) obeys the following bound.
Parameter and data norms are Euclidean; design error uses the spectral norm:

$$\|\widehat\theta-\theta\|
\leq\frac{\eta_y+\epsilon_A\|\theta\|}{s_{\min}-\epsilon_A}.
\tag{10.11}$$

For a fixed normalized weight shape, shortening a window increases its
derivative norms. Exact short-time identifiability does not imply noise
robustness.

## 10.5 What does a second frequency reveal?

Again assume known scalar \(\varepsilon_\infty\). With harmonic convention
\(e^{-i\omega t}\), the inverse susceptibility is

$$\boxed{\chi^{-1}(\omega)
=\frac{a-\omega^2-i\gamma\omega}{b}I
-i\frac\omega b[\Omega]_\times.}\tag{10.12}$$

Inversion exposes scalar and gyroscopic parts. At one frequency these
contain five real combinations of six unknown parameters. Indeed,

$$a\mapsto\omega^2+c(a-\omega^2),\qquad
(b,\gamma,\Omega)\mapsto(c b,c\gamma,c\Omega)$$

preserves the entire response tensor for positive \(c\) near one.
Perfect tensor data at one frequency cannot recover that scale.

For strictly positive damping, two fixed tones suffice. Choose distinct
positive frequencies and nonparallel real vectors \(d_1,d_2\), and impose

$$J_{\rm free}(t)=\omega_1d_1\sin\omega_1t
+\omega_2d_2\sin\omega_2t.$$

Maxwell fixes \(\widehat D_s=d_s\). Measure \(\widehat E_s\) and infer
\(\widehat P_s=d_s-\varepsilon_\infty\widehat E_s\).
The two complex vector equations form a real \(12\times6\) linear system
with **rank six for every admissible material**. Both tones can run
simultaneously. Distinct frequencies remove the scale ambiguity; distinct
directions prevent a hidden rotation axis.

Positive damping excludes exactly circular internal polarization under
each real imposed displacement direction, which is central to the proof.
Initial transients decay asymptotically; steady phasors do not imply an
exact finite-time reset. The
[frequency note](../research/memory-frequency-reconstruction.md) proves
the theorem and treats calibration and correlated measurement errors.

One frequency also has a useful geometric criterion. If \(P=p+iq\), one
vector response determines the five inverse-response combinations exactly
when

$$P^TP\neq0,\qquad p\wedge q\neq0.$$

The first excludes circular polarization; the second excludes linear
polarization. Under the inverse-tensor Frobenius norm, the most informative
realized ellipse \(P=Ae_1+iBe_2\) has

$$A/B=3/\sqrt2,\qquad\kappa=7/\sqrt6,\qquad
\sigma_{\min}=|P|/\sqrt{11}.$$

This optimum fixes measured \(|P|\) and treats \(P\) as exact.
Prescribing the same input ellipse does not force an unknown material to
produce that internal ellipse.

## 10.6 Can a complicated material imitate a simple oscillator?

Yes, to a quantifiable order. Consider a positive sum of nongyroscopic
Lorentz oscillators with common damping,

$$P_j''+\gamma P_j'+a_jP_j=b_jE,\qquad b_j,a_j>0.$$

Let \(B=\sum b_j\), \(\beta=B/\varepsilon_\infty\),
\(w_j=b_j/B\), \(\bar a=\sum w_ja_j\), and \(\lambda=\bar a+\beta\).
For a calibrated field step \([E]=An\), define
\(H_m=n\cdot[E^{(m)}]/A\). Then

$$H_2=-\beta,\quad H_3=\beta\gamma,\quad
H_4=\beta(\lambda-\gamma^2),\quad
H_5=\beta\gamma(\gamma^2-2\lambda).$$

All these data agree with one effective oscillator. The first quantity
that distinguishes a spread of resonance stiffnesses is

$$\boxed{\sum_jw_j(a_j-\bar a)^2
=-\frac{H_6}{\beta}-\lambda^2+3\gamma^2\lambda-\gamma^4.}
\tag{10.13}$$

The sixth derivative jump measures a variance. It is nonnegative and
vanishes exactly when all active resonance stiffnesses coincide.

Two equally weighted stiffnesses \(1,9\) have mean \(5\) and variance
\(16\). With \(\beta=\gamma=1\), they and the effective single oscillator
give \((H_2,H_3,H_4,H_5)=(-1,1,5,-11)\), but sixth jumps
\(-35\) and \(-19\), respectively.

This requires positive strengths, common damping and no gyroscopic coupling.
It does not validate the model under arbitrary frequency-dependent damping.
It suggests a deeper route: successive early-time derivatives encode positive
moments of the resonance distribution. General moment theory and realization
from response coefficients have established precedents [3,4].

## 10.7 Can finite data identify completely unrestricted memory?

The finite constitutive assumption matters. Choose a delay \(\tau>T\),
zero prehistory, \(|r|<1\), and \(\sigma>0\). Define

$$w(t)=E(t)+rw(t-\tau),\qquad
V(t)=\sigma[w(t)+rw(t-\tau)].$$

Every \(r\) gives \(V=\sigma E\) on the entire record \([0,T]\),
for every input on that interval. Responses differ later. Yet

$$\mathcal S(t)=\sigma r^2\int_{t-\tau}^t|w(u)|^2du\geq0,\qquad
E\cdot V=\mathcal S'+\sigma(1-r^2)|w|^2,$$

so every response is causal and passive. More inputs before \(T\) cannot
reveal a difference that arrives only after \(\tau\).

Even within the Lorentz model, waiting cannot reset a nonzero state exactly
in finite time. At clamped \(E=0\), the state propagator has
\(\det e^{T\mathcal A}=e^{-3\gamma T}>0\), so it is invertible.
A certified approximate reset needs quantitative material and initial-energy
bounds. The [scope note](../research/memory-identifiability-scope.md)
supplies an explicit exponential energy estimate.

The successful protocols use observable differences, integral identities
or steady coefficients to deal with an unknown state. Their declared
material class makes finite identification possible.

## 10.8 Exercises and further reading

1. Derive (10.2). Why does reversing \(\Omega\) leave the energy identity
   unchanged while changing the motion?
2. Derive (10.6) from continuity of \(P,P'\). Why must regular and
   distributional derivatives be distinguished?
3. For \(\varepsilon_\infty=3,a=4,b=6,\gamma=1,\Omega=(2,3,4)\),
   apply \(q=3e_1\). Verify \([E''']=(2,8,-6)\) and
   \([E^{(4)}]=(60,-28,-4)\), then invert them.
4. Construct a gyroscopic family whose full response from rest is
   independent of its bias strength when all kicks share one axis.
5. Verify the one-frequency scale transformation in (10.12). What does
   a second frequency supply that another polarization cannot supply?
6. Derive (10.13) for two resonances. Which conclusion fails if negative
   oscillator strengths are permitted?
7. Verify the delay storage identity. Why does resetting the delay line
   before the experiment fail to resolve the finite-record ambiguity?

Complete proofs and exact checks: [time records](../research/memory-time-reconstruction.md),
[impulses](../research/memory-impulse-reconstruction.md),
[frequency records](../research/memory-frequency-reconstruction.md), and
[scope](../research/memory-identifiability-scope.md). The specialized
constructive results have unverified publication priority. Their operations
have vector and tensor equivalents; geometric organization is the teaching
objective.

1. M. Shinbrot, *On the Analysis of Linear and Nonlinear Dynamical Systems
   from Transient-Response Data*, NACA TN 3288 (1954), pp. 7–9, 13–16.
   [Original report](https://digital.library.unt.edu/ark:/67531/metadc57235/m2/1/high_res_d/19930084000.pdf).
2. A. E. Pearson and F. C. Lee, *Parameter Identification of Linear
   Differential Systems via Fourier Based Modulating Functions* (1985).
   [Authors' abstract and record](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/ADA170169.xhtml).
3. T.-J. Stieltjes, *Recherches sur les fractions continues*, Annales de
   la Faculté des sciences de Toulouse **8**(4), J1–J122 (1894), §§8, 24.
   [Original paper](https://www.numdam.org/item/AFST_1894_1_8_4_J1_0.pdf).
4. B. L. Ho and R. E. Kalman, *Effective construction of linear state-variable
   models from input/output functions* (1966).
   [Primary NASA record](https://ntrs.nasa.gov/citations/19670049337).

Previous: [What can a field's zero crossing reveal?](09-time-energy-and-memory.md).
