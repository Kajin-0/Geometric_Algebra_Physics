# Two controlled tones identify a passive gyroscopic memory law

**Checkpoint 10; 2026-12-13.** This note gives exact inverse results for a
specified finite-state electric polarization model. It does not claim
publication priority. The one-frequency geometry, scale ambiguity and
finite reconstruction certificates are checked by
[check_memory_frequency_reconstruction.py](check_memory_frequency_reconstruction.py).

## 1. What additional data resolve the passive-memory counterexample?

The previous checkpoint exhibited two passive gyroscopic response laws that
all full-phasor-node first-derivative measurements fail to distinguish.
Instead of assuming an arbitrary complex constitutive matrix at every
frequency, now specify one causal material model shared by the frequencies:

$$
\ddot P+\gamma\dot P+aP+\Omega\times\dot P=bE,\qquad
D=\varepsilon_\infty E+P,\qquad H=\mu^{-1}B.
\tag{1}
$$

Here \(P\) is physical polarization, \(a,b,\gamma>0\), and
\(\Omega\in\mathbb R^3\). The background permittivity
\(\varepsilon_\infty>0\) is known. This leaves six real material parameters:
\(a,\gamma,b,\Omega_1,\Omega_2,\Omega_3\).
If the internal oscillator coordinate was \(p\) with coupling \(g\), then
\(P=gp\), \(a=\omega_0^2\), and \(b=g^2\). The sign of that internal
coordinate coupling is a realization convention, not an additional
parameter recovered here.

The energy calculation in the preceding physical-scope note becomes

$$
E\cdot\dot D+H\cdot\dot B
=\frac{d}{dt}\left[
\frac{\varepsilon_\infty}{2}|E|^2+\frac1{2\mu}|B|^2+
\frac{|\dot P|^2+a|P|^2}{2b}\right]
+\frac{\gamma}{b}|\dot P|^2.
\tag{2}
$$

The gyroscopic force contributes no work. The retarded model is passive
from rest. Strict damping will also make the controlled steady state below
independent of the initial polarization state.

The central result is:

> Two prescribed, linearly polarized current tones at distinct positive
> frequencies, with nonparallel polarization directions, identify all six
> parameters for every material in (1).

The readout is the complex electric field at those frequencies. The theorem
uses an exact spatially uniform bulk-current model, rather than a
boundary-only illumination assumption.

## 2. An exact current-controlled Maxwell experiment

Take a homogeneous material in a periodic box and consider spatially uniform
fields with \(B=H=0\). This is a finite-volume Maxwell model; no unknown
boundary electric field is prescribed. The free charge is zero and Ampère's
equation is

$$\dot D=-J_{\rm free}.$$

Choose two known nonzero real vectors \(d_1,d_2\), with
\(d_1\times d_2\neq0\), and two known frequencies
\(\omega_1,\omega_2>0\), \(\omega_1\neq\omega_2\). Prescribe

$$
J_{\rm free}(t)=
\omega_1d_1\sin\omega_1t+
\omega_2d_2\sin\omega_2t.
\tag{3}
$$

For the convention \(\operatorname{Re}[\widehat f e^{-i\omega t}]\),
the imposed phasors are

$$
\widehat J_s=i\omega_s d_s,\qquad
\widehat D_s=\frac{\widehat J_s}{i\omega_s}=d_s.
\tag{4}
$$

The integration constant in \(D\) is a zero-frequency component and does
not affect the two measured nonzero-frequency coefficients. Measure
\(\widehat E_s\) and calculate

$$\boxed{\widehat P_s=d_s-\varepsilon_\infty\widehat E_s.} \tag{5}$$

The prescribed current does not depend on the unknown oscillator parameters.
Substituting \(E=(D-P)/\varepsilon_\infty\) into (1) gives the exact controlled
state equation

$$
\ddot P+\gamma\dot P+
\left(a+\frac b{\varepsilon_\infty}\right)P+
\Omega\times\dot P
=\frac b{\varepsilon_\infty}D.
\tag{6}
$$

Its zero-input energy has positive stiffness and derivative
\(-\gamma|\dot P|^2\). Its only invariant zero-dissipation state is
\(P=\dot P=0\); the finite-dimensional state is asymptotically stable.
Consequently the steady forced phasors do not require a reset of the
initial internal state. Exact finite-window data still require transient
removal or an error allowance; “steady state” is not an assertion that
transients disappear after a finite waiting time.

This ideal experiment prescribes distributed bulk current and measures
internal vector fields. It is not a theorem that a finite set of external
electrodes or incident waves realizes these fields in every sample.

## 3. What can one frequency determine?

At a positive frequency the susceptibility and its inverse are

$$
\chi(\omega)=b\big[(a-\omega^2-i\gamma\omega)I
-i\omega[\Omega]_\times\big]^{-1},
\tag{7}
$$

$$
\boxed{
Q(\omega):=\chi^{-1}
=(\alpha-i\beta)I-i[c]_\times,\quad
\alpha=\frac{a-\omega^2}{b},\
\beta=\frac{\gamma\omega}{b},\
c=\frac{\omega\Omega}{b}.
}
\tag{8}
$$

The inverse response exposes only five real combinations at one frequency.
Its isotropic scalar part carries resonance and damping information; its
imaginary antisymmetric part carries the gyroscopic rotation.

Even complete knowledge of the entire tensor at one frequency cannot
recover all six parameters. For any positive \(\lambda\) sufficiently
close to one, the parameter change

$$
\boxed{
a\mapsto\omega^2+\lambda(a-\omega^2),\quad
b\mapsto\lambda b,\quad
\gamma\mapsto\lambda\gamma,\quad
\Omega\mapsto\lambda\Omega
}
\tag{9}
$$

preserves \(Q(\omega)\), and therefore every experiment at that frequency.
All strict positivity conditions persist locally. Two distinct frequency
magnitudes are necessary when all six parameters are unknown.

If full tensors at two frequencies are available, the inverse is especially
simple. With \(\alpha_s=\operatorname{Re}\operatorname{tr}Q_s/3\),

$$
b=\frac{\omega_2^2-\omega_1^2}{\alpha_1-\alpha_2},\qquad
a=\omega_1^2+b\alpha_1,\qquad
\gamma=\frac{b\beta_1}{\omega_1},\qquad
\Omega=\frac{bc_1}{\omega_1}.
\tag{10}
$$

This also supplies model-consistency tests: the real part of \(Q\) is scalar,
its imaginary symmetric part is scalar, and \(\beta/\omega,c/\omega\)
are frequency independent. The controlled theorem below requires only one
vector response per frequency, rather than both complete tensors.

The freedom in (9) is present even with perfect calibration. There is a
separate amplitude ambiguity if only a susceptibility multiplied by an
unknown positive gain is available: \(k\chi\), \(k>0\), is the same model with
\(b\) replaced by \(kb\). No number of frequencies fixes that unknown
susceptibility gain. The current-controlled theorem assumes the relative
calibration of current and electric field needed in (5). A common change
of field units, multiplying \(D,E,P\) together, cancels from the inverse.

## 4. One vector response has a polarization-geometry criterion

At one frequency, suppose \(P\neq0\) and \(E=QP\) are measured. Write
\(P=p+iq\) with real quadratures \(p,q\). Can this single complex vector
pair identify the five real entries \((\alpha,\beta,c)\)?

The answer is

$$
\boxed{
P^TP\neq0,\qquad p\times q\neq0.
}
\tag{11}
$$

The polarization ellipse must be neither circular nor linear.
The dot product \(P^TP\) is complex bilinear, without conjugation.
It vanishes for circular polarization. The bivector \(p\wedge q\)
is the oriented ellipse area and vanishes for linear polarization.

First take the bilinear dot product:

$$
h:=\frac{P^TE}{P^TP}=\alpha-i\beta.
$$

The antisymmetric part contributes zero to this contraction. Set

$$R=i(E-hP)=c\times P.$$

Then

$$
\boxed{
c=\left[(|p|^2+|q|^2)I-pp^T-qq^T\right]^{-1}
\left[p\times\operatorname{Re}R+q\times\operatorname{Im}R\right].
}
\tag{12}
$$

The matrix in brackets is positive definite exactly when \(p,q\) are
independent. Thus (11) gives a constructive inverse.

To prove necessity as well, a zero difference between two candidate responses
obeys
\([\,\delta\alpha I-i[\delta c]_\times-i\delta\beta I\,]P=0\).
The first two terms form a Hermitian matrix, so a Hermitian inner product
with \(P\) forces \(\delta\beta=0\). Nonzero kernels then correspond either
to the real axis of the cross-product operator or to its circular
eigenpolarizations. The measurement has rank five in (11), and rank four
for each nonzero linear or circular polarization.

### A sharp optimum between the two exceptional geometries

A common phase and a spatial rotation put the ellipse into the form

$$P=Ae_1+iBe_2,\qquad A\geq B\geq0.$$

The parameter norm naturally induced by the inverse-susceptibility matrix is

$$
\|\delta Q\|_F^2
=3(\delta\alpha)^2+3(\delta\beta)^2+2|\delta c|^2.
\tag{13}
$$

With the Euclidean norm on the complex output \(E\), the squared singular
values are

$$
\frac{A^2+B^2}{3},\quad\frac{A^2}{2},\quad\frac{B^2}{2},\quad
\lambda_\pm,
$$

$$
\lambda_\pm=
\frac{5N\pm\sqrt{N^2+96A^2B^2}}{12},
\qquad N=A^2+B^2.
\tag{14}
$$

For \(x=B^2/N\in[0,1/2]\), the largest eigenvalue is \(\lambda_+\)
and the smallest is \(\min(B^2/2,\lambda_-)\). Their crossing occurs at
\(x=2/11\). Before the crossing the condition number decreases; after it,
it increases. The same point maximizes the smallest singular value at fixed
\(|P|\). Thus

$$
\boxed{
\frac AB=\frac3{\sqrt2},\qquad
\kappa_{\rm opt}=\frac7{\sqrt6},\qquad
\sigma_{\min,\rm opt}=\frac{|P|}{\sqrt{11}}.
}
\tag{15}
$$

The most informative ellipse is neither almost linear nor almost circular.
The sharp inverse-error amplification coefficient is
\(\sqrt{11}/|P|\), when \(P\) is known exactly.
If instead the five raw coordinates are given the unweighted Euclidean
norm, the optimum is \(A/B=2\) and \(\kappa=3\). Those are different
parameter metrics; (15) is the matrix-Frobenius result.

This is a criterion and optimum for the **realized polarization**. Specifying
an incident or current polarization with the same ellipse does not guarantee
that an unknown material produces that internal ellipse.

If the first frequency does produce an informative ellipse, (12) identifies
\(\alpha_1,\beta_1,c_1\). At any different positive frequency, one additional
nonzero pair \((P_2,E_2)\) then fixes the missing scale. Define

$$
R_2=E_2-\alpha_1P_2+
i\frac{\omega_2}{\omega_1}(\beta_1I+[c_1]_\times)P_2,
\qquad
r_2=\frac{P_2^\dagger R_2}{\|P_2\|^2}.
$$

Exact model data give \(r_2=(\omega_1^2-\omega_2^2)/b\), a nonzero real
number. Therefore \(b=(\omega_1^2-\omega_2^2)/r_2\), after which (10)
recovers the remaining parameters. The next theorem also covers the
exceptional case in which neither record individually has rank five.

## 5. Two fixed real current directions guarantee full identification

Let \(P_s,E_s\) be the two measured responses from (3)–(5). Their equations
are linear in the six unknown parameters:

$$
\boxed{
\begin{pmatrix}
P_s&-i\omega_sP_s&i\omega_s[P_s]_\times&-E_s
\end{pmatrix}
\begin{pmatrix}a\\\gamma\\\Omega\\b\end{pmatrix}
=\omega_s^2P_s.
}
\tag{16}
$$

Stack real and imaginary parts for \(s=1,2\). This gives a real
\(12\times6\) matrix \(L\).

**Theorem.** Under (1), \(\varepsilon_\infty>0\),
\(\omega_1\neq\omega_2>0\), and nonparallel real \(d_1,d_2\),
\[
\boxed{\operatorname{rank}_{\mathbb R}L=6.}
\tag{17}
\]
Therefore least squares on (16) gives the unique exact material parameters.
No adaptive choice using those unknown parameters is needed.

### Proof: positive damping rules out one blind polarization

For each tone,

$$
d_s=(I+\varepsilon_\infty Q_s)P_s.
\tag{18}
$$

Since \(-i[c_s]_\times\) is Hermitian,

$$
\operatorname{Im}(P_s^\dagger d_s)
=-\varepsilon_\infty\beta_s\,\|P_s\|^2<0.
\tag{19}
$$

The response \(P_s\) is nonzero because \(d_s\neq0\) and the matrix in
(18) is invertible: its imaginary Hermitian part is the strictly negative
scalar \(-\varepsilon_\infty\beta_s I\).

If \(P_s^TP_s=0\), bilinear multiplication of (18) by \(P_s^T\) gives
\(P_s^Td_s=0\). Since \(d_s\) is real, this also gives
\(P_s^\dagger d_s=0\), contradicting (19).
Thus a real current direction in this strictly damped model never produces
an exactly circular polarization.

### Proof: the remaining linear ambiguity cannot survive two directions

Suppose a real parameter difference lies in the kernel of (16). Put

$$
\lambda=\frac{\delta b}{b},\quad
A_0=\delta a-\lambda a,\quad
G_0=\delta\gamma-\lambda\gamma,\quad
W=\delta\Omega-\lambda\Omega.
$$

Using the true equations, the kernel conditions reduce to

$$
\left[(A_0+\lambda\omega_s^2)I
-i\omega_s[W]_\times-i\omega_sG_0I\right]P_s=0.
\tag{20}
$$

A Hermitian inner product forces \(G_0=0\).
If \(W=0\), the distinct squared frequencies imply
\(A_0=\lambda=0\), and the entire parameter difference vanishes.

If \(W\neq0\), the eigenvectors of \(-i[W]_\times\) are either linear
along \(W\) or circular perpendicular to \(W\). Circular responses have
just been excluded. Hence
\(P_s=\zeta_sW\) and \(A_0+\lambda\omega_s^2=0\) for both tones.
Again \(A_0=\lambda=0\).

For the actual material, equation (18) then reads

$$
\frac{d_s}{\zeta_s}
=d_s^{\,0}W
-i\frac{\varepsilon_\infty\omega_s}{b}
(\gamma W+\Omega\times W),\qquad
d_s^{\,0}=1+\frac{\varepsilon_\infty(a-\omega_s^2)}b.
\tag{21}
$$

Because the vector \(d_s\) is real, the real and imaginary parts on the
right must be collinear. At least one \(d_s^{\,0}\) is nonzero: it cannot
vanish at two distinct squared frequencies. That tone forces
\(\Omega\times W=0\). Equation (21) then makes **both** prescribed current
directions parallel to \(W\), contradicting \(d_1\times d_2\neq0\).
Thus \(W\neq0\) is impossible, proving (17).

The result is global parameter identifiability within the stated class.
The proof establishes full column rank, not merely a generic rank or
uniqueness close to a fitted parameter value.

## 6. Minimality, practical geometry, and conditioning

One frequency cannot identify all six parameters by (9), regardless of
how many polarizations are used there. Two frequency/polarization records
are therefore minimal, and (17) supplies a fixed design attaining them.
They can be acquired in one simultaneous two-tone run. A “record” here
contains a calibrated complex three-component field, not one real scalar.

Nonparallel directions matter. If every current tone is along one axis and
\(\Omega\) is along the same axis, the response is independent of the
magnitude and sign of that component of \(\Omega\) at every frequency.
A frequency sweep alone cannot repair that geometry.

Two independent real current directions at one frequency do identify all
five combinations in (8): their polarization vectors are complex-linearly
independent, while every nonzero five-parameter matrix difference has a
complex kernel of dimension at most one. The one-frequency scale freedom
still remains.

Nor does a single prescribed elliptical current uniformly guarantee the
five-parameter one-record inverse. For example, in normalized units take
\(\omega=\varepsilon_\infty=a=b=1\),
\(\gamma=3/5\), and \(\Omega=-(4/5)e_3\). The prescribed elliptical
\(d=2e_1+ie_2\) gives the **linear** internal polarization
\[
P=\frac{1+i}{2}(2e_1+e_2).
\]
At that record the five-parameter map has rank four. The class-wide
two-real-direction theorem avoids dependence on a desired unknown internal
ellipse.

### Noise and calibration

The theorem guarantees rank, not a parameter-independent numerical condition
number over an unbounded material class. Close frequencies, nearly parallel
directions, weak coupling and small damping can make the data poorly
conditioned.

Choose fixed reference units for time, permittivity and field amplitude
before assigning a Euclidean norm to the six parameters in (16); the
parameters have different physical dimensions. In those scaled coordinates,
let the true design have smallest singular value \(s>0\), and let
\(\|\delta L\|\leq\epsilon_L<s\), \(\|\delta y\|\leq\epsilon_y\).
Then

$$
\|\widehat\theta-\theta\|
\leq\frac{\epsilon_y+\epsilon_L\|\theta\|}{s-\epsilon_L}.
\tag{22}
$$

Here \(P=d-\varepsilon_\infty E\) is inferred from the same electric
measurement, so response and design errors are correlated. They must not
be treated as two independent measurements. When current and
\(\varepsilon_\infty\) are exact,
\(\delta P_s=-\varepsilon_\infty\delta E_s\). Sufficient error allowances
can therefore be chosen as

$$
\epsilon_L^2=
\sum_s\left[1+\varepsilon_\infty^2(1+3\omega_s^2)\right]
\|\delta E_s\|^2,\qquad
\epsilon_y^2=
\varepsilon_\infty^2\sum_s\omega_s^4\|\delta E_s\|^2.
\tag{23}
$$

Alternatively use the measured matrix's smallest singular value directly
in the perturbation identity. Source-calibration and background-permittivity
errors require their corresponding additional terms.

On any specified compact parameter class with \(a,b,\gamma\) bounded away
from zero and all parameters bounded above, the fixed-control response is
continuous and (17) holds everywhere. Its smallest singular value therefore
has a positive uniform minimum. This existence statement does not supply a
numerical bound for an unspecified class; an actual design should report
the measured singular value and its uncertainty.

## 7. What has been learned about memory?

The zero-field obstruction in the previous chapter concerned a material
with unconstrained hidden state. The present protocol obtains nonnodal
steady response data and ties the frequencies to one specified passive
oscillator law. The real current directions and strict damping prevent a
degenerate response geometry, and the second frequency fixes the scale
that one frequency cannot see.

No internal reset is required to identify these parameters from the steady
forced coefficients. This does not reconstruct the discarded initial state:
asymptotic forgetting is precisely why that state does not contaminate the
steady coefficients. Finite-time state reconstruction is a different
problem, treated by the time-domain note.

The useful operations are to invert susceptibility, separate scalar from
antisymmetric response, inspect the two invariants of a polarization ellipse,
and combine different frequencies under one state equation. The result is
an explicit controlled inverse, with a scale counterexample and exceptional
measurement geometries included.
