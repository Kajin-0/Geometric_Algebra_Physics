---
title: "Geometric Algebra and Electromagnetism"
subtitle: "Learning physics by choosing an operation on the field"
date: "First edition - Version 1.0.0 - 13 December 2026"
lang: en-US
---

# About this edition {#edition}

**First edition · Version 1.0.0 · 13 December 2026**

This book develops geometric algebra through a sequence of physical
questions about electromagnetism. Its starting point is ordinary
undergraduate vector calculus and Maxwell theory. Each new operation
is introduced because it answers a question about a field.

The course has a finite endpoint: analyze the closing standing-wave
configuration, choose the relevant operations, and explain both the
results and their assumptions. Five chapters supply the tools:

1. Differentiate one field equation to connect conservation and waves.
2. Square the field to classify its geometry and understand local energy.
3. Apply a product rule to discover which field changes are possible.
4. Combine fields to separate invariant geometry from energy interference.
5. Rotate a field or its representation, then distinguish connection
   from curvature.

Read the entrance and chapters in order. Each chapter has six exercises;
the complete worked solutions are collected after the capstone and
convention reference. Predict an answer before doing the algebra, and
state its physical meaning afterwards. The convention sheet is a
reference to consult as needed, not a prerequisite to memorize.

This assembled edition contains the required course. Optional source
sections remain available through the online chapters and the concept
map. Section numbers follow those stable sources: the jump from §4.2
to §4.4 marks the optional three-field investigation omitted here.
No omitted theorem is needed for the next required step.

The text teaches classical electromagnetism in flat spacetime, with
explicit local examples and scope statements. Established physics and
mathematics are credited in each chapter. The closing material-memory
example identifies an additional physical assumption; it is a doorway
to optional studies rather than a new required course.

The source, figure and derivation records are maintained in
[Geometric Algebra Physics](https://github.com/Kajin-0/Geometric_Algebra_Physics).


# Reading the field {#reading}

What should a mathematical language help us see?

For electromagnetism, a useful answer is a connection between things that
initially look separate: electric and magnetic fields, conservation and
propagation, radiation and local rest frames, interference and energy flow,
physical rotation and a rotating description.

This text develops geometric algebra by following those connections. We
will repeatedly choose an operation on a field, calculate its consequences,
and ask what the result means physically. The end of the core is a worked
analysis of a standing field using all five chapters.

## 1. What do you need before starting? {#reading-1-what-do-you-need-before-starting}

Assume familiarity with vectors, derivatives, Maxwell's equations, and the
basic idea of an inertial observer. Elementary special-relativistic language
is helpful. Geometric algebra is introduced as needed.

The [convention sheet](#conventions) collects notation, signs and units.
Use it as a reference while [chapter 1](#ch1) builds the
geometric product and the observer split step by step.

Three questions should accompany every calculation:

1. **What object is being manipulated?** A spacetime field, its components
   relative to an observer, an operator, or an internal material state?
2. **What operation is being applied?** A derivative, product, inverse,
   projection, or change of representation?
3. **What follows physically?** An invariant, a conservation law, an allowed
   field change, a required source, or a limitation of the stated data?

These questions prevent a compact notation from concealing an assumption.

## 2. What is the route through the book? {#reading-2-what-is-the-route-through-the-book}

| Chapter | Guiding question | Operation to learn | Result to explain in words |
|---|---|---|---|
| [1. One field, one equation](#ch1) | Why do charge conservation and waves come from one equation? | Differentiate and separate grades | Some grades must vanish; others describe propagation |
| [2. Squaring a field](#ch2) | Can the algebra tell whether the field has a local rest frame? | Square and invert | Nullity is a geometric degeneracy with a physical energy-flow meaning |
| [3. Changing a field](#ch3) | Which local changes preserve a vacuum field? | Apply the product rule; inspect inverse or kernel | A null traveling field permits profile freedom that a non-null common multiplier does not |
| [4. Combining fields](#ch4) | How can two light fields have zero total local energy flux? | Superpose and inspect mutual products | A linear field equation can have quadratic energy and invariant geometry |
| [5. Rotating a field](#ch5) | Why does a changing frame alter the derivative? | Rotate, differentiate, commute | A connection corrects for the frame; its curvature tests something further |

Then use the [field laboratory](#laboratory) to analyze one field
through the entire sequence. Advanced sections have explicit entry routes;
they can be skipped without losing the next core idea.

## 3. What does “one field” mean? {#reading-3-what-does-one-field-mean}

We use flat spacetime with signature $+---$, $x^0=ct$, and basis
$\gamma_\mu$. The geometric product of vectors is

$$ab=a\cdot b+a\wedge b.$$

Its scalar part measures their metric relation. Its bivector part represents
an oriented plane. A bivector is therefore not merely another name for an
ordinary spatial arrow.

Choose the observer $\gamma_0$. The relative spatial basis
$\sigma_i=\gamma_i\gamma_0$ squares to $+1$. Each $\sigma_i$ is a
spacetime bivector even though the observer uses it as a spatial direction.
This explains the apparently mixed notation

$$F=\mathbf E+Ic\mathbf B,\qquad
I=\gamma_0\gamma_1\gamma_2\gamma_3,\qquad I^2=-1.$$

The whole object $F$ is a spacetime bivector. The electric and magnetic
pieces are its decomposition relative to that observer.

An observer change can change $\mathbf E$ and $\mathbf B$. It does not
change the underlying physical field. A physical change of $F$ is a
different operation.

The complex vector $\mathbf Z=\mathbf E+ic\mathbf B$ will occasionally
translate the same calculations into familiar components. Here $i$
represents the action of $I$. It does not mean that a time-harmonic phasor
has been introduced.

## 4. Which distinctions should stay visible? {#reading-4-which-distinctions-should-stay-visible}

### Simple, null and invertible {#reading-simple-null-and-invertible}

For the field,

$$
F^2=p+Iq,\qquad
p=E^2-c^2B^2,\qquad q=2c\,\mathbf E\cdot\mathbf B.
$$

The pseudoscalar part is $F\wedge F=Iq$. In four dimensions a nonzero
bivector is simple, meaning a single wedge of two spacetime vectors, exactly
when that part vanishes.

Nullity is more restrictive: a nonzero null field has both $p=0$ and
$q=0$. Clifford invertibility instead asks whether $p^2+q^2\ne0$.
The following events, with $E_0>0$, separate the three questions:

| Fields at an event | $p/E_0^2$ | $q/E_0^2$ | Simple? | Null? | Invertible? |
|---|---:|---:|---|---|---|
| $\mathbf E=E_0\hat x,\ \mathbf B=0$ | 1 | 0 | Yes | No | Yes |
| $\mathbf E=E_0\hat x,\ c\mathbf B=E_0\hat y$ | 0 | 0 | Yes | Yes | No |
| $\mathbf E=E_0\hat x,\ c\mathbf B=E_0\hat x$ | 0 | 2 | No | No | Yes |

Do not replace “null” with “zero.” The second field has positive energy.
At the actual zero field, ratios such as energy flux divided by energy
density are undefined.

### Invariant square versus positive energy norm {#reading-invariant-square-versus-positive-energy-norm}

The complex translation makes the distinction especially concrete. For
$\mathbf Z=(1,i,0)$,

$$\mathbf Z\cdot\mathbf Z=1+i^2=0,\qquad
\mathbf Z^\dagger\mathbf Z=1+|i|^2=2.$$

The bilinear product measures invariant field geometry. The Hermitian
product supplies a positive observer-dependent norm. Their different
answers are physically useful.

### Energy flow versus a rest-frame boost {#reading-energy-flow-versus-a-rest-frame-boost}

The local energy density and Poynting vector are

$$u=\frac{\epsilon_0}{2}(E^2+c^2B^2),\qquad
\mathbf S=\epsilon_0c^2\mathbf E\times\mathbf B.$$

Chapter 2 derives

$$
\chi^2=u^2-\frac{|\mathbf S|^2}{c^2},\qquad
\mathbf v_{\rm rest}=\frac{\mathbf S}{u+\chi}.
$$

Here $\chi$ is the nonnegative root. The formula constructs a timelike
zero-flux observer only for a non-null field, $\chi>0$. For a nonzero
null field it would require speed $c$, so no such observer exists.

The energy-flow speed $|\mathbf S|/u$ and the observer boost
$|\mathbf v_{\rm rest}|$ are different quantities. Crossed fields with
$E=2cB$ give $0.8c$ and $0.5c$, respectively. Neither formula alone
describes the global motion of an arbitrary pulse or a signal in matter.

### An algebraic transformation versus a new solution {#reading-an-algebraic-transformation-versus-a-new-solution}

A transformation may preserve $F^2$ while failing Maxwell's differential
equation. The derivative acts on the transformation as well as on the field.

A position-dependent rotor used to change the description requires a
corresponding transformed derivative. A rotor used to change the physical
field at fixed laboratory coordinates requires a new Maxwell check.
If the residual has a magnetic-law part, an ordinary electric current
cannot repair it.

## 5. What are the recurring examples? {#reading-5-what-are-the-recurring-examples}

The examples are deliberately reused:

- **A uniform electric field** supplies a simple, non-null reference.
- **A single traveling wave** is nonzero and null, and exposes its
  annihilating propagation direction.
- **Two counterpropagating waves** reveal mutual invariants and a varying
  local energy flux.
- **A rotating frame** separates representation from physical change.

One additional example, a relaxing polarization with the electric field
clamped to zero, introduces material state at the end.

Before each calculation, predict what the relevant operation should reveal.
Afterwards, translate the answer into a sentence about the field. The same
example acquiring several complementary explanations is the intended
measure of progress.

## 6. What can the optional material studies teach? {#reading-6-what-can-the-optional-material-studies-teach}

The later investigations are organized around a few physical ideas:

**A symmetry can limit what can be inferred.** If an observable is unchanged
by a transformation, more precise measurements of that observable alone
cannot distinguish the related models. The light-and-geometry study makes
this concrete through conformal scaling.

**A zero can simplify a product rule.** In the scalar illustration
$D(x)=\varepsilon(x)E(x)$,

$$D'=\varepsilon'E+\varepsilon E'.$$

At a field node $E(x_0)=0$, the first term disappears while the second
can remain. This is the elementary idea behind much more elaborate
constitutive measurements. Actual preparation and measurement access are
additional physical questions.

**A field value need not specify the state of matter.** Polarization can
store history. Vanishing electric field does not automatically reset that
history.

**A finite effective model is a closure statement.** Internal motion can
remain in an observable subspace or couple out of it. Exterior products and
Gram matrices help describe that closure, but the relevant vector space is
then an internal-state space, not spacetime.

**Exact inference and stable inference differ.** A model may be uniquely
recoverable from ideal data while becoming difficult to distinguish from
another model within measurement error.

Each idea has an optional route in the
[concept map](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/CONCEPT_MAP.md). The full reconstruction protocols,
conditioning constants and continuum proofs remain there for a reader who
chooses that level of detail.

## 7. What marks completion of the core? {#reading-7-what-marks-completion-of-the-core}

You should be able to take the field in the closing laboratory, verify its
Maxwell equation, classify its local geometry, explain its energy flow, test
a proposed modulation, and describe it in a varying frame without inventing
new physical sources.

You should also be able to identify which claim is pointwise, which needs
an open region, and which would need information about a material,
boundary or measurement procedure.

Start with [One field, one equation](#ch1). The route has an
endpoint; the optional studies are available after it.


# 1. One field, one equation {#ch1}

**Core route.** Begin with the [reading map](#reading). This chapter
builds the algebra, expands Maxwell's equation, and follows one traveling
wave through the calculation. The [convention sheet](#conventions) is a
reference, and [six worked solutions](#solutions1)
complete the exercises. Next: [Squaring a field](#ch2).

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

Why do these two pieces fit together, and why can the smooth profile $h$
have any shape? By the end, we will see the geometric cancellation that
makes this possible.

We assume classical Maxwell theory with ordinary electric sources in flat
spacetime. The algebra expresses that physical law and exposes its
consequences; it does not replace the empirical premise.

## 1.1 Multiplication with geometry {#ch1-11-multiplication-with-geometry}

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

The wedge $a\wedge b$ is a **bivector**, an oriented plane element.
It records area and orientation without replacing the plane by a
perpendicular three-dimensional arrow. If the vectors are parallel, the
wedge vanishes. If they are orthogonal, the geometric product is entirely
a bivector.

The product is associative and distributes over addition. It need not
commute.

### Two calculations before introducing spacetime {#ch1-two-calculations-before-introducing-spacetime}

Temporarily work in an ordinary Euclidean plane with orthonormal unit
vectors $e_1,e_2$. Their algebra is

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

Reversing the order gives $ba=1+7e_1e_2$. Therefore

$$a\cdot b=1,\qquad a\wedge b=-7e_1e_2.$$

The area magnitude is $7$ in these coordinate units; the minus sign
specifies its orientation. Reversing the order preserves the scalar
overlap and reverses the oriented area.

The plane element itself has a useful square:

$$
(e_1e_2)^2=e_1e_2e_1e_2=-e_1^2e_2^2=-1.
$$

An object with square $-1$ can therefore arise from geometry. Later
chapters will use this fact for duality and rotations.

### What is a grade? {#ch1-what-is-a-grade}

A grade distinguishes the dimension of an oriented element. A scalar has
grade 0, a vector grade 1, a bivector grade 2, and a trivector grade 3.
In four dimensions there is also a grade-4 volume element.

A product can contain several grades. Equality of multivectors requires
equality of the coefficients of every independent basis element, so the
different grade parts must agree separately. This will be the mechanism
behind the conservation law.

## 1.2 A unified electromagnetic object {#ch1-12-a-unified-electromagnetic-object}

How can the observer's electric and magnetic vectors be parts of a single
spacetime object?

### Spacetime directions and an observer's spatial directions {#ch1-spacetime-directions-and-an-observers-spatial-directions}

Move now from the Euclidean example to spacetime. Choose an orthonormal
basis $\gamma_0,\gamma_1,\gamma_2,\gamma_3$, with

$$
\gamma_0^2=1,\qquad \gamma_i^2=-1,\qquad
\gamma_\mu\gamma_\nu=-\gamma_\nu\gamma_\mu\quad(\mu\ne\nu).
$$

This is the metric convention $+---$. The coordinate is $x^0=ct$, so
all four coordinates have units of length. The squared spacetime interval
is $c^2dt^2-dx^2-dy^2-dz^2$.

The symbols $\gamma_\mu$ label geometric basis vectors. We do not need
to represent them by matrices.

Choose $\gamma_0$ as the time direction of our inertial observer. Define

$$\sigma_i=\gamma_i\gamma_0.$$

Each $\sigma_i$ is a spacetime bivector containing that observer's time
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
$\mathbf a=a^i\sigma_i$ is represented by a spacetime bivector.

This distinction is essential: **“spatial vector relative to an observer”
and “spacetime vector” refer to different geometric roles.**

Define the oriented spacetime volume element

$$I=\gamma_0\gamma_1\gamma_2\gamma_3.$$

Anticommuting the basis factors gives

$$I^2=-1,\qquad \sigma_1\sigma_2\sigma_3=I.$$

The element $I$ commutes with even spacetime elements, including the
$\sigma_i$, and anticommutes with spacetime vectors. In the observer's
spatial algebra,

$$
\sigma_1\sigma_2=I\sigma_3,\qquad
\mathbf a\mathbf b=\mathbf a\cdot\mathbf b+
I(\mathbf a\times\mathbf b).
$$

The dot and cross products here are the familiar Euclidean products of
the three spatial components.

### Where do the six field components live? {#ch1-where-do-the-six-field-components-live}

Represent the electric and magnetic fields by

$$\mathbf E=E^i\sigma_i,\qquad \mathbf B=B^i\sigma_i,$$

and combine them:

$$\boxed{F=\mathbf E+Ic\mathbf B.}$$

The factor $c$ gives the two terms the same SI units.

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
single wedge $a\wedge b$. Chapter 2 will distinguish a simple bivector
from a general one.

The division into electric and magnetic pieces uses the chosen time
direction. Another observer makes a different division of the same
bivector. This is how electric and magnetic components can mix without
requiring a change of the physical field. Chapter 5 develops the
transformation machinery.

### Which derivative and which source? {#ch1-which-derivative-and-which-source}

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

Here $\rho$ and $\mathbf j$ are ordinary electric charge and current
density. If the conventional physical four-current is
$j_{\rm phys}=c\rho\gamma_0+j^i\gamma_i$, then
$J=j_{\rm phys}/(\epsilon_0c)$. This normalization matches our choice
to give $F$ electric-field units:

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

### Recover every familiar Maxwell equation {#ch1-recover-every-familiar-maxwell-equation}

We now perform the translation explicitly. Define the observer's gradient

$$\boldsymbol\nabla=\sum_i\sigma_i\partial_i.$$

Multiplication on the left by $\gamma_0$ gives

$$
\gamma_0\partial=c^{-1}\partial_t+\boldsymbol\nabla.
$$

The same multiplication on the source gives

$$
\gamma_0J
=\frac{\rho}{\epsilon_0}
-\frac{\mathbf j}{\epsilon_0c},
$$

because $\gamma_0\gamma_i=-\sigma_i$. The negative spatial-current sign
is part of the convention, not an optional choice.

For a relative vector field,

$$
\boldsymbol\nabla\mathbf a
=\boldsymbol\nabla\cdot\mathbf a+
I\boldsymbol\nabla\times\mathbf a.
$$

Apply that identity to both pieces of $F$. In particular,

$$
\boldsymbol\nabla(Ic\mathbf B)
=Ic\,\boldsymbol\nabla\cdot\mathbf B
-c\,\boldsymbol\nabla\times\mathbf B,
$$

where the minus sign comes from $I^2=-1$. The full result is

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
| Scalar | $\boldsymbol\nabla\cdot\mathbf E=\rho/\epsilon_0$ |
| Relative vector | $\boldsymbol\nabla\times\mathbf B-c^{-2}\partial_t\mathbf E=\mu_0\mathbf j$ |
| $I$ times a relative vector | $\boldsymbol\nabla\times\mathbf E=-\partial_t\mathbf B$ |
| $I$ times a scalar | $\boldsymbol\nabla\cdot\mathbf B=0$ |

We used $\mu_0=1/(\epsilon_0c^2)$ in the second row. These are Gauss's
electric law, Ampère–Maxwell's law, Faraday's law, and Gauss's magnetic law.

There are two different grade descriptions here. Before choosing the
observer, $\partial F$ had spacetime grades 1 and 3. After multiplication
by $\gamma_0$, we used scalar, vector, bivector and pseudoscalar sectors
of the observer's relative algebra. Their spacetime representatives have
grades $0,2,2,4$. In particular, the two middle rows are independent
parts of the spacetime bivector space, not different spacetime grades.

Source-free means $\rho=0$ **and** $\mathbf j=0$. Setting only the
charge density to zero removes the source in the first row; it does not
remove the current in the second. Exercise 1 makes the distinction concrete.

### A useful component dictionary {#ch1-a-useful-component-dictionary}

If we replace the action of $I$ on the field by a scalar imaginary $i$,
the same observer equations can be written with the complex vector

$$\mathbf Z=\mathbf E+ic\mathbf B:$$

$$
\boldsymbol\nabla\cdot\mathbf Z=\frac{\rho}{\epsilon_0},
\qquad
c^{-1}\partial_t\mathbf Z+i\boldsymbol\nabla\times\mathbf Z
=-\frac{\mathbf j}{\epsilon_0c}.
$$

This is the Riemann–Silberstein representation. It assumes no sinusoidal
time dependence: $\mathbf E$ and $\mathbf B$ remain the real fields at
each event. We will use it as a component dictionary when it makes a
calculation clearer.

## 1.3 What if we differentiate again? {#ch1-13-what-if-we-differentiate-again}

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

The wedge term is antisymmetric in $\mu,\nu$; the second derivatives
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

### The scalar part is charge conservation {#ch1-the-scalar-part-is-charge-conservation}

With our normalization,

$$
\partial\cdot J
=\frac1{\epsilon_0c}
\left(\partial_t\rho+\boldsymbol\nabla\cdot\mathbf j\right).
$$

Hence

$$\boxed{\partial_t\rho+\boldsymbol\nabla\cdot\mathbf j=0.}$$

For a fixed spatial region $V$, integration and the divergence theorem
give

$$
\frac{d}{dt}\int_V\rho\,dV
=-\oint_{\partial V}\mathbf j\cdot\hat n\,dA.
$$

Charge inside the region changes by current crossing its boundary. It is
constant when the net outward current is zero.

This is a compatibility condition of Maxwell's equation. An independently
prescribed pair $\rho,\mathbf j$ that violates it cannot be the ordinary
electric source of a smooth Maxwell field. The conclusion uses Maxwell's
physical law; it has not been obtained from algebra alone.

### The bivector part is the sourced wave equation {#ch1-the-bivector-part-is-the-sourced-wave-equation}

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
$\Box F=\Box\mathbf E+Ic\,\Box\mathbf B$ yields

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
choice $\Box=c^{-2}\partial_t^2-\nabla^2$.

When $J=0$,

$$\boxed{\Box F=0.}$$

Every field component then obeys the homogeneous wave equation. But this
is a consequence of the first-order Maxwell system, not an equivalent
replacement. Differentiation can lose information. The example below will
show exactly what can be lost.

## 1.4 How does an arbitrary profile become a light wave? {#ch1-14-how-does-an-arbitrary-profile-become-a-light-wave}

Return to

$$
\mathbf E=E_0h(\zeta)\hat x,\qquad
\mathbf B=\frac{E_0}{c}h(\zeta)\hat y,\qquad
\zeta=z-ct.
$$

Here $E_0$ is a constant field scale and $h$ is a smooth dimensionless
profile of the distance coordinate $\zeta$. A prime denotes a derivative
with respect to that argument. The planes of constant $\zeta$ move in
the positive $z$ direction at speed $c$.

### First check it in ordinary components {#ch1-first-check-it-in-ordinary-components}

Both divergences vanish: $E_x$ has no $x$ dependence and $B_y$ has no
$y$ dependence. The remaining derivatives are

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

Faraday and Ampère–Maxwell therefore hold with $\rho=\mathbf j=0$.
No differential equation for the shape of $h$ remains.

### What geometric cancellation produced that freedom? {#ch1-what-geometric-cancellation-produced-that-freedom}

Define

$$
\ell=\gamma_0+\gamma_3,\qquad
F_0=E_0(\sigma_1+I\sigma_2).
$$

The two signs in the spacetime metric give

$$\ell^2=\gamma_0^2+\gamma_3^2=1-1=0.$$

The nonzero vector $\ell$ is null. Also $I\sigma_2=\gamma_1\gamma_3$,
so the field amplitude factors:

$$
F_0=E_0\gamma_1(\gamma_0+\gamma_3)
=E_0\gamma_1\ell.
$$

Since $\ell$ anticommutes with $\gamma_1$,

$$
\ell F_0=-E_0\gamma_1\ell^2=0.
$$

The propagation direction annihilates the field amplitude.

Although $F_0$ is constant, it need not commute with the basis vectors
inside $\partial$. Write $F_0h=hF_0$, using the fact that $h$ is
a scalar. Then $\partial(hF_0)=(\partial h)F_0$: the derivative vector
appears on the left.

Finally $\partial\zeta=-\ell$, so the chain rule gives

$$
\boxed{
\partial[F_0h(\zeta)]
=-\ell F_0h'(\zeta)=0.
}
$$

The full vacuum equation holds for any smooth profile because the new
derivative factor multiplies the field to zero. This is the geometric
reason behind the component cancellations.

The same factorization also gives $F_0^2=0$, even though $F_0\ne0$.
The field is null as well as its propagation direction. Chapter 2 will
explain the energy meaning of this field square.

### Why is the characteristic speed $c$? {#ch1-why-is-the-characteristic-speed-c}

Consider the more general plane-profile candidate

$$F(x)=F_0g(k\cdot x),$$

where $F_0\ne0$ and the real spacetime vector $k\ne0$ are constant.
Require the profile to vary somewhere in the sampled phase interval.
Then

$$\partial F=kF_0g'=0\quad\Longrightarrow\quad kF_0=0.$$

Multiply on the left by $k$:

$$k^2F_0=0.$$

Because $k^2$ is a real scalar and $F_0\ne0$,

$$\boxed{k^2=0.}$$

Writing

$$
k=\frac{\omega}{c}\gamma_0+\kappa^i\gamma_i,\qquad
k\cdot x=\omega t-\boldsymbol\kappa\cdot\mathbf r,
$$

gives

$$\omega^2=c^2|\boldsymbol\kappa|^2.$$

The vacuum characteristic is lightlike. The equation $kF_0=0$ still
contains the polarization information; the scalar equation $k^2=0$
alone does not. For a future-directed wave it requires transverse electric
and magnetic amplitudes with $c\mathbf B_0=\mathbf n\times\mathbf E_0$,
where $\mathbf n=c\boldsymbol\kappa/\omega$. Exercise 6 checks this
for an arbitrary direction.

This plane-fronted field is an ideal local or periodic example. Extended
over all of three-dimensional space, a nonzero smooth profile has infinite
total energy because it is uniform across an infinite transverse plane.

### Contrast 1: a source-free field need not be a traveling wave {#ch1-contrast-1-a-source-free-field-need-not-be-a-traveling-wave}

A spatially and temporally constant electric field,

$$\mathbf E=E_0\hat x,\qquad \mathbf B=0,$$

has $\partial F=0$ in a source-free region. A capacitor's boundary
charges can lie outside the region being described. The local statement
does not claim that a finite apparatus creates a uniform field throughout
all of space.

Its field square is $F^2=E_0^2$, unlike the traveling field's zero square.
Maxwell's vacuum equation admits both configurations; their different
algebraic geometry will matter in the next chapter.

### Contrast 2: a component wave need not be a vacuum Maxwell field {#ch1-contrast-2-a-component-wave-need-not-be-a-vacuum-maxwell-field}

Take the same profile but point the electric field along the propagation
direction:

$$
\mathbf E=E_0h(z-ct)\hat z,\qquad \mathbf B=0.
$$

The time and spatial second derivatives cancel, so $\Box F=0$. Yet

$$\boldsymbol\nabla\cdot\mathbf E=E_0h'$$

does not vanish where the profile changes. It is not a vacuum solution.
Exercise 4 finds its nonzero conserved electric sources.

The first-order equation fixes both propagation and the constraints
relating field components. Its second-order consequence retains less
information.

## 1.5 Six exercises {#ch1-15-six-exercises}

Predict the physical answer before calculating. Full solutions are in
[chapter 1 solutions](#solutions1).

1. **Prediction — zero charge, changing field.** Let
   $\mathbf E=E_0f(t/\tau)\hat x,\ \mathbf B=0,\ \tau>0$, with no
   spatial dependence. Can it be source-free for arbitrary $f$?
   Find the required charge and current, and check continuity.
2. **Derivation — why the second derivative is scalar.** Derive
   $\partial^2=\Box$ using the symmetry of second derivatives.
   Then obtain charge continuity from $\partial F=J$ by grade
   separation. State the regularity and frame assumptions.
3. **Translation — recover the four equations.** Derive
   $\sigma_i^2=1$ and $\gamma_0J=\rho/\epsilon_0-
   \mathbf j/(\epsilon_0c)$. Expand the observer form of Maxwell
   and identify its four relative sectors. Explain why the middle two
   are not different spacetime grades.
4. **Counterexample — a longitudinal traveling profile.** Show that
   $\mathbf E=E_0h(z-ct)\hat z,\mathbf B=0$ obeys $\Box F=0$.
   Calculate its electric sources and verify continuity. Which implication
   between Maxwell and the wave equation has failed?
5. **Assumption check — can electric current repair any residual?**
   Prescribe $\mathbf E=0,\ \mathbf B=B_0g(t/\tau)\hat z$, uniformly
   in space, with $B_0\ne0,\ \tau>0,\ g'\ne0$. Can any ordinary
   electric charge/current
   make these fixed fields satisfy Maxwell? Identify the obstructing
   equation and distinguish changing the fields from changing the source.
6. **Transfer — a wave in any direction.** For a constant unit
   $\mathbf n$, a constant nonzero $\mathbf e$ with
   $\mathbf n\cdot\mathbf e=0$, and smooth $h$, verify that
   $$
   \mathbf E=\mathbf e\,h(\mathbf n\cdot\mathbf r-ct),\qquad
   c\mathbf B=(\mathbf n\times\mathbf e)\,
   h(\mathbf n\cdot\mathbf r-ct)
   $$
   is a vacuum field. Relate it to a null spacetime direction and explain
   why a longitudinal component would spoil the conclusion wherever
   the profile varies.

## Further reading {#ch1-further-reading}

These are established Maxwell and spacetime-algebra results. An independent
comprehensive treatment is J. Dressel, K. Y. Bliokh and F. Nori,
[Spacetime algebra as a powerful tool for electromagnetism](https://justindressel.com/papers/PhysRep.589.1.pdf),
*Physics Reports* **589**, 1–71 (2015),
[DOI 10.1016/j.physrep.2015.06.001](https://doi.org/10.1016/j.physrep.2015.06.001).
Relevant sections are 3.6 (relative frames), 5.1 (Maxwell's relative
expansion), 5.4 (waves), and 7 (sources and continuity). Field normalizations
differ between references; the [convention sheet](#conventions) fixes ours.

The reusable method is now visible: choose an operation, keep track of its
geometric type, and interpret what the resulting identity requires. Next,
instead of differentiating the field, we will [square it](#ch2).


# 2. Squaring a field {#ch2}

**Core route.** This chapter develops the field square, energy identity and
local rest observer in §§2.1–2.3, then puts them together in one worked
example with two contrasts. The optional projector reformulation remains in the
[online source](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/text/02-field-geometry.md). Keep the [convention sheet](#conventions)
available; [six worked solutions](#solutions2)
complete the chapter. Previous: [One field, one equation](#ch1).
Next: [Changing a field](#ch3).

Can algebra distinguish a field whose local energy flux has the lightlike
limit from one that an observer can see with no local energy flux?

Chapter 1 gave us a pure electric field and a traveling light wave. Both
can satisfy Maxwell's vacuum equation locally. Their field squares differ:

$$
(E_0\sigma_1)^2=E_0^2,\qquad
\bigl[E_0(\sigma_1+I\sigma_2)\bigr]^2=0.
$$

What physical information is contained in that difference?

Our central example lies between them:

$$
\mathbf E=2A\hat x,\qquad c\mathbf B=A\hat y,\qquad A\ne0.
$$

The fields are constant in a local region. Predict whether their energy
flux vanishes, whether a moving observer can make it vanish, and whether
that observer must move at the ratio of flux to energy density. We will
derive the answers: the ratio is $4c/5$, while one zero-flux observer
moves at $c/2$.

The algebraic statements below are pointwise. They apply to the field at
an event without first solving its spatial or temporal dependence.
Maxwell's differential equation remains necessary when we propose an
entire field configuration.

## 2.1 The square of the electromagnetic bivector {#ch2-21-the-square-of-the-electromagnetic-bivector}

What survives when the full electromagnetic field multiplies itself?

Use $F=\mathbf E+Ic\mathbf B$, where $I^2=-1$ and $I$ commutes
with the observer's relative vectors. Expand every term:

$$
\begin{aligned}
F^2
&=\mathbf E^2+Ic(\mathbf E\mathbf B+\mathbf B\mathbf E)
-c^2\mathbf B^2\\
&=(E^2-c^2B^2)+2Ic\,\mathbf E\cdot\mathbf B.
\end{aligned}
$$

The antisymmetric relative-vector products cancel. Define

$$
\boxed{
F^2=p+Iq,\qquad
p=E^2-c^2B^2,\qquad
q=2c\,\mathbf E\cdot\mathbf B.
}
$$

Both $p$ and $q$ have units of electric field squared. The answer has
spacetime grades 0 and 4. It contains neither a vector nor a bivector.

The same spacetime object $F$ may be split by different observers into
different electric and magnetic fields. Its scalar and oriented
four-volume parts do not depend on that split. Thus $p$ and $q$ are
invariant under proper Lorentz transformations, which preserve spacetime
orientation. Under an orientation reversal, $q$ is a pseudoscalar:
its sign reverses. Our orientation remains fixed throughout the core.

The invariants answer two different geometric questions. The scalar
compares electric and magnetic magnitudes. The pseudoscalar measures
their dot product. Either can vanish without the other vanishing.

### Simple, null and zero are different statements {#ch2-simple-null-and-zero-are-different-statements}

A nonzero bivector is **simple** if it is a single oriented plane element,
$F=a\wedge b$. For such a field,

$$F\wedge F=a\wedge b\wedge a\wedge b=0.$$

For the electromagnetic bivector, the spacetime grade-4 part of $F^2$
is precisely

$$F\wedge F=Iq.$$

In four-dimensional electromagnetism the converse also holds. Here is a
constructive proof. If $q=0$ and $\mathbf E\ne0$, choose ordinary
right-handed spatial axes with
$\mathbf E=e\hat x$, $c\mathbf B=b\hat y$; orthogonality makes this
possible, with $b=0$ allowed. Then

$$
F=e\gamma_1\gamma_0+b\gamma_1\gamma_3
=\gamma_1\wedge(e\gamma_0+b\gamma_3).
$$

It is one plane. If $\mathbf E=0$, a nonzero pure magnetic field is
already a spatial plane after choosing an axis along $\mathbf B$.
Hence, for nonzero $F$,

$$\boxed{F\text{ is simple}\quad\Longleftrightarrow\quad q=0.}$$

A nonzero field is **null** if its entire square vanishes:

$$
\boxed{
F^2=0
\quad\Longleftrightarrow\quad
p=q=0
\quad\Longleftrightarrow\quad
E=cB,\quad\mathbf E\cdot\mathbf B=0.
}
$$

A null field is therefore simple, but a simple field need not be null.
The pure electric field is an immediate example.

The zero field also has zero square. We reserve “null field” here for
the nonzero case, because a field carrying positive energy must be
distinguished from a field that vanishes.

### When can we divide by a field? {#ch2-when-can-we-divide-by-a-field}

The geometric product admits a two-sided inverse in the non-null case.
Since $I$ commutes with $F$,

$$
(p+Iq)(p-Iq)=p^2+q^2.
$$

If $p^2+q^2>0$, define

$$
\boxed{
F^{-1}=\frac{F(p-Iq)}{p^2+q^2}.
}
$$

Multiplication on either side gives one:

$$
FF^{-1}=F^{-1}F
=\frac{(p+Iq)(p-Iq)}{p^2+q^2}=1.
$$

Conversely, if $F^2=0$, an inverse would imply
$F=F^2F^{-1}=0$, and the zero field itself has no inverse.
For real electromagnetic fields these exhaust the possibilities.

| Nonzero field class | Condition | Simple? | Clifford inverse? |
|---|---|---|---|
| Simple, electric-dominated | $q=0,\ p>0$ | Yes | Yes |
| Simple, magnetic-dominated | $q=0,\ p<0$ | Yes | Yes |
| Null | $p=q=0$ | Yes | No |
| Nonsimple | $q\ne0$ | No | Yes |

“Clifford inverse” specifies the operation being inverted. For example,
$F=A\sigma_1$ has $F^{-1}=\sigma_1/A$, although the contraction map
$a\mapsto F\cdot a$ annihilates $\gamma_2$. The full product retains
information that a selected grade can discard. Do not transfer an
invertibility claim from one operation to another.

A useful check is the equal parallel pair
$\mathbf E=A\hat x,\ c\mathbf B=A\hat x$. Its scalar invariant
vanishes, but

$$p=0,\qquad q=2A^2,\qquad F^2=2IA^2\ne0.$$

It is nonsimple and invertible. Equal electric and magnetic magnitudes
alone do not make a field null.

## 2.2 From algebra to energy transport {#ch2-22-from-algebra-to-energy-transport}

How can the two invariants say something about a positive energy density?

For the vacuum electromagnetic field, in SI units, define

$$
u=\frac{\epsilon_0}{2}(E^2+c^2B^2),\qquad
\mathbf S=\epsilon_0c^2\mathbf E\times\mathbf B.
$$

The units are $\mathrm{J\,m^{-3}}$ for $u$ and
$\mathrm{W\,m^{-2}}$ for the Poynting vector $\mathbf S$.
Their physical roles can be checked directly with the Maxwell equations
from chapter 1:

$$
\begin{aligned}
\partial_t u
&=\epsilon_0\mathbf E\cdot\partial_t\mathbf E
+\epsilon_0c^2\mathbf B\cdot\partial_t\mathbf B\\
&=\epsilon_0c^2
\bigl(\mathbf E\cdot\nabla\times\mathbf B
-\mathbf B\cdot\nabla\times\mathbf E\bigr)-\mathbf j\cdot\mathbf E\\
&=-\nabla\cdot\mathbf S-\mathbf j\cdot\mathbf E.
\end{aligned}
$$

Thus

$$\boxed{\partial_tu+\nabla\cdot\mathbf S=-\mathbf j\cdot\mathbf E.}$$

Field energy changes through boundary flux and work on electric current.
In a source-free region the right side vanishes. We use the vacuum field
energy here; material energy and constitutive state need their own account.

### Derive the invariant energy identity {#ch2-derive-the-invariant-energy-identity}

Use the ordinary three-dimensional identity

$$
|\mathbf E\times\mathbf B|^2
=E^2B^2-(\mathbf E\cdot\mathbf B)^2.
$$

Then

$$
\begin{aligned}
u^2-\frac{|\mathbf S|^2}{c^2}
&=\frac{\epsilon_0^2}{4}
\left[(E^2+c^2B^2)^2
-4c^2\bigl(E^2B^2-(\mathbf E\cdot\mathbf B)^2\bigr)\right]\\
&=\frac{\epsilon_0^2}{4}
\left[(E^2-c^2B^2)^2+4c^2(\mathbf E\cdot\mathbf B)^2\right].
\end{aligned}
$$

Define the nonnegative quantity

$$
\boxed{
\chi=\sqrt{u^2-\frac{|\mathbf S|^2}{c^2}}
=\frac{\epsilon_0}{2}\sqrt{p^2+q^2}.
}
$$

Although $u$ and $\mathbf S$ depend on the observer, $\chi$ is
invariant. It has units of energy density. We call it the **proper
electromagnetic energy density**; §2.3 will show that, for a non-null
field, it is the energy density measured by a zero-flux observer and
the minimum over all observers at that event.

For $F\ne0$, the energy density is strictly positive. We may form

$$
\mathbf v_E=\frac{\mathbf S}{u},\qquad v_E=\frac{|\mathbf S|}{u}.
$$

The energy identity gives

$$
\boxed{
\frac{v_E^2}{c^2}=1-\frac{\chi^2}{u^2},\qquad
0\le v_E\le c.
}
$$

In particular,

$$
\boxed{
F\ne0:\qquad F^2=0\quad\Longleftrightarrow\quad v_E=c.
}
$$

The vanishing square is a geometric degeneracy with a precise energy
meaning. It does not mean that the energy density vanishes.

Here $\mathbf v_E$ is a local flux-to-density ratio, often called the
energy-flow velocity. It is not, in general, the velocity of a material
particle or the boost that removes the flux. Nor does a pointwise ratio
determine a pulse's global motion, a signal velocity in matter, or the
outgoing radiation of a complete apparatus. We will calculate the
zero-flux boost separately.

### Why does a null square not imply zero positive norm? {#ch2-why-does-a-null-square-not-imply-zero-positive-norm}

The complex-vector dictionary makes the distinction particularly clear.
For $\mathbf Z=\mathbf E+ic\mathbf B$, the bilinear product is

$$\mathbf Z\cdot\mathbf Z=p+iq.$$

It does not complex-conjugate either factor. The positive Hermitian
product does:

$$
\mathbf Z^\dagger\mathbf Z
=\sum_i Z_i^*Z_i=E^2+c^2B^2=\frac{2u}{\epsilon_0}.
$$

For a null amplitude
$\mathbf Z=A\hat x+iA\hat y$,

$$
\mathbf Z\cdot\mathbf Z=A^2-A^2=0,\qquad
\mathbf Z^\dagger\mathbf Z=2A^2>0.
$$

These products answer different questions: invariant field geometry and
positive energy in a chosen observer's frame. The Hermitian product is
not Lorentz invariant. Confusing the products would erase the physical
distinction we are trying to understand.

## 2.3 Squaring energy transport itself {#ch2-23-squaring-energy-transport-itself}

How do we find an observer who sees no energy flux, and what energy does
that observer measure?

The flux and density belong to the electromagnetic stress-energy map.
This is a linear map from a spacetime direction to an energy-momentum
vector. We will introduce it through its geometric product, verify its
laboratory meaning, and then square the map.

### What does the stress-energy sandwich contain? {#ch2-what-does-the-stress-energy-sandwich-contain}

For a spacetime vector $a$, define

$$
\boxed{
T(a)=\frac{\epsilon_0}{2}Fa\widetilde F
=-\frac{\epsilon_0}{2}FaF.
}
$$

The tilde is spacetime **reversion**: it reverses the order of vector
factors. For example,
$\widetilde{\gamma_1\gamma_0}=\gamma_0\gamma_1
=-\gamma_1\gamma_0$, so $\widetilde F=-F$ for every bivector.
This is different from complex conjugation of $\mathbf Z$.

Why is the output a vector? The product $FaF$ can have only odd
spacetime grades 1 and 3. Reversing it gives

$$\widetilde{FaF}=(-F)a(-F)=FaF.$$

Reversion preserves vectors and reverses trivectors. Thus its trivector
part is zero: the sandwich really does map vectors to vectors.

To check its energy interpretation, use
$\gamma_0F\gamma_0=-\mathbf E+Ic\mathbf B$. Multiplication gives

$$
\begin{aligned}
T(\gamma_0)\gamma_0
&=\frac{\epsilon_0}{2}
(\mathbf E+Ic\mathbf B)(\mathbf E-Ic\mathbf B)\\
&=\frac{\epsilon_0}{2}(E^2+c^2B^2)
+\epsilon_0c\,\mathbf E\times\mathbf B\\
&=u+\frac{\mathbf S}{c}.
\end{aligned}
$$

Consequently,

$$
\boxed{
T(\gamma_0)=u\gamma_0+\frac{S^i}{c}\gamma_i.
}
$$

The time coefficient is energy density; the spatial coefficients are
energy flux divided by $c$. The other inputs $T(\gamma_i)$ encode the
remaining momentum and stress components. $T$ is not scalar
multiplication by $u$.

One further algebraic property will be useful:

$$\boxed{a\cdot T(b)=T(a)\cdot b.}$$

It says the map is self-adjoint with respect to the spacetime metric.
To verify it, use the cyclicity of the scalar part of a product,
$\langle AB\rangle_0=\langle BA\rangle_0$. This identity follows by
expanding paired basis blades and extending linearly. Then

$$
a\cdot T(b)
=-\frac{\epsilon_0}{2}\langle aFbF\rangle_0
=-\frac{\epsilon_0}{2}\langle bFaF\rangle_0
=b\cdot T(a).
$$

No matrix representation is required.

### What happens when the map acts twice? {#ch2-what-happens-when-the-map-acts-twice}

Here $T^2(a)$ means $T(T(a))$, composition of maps. It is a different
operation from the field product $F^2$. Associativity gives

$$
\begin{aligned}
T^2(a)
&=\frac{\epsilon_0^2}{4}F^2a\,\widetilde F^{\,2}\\
&=\frac{\epsilon_0^2}{4}(p+Iq)a(p+Iq).
\end{aligned}
$$

The key sign now comes from a *spacetime* vector: $Ia=-aI$.
Thus $(p+Iq)a=a(p-Iq)$, and

$$
\boxed{
T^2(a)=\frac{\epsilon_0^2}{4}(p^2+q^2)a
=\chi^2a.
}
$$

This is the algebraic Rainich identity. A map containing energy,
momentum and stress becomes a scalar multiple of the identity when
applied twice. Its invariant scale is exactly the $\chi$ obtained
from the field square.

### Construct a rest observer directly {#ch2-construct-a-rest-observer-directly}

Represent an inertial observer by a dimensionless future timelike unit
vector

$$
w=\Gamma_v\left(\gamma_0+\frac{v^i}{c}\gamma_i\right),
\qquad
\Gamma_v=\frac1{\sqrt{1-|\mathbf v|^2/c^2}},
\qquad w^2=1.
$$

The corresponding physical four-velocity is $cw$. Choosing a frame
with time direction $w$, the same stress-energy calculation gives

$$
T(w)=u_w w+s_w,\qquad w\cdot s_w=0.
$$

Here $u_w=w\cdot T(w)$ is that observer's energy density. The spacelike
vector $s_w$ represents its Poynting vector divided by $c$.
The observer sees zero local energy flux exactly when $s_w=0$.

For a non-null field, $\chi>0$. Form

$$
N=T(\gamma_0)+\chi\gamma_0
=(u+\chi)\gamma_0+\frac{S^i}{c}\gamma_i.
$$

The squared-map identity immediately gives

$$
T(N)=T^2(\gamma_0)+\chi T(\gamma_0)=\chi N.
$$

Thus $N$ points along a direction whose image under $T$ has no
component perpendicular to it. We still need to prove this direction
can represent an observer. Its norm is

$$
\begin{aligned}
N^2
&=(u+\chi)^2-\frac{|\mathbf S|^2}{c^2}\\
&=(u+\chi)^2-(u^2-\chi^2)\\
&=2\chi(u+\chi)>0.
\end{aligned}
$$

Its time coefficient is positive. It is therefore future timelike, and
normalization gives

$$
\boxed{
w_{\rm rest}=
\frac{(u+\chi)\gamma_0+(S^i/c)\gamma_i}
{\sqrt{2\chi(u+\chi)}}.
}
$$

Since $T(w_{\rm rest})=\chi w_{\rm rest}$, this observer measures

$$u_{\rm rest}=\chi,\qquad \mathbf S_{\rm rest}=0.$$

Reading its spatial-to-time component ratio yields

$$
\boxed{\mathbf v_{\rm rest}=\frac{\mathbf S}{u+\chi}.}
$$

The speed is strictly below $c$ when $\chi>0$. We have constructed
the observer and verified its admissibility, rather than merely assuming
a zero-flux frame exists.

### Why is this the minimum measured energy? {#ch2-why-is-this-the-minimum-measured-energy}

For any future unit observer $w$, self-adjointness and the squared-map
identity imply

$$
[T(w)]^2=w\cdot T^2(w)=\chi^2.
$$

Using $T(w)=u_w w+s_w$, with $s_w\cdot w=0$, gives

$$u_w^2+s_w^2=\chi^2.$$

A vector perpendicular to a timelike vector is spacelike or zero, so
$s_w^2\le0$. The electromagnetic energy measured by any observer is
nonnegative:

$$u_w=\frac{\epsilon_0}{2}(E_w^2+c^2B_w^2)\ge0.$$

Therefore

$$
\boxed{
u_w\ge\chi,
\qquad
u_w=\chi\quad\Longleftrightarrow\quad s_w=0.
}
$$

For a non-null field the construction above attains the bound.
The proper energy density is the minimum measured energy density at
that event. This is a statement about local field energy, not the
invariant mass or total energy of an extended electromagnetic system.

### Why do the two velocities differ? {#ch2-why-do-the-two-velocities-differ}

The flux ratio and the rest boost are

$$
\mathbf v_E=\frac{\mathbf S}{u},
\qquad
\mathbf v_{\rm rest}=\frac{\mathbf S}{u+\chi}.
$$

For a nonzero field with nonzero flux and $\chi>0$, the second speed
is smaller. Writing $\beta_E=v_E/c$ and
$\beta_{\rm rest}=|\mathbf v_{\rm rest}|/c$,

$$
\boxed{
\beta_{\rm rest}
=\frac{\beta_E}{1+\sqrt{1-\beta_E^2}},
\qquad
\beta_E=\frac{2\beta_{\rm rest}}{1+\beta_{\rm rest}^2}.
}
$$

At $\beta_E=4/5$, the rest boost is $1/2$. For small nonzero
$\beta_E$, it is approximately $\beta_E/2$.

The reason is that stress-energy has two directional slots. For a fixed
observer $\gamma_0$, $T(\gamma_0)$ is a spacetime vector. When the
observer changes to $w$, the measured energy current becomes $T(w)$:
the input to the map changes as well. Merely transforming the components
of the old vector $T(\gamma_0)$ does not calculate the new observer's
energy density and flux.

Thus $\mathbf S/u$ need not obey the ordinary velocity-addition rule
for the motion of a particle. Keeping the full stress map is what
produces the correct zero-flux observer.

### Is the rest observer unique? {#ch2-is-the-rest-observer-unique}

Zero flux means $\mathbf E'\times\mathbf B'=0$. In a rest frame the
electric and magnetic vectors are parallel, or one vanishes. Choose
their common axis as $\gamma'_1$, and write

$$
F=(e+Ib)\sigma'_1,\qquad
\sigma'_1=\gamma'_1\gamma'_0,\qquad
\chi=\frac{\epsilon_0}{2}(e^2+b^2).
$$

The same sandwich simplifies to

$$T(a)=-\chi\,\sigma'_1a\sigma'_1.$$

Direct multiplication gives
$T(\gamma'_0)=\chi\gamma'_0$ and
$T(\gamma'_1)=\chi\gamma'_1$. Therefore the whole family

$$
w_\eta=\cosh\eta\,\gamma'_0+\sinh\eta\,\gamma'_1
$$

has $w_\eta^2=1$ and $T(w_\eta)=\chi w_\eta$.
The parameter $\eta$ is rapidity; the relative speed along this axis
is $c\tanh\eta$. All these observers see zero flux and energy density
$\chi$. Exercise 6 works out the pure electric example fully.

The formula $\mathbf S/(u+\chi)$ selects the boost along the original
Poynting vector. It does not claim a unique rest observer.

Everything here is local. A single constant observer that sees zero flux
throughout a region must satisfy $T_x(w)=\chi(x)w$ at every non-null
event in that region. Pointwise existence alone does not establish that
one such $w$ works everywhere.

## 2.4 A field seen by two different observers {#ch2-24-a-field-seen-by-two-different-observers}

What does the abstract rest construction do to a field we can calculate
completely?

### Worked example: crossed fields with unequal magnitudes {#ch2-worked-example-crossed-fields-with-unequal-magnitudes}

Return to the constant fields

$$
\mathbf E=2A\hat x,\qquad c\mathbf B=A\hat y,\qquad A\ne0.
$$

All derivatives vanish, so these are a vacuum Maxwell solution locally.
Their invariants and energy quantities are

$$
p=3A^2,\qquad q=0,\qquad
u=\frac52\epsilon_0A^2,
$$

$$
\mathbf S=2\epsilon_0cA^2\hat z,\qquad
\chi=\frac32\epsilon_0A^2.
$$

The field is simple and non-null. Its two velocities are

$$
\boxed{
\mathbf v_E=\frac45c\,\hat z,\qquad
\mathbf v_{\rm rest}=\frac12c\,\hat z.
}
$$

The observer formula reduces to

$$w_{\rm rest}=\frac{2\gamma_0+\gamma_3}{\sqrt3}.$$

We can determine the field seen by this observer without importing a
table of Lorentz field transformations. Factor the original field:

$$
\begin{aligned}
F
&=2A\sigma_1+IA\sigma_2\\
&=A\gamma_1(2\gamma_0+\gamma_3)\\
&=\sqrt3A\,\gamma_1w_{\rm rest}.
\end{aligned}
$$

The vector $\gamma_1$ is perpendicular to $w_{\rm rest}$ and squares
to $-1$. Therefore
$\sigma'_1=\gamma_1w_{\rm rest}$ is a unit relative spatial direction
for the new observer. The field contains only that electric component:

$$
\boxed{
\mathbf E'=\sqrt3A\hat x',\qquad
\mathbf B'=0.
}
$$

Its energy density is
$\epsilon_0|\mathbf E'|^2/2=3\epsilon_0A^2/2=\chi$, exactly as predicted.
The laboratory magnetic component belongs to a field that this moving
observer describes as purely electric.

The original nonzero $\mathbf S$ does not conflict with static energy:
both $\partial_tu$ and $\nabla\cdot\mathbf S$ vanish. A nonzero local
Poynting vector alone is not a criterion for outgoing radiation from a
complete source. Boundary conditions and the larger field configuration
are additional information.

### Contrast 1: a pure electric field {#ch2-contrast-1-a-pure-electric-field}

For $\mathbf E=A\hat x,\ \mathbf B=0$,

$$
F=A\sigma_1,\qquad
p=A^2,\quad q=0,\quad
u=\chi=\frac{\epsilon_0A^2}{2},\quad\mathbf S=0.
$$

The field is simple and invertible. The laboratory is already a rest
frame, and the selected boost is zero. Nevertheless, boosts along the
electric axis give other rest observers. “At rest with respect to the
field” specifies a family of observers rather than a unique one.

A pure magnetic field has the corresponding negative $p$, but still
positive $u=\chi$ and zero flux in its purely magnetic frame. The sign
of $p$ classifies the field geometry; it is not the sign of the energy.

### Contrast 2: a nonzero null traveling field {#ch2-contrast-2-a-nonzero-null-traveling-field}

Use the chapter-1 wave

$$
\mathbf E=A h(z-ct)\hat x,\qquad
c\mathbf B=A h(z-ct)\hat y.
$$

At an event with $h\ne0$,

$$
p=q=0,\qquad
u=\epsilon_0A^2h^2>0,\qquad
\mathbf S=cu\,\hat z,\qquad \chi=0.
$$

Every inertial observer agrees that the field is nonzero and null.
If some timelike observer had $\mathbf S_w=0$, the invariant energy
identity would require $u_w=0$. The positive energy formula would
then require both fields to vanish in that frame, contradicting $F\ne0$.
There is no timelike rest observer.

The expression $\mathbf S/(u+\chi)=c\hat z$ is algebraically defined
here, but it is not an admissible rest velocity. The normalization
$\sqrt{2\chi(u+\chi)}$ in the observer construction vanishes.

We can also see how the energy approaches its lower bound without reaching
it. Let $\ell=\gamma_0+\gamma_3$. Its null square and anticommutation
with $\gamma_1$ give

$$
\ell a\ell=2(\ell\cdot a)\ell,\qquad
\gamma_1\ell\gamma_1=\ell.
$$

Insert $F=Ah\,\gamma_1\ell$ and
$\widetilde F=Ah\,\ell\gamma_1$ in the sandwich. These two identities
reduce it to

$$T(a)=u\,\ell(\ell\cdot a).$$

For an observer moving along propagation,

$$
w_\beta=\frac{\gamma_0+\beta\gamma_3}{\sqrt{1-\beta^2}},
\qquad |\beta|<1,
$$

the measured energy is

$$
\boxed{
u_\beta=w_\beta\cdot T(w_\beta)
=u(\ell\cdot w_\beta)^2
=u\frac{1-\beta}{1+\beta}>0.
}
$$

It tends to zero as $\beta\to1^-$, but no timelike observer reaches
that limit. In the nonzero null case, $\chi=0$ is an unattained
infimum of observer energy densities.

At a profile zero, the situation is different: $F=0$, $u=0$, and
$\mathbf S=0$. Every observer then sees zero field and flux. Both
velocity ratios are undefined $0/0$; neither should be assigned $c$.
Exercise 5 compares these two sorts of event.

The wave is an ideal plane-fronted field. As in chapter 1, a nonzero
smooth profile extended across an infinite transverse plane does not
have finite total energy on all of space. The local identities do not
need that global idealization.

## 2.5 Six exercises {#ch2-25-six-exercises}

Use the [worked solutions](#solutions2) to
check both the calculations and their physical scope.

1. **Prediction — equal parallel fields.** Let
   $\mathbf E=A\hat x,\ c\mathbf B=A\hat x,\ A\ne0$.
   Predict whether the field is null, simple, invertible, and at rest
   in the laboratory. Calculate $p,q,u,\mathbf S,\chi$ and $F^{-1}$.
   Explain what $p=0$ and $\mathbf S=0$ each fail to imply.
2. **Derivation — square and energy.** Expand $F^2$ and derive
   $$
   u^2-\frac{|\mathbf S|^2}{c^2}
   =\frac{\epsilon_0^2}{4}(p^2+q^2).
   $$
   Prove the bound $v_E\le c$, with the precise equality condition.
   State where division by $u$ is allowed.
3. **Translation — two complex products.** Derive
   $\mathbf Z\cdot\mathbf Z=p+iq$ and
   $\mathbf Z^\dagger\mathbf Z=2u/\epsilon_0$. Evaluate both for
   $\mathbf Z=A\hat x+iA\hat y,\ A\ne0$. Why does a zero
   bilinear square not imply zero positive energy?
4. **Counterexample — static crossed fields.** For
   $\mathbf E=2A\hat x,\ c\mathbf B=A\hat y$, check vacuum Maxwell
   locally and calculate $v_E$ and the selected rest boost.
   Use the example to test whether nonzero $\mathbf S$ alone proves
   outgoing radiation, or whether $\mathbf S/u$ is the zero-flux
   boost velocity. Determine the rest-frame field magnitudes.
5. **Assumption check — zero versus nonzero null.** Take the
   chapter-1 wave with a smooth $h$ that has both a zero and a nonzero
   value. At each kind of event evaluate $F^2,u,\chi$, determine
   whether the velocity ratios are defined, and ask whether a timelike
   zero-flux observer exists. Explain why $\chi=0$ does not imply
   zero laboratory energy. What additional condition would one constant
   rest observer have to satisfy throughout a non-null region?
6. **Transfer — the whole rest-observer family.** For
   $F=A\sigma_1,\ A\ne0$, calculate $T(\gamma_\mu)$. Show that
   $w_\eta=\cosh\eta\,\gamma_0+\sinh\eta\,\gamma_1$ is a family of
   future unit zero-flux observers. Compare their energy with that of
   $w_\perp=\cosh\eta\,\gamma_0+\sinh\eta\,\gamma_2$.
   Identify the minimum energy and explain the nonuniqueness.

## Further reading {#ch2-further-reading}

The field invariants, stress-energy identity and local rest-observer
classification are established physics. Useful primary treatments are:

- J. Dressel, K. Y. Bliokh and F. Nori,
  [Spacetime algebra as a powerful tool for electromagnetism](https://justindressel.com/papers/PhysRep.589.1.pdf),
  *Physics Reports* **589**, 1–71 (2015), especially §§3.5, 5.3 and 7.5.1
  for bivectors, canonical fields and the stress-energy sandwich.
- J. J. Ferrando and J. A. Sáez,
  [On the Bel radiative gravitational fields](https://arxiv.org/pdf/1111.2755),
  §2. Despite the broader title, that section reviews the electromagnetic
  Rainich identity, rest observers and proper-energy minimum. Its metric
  signature differs from ours.
- G. Kaiser,
  [Electromagnetic inertia, reactive energy, and energy flow velocity](https://arxiv.org/abs/1105.4834),
  *Journal of Physics A* **44**, 345206 (2011), for the invariant energy
  combination and the local flux-to-density diagnostic.
- O. D. Johns,
  [Is Electromagnetic Field Momentum Due to the Flow of Field Energy?](https://arxiv.org/abs/2105.05355),
  for a detailed examination of the distinction between the flux ratio
  and a boost removing the Poynting vector.

The terminology “energy-flow velocity” must retain its specified
definition; it does not erase the distinction between the two velocities.
Our derivations fix all signs and SI factors through the
[shared conventions](#conventions).

We can now classify a field algebraically and construct a local observer
from its energy map. The next chapter asks what changes this geometry
permits: when does multiplying a vacuum field by a varying function
produce another vacuum field? The inverse and the null annihilating
direction will give different answers.


# 3. Changing a field {#ch3}

**Which changes of amplitude or electric–magnetic mixture preserve a
vacuum field?**

A plane wave can carry an arbitrary smooth pulse profile. Yet multiplying
a known field by an arbitrary function usually spoils Maxwell's equations.
The useful question is not just whether the field is null, but **which
derivatives of the multiplier the field can annihilate**.

**Core route.** Read §3.1 and the six core exercises, then continue to
[Combining fields](#ch4). Candidate-field compatibility and
§§3.2–3.4 remain optional extensions in the [online source](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/text/03-modulation.md). This chapter uses the inverse and
stress-energy map from [chapter 2](#ch2), with the
[shared conventions](#conventions).

We work in a fixed Cartesian inertial frame. Fields and multipliers are
$C^1$ on the open region being discussed; that is enough for the
first-order calculations below. The multipliers are dimensionless.
“Vacuum” means all four source-free Maxwell equations, not merely a
homogeneous wave equation.

**Make a prediction.** Start with constant perpendicular fields
$\mathbf E=E_0\hat x,\ c\mathbf B=E_0\hat y$. Which change is admissible:
a common factor $g((z-ct)/L)$, or a common factor $g(t/\tau)$?
Both preserve the field's null square at each event. Does that settle
whether they satisfy Maxwell?

## 3.1 Duality and local modulation {#ch3-31-duality-and-local-modulation}

### What does a real amplitude change cost? {#ch3-what-does-a-real-amplitude-change-cost}

Begin with a real scalar $f$. The ordinary product rule survives, with
its factor order visible:

$$
\begin{aligned}
\partial(fF)
&=\gamma^\mu\partial_\mu(fF)\\
&=\gamma^\mu(\partial_\mu f)F
 +f\gamma^\mu\partial_\mu F\\
&=(\partial f)F+f\,\partial F.
\end{aligned}
$$

If the base field satisfies $\partial F=0$, the entire Maxwell
residual of the changed field is therefore

$$\boxed{\partial(fF)=(\partial f)F.}$$

The residual tests how the proposed amplitude varies through spacetime.
A nonzero residual need not be an ordinary electric source: its vector
part supplies the electric-source sector, while its trivector part
measures failure of the magnetic equations.

For a non-null field, right multiplication by $F^{-1}$ immediately
forces $\partial f=0$ if the changed field is also vacuum. For a null
field, the inverse is unavailable. A nonzero gradient may instead lie in
the kernel of multiplication by $F$. We will turn that algebraic
possibility into a traveling pulse.

### What does a constant duality rotation change? {#ch3-what-does-a-constant-duality-rotation-change}

Because $I^2=-1$,

$$e^{I\theta}=\cos\theta+I\sin\theta.$$

The pseudoscalar commutes with the bivector $F$, so multiplication by
this factor gives

$$
\begin{aligned}
F'&=Fe^{I\theta}\\
&=(\mathbf E\cos\theta-c\mathbf B\sin\theta)
 +I(\mathbf E\sin\theta+c\mathbf B\cos\theta).
\end{aligned}
$$

Thus a **duality rotation** mixes the electric and scaled magnetic fields:

$$
\boxed{
\mathbf E'=\mathbf E\cos\theta-c\mathbf B\sin\theta,\qquad
c\mathbf B'=\mathbf E\sin\theta+c\mathbf B\cos\theta.
}
$$

If $\theta$ is constant, keeping the multiplier on the right makes the
vacuum symmetry immediate:

$$\partial F'=(\partial F)e^{I\theta}=0.$$

This is a change of field in the same observer frame. It is generally
not a change of observer. Squaring shows why:

$$
F'^2=(p+Iq)e^{2I\theta},
$$

$$
p'=p\cos2\theta-q\sin2\theta,\qquad
q'=p\sin2\theta+q\cos2\theta.
$$

A proper Lorentz change preserves $p$ and $q$, whereas duality
generally rotates their pair. For example, $\theta=\pi/2$ turns a pure
electric field into a pure magnetic field and reverses its nonzero $p$.

There is also a source restriction. For a field with ordinary electric
source $J$, the same constant change gives

$$
\partial F'=Je^{I\theta}=J\cos\theta+JI\sin\theta.
$$

The second term is a trivector. Consequently, vacuum duality is not
generally a symmetry of a prescribed ordinary-electric-source problem.
Calling every transformed residual an electric current would conceal
this distinction.

### Can energy reveal a local duality change? {#ch3-can-energy-reveal-a-local-duality-change}

Introduce the more general multiplier

$$h=a+Ib,\qquad a,b\ \text{real}.$$

Its two coefficients describe a scale and an electric–magnetic mixing.
The bivector $hF$ has real electric and magnetic components; no
time-harmonic or phasor assumption is involved.

For a spacetime vector $v$, anticommutation with $I$ gives

$$hvh=(a^2+b^2)v.$$

Also $\widetilde h=h$, because spacetime reversion leaves the
pseudoscalar unchanged. Using chapter 2's stress-energy map,

$$
\begin{aligned}
T_{hF}(v)
&=\frac{\epsilon_0}{2}(hF)v\,\widetilde{hF}\\
&=\frac{\epsilon_0}{2}F(hvh)\widetilde F\\
&=(a^2+b^2)T_F(v).
\end{aligned}
$$

Hence $u,\mathbf S,\chi$ all acquire the factor $a^2+b^2$.
A unit duality multiplier leaves the whole stress-energy map unchanged,
even if its angle varies from event to event.

That is a pointwise algebraic statement. It does **not** say that a
varying duality angle preserves Maxwell. Energy and flux do not retain
all the field information that a derivative can test.

### How does the full product rule work? {#ch3-how-does-the-full-product-rule-work}

Define $\bar h=a-Ib$, the conjugate in the scalar–pseudoscalar plane.
This is not spacetime reversion: $\widetilde h=h$.

Although $h$ commutes with $F$, it does not generally commute with a
spacetime vector:

$$\gamma^\mu h=\bar h\,\gamma^\mu.$$

Expand before moving any factors:

$$
\begin{aligned}
\partial(hF)
&=\gamma^\mu\big[
 (\partial_\mu a+I\partial_\mu b)F+h\,\partial_\mu F
 \big]\\
&=\big[\partial a+(\partial b)I\big]F+\bar h\,\partial F.
\end{aligned}
$$

The exact rule is

$$
\boxed{
\partial(hF)=
\big[\partial a+(\partial b)I\big]F+(a-Ib)\partial F.
}
$$

In particular, differentiating $Ib$ puts $I$ to the **right** of the
vector $\partial b$. Replacing this with $I\partial b$ reverses a
sign. Nor may we replace $\bar h\,\partial F$ by $h\,\partial F$
for a sourced base field.

When the base is vacuum, a proposed change remains vacuum precisely when

$$\boxed{\big[\partial a+(\partial b)I\big]F=0.}$$

This is the chapter's main test.

### Why does a non-null field forbid a varying common multiplier? {#ch3-why-does-a-non-null-field-forbid-a-varying-common-multiplier}

Suppose both $F$ and $hF$ are vacuum on a connected open region, and
$F$ is non-null everywhere there. Chapter 2 gives the two-sided inverse

$$F^{-1}=\frac{(p-Iq)F}{p^2+q^2}.$$

Multiply the main test on the right by it:

$$
\big[\partial a+(\partial b)I\big]FF^{-1}=0
\quad\Longrightarrow\quad
\partial a+(\partial b)I=0.
$$

The first term has spacetime grade 1 and the second grade 3. Independent
grades cannot cancel. Both gradients vanish, so connectedness gives

$$
\boxed{h=a_0+Ib_0\quad\text{throughout the region}.}
$$

This is **non-null modulation rigidity**. It restricts a common
multiplier applied to a specified solution. It does not say that every
non-null Maxwell field is spatially uniform or time independent.

The proof divides by $F$, never by $h$. It therefore includes
multipliers with zeros; the zero constant is allowed.

Where $h\ne0$, it is sometimes more intuitive to write locally

$$
h=e^{\alpha+I\theta},\qquad
\alpha=\log\sqrt{a^2+b^2}.
$$

A local phase branch supplies $\theta$. For a vacuum base, the same
product rule becomes

$$
\boxed{
\partial F'=
\big[\partial\alpha+(\partial\theta)I\big]F',
\qquad F'=hF.
}
$$

The Cartesian form $a+Ib$ remains valid at zeros. The exponential
form cannot represent a zero with finite real $\alpha$, and a single
phase branch need not exist around a whole loop.

If the base field is non-null only on a dense subset of a connected
region, the rigidity conclusion still holds for $C^1$ multipliers:
their gradients vanish on that dense set and hence everywhere by
continuity. An isolated null or zero sheet does not automatically give
independent freedom. In an open region where $F=0$, changing a
multiplier with support inside that region does not change the field.
Open regions of nonzero null field require the kernel analysis next.

These are smooth-field statements. Discontinuous masks must be tested
with their distributional derivatives; the smooth proof cannot simply
be applied across a jump.

### Worked anchor: why can a null wave carry any traveling profile? {#ch3-worked-anchor-why-can-a-null-wave-carry-any-traveling-profile}

Use the constant field already encountered in chapter 1:

$$
F_0=E_0(\sigma_1+I\sigma_2)
   =E_0\gamma_1\ell,\qquad
\ell=\gamma_0+\gamma_3,\qquad E_0\ne0.
$$

Here $\ell^2=0$, and $\ell$ anticommutes with $\gamma_1$. Therefore

$$\ell F_0=-E_0\gamma_1\ell^2=0.$$

This is a nonzero vector annihilating a nonzero field. It is possible
because the field is null and has no Clifford inverse.

Now let

$$
\zeta=z-ct,\qquad
h=a(\zeta)+Ib(\zeta),\qquad
F'=hF_0,
$$

with any real $C^1$ profiles $a,b$. The spacetime gradient of
$\zeta$ has just the required direction:

$$\partial\zeta=-\gamma_0-\gamma_3=-\ell.$$

A prime below denotes a derivative with respect to $\zeta$. Since
$\ell IF_0=-I\ell F_0=0$,

$$
\partial F'=-\ell(a'+Ib')F_0=0.
$$

The multiplier can vary because its derivatives enter directions that
the null field annihilates. This is an exact first-order statement,
without a slowly varying envelope approximation.

What fields does the result describe? Multiplication gives

$$
F'=E_0(a\sigma_1-b\sigma_2)
  +IE_0(b\sigma_1+a\sigma_2),
$$

so

$$
\boxed{
\mathbf E=E_0(a\hat x-b\hat y),\qquad
c\mathbf B=E_0(b\hat x+a\hat y).
}
$$

Both fields are transverse, and
$c\mathbf B=\hat z\times\mathbf E$. The two real profiles independently
specify the two transverse components of the electric field.

Check all four Maxwell equations in familiar language. The divergences
vanish because there are no longitudinal components and no transverse
coordinate dependence. The curl and time-derivative pairs are

$$
\nabla\times\mathbf E
=E_0(b'\hat x+a'\hat y)
=-\partial_t\mathbf B,
$$

$$
\nabla\times\mathbf B
=\frac{E_0}{c}(-a'\hat x+b'\hat y)
=\frac1{c^2}\partial_t\mathbf E.
$$

Thus the same arbitrary profiles pass both the geometric test and the
component test. Nothing forces them to be sinusoidal.

The energy interpretation follows directly:

$$
E^2=c^2B^2=E_0^2(a^2+b^2),\qquad
\mathbf E\cdot\mathbf B=0,
$$

$$
\boxed{
u=\epsilon_0E_0^2(a^2+b^2),\qquad
\mathbf S=cu\,\hat z,\qquad\chi=0.
}
$$

The energy profile moves in the $+\hat z$ direction with $\zeta$
fixed. Where $a=b=0$, the field and its energy vanish; the ratio
$\mathbf S/u$ and the polarization angle are then undefined.

Where the multiplier is nonzero, put $a=r\cos\theta,\ b=r\sin\theta$.
Then

$$
\mathbf E=E_0r(\cos\theta\,\hat x-\sin\theta\,\hat y).
$$

For this particular wave family, increasing the duality angle by
$\theta$ rotates the electric polarization by the spatial angle
$-\theta$ about $+\hat z$. This special correspondence does not make
a general duality operation an observer change. The pure-electric
example already disproves that identification.

The family includes arbitrary amplitude and polarization profiles along
the propagation coordinate. It is uniform across each transverse plane,
so it is an ideal plane-wave model rather than a localized finite-energy
beam.

### Contrast 1: can a pure electric field acquire an arbitrary profile? {#ch3-contrast-1-can-a-pure-electric-field-acquire-an-arbitrary-profile}

Take the non-null base $F_E=E_0\sigma_1$ and a real multiplier
$f(t,x,y,z)$. The prescribed observer fields are

$$\mathbf E'=E_0f\,\hat x,\qquad\mathbf B'=0.$$

Gauss's electric law and Ampère–Maxwell would require

$$
\rho=\epsilon_0E_0\,\partial_x f,\qquad
\mathbf j=-\epsilon_0E_0\,\partial_t f\,\hat x.
$$

But these equations do not exhaust Maxwell. Faraday's residual is

$$
\partial_t\mathbf B'+\nabla\times\mathbf E'
=E_0\big((\partial_z f)\hat y-(\partial_y f)\hat z\big).
$$

Ordinary electric sources can realize these fixed fields only when
$\partial_y f=\partial_z f=0$. Requiring vacuum also forces
$\partial_x f=\partial_t f=0$, recovering the inverse argument.

For example, $f=x/L$ gives a uniform charge density
$\rho=\epsilon_0E_0/L$. The changed field vanishes on $x=0$, but its
Maxwell residual remains nonzero there. A zero field value does not
erase its derivative. A purely temporal $f(t)$ instead requires an
electric current even though the charge density is zero.

### Contrast 2: can a null field be switched by a laboratory clock? {#ch3-contrast-2-can-a-null-field-be-switched-by-a-laboratory-clock}

Return to the constant null $F_0$, but use
$F'=g(t/\tau)F_0$, with $\tau>0$. This changes both fields everywhere
at the same laboratory time:

$$
\mathbf E'=E_0g(t/\tau)\hat x,\qquad
\mathbf B'=\frac{E_0}{c}g(t/\tau)\hat y.
$$

There are no spatial derivatives to balance the time derivatives.
The electric-source sector would require

$$
\rho=0,\qquad
\mathbf j=-\frac{\epsilon_0E_0}{\tau}g'(t/\tau)\hat x.
$$

Even that current cannot repair the prescribed pair, because

$$
\boxed{
\partial_t\mathbf B'+\nabla\times\mathbf E'
=\frac{E_0}{c\tau}g'(t/\tau)\hat y.
}
$$

Faraday's law fails wherever the gate changes. No ordinary electric
current appears in that equation.

Wherever $g\ne0$, the field remains null; its square also vanishes
at gate zeros. Nevertheless, Maxwell fails wherever $g'\ne0$.
The traveling factor $g((z-ct)/L)$ succeeds because
its spatial and temporal derivatives cancel. **Nullity supplies a
kernel; the multiplier still has to use it.**

### Can amplitude and duality changes cancel each other's residuals? {#ch3-can-amplitude-and-duality-changes-cancel-each-others-residuals}

The traveling construction does not classify every possible multiplier
of a null field. In particular, allowing both $a$ and $b$ can permit
transverse changes that a real multiplier cannot.

For the same constant $F_0$, translate to
$\mathbf Z_0=E_0(\hat x+i\hat y)$. The ordinary complex number $i$
represents $I$ in the observer's component equations. Write the
multiplier as $h=a+ib$ in this translation, and define

$$
C=\partial_xh+i\partial_yh,\qquad
D=\frac1c\partial_th+\partial_zh.
$$

Taking the divergence and curl of $h\mathbf Z_0$ gives

$$
\nabla\cdot(h\mathbf Z_0)=E_0C,
$$

$$
\frac1c\partial_t(h\mathbf Z_0)
+i\nabla\times(h\mathbf Z_0)
=E_0(D,\ iD,\ -C).
$$

These combine the same four real Maxwell equations derived in chapter 1.
The complete condition for this particular base field is therefore

$$\boxed{C=0,\qquad D=0.}$$

For real $h$, the real and imaginary parts force
$\partial_xh=\partial_yh=0$, together with
$\partial_th+c\partial_zh=0$. Locally, $h$ is a function of $z-ct$
alone.

For complex $h$, the transverse condition instead says

$$
\partial_xa=\partial_yb,\qquad
\partial_ya=-\partial_xb.
$$

These are the Cauchy–Riemann equations: at fixed propagation coordinate,
the transverse dependence must be complex-analytic in $x+iy$.
It is not an arbitrary smooth function of two transverse coordinates.
No complex-analysis theorem is needed to verify the following example.

Choose $L>0$ and, back in geometric algebra, let

$$h=\frac{x+Iy}{L}.$$

The multiplier obeys both conditions. It produces the static fields

$$
\boxed{
\mathbf E=\frac{E_0}{L}(x\hat x-y\hat y),\qquad
c\mathbf B=\frac{E_0}{L}(y\hat x+x\hat y).
}
$$

Both divergences and both curls vanish. The two pieces reveal the
mechanism particularly clearly:

$$
\partial\left(\frac{x}{L}F_0\right)
=\frac{E_0}{L}\ell,\qquad
\partial\left(\frac{Iy}{L}F_0\right)
=-\frac{E_0}{L}\ell.
$$

Each piece separately has a nonzero residual; their sum is vacuum.

There is no contradiction with grade separation. Before multiplication
by $F$, $\partial a$ and $(\partial b)I$ have different grades.
After multiplication by a null $F$, their resulting residuals can
occupy the same grades and cancel. Only an inverse would allow us to
remove $F$ and separate the original gradients.

The example is null off the axis $x=y=0$, and zero on that axis. Its
energy and flux are

$$
u=\frac{\epsilon_0E_0^2}{L^2}(x^2+y^2),\qquad
\mathbf S=cu\,\hat z.
$$

It grows transversely and has infinite total energy when extended over
all space. It serves as an exact local counterexample to the claim that
every admissible null-field multiplier depends only on a traveling
coordinate. It is not a localized beam construction.

For a general null field whose direction varies, even identifying the
pointwise kernel does not prove that it can be realized by a smooth
scalar gradient throughout a region. The optional twist discussion in
§3.3 addresses that extra compatibility question.

### Does rigidity forbid reshaping two waves independently? {#ch3-does-rigidity-forbid-reshaping-two-waves-independently}

Consider two oppositely traveling profiles:

$$
F=
A_+(z-ct)(\sigma_1+I\sigma_2)
+
A_-(z+ct)(\sigma_1-I\sigma_2).
$$

Here $A_+$ and $A_-$ are real electric-field amplitudes. Each term
is a vacuum solution by the traveling-profile calculation, with the
appropriate propagation direction. Maxwell's linearity makes their
sum a solution.

The observer fields are

$$
\mathbf E=(A_++A_-)\hat x,\qquad
c\mathbf B=(A_+-A_-)\hat y,
$$

and squaring gives

$$\boxed{F^2=4A_+A_-.}$$

Where both waves are nonzero, their sum is non-null. Nevertheless, each
constituent can have its own arbitrary traveling profile. Have we
contradicted rigidity? No: independent changes to the two constituents
are generally not expressible as one common multiplier $hF$ of a
specified original sum.

For a concrete check, equal constant constituents give
$F_{\rm base}=2E_0\sigma_1$. Multiplying this base by $a+Ib$ can
produce only an electric field along $x$ and a magnetic field along
$x$. Independently reshaping the constituents generally produces the
magnetic field along $y$ displayed above. It is a different operation.

The lesson is to specify the proposed change before asking what Maxwell
permits. Inversion constrains common multiplication; superposition
permits independent solutions to be added. Chapter 4 follows the energy
and invariant geometry of that addition.

## Six core exercises {#ch3-six-core-exercises}

Use the shared conventions, $E_0\ne0$, and $L,\tau>0$.
[Complete worked solutions](#solutions3) follow
the same order. A nonzero Maxwell residual must be separated into its
electric-source and magnetic-equation sectors.

1. **Prediction.** Apply the constant duality angle $\theta=\pi/2$
   to $F=E_0\sigma_1$. Find $\mathbf E',c\mathbf B',p',q',u',
   \mathbf S',\chi'$. Is the result vacuum? Explain why this is a
   change of field rather than merely a change of observer.

2. **Derivation.** Starting from $\gamma^\mu\partial_\mu(hF)$, derive
   the full product rule for $h=a+Ib$. Use it to prove common-multiplier
   rigidity on a connected non-null vacuum region. Does the argument
   require $h\ne0$?

3. **Translation.** For $F_0=E_0(\sigma_1+I\sigma_2)$ and
   $h=a(z-ct)+Ib(z-ct)$, derive both observer fields and check all four
   Maxwell equations. Find $u,\mathbf S$, and the relation between
   duality angle and spatial polarization angle. State what fails to be
   defined at a profile zero.

4. **Counterexample.** Multiply the same constant null field by
   $g(t/\tau)$. Calculate the charge and current required by the
   electric-source equations, and the residual in Faraday's law.
   Can ordinary electric sources realize this prescribed field pair
   where $g'\ne0$? Why does nullity not settle the question?

5. **Assumption check.** Let $F_0=E_0\sigma_1$ and $h=x/L$.
   Compute the full Maxwell residual, including on the zero plane.
   Does a zero of the multiplier evade rigidity? Explain the limitations
   of $h=e^{\alpha+I\theta}$, the role of connectedness and $C^1$
   regularity, and the extension to a dense non-null subset.

6. **Transfer.** Use $h=(x+Iy)/L$ with the constant null $F_0$.
   Verify all four vacuum equations and find $p,q,u,\mathbf S,\chi$.
   Show explicitly how the two multiplier pieces cancel their residuals.
   Contrast this with a real multiplier and explain why the example
   does not establish a finite-energy beam.

## Further reading for the core {#ch3-further-reading-for-the-core}

The global duality transformation and its source restriction are
established physics. Dressel, Bliokh and Nori,
[Spacetime algebra as a powerful tool for electromagnetism](https://justindressel.com/papers/PhysRep.589.1.pdf),
*Physics Reports* 589, 1–71 (2015), §§5.2 and 7.4, develop the spacetime
algebra account.

The multiplier rigidity, null exception and transverse complex condition
also have direct prior art: I. Bialynicki-Birula,
[Electromagnetic vortex lines riding atop null solutions of the Maxwell equations](https://arxiv.org/abs/physics/0309112)
(2003 preprint), equations (4)–(13), uses the Riemann–Silberstein
representation. The present derivation connects those facts to the
Clifford inverse and makes the regularity and operation-specific scope
explicit. These are teaching results, not a claim that geometric algebra
alone can obtain them or that their physics is new.

**The core route ends here.** Continue to
[4. Combining fields](#ch4). The [online source](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/text/03-modulation.md) preserves
the more demanding compatibility and quantitative extensions.


# 4. Combining fields {#ch4}

**How can two light fields combine into a field with a local rest frame?**

Each of two null fields has $|\mathbf S_i|=cu_i$. It is tempting to
expect the same relation for their sum. But Maxwell's equation is linear
in the field, while energy, momentum flow and field invariants are
quadratic. Their mutual products contain information that neither field
has by itself.

**Core route.** This edition includes §§4.1–4.2 and §§4.4–4.5,
followed by the six core exercises. Optional §4.3 and the later
angular/Fourier and classification results remain in the [online source](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/text/04-superposition.md). The [field laboratory](#laboratory)
later develops a standing-wave example across all five chapters.
The next core chapter is [Rotating a field](#ch5).

We use the [shared conventions](#conventions) and one fixed Cartesian
observer. All energy densities, directions and angles appearing together
refer to that observer. The formulas are instantaneous: no averaging
over an optical cycle or unmentioned phasor convention is used.
Fields are $C^1$ where differentiated. Algebraic statements at one event
need no assumption about total energy over all space.

**Make a prediction.** Two equal null fields have the same propagation
direction and the same polarization. Does their sum have twice the
energy density or four times? If one field is reversed, is the resulting
zero flux a nonzero field at rest? We will keep these questions distinct.

## 4.1 Two crossing radiation fields {#ch4-41-two-crossing-radiation-fields}

### Why does addition introduce mutual products? {#ch4-why-does-addition-introduce-mutual-products}

If $F_1,F_2$ are vacuum solutions, linearity gives

$$\partial(F_1+F_2)=\partial F_1+\partial F_2=0.$$

No multiplication is needed to establish this. But the square of the
sum is

$$
\boxed{
(F_1+F_2)^2=F_1^2+F_2^2+F_1F_2+F_2F_1.
}
$$

The last two terms describe the mutual field geometry.

For bivectors, a geometric product has spacetime grades 0, 2 and 4.
Define the brackets explicitly:

$$
\{F_1,F_2\}=F_1F_2+F_2F_1,\qquad
[F_1,F_2]=F_1F_2-F_2F_1,
$$

$$
K_{12}=\frac12\{F_1,F_2\},\qquad
C_{12}=\frac12[F_1,F_2],\qquad
F_1F_2=K_{12}+C_{12}.
$$

The anticommutator extracts the scalar and pseudoscalar together.
The commutator extracts the bivector. One way to see the grades is to
reverse the product:

$$\widetilde{F_1F_2}=\widetilde F_2\widetilde F_1=F_2F_1.$$

Reversion leaves grades 0 and 4 unchanged and reverses grade 2.
Thus the symmetric and antisymmetric combinations select precisely
those sectors.

Expanding $F_j=\mathbf E_j+Ic\mathbf B_j$ gives

$$
\boxed{
K_{12}=
(\mathbf E_1\cdot\mathbf E_2-c^2\mathbf B_1\cdot\mathbf B_2)
+Ic(\mathbf E_1\cdot\mathbf B_2+\mathbf E_2\cdot\mathbf B_1).
}
$$

Both parts matter. A scalar dot product alone would discard the second
mutual invariant.

### Which overlap describes geometry, and which describes energy? {#ch4-which-overlap-describes-geometry-and-which-describes-energy}

Use the observer's complex-vector translation

$$\mathbf Z_j=\mathbf E_j+ic\mathbf B_j.$$

As in chapter 3, $i$ represents the action of $I$ in this translation;
it is not an assumption of harmonic time dependence. Extending the
relative-vector product
$\mathbf a\mathbf b=\mathbf a\cdot\mathbf b+I(\mathbf a\times\mathbf b)$
to these complex coefficients gives the dictionary

$$
K_{12}\ \longleftrightarrow\ \mathbf Z_1\cdot\mathbf Z_2,
\qquad
C_{12}\ \longleftrightarrow\ i\,\mathbf Z_1\times\mathbf Z_2.
$$

The cross product here is extended bilinearly to complex components.
For a sign check, $\sigma_1\sigma_2=I\sigma_3$, while
$\sigma_2\sigma_1=-I\sigma_3$. Our full commutator is therefore
$[\sigma_1,\sigma_2]=2I\sigma_3$.

Now compare the two overlaps:

| Operation | Meaning |
|---|---|
| $\mathbf Z_1\cdot\mathbf Z_2$, with no conjugation | Mutual scalar–pseudoscalar contribution to $F^2$ |
| $\mathbf Z_1^\dagger\mathbf Z_2$, conjugating the first factor | Its real part gives energy interference in the chosen observer frame |

Indeed,

$$
u=\frac{\epsilon_0}{2}
(\mathbf Z_1+\mathbf Z_2)^\dagger(\mathbf Z_1+\mathbf Z_2)
=u_1+u_2+\epsilon_0\operatorname{Re}
(\mathbf Z_1^\dagger\mathbf Z_2).
$$

The corresponding flux also has mutual terms:

$$
\boxed{
\mathbf S=\mathbf S_1+\mathbf S_2
+\epsilon_0c^2
(\mathbf E_1\times\mathbf B_2+\mathbf E_2\times\mathbf B_1).
}
$$

Adding the two individual Poynting vectors alone would miss interference.

When both fields are null, $F_1^2=F_2^2=0$, so the total square is
$2K_{12}$. Chapter 2's proper energy density then becomes

$$
\chi=\frac{\epsilon_0}{2}|(F_1+F_2)^2|
=\epsilon_0|K_{12}|.
$$

Here $|s+It|=\sqrt{s^2+t^2}$ is the magnitude in the
scalar–pseudoscalar plane. It is not the positive energy norm
$\mathbf Z^\dagger\mathbf Z$.

### How does the crossing angle enter? {#ch4-how-does-the-crossing-angle-enter}

At a chosen event, take two nonzero null fields with propagation
directions

$$
\mathbf n_1=\hat z,\qquad
\mathbf n_2=\sin\varphi\,\hat x+\cos\varphi\,\hat z,
\qquad 0\le\varphi\le\pi.
$$

Choose transverse real unit vectors

$$
\mathbf e_1=\hat x,\qquad
\mathbf e_2=\cos\varphi\,\hat x-\sin\varphi\,\hat z.
$$

They obey $\mathbf n_i\times\mathbf e_i=\hat y$.
Every nonzero null field in either direction can be represented at
that event as

$$
\mathbf Z_1=A_1e^{i\theta_1}(\hat x+i\hat y),\qquad
\mathbf Z_2=A_2e^{i\theta_2}
(\cos\varphi\,\hat x-\sin\varphi\,\hat z+i\hat y),
$$

with $A_i>0$. Each has
$\mathbf Z_i\cdot\mathbf Z_i=0$,
$\mathbf Z_i^\dagger\mathbf Z_i=2A_i^2$, and
$u_i=\epsilon_0A_i^2$.

The bilinear overlap takes only one line:

$$
\mathbf Z_1\cdot\mathbf Z_2
=A_1A_2e^{i(\theta_1+\theta_2)}(\cos\varphi-1).
$$

Taking its magnitude gives

$$
\boxed{\chi=\sqrt{u_1u_2}(1-\cos\varphi).}
$$

Two nonzero null fields with distinct propagation directions therefore
have a non-null sum. A local rest observer exists for that sum, even
though neither constituent has one.

The individual $u_i$ and the angle are observer dependent, but this
combination equals the invariant $\chi$. Relative duality changes
rotate the total pair $p,q$ through their phase sum; their magnitude,
and hence $\chi$, is independent of those phases for two fields.

For equal individual densities $u_0$,

$$\frac{\chi}{2u_0}=\sin^2(\varphi/2).$$

| Crossing angle | $\chi/(2u_0)$ |
|---|---|
| $30^\circ$ | $(2-\sqrt3)/4\approx6.70\%$ |
| $90^\circ$ | $1/2$ |
| $180^\circ$ | $1$ |

The denominator is the sum of the separate densities. The actual density
of the combined field still contains interference, which we calculate next.

## 4.2 Can local energy flow stop? {#ch4-42-can-local-energy-flow-stop}

### What changes when we conjugate one factor? {#ch4-what-changes-when-we-conjugate-one-factor}

For the same crossing fields, the Hermitian overlap is

$$
\mathbf Z_1^\dagger\mathbf Z_2
=A_1A_2e^{i(\theta_2-\theta_1)}(1+\cos\varphi).
$$

Define $\delta=\theta_2-\theta_1$ using the transverse bases chosen
above. This is a relative duality angle in those bases, not an additional
basis-independent angle. The total energy density is

$$
\boxed{
u=u_1+u_2+\sqrt{u_1u_2}(1+\cos\varphi)\cos\delta.
}
$$

The bilinear overlap involved the phase **sum** and $1-\cos\varphi$.
The Hermitian overlap involves the phase **difference** and
$1+\cos\varphi$. Changing which factor is conjugated changes the
physical question answered by the calculation.

For $u>0$, chapter 2 then gives the local flux-to-density speed:

$$\frac{v_E}{c}=\sqrt{1-\frac{\chi^2}{u^2}}.$$

Its vanishing means $\mathbf S=0$ in this observer's frame. This is
not the velocity of either constituent wave.

### Worked anchor: two crossing fields with zero total flux {#ch4-worked-anchor-two-crossing-fields-with-zero-total-flux}

Let $A_1=A_2=A$, so each field separately has density
$u_0=\epsilon_0A^2$. Choose $\theta_1=0,\theta_2=\pi$.
Their actual components at the event are

$$
\begin{aligned}
\mathbf E_1&=A\hat x,&c\mathbf B_1&=A\hat y,\\
\mathbf E_2&=-A(\cos\varphi\,\hat x-\sin\varphi\,\hat z),
&c\mathbf B_2&=-A\hat y.
\end{aligned}
$$

The magnetic fields cancel. The electric fields add to

$$
\boxed{
\mathbf E=A[(1-\cos\varphi)\hat x+\sin\varphi\,\hat z],
\qquad \mathbf B=0.
}
$$

Consequently,

$$
E^2=2A^2(1-\cos\varphi),\qquad
p=2A^2(1-\cos\varphi),\qquad q=0,
$$

$$
\boxed{
u=\chi=u_0(1-\cos\varphi),\qquad \mathbf S=0.
}
$$

For every $0<\varphi\le\pi$, the result is a nonzero pure electric
field at that event. The laboratory observer is already a local rest
observer of the sum.

![Propagation directions, transverse bases, and magnetic cancellation for two equal null fields crossing at 60 degrees.](../text/figures/04-crossing-fields.svg)

*The figure shows the geometry at one event, with $\varphi=60^\circ$
and the common amplitude labeled $E_0=A$.
Each separate density is $u_0$, while the combined field has
$u=\chi=u_0/2$ and $\mathbf S=0$. The $+\hat y$ direction points
into the page when $x$ is right and $z$ is up.*

Where did the separate forward fluxes go? The mutual terms supply
exactly the needed cancellation:

$$
\mathbf S_1+\mathbf S_2
=\epsilon_0cA^2(\mathbf n_1+\mathbf n_2),
$$

$$
\epsilon_0c^2
(\mathbf E_1\times\mathbf B_2+\mathbf E_2\times\mathbf B_1)
=-\epsilon_0cA^2(\mathbf n_1+\mathbf n_2).
$$

There is no failure of linear superposition. The linear field sum
produces a quadratic stress-energy map with cross terms.

These local field values can occur in vacuum plane waves: take constant
$A_i$ and phases
$\theta_i=k(\mathbf n_i\cdot\mathbf x-ct)+\theta_{i0}$.
The traveling-profile argument from chapters 1 and 3 applies in each
direction. Appropriate phase constants realize the displayed event.
A local cancellation condition does not by itself specify the total
energy, boundary flux or time evolution of an entire pulse.

### Exactly when is the laboratory flux zero? {#ch4-exactly-when-is-the-laboratory-flux-zero}

The general formulas yield a useful sum of nonnegative terms:

$$
\begin{aligned}
u-\chi
&=u_1+u_2-2\sqrt{u_1u_2}
 +\sqrt{u_1u_2}(1+\cos\varphi)(1+\cos\delta)\\
&=\boxed{
(\sqrt{u_1}-\sqrt{u_2})^2
+2\sqrt{u_1u_2}(1+\cos\varphi)\cos^2(\delta/2).
}
\end{aligned}
$$

For $u_i>0$, this gives all cases:

| Crossing angle | Condition for $\mathbf S=0$ | Nature of the total field |
|---|---|---|
| $0<\varphi<\pi$ | $u_1=u_2$ and $\delta=\pi\pmod{2\pi}$ | Nonzero, non-null; laboratory frame is a local rest frame |
| $\varphi=\pi$ | $u_1=u_2$, with any $\delta$ | Nonzero, non-null; laboratory frame is a local rest frame |
| $\varphi=0$ | $u_1=u_2$ and $\delta=\pi\pmod{2\pi}$ | Complete cancellation, $u=0$ |

Thus a field at rest and the absence of a field are different endpoints.

### Contrast 1: same direction, strong interference, zero invariant {#ch4-contrast-1-same-direction-strong-interference-zero-invariant}

Take $F_1=E_0(\sigma_1+I\sigma_2)$ and
$F_2=e^{I\delta}F_1$. They are co-propagating null fields. Since
$F_1^2=0$,

$$F_1F_2=F_2F_1=0,\qquad(F_1+F_2)^2=0.$$

Nevertheless, their energy interference is generally nonzero:

$$
\boxed{
u=4u_0\cos^2(\delta/2),\qquad
\mathbf S=cu\,\hat z,\qquad \chi=0,
\quad u_0=\epsilon_0E_0^2.
}
$$

At $\delta=0$, the amplitude doubles and the energy density quadruples.
At $\delta=\pi$, the fields cancel completely. The ratio
$\mathbf S/u$ is undefined at cancellation; it is not a zero-speed
ratio for a nonzero field.

This example makes the distinction between overlaps unavoidable.
A zero bilinear overlap does not mean zero energy interference.
The separate $u_i$ describe the components taken alone. Conservation
uses the full $u,\mathbf S$, including cross terms and any sources or
boundary flux involved in preparing the field.

### Contrast 2: opposite directions with unequal profiles {#ch4-contrast-2-opposite-directions-with-unequal-profiles}

Return to the real traveling profiles at the end of chapter 3:

$$
F=f_+(z-ct)(\sigma_1+I\sigma_2)
 +f_-(z+ct)(\sigma_1-I\sigma_2).
$$

The amplitudes $f_\pm$ have electric-field units and may have either
sign. At the event being analyzed,

$$
\mathbf E=(f_++f_-)\hat x,\qquad
c\mathbf B=(f_+-f_-)\hat y.
$$

The electric and magnetic cross terms cancel in the energy density.
Direct calculation gives

$$
p=4f_+f_-,\qquad q=0,\qquad
u=\epsilon_0(f_+^2+f_-^2),
$$

$$
\mathbf S=\epsilon_0c(f_+^2-f_-^2)\hat z,\qquad
\chi=2\epsilon_0|f_+f_-|.
$$

For nonzero total field,

$$
\mathbf v_E
=c\frac{f_+^2-f_-^2}{f_+^2+f_-^2}\hat z.
$$

Where both profiles are nonzero, $\chi>0$, and the particular
zero-flux boost selected in chapter 2 is

$$
\boxed{
\mathbf v_{\rm rest}
=\frac{\mathbf S}{u+\chi}
=c\frac{|f_+|-|f_-|}{|f_+|+|f_-|}\hat z.
}
$$

For $f_+=3E_0/2,\ f_-=E_0/2$, the total is the earlier
crossed-field example:
$\mathbf E=2E_0\hat x,\ c\mathbf B=E_0\hat y$.
Its flux-to-density speed is $4c/5$, while the boost removing that
flux is only $c/2$.

If one profile vanishes and the other does not, the total becomes null.
The formal light-speed limit of the rest-boost expression then ceases
to describe a timelike observer. If both vanish, energy and flux vanish
and their ratio is undefined. The field laboratory will use these
distinctions to analyze an entire standing-wave pattern.

## 4.4 When do fields commute? {#ch4-44-when-do-fields-commute}

What does the vanishing of the other part of the geometric product tell
us? Our dictionary gives

$$
[F_1,F_2]\ \longleftrightarrow\
2i\,\mathbf Z_1\times\mathbf Z_2.
$$

For $\mathbf Z_1\ne0$, a zero complex cross product means the two
vectors are proportional over the complex numbers. To prove this,
choose any nonzero component of $\mathbf Z_1$; the cross-product
equations force the same ratio in each other component. Therefore

$$
\boxed{
[F_1,F_2]=0
\quad\Longleftrightarrow\quad
F_2=(a+Ib)F_1,
\qquad F_1\ne0.
}
$$

This is an algebraic statement at an event. It does not initially say
that $a,b$ are constant.

For smooth fields, the multiplier is itself smooth wherever $F_1\ne0$.
An explicit observer formula is

$$
a+ib=
\frac{\mathbf Z_1^\dagger\mathbf Z_2}
     {\mathbf Z_1^\dagger\mathbf Z_1}.
$$

The denominator is strictly positive there, even if the base field is
null. No Clifford inverse was used to reconstruct this multiplier.

Now add the field equation. If both fields are vacuum and $F_1$ is
non-null throughout a connected region, chapter 3 forces $a,b$ to be
constant. **Pointwise commutation plus the differential law gives
regional rigidity.**

The null exception remains visible: a constant null $F_1$ commutes
with $a(z-ct)F_1$, and both can be vacuum with a varying $a$.
At $F_1=0$, every bivector commutes with it, so the proportionality
statement requires its explicit nonzero hypothesis.

## 4.5 The sandwich product {#ch4-45-the-sandwich-product}

### What does placing one field on both sides of another do? {#ch4-what-does-placing-one-field-on-both-sides-of-another-do}

Let $A,B$ be bivectors and set

$$K=\frac12(AB+BA).$$

The scalar–pseudoscalar $K$ commutes with both. Multiply
$AB+BA=2K$ on the left by $A$:

$$A^2B+ABA=2KA.$$

Rearranging gives the elementary sandwich identity

$$\boxed{ABA=2KA-A^2B.}$$

This also proves that $ABA$ is a bivector: a scalar–pseudoscalar
factor times a bivector is again a bivector.

When using the sandwich as a map of physical fields, we take $A$
dimensionless, obtained if necessary by dividing a reference field by a
fixed field scale. Then $B$ and $ABA$ have the same units.
The normalized map below is independent of that choice of scale.

### What does the inverse allow for a non-null reference? {#ch4-what-does-the-inverse-allow-for-a-non-null-reference}

If $A^2\ne0$, divide by its scalar–pseudoscalar square:

$$
\boxed{
M_A(B)=ABA^{-1}=\frac{2K}{A^2}A-B.
}
$$

Applying the map twice gives

$$M_A(M_A(B))=A^2BA^{-2}=B.$$

Such a map is called an **involution**: two applications return the input.
It also preserves the input's two field invariants:

$$
(M_A(B))^2=AB^2A^{-1}=B^2,
$$

because $B^2$ is scalar–pseudoscalar and commutes with $A$.

Choose $A=\sigma_3$. Direct multiplication yields

$$
M_A(\sigma_1)=-\sigma_1,\qquad
M_A(\sigma_2)=-\sigma_2,\qquad
M_A(\sigma_3)=\sigma_3.
$$

Since $I$ commutes with $A$, the same signs apply to the magnetic
basis $I\sigma_i$. Thus both $\mathbf E$ and $\mathbf B$ undergo a
spatial half-turn about $z$.

More generally, in a local rest frame of non-null $A$, its electric and
magnetic vectors share an axis. Choosing that axis as $z$ gives
$A=(a+Ib)\sigma_3$. The nonzero scalar–pseudoscalar factor cancels from
$ABA^{-1}$, leaving the same half-turn in that frame.

This describes the field components at an event. Coordinates and the
spacetime argument of a field have not yet been transformed.

### What survives when the reference is null? {#ch4-what-survives-when-the-reference-is-null}

For nonzero null $A$, there is no inverse and no normalized map $M_A$.
The unnormalized map instead obeys

$$N_A(B)=ABA=2KA.$$

Every output is a scalar–pseudoscalar multiple of $A$, so it is null
or zero. These outputs fill a line over the complex scalars.
To check that the map is nonzero, choose
$\mathbf Z_B=E_*\overline{\mathbf Z_A}$ in the complex-vector
translation, where $E_*>0$ supplies field units.
Then $K$ is positive and nonzero. Complex scaling reaches any multiple
of that output. The map's complex rank is one, or equivalently its real
rank is two.

But applying the map twice annihilates every input:

$$
\boxed{N_A^2(B)=A(ABA)A=A^2BA^2=0.}
$$

It is **nilpotent**, not a projector. A projector would leave its output
unchanged on a second application. Here a nonzero first output is sent
to zero. Exercise 6 supplies an explicit input.

These are statements about an algebraic map, not a construction of an
optical device or a guarantee of Maxwell preservation.

### Does preserving the field square preserve Maxwell? {#ch4-does-preserving-the-field-square-preserve-maxwell}

Take the constant reference $A=\sigma_3$ and a vacuum wave moving in
the $+x$ direction:

$$
B=E_0h(x-ct)(\sigma_2+I\sigma_3),
$$

where $h$ is any real $C^1$ dimensionless profile and $E_0>0$.
Here the plain symbol $B$ denotes a field bivector; bold
$\mathbf B$ below denotes the magnetic vector.

Its components are
$\mathbf E=E_0h\,\hat y,\ c\mathbf B=E_0h\,\hat z$.
They have the correct relation
$c\mathbf B=\hat x\times\mathbf E$.

The sandwich rotates the components:

$$
B'=M_A(B)=E_0h(x-ct)(-\sigma_2+I\sigma_3).
$$

It preserves $B'^2=B^2=0$. However, the profile still travels with
$x-ct$. Wherever $h\ne0$, the new electric and magnetic components
give flux in the opposite direction.

Write $h'=dh/d(x-ct)$. Differentiation exposes the problem:

$$
\boxed{
\partial B'=2E_0h'(-\gamma_2+\gamma_0\gamma_1\gamma_2).
}
$$

The vector part would require

$$\rho=0,\qquad
\mathbf j=-2\epsilon_0cE_0h'\,\hat y.$$

The trivector part is the independent Faraday residual

$$
\boxed{
\partial_t\mathbf B'+\nabla\times\mathbf E'
=-2E_0h'\,\hat z.
}
$$

Ordinary electric current cannot remove that residual. Thus the
transformed pair fails Maxwell wherever $h'\ne0$, despite having the
same field square and the same pointwise energy density as the input.
A constant profile is the expected exception.

A complete spatial half-turn also rotates where the field is sampled.
It replaces the argument $x-ct$ by $-x-ct$:

$$
B_{\rm rot}=E_0h(-x-ct)(-\sigma_2+I\sigma_3).
$$

Now the wave travels in $-x$, with
$c\mathbf B_{\rm rot}=(-\hat x)\times\mathbf E_{\rm rot}$.
All four vacuum Maxwell equations hold. The worked solution checks
the spatial and temporal derivatives explicitly.

A transformation of field values and a transformation of a whole field
through spacetime are different operations. Chapter 5 makes that
distinction systematic using rotors, and then asks what changes when
the rotation itself varies from point to point.

## Six core exercises {#ch4-six-core-exercises}

Use the shared conventions and $E_0>0$. All overlaps refer to
instantaneous fields in one observer frame. The
[complete worked solutions](#solutions4)
follow the same order.

1. **Prediction.** Let $F_1=E_0(\sigma_1+I\sigma_2)$ and
   $F_2=e^{I\delta}F_1$, with constant $\delta$. Find
   $F_1F_2,u,\mathbf S,\chi$ for the sum. Compare $\delta=0$
   and $\delta=\pi$, including the meaning of $\mathbf S/u$.
   Why does zero bilinear overlap not imply zero energy interference?

2. **Derivation.** For two general fields, derive the scalar and
   pseudoscalar parts of $K_{12}=(F_1F_2+F_2F_1)/2$, and the
   square of their sum. Translate $K_{12}$ and the energy cross
   term into their two different complex overlaps. Derive the
   commutator's factor $2i$ and prove the commuting-multiplier
   criterion where $F_1\ne0$.

3. **Translation.** Add the real traveling profiles
   $f_+(z-ct)(\sigma_1+I\sigma_2)$ and
   $f_-(z+ct)(\sigma_1-I\sigma_2)$. Find
   $\mathbf E,c\mathbf B,p,q,u,\mathbf S,\chi,\mathbf v_E$, and
   the selected local rest boost wherever it exists.
   At $f_+=3E_0/2,\ f_-=E_0/2$, recover the chapter-2 values
   $v_E=4c/5$ and $v_{\rm rest}=c/2$.
   Distinguish one vanishing profile from two.

4. **Counterexample.** With dimensionless $A=\sigma_3$, apply
   $M_A(B)=ABA^{-1}$ to
   $B=E_0h(x-ct)(\sigma_2+I\sigma_3)$.
   Check its null square and calculate the electric-source sector
   and Faraday residual. Can ordinary electric current make the
   prescribed transformed pair a Maxwell solution where $h'\ne0$?
   Check how replacing the argument by $-x-ct$ repairs it.

5. **Assumption check.** Starting from the crossing formulas for $u$
   and $\chi$, derive the sum-of-squares expression for $u-\chi$.
   With $u_i>0$, classify all zero-flux cases for
   $0<\varphi<\pi,\ \varphi=\pi,\ \varphi=0$.
   Which case has no remaining field? What does this local calculation
   leave undecided about a whole pulse or its total energy?

6. **Transfer.** Derive $ABA=2KA-A^2B$. Then take the dimensionless
   null $A=\sigma_1+I\sigma_2$ and
   $B=E_0(\sigma_1-I\sigma_2)$. Find $K,N_A(B),N_A^2(B)$.
   Explain the complex-line image and why the map is not a projector.
   Contrast it with the non-null normalized involution.

## Further reading for the core {#ch4-further-reading-for-the-core}

- Dressel, Bliokh and Nori, [Spacetime algebra as a powerful tool for electromagnetism](https://justindressel.com/papers/PhysRep.589.1.pdf), *Physics Reports* 589, 1–71 (2015), §§3.5.2, 3.6.1 and 3.7: bivector products, cross products and transformations. Their commutator bracket includes a factor $1/2$; ours is explicitly $AB-BA$.
- I. Bialynicki-Birula and Z. Bialynicka-Birula, [The role of the Riemann–Silberstein vector in classical and quantum theories of electromagnetism](https://arxiv.org/abs/1211.2655), §2: the distinct complex products giving field invariants, energy and momentum. Their field normalization differs from $\mathbf Z=\mathbf E+ic\mathbf B$.
- G. Kaiser, [Electromagnetic inertia, reactive energy, and energy flow velocity](https://arxiv.org/abs/1105.4834), §4: local energy flow in a standing plane wave. The flux-to-density ratio is kept distinct here from the boost to a zero-flux observer, as established in chapter 2.

The chapter develops geometric operations within Maxwell theory, with
explicit worked specializations and assumptions. The complete sources
and evidence status of the more demanding results remain in the
[research ledger](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/research/ledger.md).

**The core route ends here.** Continue to
[5. Rotating a field](#ch5).
The [online source](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/text/04-superposition.md) retains the optional angular/Fourier
obstruction and universal classification.


# 5. Rotating a field: discovering connections and curvature {#ch5}

**Guiding question.** What changes when a rotation varies from one event
to the next? Can the same formula describe a new physical field and an
unchanged field written in a changing frame?

**Core route.** Read §§5.1–5.3, then try the
[six core exercises](#ch5-six-core-exercises) and their
[worked solutions](#solutions5).
The [field laboratory](#laboratory) completes the five-chapter
route. The noncoordinate-frame note and §§5.4–5.6 remain in the
[online source](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/text/05-rotating-fields.md); they are not prerequisites for the capstone.

Keep the [shared conventions](#conventions) nearby. We use
$x^0=ct$, $\partial=\gamma^\mu\partial_\mu$, and the full commutator
$[A,B]=AB-BA$. The coordinates remain fixed throughout the core.
First derivatives require $C^1$ fields and rotors; the curvature
arguments use $C^2$ rotors so mixed partial derivatives commute.

**Predict before calculating.** Begin with a constant electric field and
zero magnetic field. Rotate its direction by an angle that depends on
height. Its magnitude, invariants and local energy density will remain
unchanged. Does that make it a Maxwell solution? Now let the angle depend
on time instead. Must the two modifications require the same kind of
source?

The chapter will answer those questions and then ask a different one:
what derivative should we use if the rotation describes our changing
representation rather than a physical change of the field?

## 5.1 Rotate, then differentiate {#ch5-51-rotate-then-differentiate}

### A rotation is generated by its plane {#ch5-a-rotation-is-generated-by-its-plane}

How can multiplication turn one direction into another?

Chapter 1 introduced the relative spatial vectors
$\sigma_i=\gamma_i\gamma_0$. To rotate in the $xy$-plane, use its
oriented plane element

$$
Q=\sigma_1\sigma_2=I\sigma_3,\qquad Q^2=-1,\qquad \widetilde Q=-Q.
$$

Although $\sigma_i$ is a spatial vector in the observer's algebra, it
is a spacetime bivector. Here $Q$ is also a spacetime bivector.
Its square, $-1$, makes the exponential a trigonometric rotation:

$$
\boxed{
R(\theta)=e^{-\theta Q/2}
=\cos(\theta/2)-Q\sin(\theta/2).
}
$$

This dimensionless even multivector is a **rotor**. Reversion gives

$$
\widetilde R=\cos(\theta/2)+Q\sin(\theta/2),\qquad
R\widetilde R=\widetilde R R=1.
$$

A rotor acts on an object from both sides:

$$X\longmapsto RX\widetilde R.$$

The minus sign in our exponential fixes the positive rotation from
$+\hat x$ toward $+\hat y$. To check both the sign and the half-angle,
write $c_h=\cos(\theta/2)$, $s_h=\sin(\theta/2)$. The products
$Q\sigma_1=-\sigma_2$ and $\sigma_1Q=\sigma_2$ give

$$
\begin{aligned}
R\sigma_1\widetilde R
&=(c_h-Qs_h)\sigma_1(c_h+Qs_h)\\
&=(c_h^2-s_h^2)\sigma_1+2c_hs_h\sigma_2\\
&=\cos\theta\,\sigma_1+\sin\theta\,\sigma_2.
\end{aligned}
$$

Similarly,

$$
R\sigma_2\widetilde R=-\sin\theta\,\sigma_1+\cos\theta\,\sigma_2,
\qquad R\sigma_3\widetilde R=\sigma_3.
$$

The two factors contribute the full angle together. At $2\pi$,
$R=-1$, but $(-1)X(-1)=X$. Thus $R$ and $-R$ describe the
same classical rotation. This calculation explains the rotor's
half-angle without requiring any quantum interpretation.

The same sandwich construction describes proper orthochronous Lorentz
transformations, including boosts, using appropriate bivector generators.
Our worked examples use only spatial rotations, which leave the
laboratory time vector $\gamma_0$ fixed.

### Which field properties survive a rotor? {#ch5-which-field-properties-survive-a-rotor}

Does a spatial rotation perform the same operation as chapter 3's
duality rotation?

For any proper Lorentz rotor and electromagnetic bivector,

$$
(RF\widetilde R)^2=R F^2\widetilde R
=R(p+Iq)\widetilde R=p+Iq.
$$

The last equality uses the fact that $I$ commutes with even rotors.
Both invariants are preserved. For the field $F_0=E_0\sigma_1$,
$E_0>0$, a spatial quarter-turn gives $E_0\sigma_2$: the electric
direction changes and the magnetic field stays zero. In contrast,

$$e^{I\pi/2}F_0=IE_0\sigma_1$$

is a pure magnetic field with $c\mathbf B=E_0\hat x$.
Its invariant $p$ has changed from $E_0^2$ to $-E_0^2$.
A rotor sandwich and a duality multiplier therefore act differently,
even when both operations are called rotations.

There is also a direct link to chapter 4. At $\theta=\pi$,
$R=-I\sigma_3$, and, for any field bivector,

$$R F\widetilde R=\sigma_3F\sigma_3.$$

The non-null sandwich studied there includes this half-turn on the
space of electromagnetic fields. This equality is restricted to
bivectors; conjugation by $\sigma_3$ alone is not the same Lorentz
transformation on spacetime vectors.

### Worked anchor: twist a uniform electric field in space {#ch5-worked-anchor-twist-a-uniform-electric-field-in-space}

Can a pointwise rotation preserve every algebraic check while failing
the field equation?

Choose an inverse length $\kappa>0$ and let

$$
R(z)=e^{-\kappa zQ/2},\qquad
F'(z)=R(z)F_0\widetilde R(z)
=E_0(\cos\kappa z\,\sigma_1+\sin\kappa z\,\sigma_2).
$$

First interpret this as an **active change**: the primed expression is a
new physical field in the original laboratory basis. Its measured fields
are

$$
\mathbf E=E_0(\cos\kappa z\,\hat x+\sin\kappa z\,\hat y),
\qquad \mathbf B=0.
$$

At every event,

$$
p=E_0^2,\qquad q=0,\qquad
u=\frac{\epsilon_0E_0^2}{2},\qquad \mathbf S=0.
$$

These are the same values as for the original field. Nevertheless,
Maxwell also compares neighboring events. Three of its equations give

$$
\nabla\cdot\mathbf E=0\ \Rightarrow\ \rho=0,\qquad
\nabla\cdot\mathbf B=0,
$$

$$
\nabla\times\mathbf B-c^{-2}\partial_t\mathbf E=0
\ \Rightarrow\ \mathbf j=0.
$$

The fourth equation has a nonzero residual:

$$
\begin{aligned}
\partial_t\mathbf B+\nabla\times\mathbf E
&=(-\partial_zE_y,\partial_zE_x,0)\\
&=-\kappa E_0(\cos\kappa z\,\hat x+\sin\kappa z\,\hat y)\\
&=\boxed{-\kappa\mathbf E}.
\end{aligned}
$$

For this fixed pair $(\mathbf E,\mathbf B)$, ordinary electric charge
and current cannot repair the failure: they do not enter Faraday's law.
In spacetime algebra it is a nonzero grade-3 Maxwell residual. The
problem is not an omitted electric current.

The limit $\kappa=0$ removes the twist and restores the constant vacuum
field. For nonzero $\kappa$, the example answers our prediction:
unchanged invariants and energy density do not guarantee a field solution.
This is a local comparison of idealized fields, without a finite-energy
boundary construction.

### Where does the extra derivative come from? {#ch5-where-does-the-extra-derivative-come-from}

Let $R(x)$ now be a general proper orthochronous Lorentz rotor.
Differentiating its normalization gives

$$
(\partial_\mu R)\widetilde R+R(\partial_\mu\widetilde R)=0,
\qquad
\boxed{\partial_\mu\widetilde R
=-\widetilde R(\partial_\mu R)\widetilde R.}
$$

Define

$$
W_\mu=(\partial_\mu R)\widetilde R,\qquad
\Omega_\mu=2W_\mu.
$$

These have inverse-length units. Reversing $W_\mu$ and using the
normalization derivative,

$$\widetilde W_\mu=R(\partial_\mu\widetilde R)=-W_\mu.$$

Because $R$ is even, $W_\mu$ has only grades 0, 2 and 4.
Reversion preserves grades 0 and 4 but reverses grade 2.
Consequently $W_\mu$, and hence $\Omega_\mu$, is a bivector.

Now retain all three terms in the derivative of $X'=RX\widetilde R$:

$$
\begin{aligned}
\partial_\mu X'
&=(\partial_\mu R)X\widetilde R
 +R(\partial_\mu X)\widetilde R
 +RX(\partial_\mu\widetilde R)\\
&=W_\mu X'+R(\partial_\mu X)\widetilde R-X'W_\mu.
\end{aligned}
$$

Thus

$$
\boxed{
\partial_\mu X'
=R(\partial_\mu X)\widetilde R+\frac12[\Omega_\mu,X'].
}
$$

The first term is the original derivative, rotated. The commutator
measures the variation introduced by the changing rotor.

This is an identity for a coordinate derivative $\partial_\mu$.
For a physically changed field, the laboratory Maxwell derivative is

$$
\partial F'
=\gamma^\mu R(\partial_\mu F)\widetilde R
+\frac12\gamma^\mu[\Omega_\mu,F'].
$$

In general $\gamma^\mu$ cannot be moved through $R$.
Even a constant active rotation at unchanged coordinate arguments is
not automatically a Maxwell symmetry; chapter 4's plane-wave
counterexample showed why the coordinate dependence also matters.

## 5.2 A derivative that respects the frame {#ch5-52-a-derivative-that-respects-the-frame}

### Specify what a change of representation means {#ch5-specify-what-a-change-of-representation-means}

How should the derivative change if the physical field has stayed the
same?

Choose the pointwise representation map

$$T_x(X)=R(x)X\widetilde R(x).$$

We describe the same physical configuration using a position-dependent
identification of the Clifford algebra. A prime denotes the new
representative of an object; it does not declare that the object has
physically rotated in the laboratory.

Apply this map consistently to the field, source, observer and basis:

$$
F'=RF\widetilde R,\qquad J'=RJ\widetilde R,\qquad
w'=Rw\widetilde R,\qquad
\Gamma^\mu=R\gamma^\mu\widetilde R.
$$

Here $\Gamma^\mu$ is the rotated Clifford-vector coefficient
multiplying a derivative with respect to the unchanged coordinate
$x^\mu$. We have not asserted that these vectors arise from a new
coordinate system.

This convention also differs from a bare passive re-expansion:
if a geometric object is held fixed and only its basis is rotated,
the coefficients packaged in the old basis use the inverse sandwich
$\widetilde R X R$. Specifying our map avoids switching between these
two meanings of a prime.

The product rule in §5.1 identifies exactly what to subtract:

$$
\boxed{
D_\mu Y=\partial_\mu Y-\frac12[\Omega_\mu,Y].
}
$$

For every represented object $X'=RX\widetilde R$,

$$\boxed{D_\mu X'=R(\partial_\mu X)\widetilde R.}$$

This is a **covariant derivative**: differentiation followed by the
representation change agrees with the corrected differentiation of the
new representative. The connection records how the identification
changes from point to point.

It remains a product-rule derivative. Indeed,

$$
[\Omega_\mu,YZ]=[\Omega_\mu,Y]Z+Y[\Omega_\mu,Z],
$$

so

$$D_\mu(YZ)=(D_\mu Y)Z+Y(D_\mu Z).$$

In particular, the original constant basis has zero derivative, and
therefore

$$D_\mu\Gamma^\nu=R(\partial_\mu\gamma^\nu)\widetilde R=0.$$

The represented basis can vary in ordinary components while being
constant according to the corrected derivative.

### Maxwell's equation keeps the same physical content {#ch5-maxwells-equation-keeps-the-same-physical-content}

Which derivative and basis belong in the represented field law?

Use both corrections together:

$$
\begin{aligned}
\Gamma^\mu D_\mu F'
&=(R\gamma^\mu\widetilde R)
  \bigl(R(\partial_\mu F)\widetilde R\bigr)\\
&=R(\gamma^\mu\partial_\mu F)\widetilde R.
\end{aligned}
$$

Hence

$$
\boxed{\partial F=J
\quad\Longrightarrow\quad
\Gamma^\mu D_\mu F'=J'.}
$$

The equation describes the same configuration. A zero physical current
remains zero under this representation change. For a general Lorentz
rotor the observer must be represented consistently as well: the same
measurement uses both $F'$ and $w'$. Our spatial examples simplify
this bookkeeping because $R\gamma_0\widetilde R=\gamma_0$.
Changing the physical observer or actively changing the laboratory
field is a separate operation.

### Return to the spatial twist {#ch5-return-to-the-spatial-twist}

What happened to the nonzero derivative of our constant field?

For $R(z)=e^{-\kappa zQ/2}$,

$$
\Omega_z=-\kappa Q,\qquad
\Omega_0=\Omega_x=\Omega_y=0.
$$

Directly,

$$
\partial_zF'
=\kappa E_0(-\sin\kappa z\,\sigma_1+\cos\kappa z\,\sigma_2)
=\frac12[\Omega_z,F'].
$$

Therefore $D_zF'=0$; the other three corrected derivatives vanish
too. The represented equation reads

$$
\boxed{\Gamma^\mu D_\mu F'=0.}
$$

Nothing has repaired the actively twisted field from §5.1. We have
changed what the symbols describe. In this calculation the varying
$F'$ represents the original constant field, and the changing basis
and connection belong to the same representation.

| What is being done? | What accompanies $F'=RF_0\widetilde R$? | Field equation and meaning |
|---|---|---|
| Actively twist the physical field | Original laboratory basis and ordinary derivative | $\partial F'\ne0$; the fixed field pair violates Faraday's law |
| Rewrite the constant field locally | Represented basis $\Gamma^\mu$ and corrected derivative $D_\mu$ | $\Gamma^\mu D_\mu F'=0$; the original vacuum field is unchanged |

The distinction is testable, not merely verbal: using the laboratory
Maxwell equations gives different predictions for the active field.
A change of notation cannot remove a physical Maxwell residual.

### First contrast: rotate the field in time {#ch5-first-contrast-rotate-the-field-in-time}

Can a varying rotation instead produce an allowed electric source?

Keep the laboratory description fixed and take $\theta=\omega t$,
where $\omega$ is constant:

$$
\mathbf E(t)=E_0(\cos\omega t\,\hat x+\sin\omega t\,\hat y),
\qquad \mathbf B=0.
$$

All spatial derivatives vanish. Gauss's equations give $\rho=0$
and no magnetic charge, and Faraday's law now holds.
Ampère–Maxwell requires

$$
\boxed{
\mathbf j=-\epsilon_0\partial_t\mathbf E
=\epsilon_0E_0\omega(\sin\omega t\,\hat x-\cos\omega t\,\hat y),
\qquad |\mathbf j|=\epsilon_0E_0|\omega|.
}
$$

The current has zero divergence, consistently with charge conservation.
Unlike the spatial twist, this field has an ordinary electric source
and no magnetic-sector residual.

Does that current necessarily supply electromagnetic power here?
Its instantaneous direction is perpendicular to $\mathbf E$:

$$
\mathbf j\cdot\mathbf E
=-\frac{\epsilon_0}{2}\partial_t(E^2)=0.
$$

Thus $u=\epsilon_0E_0^2/2$ is constant, $\mathbf S=0$, and
Poynting's identity is satisfied:

$$\partial_tu+\nabla\cdot\mathbf S=-\mathbf j\cdot\mathbf E=0.$$

A prescribed current can change the field's direction while leaving
its local energy density constant. This calculation supplies no
dynamics or energy budget for an apparatus producing that current.
The uniform configuration on all of space has infinite total energy;
it is a local idealization. At $\omega=0$ the source vanishes.

If the same time-dependent rotor is used only to represent $F_0$,
the represented physical current remains zero and the connection
cancels the changing representative. Since $x^0=ct$,

$$\Omega_0=-\frac{\omega}{c}Q.$$

The factor $1/c$ keeps this connection component in inverse-length
units. The physical current above instead uses the time derivative
$\partial_t$.

## 5.3 Differentiate in two orders {#ch5-53-differentiate-in-two-orders}

### Curvature tests the transport rule {#ch5-curvature-tests-the-transport-rule}

Can a connection be nonzero even when two corrected derivatives
commute? Can constant connection coefficients give the opposite result?

Write the previous derivative as

$$
D_\mu=\partial_\mu+[A_\mu,\cdot],\qquad
A_\mu=-\frac12\Omega_\mu.
$$

The $A_\mu$ here are bivector-valued connection coefficients.
They are not the electromagnetic four-potential. Electromagnetic
potential gauge freedom leaves $F$ fixed; the present construction
concerns representations and transport of multivectors.

To discover which property distinguishes a mere changing frame,
allow $A_\mu$ temporarily to be an independently specified bivector
connection. Assume $A_\mu$ is $C^1$, the test field $X$ is $C^2$,
and coordinate partial derivatives commute. Apply the product rule:

$$
\begin{aligned}
D_\mu D_\nu X={}&\partial_\mu\partial_\nu X
+[\partial_\mu A_\nu,X]+[A_\nu,\partial_\mu X]\\
&+[A_\mu,\partial_\nu X]+[A_\mu,[A_\nu,X]].
\end{aligned}
$$

Subtract the expression with $\mu$ and $\nu$ interchanged.
The second derivatives of $X$ cancel, and so do all terms with
one derivative of $X$. The remaining double commutator satisfies

$$
[A_\mu,[A_\nu,X]]-[A_\nu,[A_\mu,X]]
=[[A_\mu,A_\nu],X].
$$

This identity follows by expanding the products. We obtain

$$
\boxed{[D_\mu,D_\nu]X=[K_{\mu\nu},X],}
$$

$$
\boxed{
K_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu].
}
$$

The bivector $K_{\mu\nu}$ is the **curvature of this connection**.
Its units are inverse length squared. The first two terms measure
how the connection varies across the two coordinate directions.
The last measures whether the connection actions themselves commute.
Together they determine whether the order of corrected differentiation
matters to the object being transported.

### A pure change of frame has zero curvature {#ch5-a-pure-change-of-frame-has-zero-curvature}

Why does a varying rotor fail to create curvature?

Return to the connection actually generated by $R$:

$$
W_\mu=(\partial_\mu R)\widetilde R,\qquad A_\mu=-W_\mu.
$$

Differentiate $W_\nu$, including the derivative of $\widetilde R$:

$$
\partial_\mu W_\nu
=(\partial_\mu\partial_\nu R)\widetilde R-W_\nu W_\mu.
$$

For a $C^2$ rotor, subtracting the reversed expression gives

$$
\partial_\mu W_\nu-\partial_\nu W_\mu
=W_\mu W_\nu-W_\nu W_\mu=[W_\mu,W_\nu].
$$

Consequently,

$$
\boxed{
K_{\mu\nu}=-[W_\mu,W_\nu]+[W_\mu,W_\nu]=0.
}
$$

The result does not assume that the rotor turns about only one fixed
axis. Noncommuting changes can occur inside $R(x)$; their derivative
and commutator contributions cancel exactly. Equivalently,

$$
D_\mu D_\nu X'=R(\partial_\mu\partial_\nu X)\widetilde R,
$$

so the corrected derivatives commute whenever the original coordinate
derivatives do.

For the spatial-twist example, $A_z=\kappa Q/2$ is nonzero, but all
curvature components vanish. The connection accounts for the changing
description; it has not added curved transport to the physical system.

This proves the forward statement: a connection constructed from one
smooth rotor is flat. A converse needs an existence argument, and a
global converse also needs assumptions about the domain. If one
single-valued rotor is defined throughout a domain, the transport it
generates returns every multivector to itself around a closed loop.
An arbitrary flat connection on a domain with noncontractible loops
need not admit that same global description. We need no global
converse for the present examples.

### Second contrast: constant coefficients with nonzero curvature {#ch5-second-contrast-constant-coefficients-with-nonzero-curvature}

What if we specify connection components that cannot come from a
single local rotor?

Prescribe, independently of $R$,

$$
A_x=\frac{\kappa}{2}I\sigma_1,\qquad
A_y=\frac{\kappa}{2}I\sigma_2,\qquad A_0=A_z=0,
\qquad \kappa>0.
$$

Both coefficients are constant, so their ordinary derivatives vanish.
But their generating planes do not commute:

$$
[I\sigma_1,I\sigma_2]
=-[\sigma_1,\sigma_2]=-2I\sigma_3.
$$

Therefore

$$
\boxed{K_{xy}=-\frac{\kappa^2}{2}I\sigma_3\ne0.}
$$

Let the test bivector be $F=E_0\sigma_1$. Its response is

$$
\boxed{
[D_x,D_y]F=[K_{xy},F]=\kappa^2E_0\sigma_2.
}
$$

Indeed $D_xF=0$, whereas $D_yF=\kappa E_0\sigma_3$;
applying $D_x$ to that result gives $\kappa^2E_0\sigma_2$.
Reversing the order gives zero. The difference has field units divided
by length squared, as it should.

Now choose $F=E_0\sigma_3$. It commutes with $K_{xy}$, and hence

$$[D_x,D_y]F=0$$

despite the nonzero curvature. A single field can be blind to a
nonzero curvature generator. Zero response of one probe is a weaker
statement than zero curvature.

The nonzero $K_{xy}$ also proves that these connection components
cannot equal $-(\partial_\mu R)\widetilde R$ for one smooth rotor
on an open patch. Otherwise the preceding cancellation would force
$K_{xy}=0$.

Here the connection is additional specified input, and $F$ is a
test bivector; we have not claimed that it solves a particular
covariant Maxwell system. This is curvature of a transport rule.
To identify such curvature with physical spacetime curvature requires
the appropriate relation to tangent vectors and a spacetime connection.
The torsion-free, metric-compatible choice gives the usual
Levi-Civita interpretation. Neither gravity nor a material transport
law has been derived by the algebraic example alone.

### What the operation has taught us {#ch5-what-the-operation-has-taught-us}

What can a reader now infer from a rotating field expression?

- A rotor sandwich preserves the field's scalar and pseudoscalar
  invariants. It does not by itself preserve the Maxwell equation
  in a fixed laboratory description.
- An active rotation can require electric current, or can produce a
  magnetic-sector residual that ordinary electric sources cannot repair.
  The derivative and its grades decide which occurs.
- A change of local representation requires transforming the derivative's
  Clifford basis and adding the connection correction. It introduces
  no new physical source.
- A nonzero connection does not imply curvature, and constant connection
  coefficients do not imply flatness. The combination
  $\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu]$ decides.
- A vanishing commutator response for one field need not imply zero
  curvature. Interpretation depends on what was tested.

The five core operations are now available: differentiate, square,
multiply by a varying factor, combine fields, and change their local
representation. The [field laboratory](#laboratory) asks you
to select among them for one configuration and explain every conclusion's
scope.

## Six core exercises {#ch5-six-core-exercises}

Use $E_0>0$, $F_0=E_0\sigma_1$, $Q=I\sigma_3$, and the
full commutator. Give the physical interpretation as well as the algebra.
The [complete worked solutions](#solutions5)
follow the same six categories.

1. **Prediction.** Starting from $Q^2=-1$, obtain the trigonometric
   form of $R=e^{-\theta Q/2}$ and calculate
   $R\sigma_1\widetilde R$ and $R\sigma_2\widetilde R$.
   Explain the half-angle and why $R(2\pi)=-1$ still acts trivially
   by conjugation. Compare a spatial quarter-turn of $F_0$ with
   $e^{I\pi/2}F_0$, including their fields and invariants.
2. **Derivation.** For a general $C^1$ proper Lorentz rotor, derive
   $\partial_\mu\widetilde R$, then the complete product rule for
   $X'=RX\widetilde R$. Show why evenness and reversion make
   $\Omega_\mu=2(\partial_\mu R)\widetilde R$ a bivector.
   Prove $D_\mu(YZ)=(D_\mu Y)Z+Y(D_\mu Z)$.
3. **Translation.** Set $\theta=\kappa z$, with $\kappa>0$ in
   inverse-length units. Find $\mathbf E,\mathbf B,p,q,u,\mathbf S$
   and evaluate all four laboratory Maxwell equations. Can ordinary
   electric sources realize this fixed field pair? Then compute
   $\Omega_z$ and $D_\mu F'$, and explain why
   $\Gamma^\mu D_\mu F'=0$ has a different physical meaning.
4. **Counterexample.** Set $\theta=\omega t$. Derive $\Omega_0$,
   the laboratory charge and current, and the magnetic-sector residual.
   Evaluate $\mathbf j\cdot\mathbf E$, $u$, and $\mathbf S$,
   and check Poynting's identity. State what the calculation does and
   does not say about a device producing the field.
5. **Assumption check.** Expand $D_\mu D_\nu X$ for
   $D_\mu=\partial_\mu+[A_\mu,\cdot]$, and derive $K_{\mu\nu}$.
   Prove $K_{\mu\nu}=0$ for
   $A_\mu=-(\partial_\mu R)\widetilde R$.
   Identify the smoothness and coordinate assumptions. Does the proof
   establish a global converse for every flat connection?
6. **Transfer.** Prescribe
   $A_x=\kappa I\sigma_1/2$, $A_y=\kappa I\sigma_2/2$,
   and $A_0=A_z=0$. Find $K_{xy}$ and its commutator response
   on $E_0\sigma_1$ and on $E_0\sigma_3$.
   Explain why the connection cannot come from one smooth local rotor,
   why one zero response does not establish flatness, and why this
   calculation alone does not establish a gravitational field.

## Further reading for the core {#ch5-further-reading-for-the-core}

The rotor and local-connection constructions are established geometric
algebra, not claims of new physical laws. The contribution of this
chapter is the explicit teaching sequence, contrasting fields and
sign-consistent derivations.

- J. Dressel, K. Y. Bliokh and F. Nori,
  [*Spacetime algebra as a powerful tool for electromagnetism*](https://justindressel.com/papers/PhysRep.589.1.pdf),
  *Physics Reports* **589**, 1–71 (2015), especially §3.7 on Lorentz
  transformations and the distinction from electromagnetic duality.
- A. Lasenby, C. Doran and S. Gull,
  [*Gravity, gauge theories and geometric algebra*](https://arxiv.org/abs/gr-qc/0405033),
  *Philosophical Transactions of the Royal Society A* **356**, 487–582
  (1998), especially the rotation connection, covariant derivatives and
  curvature in §§3–4. That paper develops additional gravitational
  structure beyond the flat-spacetime representation changes used here.

**End of the core chapter.** Continue to the
[field laboratory](#laboratory). The [online source](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/text/05-rotating-fields.md)
retains the optional extension proofs and research exercises on
curvature inference.


# Field laboratory: two waves, one field, five operations {#laboratory}

Can the operations in the five core chapters explain one familiar field
from beginning to end?

We will combine two oppositely traveling waves, inspect their square and
energy flow, test a proposed modulation, and express the result in a
changing frame. No further reconstruction theory is needed.

The model is an ideal plane field in vacuum, or a local/periodic model.
It does not have finite total energy on all of three-dimensional space.
Our conclusions about invariants and flux are local unless stated otherwise.

## 1. Before calculating, what do you expect? {#laboratory-1-before-calculating-what-do-you-expect}

Let $A_+(z,t)$ and $A_-(z,t)$ be real electric-field amplitudes satisfying

$$
\partial_tA_+=-c\,\partial_zA_+,\qquad
\partial_tA_-=c\,\partial_zA_-.
\tag{1}
$$

They can be arbitrary smooth functions of $z-ct$ and $z+ct$,
respectively. Define the two fields by

$$
\mathbf E_\pm=A_\pm\hat x,\qquad
c\mathbf B_\pm=\pm A_\pm\hat y.
\tag{2}
$$

Each nonzero constituent is a null field traveling in its indicated
direction. Their sum is

$$
\boxed{
\mathbf E=(A_++A_-)\hat x,\qquad
c\mathbf B=(A_+-A_-)\hat y.
}
\tag{3}
$$

Predict the result before continuing:

- Must the sum still be null?
- Can its Poynting vector vanish while its energy is positive?
- Can its whole amplitude be multiplied by an arbitrary function of time?
- Does rotating its electric and magnetic arrows preserve its status as
  a vacuum solution?

Each question needs a different operation.

## 2. Does the proposed field satisfy Maxwell? {#laboratory-2-does-the-proposed-field-satisfy-maxwell}

Both divergences vanish: the fields depend on $z,t$, while their vectors
point along $x,y$. The curl equations reduce to

$$
\partial_tB_y+\partial_zE_x=0,\qquad
\partial_tE_x+c^2\partial_zB_y=0.
\tag{4}
$$

For the first equation, (1) gives

$$
\partial_tB_y
=\frac{\partial_tA_+-\partial_tA_-}{c}
=-\partial_zA_+-\partial_zA_-
=-\partial_zE_x.
$$

For the second,

$$
\partial_tE_x
=-c\,\partial_zA_++c\,\partial_zA_-
=-c^2\partial_zB_y.
$$

Thus the field satisfies the first-order vacuum equations for arbitrary
smooth traveling profiles. In the notation of chapter 1,
$\partial F=0$, and differentiating again also gives $\Box F=0$.

Checking only the latter would not have been enough. For example,
$\mathbf E=h(z-ct)\hat z,\mathbf B=0$ obeys the component wave equation
but generally violates source-free Gauss's law.

## 3. What does squaring the total field reveal? {#laboratory-3-what-does-squaring-the-total-field-reveal}

Use $F=\mathbf E+Ic\mathbf B$ and $F^2=p+Iq$. Since the total electric
and magnetic fields remain perpendicular,

$$q=2c\,\mathbf E\cdot\mathbf B=0.$$

The scalar invariant is

$$
p=(A_++A_-)^2-(A_+-A_-)^2
=4A_+A_-.
\tag{5}
$$

Each constituent has zero square, but the sum generally does not:

$$
(F_++F_-)^2=F_+F_-+F_-F_+.
$$

The mutual product has supplied new invariant geometry.

There are three cases:

- Both amplitudes are nonzero: the total field is non-null and invertible.
- Exactly one amplitude vanishes: the total field is nonzero and null.
- Both vanish: the field is zero.

The sum is simple wherever nonzero because $F\wedge F=Iq=0$.
It is nevertheless usually non-null. Simplicity and nullity are different
properties.

## 4. How can two light fields have a local rest frame? {#laboratory-4-how-can-two-light-fields-have-a-local-rest-frame}

The quadratic energy quantities simplify:

$$
\boxed{
u=\epsilon_0(A_+^2+A_-^2),\qquad
S_z=\epsilon_0c(A_+^2-A_-^2),\qquad
\chi=2\epsilon_0|A_+A_-|.
}
\tag{6}
$$

The cross terms in electric and magnetic energy cancel in $u$. The net
flux is the difference of the two traveling energy fluxes. The invariant
proper energy depends on their product.

They obey

$$u^2-\frac{S_z^2}{c^2}=\chi^2.$$

Where $u>0$, the energy-flow speed is

$$
v_E=c\frac{|A_+^2-A_-^2|}{A_+^2+A_-^2}.
\tag{7}
$$

Where both amplitudes are nonzero, the signed boost along $z$ that removes
the local flux is

$$
\boxed{
v_{\rm rest}=\frac{S_z}{u+\chi}
=c\frac{|A_+|-|A_-|}{|A_+|+|A_-|}.
}
\tag{8}
$$

If the magnitudes are equal, $S_z=0$ in the original frame. If only one
wave remains, $v_E=c$, while the putative rest speed reaches $c$,
which a timelike observer cannot attain. At the zero field the ratios are
undefined.

This local rest frame does not stop an individual light ray. It describes
the energy and stress of the combined field.

## 5. What changes in a familiar standing wave? {#laboratory-5-what-changes-in-a-familiar-standing-wave}

Choose

$$
A_+=E_0\cos(kz-\omega t),\qquad
A_-=E_0\cos(kz+\omega t),\qquad
\omega=ck,\quad E_0,k>0.
$$

Write $a=kz,\ b=\omega t$. Addition gives

$$
\mathbf E=2E_0\cos a\cos b\,\hat x,\qquad
c\mathbf B=2E_0\sin a\sin b\,\hat y.
\tag{9}
$$

Equation (5) becomes

$$p=2E_0^2[\cos(2a)+\cos(2b)],\qquad q=0.$$

The field moves through different local geometric types:

| Event $(a,b)$ | $E_x$ | $cB_y$ | Classification |
|---|---:|---:|---|
| $(0,0)$ | $2E_0$ | 0 | Pure electric, non-null |
| $(\pi/2,\pi/2)$ | 0 | $2E_0$ | Pure magnetic, non-null |
| $(\pi/4,\pi/4)$ | $E_0$ | $E_0$ | Nonzero null |
| $(\pi/2,0)$ | 0 | 0 | Zero field |

An electromagnetic configuration does not have to be null everywhere or
non-null everywhere.

The energy and flux are

$$
u=\epsilon_0E_0^2[1+\cos(2a)\cos(2b)],
$$
$$
S_z=\epsilon_0cE_0^2\sin(2a)\sin(2b).
\tag{10}
$$

Differentiate them:

$$
\partial_tu=-2\omega\epsilon_0E_0^2\cos(2a)\sin(2b),
$$
$$
\partial_zS_z=2kc\epsilon_0E_0^2\cos(2a)\sin(2b).
$$

Since $\omega=kc$,

$$\boxed{\partial_tu+\partial_zS_z=0.}$$

The local energy changes through the spatial variation of its flux.
The time-averaged Poynting vector is zero over a period, but the
instantaneous Poynting vector need not vanish.

For a concrete velocity comparison, at $a=b=\pi/8$,

$$A_+=E_0,\qquad A_-=\frac{E_0}{\sqrt2},$$

so

$$
\boxed{
v_E=\frac c3,\qquad
v_{\rm rest}=(3-2\sqrt2)c\simeq0.171573c.
}
\tag{11}
$$

The two velocities answer different questions.

## 6. Why can we reshape each wave but not freely rescale their sum? {#laboratory-6-why-can-we-reshape-each-wave-but-not-freely-rescale-their-sum}

Suppose a real $C^1$ multiplier $h(x)$ makes $hF$ another vacuum
solution. The product rule gives

$$0=\partial(hF)=(\partial h)F.$$

At a non-null event $F$ has an inverse, so $\partial h=0$.
For the standing wave, the non-null events are dense in every open
spacetime region: the exceptional sets lie on the sheets
$\cos(a-b)=0$ or $\cos(a+b)=0$. Continuity of $\partial h$ extends
its vanishing to those sheets. On a connected open domain,

$$\boxed{h\text{ must be constant}.}$$

Being null on some sheets does not give the full field the freedom of a
field that is null throughout an open region.

Yet (1) permits arbitrary separate traveling profiles for $A_+$ and
$A_-$. There is no contradiction. Changing the two profiles separately
usually changes the electric and magnetic components in different
proportions. It is not multiplication of the original total field by one
common function.

For a single traveling constituent the relevant operator has a null
annihilating direction. For the generic overlap it is invertible. The
kernel/inverse distinction explains the different freedoms.

## 7. Does rotating the field preserve its physics? {#laboratory-7-does-rotating-the-field-preserve-its-physics}

A rotor preserves the algebraic invariants under

$$F'=RF\widetilde R.$$

If $R$ varies, the derivative introduces another term:

$$
\partial_\mu F'
=R(\partial_\mu F)\widetilde R
+\frac12[\Omega_\mu,F'],\qquad
\Omega_\mu=2(\partial_\mu R)\widetilde R.
\tag{12}
$$

An actively rotated field at fixed laboratory coordinates therefore needs
a fresh Maxwell check.

For example, physically rotate both fields of (9) about $z$ through
$\theta(t)$. Their Faraday residual is

$$
\partial_t\mathbf B'+\nabla\times\mathbf E'
=\dot\theta\,\hat z\times\mathbf B'.
\tag{13}
$$

It is generally nonzero. Ampère's equation would also require
$\mathbf j=-\epsilon_0\dot\theta\,\hat z\times\mathbf E'$, but that
electric current cannot repair the Faraday residual. Preserving $F^2$
did not preserve a physically admissible Maxwell solution with ordinary
electric sources alone.

For a current-only example, use a spatially uniform pure electric field
rotating in time with $\mathbf B=0$. Its required current is
$-\epsilon_0\partial_t\mathbf E$, as in chapter 5.

If instead $R(x)$ changes the description of the same physical field,
transform the derivative structure as well:

$$
D_\mu=\partial_\mu-\frac12[\Omega_\mu,\cdot],
\qquad
\Gamma^\mu=R\gamma^\mu\widetilde R.
$$

Then

$$\Gamma^\mu D_\mu F'=R(\partial F)\widetilde R=0.$$

The connection produced by this smooth frame change has zero curvature.
A varying description is not itself a curved spacetime.

## 8. A short coda: what changes when matter has memory? {#laboratory-8-a-short-coda-what-changes-when-matter-has-memory}

The vacuum example uses the electromagnetic field as its dynamical field
variable. A material can require an additional state.

Consider one scalar relaxing polarization,

$$\tau\dot P+P=\alpha E,\qquad \tau,\alpha>0.$$

Clamp $E=0$ after some instant. The polarization need not vanish:

$$P(t)=P(0)e^{-t/\tau}.$$

It produces polarization current $\dot P$ while the electric field and
all its time derivatives remain zero. In the uniform Maxwell realization
with $D=\varepsilon E+P$, the clamp requires the compensating free current
$J_{\rm free}=-\dot P$.

The model is passive. Its regular-driving work identity is

$$
E\dot P=
\frac{d}{dt}\left(\frac{P^2}{2\alpha}\right)
+\frac{\tau}{\alpha}\dot P^2.
$$

A positive stored energy is released and dissipated during the relaxation.
Zero field has not erased internal state.

This is the conceptual doorway to the optional material studies: Maxwell's
law, the constitutive law, and the state needed to predict a response must
be distinguished. The core analysis ends here.

## Six closing questions {#laboratory-six-closing-questions}

1. Verify the two divergences and two curl equations for (3). Give a field
   that satisfies a component wave equation but fails a vacuum Maxwell
   constraint.
2. Classify the four events in the standing-wave table. Explain why
   $F^2=0$ alone does not license dividing by $u$.
3. Derive local energy conservation from (10). Explain the physical
   difference between zero time-averaged flux and zero instantaneous flux.
4. Derive (8) and evaluate both velocities at $a=b=\pi/8$.
5. Can a smooth nonconstant common multiplier switch the standing field
   on and off while keeping it source-free? Explain why changing the two
   constituent profiles separately is a different operation.
6. Does preserving the field invariants suffice to preserve a Maxwell
   solution? Compare active rotation with a change of local representation,
   and explain whether either operation introduces spacetime curvature.

## Answer checks {#laboratory-answer-checks}

1. The divergences vanish by transversality. Equations (1) give both curls
   as in (4). A longitudinal $h(z-ct)\hat z$ electric field generally has
   nonzero divergence despite satisfying its component wave equation.
2. The four types are non-null electric, non-null magnetic, nonzero null,
   and zero. At the last event $u=0$, so energy-speed ratios are undefined.
3. The two derivatives cancel because $\omega=ck$. A periodic flux can
   alternate in sign and average to zero while transporting energy locally
   during each part of the cycle.
4. Factor $u+\chi=\epsilon_0(|A_+|+|A_-|)^2$. The velocities are
   $c/3$ and $(3-2\sqrt2)c$.
5. No, on a connected open domain under the stated smoothness assumption.
   Invertibility on the dense non-null set forces a constant multiplier.
   Independent profile changes are not generally a common multiplication.
6. No. Equation (13) gives an explicit failure. A change of local representation
   transforms the derivative and preserves the physical solution; its
   constructed connection has zero curvature. An active rotation changes
   the field, not the spacetime geometry.

Return to the [reading map](#reading), or choose an optional
application from the [concept map](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/CONCEPT_MAP.md). The derivations above
use the results of core chapters 1–5; the material coda specializes the
passive memory example in [chapter 9](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/main/text/09-time-energy-and-memory.md).


# Convention reference {#conventions}

This is a reference sheet. [Chapter 1](#ch1) introduces the
objects and derives their main relations; it does not assume this sheet
has been memorized.

## Spacetime and its algebra {#conventions-spacetime-and-its-algebra}

We work in flat spacetime in a fixed Cartesian inertial frame unless a
later section explicitly changes that setting.

| Object | Convention |
|---|---|
| Coordinates | $x=x^\mu\gamma_\mu,\ x^0=ct,\ (x^1,x^2,x^3)=(x,y,z)$ |
| Metric | $\eta_{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)$ |
| Basis | $\gamma_\mu\gamma_\nu+\gamma_\nu\gamma_\mu=2\eta_{\mu\nu}$ |
| Reciprocal basis | $\gamma^0=\gamma_0,\ \gamma^i=-\gamma_i$ |
| Geometric product of spacetime vectors | $ab=a\cdot b+a\wedge b$ |
| Grade projection | $\langle A\rangle_r$ means spacetime grade $r$, unless explicitly labeled relative |
| Pseudoscalar | $I=\gamma_0\gamma_1\gamma_2\gamma_3,\ I^2=-1$ |
| Reversion | $\widetilde{ab}=\widetilde b\,\widetilde a;\ \widetilde v=v$ for a spacetime vector |

Greek indices run from 0 to 3; spatial Latin indices run from 1 to 3.
Repeated indices are summed when used as component indices.

For a homogeneous grade-$r$ element, spacetime reversion has sign
$(-1)^{r(r-1)/2}$. In particular $\widetilde F=-F$ for a bivector
and $\widetilde I=I$. The symbols $\gamma_\mu$ denote geometric basis
vectors; a matrix representation is not required.

## The observer's spatial algebra {#conventions-the-observers-spatial-algebra}

Choose the unit timelike observer $\gamma_0$ and define

$$
\sigma_i=\gamma_i\gamma_0,\qquad
\sigma_i^2=1,\qquad
\sigma_1\sigma_2\sigma_3=I.
$$

Bold spatial vectors are relative vectors
$\mathbf a=\sum_i a^i\sigma_i$, with the Euclidean dot and cross products
of their three components. Their product obeys

$$\mathbf a\mathbf b=\mathbf a\cdot\mathbf b+
I(\mathbf a\times\mathbf b).$$

The orientation is $\hat x\times\hat y=\hat z$. An arrow $\hat x$ in a
component example corresponds to the relative basis $\sigma_1$.

The relative scalar, vector, bivector and pseudoscalar sectors have
dimensions $1,3,3,1$. Their representatives in spacetime have grades
$0,2,2,4$. In particular, a relative vector is a spacetime bivector.
The relative exterior product, if used, is denoted $\wedge_{\rm rel}$;
it is not the spacetime wedge of two spacetime-bivector representatives.

$I$ commutes with relative vectors and all even spacetime elements.
It anticommutes with spacetime vectors. Spacetime reversion sends
$\widetilde{\sigma_i}=-\sigma_i$; it must not be confused with a
three-dimensional reversion that treats the $\sigma_i$ as grade-1 vectors.

## Fields, sources and SI factors {#conventions-fields-sources-and-si-factors}

The electromagnetic field has electric-field units:

$$
F=\mathbf E+Ic\mathbf B,\qquad
J=\frac1{\epsilon_0}
\left(\rho\gamma_0+\frac{j^i}{c}\gamma_i\right).
$$

$J$ is the normalized source vector. The conventional physical
four-current is $j_{\rm phys}=c\rho\gamma_0+j^i\gamma_i$, so
$J=j_{\rm phys}/(\epsilon_0c)$.

$\rho$ and $\mathbf j$ denote ordinary electric charge and current
density. When matter is described through total sources, these include
the relevant bound as well as free contributions. A later material model
must state which sources and constitutive variables it uses.

The vacuum constants obey $\epsilon_0\mu_0c^2=1$. Source-free in the core
means both $\rho=0$ and $\mathbf j=0$. No magnetic charge or magnetic
current is included.

The units are

$$
[F]=\mathrm{V\,m^{-1}},\qquad
[\partial F]=[J]=\mathrm{V\,m^{-2}}.
$$

## Derivatives and observer translation {#conventions-derivatives-and-observer-translation}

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
$\boldsymbol\nabla\mathbf a=\boldsymbol\nabla\cdot\mathbf a+
I\boldsymbol\nabla\times\mathbf a$. These dot/curl operations are the
observer's three-dimensional ones. In contrast, $\partial\cdot F$ and
$\partial\wedge F$ are spacetime grade projections.

Our wave-operator sign is

$$\Box=\partial^2=c^{-2}\partial_t^2-\nabla^2.$$

The elementary second-derivative arguments assume enough regularity for
commuting partial derivatives; $C^2$ fields suffice locally. Singular
sources and discontinuities need a corresponding distributional treatment.

## Complex translation and energy notation {#conventions-complex-translation-and-energy-notation}

$\mathbf Z=\mathbf E+ic\mathbf B$ is a component translation of the
bivector. In this translation $i$ represents the action of $I$;
no time-harmonic assumption is implied. The bilinear product
$\mathbf Z\cdot\mathbf Z$ and Hermitian norm
$\mathbf Z^\dagger\mathbf Z$ serve different purposes.

Chapter 2 uses
$F^2=p+Iq$,
$p=E^2-c^2B^2$, $q=2c\,\mathbf E\cdot\mathbf B$,
$u=\epsilon_0(E^2+c^2B^2)/2$,
$\mathbf S=\epsilon_0c^2\mathbf E\times\mathbf B$, and the nonnegative
proper energy density
$\chi=\sqrt{u^2-|\mathbf S|^2/c^2}$.
At a nonzero null field $\chi=0$; at the zero field energy-speed ratios
are undefined.

For nonzero fields, $\mathbf v_E=\mathbf S/u$ is the local
flux-to-density ratio and $v_E=|\mathbf v_E|$. For $\chi>0$,
$\mathbf v_{\rm rest}=\mathbf S/(u+\chi)$ selects the boost along the
laboratory Poynting vector that removes the local flux. These are different
quantities. The latter formula's light-speed value at a nonzero null event
does not define a timelike rest observer.

## Stress-energy and observers {#conventions-stress-energy-and-observers}

The stress-energy map and its composition square are

$$
T(a)=\frac{\epsilon_0}{2}Fa\widetilde F,\qquad
T^2(a)=T(T(a))=\chi^2a.
$$

An observer is a dimensionless future unit timelike vector $w$, with
$w^2=1$; its physical four-velocity is $cw$. Its measured energy
density and spatial energy current are

$$
u_w=w\cdot T(w),\qquad
s_w=T(w)-u_ww,\qquad w\cdot s_w=0.
$$

In that observer's frame, $s_w$ represents the Poynting vector divided
by $c$. Zero flux is $s_w=0$. For a non-null field, $\chi>0$ is
the minimum observer energy density, attained by the local rest observers.
For a nonzero null field, the infimum is zero but no timelike observer
attains it. At $F=0$, every observer sees zero energy and flux.
These are local statements, not a global rest-frame or radiation test.

## Multipliers and duality {#conventions-multipliers-and-duality}

Chapter 3 uses a dimensionless scalar–pseudoscalar multiplier

$h=a+Ib,\qquad \bar h=a-Ib,\qquad a,b\ \text{real}.$

The bar denotes conjugation in this two-dimensional plane.
It differs from spacetime reversion: $\widetilde h=h$.
For a spacetime vector $v$, $vh=\bar h v$, whereas $hF=Fh$.
The full $C^1$ product rule is

$$
\partial(hF)=[\partial a+(\partial b)I]F+\bar h\,\partial F.
$$

The corresponding observer fields are

$$
\mathbf E'=a\mathbf E-bc\mathbf B,\qquad
c\mathbf B'=b\mathbf E+ac\mathbf B.
$$

Constant duality has $a=\cos\theta,\ b=\sin\theta$ and preserves vacuum
Maxwell. Pointwise, $T_{hF}=(a^2+b^2)T_F$; this algebraic identity alone
does not establish the field equation for a varying multiplier.
The local polar form $h=e^{\alpha+I\theta}$ requires $h\ne0$ and a
local phase branch. The Cartesian form $a+Ib$ includes zeros.

## Mutual products and field maps {#conventions-mutual-products-and-field-maps}

The core uses full brackets,

$$
[A,B]=AB-BA,\qquad \{A,B\}=AB+BA.
$$

For bivectors, $K=(AB+BA)/2$ is scalar–pseudoscalar and
$[A,B]/2$ is a bivector. In the observer's complex-vector translation,

$$
K\longleftrightarrow\mathbf Z_A\cdot\mathbf Z_B,\qquad
[A,B]\longleftrightarrow2i\,\mathbf Z_A\times\mathbf Z_B.
$$

The dot and cross products in these equations are bilinear, without
complex conjugation. Energy interference instead uses

$$
u_{A+B}=u_A+u_B+
\epsilon_0\operatorname{Re}(\mathbf Z_A^\dagger\mathbf Z_B).
$$

Here the dagger conjugates the first vector's components. It is not
spacetime reversion. The energy formula and all quoted angles/directions
use the same observer, with instantaneous fields rather than cycle averages.

Chapter 4's operator examples take $A$ dimensionless and $B$ in
field units. For non-null $A$, $M_A(B)=ABA^{-1}$ obeys
$M_A^2=\mathrm{Id}$. For null $A$, $N_A(B)=ABA$ instead obeys
$N_A^2=0$. These squares denote composition of maps; a field square
such as $B^2$ is a different operation.

## Rotors, local representation and curvature {#conventions-rotors-local-representation-and-curvature}

Chapter 5 uses proper orthochronous Lorentz rotors $R$, with
$R\widetilde R=\widetilde R R=1$. The spatial rotor

$$
Q=I\sigma_3=\sigma_1\sigma_2,\qquad
R(\theta)=e^{-\theta Q/2}
$$

maps $\sigma_1$ to
$\cos\theta\,\sigma_1+\sin\theta\,\sigma_2$.
The minus sign fixes this positive rotation convention.
A rotor sandwich $RF\widetilde R$ differs from a duality multiplier
$e^{I\theta}F$.

A local representation change uses the same map
$T_x(X)=R(x)X\widetilde R(x)$ for field, observer, source and basis.
Coordinate labels remain fixed:

$$
F'=RF\widetilde R,\quad
w'=Rw\widetilde R,\quad
J'=RJ\widetilde R,\quad
\Gamma^\mu=R\gamma^\mu\widetilde R.
$$

The coordinate derivatives $\partial_\mu$ are unchanged.
The represented Clifford factors $\Gamma^\mu$ need not come from
a coordinate Jacobian. Passive coefficient re-expansion in a rotated
basis instead uses the inverse sandwich when packaged in the old basis.

For a $C^1$ rotor, define bivectors

$$
W_\mu=(\partial_\mu R)\widetilde R,\qquad
\Omega_\mu=2W_\mu,\qquad
A_\mu=-W_\mu=-\Omega_\mu/2.
$$

Then, with the full commutator,

$$
D_\mu=\partial_\mu-\tfrac12[\Omega_\mu,\cdot]
=\partial_\mu+[A_\mu,\cdot],\qquad
D_\mu X'=R(\partial_\mu X)\widetilde R,
$$

$$
D_\mu\Gamma^\nu=0,\qquad
\Gamma^\mu D_\mu F'=R(\partial F)\widetilde R=J'.
$$

An active physical change at fixed laboratory coordinates instead
uses $\gamma^\mu\partial_\mu F'$; it is not automatically a
Maxwell solution. The bivector $A_\mu$ is a frame/transport
connection, not the electromagnetic four-potential.

For an independently specified $C^1$ bivector connection and a
$C^2$ test field, commuting coordinate derivatives give

$$
[D_\mu,D_\nu]X=[K_{\mu\nu},X],\qquad
K_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu].
$$

The symbol $K_{\mu\nu}$ denotes curvature; chapter 4's unindexed
$K=(AB+BA)/2$ is a different, scalar–pseudoscalar mutual product.
For a connection generated by one $C^2$ rotor,
$A_\mu=-(\partial_\mu R)\widetilde R$, the curvature vanishes.
No unrestricted global converse is assumed. A zero response
$[K_{\mu\nu},F]$ for one field does not establish $K_{\mu\nu}=0$.

Rotors and angles are dimensionless. Because $x^0=ct$,
$W_\mu,\Omega_\mu,A_\mu$ have inverse-length units and
$K_{\mu\nu}$ has inverse-length-squared units. For
$\theta=\omega t$, $\Omega_0=-(\omega/c)Q$.

Return to [chapter 1](#ch1) or the [reading map](#reading).


# Worked solutions - chapter 1 {#solutions1}

These solutions accompany the [six exercises in chapter 1](#ch1-15-six-exercises).
The [convention sheet](#conventions) fixes the metric, observer split,
source normalization and meanings of the different grades.

We use a fixed Cartesian inertial frame, ordinary electric sources, and
enough regularity for the displayed derivatives. Bold vectors and their dot
and cross products belong to the chosen observer's spatial algebra.

## 1. Prediction — zero charge, changing field {#solutions1-1-prediction-zero-charge-changing-field}

The prescribed field is

$$
\mathbf E(t)=E_0f(t/\tau)\hat x,\qquad
\mathbf B=0,\qquad \tau>0.
$$

Spatial uniformity makes both divergences and both curls zero. Gauss's
electric law therefore gives $\rho=0$. Faraday's law and Gauss's magnetic
law are already satisfied.

The remaining equation is Ampère–Maxwell:

$$
0=\mu_0\mathbf j+\frac1{c^2}\partial_t\mathbf E.
$$

Using $\mu_0c^2=1/\epsilon_0$ and the chain rule,

$$
\boxed{
\mathbf j(t)=-\epsilon_0\partial_t\mathbf E
=-\frac{\epsilon_0E_0}{\tau}f'(t/\tau)\hat x.
}
$$

Thus zero charge density does not make the field source-free. For a
nonzero $E_0$, a vacuum solution requires $f'=0$ on the time interval
under consideration. The case $E_0=0$ is the trivial zero field.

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

## 2. Derivation — why the second derivative is scalar {#solutions1-2-derivation-why-the-second-derivative-is-scalar}

Expand the operator without changing the basis-factor order:

$$
\partial^2
=\gamma^\mu\gamma^\nu\partial_\mu\partial_\nu
=\left(\eta^{\mu\nu}
+\gamma^\mu\wedge\gamma^\nu\right)\partial_\mu\partial_\nu.
$$

The wedge coefficient is antisymmetric in $\mu,\nu$. For commuting
partial derivatives, $\partial_\mu\partial_\nu$ is symmetric. Their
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

Apply this to $\partial F=J$:

$$
\Box F=\partial J=\partial\cdot J+\partial\wedge J.
$$

The left side is a bivector because a scalar operator acts on the
coefficient functions of the bivector $F$. The scalar part on the right
must therefore vanish.

With the chapter's source normalization,

$$
\partial\cdot J
=\frac1{\epsilon_0}
\left(\frac1c\partial_t\rho+\frac1c\partial_i j^i\right).
$$

Hence

$$\boxed{\partial_t\rho+\nabla\cdot\mathbf j=0.}$$

For this elementary argument, a fixed inertial basis and locally $C^2$
fields suffice; then $J=\partial F$ is differentiable. Singular sources
need the corresponding distributional treatment. A position-dependent
frame requires the derivative machinery introduced in chapter 5.

The conservation law is a compatibility consequence of Maxwell's physical
equation. Algebra identifies the incompatible scalar grade; Maxwell's law
supplies the physical premise.

## 3. Translation — recover the four equations {#solutions1-3-translation-recover-the-four-equations}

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

The sign follows from $\gamma_0\gamma_i=-\sigma_i$.

The relative basis product
$\sigma_i\sigma_j=\delta_{ij}+I\epsilon_{ijk}\sigma_k$ uses the Kronecker
delta and the right-handed antisymmetric symbol, with $\epsilon_{123}=1$.
It gives

$$
\nabla\mathbf a=\nabla\cdot\mathbf a+I\nabla\times\mathbf a.
$$

Since $I$ commutes with relative vectors,

$$
\nabla(Ic\mathbf B)
=Ic\,\nabla\cdot\mathbf B+I^2c\,\nabla\times\mathbf B
=Ic\,\nabla\cdot\mathbf B-c\,\nabla\times\mathbf B.
$$

The time derivative supplies $c^{-1}\partial_t\mathbf E+
I\partial_t\mathbf B$. Adding the terms and matching the source yields:

| Relative sector | Equality before rearrangement | Maxwell equation |
|---|---|---|
| Scalar | $\nabla\cdot\mathbf E=\rho/\epsilon_0$ | Electric Gauss law |
| Vector | $c^{-1}\partial_t\mathbf E-c\nabla\times\mathbf B=-\mathbf j/(\epsilon_0c)$ | $\nabla\times\mathbf B-c^{-2}\partial_t\mathbf E=\mu_0\mathbf j$ |
| $I$ times a vector | $I(\partial_t\mathbf B+\nabla\times\mathbf E)=0$ | $\nabla\times\mathbf E=-\partial_t\mathbf B$ |
| $I$ times a scalar | $Ic\,\nabla\cdot\mathbf B=0$ | $\nabla\cdot\mathbf B=0$ |

These are independent sectors of the observer's relative algebra.
Their spacetime representatives have grades $0,2,2,4$. In particular,
the relative-vector and $I$-relative-vector sectors are two independent
three-dimensional parts of the spacetime bivector space. They are not
different spacetime grades.

Before multiplication by $\gamma_0$, the original equation had spacetime
grades 1 and 3. Choosing an observer reorganizes that information into the
four familiar equations without changing the physical law.

## 4. Counterexample — a longitudinal traveling profile {#solutions1-4-counterexample-a-longitudinal-traveling-profile}

Put $\zeta=z-ct$ and prescribe

$$\mathbf E=E_0h(\zeta)\hat z,\qquad\mathbf B=0.$$

The second derivatives are

$$
\partial_t^2\mathbf E=c^2E_0h''\hat z,\qquad
\nabla^2\mathbf E=E_0h''\hat z.
$$

They cancel in $\Box\mathbf E$, and $\Box\mathbf B=0$, so

$$\boxed{\Box F=0.}$$

However, the electric divergence is $E_0h'$. Gauss's law requires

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
$\mathbf j=c\rho\hat z$ describes its charge-current pattern; the exercise
does not construct a microscopic source mechanism or a laboratory apparatus.

The homogeneous wave equation is still consistent with these nonzero
sources. In its electric source term,

$$
-\frac{\nabla\rho}{\epsilon_0}
-\mu_0\partial_t\mathbf j
=-E_0h''\hat z+E_0h''\hat z=0,
$$

and $\nabla\times\mathbf j=0$.

The failed implication is
$\Box F=0\Rightarrow\partial F=0$. Maxwell's vacuum equation does imply
the homogeneous wave equation; its converse does not hold.
Where $E_0h'\ne0$, the field is not vacuum. A constant profile is the
uniform source-free electric field already discussed in the chapter.

## 5. Assumption check — can electric current repair any residual? {#solutions1-5-assumption-check-can-electric-current-repair-any-residual}

Assume $B_0\ne0$, $\tau>0$, and

$$
\mathbf E=0,\qquad
\mathbf B(t)=B_0g(t/\tau)\hat z,
$$

with $g'\ne0$ at the event or throughout the interval under examination.

Spatial uniformity gives
$\nabla\cdot\mathbf E=\nabla\cdot\mathbf B=0$ and
$\nabla\times\mathbf B=0$. The electric-source equations would therefore
fix $\rho=0$ and $\mathbf j=0$.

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
$I$-relative-vector sector. In the spacetime equation it belongs to the
trivector part, for which the stipulated ordinary electric theory has no
source.

Allowing a different electric field whose curl supplies
$-\partial_t\mathbf B$ would change the prescribed field configuration.
Introducing formal magnetic sources would change the physical law being
used. Neither is accomplished by selecting an ordinary electric current.
The inconsistency of this candidate alone is not evidence for magnetic
monopoles.

The lesson is that a Maxwell residual has a geometric type. One cannot
automatically interpret every residual as electric charge or current.

## 6. Transfer — a wave in any direction {#solutions1-6-transfer-a-wave-in-any-direction}

Let

$$
\xi=\mathbf n\cdot\mathbf r-ct,\qquad
\mathbf b=\mathbf n\times\mathbf e,
$$

where $\mathbf n$ is constant and unit, $\mathbf e\ne0$ is constant,
and $\mathbf n\cdot\mathbf e=0$. The fields are

$$\mathbf E=\mathbf e\,h(\xi),\qquad
\mathbf B=\frac{\mathbf b}{c}h(\xi).$$

### Component check {#solutions1-component-check}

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

### Clifford check {#solutions1-clifford-check}

Use the relative field amplitude $F_0=\mathbf e+I\mathbf b$. Since
$\mathbf n\cdot\mathbf e=0$,

$$\mathbf n\mathbf e=I(\mathbf n\times\mathbf e)=I\mathbf b.$$

Likewise,

$$
\mathbf n\mathbf b
=\mathbf n\cdot\mathbf b+I(\mathbf n\times\mathbf b)
=-I\mathbf e.
$$

Because $I$ commutes with these relative elements,

$$
\mathbf nF_0
=I\mathbf b+I(-I\mathbf e)
=I\mathbf b+\mathbf e=F_0.
$$

Thus $(1-\mathbf n)F_0=0$. Define the spacetime vector

$$\ell=\gamma_0+n^i\gamma_i.$$

Its square and observer product are

$$
\ell^2=1-|\mathbf n|^2=0,\qquad
\gamma_0\ell=1-\mathbf n.
$$

It follows that $\gamma_0\ell F_0=0$, and multiplication by
$\gamma_0$ gives $\ell F_0=0$. Finally,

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

If a constant longitudinal component $\lambda\mathbf n$ is added to
the electric amplitude, then
$\nabla\cdot\mathbf E=\lambda h'$. It spoils the vacuum conclusion
wherever $\lambda h'\ne0$; the cross product does not supply a
corresponding longitudinal magnetic contribution. For a constant profile,
all derivatives vanish and this obstruction disappears. In that limiting
case the fields are uniform, and the symbol $\mathbf n$ no longer
describes a varying wavefront.

Return to [chapter 1](#ch1) or continue to
[Squaring a field](#ch2).


# Worked solutions - chapter 2 {#solutions2}

These solutions accompany the [six exercises in chapter 2](#ch2-25-six-exercises).
The [convention sheet](#conventions) fixes the signs, SI factors and
observer notation. All field classifications below are pointwise.
The amplitude $A$ is real and nonzero unless a zero field is explicitly
being considered.

## 1. Prediction — equal parallel fields {#solutions2-1-prediction-equal-parallel-fields}

Prescribe

$$\mathbf E=A\hat x,\qquad c\mathbf B=A\hat x.$$

Their equal magnitudes make one invariant vanish:

$$p=E^2-c^2B^2=0.$$

But their parallel directions give

$$q=2c\mathbf E\cdot\mathbf B=2A^2.$$

Therefore

$$
\boxed{
F=A(1+I)\sigma_1,\qquad F^2=2IA^2\ne0.
}
$$

The field is non-null. It is also nonsimple, because the spacetime
grade-4 part of its square is
$F\wedge F=2IA^2\ne0$. A single plane element would have zero wedge
with itself.

The inverse formula gives

$$
F^{-1}=F\frac{-2IA^2}{4A^4}
=-\frac{IF}{2A^2}
=\boxed{\frac{(1-I)\sigma_1}{2A}}.
$$

Check it directly: $I$ commutes with $\sigma_1$, so
$(1+I)(1-I)\sigma_1^2=2$. Multiplication in either order with the
displayed inverse gives 1.

For energy and flux,

$$
u=\epsilon_0A^2,\qquad
\mathbf S=0,\qquad
\chi=\epsilon_0A^2.
$$

Thus $v_E=0$, and the laboratory is already a rest observer.
Zero Poynting flux does not require a simple field: parallel electric
and magnetic parts have no cross product but can have a nonzero dot
product. Likewise, $p=0$ does not imply nullity; both invariants must
vanish.

## 2. Derivation — field square and energy bound {#solutions2-2-derivation-field-square-and-energy-bound}

Expand the geometric square without introducing a complex conjugate:

$$
\begin{aligned}
F^2
&=(\mathbf E+Ic\mathbf B)^2\\
&=\mathbf E^2-c^2\mathbf B^2+
Ic(\mathbf E\mathbf B+\mathbf B\mathbf E)\\
&=E^2-c^2B^2+2Ic\,\mathbf E\cdot\mathbf B\\
&=p+Iq.
\end{aligned}
$$

The relative bivector terms in
$\mathbf E\mathbf B+\mathbf B\mathbf E$ cancel. The two surviving
spacetime grades are scalar and pseudoscalar.

Now use the ordinary spatial identity

$$
|\mathbf E\times\mathbf B|^2
=E^2B^2-(\mathbf E\cdot\mathbf B)^2.
$$

The definitions of $u$ and $\mathbf S$ then give

$$
\begin{aligned}
u^2-\frac{|\mathbf S|^2}{c^2}
&=\frac{\epsilon_0^2}{4}(E^2+c^2B^2)^2
-\epsilon_0^2c^2|\mathbf E\times\mathbf B|^2\\
&=\frac{\epsilon_0^2}{4}
\left[(E^2-c^2B^2)^2+
4c^2(\mathbf E\cdot\mathbf B)^2\right]\\
&=\boxed{\frac{\epsilon_0^2}{4}(p^2+q^2)=\chi^2}.
\end{aligned}
$$

The right side is a sum of squares. At a nonzero field, $u>0$, so
division by $u^2$ is legitimate:

$$
\boxed{
\frac{v_E}{c}
=\sqrt{1-\frac{\chi^2}{u^2}}\le1.
}
$$

Equality holds precisely when $\chi=0$, equivalently $p=q=0$.
For a nonzero field this is the null condition $F^2=0$.
The zero field must be treated separately because its ratio
$|\mathbf S|/u$ is undefined.

The result concerns the local electromagnetic energy-flux ratio in the
chosen observer frame. It does not identify a global pulse velocity or
the signal speed of a material system.

## 3. Translation — two complex products with different meanings {#solutions2-3-translation-two-complex-products-with-different-meanings}

Introduce the component representation

$$\mathbf Z=\mathbf E+ic\mathbf B.$$

The bilinear dot product does not conjugate either factor:

$$
\boxed{
\mathbf Z\cdot\mathbf Z
=E^2-c^2B^2+2ic\,\mathbf E\cdot\mathbf B
=p+iq.
}
$$

It represents the invariant geometric square. In contrast, the Hermitian
norm conjugates the first factor:

$$
\begin{aligned}
\mathbf Z^\dagger\mathbf Z
&=(\mathbf E-ic\mathbf B)\cdot(\mathbf E+ic\mathbf B)\\
&=E^2+c^2B^2
=\boxed{\frac{2u}{\epsilon_0}}.
\end{aligned}
$$

Its mixed terms cancel, and its nonnegative result measures the
observer's field energy. The two operations answer different questions.

For the null field

$$\mathbf E=A\hat x,\qquad c\mathbf B=A\hat y,$$

we have $\mathbf Z=A(\hat x+i\hat y)$, so

$$
\mathbf Z\cdot\mathbf Z=A^2(1+i^2)=0,
\qquad
\mathbf Z^\dagger\mathbf Z=2A^2.
$$

Consequently,

$$u=\epsilon_0A^2>0,\qquad
\mathbf S=\epsilon_0cA^2\hat z,\qquad\chi=0.$$

A vanishing bilinear square does not imply a zero vector or zero energy.
There is no time average hidden here: $\mathbf E$ and $\mathbf B$
are instantaneous real fields. The imaginary unit packages two field
parts, not a sinusoidal-time assumption.

## 4. Counterexample — constant crossed fields {#solutions2-4-counterexample-constant-crossed-fields}

Take constant fields

$$\mathbf E=2A\hat x,\qquad c\mathbf B=A\hat y.$$

Every spacetime derivative vanishes. Thus $\partial F=0$ locally, and
all four Maxwell equations hold with $\rho=\mathbf j=0$.
Boundary sources outside the region can still be relevant to a physical
realization; the local calculation does not specify them.

The invariant and energy quantities are

$$
p=3A^2,\qquad q=0,\qquad
u=\frac52\epsilon_0A^2,
$$

$$
\mathbf S=2\epsilon_0cA^2\hat z,\qquad
\chi=\frac32\epsilon_0A^2.
$$

Therefore

$$
\boxed{
v_E=\frac{|\mathbf S|}{u}=\frac45c,\qquad
\mathbf v_{\rm rest}
=\frac{\mathbf S}{u+\chi}=\frac12c\,\hat z.
}
$$

These are different quantities. The first divides the laboratory energy
flux by its energy density. The second specifies an observer for whom
the local flux vanishes. Changing observer changes both the energy and
the stresses entering the measured flux.

In that rest frame $q=0$ still holds and the electric and magnetic
fields have zero cross product. They must therefore have at least one
zero member. Since $p=3A^2>0$, the magnetic field is zero and the electric
field has magnitude $\sqrt3\,|A|$. Its energy density is
$\epsilon_0(3A^2)/2=\chi$, as required.

The laboratory has nonzero $\mathbf S$ even though these fields are
stationary. For any bounded region contained in this constant-field
domain,

$$
\oint_{\partial V}\mathbf S\cdot\hat n\,dA
=\int_V\nabla\cdot\mathbf S\,dV=0.
$$

A steady flux can enter one part of the boundary and leave another.
The value of $\mathbf S$ at an event alone does not establish an outgoing
radiation field from a localized source. That interpretation requires
spatial, temporal and boundary information.

## 5. Assumption check — zero field, null field, and a regional rest frame {#solutions2-5-assumption-check-zero-field-null-field-and-a-regional-rest-frame}

Use the chapter 1 traveling wave

$$
F=F_0h(z-ct),\qquad
F_0=A(\sigma_1+I\sigma_2),\qquad F_0^2=0.
$$

Suppose the smooth profile has both a zero and a nonzero value.

At an event where $h=0$, the field itself vanishes:

$$F=0,\qquad F^2=0,\qquad
u=0,\qquad\mathbf S=0,\qquad\chi=0.$$

Every observer measures zero field and zero flux at that event.
Nevertheless, neither $|\mathbf S|/u$ nor
$\mathbf S/(u+\chi)$ is defined there: both are $0/0$.
A formula that divides by field energy cannot select a distinguished
observer at a field zero.

At an event where $h\ne0$, the field is nonzero and null:

$$
F\ne0,\qquad F^2=0,\qquad
u=\epsilon_0A^2h^2>0,\qquad
\mathbf S=cu\,\hat z,\qquad
\chi=0,\qquad v_E=c.
$$

Here the formal expression $\mathbf S/(u+\chi)=c\hat z$ is algebraically
defined. It does not give an admissible timelike rest velocity.
The normalized rest-observer construction, derived for $\chi>0$,
is singular.

No timelike observer can have zero flux there. If such an observer
existed, its energy identity would read
$u_w^2=0$, because $\chi=0$ and $\mathbf S_w=0$.
Positive electromagnetic energy would then require both its electric
and magnetic fields to vanish. An invertible Lorentz change of observer
cannot turn a nonzero $F$ into zero, giving a contradiction.

Thus $\chi=0$ alone does not distinguish a field zero from a nonzero
null field, and does not imply zero laboratory energy.
The word *null* in this text excludes the zero field.

The rest-observer theorem for $\chi>0$ is also pointwise.
At each event it constructs a suitable observer. A single inertial
observer over a region would require one constant future unit vector
$w$ satisfying

$$T_x(w)=\chi(x)w$$

at every event $x$ in that region. Pointwise existence does not establish
this common-vector condition. Even variation of the particular velocity
$\mathbf S/(u+\chi)$ is not by itself a proof of global impossibility:
the local rest observer is not unique. One must test the regional
condition.

## 6. Transfer — the family of pure-electric rest observers {#solutions2-6-transfer-the-family-of-pure-electric-rest-observers}

Let

$$
F=A\sigma_1=A\gamma_1\gamma_0,\qquad
u=\chi=\frac{\epsilon_0A^2}{2}.
$$

Spacetime reversion gives $\widetilde F=-F$. Hence

$$T(a)=-u\,\sigma_1a\sigma_1.$$

Anticommuting the basis vectors, or multiplying them directly, gives

$$
\boxed{
T(\gamma_0)=u\gamma_0,\quad
T(\gamma_1)=u\gamma_1,\quad
T(\gamma_2)=-u\gamma_2,\quad
T(\gamma_3)=-u\gamma_3.
}
$$

For example, $\sigma_1\gamma_0\sigma_1=-\gamma_0$.
The bivector $\sigma_1$ commutes with $\gamma_2,\gamma_3$, so
its square $+1$ produces the last two signs.

For any real rapidity parameter $\eta$, set

$$w=\cosh\eta\,\gamma_0+\sinh\eta\,\gamma_1.$$

It is a future unit timelike observer because

$$w^2=\cosh^2\eta-\sinh^2\eta=1,\qquad w^0=\cosh\eta>0.$$

Its velocity is $c\tanh\eta\,\hat x$, along the electric field.
Linearity gives $T(w)=uw$. Therefore its measured energy is
$u_w=w\cdot T(w)=u$. The part of $T(w)$ orthogonal to $w$,
which represents energy flux divided by $c$, is

$$T(w)-u_ww=0.$$

Every member of this continuous family is a rest observer.
There is no unique rest velocity along the field direction.

Now boost perpendicular to the field:

$$w_\perp=\cosh\eta\,\gamma_0+\sinh\eta\,\gamma_2.$$

Then

$$
T(w_\perp)=u\cosh\eta\,\gamma_0-u\sinh\eta\,\gamma_2,
$$

and the Minkowski dot product gives

$$
\boxed{
u_{w_\perp}
=u(\cosh^2\eta+\sinh^2\eta)
=u\cosh(2\eta)\ge u.
}
$$

The inequality is strict for a nonzero perpendicular boost.

More generally, write a future unit vector with real coefficients as
$w=\alpha_0\gamma_0+\alpha_1\gamma_1+
\alpha_2\gamma_2+\alpha_3\gamma_3$. Its unit condition is
$\alpha_0^2-\alpha_1^2-\alpha_2^2-\alpha_3^2=1$.
The basis action gives

$$
u_w
=u(\alpha_0^2-\alpha_1^2+\alpha_2^2+\alpha_3^2)
=u\left[1+2(\alpha_2^2+\alpha_3^2)\right].
$$

Thus the minimum energy is $\chi=u$, attained by exactly the observers
with no velocity component perpendicular to the electric axis.
The minimum energy is unique as a value, while the observers attaining
it form a family.

Return to [chapter 2](#ch2), or continue to
[Changing a field](#ch3).


# Worked solutions - chapter 3 {#solutions3}

These solutions accompany the [six core exercises](#ch3-six-core-exercises).
They use the [shared conventions](#conventions), a fixed Cartesian
inertial frame, $E_0\ne0$, and positive scales $L,\tau$.
The multiplier $h=a+Ib$ has real scalar coefficients $a,b$; it is
not a time-harmonic phasor. All source statements refer to ordinary
electric charge and current.

## 1. Prediction — a quarter-turn of duality {#solutions3-1-prediction-a-quarter-turn-of-duality}

Start with the constant pure electric field

$$F=E_0\sigma_1,\qquad\mathbf E=E_0\hat x,\qquad\mathbf B=0.$$

For the constant angle $\theta=\pi/2$,
$e^{I\theta}=I$. Multiplication gives

$$F'=IF=IE_0\sigma_1.$$

Reading its relative electric and magnetic parts,

$$\boxed{\mathbf E'=0,\qquad c\mathbf B'=E_0\hat x.}$$

The two invariant pairs are

$$
p=E_0^2,\quad q=0,\qquad
p'=-E_0^2,\quad q'=0.
$$

Both configurations have

$$
u'=u=\frac{\epsilon_0E_0^2}{2},\qquad
\mathbf S'=\mathbf S=0,\qquad
\chi'=\chi=\frac{\epsilon_0E_0^2}{2}.
$$

The new field is constant, so it satisfies vacuum Maxwell locally.
More generally, a constant $I$ anticommutes with each vector basis
factor in the derivative, giving
$\partial(IF)=-I\partial F=0$ when $\partial F=0$.

This operation changes the field. It is not merely a change of observer:
a proper Lorentz change preserves $p$, whereas this duality rotation
reverses its nonzero value. Equal energy and flux in this example do not
make the two bivectors identical.

## 2. Derivation — product rule and non-null rigidity {#solutions3-2-derivation-product-rule-and-non-null-rigidity}

Let $a,b$ and the vacuum field $F$ be $C^1$. Expand the derivative
one component at a time:

$$
\begin{aligned}
\partial(hF)
&=\gamma^\mu\partial_\mu[(a+Ib)F]\\
&=\gamma^\mu(\partial_\mu a+I\partial_\mu b)F
+\gamma^\mu(a+Ib)\partial_\mu F.
\end{aligned}
$$

In the first term, $I$ remains to the right of the vector derivative
of $b$. In the second,
$\gamma^\mu(a+Ib)=(a-Ib)\gamma^\mu$. Therefore

$$
\boxed{
\partial(hF)
=[\partial a+(\partial b)I]F+(a-Ib)\partial F.
}
$$

The conjugate-looking factor $a-Ib$ comes from anticommutation with a
spacetime vector. It is not an arbitrary convention in the product rule.

Suppose both $F$ and $hF$ satisfy vacuum Maxwell on a connected open
region where $F$ is non-null. The equation becomes

$$[\partial a+(\partial b)I]F=0.$$

Chapter 2 supplies a two-sided Clifford inverse for $F$. Multiply on
the right by it:

$$\partial a+(\partial b)I=0.$$

The first term is a spacetime vector and the second a trivector.
Independent grades cannot cancel, so

$$
\partial a=0,\qquad(\partial b)I=0.
$$

Since $I^{-1}=-I$, also $\partial b=0$. Every partial derivative of
both real coefficients vanishes. Connectedness then gives

$$\boxed{a=a_0,\qquad b=b_0,\qquad h=a_0+Ib_0.}$$

The multiplier may be zero. The proof never divides by $h$, only by
the non-null base field $F$. Thus the zero constant multiplier is
included, and allowing zeros cannot invalidate this rigidity argument.

## 3. Translation — an arbitrary traveling amplitude and polarization {#solutions3-3-translation-an-arbitrary-traveling-amplitude-and-polarization}

Let

$$
F_0=E_0(\sigma_1+I\sigma_2),\qquad
h=a(\zeta)+Ib(\zeta),\qquad\zeta=z-ct.
$$

Multiply using $I^2=-1$:

$$
hF_0=E_0(a\sigma_1-b\sigma_2)
+IE_0(b\sigma_1+a\sigma_2).
$$

Hence

$$
\boxed{
\mathbf E=E_0(a\hat x-b\hat y),\qquad
c\mathbf B=E_0(b\hat x+a\hat y).
}
$$

A prime below means differentiation with respect to $\zeta$.
Both divergences vanish because the fields have no longitudinal
components and no $x,y$ dependence. Faraday's terms are

$$
\nabla\times\mathbf E=E_0(b'\hat x+a'\hat y),
\qquad
\partial_t\mathbf B=-E_0(b'\hat x+a'\hat y).
$$

For Ampère–Maxwell,

$$
\nabla\times\mathbf B
=\frac{E_0}{c}(-a'\hat x+b'\hat y)
=\frac1{c^2}\partial_t\mathbf E.
$$

All four vacuum equations therefore hold for arbitrary $C^1$
functions $a,b$.

The fields remain orthogonal, with equal electric and scaled magnetic
magnitudes:

$$E^2=c^2B^2=E_0^2(a^2+b^2),\qquad\mathbf E\cdot\mathbf B=0.$$

Their energy and flux are

$$
\boxed{
u=\epsilon_0E_0^2(a^2+b^2),\qquad
\mathbf S=cu\,\hat z.
}
$$

Where $a^2+b^2>0$, write $a=r\cos\theta,\ b=r\sin\theta$.
Then

$$
\mathbf E=E_0r(\cos\theta\,\hat x-\sin\theta\,\hat y).
$$

For this particular wave, a duality angle $+\theta$ rotates its
electric polarization through the spatial angle $-\theta$ about
$+\hat z$, using the usual right-handed rotation convention.
The magnetic polarization rotates with it. This special correspondence
does not make general duality an observer change, as exercise 1 shows.
At $a=b=0$, the field, energy density, and energy flux all vanish.
Its polarization angle and the ratio $\mathbf S/u$ are then undefined,
although the identity $\mathbf S=cu\,\hat z$ remains valid.

## 4. Counterexample — switching a null field everywhere at once {#solutions3-4-counterexample-switching-a-null-field-everywhere-at-once}

Prescribe $F'=g(t/\tau)F_0$, with the same constant null $F_0$.
Its observer fields are

$$
\mathbf E=E_0g(t/\tau)\hat x,\qquad
\mathbf B=\frac{E_0}{c}g(t/\tau)\hat y.
$$

All spatial derivatives vanish. The electric-source equations would
therefore require

$$
\boxed{
\rho=0,\qquad
\mathbf j=-\epsilon_0\partial_t\mathbf E
=-\frac{\epsilon_0E_0}{\tau}g'(t/\tau)\hat x.
}
$$

This proposed current has zero divergence, so it obeys continuity.
The magnetic divergence also vanishes. Faraday's law, however, has the
residual

$$
\boxed{
\partial_t\mathbf B+\nabla\times\mathbf E
=\frac{E_0}{c\tau}g'(t/\tau)\hat y.
}
$$

It is nonzero wherever $g'\ne0$, and ordinary electric current does not
enter that equation. Thus the displayed $\rho,\mathbf j$ satisfy only
the electric-source sector; no ordinary electric source makes these
fixed fields a full Maxwell solution where the gate changes.

The geometric residual displays both sectors:

$$
\partial F'
=\frac{E_0g'}{c\tau}
\left(-\gamma_1+\gamma_0\gamma_1\gamma_3\right).
$$

The vector term matches the proposed electric current. The trivector
term is the obstruction from Faraday's law.

Although $F'^2=g^2F_0^2=0$, the differential equation fails where
$g'\ne0$. Nullity allows particular derivative directions to annihilate
the field; it does not allow an arbitrary multiplier. A gate depending
only on laboratory time differs from a profile traveling with $z-ct$.

## 5. Assumption check — can a multiplier zero evade rigidity? {#solutions3-5-assumption-check-can-a-multiplier-zero-evade-rigidity}

Take the non-null base $F_0=E_0\sigma_1$ and the real multiplier
$h=x/L$. The candidate field is

$$
F'=\frac{E_0x}{L}\sigma_1,\qquad
\mathbf E'=\frac{E_0x}{L}\hat x,\qquad\mathbf B'=0.
$$

The reciprocal spatial basis gives $\partial h=-\gamma_1/L$, hence

$$
\boxed{
\partial F'
=-\frac{E_0}{L}\gamma_1\gamma_1\gamma_0
=\frac{E_0}{L}\gamma_0.
}
$$

This is a purely electric source:

$$\boxed{\rho=\frac{\epsilon_0E_0}{L},\qquad\mathbf j=0.}$$

The component calculation agrees: the electric divergence is $E_0/L$;
all curls, the magnetic divergence and time derivatives vanish.
The configuration satisfies sourced Maxwell, not vacuum Maxwell.

On the plane $x=0$, both $h$ and $F'$ vanish, but the residual does
not. A field value and its derivative contain different information.
The rigidity proof uses the inverse of the base $F_0$, which is
non-null everywhere, so this zero does not evade it.

The Cartesian parametrization $h=a+Ib$ includes zeros without difficulty.
The polar form

$$h=e^{\alpha+I\theta}$$

does not: its modulus is $e^\alpha>0$ for finite real $\alpha$.
Where $h\ne0$, one can set
$\alpha=\log\sqrt{a^2+b^2}$ and choose a phase branch locally.
A single phase branch need not exist globally around a loop.
For $h=x/L$, the positive and negative half-spaces can be described
separately with phases $0$ and $\pi$, but no finite logarithmic
amplitude extends across the zero plane.

The regularity and domain hypotheses also matter. Vanishing gradients
give constants on each connected component. If the base is non-null
only on a dense subset of a connected open region, the same conclusion
still follows for $C^1$ multipliers: both gradients vanish on that
dense subset and extend as zero by continuity. This argument does not
assume density in an open null region, where additional modulation
freedom may exist.

## 6. Transfer — coupled transverse amplitude and duality {#solutions3-6-transfer-coupled-transverse-amplitude-and-duality}

Now use the null base $F_0=E_0(\sigma_1+I\sigma_2)$, with

$$h=\frac{x+Iy}{L}.$$

The product gives

$$
\boxed{
\mathbf E=\frac{E_0}{L}(x\hat x-y\hat y),\qquad
c\mathbf B=\frac{E_0}{L}(y\hat x+x\hat y).
}
$$

These fields are independent of $z,t$. Their divergences are

$$
\nabla\cdot\mathbf E=\frac{E_0}{L}(1-1)=0,\qquad
\nabla\cdot\mathbf B=0.
$$

Only the $z$ components of the curls could be nonzero. But

$$
(\nabla\times\mathbf E)_z
=\partial_xE_y-\partial_yE_x=0,
$$

$$
(\nabla\times\mathbf B)_z
=\frac{E_0}{cL}(1-1)=0.
$$

The time derivatives vanish as well, so all four vacuum Maxwell
equations hold.

The two multiplier parts are not separately vacuum-preserving.
With $a=x/L$ and $b=y/L$, direct multiplication gives

$$
\partial(aF_0)=\frac{E_0}{L}(\gamma_0+\gamma_3),\qquad
\partial(IbF_0)=-\frac{E_0}{L}(\gamma_0+\gamma_3).
$$

Their nonzero residuals cancel after multiplication by the null field.
The cancellation is between two vector residuals; it does not equate
different grades.

At each event,

$$
E^2=c^2B^2=\frac{E_0^2}{L^2}(x^2+y^2),
\qquad\mathbf E\cdot\mathbf B=0.
$$

Therefore

$$
\boxed{
p=q=0,\qquad
u=\frac{\epsilon_0E_0^2}{L^2}(x^2+y^2),\qquad
\mathbf S=cu\,\hat z,\qquad\chi=0.
}
$$

The field is nonzero and null away from $x=y=0$; on that axis it
vanishes. Away from the axis, the multiplier has modulus
$\sqrt{x^2+y^2}/L$ and a local polar angle. Both its amplitude and
duality angle vary across the transverse plane.

For comparison, a real multiplier $r(t,x,y,z)$ of this same null base
would have to satisfy

$$
\partial_xr=\partial_yr=0,\qquad
\partial_tr+c\,\partial_zr=0,
$$

by Gauss's laws and the curl equations. Locally it is a function of
$z-ct$ alone. The coupled multiplier escapes that real restriction
through the cancellation just calculated. It does not contradict the
non-null rigidity theorem, because $F_0$ has no inverse.

The transverse profile grows without bound, and its energy density grows
quadratically with distance from the axis. Extended over all space it
has infinite total energy. It is an exact local vacuum example, not a
finite-energy beam construction.

Return to [chapter 3](#ch3), or continue to
[Combining fields](#ch4).


# Worked solutions - chapter 4 {#solutions4}

These solutions accompany the [six core exercises](#ch4-six-core-exercises).
Use the [shared conventions](#conventions), $E_0>0$, and positive
individual energy densities unless a limiting case is explicitly taken.
The commutator is $[A,B]=AB-BA$; the mutual scalar–pseudoscalar product
is $K=(AB+BA)/2$. Complex component products are instantaneous field
products, without an implicit time average.

## 1. Prediction — copropagating fields can interfere while their product vanishes {#solutions4-1-prediction-copropagating-fields-can-interfere-while-their-product-vanishes}

Let

$$
F_1=E_0(\sigma_1+I\sigma_2),\qquad
F_2=e^{I\delta}F_1,\qquad
u_0=\epsilon_0E_0^2.
$$

Both constituents are null and have energy density $u_0$.
Because the duality multiplier commutes with $F_1$,

$$\boxed{F_1F_2=e^{I\delta}F_1^2=0.}$$

The sum is $(1+e^{I\delta})F_1$. Chapter 3's energy scaling gives

$$
|1+e^{i\delta}|^2=2+2\cos\delta=4\cos^2(\delta/2),
$$

so

$$
\boxed{
u=4u_0\cos^2(\delta/2),\qquad
\mathbf S=cu\,\hat z,\qquad
\chi=0.
}
$$

At $\delta=0$, the field doubles and the energy is $4u_0$, rather
than $2u_0$. At $\delta=\pi$, the fields cancel exactly:
$F_1+F_2=0$, $u=0$ and $\mathbf S=0$.
The ratio $\mathbf S/u$ is then undefined, not a zero velocity of
a nonzero field. Away from cancellation, the sum is nonzero and null,
with $v_E=c$.

The Hermitian overlap explains the energy interference:

$$
\mathbf Z_1^\dagger\mathbf Z_2=2E_0^2e^{i\delta},
\qquad
u=2u_0+2u_0\cos\delta.
$$

Here $K=0$ for every $\delta$, yet the energy cross term ranges
from maximally constructive to complete cancellation. The geometric
bilinear product and the positive-energy product answer different
questions.

## 2. Derivation — separate mutual geometry from mutual energy {#solutions4-2-derivation-separate-mutual-geometry-from-mutual-energy}

Write $F_i=\mathbf E_i+Ic\mathbf B_i$. Expanding both product orders,
the terms symmetric under $1\leftrightarrow2$ give

$$
\boxed{
K=P_{12}+IQ_{12},
}
$$

$$
P_{12}=\mathbf E_1\cdot\mathbf E_2-c^2\mathbf B_1\cdot\mathbf B_2,
\qquad
Q_{12}=c(\mathbf E_1\cdot\mathbf B_2+\mathbf E_2\cdot\mathbf B_1).
$$

Consequently,

$$
\boxed{
(F_1+F_2)^2
=(p_1+p_2+2P_{12})+I(q_1+q_2+2Q_{12}).
}
$$

For individually null fields, only the mutual contribution $2K$
remains. No null assumption was needed for the general expansion.

The dictionary $\mathbf Z_i=\mathbf E_i+ic\mathbf B_i$ gives

$$K\ \longleftrightarrow\
\mathbf Z_1\cdot\mathbf Z_2=P_{12}+iQ_{12}.$$

Energy instead uses a conjugate:

$$
\begin{aligned}
u
&=\frac{\epsilon_0}{2}
(\mathbf Z_1+\mathbf Z_2)^\dagger(\mathbf Z_1+\mathbf Z_2)\\
&=u_1+u_2+\epsilon_0\operatorname{Re}
(\mathbf Z_1^\dagger\mathbf Z_2).
\end{aligned}
$$

In particular,

$$
\operatorname{Re}(\mathbf Z_1^\dagger\mathbf Z_2)
=\mathbf E_1\cdot\mathbf E_2+c^2\mathbf B_1\cdot\mathbf B_2.
$$

The magnetic dot product has the opposite sign from its contribution
to $P_{12}$.

The antisymmetric terms give the exact full-bracket convention:

$$
\boxed{
\begin{aligned}
\frac12[F_1,F_2]
={}&I(\mathbf E_1\times\mathbf E_2-c^2\mathbf B_1\times\mathbf B_2)\\
&-c(\mathbf E_1\times\mathbf B_2+\mathbf B_1\times\mathbf E_2).
\end{aligned}
}
$$

This is precisely

$$[F_1,F_2]\ \longleftrightarrow\
2i\,\mathbf Z_1\times\mathbf Z_2.$$

Equivalently, with coefficients written using $I$, the commutator
is $2I$ times the corresponding bilinear cross product. The cross
product is the complex extension of the observer's three-component
operation; it is not a cross product of arbitrary spacetime vectors.

If $F_1\ne0$, choose a nonzero component $Z_{1k}$. A vanishing
cross product makes every two-component minor zero, so
$Z_{1k}Z_{2j}=Z_{2k}Z_{1j}$ for every $j$. Therefore
$\mathbf Z_2=\lambda\mathbf Z_1$, where
$\lambda=Z_{2k}/Z_{1k}=a+ib$. Conversely, proportional complex vectors
have zero cross product. Thus

$$\boxed{[F_1,F_2]=0\quad\Longleftrightarrow\quad
F_2=(a+Ib)F_1,\qquad F_1\ne0.}$$

This is pointwise. If both fields are $C^1$ vacuum solutions and
$F_1$ is non-null on a connected open region, chapter 3 additionally
forces these multiplier coefficients to be constant.

## 3. Translation — unequal waves traveling in opposite directions {#solutions4-3-translation-unequal-waves-traveling-in-opposite-directions}

At the event under consideration, abbreviate
$f=f_+(z-ct)$ and $g=f_-(z+ct)$. These are real signed amplitudes.
The total field has

$$
\boxed{
\mathbf E=(f+g)\hat x,\qquad
c\mathbf B=(f-g)\hat y.
}
$$

The invariants and energy quantities follow directly:

$$
p=4fg,\qquad q=0,\qquad
u=\epsilon_0(f^2+g^2),
$$

$$
\mathbf S=\epsilon_0c(f^2-g^2)\hat z,\qquad
\chi=2\epsilon_0|fg|.
$$

For a nonzero total field,

$$
\boxed{
\mathbf v_E=c\frac{f^2-g^2}{f^2+g^2}\hat z,\qquad
v_E=|\mathbf v_E|=c\frac{|f^2-g^2|}{f^2+g^2}.
}
$$

Where both profiles are nonzero, $\chi>0$. The selected signed rest
velocity along $z$ is

$$
\boxed{
v_{{\rm rest},z}
=c\frac{f^2-g^2}{f^2+g^2+2|fg|}
=c\frac{|f|-|g|}{|f|+|g|}.
}
$$

Its sign follows the stronger energy contribution. The absolute values
are essential: relative signs change electric versus magnetic dominance,
but do not change either constituent's positive energy.

For $f=3E_0/2$ and $g=E_0/2$,

$$
\mathbf E=2E_0\hat x,\qquad c\mathbf B=E_0\hat y,
$$

$$
u=\frac52\epsilon_0E_0^2,\qquad
\chi=\frac32\epsilon_0E_0^2,\qquad
v_E=\frac45c,\qquad v_{{\rm rest},z}=\frac12c.
$$

This recovers chapter 2's crossed-field example from two null
constituents.

If exactly one profile vanishes, the total is nonzero and null:
$v_E=c$, while the formal signed rest expression reaches $+c$ or
$-c$ and does not describe a timelike rest observer.
If both profiles vanish, the total field is zero and both velocity
ratios are undefined.

## 4. Counterexample — rotating components while keeping the wavefront fixed {#solutions4-4-counterexample-rotating-components-while-keeping-the-wavefront-fixed}

Here $A$ is a dimensionless algebra element and $B$ denotes the input
bivector:

$$
A=\sigma_3,\qquad
B=E_0h(x-ct)(\sigma_2+I\sigma_3).
$$

Since $A^2=1$, $A^{-1}=A$. Its conjugation reverses $\sigma_1,\sigma_2$
and preserves $\sigma_3$. It also commutes with $I$. Hence

$$
\boxed{M_A(B)=ABA^{-1}
=E_0h(x-ct)(-\sigma_2+I\sigma_3).}
$$

The resulting observer fields are

$$
\mathbf E'=-E_0h\,\hat y,\qquad
\mathbf B'=\frac{E_0}{c}h\,\hat z.
$$

Their square remains zero. Wherever $h\ne0$, they are nonzero and
null, but their Poynting vector points along $-\hat x$ while the
profile still moves along $+\hat x$.

A prime on $h$ means differentiation with respect to its argument.
Both divergences vanish. The Ampère–Maxwell residual is

$$
\nabla\times\mathbf B'
-\frac1{c^2}\partial_t\mathbf E'
=-\frac{2E_0}{c}h'\hat y.
$$

Thus the electric-source sector would require

$$
\boxed{\rho=0,\qquad
\mathbf j=-2\epsilon_0cE_0h'\hat y.}
$$

Faraday's residual is independently

$$
\boxed{
\partial_t\mathbf B'+\nabla\times\mathbf E'
=-2E_0h'\hat z.
}
$$

Ordinary electric current cannot repair that equation while these
fields remain fixed. Maxwell fails wherever $h'\ne0$, despite the
preserved null square.

A complete spatial half-turn about $z$ rotates the argument as well:
the old $x$ coordinate becomes $-x$. Set $\eta=-x-ct$ and use

$$
\mathbf E_R=-E_0h(\eta)\hat y,\qquad
\mathbf B_R=\frac{E_0}{c}h(\eta)\hat z.
$$

Now

$$
\nabla\times\mathbf E_R=E_0h'\hat z
=-\partial_t\mathbf B_R,
$$

$$
\nabla\times\mathbf B_R=\frac{E_0}{c}h'\hat y
=\frac1{c^2}\partial_t\mathbf E_R.
$$

Both divergences still vanish. The fully rotated spatial field is
vacuum. Rotating only components at a fixed point and rotating an entire
spatial field are different operations.

## 5. Assumption check — exactly when can the total local flux vanish? {#solutions4-5-assumption-check-exactly-when-can-the-total-local-flux-vanish}

Use the chapter's polarization bases, with
$0\le\varphi\le\pi$, $u_1,u_2>0$, and relative duality angle
$\delta$. Let $s=\sqrt{u_1u_2}$. Subtracting the given formulas,

$$
\begin{aligned}
u-\chi
&=u_1+u_2+s(1+\cos\varphi)\cos\delta-s(1-\cos\varphi)\\
&=(\sqrt{u_1}-\sqrt{u_2})^2
+s(1+\cos\varphi)(1+\cos\delta)\\
&=\boxed{
(\sqrt{u_1}-\sqrt{u_2})^2
+2s(1+\cos\varphi)\cos^2(\delta/2).
}
\end{aligned}
$$

Both terms are nonnegative. At nonzero total energy, the identity
$u^2-|\mathbf S|^2/c^2=\chi^2$ gives
$\mathbf S=0$ precisely when $u=\chi$.

For an interior crossing angle $0<\varphi<\pi$, both terms vanish
exactly when

$$\boxed{u_1=u_2,\qquad\delta=\pi\pmod{2\pi}.}$$

Then $u=\chi=u_1(1-\cos\varphi)>0$: this is a genuine nonzero field
with zero local flux.

For opposite directions, $\varphi=\pi$, the second term vanishes
regardless of phase. Zero flux requires $u_1=u_2$, with any $\delta$.
Here $u=\chi=2u_1>0$.

For coincident directions, $\varphi=0$, we have $\chi=0$.
The equality condition still requires equal densities and opposite
phases, but then $u=0$ and the field cancels. It does not produce a
nonzero rest field. Any nonzero copropagating sum remains null and has
$|\mathbf S|=cu$.

These are conditions at the event being evaluated. Amplitudes and phases
may vary across space and time; a local cancellation does not establish
zero flux throughout a region. Nor do local field values establish
finite total energy. The spatial profile and boundary behavior must
be supplied separately.

## 6. Transfer — a null sandwich is not a projection {#solutions4-6-transfer-a-null-sandwich-is-not-a-projection}

For any bivectors $A,B$, define $K=(AB+BA)/2$. Then
$BA=2K-AB$, and multiplication on the left by $A$ gives

$$
ABA=2AK-A^2B.
$$

The element $K$ has scalar and pseudoscalar parts, which commute with
the bivector $A$. Therefore

$$\boxed{ABA=2KA-A^2B.}$$

Now choose the dimensionless null element and the specified input:

$$
A=\sigma_1+I\sigma_2,\qquad
B=E_0(\sigma_1-I\sigma_2),\qquad A^2=0.
$$

Their complex bilinear overlap is

$$
K\ \longleftrightarrow\
E_0(\hat x+i\hat y)\cdot(\hat x-i\hat y)
=2E_0.
$$

Thus, for $N_A(B)=ABA$,

$$\boxed{N_A(B)=4E_0A\ne0.}$$

Applying the map a second time gives

$$
\boxed{
N_A^2(B)=A(ABA)A=A^2BA^2=0.
}
$$

Here $N_A^2$ means composition of maps. The same identity holds for
every input, not just the displayed $B$.

The formula $N_A(B)=2KA$ shows that every output lies in the complex
line $\{(a+Ib)A:a,b\in\mathbb R\}$. This is the real two-dimensional
span of $A$ and $IA$. The displayed input produces a nonzero real
multiple of $A$, and multiplying the input by $I$ produces its
dual, so the whole line is attained.

A projector satisfies $P^2=P$ and fixes its image. This nonzero
sandwich instead satisfies $N_A^2=0$ and maps its entire image to zero.
It is nilpotent, not a projector.

For a non-null $A$, the normalized map
$M_A(B)=ABA^{-1}$ behaves differently:

$$
M_A^2(B)=A^2BA^{-2}=B,
$$

because $A^2$ is scalar–pseudoscalar and commutes with $B$.
It is an involution: two applications restore the input.
It also preserves the field square,

$$[M_A(B)]^2=AB^2A^{-1}=B^2.$$

These are pointwise algebraic properties. Exercise 4 shows why preserving
a field square does not by itself preserve Maxwell's differential
equation.

Return to [chapter 4](#ch4), or continue to
[Rotating a field](#ch5).


# Worked solutions - chapter 5 {#solutions5}

These solutions accompany the [six core exercises](#ch5-six-core-exercises).
Use the [shared conventions](#conventions), $E_0>0$, the full
commutator $[A,B]=AB-BA$, and $x^0=ct$. Rotors are dimensionless.
First-derivative identities require $C^1$ fields; the curvature
calculations assume enough regularity to commute second partial
derivatives, with $C^2$ sufficient.

## 1. Prediction — a rotor and a duality multiplier perform different operations {#solutions5-1-prediction-a-rotor-and-a-duality-multiplier-perform-different-operations}

The rotation-plane bivector satisfies

$$
Q=I\sigma_3=\sigma_1\sigma_2,\qquad
Q^2=-1,\qquad \widetilde Q=-Q.
$$

Separate the even and odd powers in the exponential series:

$$
\boxed{
R=\cos(\theta/2)-Q\sin(\theta/2),\qquad
\widetilde R=\cos(\theta/2)+Q\sin(\theta/2).
}
$$

In particular $R\widetilde R=1$. The products
$Q\sigma_1=-\sigma_2$, $\sigma_1Q=\sigma_2$,
$Q\sigma_2=\sigma_1$, and $\sigma_2Q=-\sigma_1$ give

$$
\boxed{
R\sigma_1\widetilde R=\cos\theta\,\sigma_1+\sin\theta\,\sigma_2,
}
$$

$$
\boxed{
R\sigma_2\widetilde R=-\sin\theta\,\sigma_1+\cos\theta\,\sigma_2.
}
$$

The axis $\sigma_3$ commutes with $Q$, so
$R\sigma_3\widetilde R=\sigma_3$. These are the usual three-dimensional
rotation formulas about $+\hat z$, obtained from multiplication in
the rotation plane.

Both rotor factors contribute: their half-angle terms combine through
$\cos^2(\theta/2)-\sin^2(\theta/2)=\cos\theta$ and
$2\sin(\theta/2)\cos(\theta/2)=\sin\theta$. Thus the physical
rotation angle is $\theta$. At $\theta=2\pi$, $R=-1$, but
$(-1)X(-1)=X$ for every multivector. Opposite rotor signs describe
the same conjugation action.

For $F_0=E_0\sigma_1$, a spatial quarter-turn gives

$$
RF_0\widetilde R=E_0\sigma_2,
\qquad \mathbf E'=E_0\hat y,\quad \mathbf B'=0.
$$

Its invariants remain $p'=E_0^2,q'=0$. A quarter-turn in the
duality plane instead gives

$$
e^{I\pi/2}F_0=IE_0\sigma_1,
\qquad \mathbf E'=0,\quad c\mathbf B'=E_0\hat x,
$$

with $p'=-E_0^2,q'=0$. Both have energy density
$\epsilon_0E_0^2/2$ and zero flux, but they are different fields.
A proper Lorentz rotor preserves $F^2=p+Iq$; duality generally
rotates this scalar–pseudoscalar pair.

## 2. Derivation — remove the derivative of the changing frame {#solutions5-2-derivation-remove-the-derivative-of-the-changing-frame}

Differentiate $R\widetilde R=1$ and multiply on the left by
$\widetilde R$:

$$
\boxed{\partial_\mu\widetilde R
=-\widetilde R(\partial_\mu R)\widetilde R.}
$$

Define $W_\mu=(\partial_\mu R)\widetilde R$ and
$\Omega_\mu=2W_\mu$. Reversing the product,

$$
\widetilde W_\mu=R(\partial_\mu\widetilde R)=-W_\mu,
\qquad \widetilde\Omega_\mu=-\Omega_\mu.
$$

Because $R$ is even, $W_\mu$ contains only spacetime grades
0, 2 and 4. Reversion preserves grades 0 and 4 and reverses grade 2.
The displayed minus sign therefore leaves only grade 2: the connection
generator is a bivector, not an arbitrary multivector.

For $X'=RX\widetilde R$, keep all three product-rule terms:

$$
\begin{aligned}
\partial_\mu X'
&=(\partial_\mu R)X\widetilde R
+R(\partial_\mu X)\widetilde R
+RX(\partial_\mu\widetilde R)\\
&=W_\mu X'+R(\partial_\mu X)\widetilde R-X'W_\mu.
\end{aligned}
$$

Hence

$$
\boxed{
\partial_\mu X'
=R(\partial_\mu X)\widetilde R+\tfrac12[\Omega_\mu,X'].
}
$$

The corrected derivative

$$
D_\mu Y=\partial_\mu Y-\tfrac12[\Omega_\mu,Y]
$$

therefore satisfies $D_\mu X'=R(\partial_\mu X)\widetilde R$.
The correction subtracts the variation of the representation itself.
The coordinate index has not been rotated: $\partial_\mu$ still
differentiates with respect to the original $x^\mu$. For a constant
rotor, $\Omega_\mu=0$, and this reduces to ordinary differentiation
followed by the same constant rotation.

It is a product-rule derivative on arbitrary multivectors, since

$$
[\Omega_\mu,YZ]=[\Omega_\mu,Y]Z+Y[\Omega_\mu,Z].
$$

Combining this identity with the ordinary product rule gives
$D_\mu(YZ)=(D_\mu Y)Z+Y(D_\mu Z)$.

## 3. Translation — a spatially twisted electric field fails Faraday's law {#solutions5-3-translation-a-spatially-twisted-electric-field-fails-faradays-law}

With $\theta=\kappa z$, exercise 1 gives the laboratory fields

$$
\mathbf E=E_0(\cos\kappa z\,\hat x+\sin\kappa z\,\hat y),
\qquad \mathbf B=0.
$$

Thus

$$
p=E_0^2,\qquad q=0,\qquad
u=\frac{\epsilon_0E_0^2}{2},\qquad \mathbf S=0.
$$

The two divergence equations and Ampère–Maxwell equation give

$$
\nabla\cdot\mathbf E=0\ \Rightarrow\ \rho=0,\qquad
\nabla\cdot\mathbf B=0,
$$

$$
\nabla\times\mathbf B-c^{-2}\partial_t\mathbf E=0
\ \Rightarrow\ \mathbf j=0.
$$

However, the remaining equation has residual

$$
\boxed{
\partial_t\mathbf B+\nabla\times\mathbf E
=(-\partial_zE_y,\partial_zE_x,0)
=-\kappa\mathbf E\ne0.
}
$$

The fixed pair cannot satisfy ordinary Maxwell equations for any
electric charge or current. Electric sources do not enter Faraday's
law. Preserving the field invariants has not preserved the field law.
At every event this is an algebraically admissible, non-null pure
electric field with zero local flux. The failure appears when Maxwell
compares neighboring events. Since $\kappa$ has inverse-length units,
the residual has electric-field units divided by length, as required.
At $\kappa=0$, the twist and the residual both disappear.

For the frame description,

$$
\Omega_z=-\kappa Q,\qquad
\partial_zF'=\kappa E_0(-\sin\kappa z\,\sigma_1
+\cos\kappa z\,\sigma_2)
=\tfrac12[\Omega_z,F'].
$$

Consequently $D_zF'=0$, and all other $D_\mu F'$ also vanish.
Rotate the reciprocal basis to
$\Gamma^\mu=R\gamma^\mu\widetilde R$. Then

$$
\boxed{
\Gamma^\mu D_\mu F'
=R(\gamma^\mu\partial_\mu F_0)\widetilde R=0.
}
$$

This describes the original constant vacuum field with all geometric
objects transformed consistently. It uses the unchanged coordinate
labels but a changed representation and derivative. Interpreting the
same displayed $F'$ as a new physical field in the fixed laboratory
basis instead requires the ordinary derivative, which fails above.

## 4. Counterexample — a rotating electric direction requires current but no local power {#solutions5-4-counterexample-a-rotating-electric-direction-requires-current-but-no-local-power}

For $\theta=\omega t$,

$$
\Omega_0=-\frac{\omega}{c}Q,\qquad
\mathbf E(t)=E_0(\cos\omega t\,\hat x+\sin\omega t\,\hat y),
\qquad \mathbf B=0.
$$

The factor $1/c$ follows from $\partial_0=c^{-1}\partial_t$.
Spatial uniformity makes both divergences and both curls vanish.
Faraday's equation is satisfied, while Ampère–Maxwell requires

$$
\boxed{
\rho=0,\qquad
\mathbf j=-\epsilon_0\partial_t\mathbf E
=\epsilon_0E_0\omega
(\sin\omega t\,\hat x-\cos\omega t\,\hat y).
}
$$

Therefore $|\mathbf j|=\epsilon_0E_0|\omega|$.
The spatially uniform current also has zero divergence, consistent
with charge continuity. There is no magnetic Maxwell residual.

Current is perpendicular to the instantaneous electric field:

$$
\mathbf j\cdot\mathbf E
=-\frac{\epsilon_0}{2}\partial_t(E^2)=0.
$$

Since $u=\epsilon_0E_0^2/2$ is constant and $\mathbf S=0$,
Poynting's identity reads

$$
\boxed{\partial_tu+\nabla\cdot\mathbf S
=-\mathbf j\cdot\mathbf E=0.}
$$

A source can change the field's direction without changing its local
energy density. This does not specify the dynamics or energy costs of
whatever supplies that current. A globally uniform nonzero field has
infinite total energy; the example is a local idealization.

In a frame-only rewriting of $F_0$, the connection cancels the time
dependence and the represented physical source remains zero. For the
actively rotating field at fixed laboratory coordinates, the displayed
electric current is required. These are distinct uses of the same
rotor formula.
The limit $\omega=0$ returns the constant field and zero current.
For nonzero $\omega$, the calculation supplies a consistent prescribed
total source; it does not derive that source from a particular model
of charged matter.

## 5. Assumption check — a changing frame need not have curvature {#solutions5-5-assumption-check-a-changing-frame-need-not-have-curvature}

For $D_\mu=\partial_\mu+[A_\mu,\cdot]$, expand once before
antisymmetrizing:

$$
\begin{aligned}
D_\mu D_\nu X={}&\partial_\mu\partial_\nu X
+[\partial_\mu A_\nu,X]
+[A_\nu,\partial_\mu X]\\
&+[A_\mu,\partial_\nu X]
+[A_\mu,[A_\nu,X]].
\end{aligned}
$$

Subtract the expression with $\mu,\nu$ exchanged. Commuting
coordinate partials cancel, as do the terms containing first derivatives
of $X$. The commutator identity

$$
[A_\mu,[A_\nu,X]]-[A_\nu,[A_\mu,X]]
=[[A_\mu,A_\nu],X]
$$

leaves

$$
\boxed{
[D_\mu,D_\nu]X=[K_{\mu\nu},X],\qquad
K_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu
+[A_\mu,A_\nu].
}
$$

The first two terms measure how the connection changes across the
coordinate directions. The last measures whether the two connection
actions commute. Both contributions are necessary: constant connection
coefficients can still have nonzero curvature.

For a rotor-generated connection, set
$W_\mu=(\partial_\mu R)\widetilde R$, so $A_\mu=-W_\mu$.
Exercise 2's inverse derivative gives

$$
\partial_\mu W_\nu
=(\partial_\mu\partial_\nu R)\widetilde R-W_\nu W_\mu.
$$

For $C^2$ rotors, the mixed second derivatives cancel. Hence

$$
\partial_\mu W_\nu-\partial_\nu W_\mu=[W_\mu,W_\nu],
$$

$$
\boxed{K_{\mu\nu}=-[W_\mu,W_\nu]+[W_\mu,W_\nu]=0.}
$$

No Maxwell equation or special choice of $X$ entered this proof.
The cancellation holds for the connection acting on every multivector.

Nonzero $\Omega_\mu$ can simply record a varying frame. It does not
establish curvature or a physical electromagnetic source. With
length-valued coordinates, $A_\mu$ has units of inverse length and
$K_{\mu\nu}$ of inverse length squared.

These formulas use commuting coordinate derivatives. An arbitrary
position-dependent Lorentz frame is not automatically a coordinate
Jacobian. If derivatives along noncommuting directions $e_a$ are
introduced, the curvature operator is
$[D_{e_a},D_{e_b}]-D_{[e_a,e_b]}$; the extra term removes the
directions' own failure to commute. That additional frame bookkeeping
is not needed for this calculation.

The proof establishes that one smooth rotor produces zero curvature.
Reversing the implication requires a separate existence argument.
Extending such a representation over an entire domain also raises
global questions, including transport around noncontractible closed
loops. The calculation alone is not a global converse or a theorem
about holonomy, the net transformation from transport around a loop.

## 6. Transfer — one field can be blind to nonzero curvature {#solutions5-6-transfer-one-field-can-be-blind-to-nonzero-curvature}

The prescribed constant connection has

$$
A_x=\frac\kappa2 I\sigma_1,\qquad
A_y=\frac\kappa2 I\sigma_2,
$$

with other components zero. Its ordinary derivatives vanish, but its
components do not commute:

$$
[I\sigma_1,I\sigma_2]
=-[\sigma_1,\sigma_2]=-2I\sigma_3.
$$

Therefore

$$\boxed{K_{xy}=[A_x,A_y]=-\frac{\kappa^2}{2}I\sigma_3\ne0.}$$

Since $[I\sigma_3,\sigma_1]=-2\sigma_2$, the response of
$F=E_0\sigma_1$ is

$$
\boxed{
[D_x,D_y]F=[K_{xy},F]=\kappa^2E_0\sigma_2.
}
$$

One can see the order dependence directly. For this constant field,

$$
D_xF=0,\qquad D_yF=\kappa E_0\sigma_3,\qquad
D_xD_yF=\kappa^2E_0\sigma_2,\qquad D_yD_xF=0.
$$

Ordinary derivatives of the constant field vanish; the prescribed
connection contributes the nonzero response. Its units are field
divided by length squared, and its size is quadratic in $\kappa$.

For $F=E_0\sigma_3$, however,

$$
[K_{xy},F]=0,
$$

because $I\sigma_3$ commutes with $\sigma_3$. One vanishing
field response does not establish flatness: the curvature generator
may commute with that particular probe.

Exercise 5 proves that this connection cannot equal
$-(\partial_\mu R)\widetilde R$ for a single smooth rotor on
any open patch where $\kappa>0$. Its nonzero curvature is an
obstruction even though its coefficients are constant.
The connection here is additional specified input. No gravitational
interpretation follows from this algebraic example alone.

Return to [chapter 5](#ch5), or complete the core
with the [field laboratory](#laboratory).
