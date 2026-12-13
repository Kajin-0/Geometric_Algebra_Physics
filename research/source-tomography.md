# Source-calibrated constitutive tomography from closed field jets

**Date:** 2026-12-13.  **Status:** derived and checked in this campaign; no
originality claim.  This is a local algebraic reconstruction theorem, conditional
on measured field derivatives and electric sources.  The exact integer and
symbolic certificates are in [check_source_tomography.py](check_source_tomography.py).

## 1. Physical question and result

The preceding [constitutive-rigidity note](constitutive-rigidity.md) found that
twelve vacuum-null polarization tests leave invisible any linear electromagnetic
response difference of the form

\[
K=a\,\mathrm{Id}+b\star.
\]

The free-wave tests cannot set the overall admittance coefficient \(b\).
Can a calibrated charge/current measurement supply that missing information?

Yes.  One longitudinal static electric field gradient is enough to distinguish
\(\star\) from \(\mathrm{Id}\).  A complete finite reconstruction is possible
modulo the scalar identity.  The number of required local data sets depends on
what field derivatives each data set contains:

| Data allowed in one local data set | Minimum count | Explicit certificate | Condition number of the construction below |
|---|---:|---|---:|
| A separable first jet \(\partial_\mu F=k_\mu f\), with \(k\wedge f=0\) | **12** | \(48\times36\), rank 35 | 8.938921716 |
| An arbitrary closed first jet | **9** | \(36\times36\), rank 35 | 27.483628761 |
| Twelve null jets and three weighted longitudinal static jets | 15, chosen for stability | Exact symbolic Gram spectrum | **2.870999946** |

These condition numbers use the amplitudes and observer-coordinate norms
specified below.  The nine-probe construction minimizes the count; the
fifteen-probe construction substantially improves error amplification.  Neither
statement asserts an optimum over all possible apparatus, energy budgets, or
fifteen-probe designs.

The same local reconstruction applies to a spatially and temporally varying
instantaneous response \(K(x)\) if each field vanishes at the measurement event
while its derivatives remain nonzero.  That zero removes the derivative of the
material response from the measured equation exactly.

## 2. Conventions and the actual measured equation

Use the ordered two-form basis

\[
(dx^0\wedge dx^1,dx^0\wedge dx^2,dx^0\wedge dx^3,
 dx^2\wedge dx^3,dx^3\wedge dx^1,dx^1\wedge dx^2).
\]

Here \(x^0=ct\), the metric signature is \(+---\), and a two-form has coefficient
column \(f=(e,b)\).  These are two-form coefficients; with the preceding
chapters' physical fields, \(e=\mathbf E\) and \(b=-c\mathbf B\).  The Hodge map
is

\[
S=\star=\begin{pmatrix}0&I_3\\-I_3&0\end{pmatrix}.
\]

Let \(H=K(x)F\) be the excitation, and write Maxwell's equations as

\[
dF=0,\qquad dH=\mathcal J.
\tag{1}
\]

The response is linear, local, and instantaneous in real spacetime.  In
particular, this equation does not describe a temporal convolution by replacing
it with an instantaneous matrix.  All response coefficients and source units
must use a fixed calibration.  If SI units are retained, a reference admittance
and field-gradient scale can be used to nondimensionalize the matrices before
quoting singular values.

For a covector \(k=(k_0,n)\), exterior multiplication is

\[
W(k)(e,b)=
\begin{pmatrix}n\cdot b\\ k_0 b-n\times e\end{pmatrix}.
\tag{2}
\]

The four output coordinates multiply, in order,
\((dx^1\wedge dx^2\wedge dx^3,dx^0\wedge dx^2\wedge dx^3,
dx^0\wedge dx^3\wedge dx^1,dx^0\wedge dx^1\wedge dx^2)\).
Thus the first coordinate is the signed charge-density component in this
oriented three-form convention.  It should not silently be reassigned the sign
of a separately chosen vector-current convention.

At an event \(x_0\), write the actual field derivatives as
\(P_\mu=\partial_\mu F(x_0)\).  For constant \(K\), the current measurement is

\[
\mathcal J(x_0)=\sum_{\mu=0}^3dx^\mu\wedge KP_\mu.
\tag{3}
\]

For a separable jet \(P_\mu=k_\mu f\), this is simply \(W(k)Kf\).  If matrices
are vectorized by stacking their rows, its design block is

\[
A_{k,f}=W(k)\otimes f^{\mathsf T},\qquad
\mathcal J=A_{k,f}\operatorname{vec}(K).
\tag{4}
\]

The measured source must be independently calibrated.  Defining the
"measured" current by inserting an assumed constitutive law into the observed
field would make this inverse problem circular.

## 3. Why a scalar response is invisible, and why the scale is visible

Every closed field obeys

\[
d[(K+a\,\mathrm{Id})F]=d(KF)+a\,dF=d(KF)
\tag{5}
\]

when \(a\) is constant.  Therefore no bulk electric-source and field data of
this type can distinguish a homogeneous response \(K\) from \(K+a\,\mathrm{Id}\).
This is the familiar constant axion ambiguity, not a new physical effect
[1, 2].  It leaves 35 observable matrix parameters out of 36.

The corresponding ambiguity in \(b\star\) disappears as soon as a non-null
closed probe has \(W(k)\star f\ne0\).  For example, choose

\[
k=(0,e_1),\qquad f=(e_1,0).
\tag{6}
\]

It is closed because \(W(k)f=0\), whereas

\[
W(k)\star f=(-1,0,0,0)^{\mathsf T}.
\tag{7}
\]

Consequently, for \(K=a\,\mathrm{Id}+b\star\), the signed static charge reading
is \(-b\) at unit field gradient.  Free waves determine the allowed geometric
structure; the charge calibration determines its scale.

## 4. Exactly twelve separable jets suffice, and fewer cannot

### The lower bound

For any nonzero \(k\), the map \(k\wedge:\Lambda^2\to\Lambda^3\) has rank 3.
Its output satisfies the algebraic compatibility relation
\(k\wedge\mathcal J=0\).  A single separable jet thus supplies at most three
independent linear measurements of \(K\).  Since the observable quotient has
dimension 35,

\[
m\ge\left\lceil\frac{35}{3}\right\rceil=12.
\tag{8}
\]

This counts local field/source data sets for the unrestricted real
\(6\times6\) response.  Restricting the response class, measuring excitation
directly, adding higher derivatives, or multiplexing several local data sets
changes the measurement model and may change the count.

### An explicit construction

Start with the twelve null probes

\[
n\in\{\pm e_1,\pm e_2,\pm e_3\},\quad e=e_j\perp n,
\qquad k=(1,n),\quad f=(e,n\times e).
\tag{9}
\]

Omit the probe \(n=-e_1,e=e_2\), and add the static electric probe (6).
In the following table the remaining eleven null probes are ordered for the
compression construction in the next section.

| Label | \(k\) | \(f=(e,b)\) |
|---:|---|---|
| 1 | \((1,-e_1)\) | \((e_3,e_2)\) |
| 2 | \((1,+e_1)\) | \((e_2,e_3)\) |
| 3 | \((1,+e_1)\) | \((e_3,-e_2)\) |
| 4 | \((1,-e_2)\) | \((e_1,e_3)\) |
| 5 | \((1,-e_2)\) | \((e_3,-e_1)\) |
| 6 | \((1,+e_2)\) | \((e_1,-e_3)\) |
| 7 | \((1,+e_2)\) | \((e_3,e_1)\) |
| 8 | \((1,-e_3)\) | \((e_1,-e_2)\) |
| 9 | \((1,-e_3)\) | \((e_2,e_1)\) |
| 10 | \((1,+e_3)\) | \((e_1,e_2)\) |
| 11 | \((1,+e_3)\) | \((e_2,-e_1)\) |
| 12 | \((0,+e_1)\) | \((e_1,0)\) |

All of these fields are closed.  The eleven null covectors are null relative
to the reference Minkowski metric; they need not be source-free waves in an
unknown material.  Their actual sources are part of the data.

Here is a small exact kernel certificate.  Elimination of the eleven null
conditions leaves

\[
\ker A_{11}=\operatorname{span}\{\mathrm{Id},S,Q\},
\tag{10}
\]

where

\[
Q(e,b)=(0,-b_1,-e_1;\,-e_2+b_3,0,0).
\tag{11}
\]

In (11), subscripts denote components, not the unit vectors used in the table.
Equivalently, the only nonzero matrix entries are
\(Q_{24}=Q_{31}=Q_{42}=-1\), \(Q_{46}=1\), with indices starting at 1.
The appended static probe sends

\[
\mathrm{Id}\mapsto0,\qquad S\mapsto(-1,0,0,0),\qquad
Q\mapsto(0,0,-1,0).
\tag{12}
\]

The last two outputs are independent.  Hence

\[
\boxed{\ker A_{12}=\mathbb R\,\mathrm{Id},\qquad
\operatorname{rank}A_{12}=35.}
\tag{13}
\]

The script verifies (10) by exact rational elimination and also gives a
\(35\times35\) integer minor of \(A_{12}\) with determinant
\(32768=2^{15}\).  Equations (8) and (13) prove optimality within the separable
first-jet measurement model.

## 5. Nine arbitrary closed jets are enough: compress using source compatibility

A general closed first jet can supply all four components of \(\mathcal J(x_0)\).
The continuity equation constrains derivatives of the current; it imposes no
universal linear relation on the four current values at one event.  Therefore
the corresponding lower bound is

\[
m\ge\left\lceil\frac{35}{4}\right\rceil=9.
\tag{14}
\]

There is an explicit construction achieving nine, without a random search.
Write \(P_i=k_i\otimes f_i\) for the twelve closed jets above.  Partition them
into these groups:

| Group | Ordered labels \((a,b,c,d)\) | Determinant of the four covector rows |
|---|---|---:|
| I | \((1,2,6,10)\) | \(+2\) |
| II | \((3,4,7,8)\) | \(+2\) |
| III | \((5,11,9,12)\) | \(-2\) |

Within each group, use the three mixed jets

\[
P_a+P_d,\qquad P_b+P_d,\qquad P_c+P_d.
\tag{15}
\]

They are closed because each summand is closed.  These are genuinely mixed
first jets, generally not expressible as one \(k\otimes f\).

**Why no constitutive information is lost.**  Suppose a response difference
\(L\) gives zero source for all three mixed jets in one group.  Set
\(j_i=k_i\wedge Lf_i\).  Then

\[
j_a=j_b=j_c=-j_d.
\]

Each \(j_i\) satisfies \(k_i\wedge j_i=0\).  Thus \(j_d\) wedges to zero with
four linearly independent covectors.  The pairing
\(\Lambda^1\times\Lambda^3\to\Lambda^4\) is nondegenerate, so \(j_d=0\), and
then every \(j_i=0\).  This applies to all three groups.  Consequently the
nine mixed jets have exactly the same response kernel as the twelve individual
jets:

\[
\boxed{\ker A_9=\mathbb R\,\mathrm{Id},\qquad
\operatorname{rank}A_9=35.}
\tag{16}
\]

The script independently checks that the upper left \(35\times35\) minor of
this \(36\times36\) design has determinant \(131072=2^{17}\).  Together with
(14), this proves the optimal count for arbitrary closed first-jet/current
data of the stated kind.

This compression uses an algebraic relation behind charge conservation rather
than counting all four displayed coordinates as unrelated in the original
separable probes.  The reduced count costs stability for this simple choice of
mixed fields: its quotient condition number is approximately 27.48.

## 6. A symmetric fifteen-probe design with an exact error constant

For better conditioning, retain all twelve original null probes and add all
three longitudinal static electric probes

\[
k_i=(0,e_i),\quad f_i=(e_i,0),\quad i=1,2,3.
\]

Multiply each static design block and its measured current by \(\sqrt w\).
Equivalently, give its squared residual weight \(w>0\).  Actual sensor
covariances and probe amplitudes should determine whether this weighting is
appropriate in an experiment.

Let \(G_w=A_w^{\mathsf T}A_w\).  Its exact characteristic polynomial is

\[
\begin{aligned}
\det(\lambda I-G_w)={}&
\lambda(\lambda-8)(\lambda-6)^2(\lambda-2)^2
(\lambda^2-8\lambda+8)^6\\
&\times[\lambda^2-(w+8)\lambda+6w+8]^6\\
&\times[\lambda^2-(w+8)\lambda+4w]\\
&\times[\lambda^2-(w+8)\lambda+4w+12]^2.
\end{aligned}
\tag{17}
\]

The script verifies this polynomial symbolically after separating the Gram
matrix into twelve \(2\times2\) blocks and two \(6\times6\) blocks.
For \(w>0\), its smallest positive and largest eigenvalues are

\[
\begin{aligned}
\lambda_{\min}^+(w)&=\min\left\{4-2\sqrt2,
\frac{8+w-\sqrt{w^2+64}}2\right\},\\
\lambda_{\max}(w)&=\frac{8+w+\sqrt{w^2+64}}2.
\end{aligned}
\tag{18}
\]

The condition number decreases until the two terms in the minimum coincide,
then increases.  Thus the optimum **within this one-parameter weighted family**
is

\[
w=2\sqrt2,\quad
\lambda_{\min}^+=4-2\sqrt2,\quad
\lambda_{\max}=4+4\sqrt2.
\tag{19}
\]

For the trace-free representative
\(\bar K=K-\tfrac16\operatorname{tr}(K)\mathrm{Id}\), the resulting sharp frame
inequality is

\[
\boxed{
(4-2\sqrt2)\|\bar K\|_F^2
\le\|A_w\operatorname{vec}(K)\|_2^2
\le(4+4\sqrt2)\|\bar K\|_F^2.}
\tag{20}
\]

Hence

\[
\sigma_{\min}=1.082392200292,\qquad
\kappa=\sqrt{4+3\sqrt2}=2.870999945510.
\tag{21}
\]

These are Euclidean observer-coordinate norms and Frobenius matrix norms,
not Lorentz invariants.  Relative changes in probe amplitudes change the
design and its conditioning.

## 7. Potentials, field nodes, and what is physically established

The probes are actual local closed fields, not arbitrary incompatible lists
of electric and magnetic derivatives.  For \(f=k\wedge a\), set

\[
s=k\cdot(x-x_0),\qquad
\mathcal A(x)=\frac12s^2a,\qquad
F=d\mathcal A=s f.
\tag{22}
\]

Then \(F(x_0)=0\) and \(\partial_\mu F(x_0)=k_\mu f\).  For each null probe,
take \(a=e_j\cdot dx\).  For the static electric probe along \(e_i\), take
\(k=dx^i\) and \(a=-dx^0\).  The mixed probes in (15) are realized by sums of
these potentials.  Multiplying the potential by a smooth cutoff equal to one
near \(x_0\) preserves every displayed local jet while giving a compactly
supported extension.  If a periodic local profile is preferred, use
\(F=f\sin(qs)\) and
\(\mathcal A=-a\cos(qs)/q\), giving the same jet times \(q\) at the node.

For any sufficiently regular local response, define the compatible source by
\(\mathcal J=d(KF)\).  It satisfies \(d\mathcal J=0\) identically, in the
distributional sense when only \(C^1\) regularity is assumed; no magnetic
source is required because \(F=d\mathcal A\).  This establishes local Maxwell
compatibility with a conserved electric current.

It does **not** establish that a preselected external illumination produces
these fields in an unknown medium.  The compatible source just constructed
depends on that medium.  A reconstruction procedure must therefore use the
actual measured field jets and independently calibrated sources.  Producing
the specified jets requires a separate control argument, feedback procedure,
or experimental demonstration.  If the actual design differs from the target,
its measured singular values determine the available reconstruction accuracy.

### Exact cancellation of material gradients at a node

For \(K=K(x)\), the product rule gives

\[
\mathcal J(x_0)=
\sum_\mu dx^\mu\wedge K(x_0)P_\mu
+\sum_\mu dx^\mu\wedge(\partial_\mu K)(x_0)F(x_0).
\tag{23}
\]

At a field node, the second term is exactly zero.  The field value vanishes;
its derivatives carry the information about the response.  No assumption that
\(K\) varies slowly is needed for this cancellation.

The nodal protocol reconstructs \(\bar K(x_0)\).  Across a variable medium it
therefore leaves an arbitrary scalar **function** \(a(x)\mathrm{Id}\)
unresolved.  Away from a node,

\[
d[a(x)F]=da\wedge F,
\]

so non-nodal measurements can detect axion gradients.  The irreducible
constant-axion ambiguity of the full bulk equations and the larger scalar-field
ambiguity of this deliberately nodal data set must not be conflated.  Interfaces
can measure differences of axion values [2].

An instantaneous real-time zero is also different from a zero of a full
single-frequency phasor.  If the phasor itself vanishes, its time derivative
vanishes too; the nonzero temporal derivatives in (9) cannot be supplied by
that condition.  A real field crossing zero can have a nonzero time derivative.
Neither statement removes dispersive memory from a non-instantaneous response.

## 8. Reconstruction and rigorous perturbation bounds

Define the parameter space
\(V=\{L:\operatorname{tr}L=0\}\), with the Frobenius norm.  With exact measured
jets, let \(A:V\to\mathbb R^{4m}\) be the actual weighted design.  If it has
rank 35, the least-squares reconstruction is

\[
\widehat{\bar K}=A^+y.
\]

For source error \(\|n\|_2\le\eta\) and exact nodes,

\[
\|\widehat{\bar K}-\bar K\|_F
\le\frac{\eta}{\sigma_{\min}(A)}.
\tag{24}
\]

This constant is sharp.  At the optimum fifteen-probe weighting it is
\(1/\sqrt{4-2\sqrt2}=0.923879532511\).  The script constructs a source-noise
direction that attains the bound: a current noise norm \(10^{-3}\) gives a
response error \(9.238795325\times10^{-4}\) in the stated normalized units.

To include imperfect nodes and measured-jet errors, define

\[
B_K f=\sum_\mu dx^\mu\wedge(\partial_\mu K)(x_0)f.
\]

For weights \(w_s\), the material-gradient nuisance satisfies

\[
\|r\|_2\le
\|B_K\|_{\mathrm{op}}
\left(\sum_s w_s\|F_s(x_0)\|_2^2\right)^{1/2}.
\tag{25}
\]

Let \(\widehat A=A+E\) on \(V\), with
\(\|E\|\le\epsilon<\sigma_{\min}(A)\).  Since
\(y=A\bar K+r+n\), solving with the measured design gives

\[
\boxed{
\|\widehat{\bar K}-\bar K\|_F
\le
\frac{\epsilon\|\bar K\|_F+\|r\|_2+\|n\|_2}
{\sigma_{\min}(A)-\epsilon}.}
\tag{26}
\]

This follows from \(\sigma_{\min}(\widehat A)\ge\sigma_{\min}(A)-\epsilon\)
and
\(\widehat{\bar K}-\bar K=\widehat A^+(r+n-E\bar K)\).
The pseudoinverse here is explicitly the inverse on the trace-free parameter
space.  A full 36-parameter inverse of a noisy design can spuriously try to
recover the invisible scalar if measurement error violates exact closure.

If \(\delta P_{s\mu}\) denotes the measured first-jet error, a sufficient
operator-error bound in these Euclidean coordinates is

\[
\|E\|\le\sqrt3
\left(\sum_s w_s\sum_\mu\|\delta P_{s\mu}\|_2^2\right)^{1/2}.
\tag{27}
\]

The factor \(\sqrt3\) is the norm of alternation from a covector-valued
two-form to a three-form.  A bound on the field-value error alone cannot bound
(25) unless the coefficient gradients are also bounded.  Exact nodes remove
that nuisance exactly; near-nodes require quantitative control of it.

## 9. Interpretation, precedent, and remaining work

The useful operation is to treat the electromagnetic response as an operator
on the six-dimensional bivector space, then study which response directions
are annihilated by Maxwell-compatible field derivatives.  The kernel identifies
an unobservable axion; adding a non-null gradient turns admittance into an
observable source scale; grouping wedge-compatible source outputs gives the
nine-probe compression.  These statements can also be expressed in forms or
tensor notation.  Their value for this text is the compact organization of
physically interpretable manipulations and the exact limits they expose.

Local constitutive laws, the 36-component response, and the constant-axion
ambiguity have established precedent [1, 2].  Inverse Maxwell reconstruction
from internal data is also a developed subject: Guo and Bal reconstruct an
anisotropic complex admittivity from internal magnetic fields under specified
hypotheses, with a two-derivative loss and a different six-field construction
[3].  Their unknown tensor, measurements, and boundary-control problem are
different from the unrestricted real \(6\times6\) local operator and calibrated
first-jet/source data used here; the field counts are not competing statements.

The exact 9/12/15 constructions above are verified results of this campaign.
The literature check made here does not establish their originality.  Further
work should address attainability of useful actual jets under specified
sources and material assumptions, energy- or noise-constrained probe design,
and the extension to dispersive constitutive operators.

### Primary references

1. F. W. Hehl and Y. N. Obukhov, *Linear media in classical electrodynamics and
   the Post constraint*, Physics Letters A **334** (2005), 249–259.
   [arXiv:physics/0411038](https://arxiv.org/abs/physics/0411038),
   [DOI:10.1016/j.physleta.2004.11.038](https://doi.org/10.1016/j.physleta.2004.11.038).
2. Y. N. Obukhov and F. W. Hehl, *Measuring a piecewise constant axion field in
   classical electrodynamics*, Physics Letters A **341** (2005), 357–365.
   [arXiv:physics/0504172](https://arxiv.org/abs/physics/0504172),
   [DOI:10.1016/j.physleta.2005.05.006](https://doi.org/10.1016/j.physleta.2005.05.006).
3. C. Guo and G. Bal, *Reconstruction of complex-valued tensors in the Maxwell
   system from knowledge of internal magnetic fields*, Inverse Problems and
   Imaging **8** (2014), 1033–1051.
   [arXiv:1308.5872](https://arxiv.org/abs/1308.5872),
   [DOI:10.3934/ipi.2014.8.1033](https://doi.org/10.3934/ipi.2014.8.1033).
