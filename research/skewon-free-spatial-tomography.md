# Spatial constitutive tomography with a wedge-self-adjoint response

**Checkpoint 8; 2026-12-13.**  Exact local reconstruction results derived in
this campaign, without a claim of publication priority.  Reproducible rank,
minor, spectrum, phasor, and noise checks are in
[check_skewon_free_spatial.py](check_skewon_free_spatial.py).

## 1. The question, and an obstruction that parameter counting misses

The preceding campaign found that arbitrary spatial closed field jets have
rank 31 on the unrestricted 36-component constitutive response.  Full
single-frequency phasor nodes supply only such spatial jets.  Can a physically
motivated restriction on the response remove the extra ambiguity?

Impose **wedge self-adjointness**, equivalently the absence of the skewon part
of the local response.  This leaves 21 parameters including an invisible scalar
identity, hence 20 observable parameters.  A naive count of four current
components per profile suggests five profiles.  **Five cannot suffice.**  Six
response parameters enter only the charge-density component, so at least six
real spatial profiles are necessary.

The bound is attained.  We give:

| Data model | Exact minimum | Concrete rank certificate | Condition number of the design below |
|---|---:|---|---:|
| General **real** closed spatial jets, real response | **6** | \(24\times21\), rank 20, minor 8 | 3.889498314 |
| Separable **real** closed spatial jets, real response | **7** | \(28\times21\), rank 20, minor \(-32\) | 10.407515229 |
| General complex phasor preparations, response known real, both quadratures measured | **3** | Realification of the six-profile design | 3.889498314 |
| General complex phasor preparations, an unrestricted complex wedge-self-adjoint response at one frequency | **6** | The same six-profile matrix over \(\mathbb C\) | 3.889498314 |

The third and fourth rows are different inverse problems.  They must not be
collapsed into a single statement about the number of experiments.  All counts
refer to calibrated local source values and measured first derivatives, without
direct excitation measurements or additional higher-derivative data.

## 2. Which symmetry is being assumed?

Retain the two-form basis

\[
(dx^{01},dx^{02},dx^{03},dx^{23},dx^{31},dx^{12}),\qquad f=(e,b),
\]

with \(x^0=ct\), orientation \(dx^{0123}\), and \(e=\mathbf E\),
\(b=-c\mathbf B\).  The wedge pairing of two two-forms is represented by

\[
\mathsf P=\begin{pmatrix}0&I_3\\I_3&0\end{pmatrix},\qquad
f\wedge g=(f^{\mathsf T}\mathsf P g)\,dx^{0123}.
\]

The assumed condition is

\[
f\wedge Kg=Kf\wedge g
\quad\Longleftrightarrow\quad
\mathsf P K=(\mathsf P K)^{\mathsf T}.
\tag{1}
\]

It is equivalent to

\[
\boxed{K=\begin{pmatrix}A&B\\C&A^{\mathsf T}\end{pmatrix},
\qquad B=B^{\mathsf T},\quad C=C^{\mathsf T}.}
\tag{2}
\]

There are \(9+6+6=21\) parameters.  In the standard constitutive decomposition,
this is the principal-plus-axion sector; the 15-component wedge-antisymmetric
sector is the skewon [1, 2].  The six-dimensional response-operator language
also has direct geometric-algebra precedent [3].

Equation (1) is the exact hypothesis used here.  We do **not** replace it with
an unproved assertion about port reciprocity, time reversal, passivity, or
Hermitian symmetry.  For complex frequency-domain matrices, (1) still uses
transpose, not complex-conjugate transpose.

The trace-free representative is

\[
\bar K=K-\frac{\operatorname{tr}K}{6}I_6,
\qquad \operatorname{tr}K=2\operatorname{tr}A.
\tag{3}
\]

The scalar identity is wedge self-adjoint and remains invisible to closed-field
bulk source measurements.

## 3. The spatial-jet measurement map

At the measurement event require

\[
F(x_0)=0,\qquad \partial_0F(x_0)=0.
\tag{4}
\]

Define spatial derivative matrices by their columns,

\[
\partial_i e=E_{:i},\qquad \partial_i b=M_{:i}.
\]

The homogeneous Maxwell constraint is exactly

\[
E=E^{\mathsf T},\qquad \operatorname{tr}M=0.
\tag{5}
\]

Thus the space of closed spatial jets has dimension \(6+8=14\).  Locally the
linear profiles are \(e(x)=Ex\), \(b(x)=Mx\), with the origin placed at the
measurement point.

Write a source three-form in the ordered basis
\((dx^{123},dx^{023},dx^{031},dx^{012})\) as \((q,j)\).  These are signed
three-form coefficients, not an unannounced replacement by a differently signed
physical four-current.  Let

\[
\mathcal C(X)=(X_{32}-X_{23},\ X_{13}-X_{31},\ X_{21}-X_{12})
\]

be the curl of the linear vector field \(Xx\).  At a node, the sourced Maxwell
equation \(d(KF)=\mathcal J\) gives

\[
\boxed{
q=\operatorname{tr}(CE)+\langle A,M\rangle_F,
\qquad
j=-\mathcal C(AE+BM).}
\tag{6}
\]

For a varying local instantaneous response, every term involving \(\partial K\)
is multiplied by \(F(x_0)=0\) and disappears.  Since also \(\partial_0F(x_0)=0\),
no temporal derivative remains in (6).

### Why five real profiles cannot work

Consider just the six-dimensional subspace

\[
\Delta K=\begin{pmatrix}0&0\\C&0\end{pmatrix},\qquad C=C^{\mathsf T}.
\]

For this entire subspace, (6) becomes

\[
q=\operatorname{tr}(CE),\qquad j=0.
\]

One real profile supplies only **one** scalar equation on six unknowns.  With
five profiles, at least one nonzero symmetric \(C\) remains invisible.  This is
not the scalar-identity ambiguity.  Therefore

\[
\boxed{N_{\mathrm{general,real}}\ge6.}
\tag{7}
\]

The charge channel is the bottleneck.  Counting all output components together
would miss it.

## 4. Six explicit general spatial profiles

Let \(E_{ij}\) now denote the elementary \(3\times3\) matrix with its one in
row \(i\), column \(j\).  Use these six pairs:

| Profile | Electric derivative \(E\) | Magnetic derivative \(M\) |
|---:|---|---|
| 1 | \(E_{11}\) | \(0\) |
| 2 | \(E_{22}\) | \(0\) |
| 3 | \(E_{33}\) | \(0\) |
| 4 | \(E_{12}+E_{21}\) | \(E_{13}\) |
| 5 | \(E_{13}+E_{31}\) | \(E_{32}\) |
| 6 | \(E_{23}+E_{32}\) | \(E_{21}\) |

All satisfy (5).  Each is a simple linear spatial pattern; the last three mix
more than one derivative direction.

### A direct reconstruction argument

The current readings of profiles 1–3 determine all six off-diagonal entries of
\(A\).  Their charge readings give \(C_{11},C_{22},C_{33}\).

After subtracting the now-known off-diagonal contribution of \(A\) from the
remaining data, write \(A=\operatorname{diag}(a_1,a_2,a_3)\) for the still
unknown part.  The three remaining current triples are

\[
\begin{aligned}
j_4&=(B_{12},-B_{11},a_1-a_2),\\
j_5&=(-B_{33},a_3-a_1,B_{13}),\\
j_6&=(a_2-a_3,B_{23},-B_{22}).
\end{aligned}
\tag{8}
\]

These give all six entries of the symmetric \(B\) and the two independent
diagonal differences of \(A\).  The remaining charge readings are

\[
q_4=2C_{12}+A_{13},\qquad
q_5=2C_{13}+A_{32},\qquad
q_6=2C_{23}+A_{21},
\tag{9}
\]

so the other three entries of \(C\) follow.  Only the common diagonal value
of \(A\), corresponding to \(aI_6\), is undetermined.

Equivalently, applying this argument to a response difference with zero data
proves that the kernel is exactly \(\mathbb R I_6\).  The associated matrix has
rank 20, and the script exhibits a \(20\times20\) integer minor equal to 8.
Combined with (7), this proves the optimum real-profile count of six.

## 5. Seven separable real spatial profiles are necessary and sufficient

A separable spatial jet has

\[
k=(0,n),\qquad f=(e,b),\qquad n\times e=0,\quad n\cdot b=0.
\]

Its derivatives have \(E=en^{\mathsf T}\), \(M=bn^{\mathsf T}\), and its
source lies in the three-dimensional image of \(k\wedge\).  Recovering 20
observable response parameters therefore requires at least

\[
N_{\mathrm{separable,real}}\ge\lceil20/3\rceil=7.
\tag{10}
\]

The following design attains seven.  Here \(e_i\) again denotes a spatial unit
vector, not an elementary matrix.

| Profile | \(n\) | Electric coefficient \(e\) | Magnetic coefficient \(b\) |
|---:|---|---|---|
| 1 | \(e_1\) | \(e_1\) | \(0\) |
| 2 | \(e_2\) | \(e_2\) | \(0\) |
| 3 | \(e_3\) | \(e_3\) | \(0\) |
| 4 | \(e_1+e_2\) | \(e_1+e_2\) | \(e_3\) |
| 5 | \(e_1+e_3\) | \(e_1+e_3\) | \(e_2\) |
| 6 | \(e_2+e_3\) | \(e_2+e_3\) | \(e_1\) |
| 7 | \(e_1-e_2\) | \(0\) | \(e_1+e_2\) |

To prove injectivity modulo identity, set all seven responses to zero.
Profiles 1–3 make \(A\) diagonal.  The first six charge readings then force
\(C=0\).  The currents of profiles 4–6 give

\[
B=\begin{pmatrix}0&x&y\\x&0&z\\y&z&0\end{pmatrix},
\qquad A=aI_3+\operatorname{diag}(z,y,x).
\tag{11}
\]

For profile 7 the source becomes

\[
q_7=z-y,\qquad j_7=(y+z,y+z,-2x).
\tag{12}
\]

Thus \(x=y=z=0\), \(B=C=0\), and \(K=aI_6\).  The exact design has rank 20
and a \(20\times20\) integer minor equal to \(-32\).  This proves (10) is sharp.

## 6. Conditioning in the actual constitutive Frobenius norm

Counting independent entries is not sufficient when quoting a singular value.
For (2),

\[
\|K\|_F^2=2\|A\|_F^2+\|B\|_F^2+\|C\|_F^2.
\tag{13}
\]

Off-diagonal symmetric entries also occur twice.  The script accounts for
these multiplicities by converting an integer parameter basis to a
Frobenius-orthonormal basis before computing singular values.

For the six-profile design, the exact Gram characteristic polynomial in that
norm is

\[
\begin{aligned}
\chi_6(\lambda)=\frac1{2048}\,&
\lambda(\lambda-1)^3(2\lambda-3)^2\\
&\times(4\lambda^2-6\lambda+1)^3
(2\lambda^3-9\lambda^2+10\lambda-2)^3.
\end{aligned}
\tag{14}
\]

The smallest positive eigenvalue is

\[
\lambda_{\min}^{+}=\frac{3-\sqrt5}{4}.
\]

The largest is the largest real root \(\lambda_*\) of
\(2\lambda^3-9\lambda^2+10\lambda-2=0\).  The script checks the polynomial
exactly and isolates its three real roots in
\((1/4,1/3),(1,2),(2,3)\), confirming which factors supply the extrema.
Consequently,

\[
\sigma_{\min}=0.437016024449,\quad
\sigma_{\max}=1.699773090483,\quad
\kappa=3.889498314453.
\tag{15}
\]

Least squares on the trace-free wedge-self-adjoint parameter space satisfies
the sharp source-noise bound

\[
\boxed{
\|\widehat K-\bar K\|_F
\le\sqrt{3+\sqrt5}\,\|n\|_2
=2.288245611271\,\|n\|_2.}
\tag{16}
\]

The seven-profile separable design has
\(\sigma_{\min}=0.277053594938\),
\(\sigma_{\max}=2.883439508470\), and \(\kappa=10.407515228636\).
These numbers use the raw amplitudes in the tables and a fixed normalization of
field derivatives, current, and admittance.  They are observer-coordinate
statements, not Lorentz invariants or fixed-energy experimental optima.

The perturbation theorem in
[source-tomography.md](source-tomography.md) applies on this restricted parameter
space as well.  With actual design \(A\), measured design \(A+E\),
\(\|E\|\le\epsilon<\sigma_{\min}(A)\), material-gradient nuisance \(r\), and
source error \(n\), it gives

\[
\|\widehat K-\bar K\|_F\le
\frac{\epsilon\|\bar K\|_F+\|r\|+\|n\|}
{\sigma_{\min}(A)-\epsilon}.
\tag{17}
\]

This estimates the true response only if the wedge-self-adjoint model is
correct.  Fitting the wrong restricted model is not cured by a small numerical
condition number.

## 7. Exact local fields at DC and at a full phasor node

For any \(E=E^{\mathsf T}\) and \(\operatorname{tr}M=0\), the static fields
\(e=Ex\), \(b=Mx\) are closed.  They have a node at the origin and exactly the
desired spatial derivatives.

At a nonzero frequency, those two linear spatial expressions alone generally
fail Faraday's equation away from the origin.  A quadratic correction provides
an exact local extension.  Let \(\nu=\omega/c\), and take a one-form potential

\[
\mathcal A(x^0,x)=e^{-i\nu x^0}
\left[a_0(x)\,dx^0+a(x)\cdot dx\right],
\]

where

\[
a_0(x)=-\tfrac12x^{\mathsf T}Ex,
\qquad
a(x)=-\tfrac13x\times(Mx).
\tag{18}
\]

The two-form \(F=d\mathcal A\) has phasor coefficients

\[
\boxed{
\widehat b=Mx,\qquad
\widehat e=Ex+\frac{i\nu}{3}x\times(Mx).}
\tag{19}
\]

Indeed, \(\nabla\times a=Mx\),
\(\nabla\times\widehat e=-i\nu\widehat b\), and
\(\nabla\cdot\widehat b=0\).  At the origin,

\[
\widehat F=0,\quad \partial_0F=0,\quad
\partial_i\widehat e=E_{:i},\quad
\partial_i\widehat b=M_{:i}.
\]

Thus the designs are compatible with full phasor nodes, unlike the temporal-jet
protocols needed for an unrestricted response.  The script verifies these
potential and closure identities symbolically for arbitrary symmetric \(E\)
and arbitrary trace-free \(M\).  Spatial cutoffs of the potential, equal to one
near the origin, preserve the local jets and exact closure.

The source \(\mathcal J=d(KF)\) is automatically conserved, distributionally
when only \(C^1\) regularity is assumed.  As before, this constructs compatible
sources that depend on \(K\); it does not prove that chosen boundary drives
produce the desired fields in an unknown material.  Reconstruction uses the
actual measured jets and independently calibrated sources.

### Three phasor preparations for a response known real

At a nonzero frequency, for a stationary real response, place two real profiles
in independent phase quadratures:

\[
\widehat P^{(1)}=P_1+iP_2,\quad
\widehat P^{(2)}=P_3+iP_4,\quad
\widehat P^{(3)}=P_5+iP_6.
\tag{20}
\]

The real and imaginary parts of each measured source reproduce the two
original data sets.  Realifying these three complex source maps gives exactly
the six-profile real Gram matrix, so (15)–(16) hold with the corresponding
two-quadrature noise norm.  There are six real \(C\) parameters and only two
real charge readings per complex preparation; at least three preparations are
necessary.  Therefore three is optimal in this explicitly coherent measurement
model.

The reduction changes the counting of preparations, not the amount of
independent real information acquired.  Calibrated phase access and the prior
that \(K\) is real are essential.  If \(K\) is complex, taking real and imaginary
parts mixes its real and imaginary coefficients and no longer separates the
two original inverse problems.

### A dispersive, stationary frequency-domain response

For a spatially local stationary response
\(\widehat H=K_\omega(x)\widehat F\), the same spatial-node algebra is valid at
one fixed frequency even when \(K_\omega\) is complex and frequency dependent.
The full phasor node makes \(\widehat H=0\) and eliminates spatial coefficient
gradients there.  Assuming the complex transpose symmetry (1), six complex
profiles reconstruct its 20 complex observable parameters.  The six-complex-
parameter \(C\) block still supplies only one complex charge equation per
profile, so six is minimal.

This statement uses a frequency-domain constitutive model with spatial
locality and stationarity.  It does not replace a temporally dispersive response
by an instantaneous real matrix or reconstruct its full memory kernel from
one frequency.  A time-dependent material requires a separate frequency-mixing
analysis.

## 8. The data cannot certify the symmetry prior

There is a concrete adversarial obstruction.  For any scalar \(r\) and skew
matrix \(L^{\mathsf T}=-L\), define

\[
\Delta K=\begin{pmatrix}rI_3&0\\L&-rI_3\end{pmatrix}.
\tag{21}
\]

This is a four-dimensional family of pure wedge-antisymmetric responses.
Nevertheless every closed spatial jet annihilates it:

\[
q=\operatorname{tr}(LE)-r\operatorname{tr}M=0,
\qquad j=-r\mathcal C(E)=0.
\tag{22}
\]

Thus \(K\) and \(K+\Delta K\) have identical data for **all** spatial nodal
profiles, even if \(K\) is wedge self-adjoint and the second response is not.
The script checks all four invisible directions against a basis of all 14
closed spatial jets.  It also verifies the unrestricted rank 31 and the
restricted rank 20 exactly.

Successful reconstruction from the six profiles therefore identifies the
response **conditional on** (1).  These data cannot establish the absence of
all skewon components.  Independent material information or temporal-jet
measurements are needed to test the four excluded invisible directions.

For a varying response, the nodal protocol also leaves an arbitrary scalar
function times \(I_6\).  Non-nodal measurements can detect its gradient, as
described in the preceding campaign; the symmetry restriction does not remove
that axion ambiguity.

## 9. What this adds to the campaign

The obstruction to five profiles is a useful lesson in inverse problems:
parameter counts must respect which output channel carries which unknown.
Wedge symmetry changes the identifiable response class enough to make spatial
nodes sufficient, but the charge-only block sets the true minimum.  The explicit
six- and seven-profile constructions show how to turn that structural analysis
into a reconstruction with a checked error constant.

The constitutive decomposition and the use of geometric algebra for
six-dimensional response matrices are established [1–3].  The finite protocols,
counts, and constants here have been independently derived and exactly checked
within this campaign.  The literature check does not establish their novelty.

### Primary references

1. F. W. Hehl and Y. N. Obukhov, *Linear media in classical electrodynamics and
   the Post constraint*, Physics Letters A **334** (2005), 249–259.
   [arXiv:physics/0411038](https://arxiv.org/abs/physics/0411038),
   [DOI:10.1016/j.physleta.2004.11.038](https://doi.org/10.1016/j.physleta.2004.11.038).
2. F. W. Hehl, Y. N. Obukhov, G. F. Rubilar, and M. Blagojević, *On the theory
   of the skewon field: From electrodynamics to gravity*, Physics Letters A
   **347** (2005), 14–24.
   [arXiv:gr-qc/0506042](https://arxiv.org/abs/gr-qc/0506042),
   [DOI:10.1016/j.physleta.2005.06.033](https://doi.org/10.1016/j.physleta.2005.06.033).
3. A. Dargys, *Constitutive relations for electromagnetic field in a form of
   \(6\times6\) matrices derived from the geometric algebra* (2016).
   [arXiv:1609.04261](https://arxiv.org/abs/1609.04261).
