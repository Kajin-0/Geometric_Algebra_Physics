# Reading the field

What should a mathematical language help us see?

For electromagnetism, a useful answer is a connection between things that
initially look separate: electric and magnetic fields, conservation and
propagation, radiation and local rest frames, interference and energy flow,
physical rotation and a rotating description.

This text develops geometric algebra by following those connections. We
will repeatedly choose an operation on a field, calculate its consequences,
and ask what the result means physically. The end of the core is a worked
analysis of a standing field using all five chapters.

## 1. What do you need before starting?

Assume familiarity with vectors, derivatives, Maxwell's equations, and the
basic idea of an inertial observer. Elementary special-relativistic language
is helpful. Geometric algebra is introduced as needed.

The [convention sheet](conventions.md) collects notation, signs and units.
Use it as a reference while [chapter 1](01-one-field.md) builds the
geometric product and the observer split step by step.

Three questions should accompany every calculation:

1. **What object is being manipulated?** A spacetime field, its components
   relative to an observer, an operator, or an internal material state?
2. **What operation is being applied?** A derivative, product, inverse,
   projection, or change of representation?
3. **What follows physically?** An invariant, a conservation law, an allowed
   field change, a required source, or a limitation of the stated data?

These questions prevent a compact notation from concealing an assumption.

## 2. What is the route through the book?

| Chapter | Guiding question | Operation to learn | Result to explain in words |
|---|---|---|---|
| [1. One field, one equation](01-one-field.md) | Why do charge conservation and waves come from one equation? | Differentiate and separate grades | Some grades must vanish; others describe propagation |
| [2. Squaring a field](02-field-geometry.md) | Can the algebra tell whether the field has a local rest frame? | Square and invert | Nullity is a geometric degeneracy with a physical energy-flow meaning |
| [3. Changing a field](03-modulation.md) | Which local changes preserve a vacuum field? | Apply the product rule; inspect inverse or kernel | A null traveling field permits profile freedom that a non-null common multiplier does not |
| [4. Combining fields](04-superposition.md) | How can two light fields have zero total local energy flux? | Superpose and inspect mutual products | A linear field equation can have quadratic energy and invariant geometry |
| [5. Rotating a field](05-rotating-fields.md) | Why does a changing frame alter the derivative? | Rotate, differentiate, commute | A connection corrects for the frame; its curvature tests something further |

Then use the [field laboratory](field-laboratory.md) to analyze one field
through the entire sequence. Advanced sections have explicit entry routes;
they can be skipped without losing the next core idea.

## 3. What does “one field” mean?

We use flat spacetime with signature \(+---\), \(x^0=ct\), and basis
\(\gamma_\mu\). The geometric product of vectors is

$$ab=a\cdot b+a\wedge b.$$

Its scalar part measures their metric relation. Its bivector part represents
an oriented plane. A bivector is therefore not merely another name for an
ordinary spatial arrow.

Choose the observer \(\gamma_0\). The relative spatial basis
\(\sigma_i=\gamma_i\gamma_0\) squares to \(+1\). Each \(\sigma_i\) is a
spacetime bivector even though the observer uses it as a spatial direction.
This explains the apparently mixed notation

$$F=\mathbf E+Ic\mathbf B,\qquad
I=\gamma_0\gamma_1\gamma_2\gamma_3,\qquad I^2=-1.$$

The whole object \(F\) is a spacetime bivector. The electric and magnetic
pieces are its decomposition relative to that observer.

An observer change can change \(\mathbf E\) and \(\mathbf B\). It does not
change the underlying physical field. A physical change of \(F\) is a
different operation.

The complex vector \(\mathbf Z=\mathbf E+ic\mathbf B\) will occasionally
translate the same calculations into familiar components. Here \(i\)
represents the action of \(I\). It does not mean that a time-harmonic phasor
has been introduced.

## 4. Which distinctions should stay visible?

### Simple, null and invertible

For the field,

$$
F^2=p+Iq,\qquad
p=E^2-c^2B^2,\qquad q=2c\,\mathbf E\cdot\mathbf B.
$$

The pseudoscalar part is \(F\wedge F=Iq\). In four dimensions a nonzero
bivector is simple, meaning a single wedge of two spacetime vectors, exactly
when that part vanishes.

Nullity is more restrictive: a nonzero null field has both \(p=0\) and
\(q=0\). Clifford invertibility instead asks whether \(p^2+q^2\ne0\).
The following events, with \(E_0>0\), separate the three questions:

| Fields at an event | \(p/E_0^2\) | \(q/E_0^2\) | Simple? | Null? | Invertible? |
|---|---:|---:|---|---|---|
| \(\mathbf E=E_0\hat x,\ \mathbf B=0\) | 1 | 0 | Yes | No | Yes |
| \(\mathbf E=E_0\hat x,\ c\mathbf B=E_0\hat y\) | 0 | 0 | Yes | Yes | No |
| \(\mathbf E=E_0\hat x,\ c\mathbf B=E_0\hat x\) | 0 | 2 | No | No | Yes |

Do not replace “null” with “zero.” The second field has positive energy.
At the actual zero field, ratios such as energy flux divided by energy
density are undefined.

### Invariant square versus positive energy norm

The complex translation makes the distinction especially concrete. For
\(\mathbf Z=(1,i,0)\),

$$\mathbf Z\cdot\mathbf Z=1+i^2=0,\qquad
\mathbf Z^\dagger\mathbf Z=1+|i|^2=2.$$

The bilinear product measures invariant field geometry. The Hermitian
product supplies a positive observer-dependent norm. Their different
answers are physically useful.

### Energy flow versus a rest-frame boost

The local energy density and Poynting vector are

$$u=\frac{\epsilon_0}{2}(E^2+c^2B^2),\qquad
\mathbf S=\epsilon_0c^2\mathbf E\times\mathbf B.$$

Chapter 2 derives

$$
\chi^2=u^2-\frac{|\mathbf S|^2}{c^2},\qquad
\mathbf v_{\rm rest}=\frac{\mathbf S}{u+\chi}.
$$

Here \(\chi\) is the nonnegative root. The formula constructs a timelike
zero-flux observer only for a non-null field, \(\chi>0\). For a nonzero
null field it would require speed \(c\), so no such observer exists.

The energy-flow speed \(|\mathbf S|/u\) and the observer boost
\(|\mathbf v_{\rm rest}|\) are different quantities. Crossed fields with
\(E=2cB\) give \(0.8c\) and \(0.5c\), respectively. Neither formula alone
describes the global motion of an arbitrary pulse or a signal in matter.

### An algebraic transformation versus a new solution

A transformation may preserve \(F^2\) while failing Maxwell's differential
equation. The derivative acts on the transformation as well as on the field.

A position-dependent rotor used to change the description requires a
corresponding transformed derivative. A rotor used to change the physical
field at fixed laboratory coordinates requires a new Maxwell check.
If the residual has a magnetic-law part, an ordinary electric current
cannot repair it.

## 5. What are the recurring examples?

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

## 6. What can the optional material studies teach?

The later investigations are organized around a few physical ideas:

**A symmetry can limit what can be inferred.** If an observable is unchanged
by a transformation, more precise measurements of that observable alone
cannot distinguish the related models. The light-and-geometry study makes
this concrete through conformal scaling.

**A zero can simplify a product rule.** In the scalar illustration
\(D(x)=\varepsilon(x)E(x)\),

$$D'=\varepsilon'E+\varepsilon E'.$$

At a field node \(E(x_0)=0\), the first term disappears while the second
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
[concept map](../CONCEPT_MAP.md). The full reconstruction protocols,
conditioning constants and continuum proofs remain there for a reader who
chooses that level of detail.

## 7. What marks completion of the core?

You should be able to take the field in the closing laboratory, verify its
Maxwell equation, classify its local geometry, explain its energy flow, test
a proposed modulation, and describe it in a varying frame without inventing
new physical sources.

You should also be able to identify which claim is pointwise, which needs
an open region, and which would need information about a material,
boundary or measurement procedure.

Start with [One field, one equation](01-one-field.md). The route has an
endpoint; the optional studies are available after it.
