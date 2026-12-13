# Recover a finite memory law without resetting its state

**Checkpoint 10; 2026-12-13.** A constructive identification result for one
specified passive polarization model. The exact identities and a finite
weak-data reconstruction are checked by
[check_memory_time_reconstruction.py](check_memory_time_reconstruction.py).
The general tools are differential elimination and integral regression; no
publication-priority claim is made.

## 1. Which part of memory must be known?

Use physical electric and magnetic variables, with one consistently chosen
system of units. Let the observable polarization \(P\in\mathbb R^3\) satisfy

$$
P''+\gamma P'+aP+\Omega\times P'=bE,\qquad
D=\varepsilon_\infty E+P,\qquad H=\mu^{-1}B,
\tag{1}
$$

where \(a,b,\varepsilon_\infty,\mu>0,\ \gamma\geq0\), and
\(\Omega\in\mathbb R^3\) is a constant gyroscopic vector. A prime denotes
physical time differentiation. The six material parameters to be identified
are \((\gamma,a,b,\Omega)\); initially \(\varepsilon_\infty,\mu\) are known.
The initial polarization and its velocity may be arbitrary and unknown.

This is the previous oscillator after setting \(P=gp\), \(a=\omega_0^2\)
and \(b=g^2\). The sign of the internal coordinate coupling \(g\) is not an
observable additional parameter. Equation (1) fixes the zero of equilibrium
polarization; an independent permanent-polarization offset would be another
model.

Multiplying the equation by \(P'/b\) gives

$$
E\cdot D'+H\cdot B'
=\frac{d}{dt}\left[
\frac{\varepsilon_\infty}{2}|E|^2+
\frac{|B|^2}{2\mu}+
\frac{|P'|^2+a|P|^2}{2b}\right]
+\frac{\gamma}{b}|P'|^2.
\tag{2}
$$

The model is passive from rest; an arbitrary initial state has the displayed
finite stored energy. The cross-product term contributes no power.

Maxwell's equation supplies the polarization current

$$
V:=P'=\nabla\times H-J_{\rm free}-\varepsilon_\infty E'.
\tag{3}
$$

Thus field and calibrated-source measurements can reveal \(V\), even when
\(P\) itself is not directly measured. Recovering it through (3) requires the
stated magnetic/excitation information. A uniform current-driven model below
removes that spatial measurement requirement.

## 2. Eliminate the unknown polarization, then recover it afterwards

Differentiate (1) once:

$$\boxed{
V''+\gamma V'+aV+\Omega\times V'=bE'.
} \tag{4}$$

The gyroscopic term contains \(V'\), not \(V\). This distinction follows from
differentiating \(\Omega\times P'\) and is essential to the inverse problem.

The hidden position \(P\) has disappeared. No zero-state initialization was
used. Equation (4) is linear in the six material parameters.

After those parameters are known, the original state is recovered from

$$\boxed{
P(t)=\frac{bE(t)-V'(t)-\gamma V(t)-\Omega\times V(t)}a.
} \tag{5}$$

There is no missing integration constant when \(a>0\). Indeed, differentiating
the right side and using (4) gives exactly \(V\). Thus a parameter set
satisfying (4) yields a state satisfying the original equation (1), and the
state is uniquely determined by the measured record in this model.

The case \(a=0\) is different: a constant polarization becomes unobservable
through these current data. In that case the differentiated equation only
sets the original constitutive residual to a constant; the original
equation must still be imposed at one time. An unknown constant electric-field calibration
offset also changes the absolute inferred equilibrium polarization, although
the derivative-based material regression is insensitive to that offset.

## 3. Two vector data sets: an exact geometric rank test

For either point samples or the integral windows below, write

$$y_s=\gamma u_s+a v_s-bw_s+\Omega\times u_s.\tag{6}$$

For point samples,

$$u_s=V'(t_s),\quad v_s=V(t_s),\quad
w_s=E'(t_s),\quad y_s=-V''(t_s).$$

One vector equation supplies only three scalar outputs, so at least two
are needed for six unknown parameters. Two are sufficient exactly when the
following six-by-six design is nonsingular:

$$
\mathcal A=
\begin{pmatrix}
u_1&v_1&-w_1&-[u_1]_\times\\
u_2&v_2&-w_2&-[u_2]_\times
\end{pmatrix}.
\tag{7}
$$

The gyroscopic part can be eliminated geometrically. Dot the first equation
with \(u_1\), the second with \(u_2\), then add the cross-dot equations
\(u_2\cdot y_1+u_1\cdot y_2\). The unknown \(\Omega\) cancels in all three.
This gives

$$
M\begin{pmatrix}\gamma\\a\\b\end{pmatrix}
=
\begin{pmatrix}
u_1\cdot y_1\\
u_2\cdot y_2\\
u_2\cdot y_1+u_1\cdot y_2
\end{pmatrix},
\tag{8}
$$

where

$$
M=
\begin{pmatrix}
|u_1|^2&u_1\cdot v_1&-u_1\cdot w_1\\
|u_2|^2&u_2\cdot v_2&-u_2\cdot w_2\\
2u_1\cdot u_2&u_2\cdot v_1+u_1\cdot v_2&
 -u_2\cdot w_1-u_1\cdot w_2
\end{pmatrix}.
\tag{9}
$$

In the displayed row and column ordering,

$$\boxed{\det\mathcal A=-\det M.}\tag{10}$$

Thus \(\det M\ne0\) is a complete two-data-set identifiability test. It
implies that \(u_1,u_2\) are nonparallel; otherwise a gyroscopic component
along their common direction is invisible.

For nonparallel \(u_1,u_2\), define residuals
\(r_s=y_s-\gamma u_s-a v_s+bw_s\) and

$$Q=(|u_1|^2+|u_2|^2)I-u_1u_1^T-u_2u_2^T.$$

Then

$$\boxed{\Omega=Q^{-1}\sum_{s=1}^2u_s\times r_s.}\tag{11}$$

The matrix \(Q\) is positive definite because
\(\xi^TQ\xi=\sum_s|\xi\times u_s|^2\). This is the same geometric issue as
learning a rotation from two nonparallel directions. The wedge
\(u_1\wedge u_2\) records whether those directions span a plane.

In the oriented spatial geometric algebra, with
\(I=e_1e_2e_3\), the same gyroscopic operation is
\(\Omega\times u=-I(\Omega\wedge u)\). The unknown is therefore an
oriented rotation plane, represented dually by \(\Omega\); the dot
operations remove that skew action, and the nonzero wedge supplies the
two-direction information needed to reconstruct it. The vector formulas
above are a directly computable translation of that geometry.

For completeness, when the vectors are nonparallel the three dot functionals
in (8) form a basis of the left nullspace of the stacked gyroscopic map.
Hence their invertibility is necessary as well as sufficient. The
determinant identity is an algebraic certificate, independently checked in
coordinates \(u_1=(p,0,0),u_2=(q,r,0)\); rotational invariance and polynomial
continuity extend it to all vectors.

Two informative samples are a minimal *conditional data count*. Two
preassigned times need not work for every unknown state. In particular, a
drive beginning from rest can have \(V=V'=0\) at its first endpoint, making
that point completely uninformative.

## 4. A prescribed current drives one globally identifying trajectory

Can inputs be chosen without using the unknown material?

Consider a homogeneous sample in an ideal spatially uniform local model,
with uniform initial \(E,P,V\), \(B=H=0\), and a prescribed uniform free
current. Both divergence constraints hold with zero charge, and Faraday's
law holds because the electric field is uniform. Put

$$R(t)=-J_{\rm free}(t).$$

Ampère's law gives

$$\varepsilon_\infty E'+V=R.\tag{12}$$

This fixes the input independently of the material. The electric field is
the measured output. The distributed-current assumption is stronger than
an arbitrary boundary-illumination capability; this is a local uniform
control model, not a finite-apparatus theorem.

Eliminating \(E'\) from (4) gives

$$\boxed{
V''+\Gamma V'+\lambda V=\beta R,\qquad
\Gamma=\gamma I+[\Omega]_\times,\quad
\beta=\frac b{\varepsilon_\infty},\quad
\lambda=a+\beta>\beta>0.
} \tag{13}$$

The six parameters \((\gamma,\lambda,\beta,\Omega)\) are equivalent to the
six original parameters.

Choose known time and current units and use the dimensionless input

$$\boxed{R(t)=t^3e_1+t e_2.}\tag{14}$$

In dimensional form this is
\(R_0[(t/T)^3e_1+(t/T)e_2]\). Time normalization changes the coefficients
to \(\gamma T,\Omega T,\lambda T^2,\beta T^2\); all conclusions translate
back using the known \(T,R_0\).

**Theorem.** The exact electric-field record on any nonempty open time
interval, together with the known input (14) and known
\(\varepsilon_\infty\), identifies all six parameters and the internal
state. This holds for every \(a,b>0,\gamma\geq0,\Omega\), and every
initial state. No reset is required.

This is a theorem about a complete trajectory, not six scalar samples.

### Why the cubic drive is informative for every material

Equation (13) has a unique polynomial particular solution

$$V_{\rm pol}=v_3t^3+v_2t^2+v_1t+v_0.$$

Every other solution adds a homogeneous exponential-polynomial solution.
The latter has no zero characteristic exponent because \(\lambda I\) is
invertible. Therefore the polynomial and homogeneous parts are linearly
independent on every open interval.

Set \(s=\beta/\lambda,\ C=\Gamma/\lambda,\ d=1/\lambda\).
Matching polynomial coefficients gives

$$
v_3=s e_1,\qquad
v_2=-3sCe_1,\qquad
v_1=s e_2+6sC^2e_1-6sd\,e_1,
\tag{15}
$$

and
\(\lambda v_0+\Gamma v_1+2v_2=0\).
Thus \(s=e_1\cdot v_3>0\) is known and

$$k:=Ce_1=-v_2/(3s).$$

Because \(C\) is a scalar identity plus a cross-product map,

$$e_1\cdot C^2e_1=2k_1^2-|k|^2.$$

Consequently

$$\boxed{
d=2k_1^2-|k|^2-\frac{e_1\cdot v_1}{6s}.
}\tag{16}$$

This determines \(\lambda=1/d,\ \beta=s/d\), the damping, and the two
components of \(\Omega\) perpendicular to \(e_1\).

Only the component along \(e_1\) remains. If \(v_2\) is not parallel to
\(e_1\), the coefficient of \(t\) determines that component. If \(v_2\)
is parallel to \(e_1\), then \(\Omega\) is parallel to \(e_1\), and (15)
makes \(v_1=s e_2+\text{a multiple of }e_1\). The constant-coefficient
equation then determines the remaining component through
\(e_1\times v_1\ne0\). Either way it is unique.

To apply this as an identifiability proof, suppose a second parameter set
explains the same full record. Subtract its equation from (13).
Polynomial terms and the true homogeneous exponential-polynomial terms
cannot cancel each other, so both parameter sets must explain the same
\(V_{\rm pol}\). Equations (15)–(16) and the final component argument
force the parameter sets to coincide.

This proof does **not** prescribe fitting a cubic to a raw transient record.
The raw record generally contains homogeneous transients. The polynomial
part is a uniqueness argument; the integral regression below uses the entire
record and retains those transients.

### Why a quadratic current cannot give the same uniform guarantee

Could a simpler polynomial input work for every material and every initial
state? In this model, degree three is minimal among single fixed polynomial
current inputs. A quadratic input can always be paired with an admissible
gyroscopic response and initial state that hide one material parameter.

To prove this, consider any prescribed quadratic vector polynomial
\(R(t)=R_2t^2+R_1t+R_0\), with \(R_2\ne0\). Fix any
\(\lambda>\beta>0\) and \(\gamma\geq0\), put \(s=\beta/\lambda\),
and choose

$$
\Omega_\perp=\frac{\lambda}{2|R_2|^2}(R_2\times R_1),
\qquad
\Omega=\Omega_\perp+\zeta\,\frac{R_2}{|R_2|},
\qquad \zeta\in\mathbb R.
$$

The perpendicular part of \(R_1\) is taken relative to \(R_2\).
The triple-product identity gives
\(\Omega\times R_2=(\lambda/2)(R_1)_\perp\), independently of
\(\zeta\). The polynomial particular response
\(V_{\rm pol}=v_2t^2+v_1t+v_0\) has coefficients

$$
v_2=sR_2,\qquad
v_1=sR_1-\frac{2\Gamma v_2}{\lambda},\qquad
v_0=\frac{\beta R_0-\Gamma v_1-2v_2}{\lambda}.
$$

The chosen \(\Omega_\perp\) makes \(v_1\) parallel to \(R_2\).
Both \(v_2\) and \(v_1\), and hence \(v_0\), are independent of
\(\zeta\). Thus \(V_{\rm pol}'\) is always parallel to \(R_2\),
so the gyroscopic component along that direction produces no force on this
trajectory. Every value of \(\zeta\) gives the same \(V\) and, from
\(E'=(R-V)/\varepsilon_\infty\), the same electric field when the
same \(E(t_0)\) is chosen.

Choose the initial state to realize this particular solution. Formula (5)
constructs a compatible \(P\) for every member of the family; its change
when \(\zeta\) changes is constant because \(R_2\times V'=0\).
The candidate materials therefore have different, equally admissible
unknown initial polarizations. Each satisfies the original constitutive
equation and Maxwell's equation, not merely the differentiated equation.

If the input has degree one, \(R=R_1t+R_0\), then
\(V_{\rm pol}'=(\beta/\lambda)R_1\), so changing the component of
\(\Omega\) parallel to \(R_1\) again leaves the response unchanged.
For a constant input, \(V_{\rm pol}=(\beta/\lambda)R_0\) and
\(V_{\rm pol}'=0\), so every gyroscopic direction is invisible on that
particular trajectory. These cases include the zero input.

Together with the preceding theorem, this proves the stated minimum degree.
It does not exclude successful quadratic experiments for many materials or
initial states. Its quantifiers are the uniform guarantee over the stated
unrestricted material class and arbitrary unknown initial states, for one
fixed polynomial input. It gives no lower bound for nonpolynomial controls,
multiple input runs, or a material class with additional prior bounds.

## 5. Recover the parameters using integrals instead of noisy derivatives

For current-driven data, let a real weight \(\phi_s\) vanish together with
its first two derivatives at the endpoints of its observation window.
Piecewise smooth weights with square-integrable third derivative suffice.
Define, directly from measured \(E\) and known \(R\),

$$
\begin{aligned}
u_s&=-\int\phi_s'R-\varepsilon_\infty\int\phi_s''E,\\
v_s&=\int\phi_sR+\varepsilon_\infty\int\phi_s'E,\\
w_s&=\int\phi_sR,\\
y_s&=-\int\phi_s''R-\varepsilon_\infty\int\phi_s'''E.
\end{aligned}
\tag{17}
$$

Integration by parts identifies these with
\(\int\phi_s V',\int\phi_s V,\int\phi_s R,-\int\phi_s V''\).
Equation (13) becomes

$$\boxed{
y_s=\gamma u_s+\lambda v_s-\beta w_s+\Omega\times u_s.
}\tag{18}$$

This is exactly the geometric two-data-set system, with
\((a,b)\) replaced by \((\lambda,\beta)\). No temporal differentiation of
the measured field or current is needed. Only the prescribed smooth weights
are differentiated.

This integration-by-parts strategy is established. Shinbrot's 1954
report, *On the analysis of linear and nonlinear dynamical systems from
transient-response data*, NACA TN 3288, develops multiplication and
integration on printed pp. 7–9 and removes unknown initial and final
endpoint values through the test functions on pp. 13–16, equations
21–24 ([primary report](https://digital.library.unt.edu/ark:/67531/metadc57235/m2/1/high_res_d/19930084000.pdf);
[NASA record](https://ntrs.nasa.gov/citations/19930084000)). The result
derived here is its explicit specialization to the stated gyroscopic
Maxwell–oscillator model, together with the geometric rank criterion and
the prescribed-current identifiability proof.

Two windows are sufficient when (9) is nonsingular. For more windows, stack
the three-row blocks and inspect their smallest singular value.
The cubic-drive theorem guarantees that the collection of all such windows
has rank six. A finite informative selection exists. In fact at most four
adaptively chosen windows suffice: some window has \(u_s\ne0\) and hence
block rank three; each added window can increase the accumulated rank until
six is reached. This is an existence bound, not a universal claim about four
arbitrarily preassigned windows or a guaranteed numerical condition number.

### Noise is quantified by the measured design

Nondimensionalize the parameters before comparing norms. Suppose the current
is exact and the electric-field error has \(L^2\) norm at most \(\eta\)
on the observation interval. If \(\mathcal A\) is the exact stacked design
and \(\widehat{\mathcal A}=\mathcal A+\Delta\mathcal A\), then

$$
\|\Delta\mathcal A\|_2
\leq\varepsilon_\infty\eta
\left[\sum_s(3\|\phi_s''\|_2^2+\|\phi_s'\|_2^2)\right]^{1/2}
=:\epsilon_A,
\tag{19}
$$

$$
\|\delta y\|_2\leq\varepsilon_\infty\eta
\left[\sum_s\|\phi_s'''\|_2^2\right]^{1/2}
=:\eta_y.
\tag{20}
$$

The factor three comes from the vector column \(u_s\) and the cross-product
matrix, whose Frobenius norm squared is \(2|u_s|^2\).
If \(s_{\min}=\sigma_{\min}(\mathcal A)>\epsilon_A\), least squares obeys

$$\boxed{
\|\widehat\theta-\theta\|_2
\leq\frac{\eta_y+\epsilon_A\|\theta\|_2}
{s_{\min}-\epsilon_A},
\qquad\theta=(\gamma,\lambda,\beta,\Omega).
}\tag{21}$$

This gives an explicit reason not to make the windows arbitrarily short:
the derivative norms of the weights grow, amplifying field noise. A longer
record can improve stability without requiring a reset. No uniform
conditioning constant over unbounded initial states is asserted.

### Recovering the initial state can also avoid differentiation

Once the parameters are known, put

$$S(t)=\int_{t_0}^tR(s)\,ds
-\varepsilon_\infty[E(t)-E(t_0)]=P(t)-P(t_0).$$

For a smooth normalized weight \(\psi\), \(\int\psi=1\), with both
\(\psi\) and \(\psi'\) vanishing at the window endpoints, integration
of (1) gives

$$\boxed{
aP(t_0)=
b\int\psi E+\int\psi'V
-\Gamma\int\psi V-a\int\psi S.
}\tag{22}$$

The two integrals involving \(V\) can again be computed from \(R,E\) by
integration by parts. Thus the unknown initial polarization can be recovered
from a calibrated finite record, rather than set to zero by assumption.

## 6. What the theorem does and does not remove

An arbitrary memory kernel has infinitely many possible internal responses.
This result uses the stated single-oscillator form, constant coefficients,
known high-frequency permittivity, calibrated free current, and the declared
uniform control model. A mixture of oscillators or an independent permanent
polarization needs a different parameter and state count.

Within this model, the inability of one field node to reset memory does not
prevent identification. The informative operations are:

1. Differentiate the constitutive equation to eliminate the hidden position.
2. Use dot products and a cross-product inverse to separate damping,
   stiffness/coupling and gyroscopic response.
3. Choose a prescribed two-direction polynomial current so no admissible
   parameter set remains invisible over a complete interval.
4. Move derivatives onto known test functions to use measured histories
   without differentiating noisy data.
5. Return to the original equation to recover the initial state.

The record's rank and smallest singular value remain part of the result.
One globally informative trajectory and two conditionally informative vector
windows are different levels of statement.
