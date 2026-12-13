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
\(u=\epsilon_0(E^2+c^2B^2)/2\),
\(\mathbf S=\epsilon_0c^2\mathbf E\times\mathbf B\), and the nonnegative
proper energy density
\(\chi=\sqrt{u^2-|\mathbf S|^2/c^2}\).
At a nonzero null field \(\chi=0\); at the zero field energy-speed ratios
are undefined.

Return to [chapter 1](01-one-field.md) or the [reading map](00-reading-map.md).
