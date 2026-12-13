# A controlled electrostatic node: reconstructing a homogeneous permittivity

**Date:** 2026-12-13. **Status:** exact derivation and reproducible algebraic
verification; no publication-priority claim. This is a restricted, genuinely
controlled realization of the local-jet idea from chapter 7. The restrictions
are explicit: homogeneous symmetric positive-definite permittivity, a spherical
domain, prescribed boundary voltage, independently calibrated volume charge,
and internal electric-field measurements. It is not a result for an arbitrary
36-parameter constitutive law.

## 1. The physical question and the controls

Can the experimenter prescribe inputs without already knowing the material,
yet guarantee a field node and enough information to reconstruct the material?

For a homogeneous dielectric filling the ball \(B_R\subset\mathbb R^3\), the
answer is yes in the following ideal continuum experiment. Let

\[
D=\varepsilon E,\qquad E=-\nabla\phi,\qquad
\nabla\cdot D=\rho,\qquad \varepsilon=\varepsilon^T>0.
\tag{1}
\]

The six independent entries of \(\varepsilon\) are unknown. In one preparation,
the experimenter specifies a symmetric matrix \(Q\), a spatially uniform free
charge density \(\rho\), and the boundary voltage

\[
\phi|_{\partial B_R}=\tfrac12 x^TQx.
\tag{2}
\]

These are controls, not fields inferred from an assumed permittivity. The
internal electric-field derivative \(G=\nabla E\) provides one readout, but
the exact homogeneous solution permits a simpler implementation: one scalar
potential reading at the center, or one field-component reading at a fixed
off-center point, per preparation. No derivative measurements are needed for
these alternatives. The boundary normal displacement or electrode-charge
distribution is not included in this measurement model.

Uniform bulk free charge is a separate ideal control. Boundary voltages alone
do not create an independently prescribed bulk density. Physically, the model
requires a known charge preparation that remains fixed while the dielectric
responds, and that does not change the assumed homogeneous linear response.
The symmetric six-control construction below uses the same charge density in
every preparation; only the imposed boundary voltage changes. Whether a
particular material and apparatus can maintain and calibrate that density is
an experimental question, not a consequence of the electrostatic PDE.

Units can be retained: \(Q\) and the scalar \(c\) below have units of potential
per length squared; \(\rho\) has units of charge per volume; \(\varepsilon\)
has units of permittivity. In particular, \(\rho/q\) has permittivity units
when \(q\) is a reference field-gradient amplitude.

## 2. Solve the forward problem before designing the inverse

Set

\[
t=\operatorname{tr}\varepsilon>0,\qquad
c=\frac{\varepsilon:Q+\rho}{t},
\quad A:B=\operatorname{tr}(A^TB).
\tag{3}
\]

The exact solution is

\[
\boxed{\displaystyle
\phi(x)=\tfrac12x^TQx+\tfrac c2(R^2-|x|^2),\qquad
H:=\nabla^2\phi=Q-cI,\qquad E(x)=-(Q-cI)x.}
\tag{4}
\]

The correction vanishes at the boundary. Moreover,

\[
\nabla\cdot(\varepsilon\nabla\phi)
=\varepsilon:H=\varepsilon:Q-ct=-\rho,
\]

which is the correct sign for (1). To prove uniqueness, subtract two solutions
with the same controls. Their difference \(v\) vanishes at the boundary and
satisfies \(\nabla\cdot(\varepsilon\nabla v)=0\). Integration against \(v\)
gives \(\int_{B_R}\nabla v\cdot\varepsilon\nabla v=0\), hence \(v=0\).

Thus the center is automatically an electric-field node:

\[
\boxed{E(0)=0\quad\text{for every positive-definite }\varepsilon.}
\tag{5}
\]

No material-dependent targeting or adaptive source synthesis is needed to
place this node. The even boundary data and charge make the potential even;
the explicit solution also supplies its entire first field derivative.

Each control contains exactly one unknown scalar in the full internal field:
\(c\). It can be extracted from the measured Hessian or electric-field Jacobian:

\[
c=\frac{\operatorname{tr}Q-\operatorname{tr}H}{3}
 =\frac{\operatorname{tr}Q+\operatorname{tr}G}{3}.
\tag{6}
\]

In the trace-free controls used below, \(c=\nabla\cdot E/3\). The known
trace-free part of the field derivative is also a useful model check:
\(H-\tfrac13\operatorname{tr}(H)I=Q\).

### One scalar readout per preparation

The full forward solution makes differentiation unnecessary in this
homogeneous case. With the boundary-voltage reference fixed as in (2),

\[
\boxed{c=\frac{2\phi(0)}{R^2}.}
\tag{6a}
\]

Thus the six-control reconstructions below can use six scalar center-potential
readings. The potential must be measured relative to the same calibrated
reference that defines the imposed boundary voltages; an unknown additive
voltage offset in each preparation is not part of this model. An internal
potential probe is idealized as having negligible effect on the field.

Alternatively, choose once and for all \(0<|h|<R\) and measure the first
electric-field component at \(x=he_1\). Then

\[
\boxed{c=Q_{11}+\frac{E_1(he_1)}{h}
=q(V_s)_{11}+\frac{E_{s,1}(he_1)}{h}}
\tag{6b}
\]

for the simplex control \(Q_s=qV_s\). Six scalar field readings at this same
known point therefore also suffice. The field node remains at the center,
although this readout is taken away from it. Both alternatives extract the
single unknown coefficient of the known solution shape; neither is a general
replacement for derivative data in an inhomogeneous medium.

The homogeneity assumption is essential to this closed form. Symmetry can
preserve the center node in a more general even material, but does not by
itself preserve (4), the reconstruction formula, or its condition numbers.

## 3. The simplest six-control reconstruction

Let \(B_1,\ldots,B_5\) be a Frobenius-orthonormal basis of trace-free symmetric
\(3\times3\) matrices. One convenient choice is

\[
B_1=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},\qquad
B_2=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\tag{7}
\]

with \(B_3,B_4,B_5\) the symmetric \(12\), \(13\), and \(23\) off-diagonal
matrix units divided by \(\sqrt2\).

Write the trace-normalized material as

\[
P:=\frac{\varepsilon}{t}=\frac I3+Z,
\qquad Z=\sum_{a=1}^5z_aB_a,
\qquad \operatorname{tr}Z=0.
\tag{8}
\]

Choose a known positive curvature amplitude \(q>0\). Five source-free
controls \(Q_a=qB_a\), \(\rho_a=0\), give

\[
c_a=qz_a.
\tag{9}
\]

They reconstruct the anisotropy and all eigenvalue ratios. They cannot recover
the overall scale, because the source-free Dirichlet problem is unchanged
under \(\varepsilon\mapsto s\varepsilon\).

One additional grounded preparation, \(Q_0=0\), with known nonzero charge
\(\rho_0>0\), gives \(c_0=\rho_0/t\). Therefore

\[
\boxed{\displaystyle
\varepsilon=\frac{\rho_0}{c_0}
\left(\frac I3+\sum_{a=1}^5\frac{c_a}{q}B_a\right).}
\tag{10}
\]

This separates the roles of the controls: quadrupolar voltage data determine
shape, and an independently calibrated electric source determines scale.

## 4. What the number six does and does not mean

Within the family (2) with uniform known charge in each preparation, six
controls are necessary to identify a tensor in an open six-dimensional
positive-definite family, even when the whole internal field is measured.
Each field contains only its one scalar \(c_s\).

There is also a direct nonuniqueness proof. Once fewer than six measurements
have supplied \(c_s\), the linear constraints are

\[
\varepsilon:(Q_s-c_sI)=-\rho_s.
\tag{11}
\]

Their homogeneous nullspace contains a nonzero symmetric matrix \(N\). For
sufficiently small \(\delta\), \(\varepsilon+\delta N\) remains positive
definite and produces exactly the same \(c_s\), hence the same internal
fields. The six-control constructions in this note attain the bound.

This is not a lower bound for arbitrary electrostatic experiments. Higher
degree boundary potentials, more extensive internal data, boundary fluxes,
or a smaller admissible tensor family change the problem. Even a single
higher-degree field can contain more than one scalar of material information.

## 5. Six equally informative controls with one fixed charge preparation

The separate five-plus-one design is transparent. A balanced construction
mixes charge calibration into all six preparations.

Choose six vectors \(v_s\in\mathbb R^5\) satisfying

\[
\sum_{s=1}^6v_s=0,\qquad
v_s\cdot v_r=6\delta_{sr}-1,\qquad
\sum_{s=1}^6v_sv_s^T=6I_5.
\tag{12}
\]

They are the vertices of a regular five-dimensional simplex, scaled so that
\(\|v_s\|^2=5\). Define

\[
V_s=\sum_a(v_s)_a B_a,\qquad Q_s=qV_s,
\qquad \rho_s=\rho>0\quad\text{for every }s.
\tag{13}
\]

These six boundary functions and the common charge density are fixed before
the unknown material is measured. Define

\[
\gamma=\frac\rho q,\qquad
\beta=\frac\rho{qt}=\frac\gamma t>0,\qquad
y_s=\frac{c_s}{q}.
\]

The complete forward data are now

\[
\boxed{y_s=v_s\cdot z+\beta.}
\tag{14}
\]

The six rows \((1,v_s^T)\) form a matrix \(D\) with
\(D^TD=DD^T=6I_6\). Thus

\[
\boxed{\displaystyle
\beta=\frac16\sum_s y_s,\qquad
z=\frac16\sum_s y_sv_s,\qquad
\varepsilon=\frac\gamma\beta\left(\frac I3+\sum_a z_aB_a\right).}
\tag{15}
\]

The linear map from \((\beta,z)\) to \(y\) has condition number exactly one.
This statement uses a dimensionless parameter norm and the equal noise norm
of the six scalar observations. It does not say that the nonlinear map to the
dimensional tensor \(\varepsilon\) has condition number one.

For reproducibility, a Helmert construction gives the simplex without a
search. Let \(T\) be the \(6\times5\) matrix whose column \(j=1,\ldots,5\)
has entries \(1/\sqrt{j(j+1)}\) in rows \(1,\ldots,j\), entry
\(-j/\sqrt{j(j+1)}\) in row \(j+1\), and zeros below. Then \(V=\sqrt6T\)
has rows \(v_s^T\) satisfying (12). The script constructs the actual six
symmetric control matrices from these vectors and (7).

The controls have equal Frobenius amplitudes \(\|Q_s\|_F=\sqrt5q\). Equal
Frobenius amplitude is not the same as equal peak electrode voltage or equal
energy. The exact field and voltage amplitudes retain the geometric factor
\(R\); for example \(\max_{\partial B_R}|\phi|\le R^2\|Q_s\|_{\rm op}/2\).

## 6. Conditioning of the actual tensor reconstruction

### 6.1 The measured Hessian matrix

The six measured Hessians \(H_s=Q_s-c_sI\) provide the linear equations
\(\varepsilon:H_s=-\rho\). In the Frobenius-orthonormal tensor basis
\((I/\sqrt3,B_1,\ldots,B_5)\), let \(A\) have these six coefficient rows.
Equation (12) gives

\[
\frac{A^TA}{6q^2}=
\begin{pmatrix}
3(\beta^2+\|z\|^2)&-\sqrt3z^T\\
-\sqrt3z&I_5
\end{pmatrix}=B^TB,
\qquad
B=\begin{pmatrix}-\sqrt3\beta&0\\-\sqrt3z&I_5\end{pmatrix}.
\tag{16}
\]

Four squared singular values of \(B\) equal one. The other two are

\[
\lambda_\pm=\frac{T_0\pm\sqrt{T_0^2-4a^2}}2,
\quad
a=\sqrt3\beta,\quad
T_0=1+3\|z\|^2+3\beta^2.
\tag{17}
\]

The pair straddles one, with equality possible in isotropic limits. In
particular, \(A\) is invertible for every positive-definite tensor and
\(\rho>0\). The zero-charge limit has rank five.

### 6.2 Physical inverse differential

The inverse in (15) has differential

\[
d\varepsilon=t\left(dZ-P\frac{d\beta}{\beta}\right).
\tag{18}
\]

In the same Frobenius coordinates its matrix is exactly \(tB^{-1}\). Hence
the physical inverse differential and the actual Hessian regression matrix
have the same condition number:

\[
\boxed{\displaystyle
\kappa+\kappa^{-1}
=\frac{T_0}{a}
=\frac{\sqrt3(\|\varepsilon\|_F^2+\gamma^2)}
 {\gamma\operatorname{tr}\varepsilon}.}
\tag{19}
\]

For a particular tensor, the best source-to-voltage ratio is
\(\gamma=\|\varepsilon\|_F\), equivalently \(\beta=\|P\|_F\). It gives

\[
\kappa_{\rm best}
=\sqrt{1+3\|Z\|_F^2}+\sqrt3\|Z\|_F
<\sqrt3+\sqrt2.
\tag{20}
\]

The final strict inequality uses positive definiteness and \(\operatorname{tr}P=1\);
the supremum is approached by tensors tending to rank one. This pointwise
optimal choice depends on the unknown tensor. It would require prior
information or an adaptive preliminary calibration.

### 6.3 A material-independent minimax choice from known bounds

Suppose the known admissible material class obeys

\[
mI\le\varepsilon\le MI,\qquad 0<m\le M,
\qquad \chi=\frac Mm.
\tag{21}
\]

Choose the controls using only these bounds:

\[
\boxed{\gamma=\frac\rho q=\sqrt{3mM}.}
\tag{22}
\]

Then, for every tensor in this class,

\[
\boxed{\kappa_2(A)=\kappa_2(d\varepsilon/d(\beta,z))\le\sqrt\chi.}
\tag{23}
\]

To prove this, let \(\ell_i\in[m,M]\) be the three eigenvalues of
\(\varepsilon\). The elementary inequality
\((\ell_i-m)(M-\ell_i)\ge0\) gives

\[
\|\varepsilon\|_F^2+3mM\le(m+M)t.
\]

Substitution into (19) yields
\(\kappa+\kappa^{-1}\le\sqrt\chi+1/\sqrt\chi\), proving (23).
Equality occurs whenever every material eigenvalue is either \(m\) or \(M\).

The choice is minimax within the one-parameter common-charge simplex family.
For the two isotropic endpoint tensors, their condition numbers are the
larger of each scale ratio and its reciprocal, with scale ratios
\(\gamma/(\sqrt3m)\) and \(\gamma/(\sqrt3M)\). Their product relation forces
the worst condition number to be at least \(\sqrt\chi\). Choice (22)
attains it. No optimization over all geometries, boundary functions, voltage
budgets, or measurement modalities is asserted.

The corresponding uniform absolute bounds include

\[
\sigma_{\min}(A)\ge\frac{\sqrt6q}{\sqrt\chi},\qquad
\left\|\frac{d\varepsilon}{d(\beta,z)}\right\|_{\rm op}
\le3M\sqrt\chi.
\tag{24}
\]

The endpoint \(\varepsilon=MI\) attains these lower/upper limits. These
absolute sensitivity statements must be kept separate from condition numbers.

## 7. Finite measurement error and source calibration

Suppose the six extracted scalars have additive errors \(\delta c\), while
the controls \(q,\rho,Q_s\) are exact. Because \(D^TD=6I\),

\[
|\delta\beta|^2+\|\delta Z\|_F^2
=\frac{\|\delta c\|_2^2}{6q^2}.
\tag{25}
\]

Let \(\widehat\beta=\beta+\delta\beta\),
\(\widehat P=P+\delta Z\), and use (15) without projecting the data. If
\(|\delta\beta|<\beta\), the exact error identity is

\[
\widehat\varepsilon-\varepsilon
=\frac{t}{1+\delta\beta/\beta}
 \left(\delta Z-P\frac{\delta\beta}{\beta}\right).
\tag{26}
\]

Consequently,

\[
\boxed{\displaystyle
\frac{\|\widehat\varepsilon-\varepsilon\|_F}{\|\varepsilon\|_F}
\le
\frac{\|\delta Z\|_F/\|P\|_F+|\delta\beta|/\beta}
 {1-|\delta\beta|/\beta}.}
\tag{27}
\]

This exposes the scale-calibration failure directly: noise comparable to the
mean signal \(\beta\) can destroy the denominator. Condition number one in
(14) does not prevent that physical loss of scale information.

### A uniform finite bound when material bounds are enforced

In normalized coordinates the admissible set is convex:

\[
m\beta I\le\gamma\left(\frac I3+Z\right)\le M\beta I,
\qquad \operatorname{tr}Z=0.
\tag{28}
\]

Taking traces implies \(\gamma/(3M)\le\beta\le\gamma/(3m)\), so positivity
is automatic. Integrating the differential bound (24) along a line segment
in this convex set gives a global Lipschitz bound for the inverse. If the raw
estimate of \((\beta,Z)\) is orthogonally projected onto (28), its distance
from the true admissible parameters cannot increase. Therefore

\[
\boxed{\displaystyle
\|\widehat\varepsilon-\varepsilon\|_F
\le\frac{3M\sqrt\chi}{\sqrt6q}\|\delta c\|_2.}
\tag{29}
\]

This guarantee uses the known interval of permittivities and the minimax
control choice (22). It is not an unconstrained-noise bound for arbitrary
inverted values of \(\widehat\beta\).

### Field samples, charge errors, and model checks

For the center-potential readout (6a), the exact error transfer is
\(\delta c=2\delta\phi(0)/R^2\). For the one-component field readout (6b),
with the control and position known exactly, it is
\(\delta c=\delta E_1(he_1)/h\). These errors can be inserted directly into
(25)--(29); no numerical differentiation enters either implementation.

Because (4) is exactly linear in \(x\), symmetric finite differences have no
truncation bias anywhere inside the ideal ball. For \(0<h<R\),

\[
c=\frac1{6h}\sum_{i=1}^3e_i\cdot
 [E(he_i)-E(-he_i)]
\tag{30}
\]

for trace-free \(Q\). If each measured field vector has norm error at most
\(\eta\), then \(|\delta c|\le\eta/h\). The ideal model therefore favors
a larger sampling baseline; arbitrary refinement amplifies field noise.
Once the field departs from the exact quadratic solution, a derivative-bias
bound must be supplied instead of assuming (30) is exact.

A common multiplicative error in the calibrated \(\rho\) produces the same
multiplicative error in the recovered \(\varepsilon\), even if the field data
are perfect. If actual spatially uniform charges vary by \(\delta\rho_s\)
between preparations while the inversion assumes one common value, their
additional normalized data errors are
\(\delta y_s=\delta\rho_s/(qt)\). A spatially nonuniform unknown charge
distribution is a different forward problem and is not covered by this error
formula.

Departure of measured trace-free Hessians from \(Q_s\), loss of the center
node, or failure of the recovered tensor to satisfy the assumed bounds are
diagnostics of control error, internal measurement error, or a failed material
model. They do not by themselves identify which cause is responsible.

## 8. Relation to existing inverse-problem results

Reconstructing elliptic coefficients from measured internal solutions and
their derivatives is established inverse-problem theory. Bal and Uhlmann [1]
give a general reconstruction up to a gauge, with rank conditions on gradients
and Hessians. Their theorem 4.1 uses harmonic polynomial boundary traces near
an isotropic reference; theorem 4.2 uses quadratic tensors orthogonal to a
specified constant reference tensor. The present derivation belongs to that
family of ideas. It specializes to a ball and a homogeneous tensor, making
the forward field explicit for boundary patterns independent of the unknown
tensor, and uses calibrated volume charge to recover scale.

Related anisotropic reconstructions from internal power densities are studied
by Monard and Bal [2]. Their observations are different from the field
derivatives assumed here. Neither reference should be cited as proving this
particular apparatus or this exact simplex conditioning formula. A targeted
search found close prior art for the reconstruction strategy, but did not
settle priority for this elementary finite construction. No novelty claim is
needed for its educational value.

1. G. Bal and G. Uhlmann, *Reconstruction of coefficients in scalar second-order
   elliptic equations from knowledge of their solutions*, Communications on
   Pure and Applied Mathematics (2013), DOI
   [10.1002/cpa.21453](https://doi.org/10.1002/cpa.21453),
   [arXiv:1111.5051](https://arxiv.org/abs/1111.5051), especially sections 3 and
   4.1; [author-hosted final manuscript](https://galton.uchicago.edu/~guillaumebal/PAPERS/Hybrid-Meas-u-12.pdf).
2. F. Monard and G. Bal, *Inverse anisotropic conductivity from power densities
   in dimension \(n\ge3\)*,
   [arXiv:1208.6029](https://arxiv.org/abs/1208.6029).

The accompanying [check_controlled_electrostatics.py](check_controlled_electrostatics.py)
checks the exact forward solution, tensor basis, simplex identities, inverse,
scalar potential and field readouts, measured-Hessian Gram matrix, physical inverse differential, spectrum,
endpoint equality, and the algebra behind the uniform bound. These checks do
not certify a particular electrode system or charge-preparation technology.
