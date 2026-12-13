# Temporal nodes, prescribed initial data, and material memory

**Checkpoint 9; 2026-12-13.** Derived constructions and counterexamples for
the temporal completion of spatial constitutive tomography. No publication
priority is claimed. Exact checks are in
[check_transient_control_memory.py](check_transient_control_memory.py).

## 1. What does a temporal node need to accomplish?

Use the conventions of chapters 6–8: the two-form field has coordinates
\(f=(e,b)\), with \(e=\mathbf E\), \(b=-c\mathbf B\), and
\(x^0=ct\). Write the excitation coordinates as \((h,d)=K(e,b)\), where

\[
K=\begin{pmatrix}A&B\\ C&D\end{pmatrix}.
\]

The letters \(h,d\) here denote the signed, normalized excitation coordinates
in this basis. They should not be substituted into an independently chosen
SI sign convention without translation. The exterior equations give

\[
\operatorname{div}b=0,\qquad \partial_0 b=\operatorname{curl}e,
\qquad q=\operatorname{div}d,\qquad
j=\partial_0d-\operatorname{curl}h.
\tag{1}
\]

The reference vacuum map is

\[
S=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
\]

After unrestricted spatial nodal measurements, the four non-axion invisible
directions have the form

\[
\Delta K=\begin{pmatrix}rI&0\\ [\ell]_\times&-rI\end{pmatrix},
\qquad [\ell]_\times x=\ell\times x.
\tag{2}
\]

At an instantaneous full node define
\(u=\partial_0e\), \(v=\partial_0b=\operatorname{curl}e\). Their source
changes are

\[
\Delta q=-\ell\cdot v,\qquad
\Delta j=\ell\times u-2rv.
\tag{3}
\]

One additional general local profile determines all four parameters exactly
when \(u\cdot v\ne0\). The complete algebra, inverse and noise norms are
developed in [Temporal skewon tomography](temporal-skewon-tomography.md).
The present question is which preparation assumptions can guarantee this
informative temporal geometry, and when memory invalidates the eventwise
calculation.

## 2. Is more than one temporal frequency required?

No, for a real instantaneous law. A full phasor node and a zero of the real
field at one phase are different conditions.

Let \(\nu\ne0\) be a wavenumber in \(x^0\), and use
\(F(x^0,x)=\operatorname{Re}[\widehat F(x)e^{-i\nu x^0}]\). For arbitrary
real vectors \(u,v\), the following complex profiles obey the homogeneous
Maxwell equation exactly:

\[
\widehat e(x)=\frac{i}{\nu}u+\frac12v\times x,
\qquad
\widehat b(x)=\frac{i}{\nu}v.
\tag{4}
\]

Indeed, \(\operatorname{div}\widehat b=0\), and
\(-i\nu\widehat b=v=\operatorname{curl}\widehat e\). Their real fields are

\[
e(x^0,x)=\frac{u}{\nu}\sin(\nu x^0)
 +\frac12(v\times x)\cos(\nu x^0),
\qquad
b(x^0,x)=\frac{v}{\nu}\sin(\nu x^0).
\tag{5}
\]

At \((x^0,x)=(0,0)\), the entire real field vanishes while its temporal
derivatives are the specified \(u,v\). Taking \(u\cdot v\ne0\) produces
an informative instantaneous node. The phasor at that point is nonzero.

By contrast, \(\widehat F(x_*)=0\) forces
\(\partial_0F(x_*,x^0)=0\) at every phase and retains the rank-31 spatial
obstruction. No increase in the number of full phasor-node experiments removes
that obstruction.

Equation (4) is a compatible field construction, not a boundary-control
theorem. Its required electric source is \(d(KF)\), which generally depends
on the material. It therefore does not by itself specify a calibrated source
that produces the same field in every unknown medium.

For a dispersive medium in monochromatic steady state, the same eventwise
argument also works if its frequency-domain matrix is known real on the
spatial neighborhood being used: then \(H(t,x)=K_\nu(x)F(t,x)\) for that
particular frequency. Merely having a real matrix at one isolated point does
not remove unknown gradients of its imaginary part. An unrestricted complex
\(K_\nu\) requires a separate inverse problem.

## 3. Can a known initial state force an informative node without knowing K?

There is a precise conditional initial-data construction. It prescribes the
natural magnetic and excitation initial data rather than incorrectly treating
an arbitrary electric field and its Gauss-law charge as independent controls.

Choose a nonzero real vector \(a\), put
\(E_0=\tfrac12[a]_\times\), and prescribe at \(x^0=0\), near the origin,

\[
\boxed{b(0,x)=d(0,x)=-E_0x,\qquad q=j=0.}
\tag{6}
\]

Both initial divergence constraints hold independently of \(K\). If the
block \(C\) is invertible, then \(b=d=0\) at the origin implies \(e=0\)
there as well. Thus the full initial node is automatic.

The initial profiles can be made smooth and compactly supported without
violating either divergence constraint. Replace \(-E_0x\) by
\(-\chi(|x|)E_0x\), where \(\chi\) is smooth, radial, equal to one near the
origin and zero outside a bounded region. Its gradient is radial, whereas
\(a\times x\) is tangential, so the divergence remains zero.

Assume the constitutive law is continuously differentiable, local and
instantaneous, and that these data admit a smooth Maxwell evolution on the
chosen time slice. This last hypothesis is separate from pointwise matrix
invertibility. General constitutive matrices need not define a well-posed
initial-value problem; the distinction is developed by Perlick [1].

### The exact measured jet from the prescribed data

At the event let \(E\) and \(M\) be the matrices of spatial derivatives of
\(e\) and \(b\), respectively. Then

\[
M=-E_0,\qquad
CE+DM=-E_0,
\qquad
E=C^{-1}(D-I)E_0.
\tag{7}
\]

All derivatives of the material coefficients multiply zero field values and
drop out. This statement therefore applies at the node even when the
coefficients vary in space and time.

Define the linear curl map

\[
\mathcal C(X)=(X_{32}-X_{23},X_{13}-X_{31},X_{21}-X_{12}).
\]

Equation (1) gives

\[
\boxed{
v=\mathcal C(E),\qquad
u=C^{-1}\bigl[-Dv+\mathcal C(AE+BM)\bigr].
}
\tag{8}
\]

For \(K=S\), equations (7)–(8) give
\(E=E_0\), \(u=v=a\). Locally the affine field

\[
e=x^0a+\frac12a\times x,\qquad
b=x^0a-\frac12a\times x
\tag{9}
\]

is an exact source-free vacuum solution. The compactly supported initial data
retain the same jet at the origin.

For any **constant** matrix \(K\) with invertible \(C\), the construction has
an explicit affine solution, so existence of this particular local field does
not need a general initial-value theorem. Set

\[
M=N=-E_0,\quad E=C^{-1}(N-DM),\quad
v=\mathcal C(E),\quad w=\mathcal C(AE+BM),\quad
u=C^{-1}(w-Dv).
\]

Then

\[
\boxed{
e=Ex+ux^0,\qquad b=Mx+vx^0,\qquad d=Nx+wx^0
}
\tag{9a}
\]

satisfy \(d=Ce+Db\), both divergence constraints, and the zero-source
evolution equations exactly. This affine solution is a local construction;
extended over all space it has unbounded energy. Replacing its initial data by
the compact profiles above, or allowing variable coefficients, returns to the
stated smooth-evolution hypothesis. Existence of one exact solution also does
not establish stability of a constitutive law against arbitrary perturbations.

There is a particularly relevant obstruction in the spatial equivalence class
of vacuum. The [hyperbolicity audit](vacuum-spatial-hyperbolicity.md) proves
that adding any nonzero perturbation (2) to \(S\) produces complex
characteristic frequencies on this observer's time slice, even when the
perturbation is arbitrarily small. Thus an operator-norm neighborhood of vacuum
is not automatically a class of stable constitutive laws. The exact affine
solution above establishes local compatibility and existence with specified
initial data; it does not turn those hidden vacuum alternatives into stable
preparations.

### A quantitative neighborhood of informative matrices

Use the observer's Euclidean operator norm and the normalization in which
the vacuum map is \(S\). Suppose

\[
\|K-S\|_2\le\delta<1.
\tag{10}
\]

Write \(C=-I+\Delta C\), \(B=I+\Delta B\) and
\(P=(I-\Delta C)^{-1}\). Every displayed block perturbation has norm at most
\(\delta\), and

\[
\|P\|_2\le\frac1{1-\delta},\qquad
\|P-I\|_2\le\frac{\delta}{1-\delta}.
\]

Equations (7)–(8) become

\[
E=P(I-D)E_0,
\qquad
u=P\bigl[a+Dv-\mathcal C(AE)+\mathcal C(\Delta B E_0)\bigr].
\tag{11}
\]

Since \(\|E_0\|_F=|a|/\sqrt2\) and
\(|\mathcal C(X)|\le\sqrt2\|X\|_F\), the following bounds hold:

\[
\boxed{
|v-a|\le\frac{2\delta}{1-\delta}|a|,
\qquad
|u-a|\le\frac{4\delta}{(1-\delta)^2}|a|.
}
\tag{12}
\]

For completeness, the first bound follows from
\(E-E_0=(P-I)E_0-PDE_0\). The second follows by bounding the four terms
in \(u-a\), using
\(|v|\le(1+\delta)|a|/(1-\delta)\) and
\(\sqrt2\|E\|_F\le(1+\delta)|a|/(1-\delta)\).

At \(\delta\le1/10\), equation (12) gives

\[
|v-a|\le\frac29|a|,\qquad
|u-a|\le\frac{40}{81}|a|,
\]

and hence

\[
\boxed{u\cdot v\ge\frac{127}{729}|a|^2>0.}
\tag{13}
\]

Thus one prescribed, source-free initial-data experiment guarantees temporal
identifiability of the four remaining parameters for every matrix in this
neighborhood. For constant coefficients, (9a) supplies the exact local affine
solution. For compact preparations or variable coefficients, the statement is
conditional on the stipulated smooth evolution. The numerical radius and lower
bound are sufficient estimates, not optimized constants.

### What has, and has not, been controlled?

The unknown material does not enter the initial profiles or subsequent zero
source. Its effect is allowed to change the measured field derivatives, and
the estimate guarantees that those derivatives remain informative. This avoids
specifying a desired field and then defining its source through the unknown
law.

Prescribed internal excitation and magnetic initial data are, however, stronger
controls than prescribed boundary voltage or incident waves. An apparatus must
explain how that state is prepared or calibrated. This theorem is not a
boundary-only controllability theorem. Knowing the initial excitation profile
also represents information beyond the original source-and-field measurement
model, so it cannot be used to reinterpret earlier minimal-profile counts
without stating the enlarged data model.

The zero-source temporal experiment is an addition to a spatially calibrated
constitutive reconstruction. Source-free measurements by themselves retain
other scale ambiguities; equation (13) does not remove that general obstacle.

## 4. Why can memory survive an instantaneous field node?

A causal, spatially local but temporally dispersive law has the form

\[
H(t,x)=K_\infty(x)F(t,x)
 +\int_0^\infty\chi(s,x)F(t-s,x)\,ds.
\tag{14}
\]

At \(F(t_0,x_0)=0\), the instantaneous product-rule term
\((\partial K_\infty)F\) vanishes. The integral still contains the earlier
field. Spatial coefficient-gradient terms such as

\[
\int_0^\infty (\partial_i\chi)(s,x_0)F(t_0-s,x_0)\,ds
\]

need not vanish. Even when the medium is spatially homogeneous, the temporal
excitation derivative need not be determined by the first field jet.

The following passive scalar example is enough to disprove that extension.
Use ordinary physical time \(t\) and SI-style electric variables in this
section. A Debye polarization state obeys

\[
\tau\dot z+z=\mathbf E,
\qquad
\mathbf D=\varepsilon_\infty\mathbf E+\Delta\varepsilon z,
\qquad \tau,\varepsilon_\infty,\Delta\varepsilon>0.
\tag{15}
\]

This standard relaxation equation is equivalent to an exponential convolution;
see Gibson [2], section 2.2. Its passivity follows directly, without a frequency
argument:

\[
\mathbf E\cdot\dot{\mathbf D}
=\frac{d}{dt}
 \left(\frac{\varepsilon_\infty}2|\mathbf E|^2
       +\frac{\Delta\varepsilon}2|z|^2\right)
 +\Delta\varepsilon\tau|\dot z|^2.
\tag{16}
\]

Choose a spatially uniform electric history

\[
\mathbf E(t)=p(t/\tau)^2e^{t/\tau},\qquad t\le0,
\tag{17}
\]

with constant nonzero vector \(p\), magnetic field zero, and the polarization
state initialized by this history from \(t=-\infty\). The history may be
continued smoothly through zero. At the measurement time,

\[
\mathbf E(0)=0,\qquad \dot{\mathbf E}(0)=0,
\]

and all spatial derivatives vanish. The entire first electromagnetic field
jet is zero. Nevertheless,

\[
z(0)=\frac1\tau\int_0^\infty e^{-s/\tau}
 p(s/\tau)^2e^{-s/\tau}\,ds=\frac p4,
\qquad
\dot z(0)=-\frac p{4\tau}.
\tag{18}
\]

Therefore

\[
\boxed{\dot{\mathbf D}(0)=-\frac{\Delta\varepsilon}{4\tau}p\ne0.}
\tag{19}
\]

With \(\mathbf H=0\), Ampere's law requires the nonzero free current
\(\mathbf J_{\rm free}(0)=\Delta\varepsilon p/(4\tau)\). A nodal formula
based only on an instantaneous matrix and the first field jet would predict
zero. The discrepancy is stored polarization memory, not evidence for a
nonzero instantaneous skewon.

### Even every derivative at the event can miss the material state

The obstruction is stronger than a shortage of first derivatives. Choose a
nonnegative, nonzero smooth scalar bump \(g\) supported strictly inside
\((-2\tau,-\tau)\), and impose the spatially uniform, source-supported
history \(\mathbf E(t)=p\,g(t)\), \(\mathbf B=\mathbf H=0\). The entire
electromagnetic field vanishes on a time neighborhood of zero, so all its
spacetime derivatives of every finite order vanish there. Nevertheless,

\[
z(0)=\frac p\tau\int_{-2\tau}^{-\tau}e^{s/\tau}g(s)\,ds\ne0,
\qquad
\mathbf J_{\rm free}(0)=\frac{\Delta\varepsilon}{\tau}z(0)\ne0.
\tag{20}
\]

The integral has a strictly positive scalar coefficient, and \(p\ne0\).
After the applied electric field has returned to zero, the retained
polarization decays as \(\dot z=-z/\tau\); Ampere's law requires
\(\mathbf J_{\rm free}=-\dot{\mathbf D}\), fixing the displayed sign.
This is an externally source-supported history, not a freely propagating
wave. Measuring additional derivatives at the same zero-field event cannot
recover the missing internal state. One needs history or state information,
or an independently justified reduction of the material model.

## 5. Which physical assumption must accompany the reconstruction?

An informative temporal geometry does not certify the model used to interpret
it. The eventwise inverse applies to a real, local, instantaneous constitutive
law, or to a justified monochromatic reduction that has the same local real
action. Unknown complex frequency response and unobserved internal material
states require additional data or a larger model.

There is an additional constraint: all-history passivity of a real instantaneous
linear response excludes its wedge-antisymmetric part. The separate
[passivity audit](skewon-physical-scope.md) establishes this carefully and gives a passive dispersive countermodel
showing why it cannot be generalized to arbitrary frequency-domain matrices.
Accordingly, temporal identification of the four parameters in (2) can test
the unrestricted instantaneous model; an observed residual must also be
checked against memory, calibration error and any active degrees of freedom.

## Sources and reproducibility

1. V. Perlick, [On the hyperbolicity of Maxwell's equations with a local
   constitutive law](https://arxiv.org/abs/1011.2536), Journal of Mathematical
   Physics 52 (2011), 042903. Sections II and V distinguish evolution,
   constraints and well-posedness; the paper excludes temporal memory from its
   local constitutive-law hypothesis.
2. N. L. Gibson, [A Polynomial Chaos Method for Dispersive
   Electromagnetics](https://sites.science.oregonstate.edu/~gibsonn/Papers/Journal/GibsonJ13.pdf),
   section 2.2, equations (2.5)–(2.8): exponential Debye convolution and its
   polarization differential equation. The particular zero-jet history (17)
   and the initial-data bounds (12)–(13) are derived here.

The accompanying script checks the closed monochromatic construction,
source-free affine vacuum field, initial-data jet formulas, sufficient bound,
and exact Debye history integral. These are algebraic verifications; no
apparatus or general boundary-control simulation is claimed.
