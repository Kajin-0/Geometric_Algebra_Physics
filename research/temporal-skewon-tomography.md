# What temporal data reveal at an electromagnetic node

**Checkpoint 9; 2026-12-13.** Exact pointwise results for a real local
instantaneous constitutive response. The finite designs and norm optima below
are derived and checked in this campaign; publication priority is unresolved.
The companion [verification script](check_temporal_skewon.py) checks the
closed-jet source formula, determinants, ranks, spectra, reconstruction and
field realizations.

## 1. Which material information was missing?

The spatial tomography note proved that all closed spatial first jets together
have rank 31 on the 36-dimensional constitutive operator. Their five-dimensional
kernel is the scalar identity plus the four-dimensional family

\[
\Delta K(r,\ell)=
\begin{pmatrix}
rI_3&0\\
[\ell]_\times&-rI_3
\end{pmatrix},
\qquad [\ell]_\times x=\ell\times x.
\tag{1}
\]

These four directions are wedge antisymmetric, or pure skewon. The present
question is precise: **after spatial data have fixed a response modulo this
kernel, how many additional local time-dependent measurements resolve the four
remaining directions?**

One general real temporal jet suffices. One separable jet cannot suffice; two
separable jets suffice. The distinction is controlled by a geometric scalar:

\[
\boxed{
(\partial_0F)\wedge(\partial_0F)\ne0.
}
\tag{2}
\]

The field itself is zero at the event. Its time derivative must be nonsimple.
Thus the useful operation is not merely to introduce time dependence; it is
to arrange a specific geometry of the field's first temporal change.

The premise matters. Six spatial probes designed under a wedge-self-adjoint
prior determine only 20 parameters, not the full rank-31 spatial quotient.
Adding the one probe below to those six does not, by itself, certify an
unrestricted constitutive operator. Either sufficient unrestricted spatial
data or another justification of the already determined sector is required.

## 2. The full closed first jet

Use the conventions of the spatial note:

\[
f=(e,b),\quad
(dx^{01},dx^{02},dx^{03},dx^{23},dx^{31},dx^{12}),\quad
x^0=ct,\quad e=\mathbf E,\quad b=-c\mathbf B.
\]

At the event set \(F=0\), and define

\[
u=\partial_0 e,\quad v=\partial_0 b,\quad
\partial_i e=E_{:i},\quad \partial_i b=M_{:i}.
\]

For a matrix \(X\), write

\[
\mathcal C(X)=(X_{32}-X_{23},X_{13}-X_{31},X_{21}-X_{12}).
\]

The homogeneous Maxwell equation \(dF=0\) is exactly

\[
\boxed{v=\mathcal C(E),\qquad \operatorname{tr}M=0.}
\tag{3}
\]

There is no restriction on \(u\). The closed-jet space has dimension
\(9+8+3=20\). A spatial jet is the subcase \(u=v=0\), for which \(E\) is
symmetric.

Write a general constitutive operator as

\[
K=\begin{pmatrix}A&B\\C&D\end{pmatrix}.
\]

The four ordered source-three-form coefficients in
\((dx^{123},dx^{023},dx^{031},dx^{012})\) obey

\[
\boxed{
q=\operatorname{tr}(CE+DM),\qquad
j=Cu+Dv-\mathcal C(AE+BM).
}
\tag{4}
\]

These are the fixed signed three-form coordinates of the campaign. A
translation to physical charge and three-current must retain the corresponding
orientation and sign convention. Their Euclidean norm is the convention used
for all noise statements below.

For a varying \(C^1\) instantaneous law, terms involving any spacetime
derivative of \(K\) are multiplied by \(F=0\), so (4) remains exact at the
event. This cancellation does not follow for an unrestricted temporal-memory
law merely from the field vanishing at one instant.

## 3. The four hidden directions reduce to one elementary map

Subtract the response predicted by the representative already fixed by
spatial data. Substitution of (1) into (4), using (3), gives

\[
\boxed{
q=-\ell\cdot v,\qquad
j=\ell\times u-2rv.
}
\tag{5}
\]

The two appearances of \(r\) have the same sign. One comes from the
time derivative of the magnetic excitation, the other from the curl of the
electric excitation. Omitting either would give a wrong factor of two.

As a \(4\times4\) matrix on \((r,\ell_1,\ell_2,\ell_3)\), the map is

\[
T(u,v)=
\begin{pmatrix}
0&-v^{\mathsf T}\\
-2v&-[u]_\times
\end{pmatrix},
\qquad
\boxed{\det T=-2(u\cdot v)^2.}
\tag{6}
\]

Consequently one profile reconstructs all four hidden parameters if and only if
\(s=u\cdot v\ne0\). The explicit inverse is

\[
\boxed{
r=-\frac{u\cdot j}{2s},\qquad
\ell=\frac{v\times j-qu}{s}.
}
\tag{7}
\]

The first identity follows by dotting the current with \(u\). For the second,
take \(j\times v\) and use
\((\ell\times u)\times v=u(\ell\cdot v)-\ell(u\cdot v)\).

If \(s=0\) and at least one of \(u,v\) is nonzero, the map has rank exactly
two, not three. One way to see the even rank is to replace \(2r\) by a new
first coordinate and reverse the sign of the scalar output. The resulting
matrix is real antisymmetric:

\[
\begin{pmatrix}0&v^{\mathsf T}\\-v&-[u]_\times\end{pmatrix}.
\]

Its determinant vanishes when \(s=0\); any nonzero entry gives rank at least
two, and antisymmetric rank is even. The all-zero derivative has rank zero.

### The invariant meaning of the determinant

With the fixed orientation,

\[
\partial_0F\wedge\partial_0F
=2(u\cdot v)\,dx^{0123}.
\tag{8}
\]

Hence (6) tests whether the temporal derivative is a simple two-form. In
geometric algebra it tests the pseudoscalar part of the square of the temporal
derivative bivector. The chosen time direction belongs to the observer and
the experiment; for that chosen derivative, the wedge-square criterion is
coordinate independent.

Because \(b=-c\mathbf B\) and \(x^0=ct\),
\(u\cdot v=-(1/c)\dot{\mathbf E}\cdot\dot{\mathbf B}\). The sign has no
effect on identifiability. Parallel nonzero electric and magnetic slopes
provide an especially simple informative geometry.

## 4. One explicit optimal profile

Set

\[
u=v=e_3.
\]

Equation (5) becomes

\[
\boxed{
q=-\ell_3,\qquad
j=(\ell_2,-\ell_1,-2r).
}
\tag{9}
\]

Every hidden parameter occupies its own measured output. The closed affine
field

\[
e(\tau,x)=\tau u+\tfrac12v\times x,\qquad
b(\tau,x)=\tau v,\qquad \tau=x^0,
\tag{10}
\]

has exactly these derivatives and a full field node at the origin. Closure
is exact throughout its domain: \(\partial_0b=v=\nabla\times e\) and
\(\nabla\cdot b=0\).

This proves compatibility, not an unknown-independent boundary-control
theorem. For an arbitrary material the conserved source required by this
chosen field is \(d(KF)\), which depends on \(K\). Actual reconstruction must
use the fields that the controlled experiment realizes. A separate Cauchy-data
construction supplies a restricted control result near a specified reference
medium.

## 5. Sharp conditioning in the actual constitutive norm

The physical parameter norm used here is the six-by-six Frobenius norm:

\[
\boxed{\|\Delta K\|_F^2=6r^2+2|\ell|^2.}
\tag{11}
\]

Thus an orthonormal parameter vector is
\((\sqrt6r,\sqrt2\ell)\). Let \(\widetilde T\) denote (6) in those
coordinates.

For \(u=v=e_3\), the singular values are

\[
\boxed{
\sigma=\left\{\sqrt{\frac23},
\frac1{\sqrt2},\frac1{\sqrt2},\frac1{\sqrt2}\right\},
\qquad \kappa_2=\frac2{\sqrt3}.
}
\tag{12}
\]

The absolute source-noise coefficient is \(\sqrt2\) at this raw amplitude.
For exact field derivatives and source residual error \(\eta\),

\[
\|\widehat{\Delta K}-\Delta K\|_F
\le\sqrt2\,\|\eta\|_2.
\tag{13}
\]

It is sharp: noise along a least singular output direction attains equality.

### The global condition-number optimum

No informative single temporal profile has a condition number below
\(2/\sqrt3\), even if \(u\) and \(v\) are not parallel.

Indeed, the unit \(r\) coordinate has output norm
\(\sqrt{2/3}|v|\). A unit \(\ell\) coordinate directed along \(u\) has output
norm \(|u\cdot v|/(\sqrt2|u|)\). Therefore

\[
\boxed{
\kappa_2(\widetilde T)
\ge\frac{2}{\sqrt3|\cos\theta|}
\ge\frac2{\sqrt3},
}
\tag{14}
\]

where \(\theta\) is the angle between \(u\) and \(v\).

For parallel vectors, the singular values are
\(\sqrt{2/3}|v|\), \(|v|/\sqrt2\), and \(|u|/\sqrt2\) twice. All choices

\[
|v|\le |u|\le\frac2{\sqrt3}|v|
\tag{15}
\]

attain the minimum condition number. The symmetric choice \(u=v\) also has
the optimal absolute noise resistance under the derivative budget below.

### Exact spectrum for arbitrary slopes

Let \(a=|u|^2\), \(b=|v|^2\), and \(s=u\cdot v\). The Gram characteristic
polynomial factors as

\[
\boxed{
\det(\lambda I-\widetilde T^{\mathsf T}\widetilde T)
=
\left[\lambda^2-\left(\frac a2+\frac{2b}3\right)\lambda
+\frac{s^2}3\right]
\left[\lambda^2-\frac{a+b}{2}\lambda+\frac{s^2}4\right].
}
\tag{16}
\]

To derive it, rotate \(v\) to the third axis and put \(u\) in the first-third
plane. The Gram matrix then splits into two \(2\times2\) blocks. This formula
quantifies the loss of stability as the temporal derivative approaches the
simple-form cone \(s=0\).

## 6. A sharp budget for the full first derivative

Counting only the temporal slopes would ignore the spatial curl that closure
requires. In the chosen inertial coordinates define the full derivative budget

\[
\mathcal J^2
=|u|^2+|v|^2+\|E\|_F^2+\|M\|_F^2.
\tag{17}
\]

It is an observer-dependent Euclidean norm with all derivatives taken with
respect to length coordinates \(x^\mu\). It is not an electromagnetic energy
budget or a Lorentz-invariant norm.

Closure fixes the antisymmetric part of \(E\) to
\(\tfrac12[v]_\times\). Therefore

\[
\mathcal J^2\ge |u|^2+\frac32|v|^2.
\tag{18}
\]

For any \(u,v\), two parameter choices give

\[
\sigma_{\min}^2(\widetilde T)
\le\frac12\min\{|u|^2,|v|^2\}.
\tag{19}
\]

Taking a unit \(\ell\) parallel to \(u\) gives the bound by \(|v|^2/2\);
taking a unit \(\ell\) perpendicular to \(v\) gives the bound by
\(|u|^2/2\). Cases with \(u=0\) are already singular. Equations (18)–(19) imply

\[
\boxed{
\sigma_{\min}(\widetilde T)\le\frac{\mathcal J}{\sqrt5}.
}
\tag{20}
\]

Equality is attained by (10) with \(u=v\), \(E=\tfrac12[v]_\times\),
and \(M=0\). The sharp best source-noise coefficient at a fixed full-jet budget
is consequently \(\sqrt5/\mathcal J\).

### A source-free vacuum version

For the normalized vacuum operator
\[
S=\begin{pmatrix}0&I\\-I&0\end{pmatrix},
\]
the additional equation \(d(SF)=0\) requires
\(\mathcal C(M)=-u\) and \(\operatorname{tr}E=0\). Consequently

\[
\mathcal J^2\ge\frac32(|u|^2+|v|^2).
\]

The sharp optimum in this smaller jet class is

\[
\boxed{\sigma_{\min}\le\frac{\mathcal J}{\sqrt6}.}
\tag{21}
\]

It is attained by the exact affine vacuum field

\[
e=\tau u+\tfrac12v\times x,\qquad
b=\tau v-\tfrac12u\times x,\qquad u=v.
\tag{22}
\]

Both Maxwell equations hold, and the calibrated source is zero. This does not
identify a fully unknown admittance scale from source-free data: it resolves
the particular four-dimensional ambiguity left after the stated spatial
reconstruction. The normalized vacuum scale, for example, is outside that
four-dimensional family.

## 7. Two separable temporal profiles, or one coherent sum

A separable closed jet has
\(\partial_\mu F=k_\mu f\) with \(k\wedge f=0\). If \(k_0\ne0\), its
temporal derivative is \(k_0f\), and closure makes \(f=k\wedge a\) simple.
Equivalently,

\[
u\cdot v=0.
\]

If \(k_0=0\), both temporal slopes vanish. A single separable jet therefore
has rank at most two on the hidden family. At least two are required.

Two counterpropagating null profiles attain the bound:

\[
k_+=(1,e_3),\quad f_+=(e_1,e_2),\qquad
k_-=(1,-e_3),\quad f_-=(e_2,e_1).
\tag{23}
\]

Each is a vacuum polarization. Their temporal slopes are
\((u_+,v_+)=(e_1,e_2)\) and
\((u_-,v_-)=(e_2,e_1)\). The useful measured components are

\[
q_+=-\ell_2,\quad (j_+)_2=\ell_3-2r,
\qquad
q_-=-\ell_1,\quad (j_-)_1=-\ell_3-2r.
\tag{24}
\]

They explicitly reconstruct the four parameters. In the norm (11), the
eight-row joint Gram matrix is
\(\operatorname{diag}(4/3,1,1,1)\). Its rank is four,
\(\sigma_{\min}=1\), and \(\kappa_2=2/\sqrt3\).

Their coherent sum is one nonseparable field whose slopes are
\(u=v=e_1+e_2\). On the hidden parameter space its four-row Gram matrix is
the same \(\operatorname{diag}(4/3,1,1,1)\). Separately, the two rank-two
maps use complementary information; the coherent sum preserves it.

### A monochromatic instantaneous node is different from a phasor node

For any nonzero \(\nu\), the exact real vacuum field

\[
F(\tau,x)=
f_+\sin[\nu(\tau+x^3)]
+f_-\sin[\nu(\tau-x^3)]
\tag{25}
\]

vanishes at the origin while
\[
u=v=\nu(e_1+e_2).
\]
It is informative by (6). Thus time-dependent access need not mean broadband
illumination. A real instantaneous zero crossing can suffice for the
instantaneous constitutive model.

By contrast a full complex phasor node
\(\widehat F(x_0)=0\) forces \(\partial_0F(x_0,t)=0\) for all times. It has
no temporal information of this kind. The rank-31 obstruction for full phasor
nodes remains correct.

A stationary constitutive matrix that is known real at one frequency
throughout a spatial neighborhood also gives the same instantaneous algebra
for monochromatic steady-state fields, even if it varies with frequency.
An unknown complex response mixes phase quadratures; zero instantaneous
field does not imply zero excitation. Reality only at the measurement point
does not remove unknown spatial gradients of the imaginary part. Those models
need additional parameters and data.

## 8. Errors and the scope of a model test

All preceding source-noise constants treat the measured derivative profile as
exact. With actual matrix \(\widetilde T\), derivative-induced error
\(\Delta T\), \(\|\Delta T\|\le\epsilon<\sigma_{\min}(\widetilde T)\), and
source-residual error \(\eta\), least squares gives

\[
\boxed{
\|\widehat{\Delta K}-\Delta K\|_F
\le
\frac{\|\eta\|+\epsilon\|\Delta K\|_F}
{\sigma_{\min}(\widetilde T)-\epsilon}.
}
\tag{26}
\]

The residual error includes uncertainty in the already reconstructed spatial
representative. If the measured slopes have errors \(\delta u,\delta v\), the
Frobenius norm of the perturbation matrix gives the sufficient bound
\[
\|\Delta T\|\le
\sqrt{|\delta u|^2+\tfrac76|\delta v|^2}.
\tag{27}
\]
An imperfect field node additionally leaves a material-gradient term and
requires a corresponding bound; a very small fitting residual alone does not
certify the underlying model.

The result tests four specified local constitutive directions. It does not
equate wedge symmetry with arbitrary definitions of reciprocity, nor presume
that a passive memoryless material realizes arbitrary skewon parameters.
Material memory, nonlocality, nonlinear response and changing experimental
conditions are separate physical hypotheses. Interpreting a residual as a
nonzero skewon requires controlling those alternatives. Under the stated
instantaneous assumptions, a residual exceeding justified measurement-error
bounds rejects the skewon-free instantaneous model.

## 9. Verification and conceptual conclusion

The script verifies:

- The full source formula from the exterior-product matrices.
- Closure and the determinant for arbitrary symbolic slopes.
- The inverse (7), exact rank-two degeneracy, and the Gram polynomial.
- The one-profile and two-separable-profile ranks and exact singular values.
- Both budget-saturating affine fields and the monochromatic vacuum example.
- Rank 31 for all spatial jets and rank 35 after adding one informative
  temporal jet, with only the scalar identity left in the kernel.

The structural result is the equivalence
\[
\boxed{
\text{one-profile recovery of the four spatially hidden skewons}
\iff
(\partial_0F)\wedge(\partial_0F)\ne0.
}
\]
It turns a constitutive identifiability question into a geometric property of
the measured field derivative. The condition, the optimal slope geometry and
the exceptional simple-form cone all follow from the same four-by-four map.
