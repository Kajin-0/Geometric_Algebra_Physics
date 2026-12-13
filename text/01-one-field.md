# 1. One field, one equation

**Core route.** Begin with the [reading map](00-reading-map.md). This chapter
builds the algebra, expands Maxwell's equation, and follows one traveling
wave through the calculation. The [convention sheet](conventions.md) is a
reference, and [six worked solutions](solutions/01-one-field-solutions.md)
complete the exercises. Next: [Squaring a field](02-field-geometry.md).

Why do electric and magnetic fields fit together so tightly? And why do
charge conservation and light propagation follow from the same field law?

We will answer by doing three calculations. First we will combine the
electric and magnetic fields into one geometric object. Then we will
recover all four familiar Maxwell equations from its derivative. Finally,
we will differentiate once more and see why the result contains both a
conservation law and a wave equation.

A concrete field will keep the calculation physical:

$$
\mathbf E=E_0h(z-ct)\hat x,\qquad
c\mathbf B=E_0h(z-ct)\hat y.
$$

Why do these two pieces fit together, and why can the smooth profile \(h\)
have any shape? By the end, we will see the geometric cancellation that
makes this possible.

We assume classical Maxwell theory with ordinary electric sources in flat
spacetime. The algebra expresses that physical law and exposes its
consequences; it does not replace the empirical premise.

## 1.1 Multiplication with geometry

What information should multiplication retain when we compare two
directions in a field?

The dot product records their parallel overlap. A second piece can record
the oriented plane they span. The geometric product combines both:

$$
\boxed{ab=a\cdot b+a\wedge b.}
$$

For vectors, its symmetric and antisymmetric parts are

$$
a\cdot b=\frac{ab+ba}{2},\qquad
a\wedge b=\frac{ab-ba}{2}.
$$

The wedge \(a\wedge b\) is a **bivector**, an oriented plane element.
It records area and orientation without replacing the plane by a
perpendicular three-dimensional arrow. If the vectors are parallel, the
wedge vanishes. If they are orthogonal, the geometric product is entirely
a bivector.

The product is associative and distributes over addition. It need not
commute.

### Two calculations before introducing spacetime

Temporarily work in an ordinary Euclidean plane with orthonormal unit
vectors \(e_1,e_2\). Their algebra is

$$e_1^2=e_2^2=1,\qquad e_1e_2=-e_2e_1.$$

For the simplest mixed example,

$$e_1(e_1+e_2)=1+e_1e_2.$$

The answer contains a scalar and a plane element. Such a sum of grades is
called a multivector; there is no requirement that every product have the
same geometric type as its factors.

For a less special pair, let

$$a=e_1+2e_2,\qquad b=3e_1-e_2.$$

Expand without changing factor order:

$$
\begin{aligned}
ab
&=3e_1^2-e_1e_2+6e_2e_1-2e_2^2\\
&=1-7e_1e_2.
\end{aligned}
$$

Reversing the order gives \(ba=1+7e_1e_2\). Therefore

$$a\cdot b=1,\qquad a\wedge b=-7e_1e_2.$$

The area magnitude is \(7\) in these coordinate units; the minus sign
specifies its orientation. Reversing the order preserves the scalar
overlap and reverses the oriented area.

The plane element itself has a useful square:

$$
(e_1e_2)^2=e_1e_2e_1e_2=-e_1^2e_2^2=-1.
$$

An object with square \(-1\) can therefore arise from geometry. Later
chapters will use this fact for duality and rotations.

### What is a grade?

A grade distinguishes the dimension of an oriented element. A scalar has
grade 0, a vector grade 1, a bivector grade 2, and a trivector grade 3.
In four dimensions there is also a grade-4 volume element.

A product can contain several grades. Equality of multivectors requires
equality of the coefficients of every independent basis element, so the
different grade parts must agree separately. This will be the mechanism
behind the conservation law.

## 1.2 A unified electromagnetic object

How can the observer's electric and magnetic vectors be parts of a single
spacetime object?

### Spacetime directions and an observer's spatial directions

Move now from the Euclidean example to spacetime. Choose an orthonormal
basis \(\gamma_0,\gamma_1,\gamma_2,\gamma_3\), with

$$
\gamma_0^2=1,\qquad \gamma_i^2=-1,\qquad
\gamma_\mu\gamma_\nu=-\gamma_\nu\gamma_\mu\quad(\mu\ne\nu).
$$

This is the metric convention \(+---\). The coordinate is \(x^0=ct\), so
all four coordinates have units of length. The squared spacetime interval
is \(c^2dt^2-dx^2-dy^2-dz^2\).

The symbols \(\gamma_\mu\) label geometric basis vectors. We do not need
to represent them by matrices.

Choose \(\gamma_0\) as the time direction of our inertial observer. Define

$$\sigma_i=\gamma_i\gamma_0.$$

Each \(\sigma_i\) is a spacetime bivector containing that observer's time
direction. Yet its square is positive:

$$
\sigma_i^2
=\gamma_i\gamma_0\gamma_i\gamma_0
=-\gamma_i^2\gamma_0^2=1.
$$

Indeed,

$$\sigma_i\sigma_j+\sigma_j\sigma_i=2\delta_{ij}.$$

These elements reproduce a Euclidean three-dimensional vector algebra.
The observer uses them as spatial directions. Thus a bold relative vector
\(\mathbf a=a^i\sigma_i\) is represented by a spacetime bivector.

This distinction is essential: **“spatial vector relative to an observer”
and “spacetime vector” refer to different geometric roles.**

Define the oriented spacetime volume element

$$I=\gamma_0\gamma_1\gamma_2\gamma_3.$$

Anticommuting the basis factors gives

$$I^2=-1,\qquad \sigma_1\sigma_2\sigma_3=I.$$

The element \(I\) commutes with even spacetime elements, including the
\(\sigma_i\), and anticommutes with spacetime vectors. In the observer's
spatial algebra,

$$
\sigma_1\sigma_2=I\sigma_3,\qquad
\mathbf a\mathbf b=\mathbf a\cdot\mathbf b+
I(\mathbf a\times\mathbf b).
$$

The dot and cross products here are the familiar Euclidean products of
the three spatial components.

### Where do the six field components live?

Represent the electric and magnetic fields by

$$\mathbf E=E^i\sigma_i,\qquad \mathbf B=B^i\sigma_i,$$

and combine them:

$$\boxed{F=\mathbf E+Ic\mathbf B.}$$

The factor \(c\) gives the two terms the same SI units.

Both terms are spacetime bivectors. For example,

$$
E_x\sigma_1=E_x\gamma_1\gamma_0,\qquad
IcB_x\sigma_1=-cB_x\gamma_2\gamma_3.
$$

The electric component occupies a time–space plane; the corresponding
magnetic component occupies a spatial plane. The other two directions
follow by cyclic permutation.

There are six independent spacetime bivector directions: three
time–space planes and three spatial planes. The field's six real
components fit into this one object. The Maxwell expansion below verifies
that the identification reproduces the familiar physical equations.

A general bivector can be a sum of plane elements; it need not be a
single wedge \(a\wedge b\). Chapter 2 will distinguish a simple bivector
from a general one.

The division into electric and magnetic pieces uses the chosen time
direction. Another observer makes a different division of the same
bivector. This is how electric and magnetic components can mix without
requiring a change of the physical field. Chapter 5 develops the
transformation machinery.

### Which derivative and which source?

The reciprocal basis is

$$\gamma^0=\gamma_0,\qquad \gamma^i=-\gamma_i.$$

The spacetime derivative is therefore

$$
\partial=\gamma^\mu\partial_\mu
=\frac{\gamma_0}{c}\partial_t-\sum_i\gamma_i\partial_i.
$$

We use the normalized source vector

$$
\boxed{
J=\frac1{\epsilon_0}
\left(\rho\gamma_0+\frac{j^i}{c}\gamma_i\right).
}
$$

Here \(\rho\) and \(\mathbf j\) are ordinary electric charge and current
density. If the conventional physical four-current is
\(j_{\rm phys}=c\rho\gamma_0+j^i\gamma_i\), then
\(J=j_{\rm phys}/(\epsilon_0c)\). This normalization matches our choice
to give \(F\) electric-field units:

$$
[\partial F]=[J]=\mathrm{V\,m^{-2}},
\qquad
[\rho/\epsilon_0]=[j/(\epsilon_0c)].
$$

Maxwell's field equation is

$$\boxed{\partial F=J.}$$

The product of a spacetime vector derivative and a bivector has vector
and trivector parts:

$$\partial F=\partial\cdot F+\partial\wedge F.$$

An ordinary electric source has only vector grade. Hence

$$
\boxed{\partial\cdot F=J,\qquad \partial\wedge F=0.}
$$

The absent trivector source encodes the magnetic-source-free part of the
theory. A nonzero trivector residual cannot be repaired by choosing an
ordinary electric current alone.

### Recover every familiar Maxwell equation

We now perform the translation explicitly. Define the observer's gradient

$$\boldsymbol\nabla=\sum_i\sigma_i\partial_i.$$

Multiplication on the left by \(\gamma_0\) gives

$$
\gamma_0\partial=c^{-1}\partial_t+\boldsymbol\nabla.
$$

The same multiplication on the source gives

$$
\gamma_0J
=\frac{\rho}{\epsilon_0}
-\frac{\mathbf j}{\epsilon_0c},
$$

because \(\gamma_0\gamma_i=-\sigma_i\). The negative spatial-current sign
is part of the convention, not an optional choice.

For a relative vector field,

$$
\boldsymbol\nabla\mathbf a
=\boldsymbol\nabla\cdot\mathbf a+
I\boldsymbol\nabla\times\mathbf a.
$$

Apply that identity to both pieces of \(F\). In particular,

$$
\boldsymbol\nabla(Ic\mathbf B)
=Ic\,\boldsymbol\nabla\cdot\mathbf B
-c\,\boldsymbol\nabla\times\mathbf B,
$$

where the minus sign comes from \(I^2=-1\). The full result is

$$
\boxed{
\begin{aligned}
\left(c^{-1}\partial_t+\boldsymbol\nabla\right)
(\mathbf E+Ic\mathbf B)
={}&\boldsymbol\nabla\cdot\mathbf E\\
&+\left(c^{-1}\partial_t\mathbf E
-c\,\boldsymbol\nabla\times\mathbf B\right)\\
&+I\left(\partial_t\mathbf B+
\boldsymbol\nabla\times\mathbf E\right)\\
&+Ic\,\boldsymbol\nabla\cdot\mathbf B\\
={}&\frac{\rho}{\epsilon_0}
-\frac{\mathbf j}{\epsilon_0c}.
\end{aligned}
}
$$

The four relative sectors are independent:

| Observer-relative sector | Familiar equation |
|---|---|
| Scalar | \(\boldsymbol\nabla\cdot\mathbf E=\rho/\epsilon_0\) |
| Relative vector | \(\boldsymbol\nabla\times\mathbf B-c^{-2}\partial_t\mathbf E=\mu_0\mathbf j\) |
| \(I\) times a relative vector | \(\boldsymbol\nabla\times\mathbf E=-\partial_t\mathbf B\) |
| \(I\) times a scalar | \(\boldsymbol\nabla\cdot\mathbf B=0\) |

We used \(\mu_0=1/(\epsilon_0c^2)\) in the second row. These are Gauss's
electric law, Ampère–Maxwell's law, Faraday's law, and Gauss's magnetic law.

There are two different grade descriptions here. Before choosing the
observer, \(\partial F\) had spacetime grades 1 and 3. After multiplication
by \(\gamma_0\), we used scalar, vector, bivector and pseudoscalar sectors
of the observer's relative algebra. Their spacetime representatives have
grades \(0,2,2,4\). In particular, the two middle rows are independent
parts of the spacetime bivector space, not different spacetime grades.

Source-free means \(\rho=0\) **and** \(\mathbf j=0\). Setting only the
charge density to zero removes the source in the first row; it does not
remove the current in the second. Exercise 1 makes the distinction concrete.

### A useful component dictionary

If we replace the action of \(I\) on the field by a scalar imaginary \(i\),
the same observer equations can be written with the complex vector

$$\mathbf Z=\mathbf E+ic\mathbf B:$$

$$
\boldsymbol\nabla\cdot\mathbf Z=\frac{\rho}{\epsilon_0},
\qquad
c^{-1}\partial_t\mathbf Z+i\boldsymbol\nabla\times\mathbf Z
=-\frac{\mathbf j}{\epsilon_0c}.
$$

This is the Riemann–Silberstein representation. It assumes no sinusoidal
time dependence: \(\mathbf E\) and \(\mathbf B\) remain the real fields at
each event. We will use it as a component dictionary when it makes a
calculation clearer.

## 1.3 What if we differentiate again?

What does the same field equation require of its sources, and how does
it permit propagation?

Assume a fixed inertial basis and sufficiently smooth fields, so partial
derivatives commute. Separate the symmetric and antisymmetric basis
products:

$$
\begin{aligned}
\partial^2
&=\gamma^\mu\gamma^\nu\partial_\mu\partial_\nu\\
&=\left(\eta^{\mu\nu}
+\gamma^\mu\wedge\gamma^\nu\right)\partial_\mu\partial_\nu.
\end{aligned}
$$

The wedge term is antisymmetric in \(\mu,\nu\); the second derivatives
are symmetric. Their contraction vanishes. Therefore

$$
\boxed{
\partial^2=\Box
=\frac1{c^2}\partial_t^2-\nabla^2.
}
$$

This operator is scalar. Applying it to a bivector changes its coefficient
functions while leaving its grade unchanged.

Now differentiate Maxwell:

$$
\Box F=\partial J=\partial\cdot J+\partial\wedge J.
$$

The left side has only bivector grade. The right side has a scalar part
and a bivector part. They can be equal only if

$$
\boxed{
\partial\cdot J=0,\qquad
\Box F=\partial\wedge J.
}
$$

One operation has exposed two kinds of condition: compatibility of the
sources and propagation of the field.

### The scalar part is charge conservation

With our normalization,

$$
\partial\cdot J
=\frac1{\epsilon_0c}
\left(\partial_t\rho+\boldsymbol\nabla\cdot\mathbf j\right).
$$

Hence

$$\boxed{\partial_t\rho+\boldsymbol\nabla\cdot\mathbf j=0.}$$

For a fixed spatial region \(V\), integration and the divergence theorem
give

$$
\frac{d}{dt}\int_V\rho\,dV
=-\oint_{\partial V}\mathbf j\cdot\hat n\,dA.
$$

Charge inside the region changes by current crossing its boundary. It is
constant when the net outward current is zero.

This is a compatibility condition of Maxwell's equation. An independently
prescribed pair \(\rho,\mathbf j\) that violates it cannot be the ordinary
electric source of a smooth Maxwell field. The conclusion uses Maxwell's
physical law; it has not been obtained from algebra alone.

### The bivector part is the sourced wave equation

The same basis multiplication gives the full source derivative:

$$
\begin{aligned}
\partial J={}&
\frac{\partial_t\rho+\boldsymbol\nabla\cdot\mathbf j}
{\epsilon_0c}\\
&-\frac{\boldsymbol\nabla\rho}{\epsilon_0}
-\frac{\partial_t\mathbf j}{\epsilon_0c^2}
+\frac{I}{\epsilon_0c}\boldsymbol\nabla\times\mathbf j.
\end{aligned}
$$

After its scalar part vanishes, comparison with
\(\Box F=\Box\mathbf E+Ic\,\Box\mathbf B\) yields

$$
\boxed{
\Box\mathbf E
=-\frac{\boldsymbol\nabla\rho}{\epsilon_0}
-\mu_0\partial_t\mathbf j,\qquad
\Box\mathbf B=\mu_0\boldsymbol\nabla\times\mathbf j.
}
$$

The first combines electric charge gradients and changing current; the
second contains the curl of current. Their signs correspond to our
choice \(\Box=c^{-2}\partial_t^2-\nabla^2\).

When \(J=0\),

$$\boxed{\Box F=0.}$$

Every field component then obeys the homogeneous wave equation. But this
is a consequence of the first-order Maxwell system, not an equivalent
replacement. Differentiation can lose information. The example below will
show exactly what can be lost.

## 1.4 How does an arbitrary profile become a light wave?

Return to

$$
\mathbf E=E_0h(\zeta)\hat x,\qquad
\mathbf B=\frac{E_0}{c}h(\zeta)\hat y,\qquad
\zeta=z-ct.
$$

Here \(E_0\) is a constant field scale and \(h\) is a smooth dimensionless
profile of the distance coordinate \(\zeta\). A prime denotes a derivative
with respect to that argument. The planes of constant \(\zeta\) move in
the positive \(z\) direction at speed \(c\).

### First check it in ordinary components

Both divergences vanish: \(E_x\) has no \(x\) dependence and \(B_y\) has no
\(y\) dependence. The remaining derivatives are

$$
\boldsymbol\nabla\times\mathbf E=E_0h'\hat y,
\qquad
\partial_t\mathbf B=-E_0h'\hat y,
$$

$$
\boldsymbol\nabla\times\mathbf B=-\frac{E_0}{c}h'\hat x,
\qquad
c^{-2}\partial_t\mathbf E=-\frac{E_0}{c}h'\hat x.
$$

Faraday and Ampère–Maxwell therefore hold with \(\rho=\mathbf j=0\).
No differential equation for the shape of \(h\) remains.

### What geometric cancellation produced that freedom?

Define

$$
\ell=\gamma_0+\gamma_3,\qquad
F_0=E_0(\sigma_1+I\sigma_2).
$$

The two signs in the spacetime metric give

$$\ell^2=\gamma_0^2+\gamma_3^2=1-1=0.$$

The nonzero vector \(\ell\) is null. Also \(I\sigma_2=\gamma_1\gamma_3\),
so the field amplitude factors:

$$
F_0=E_0\gamma_1(\gamma_0+\gamma_3)
=E_0\gamma_1\ell.
$$

Since \(\ell\) anticommutes with \(\gamma_1\),

$$
\ell F_0=-E_0\gamma_1\ell^2=0.
$$

The propagation direction annihilates the field amplitude.

Although \(F_0\) is constant, it need not commute with the basis vectors
inside \(\partial\). Write \(F_0h=hF_0\), using the fact that \(h\) is
a scalar. Then \(\partial(hF_0)=(\partial h)F_0\): the derivative vector
appears on the left.

Finally \(\partial\zeta=-\ell\), so the chain rule gives

$$
\boxed{
\partial[F_0h(\zeta)]
=-\ell F_0h'(\zeta)=0.
}
$$

The full vacuum equation holds for any smooth profile because the new
derivative factor multiplies the field to zero. This is the geometric
reason behind the component cancellations.

The same factorization also gives \(F_0^2=0\), even though \(F_0\ne0\).
The field is null as well as its propagation direction. Chapter 2 will
explain the energy meaning of this field square.

### Why is the characteristic speed \(c\)?

Consider the more general plane-profile candidate

$$F(x)=F_0g(k\cdot x),$$

where \(F_0\ne0\) and the real spacetime vector \(k\ne0\) are constant.
Require the profile to vary somewhere in the sampled phase interval.
Then

$$\partial F=kF_0g'=0\quad\Longrightarrow\quad kF_0=0.$$

Multiply on the left by \(k\):

$$k^2F_0=0.$$

Because \(k^2\) is a real scalar and \(F_0\ne0\),

$$\boxed{k^2=0.}$$

Writing

$$
k=\frac{\omega}{c}\gamma_0+\kappa^i\gamma_i,\qquad
k\cdot x=\omega t-\boldsymbol\kappa\cdot\mathbf r,
$$

gives

$$\omega^2=c^2|\boldsymbol\kappa|^2.$$

The vacuum characteristic is lightlike. The equation \(kF_0=0\) still
contains the polarization information; the scalar equation \(k^2=0\)
alone does not. For a future-directed wave it requires transverse electric
and magnetic amplitudes with \(c\mathbf B_0=\mathbf n\times\mathbf E_0\),
where \(\mathbf n=c\boldsymbol\kappa/\omega\). Exercise 6 checks this
for an arbitrary direction.

This plane-fronted field is an ideal local or periodic example. Extended
over all of three-dimensional space, a nonzero smooth profile has infinite
total energy because it is uniform across an infinite transverse plane.

### Contrast 1: a source-free field need not be a traveling wave

A spatially and temporally constant electric field,

$$\mathbf E=E_0\hat x,\qquad \mathbf B=0,$$

has \(\partial F=0\) in a source-free region. A capacitor's boundary
charges can lie outside the region being described. The local statement
does not claim that a finite apparatus creates a uniform field throughout
all of space.

Its field square is \(F^2=E_0^2\), unlike the traveling field's zero square.
Maxwell's vacuum equation admits both configurations; their different
algebraic geometry will matter in the next chapter.

### Contrast 2: a component wave need not be a vacuum Maxwell field

Take the same profile but point the electric field along the propagation
direction:

$$
\mathbf E=E_0h(z-ct)\hat z,\qquad \mathbf B=0.
$$

The time and spatial second derivatives cancel, so \(\Box F=0\). Yet

$$\boldsymbol\nabla\cdot\mathbf E=E_0h'$$

does not vanish where the profile changes. It is not a vacuum solution.
Exercise 4 finds its nonzero conserved electric sources.

The first-order equation fixes both propagation and the constraints
relating field components. Its second-order consequence retains less
information.

## 1.5 Six exercises

Predict the physical answer before calculating. Full solutions are in
[chapter 1 solutions](solutions/01-one-field-solutions.md).

1. **Prediction — zero charge, changing field.** Let
   \(\mathbf E=E_0f(t/\tau)\hat x,\ \mathbf B=0,\ \tau>0\), with no
   spatial dependence. Can it be source-free for arbitrary \(f\)?
   Find the required charge and current, and check continuity.
2. **Derivation — why the second derivative is scalar.** Derive
   \(\partial^2=\Box\) using the symmetry of second derivatives.
   Then obtain charge continuity from \(\partial F=J\) by grade
   separation. State the regularity and frame assumptions.
3. **Translation — recover the four equations.** Derive
   \(\sigma_i^2=1\) and \(\gamma_0J=\rho/\epsilon_0-
   \mathbf j/(\epsilon_0c)\). Expand the observer form of Maxwell
   and identify its four relative sectors. Explain why the middle two
   are not different spacetime grades.
4. **Counterexample — a longitudinal traveling profile.** Show that
   \(\mathbf E=E_0h(z-ct)\hat z,\mathbf B=0\) obeys \(\Box F=0\).
   Calculate its electric sources and verify continuity. Which implication
   between Maxwell and the wave equation has failed?
5. **Assumption check — can electric current repair any residual?**
   Prescribe \(\mathbf E=0,\ \mathbf B=B_0g(t/\tau)\hat z\), uniformly
   in space, with \(B_0\ne0,\ \tau>0,\ g'\ne0\). Can any ordinary
   electric charge/current
   make these fixed fields satisfy Maxwell? Identify the obstructing
   equation and distinguish changing the fields from changing the source.
6. **Transfer — a wave in any direction.** For a constant unit
   \(\mathbf n\), a constant nonzero \(\mathbf e\) with
   \(\mathbf n\cdot\mathbf e=0\), and smooth \(h\), verify that
   \[
   \mathbf E=\mathbf e\,h(\mathbf n\cdot\mathbf r-ct),\qquad
   c\mathbf B=(\mathbf n\times\mathbf e)\,
   h(\mathbf n\cdot\mathbf r-ct)
   \]
   is a vacuum field. Relate it to a null spacetime direction and explain
   why a longitudinal component would spoil the conclusion wherever
   the profile varies.

## Further reading

These are established Maxwell and spacetime-algebra results. An independent
comprehensive treatment is J. Dressel, K. Y. Bliokh and F. Nori,
[Spacetime algebra as a powerful tool for electromagnetism](https://justindressel.com/papers/PhysRep.589.1.pdf),
*Physics Reports* **589**, 1–71 (2015),
[DOI 10.1016/j.physrep.2015.06.001](https://doi.org/10.1016/j.physrep.2015.06.001).
Relevant sections are 3.6 (relative frames), 5.1 (Maxwell's relative
expansion), 5.4 (waves), and 7 (sources and continuity). Field normalizations
differ between references; the [convention sheet](conventions.md) fixes ours.

The reusable method is now visible: choose an operation, keep track of its
geometric type, and interpret what the resulting identity requires. Next,
instead of differentiating the field, we will [square it](02-field-geometry.md).
