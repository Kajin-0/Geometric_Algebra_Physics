# Read a memory law across a controlled field jump

**Checkpoint 10; 2026-12-13.** Exact results for a specified linear
polarization model with arbitrary unknown initial memory. Publication
priority is unverified. Algebraic and state-space checks are in
[check_memory_impulses.py](check_memory_impulses.py).

## 1. Can a measurement cancel memory without resetting it?

Use physical polarization and a constant-coefficient Lorentz law,

$$
P''+\Gamma P'+aP=bE,\qquad
\Gamma=\gamma I+[\Omega]_\times,\qquad D=\varepsilon E+P,
\tag{1}
$$

where \(a,b,\varepsilon>0\), \(\gamma\geq0\),
\([\Omega]_\times v=\Omega\times v\), and primes denote physical time
derivatives. The seven unknown coefficients are
\((\varepsilon,a,b,\gamma,\Omega_1,\Omega_2,\Omega_3)\).
For regular fields,

$$
E\cdot D'=\frac d{dt}\left[
\frac{\varepsilon|E|^2}{2}+\frac{|P'|^2+a|P|^2}{2b}\right]
+\frac\gamma b|P'|^2.
\tag{2}
$$

The gyroscopic term changes direction without doing work. In spatial GA,
\(\Omega\times v=-I(\Omega\wedge v)\), where \(I=e_1e_2e_3\).

Consider spatially uniform fields in a homogeneous periodic volume, with
\(B=H=0\), zero free charge, and prescribed distributed free current.
Maxwell gives \(D'=-J_{\rm free}\). Apply the calibrated ideal impulse

$$J_{\rm free}(t)=-q\delta(t-t_0),\qquad q\neq0,$$

with regular current zero on an interval on each side. Write
\([f]=f(t_0^+)-f(t_0^-)\). Integration gives \([D]=q\).
The electric field has a finite step; the second-order material equation
therefore leaves \(P,P'\) continuous. Hence

$$\boxed{e:=[E]=q/\varepsilon.}\tag{3}$$

The initial state may be arbitrary. A later impulse need not repeat the
same state. The ideal impulse, distributed bulk current, and internal
vector-field readout are explicit control assumptions; a finite bandwidth
pulse or an external-electrode realization requires further analysis.

## 2. Which derivatives forget the unknown prior state?

All jumps below are of **ordinary one-sided derivatives**. Distributional
derivatives of the discontinuous electric field contain extra delta terms
and are not these data. Set \(\beta=b/\varepsilon\).
On each open side \(\varepsilon E'=-P'\). Successive differences give

$$[P'']=be,\qquad [P''']=-b\Gamma e,\qquad
[P^{(4)}]=b[\Gamma^2-(a+\beta)I]e.$$

Thus

$$\boxed{\begin{aligned}
[E']&=0,\\
[E'']&=-\beta e,\\
[E''']&=\beta\Gamma e,\\
[E^{(4)}]&=\beta[(a+\beta)I-\Gamma^2]e.
\end{aligned}}\tag{4}$$

Continuity removes every unknown initial-state term. The cancellation is
exact in this model, without a small-memory assumption. The parallel
field/displacement jumps, continuous first derivative, and antiparallel
second-derivative jump also supply immediate model checks.

## 3. Can one impulse identify every coefficient?

Let \(q=Qn\), \(|n|=1,Q>0\), and \(e=An\), \(A>0\). First recover

$$\boxed{\varepsilon=Q/A,\qquad
\beta=-n\cdot[E'']/A,\qquad b=\varepsilon\beta.}\tag{5}$$

Define

$$z=\frac{[E''']}{\beta A}=\Gamma n,\qquad
w=\frac{[E^{(4)}]}{\beta A}=(a+\beta)n-\Gamma^2n.\tag{6}$$

The dot and exterior-product parts separate the physical effects:

$$\boxed{\gamma=n\cdot z,\qquad
h=n\times z=\Omega-(\Omega\cdot n)n.}\tag{7}$$

The longitudinal projection measures damping. The transverse oriented
area gives the perpendicular gyroscopic vector. Write
\(\Omega=h+\omega_\parallel n\). Since

$$\Gamma^2n=(\gamma^2-|h|^2)n
+2\gamma(\Omega\times n)+\omega_\parallel h,$$

we obtain

$$\boxed{a=n\cdot w+\gamma^2-|h|^2-\beta.}\tag{8}$$

If \(h\neq0\), the remaining component is

$$\boxed{\omega_\parallel=-\frac{h\cdot w}{|h|^2},\qquad
\Omega=h+\omega_\parallel n.}\tag{9}$$

**One impulse generically identifies all seven coefficients** through the
fourth derivative. The exact exceptional alignment is \(\Omega\parallel n\),
including \(\Omega=0\). Near it, (9) is poorly conditioned.

The exception is physical: choose \(\Omega=\omega_\parallel n\), with
initial fields and material state along \(n\). Every current drive along
\(n\) keeps the response in that direction. Arbitrary changes of
\(\omega_\parallel\) change no observed trajectory or derivative. Thus
one fixed direction cannot work uniformly over all materials and states.

For a concrete example in fixed reference units, take
\(\varepsilon=3,a=4,b=6,\gamma=1,\Omega=(2,3,4)\), \(q=3e_1\).
Then

$$[E]=e_1,\quad [E'']=(-2,0,0),\quad
[E''']=(2,8,-6),\quad [E^{(4)}]=(60,-28,-4).$$

Equations (5)–(9) give \(\beta=2,z=(1,4,-3),h=(0,3,4),
w=(30,-14,-2)\), and all original coefficients, irrespective of prior
\(P,P'\).

## 4. Which fixed directions remove that exceptional alignment?

Use two known nonparallel unit impulse directions \(n_1,n_2\), possibly
in the same run with different unknown states. Their normalized data obey
\(z_s=\gamma n_s+\Omega\times n_s\). Let
\(G=2I-n_1n_1^T-n_2n_2^T\). Then

$$\boxed{\gamma=\frac12\sum_sn_s\cdot z_s,\qquad
\Omega=G^{-1}\sum_sn_s\times z_s.}\tag{10}$$

The identity \(v^TGv=\sum_s|v\times n_s|^2\) proves invertibility.
Equation (8) from either impulse gives \(a\); (5) gives the remaining
scalars. **Two nonparallel fixed directions uniformly identify all seven
coefficients.** The one-direction counterexample proves minimality in
this control class.

For the normalized \(\Gamma\) subproblem use
\(\|\delta\Gamma\|_F^2=3\delta\gamma^2+2|\delta\Omega|^2\)
and the data norm \(\sum_s|\delta z_s|^2\). If
\(c=|n_1\cdot n_2|<1\), the squared singular values are

$$2/3,\quad (1-c)/2,\quad(1+c)/2,\quad1.$$

Consequently

$$\boxed{\kappa=\sqrt{\frac2{1-|n_1\cdot n_2|}}.}\tag{11}$$

Orthogonal directions minimize it: \(\kappa=\sqrt2\),
\(\sigma_{\min}=1/\sqrt2\). Three orthonormal directions give
\(\sum_s|\Gamma n_s|^2=\|\Gamma\|_F^2\), hence \(\kappa=1\).
This treats scalar normalization factors as exact and does not include
pulse calibration error or compare protocols at equal total pulse energy.

## 5. What if the instantaneous background is anisotropic?

Let \(\varepsilon\) instead be unknown symmetric positive definite,
keeping \(a,b,\gamma\) scalar. The electric energy is
\(E^T\varepsilon E/2\); the model has twelve unknown coefficients.
Choose three independent calibrated impulses. Put
\(Q=[q_1\ q_2\ q_3]\), \(F=[e_1\ e_2\ e_3]\), where here \(e_s\)
means a measured field jump, and let \(D_3,D_4\) contain the third/fourth
derivative jump columns. Matrix order matters:

$$[E'']=-b\varepsilon^{-1}e,\quad
[E''']=b\varepsilon^{-1}\Gamma e,\quad
[E^{(4)}]=b\varepsilon^{-1}(aI+b\varepsilon^{-1}-\Gamma^2)e.$$

Hence

$$\boxed{\begin{aligned}
\varepsilon&=QF^{-1},\\
b&=-e_s\cdot\varepsilon[E'']_s/|e_s|^2,\\
\Gamma&=b^{-1}\varepsilon D_3F^{-1},\\
a&=\tfrac13\operatorname{tr}
\left(b^{-1}\varepsilon D_4F^{-1}-b\varepsilon^{-1}+\Gamma^2\right).
\end{aligned}}\tag{12}$$

The symmetric part of \(\Gamma\) must be \(\gamma I\); its skew part
determines \(\Omega\). The matrix inside the final trace must equal
\(aI\). These are consistency checks beyond the reconstruction.

Three independent fixed directions suffice uniformly and are necessary
for that guarantee. For fewer, place the imposed directions in a plane,
choose \(\Omega=0\) and a permittivity preserving that plane, and start
from rest. All responses remain in the plane. Varying the positive
normal permittivity changes no data, even with full time traces.

## 6. Can early-time jumps certify a single oscillator?

Identification within a model does not establish its order. Consider a
finite passive nongyroscopic sum with common damping,

$$P_j''+\gamma P_j'+a_jP_j=b_jE,\qquad
D=\varepsilon E+\sum_jP_j,\quad a_j,b_j>0,\quad\gamma\geq0.\tag{13}$$

The background is scalar. Define

$$B=\sum_jb_j,\quad\beta=B/\varepsilon,\quad w_j=b_j/B,\quad
\bar a=\sum_jw_ja_j,\quad
\mathcal V=\sum_jw_j(a_j-\bar a)^2,\quad\lambda=\bar a+\beta.$$

For \([E]=An\), set \(H_m=n\cdot[E^{(m)}]/A\). The induced jumps
are parallel to \(n\), even if pre-existing states are not. Then

$$\begin{aligned}
H_1&=0,&H_2&=-\beta,\\
H_3&=\beta\gamma,&H_4&=\beta(\lambda-\gamma^2),\\
H_5&=\beta\gamma(\gamma^2-2\lambda),\\
H_6&=\beta[-\lambda^2+3\gamma^2\lambda-\gamma^4-\mathcal V].
\end{aligned}\tag{14}$$

Every such mixture agrees through the **fifth** derivative jump with one
oscillator of strength \(B\), stiffness \(\bar a\), and damping \(\gamma\).
The sixth derivative gives

$$\boxed{\mathcal V=-H_6/\beta-\lambda^2+3\gamma^2\lambda-\gamma^4
\geq0.}\tag{15}$$

It measures the coupling-weighted variance of the squared resonance
frequencies. Positivity makes it zero exactly when all active \(a_j\)
coincide, in which case the summed response has a single resonance.
Identical microscopic oscillators remain indistinguishable through their
summed polarization.

For a derivation that does not assume a reset, subtract the solution
analytically continued from before the impulse. Linearity leaves a
zero-state incremental response. With Laplace variable \(s\),

$$\frac{n\cdot E_{\rm inc}(s)}A=\frac1{s[1+\chi(s)/\varepsilon]},\qquad
\chi(s)=\sum_j\frac{b_j}{s^2+\gamma s+a_j}.\tag{16}$$

The coefficient of \(s^{-(m+1)}\) is the regular jump \(H_m\).
Expansion through \(s^{-7}\) gives (14). Repeated action of the material
state matrix on the field-step increment gives an independent check.

For \(\varepsilon=2,\gamma=1,a_1=1,a_2=9,b_1=b_2=1\),
\(\beta=1,\bar a=5,\mathcal V=16\). The mixture and effective single
oscillator both give \((H_2,H_3,H_4,H_5)=(-1,1,5,-11)\), while

$$H_6^{\rm single}=-19,\qquad H_6^{\rm mixture}=-35.$$

The conclusion requires positive strengths, common damping and zero
gyroscopic coupling. It is not a universal diagnostic for every passive
kernel. Sixth derivatives also require a bandwidth and noise analysis
outside these exact identities.

## 7. What does this teach, and what should follow?

A field value does not summarize material memory. A controlled field jump
can nevertheless eliminate prior memory from observable differences.
Scalar projections reveal damping and stiffness; the oriented transverse
response reveals rotation; additional directions remove geometrical blind
spots. The [finite-record method](memory-time-reconstruction.md) avoids
numerically differentiating measured fields, and the
[frequency method](memory-frequency-reconstruction.md) uses two prescribed
tones instead. Each requires its declared finite constitutive model.

The next question is precise: for a positive mixture, how many early-time
moments identify the number, locations and strengths of resonances, and
what does close spacing do to stability? Equation (16), viewed in
\(s^2+\gamma s\), exposes the classical positive-moment structure.
This checkpoint proves the variance certificate; the full finite-data
and noise frontier is a subsequent task.
