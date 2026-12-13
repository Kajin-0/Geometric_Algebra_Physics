# Chapter 1: worked solutions

These solutions accompany the [six exercises in chapter 1](../01-one-field.md#15-six-exercises).
The [convention sheet](../conventions.md) fixes the metric, observer split,
source normalization and meanings of the different grades.

We use a fixed Cartesian inertial frame, ordinary electric sources, and
enough regularity for the displayed derivatives. Bold vectors and their dot
and cross products belong to the chosen observer's spatial algebra.

## 1. Prediction — zero charge, changing field

The prescribed field is

$$
\mathbf E(t)=E_0f(t/\tau)\hat x,\qquad
\mathbf B=0,\qquad \tau>0.
$$

Spatial uniformity makes both divergences and both curls zero. Gauss's
electric law therefore gives \(\rho=0\). Faraday's law and Gauss's magnetic
law are already satisfied.

The remaining equation is Ampère–Maxwell:

$$
0=\mu_0\mathbf j+\frac1{c^2}\partial_t\mathbf E.
$$

Using \(\mu_0c^2=1/\epsilon_0\) and the chain rule,

$$
\boxed{
\mathbf j(t)=-\epsilon_0\partial_t\mathbf E
=-\frac{\epsilon_0E_0}{\tau}f'(t/\tau)\hat x.
}
$$

Thus zero charge density does not make the field source-free. For a
nonzero \(E_0\), a vacuum solution requires \(f'=0\) on the time interval
under consideration. The case \(E_0=0\) is the trivial zero field.

The current is spatially uniform, so

$$\partial_t\rho=0,\qquad \nabla\cdot\mathbf j=0.$$

Charge continuity holds even when the current varies in time.

The geometric calculation gives the same sign:

$$
\partial F
=\frac{\gamma_0}{c}\partial_t(E_0f\,\gamma_1\gamma_0)
=-\frac{E_0}{c\tau}f'\gamma_1
=J.
$$

This is a local or uniform idealization. It makes no claim that a finite
apparatus produces a spatially uniform changing field throughout all space.
The lesson is that the charge and current channels of Maxwell's equation
carry different information.

## 2. Derivation — why the second derivative is scalar

Expand the operator without changing the basis-factor order:

$$
\partial^2
=\gamma^\mu\gamma^\nu\partial_\mu\partial_\nu
=\left(\eta^{\mu\nu}
+\gamma^\mu\wedge\gamma^\nu\right)\partial_\mu\partial_\nu.
$$

The wedge coefficient is antisymmetric in \(\mu,\nu\). For commuting
partial derivatives, \(\partial_\mu\partial_\nu\) is symmetric. Their
contracted product vanishes:

$$
\gamma^\mu\wedge\gamma^\nu\,\partial_\mu\partial_\nu
=\frac12\gamma^\mu\wedge\gamma^\nu
(\partial_\mu\partial_\nu-\partial_\nu\partial_\mu)=0.
$$

Consequently,

$$
\boxed{\partial^2=\eta^{\mu\nu}\partial_\mu\partial_\nu
=c^{-2}\partial_t^2-\nabla^2=\Box.}
$$

Apply this to \(\partial F=J\):

$$
\Box F=\partial J=\partial\cdot J+\partial\wedge J.
$$

The left side is a bivector because a scalar operator acts on the
coefficient functions of the bivector \(F\). The scalar part on the right
must therefore vanish.

With the chapter's source normalization,

$$
\partial\cdot J
=\frac1{\epsilon_0}
\left(\frac1c\partial_t\rho+\frac1c\partial_i j^i\right).
$$

Hence

$$\boxed{\partial_t\rho+\nabla\cdot\mathbf j=0.}$$

For this elementary argument, a fixed inertial basis and locally \(C^2\)
fields suffice; then \(J=\partial F\) is differentiable. Singular sources
need the corresponding distributional treatment. A position-dependent
frame requires the derivative machinery introduced in chapter 5.

The conservation law is a compatibility consequence of Maxwell's physical
equation. Algebra identifies the incompatible scalar grade; Maxwell's law
supplies the physical premise.

## 3. Translation — recover the four equations

First use the spacetime signs:

$$
\sigma_i^2
=\gamma_i\gamma_0\gamma_i\gamma_0
=-\gamma_i^2\gamma_0^2=1.
$$

For the source,

$$
\begin{aligned}
\gamma_0J
&=\frac1{\epsilon_0}
\left(\rho\gamma_0^2+\frac{j^i}{c}\gamma_0\gamma_i\right)\\
&=\frac{\rho}{\epsilon_0}
-\frac{j^i\sigma_i}{\epsilon_0c}
=\frac{\rho}{\epsilon_0}-\frac{\mathbf j}{\epsilon_0c}.
\end{aligned}
$$

The sign follows from \(\gamma_0\gamma_i=-\sigma_i\).

The relative basis product
\(\sigma_i\sigma_j=\delta_{ij}+I\epsilon_{ijk}\sigma_k\) uses the Kronecker
delta and the right-handed antisymmetric symbol, with \(\epsilon_{123}=1\).
It gives

$$
\nabla\mathbf a=\nabla\cdot\mathbf a+I\nabla\times\mathbf a.
$$

Since \(I\) commutes with relative vectors,

$$
\nabla(Ic\mathbf B)
=Ic\,\nabla\cdot\mathbf B+I^2c\,\nabla\times\mathbf B
=Ic\,\nabla\cdot\mathbf B-c\,\nabla\times\mathbf B.
$$

The time derivative supplies \(c^{-1}\partial_t\mathbf E+
I\partial_t\mathbf B\). Adding the terms and matching the source yields:

| Relative sector | Equality before rearrangement | Maxwell equation |
|---|---|---|
| Scalar | \(\nabla\cdot\mathbf E=\rho/\epsilon_0\) | Electric Gauss law |
| Vector | \(c^{-1}\partial_t\mathbf E-c\nabla\times\mathbf B=-\mathbf j/(\epsilon_0c)\) | \(\nabla\times\mathbf B-c^{-2}\partial_t\mathbf E=\mu_0\mathbf j\) |
| \(I\) times a vector | \(I(\partial_t\mathbf B+\nabla\times\mathbf E)=0\) | \(\nabla\times\mathbf E=-\partial_t\mathbf B\) |
| \(I\) times a scalar | \(Ic\,\nabla\cdot\mathbf B=0\) | \(\nabla\cdot\mathbf B=0\) |

These are independent sectors of the observer's relative algebra.
Their spacetime representatives have grades \(0,2,2,4\). In particular,
the relative-vector and \(I\)-relative-vector sectors are two independent
three-dimensional parts of the spacetime bivector space. They are not
different spacetime grades.

Before multiplication by \(\gamma_0\), the original equation had spacetime
grades 1 and 3. Choosing an observer reorganizes that information into the
four familiar equations without changing the physical law.

## 4. Counterexample — a longitudinal traveling profile

Put \(\zeta=z-ct\) and prescribe

$$\mathbf E=E_0h(\zeta)\hat z,\qquad\mathbf B=0.$$

The second derivatives are

$$
\partial_t^2\mathbf E=c^2E_0h''\hat z,\qquad
\nabla^2\mathbf E=E_0h''\hat z.
$$

They cancel in \(\Box\mathbf E\), and \(\Box\mathbf B=0\), so

$$\boxed{\Box F=0.}$$

However, the electric divergence is \(E_0h'\). Gauss's law requires

$$\rho=\epsilon_0E_0h'.$$

Ampère–Maxwell requires

$$
\mathbf j=-\epsilon_0\partial_t\mathbf E
=\epsilon_0cE_0h'\hat z.
$$

The magnetic divergence and Faraday residual vanish. Thus the complete
source is

$$
\boxed{\rho=\epsilon_0E_0h',\qquad
\mathbf j=c\rho\,\hat z.}
$$

It is conserved:

$$
\partial_t\rho=-\epsilon_0cE_0h'',\qquad
\nabla\cdot\mathbf j=\epsilon_0cE_0h''.
$$

This is a mathematically admissible prescribed source. The relation
\(\mathbf j=c\rho\hat z\) describes its charge-current pattern; the exercise
does not construct a microscopic source mechanism or a laboratory apparatus.

The homogeneous wave equation is still consistent with these nonzero
sources. In its electric source term,

$$
-\frac{\nabla\rho}{\epsilon_0}
-\mu_0\partial_t\mathbf j
=-E_0h''\hat z+E_0h''\hat z=0,
$$

and \(\nabla\times\mathbf j=0\).

The failed implication is
\(\Box F=0\Rightarrow\partial F=0\). Maxwell's vacuum equation does imply
the homogeneous wave equation; its converse does not hold.
Where \(E_0h'\ne0\), the field is not vacuum. A constant profile is the
uniform source-free electric field already discussed in the chapter.

## 5. Assumption check — can electric current repair any residual?

Assume \(B_0\ne0\), \(\tau>0\), and

$$
\mathbf E=0,\qquad
\mathbf B(t)=B_0g(t/\tau)\hat z,
$$

with \(g'\ne0\) at the event or throughout the interval under examination.

Spatial uniformity gives
\(\nabla\cdot\mathbf E=\nabla\cdot\mathbf B=0\) and
\(\nabla\times\mathbf B=0\). The electric-source equations would therefore
fix \(\rho=0\) and \(\mathbf j=0\).

Faraday's law nevertheless fails:

$$
\boxed{
\partial_t\mathbf B+\nabla\times\mathbf E
=\frac{B_0}{\tau}g'(t/\tau)\hat z\ne0.
}
$$

Ordinary electric charge and current do not enter this equation.
Choosing a different electric current cannot make these fixed fields
satisfy Maxwell.

In the observer form, the residual lies in the
\(I\)-relative-vector sector. In the spacetime equation it belongs to the
trivector part, for which the stipulated ordinary electric theory has no
source.

Allowing a different electric field whose curl supplies
\(-\partial_t\mathbf B\) would change the prescribed field configuration.
Introducing formal magnetic sources would change the physical law being
used. Neither is accomplished by selecting an ordinary electric current.
The inconsistency of this candidate alone is not evidence for magnetic
monopoles.

The lesson is that a Maxwell residual has a geometric type. One cannot
automatically interpret every residual as electric charge or current.

## 6. Transfer — a wave in any direction

Let

$$
\xi=\mathbf n\cdot\mathbf r-ct,\qquad
\mathbf b=\mathbf n\times\mathbf e,
$$

where \(\mathbf n\) is constant and unit, \(\mathbf e\ne0\) is constant,
and \(\mathbf n\cdot\mathbf e=0\). The fields are

$$\mathbf E=\mathbf e\,h(\xi),\qquad
\mathbf B=\frac{\mathbf b}{c}h(\xi).$$

### Component check

The divergences vanish:

$$
\nabla\cdot\mathbf E=(\mathbf n\cdot\mathbf e)h'=0,\qquad
\nabla\cdot\mathbf B=\frac{\mathbf n\cdot\mathbf b}{c}h'=0.
$$

For Faraday,

$$
\nabla\times\mathbf E=\mathbf b h',\qquad
\partial_t\mathbf B=-\mathbf b h'.
$$

The vector identity

$$
\mathbf n\times(\mathbf n\times\mathbf e)
=\mathbf n(\mathbf n\cdot\mathbf e)-\mathbf e|\mathbf n|^2
=-\mathbf e
$$

gives the remaining equality:

$$
\nabla\times\mathbf B=-\frac{\mathbf e}{c}h',
\qquad
c^{-2}\partial_t\mathbf E=-\frac{\mathbf e}{c}h'.
$$

All four vacuum equations hold.

### Clifford check

Use the relative field amplitude \(F_0=\mathbf e+I\mathbf b\). Since
\(\mathbf n\cdot\mathbf e=0\),

$$\mathbf n\mathbf e=I(\mathbf n\times\mathbf e)=I\mathbf b.$$

Likewise,

$$
\mathbf n\mathbf b
=\mathbf n\cdot\mathbf b+I(\mathbf n\times\mathbf b)
=-I\mathbf e.
$$

Because \(I\) commutes with these relative elements,

$$
\mathbf nF_0
=I\mathbf b+I(-I\mathbf e)
=I\mathbf b+\mathbf e=F_0.
$$

Thus \((1-\mathbf n)F_0=0\). Define the spacetime vector

$$\ell=\gamma_0+n^i\gamma_i.$$

Its square and observer product are

$$
\ell^2=1-|\mathbf n|^2=0,\qquad
\gamma_0\ell=1-\mathbf n.
$$

It follows that \(\gamma_0\ell F_0=0\), and multiplication by
\(\gamma_0\) gives \(\ell F_0=0\). Finally,

$$
\partial\xi=-\gamma_0-n^i\gamma_i=-\ell,
$$

so

$$
\boxed{
\partial[F_0h(\xi)]=-\ell F_0h'(\xi)=0.
}
$$

The same null-annihilation mechanism works in any spatial direction.

If a constant longitudinal component \(\lambda\mathbf n\) is added to
the electric amplitude, then
\(\nabla\cdot\mathbf E=\lambda h'\). It spoils the vacuum conclusion
wherever \(\lambda h'\ne0\); the cross product does not supply a
corresponding longitudinal magnetic contribution. For a constant profile,
all derivatives vanish and this obstruction disappears. In that limiting
case the fields are uniform, and the symbol \(\mathbf n\) no longer
describes a varying wavefront.

Return to [chapter 1](../01-one-field.md) or continue to
[Squaring a field](../02-field-geometry.md).
