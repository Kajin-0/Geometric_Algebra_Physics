# 1. One field, one equation

**Core route.** Begin with the [reading map](00-reading-map.md), then read
§§1.1–1.3. The goal is to explain why grade separation yields both
conservation and propagation. Continue to [Squaring a field](02-field-geometry.md).

Why do electric and magnetic fields mix when we change our state of motion? A useful answer begins not with four differential equations, but with the geometric object those equations describe.

## 1.1 Multiplication with geometry

For vectors \(a,b\), the geometric product is

$$ab=a\cdot b+a\wedge b.$$

The symmetric part is the familiar inner product; the antisymmetric part is a bivector, an oriented plane element. For orthogonal vectors, the product is entirely a bivector. Unlike the three-dimensional cross product, the wedge product represents the plane directly and generalizes to arbitrary dimension.

Products need not commute. The order matters because the geometry matters.

We use flat spacetime with basis vectors \(\gamma_\mu\), signature \(+---\), coordinate \(x^0=ct\), and relative spatial basis \(\sigma_i=\gamma_i\gamma_0\). Thus \(\sigma_i^2=1\). The oriented spacetime volume element is

$$I=\gamma_0\gamma_1\gamma_2\gamma_3,\qquad I^2=-1.$$

It commutes with even-grade elements and anticommutes with vectors. Reversion, denoted \(\widetilde A\), reverses the order of vector factors. In particular \(\widetilde F=-F\) for a bivector.

## 1.2 A unified electromagnetic object

Using bold relative spatial vectors with Euclidean inner product, define

$$F=\mathbf E+Ic\mathbf B.$$

This is a spacetime bivector, with six real components. Its electric and magnetic pieces refer to the chosen observer; the underlying geometric object does not depend on that choice. In SI electric-field normalization use

$$\partial=\gamma^\mu\partial_\mu,\qquad J=\frac{1}{\epsilon_0}\left(\rho\gamma_0+\frac{j^i}{c}\gamma_i\right).$$

Maxwell's equations become

$$\boxed{\partial F=J.}$$

The left-hand side has vector and trivector grades. Grade separation yields \(\partial\cdot F=J\) and \(\partial\wedge F=0\). To recover the familiar equations, multiply by \(\gamma_0\) on the left, so that \(\gamma_0\partial=c^{-1}\partial_t+\boldsymbol{\nabla}\); then separate scalar, relative-vector and dual grades. The result is Gauss's electric and magnetic laws, Faraday's law, and Ampère–Maxwell's law.

A convenient computational representation of the same bivector is the Riemann–Silberstein vector \(\mathbf Z=\mathbf E+ic\mathbf B\). Here \(i\) represents multiplication by \(I\); it is not a time-harmonic phasor. In vacuum without sources,

$$\mathcal D\mathbf Z=\begin{pmatrix}\nabla\cdot\mathbf Z\\ c^{-1}\partial_t\mathbf Z+i\nabla\times\mathbf Z\end{pmatrix}=0.$$

This translation will be used to evaluate explicit norms and spectra, not as a replacement for geometric reasoning.

## 1.3 What if we differentiate again?

Commuting partial derivatives and the symmetric metric give \(\partial^2=\Box=c^{-2}\partial_t^2-\nabla^2\). Therefore

$$\Box F=\partial J=\partial\cdot J+\partial\wedge J.$$

The left side is a pure bivector. Equality of scalar and bivector grades gives two laws:

$$\boxed{\partial\cdot J=0,\qquad \Box F=\partial\wedge J.}$$

The first is charge continuity, \(\partial_t\rho+\nabla\cdot\mathbf j=0\). The second is the sourced wave equation. In vacuum \(J=0\), every field component obeys the homogeneous wave equation. The converse does not hold: the first-order Maxwell constraints must also be imposed.

A single operation recovered both a conservation law and a propagation equation. Grade separation is a reusable method: any grade appearing on only one side must vanish.

### Try it

1. Set \(J=0\) and let \(F=F_0h(k\cdot x)\) for a constant bivector \(F_0\), spacetime vector \(k\), and nonconstant smooth real function \(h\). Show that \(kF_0=0\). Multiply once more by \(k\) and show that any nonzero \(F_0\) requires \(k^2=0\) for nonzero \(k\).
2. Explain why \(\Box F=0\) alone does not imply all four Maxwell equations.
3. What if \(\partial\wedge F\) is not zero? Which physical assumptions have changed?

The next chapter asks a different question: instead of differentiating the electromagnetic field, what happens when we square it?
