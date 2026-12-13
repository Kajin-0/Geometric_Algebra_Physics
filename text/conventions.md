# Conventions for the core text

This is a reference sheet. [Chapter 1](01-one-field.md) introduces the
objects and derives their main relations; it does not assume this sheet
has been memorized.

## Spacetime and its algebra

We work in flat spacetime in a fixed Cartesian inertial frame unless a
later section explicitly changes that setting.

| Object | Convention |
|---|---|
| Coordinates | \(x=x^\mu\gamma_\mu,\ x^0=ct,\ (x^1,x^2,x^3)=(x,y,z)\) |
| Metric | \(\eta_{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)\) |
| Basis | \(\gamma_\mu\gamma_\nu+\gamma_\nu\gamma_\mu=2\eta_{\mu\nu}\) |
| Reciprocal basis | \(\gamma^0=\gamma_0,\ \gamma^i=-\gamma_i\) |
| Geometric product of spacetime vectors | \(ab=a\cdot b+a\wedge b\) |
| Grade projection | \(\langle A\rangle_r\) means spacetime grade \(r\), unless explicitly labeled relative |
| Pseudoscalar | \(I=\gamma_0\gamma_1\gamma_2\gamma_3,\ I^2=-1\) |
| Reversion | \(\widetilde{ab}=\widetilde b\,\widetilde a;\ \widetilde v=v\) for a spacetime vector |

Greek indices run from 0 to 3; spatial Latin indices run from 1 to 3.
Repeated indices are summed when used as component indices.

For a homogeneous grade-\(r\) element, spacetime reversion has sign
\((-1)^{r(r-1)/2}\). In particular \(\widetilde F=-F\) for a bivector
and \(\widetilde I=I\). The symbols \(\gamma_\mu\) denote geometric basis
vectors; a matrix representation is not required.

## The observer's spatial algebra

Choose the unit timelike observer \(\gamma_0\) and define

$$
\sigma_i=\gamma_i\gamma_0,\qquad
\sigma_i^2=1,\qquad
\sigma_1\sigma_2\sigma_3=I.
$$

Bold spatial vectors are relative vectors
\(\mathbf a=\sum_i a^i\sigma_i\), with the Euclidean dot and cross products
of their three components. Their product obeys

$$\mathbf a\mathbf b=\mathbf a\cdot\mathbf b+
I(\mathbf a\times\mathbf b).$$

The orientation is \(\hat x\times\hat y=\hat z\). An arrow \(\hat x\) in a
component example corresponds to the relative basis \(\sigma_1\).

The relative scalar, vector, bivector and pseudoscalar sectors have
dimensions \(1,3,3,1\). Their representatives in spacetime have grades
\(0,2,2,4\). In particular, a relative vector is a spacetime bivector.
The relative exterior product, if used, is denoted \(\wedge_{\rm rel}\);
it is not the spacetime wedge of two spacetime-bivector representatives.

\(I\) commutes with relative vectors and all even spacetime elements.
It anticommutes with spacetime vectors. Spacetime reversion sends
\(\widetilde{\sigma_i}=-\sigma_i\); it must not be confused with a
three-dimensional reversion that treats the \(\sigma_i\) as grade-1 vectors.

## Fields, sources and SI factors

The electromagnetic field has electric-field units:

$$
F=\mathbf E+Ic\mathbf B,\qquad
J=\frac1{\epsilon_0}
\left(\rho\gamma_0+\frac{j^i}{c}\gamma_i\right).
$$

\(J\) is the normalized source vector. The conventional physical
four-current is \(j_{\rm phys}=c\rho\gamma_0+j^i\gamma_i\), so
\(J=j_{\rm phys}/(\epsilon_0c)\).

\(\rho\) and \(\mathbf j\) denote ordinary electric charge and current
density. When matter is described through total sources, these include
the relevant bound as well as free contributions. A later material model
must state which sources and constitutive variables it uses.

The vacuum constants obey \(\epsilon_0\mu_0c^2=1\). Source-free in the core
means both \(\rho=0\) and \(\mathbf j=0\). No magnetic charge or magnetic
current is included.

The units are

$$
[F]=\mathrm{V\,m^{-1}},\qquad
[\partial F]=[J]=\mathrm{V\,m^{-2}}.
$$

## Derivatives and observer translation

$$
\partial=\gamma^\mu\partial_\mu
=\frac{\gamma_0}{c}\partial_t-\sum_i\gamma_i\partial_i,
\qquad
\boldsymbol\nabla=\sum_i\sigma_i\partial_i.
$$

Consequently,

$$
\gamma_0\partial=c^{-1}\partial_t+\boldsymbol\nabla,\qquad
\gamma_0J=\rho/\epsilon_0-\mathbf j/(\epsilon_0c).
$$

For a relative vector,
\(\boldsymbol\nabla\mathbf a=\boldsymbol\nabla\cdot\mathbf a+
I\boldsymbol\nabla\times\mathbf a\). These dot/curl operations are the
observer's three-dimensional ones. In contrast, \(\partial\cdot F\) and
\(\partial\wedge F\) are spacetime grade projections.

Our wave-operator sign is

$$\Box=\partial^2=c^{-2}\partial_t^2-\nabla^2.$$

The elementary second-derivative arguments assume enough regularity for
commuting partial derivatives; \(C^2\) fields suffice locally. Singular
sources and discontinuities need a corresponding distributional treatment.

## Complex translation and energy notation

\(\mathbf Z=\mathbf E+ic\mathbf B\) is a component translation of the
bivector. In this translation \(i\) represents the action of \(I\);
no time-harmonic assumption is implied. The bilinear product
\(\mathbf Z\cdot\mathbf Z\) and Hermitian norm
\(\mathbf Z^\dagger\mathbf Z\) serve different purposes.

Chapter 2 uses
\(F^2=p+Iq\),
\(p=E^2-c^2B^2\), \(q=2c\,\mathbf E\cdot\mathbf B\),
\(u=\epsilon_0(E^2+c^2B^2)/2\),
\(\mathbf S=\epsilon_0c^2\mathbf E\times\mathbf B\), and the nonnegative
proper energy density
\(\chi=\sqrt{u^2-|\mathbf S|^2/c^2}\).
At a nonzero null field \(\chi=0\); at the zero field energy-speed ratios
are undefined.

For nonzero fields, \(\mathbf v_E=\mathbf S/u\) is the local
flux-to-density ratio and \(v_E=|\mathbf v_E|\). For \(\chi>0\),
\(\mathbf v_{\rm rest}=\mathbf S/(u+\chi)\) selects the boost along the
laboratory Poynting vector that removes the local flux. These are different
quantities. The latter formula's light-speed value at a nonzero null event
does not define a timelike rest observer.

## Stress-energy and observers

The stress-energy map and its composition square are

$$
T(a)=\frac{\epsilon_0}{2}Fa\widetilde F,\qquad
T^2(a)=T(T(a))=\chi^2a.
$$

An observer is a dimensionless future unit timelike vector \(w\), with
\(w^2=1\); its physical four-velocity is \(cw\). Its measured energy
density and spatial energy current are

$$
u_w=w\cdot T(w),\qquad
s_w=T(w)-u_ww,\qquad w\cdot s_w=0.
$$

In that observer's frame, \(s_w\) represents the Poynting vector divided
by \(c\). Zero flux is \(s_w=0\). For a non-null field, \(\chi>0\) is
the minimum observer energy density, attained by the local rest observers.
For a nonzero null field, the infimum is zero but no timelike observer
attains it. At \(F=0\), every observer sees zero energy and flux.
These are local statements, not a global rest-frame or radiation test.

## Multipliers and duality

Chapter 3 uses a dimensionless scalar–pseudoscalar multiplier

$h=a+Ib,\qquad \bar h=a-Ib,\qquad a,b\ \text{real}.$

The bar denotes conjugation in this two-dimensional plane.
It differs from spacetime reversion: \(\widetilde h=h\).
For a spacetime vector \(v\), \(vh=\bar h v\), whereas \(hF=Fh\).
The full \(C^1\) product rule is

$
\partial(hF)=[\partial a+(\partial b)I]F+\bar h\,\partial F.
$

The corresponding observer fields are

$
\mathbf E'=a\mathbf E-bc\mathbf B,\qquad
c\mathbf B'=b\mathbf E+ac\mathbf B.
$

Constant duality has \(a=\cos\theta,\ b=\sin\theta\) and preserves vacuum
Maxwell. Pointwise, \(T_{hF}=(a^2+b^2)T_F\); this algebraic identity alone
does not establish the field equation for a varying multiplier.
The local polar form \(h=e^{\alpha+I\theta}\) requires \(h\ne0\) and a
local phase branch. The Cartesian form \(a+Ib\) includes zeros.

## Mutual products and field maps

The core uses full brackets,

$
[A,B]=AB-BA,\qquad \{A,B\}=AB+BA.
$

For bivectors, \(K=(AB+BA)/2\) is scalar–pseudoscalar and
\([A,B]/2\) is a bivector. In the observer's complex-vector translation,

$
K\longleftrightarrow\mathbf Z_A\cdot\mathbf Z_B,\qquad
[A,B]\longleftrightarrow2i\,\mathbf Z_A\times\mathbf Z_B.
$

The dot and cross products in these equations are bilinear, without
complex conjugation. Energy interference instead uses

$
u_{A+B}=u_A+u_B+
\epsilon_0\operatorname{Re}(\mathbf Z_A^\dagger\mathbf Z_B).
$

Here the dagger conjugates the first vector's components. It is not
spacetime reversion. The energy formula and all quoted angles/directions
use the same observer, with instantaneous fields rather than cycle averages.

Chapter 4's operator examples take \(A\) dimensionless and \(B\) in
field units. For non-null \(A\), \(M_A(B)=ABA^{-1}\) obeys
\(M_A^2=\mathrm{Id}\). For null \(A\), \(N_A(B)=ABA\) instead obeys
\(N_A^2=0\). These squares denote composition of maps; a field square
such as \(B^2\) is a different operation.

## Rotors, local representation and curvature

Chapter 5 uses proper orthochronous Lorentz rotors \(R\), with
\(R\widetilde R=\widetilde R R=1\). The spatial rotor

$
Q=I\sigma_3=\sigma_1\sigma_2,\qquad
R(\theta)=e^{-\theta Q/2}
$

maps \(\sigma_1\) to
\(\cos\theta\,\sigma_1+\sin\theta\,\sigma_2\).
The minus sign fixes this positive rotation convention.
A rotor sandwich \(RF\widetilde R\) differs from a duality multiplier
\(e^{I\theta}F\).

A local representation change uses the same map
\(T_x(X)=R(x)X\widetilde R(x)\) for field, observer, source and basis.
Coordinate labels remain fixed:

$
F'=RF\widetilde R,\quad
w'=Rw\widetilde R,\quad
J'=RJ\widetilde R,\quad
\Gamma^\mu=R\gamma^\mu\widetilde R.
$

The coordinate derivatives \(\partial_\mu\) are unchanged.
The represented Clifford factors \(\Gamma^\mu\) need not come from
a coordinate Jacobian. Passive coefficient re-expansion in a rotated
basis instead uses the inverse sandwich when packaged in the old basis.

For a \(C^1\) rotor, define bivectors

$
W_\mu=(\partial_\mu R)\widetilde R,\qquad
\Omega_\mu=2W_\mu,\qquad
A_\mu=-W_\mu=-\Omega_\mu/2.
$

Then, with the full commutator,

$
D_\mu=\partial_\mu-\tfrac12[\Omega_\mu,\cdot]
=\partial_\mu+[A_\mu,\cdot],\qquad
D_\mu X'=R(\partial_\mu X)\widetilde R,
$

$
D_\mu\Gamma^\nu=0,\qquad
\Gamma^\mu D_\mu F'=R(\partial F)\widetilde R=J'.
$

An active physical change at fixed laboratory coordinates instead
uses \(\gamma^\mu\partial_\mu F'\); it is not automatically a
Maxwell solution. The bivector \(A_\mu\) is a frame/transport
connection, not the electromagnetic four-potential.

For an independently specified \(C^1\) bivector connection and a
\(C^2\) test field, commuting coordinate derivatives give

$
[D_\mu,D_\nu]X=[K_{\mu\nu},X],\qquad
K_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu].
$

The symbol \(K_{\mu\nu}\) denotes curvature; chapter 4's unindexed
\(K=(AB+BA)/2\) is a different, scalar–pseudoscalar mutual product.
For a connection generated by one \(C^2\) rotor,
\(A_\mu=-(\partial_\mu R)\widetilde R\), the curvature vanishes.
No unrestricted global converse is assumed. A zero response
\([K_{\mu\nu},F]\) for one field does not establish \(K_{\mu\nu}=0\).

Rotors and angles are dimensionless. Because \(x^0=ct\),
\(W_\mu,\Omega_\mu,A_\mu\) have inverse-length units and
\(K_{\mu\nu}\) has inverse-length-squared units. For
\(\theta=\omega t\), \(\Omega_0=-(\omega/c)Q\).

Return to [chapter 1](01-one-field.md) or the [reading map](00-reading-map.md).
