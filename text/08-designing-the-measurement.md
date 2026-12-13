# 8. Design fields without knowing the material

**Optional application study: designing material measurements.** Start with §§8.1–8.3 for the exact sphere example and the distinction between material shape and scale. Optimization and inhomogeneous reconstruction are advanced branches. See the [concept map](../CONCEPT_MAP.md).

Chapter 7 asked which local electromagnetic data determine a constitutive law.
The answer depended on field profiles that the measurements actually realize.
We now reverse the order: specify the sources and boundary controls first,
solve the forward problem, and see whether the resulting fields carry enough
information about the unknown material.

A sphere filled with an anisotropic dielectric gives an unusually transparent
example. Six prescribed voltage patterns and one fixed, calibrated charge
distribution determine its six permittivity components. The field node follows
from the solution; we do not need to know the tensor to place it. In this
homogeneous example, one scalar internal reading per voltage pattern suffices.

The calculation begins with elementary electrostatics and leads to a uniform
conditioning theorem, a way to create virtual nodes from measured fields, and
a precise extension to nearby inhomogeneous materials. The complete notes
retain the more general bivector reconstruction questions.

## 8.1 What is controlled, and what is unknown?

Let \(B_R\) be a ball of known radius \(R\). Inside it,

$$\mathbf D=\varepsilon\mathbf E,\qquad \mathbf E=-\nabla\phi,$$

where the unknown \(\varepsilon\) is a constant, real, symmetric, positive
definite \(3\times3\) tensor. It has six independent entries. Positive
definiteness makes the electrostatic Dirichlet problem unique.

We assume a prescribed, spatially uniform free-charge density \(\rho\),
calibrated independently of \(\varepsilon\), and a controllable boundary
potential. The field equation is

$$\nabla\cdot(\varepsilon\nabla\phi)=-\rho.$$

For a known symmetric matrix \(Q\), impose

$$\phi\big|_{|x|=R}=\frac12x^TQx.$$

These are the experimental inputs. The unknown tensor does not enter their
specification. A fixed voltage reference sets the potential gauge.

The idealization includes control of the bulk free charge and access to an
internal potential or field reading. Boundary voltage control alone does not
establish a known bulk charge. Sensor disturbance, electrode discretization
and charge mobility require a separate apparatus model.

We use potential notation here because voltage is the controlled quantity.
The question came from treating the electromagnetic response as an operator
on field geometry; its electrostatic restriction is especially easy to solve.

## 8.2 Solve the forward problem exactly

Try a correction that vanishes on the sphere:

$$\phi(x)=\frac12x^TQx+\frac c2(R^2-|x|^2).$$

Its Hessian is

$$H:=\nabla^2\phi=Q-cI_3.$$

Since \(\varepsilon\) is constant, Gauss's law reduces to

$$\varepsilon:H=-\rho,$$

where \(A:B=\operatorname{tr}(A^TB)\). Thus

$$\boxed{c=\frac{\varepsilon:Q+\rho}{\operatorname{tr}\varepsilon}.}$$

The unique solution is therefore

$$\boxed{
\phi(x)=\frac12x^TQx+
\frac{\varepsilon:Q+\rho}{2\operatorname{tr}\varepsilon}
(R^2-|x|^2).
}$$

This simple correction solves the anisotropic equation for every positive
definite tensor, even when its principal axes are unknown. The geometry of the
ball matters: \(R^2-|x|^2\) vanishes on its boundary, and the anisotropic
Laplacian of \(|x|^2\) gives \(2\operatorname{tr}\varepsilon\).

The electric field is

$$\mathbf E(x)=-(Q-cI_3)x,$$

so

$$\boxed{\mathbf E(0)=0\quad\text{for every admissible }\varepsilon.}$$

We choose the preparation with zero magnetic field and no independent static
magnetic background. Consequently
the center is a full electromagnetic field node, produced by controls fixed
before the material is known.

### A scalar reading is enough for each pattern

All dependence on the unknown tensor in this entire internal field is through
the one scalar \(c\). It can be measured in several equivalent ways:

$$\boxed{c=\frac{2\phi(0)}{R^2}.}$$

Alternatively, at one fixed interior point \(x=he_1\), with \(0<h<R\),

$$\boxed{c=Q_{11}+\frac{E_1(he_1)}h.}$$

Thus the homogeneous reconstruction does not require an inaccessible exact
derivative at a point. It can use one central potential reading, with the
boundary voltage reference fixed, or one field-component reading at a known
interior location for each preparation.

The corresponding readout errors transfer as
\(\delta c=2\delta\phi/R^2\) or \(\delta c=\delta E_1/h\), when geometry and
controls are exact. These equalities rely on the homogeneous quadratic
solution and do not apply unchanged to an inhomogeneous medium.

## 8.3 Separate material shape from material scale

Write

$$t=\operatorname{tr}\varepsilon,\qquad
\frac\varepsilon t=\frac{I_3}{3}+Z,\qquad \operatorname{tr}Z=0.$$

The trace-free symmetric tensor \(Z\) contains five parameters describing
the material's directional response. The positive scalar \(t\) sets its
overall scale.

If \(\rho=0\), replacing \(\varepsilon\) by \(a\varepsilon\), \(a>0\), leaves
the whole Dirichlet solution unchanged. Source-free potential measurements
cannot determine that overall scale. A known nonzero charge breaks this
scaling freedom.

For a simple construction, choose a Frobenius-orthonormal basis
\(B_1,\ldots,B_5\) of trace-free symmetric matrices. With a known voltage-curvature
scale \(q>0\), five source-free controls \(Q_a=qB_a\) give

$$\frac{c_a}{q}=Z:B_a.$$

A grounded control \(Q_0=0\) with known charge \(\rho_0>0\) gives

$$c_0=\frac{\rho_0}{t}.$$

These six readings reconstruct

$$\varepsilon=
\frac{\rho_0}{c_0}
\left(\frac{I_3}{3}+\sum_{a=1}^5\frac{c_a}{q}B_a\right).$$

The next construction uses the same charge distribution for all six runs
and treats the parameter directions symmetrically.

## 8.4 Six balanced voltage patterns

The space of trace-free symmetric \(3\times3\) tensors is five-dimensional.
Choose six tensors \(V_1,\ldots,V_6\) forming a regular simplex in that space:

$$\sum_{s=1}^6V_s=0,\qquad
V_s:V_r=6\delta_{sr}-1.$$

This is the higher-dimensional counterpart of three equally spaced triangle
vertices in a plane, or four tetrahedral vertices in three dimensions. The
complete proof note gives an explicit construction in an orthonormal tensor
basis.

Use the six fixed boundary matrices

$$Q_s=qV_s,$$

with the same known \(\rho>0\) in every run. Set

$$\gamma=\frac\rho q,\qquad
\beta=\frac\gamma t,\qquad y_s=\frac{c_s}{q}.$$

The measured relation becomes

$$\boxed{y_s=V_s:Z+\beta.}$$

The simplex identities immediately invert it:

$$\boxed{
\beta=\frac16\sum_{s=1}^6y_s,\qquad
Z=\frac16\sum_{s=1}^6y_sV_s,
}$$

followed by

$$\boxed{\varepsilon=\frac\gamma\beta\left(\frac{I_3}{3}+Z\right).}$$

**The mean reading determines the scale; the deviations from the mean
determine the directional response.** Individual readings can have either
sign, but their mean is positive because \(\beta=\rho/(qt)>0\).

In an orthonormal basis for \((Z,\beta)\), the six-by-six measurement matrix
\(D\) satisfies

$$D^TD=6I_6.$$

The normalized parameter map therefore has condition number one. For errors
\(\delta c\) in the six scalar readings,

$$\boxed{
\|\delta Z\|_F^2+|\delta\beta|^2
=\frac{\|\delta c\|_2^2}{6q^2}.
}$$

Converting \((Z,\beta)\) into the dimensional tensor \(\varepsilon\) introduces
additional conditioning. The normalized statement alone does not certify
condition number one for that physical inverse.

### Why six is the minimum in this family

For any quadratic boundary pattern with uniform known charge, the entire
internal field supplies just the scalar \(c_s\). A measured value imposes the
linear constraint

$$\varepsilon:(Q_s-c_sI_3)=-\rho_s.$$

With fewer than six such constraints there is a nonzero symmetric tensor
\(N\) orthogonal to all measured \(Q_s-c_sI_3\). For sufficiently small
\(\delta\), the tensor \(\varepsilon+\delta N\) remains positive definite
and reproduces the same fields and charges in every run. Thus six is minimal
within this control/readout family.

The phrase "within this family" is essential. Higher-degree patterns,
multiple spatial observations of a nonquadratic field, or boundary flux data
can carry more information per preparation.

## 8.5 A uniform guarantee before the material is known

Suppose independent information gives the class bounds

$$mI_3\leq\varepsilon\leq MI_3,\qquad 0<m\leq M,$$

and define the allowed contrast \(\chi=M/m\).

Choose the source-to-voltage scale before performing any measurement:

$$\boxed{\frac\rho q=\sqrt{3mM}.}$$

Let \(A\) be the actual six-row matrix that maps a symmetric tensor \(L\)
to the six contractions \(L:H_s\), using Frobenius-orthonormal tensor
coordinates. The fields produced by the specified controls satisfy

$$\boxed{
\kappa_2(A)\leq\sqrt\chi,\qquad
\sigma_{\min}(A)\geq\frac{\sqrt6q}{\sqrt\chi}.
}$$

The same condition number governs the differential of the physical tensor
inverse from the orthonormal normalized parameters. The common scale above
is minimax within the stated simplex family: no other fixed value of
\(\rho/q\) improves the worst-case condition number over all tensors in the
class.

| A priori permittivity contrast \(M/m\) | Guaranteed condition-number ceiling |
|---:|---:|
| 1 | 1 |
| 4 | 2 |
| 10 | 3.1623 |
| 100 | 10 |

These are conditioning guarantees in the declared parameter and data norms.
Absolute sensor errors, the choice of \(q\), geometric calibration and charge
uncertainty still matter.

### Why the square root appears

The exact calculation gives

$$\kappa+\kappa^{-1}
=\frac{\sqrt3(\|\varepsilon\|_F^2+\gamma^2)}
{\gamma\operatorname{tr}\varepsilon}.$$

For every eigenvalue \(\ell_i\in[m,M]\),

$$\ell_i^2+mM\leq(m+M)\ell_i.$$

Summing over the three eigenvalues and substituting
\(\gamma^2=3mM\) gives

$$\kappa+\kappa^{-1}
\leq\sqrt\chi+\frac1{\sqrt\chi}.$$

Since \(\kappa\geq1\), the condition-number bound follows. Equality occurs
when every permittivity eigenvalue is one of the two endpoints \(m,M\).
The isotropic endpoint materials also prove the minimax lower bound.

A statement about all material orientations has reduced to an elementary
inequality for their eigenvalues. That is the benefit of selecting the
measurement geometry before expanding individual tensor components.

## 8.6 Finite noise and physical constraints

Write \(P=\varepsilon/t=I_3/3+Z\). For an unconstrained reconstruction with
\(|\delta\beta|<\beta\), the exact finite-error formula gives

$$\boxed{
\frac{\|\widehat\varepsilon-\varepsilon\|_F}{\|\varepsilon\|_F}
\leq
\frac{\|\delta Z\|_F/\|P\|_F+|\delta\beta|/\beta}
{1-|\delta\beta|/\beta}.
}$$

The denominator has a clear meaning: the positive mean signal is what fixes
the material scale. Noise comparable to that mean destroys a stable scale
estimate even though the normalized simplex is perfectly balanced.

When \(m,M\) are known, impose the same physical class on the reconstruction.
In normalized coordinates its admissible set is convex:

$$m\beta I_3\leq\gamma(I_3/3+Z)\leq M\beta I_3.$$

Orthogonally projecting the noisy normalized estimate onto this set, in the
Euclidean/Frobenius norm of \((\beta,Z)\), gives the global bound

$$\boxed{
\|\widehat\varepsilon-\varepsilon\|_F
\leq\frac{3M\sqrt\chi}{\sqrt6q}\|\delta c\|_2.
}$$

With six central potential readings, substitute
\(\|\delta c\|_2=2\|\delta\phi\|_2/R^2\). With six field-component readings
at the same distance \(h\), substitute
\(\|\delta c\|_2=\|\delta E\|_2/h\). These sensor-level bounds assume exact
controls, geometry and charge calibration. The companion note treats charge
uncertainty separately.

## 8.7 Create a node from measured responses

What if \(\varepsilon(x)\) varies, so the quadratic solution and its central
node no longer hold? The general electrostatic equation contains

$$\nabla\cdot(\varepsilon\nabla u)
=\varepsilon:\nabla^2u+(\nabla\cdot\varepsilon)\cdot\nabla u.$$

We want to remove the unknown coefficient-gradient term. Three reference
solutions can do this without requiring an exact node in each physical run.

Suppose source-free reference potentials \(v_1,v_2,v_3\) have independent
gradients at a chosen point \(x\). Let

$$G(x)=\begin{pmatrix}\nabla v_1(x)&\nabla v_2(x)&\nabla v_3(x)\end{pmatrix}.$$

For a measured sourced potential \(u_s\), choose

$$a_s(x)=G(x)^{-1}\nabla u_s(x).$$

Holding these coefficients fixed while differentiating with respect to a
separate field coordinate \(y\), form

$$u_s^{(x)}(y)=u_s(y)-\sum_{i=1}^3a_{s,i}(x)v_i(y).$$

At the chosen point, \(\nabla_yu_s^{(x)}(x)=0\). Its source remains the known
\(\rho\), because the reference solutions are source-free. The resulting
measured Hessian combination is

$$M_s(x)=\nabla^2u_s(x)-\sum_i a_{s,i}(x)\nabla^2v_i(x),$$

and obeys the exact local equation

$$\boxed{\varepsilon(x):M_s(x)=-\rho.}$$

Six independent \(M_s(x)\) determine the six entries of
\(\varepsilon(x)\). All quantities defining \(M_s\) come from actual
internal field data. This uses linear combinations of measured experiments;
it does not require physically rerunning every combination.

The coefficients must be frozen before taking derivatives. Differentiating
\(\sum_i a_{s,i}(y)v_i(y)\) instead would introduce extra terms and would
not give the displayed identity.

### Nine fixed-charge preparations give a controlled local extension

The three references can be obtained while leaving the same charge in place.
Use the six quadratic boundary voltages \(g_s\), all with the common \(\rho\),
and perform three additional runs with boundary voltages

$$g_1+Lx_i,\qquad i=1,2,3,$$

where \(L\ne0\) is a known reference field scale. Subtract the first
quadratic response and divide by \(L\). These three differences have zero
source and boundary values \(x_i\).

For every constant tensor, the reference solutions are exactly \(v_i=x_i\),
so \(G=I_3\). Their Hessians vanish, and the six \(M_s\) are the already
proved full-rank constant Hessians.

If \(\varepsilon(x)\) lies sufficiently close to a constant positive definite
tensor in \(C^{1,\alpha}\), \(0<\alpha<1\), elliptic regularity and continuous
dependence preserve both the reference-gradient basis and the six-Hessian
rank. Therefore these nine prescribed preparations reconstruct the variable
tensor from their internal field data throughout a fixed compact interior
region. The proof can also use global boundary regularity on the smooth ball.

This is a genuine control statement for a restricted neighborhood of material
laws: the voltages and common charge are specified independently of the
unknown coefficient. The present proof leaves the allowable coefficient-space
radius in terms of elliptic-estimate constants. The measured smallest singular
values give an a posteriori check of whether the acquired data support a
stable reconstruction.

The inhomogeneous extension needs internal field values and spatial
derivatives across the region. Six central scalar readings no longer contain
the required information.

### The same operation in the full bivector problem

For unrestricted Maxwell data with general spacetime first derivatives,
including temporal derivatives, put the measured six-component field values
into a matrix \(V\). Any constant combination in \(\ker V\) creates a
virtual full field node. Projecting the measured currents and field jets
onto this kernel eliminates the unknown material-gradient map.

If \(\operatorname{rank}V=r\), at least \(r+9\) raw real data sets are
needed for the unrestricted 35-parameter pointwise reconstruction. For
\(r=6\), fifteen are sufficient at the level of local compatible data. The
[virtual-node note](../research/virtual-nodal-data.md) proves this count,
gives a rank-59 joint certificate, and derives error bounds including imperfect
cancellation. It does not turn the unrestricted Maxwell construction into a
universal boundary apparatus.

## 8.8 Count where the information enters

The reduced electromagnetic class identified in chapter 7 provides another
lesson. A wedge-self-adjoint constitutive map has the form

$$K=\begin{pmatrix}A&B\\C&A^T\end{pmatrix},
\qquad B=B^T,\quad C=C^T.$$

There are 21 parameters, one of which is the invisible scalar identity. A
naive count of four current components per real profile suggests that five
profiles might determine the remaining twenty.

But all six components of \(C\) enter only the charge-density output for
spatial nodal jets. Five profiles can supply at most five equations about
that six-dimensional sector. The real minimum is six, and an explicit
six-profile construction attains it. If each spatial jet is separable, seven
profiles are necessary and sufficient.

The six-profile design has

$$\sigma_{\min}^2=\frac{3-\sqrt5}{4},\qquad
\kappa\simeq3.889498,$$

in the declared Frobenius norm and profile normalization. Its sharp
source-noise coefficient is \(\sqrt{3+\sqrt5}\simeq2.288246\).

The [restricted spatial-tomography note](../research/skewon-free-spatial-tomography.md)
gives the profiles, proof and exact spectrum. These are local field/source-data
counts; the prescribed source-control construction above concerns the smaller
dielectric class. For a stationary response whose constitutive matrix is known
real at the nonzero measurement frequency, two real profiles can be placed in
the two measured phase quadratures of one coherent preparation, reducing the
general-profile preparation count to three. An unknown complex frequency-domain
response has a different parameter count and still needs six complex profiles.

Material assumptions cannot be certified by a fit to data that are blind to
their failure. Four skewon perturbations remain invisible to every spatial
nodal experiment, so these data alone cannot establish wedge self-adjointness.
That prior requires independent justification or additional temporal data.

## 8.9 Why the measurement model belongs in every theorem

The six-preparation minimum above does not apply to every way of probing a
constant tensor. Three source-free linear boundary potentials give uniform
fields; measuring the complete boundary displacement flux then recovers
three columns of \(\varepsilon\).

Conversely, that easy homogeneous method can fail completely for variable
coefficients. If \(f\) is smooth and supported strictly inside the sample,

$$\Delta\varepsilon=(\nabla^2 f)I_3-\operatorname{Hess}f$$

has zero divergence. Here \(\nabla^2f\) is the scalar Laplacian. Adding a
sufficiently small multiple of this tensor preserves positive definiteness,
all three uniform-field solutions, and their boundary fluxes. The interior
material has changed, but those experiments do not see it.

Using more spatial information can also reduce a preparation count. At
isotropy, one suitable quartic boundary pattern has an internal Hessian field
spanning all five trace-free directions. Those five independent constraints
persist for constant tensors sufficiently near isotropy, so the full internal
field determines the tensor up to scale. This stronger readout is
not equivalent to one scalar center measurement. The companion audit supplies
both the local proof and an exact anisotropic counterexample to extending
that particular quartic pattern to every positive definite tensor.

Thus a useful count specifies the parameter class, controlled inputs,
measured quantities, spatial sampling and available phase quadratures. The
geometric algebra helps expose those distinctions rather than hiding them
inside a large component calculation.

## Established context and verification

Polynomial boundary controls, internal gradient/Hessian reconstruction, and
linear combinations that eliminate nuisance coefficients have direct
precedents in Bal and Uhlmann [1]. Their equations (12)–(14) and theorems
4.1–4.2 are especially relevant. The present chapter develops explicit sphere
solutions, finite controls and conditioning formulas suited to the physical
questions of this text. Priority for the particular finite constructions and
constants remains unresolved.

The exact sphere solution, simplex inverse, spectral formula, minimax bound,
virtual-node ranks and restricted spatial designs have been derived and
checked with reproducible symbolic calculations. The near-homogeneous
extension is an analytic continuity theorem, not a numerical simulation of an
experimental apparatus.

### Exercises

1. Verify the sphere solution directly, including its boundary value and the
   sign of \(\rho\). Where is spatial constancy of \(\varepsilon\) used?
2. Set \(\rho=0\). Show that every potential experiment in this family is
   insensitive to multiplying \(\varepsilon\) by a positive constant.
3. Construct a trace-free orthonormal tensor basis from diagonal differences
   and symmetric off-diagonal matrices. Explain why it has five elements.
4. Derive the simplex inverse by summing the six readings, then by summing
   the readings multiplied by \(V_s\).
5. Prove \(\ell^2+mM\leq(m+M)\ell\) on \([m,M]\), and identify all equality
   cases. Use it to recover the uniform condition-number bound.
6. Differentiate the virtual potential while incorrectly allowing its mixing
   coefficients to vary with the field coordinate. Identify the extra terms
   and explain why they change the reconstruction.
7. Verify that \(\nabla\cdot[(\nabla^2f)I-\operatorname{Hess}f]=0\). Why
   does this preserve the three uniform-field experiments?
8. Explain why a complex preparation can count as two real data sets for a
   real response, while the same shortcut does not halve the data needed for
   an unrestricted complex response.

### Primary sources and complete proofs

1. G. Bal and G. Uhlmann, [Reconstruction of coefficients in scalar second-order
   elliptic equations from knowledge of their solutions](https://arxiv.org/abs/1111.5051),
   Communications on Pure and Applied Mathematics 66 (2013), 1629–1652.
2. A. Dargys, [Constitutive relations for electromagnetic field in a form of
   6×6 matrices derived from the geometric algebra](https://arxiv.org/abs/1609.04261)
   (2016). An explicit GA treatment of general constitutive operators; not a
   priority claim for the measurement designs here.

Complete companion notes:
[controlled dielectric reconstruction](../research/controlled-electrostatic-tomography.md),
[inhomogeneous extension and counterexamples](../research/controlled-data-audit.md),
[virtual full-field nodes](../research/virtual-nodal-data.md), and
[restricted spatial reconstruction](../research/skewon-free-spatial-tomography.md).
