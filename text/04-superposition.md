# 4. Combining fields

**How can two light fields combine into a field with a local rest frame?**

Each of two null fields has \(|\mathbf S_i|=cu_i\). It is tempting to
expect the same relation for their sum. But Maxwell's equation is linear
in the field, while energy, momentum flow and field invariants are
quadratic. Their mutual products contain information that neither field
has by itself.

**Core route.** Read §§4.1–4.2, skip the optional §4.3, and continue with
§§4.4–4.5 through the six core exercises. The angular/Fourier argument
and §4.6 are optional. The [field laboratory](field-laboratory.md)
later develops a standing-wave example across all five chapters.
The next core chapter is [Rotating a field](05-rotating-fields.md).

We use the [shared conventions](conventions.md) and one fixed Cartesian
observer. All energy densities, directions and angles appearing together
refer to that observer. The formulas are instantaneous: no averaging
over an optical cycle or unmentioned phasor convention is used.
Fields are \(C^1\) where differentiated. Algebraic statements at one event
need no assumption about total energy over all space.

**Make a prediction.** Two equal null fields have the same propagation
direction and the same polarization. Does their sum have twice the
energy density or four times? If one field is reversed, is the resulting
zero flux a nonzero field at rest? We will keep these questions distinct.

## 4.1 Two crossing radiation fields

### Why does addition introduce mutual products?

If \(F_1,F_2\) are vacuum solutions, linearity gives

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

Expanding \(F_j=\mathbf E_j+Ic\mathbf B_j\) gives

$$
\boxed{
K_{12}=
(\mathbf E_1\cdot\mathbf E_2-c^2\mathbf B_1\cdot\mathbf B_2)
+Ic(\mathbf E_1\cdot\mathbf B_2+\mathbf E_2\cdot\mathbf B_1).
}
$$

Both parts matter. A scalar dot product alone would discard the second
mutual invariant.

### Which overlap describes geometry, and which describes energy?

Use the observer's complex-vector translation

$$\mathbf Z_j=\mathbf E_j+ic\mathbf B_j.$$

As in chapter 3, \(i\) represents the action of \(I\) in this translation;
it is not an assumption of harmonic time dependence. Extending the
relative-vector product
\(\mathbf a\mathbf b=\mathbf a\cdot\mathbf b+I(\mathbf a\times\mathbf b)\)
to these complex coefficients gives the dictionary

$$
K_{12}\ \longleftrightarrow\ \mathbf Z_1\cdot\mathbf Z_2,
\qquad
C_{12}\ \longleftrightarrow\ i\,\mathbf Z_1\times\mathbf Z_2.
$$

The cross product here is extended bilinearly to complex components.
For a sign check, \(\sigma_1\sigma_2=I\sigma_3\), while
\(\sigma_2\sigma_1=-I\sigma_3\). Our full commutator is therefore
\([\sigma_1,\sigma_2]=2I\sigma_3\).

Now compare the two overlaps:

| Operation | Meaning |
|---|---|
| \(\mathbf Z_1\cdot\mathbf Z_2\), with no conjugation | Mutual scalar–pseudoscalar contribution to \(F^2\) |
| \(\mathbf Z_1^\dagger\mathbf Z_2\), conjugating the first factor | Its real part gives energy interference in the chosen observer frame |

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

When both fields are null, \(F_1^2=F_2^2=0\), so the total square is
\(2K_{12}\). Chapter 2's proper energy density then becomes

$$
\chi=\frac{\epsilon_0}{2}|(F_1+F_2)^2|
=\epsilon_0|K_{12}|.
$$

Here \(|s+It|=\sqrt{s^2+t^2}\) is the magnitude in the
scalar–pseudoscalar plane. It is not the positive energy norm
\(\mathbf Z^\dagger\mathbf Z\).

### How does the crossing angle enter?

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

They obey \(\mathbf n_i\times\mathbf e_i=\hat y\).
Every nonzero null field in either direction can be represented at
that event as

$$
\mathbf Z_1=A_1e^{i\theta_1}(\hat x+i\hat y),\qquad
\mathbf Z_2=A_2e^{i\theta_2}
(\cos\varphi\,\hat x-\sin\varphi\,\hat z+i\hat y),
$$

with \(A_i>0\). Each has
\(\mathbf Z_i\cdot\mathbf Z_i=0\),
\(\mathbf Z_i^\dagger\mathbf Z_i=2A_i^2\), and
\(u_i=\epsilon_0A_i^2\).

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

The individual \(u_i\) and the angle are observer dependent, but this
combination equals the invariant \(\chi\). Relative duality changes
rotate the total pair \(p,q\) through their phase sum; their magnitude,
and hence \(\chi\), is independent of those phases for two fields.

For equal individual densities \(u_0\),

$$\frac{\chi}{2u_0}=\sin^2(\varphi/2).$$

| Crossing angle | \(\chi/(2u_0)\) |
|---|---|
| \(30^\circ\) | \((2-\sqrt3)/4\approx6.70\%\) |
| \(90^\circ\) | \(1/2\) |
| \(180^\circ\) | \(1\) |

The denominator is the sum of the separate densities. The actual density
of the combined field still contains interference, which we calculate next.

## 4.2 Can local energy flow stop?

### What changes when we conjugate one factor?

For the same crossing fields, the Hermitian overlap is

$$
\mathbf Z_1^\dagger\mathbf Z_2
=A_1A_2e^{i(\theta_2-\theta_1)}(1+\cos\varphi).
$$

Define \(\delta=\theta_2-\theta_1\) using the transverse bases chosen
above. This is a relative duality angle in those bases, not an additional
basis-independent angle. The total energy density is

$$
\boxed{
u=u_1+u_2+\sqrt{u_1u_2}(1+\cos\varphi)\cos\delta.
}
$$

The bilinear overlap involved the phase **sum** and \(1-\cos\varphi\).
The Hermitian overlap involves the phase **difference** and
\(1+\cos\varphi\). Changing which factor is conjugated changes the
physical question answered by the calculation.

For \(u>0\), chapter 2 then gives the local flux-to-density speed:

$$\frac{v_E}{c}=\sqrt{1-\frac{\chi^2}{u^2}}.$$

Its vanishing means \(\mathbf S=0\) in this observer's frame. This is
not the velocity of either constituent wave.

### Worked anchor: two crossing fields with zero total flux

Let \(A_1=A_2=A\), so each field separately has density
\(u_0=\epsilon_0A^2\). Choose \(\theta_1=0,\theta_2=\pi\).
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

For every \(0<\varphi\le\pi\), the result is a nonzero pure electric
field at that event. The laboratory observer is already a local rest
observer of the sum.

![Propagation directions, transverse bases, and magnetic cancellation for two equal null fields crossing at 60 degrees.](figures/04-crossing-fields.svg)

*The figure shows the geometry at one event, with \(\varphi=60^\circ\)
and the common amplitude labeled \(E_0=A\).
Each separate density is \(u_0\), while the combined field has
\(u=\chi=u_0/2\) and \(\mathbf S=0\). The \(+\hat y\) direction points
into the page when \(x\) is right and \(z\) is up.*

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
\(A_i\) and phases
\(\theta_i=k(\mathbf n_i\cdot\mathbf x-ct)+\theta_{i0}\).
The traveling-profile argument from chapters 1 and 3 applies in each
direction. Appropriate phase constants realize the displayed event.
A local cancellation condition does not by itself specify the total
energy, boundary flux or time evolution of an entire pulse.

### Exactly when is the laboratory flux zero?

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

For \(u_i>0\), this gives all cases:

| Crossing angle | Condition for \(\mathbf S=0\) | Nature of the total field |
|---|---|---|
| \(0<\varphi<\pi\) | \(u_1=u_2\) and \(\delta=\pi\pmod{2\pi}\) | Nonzero, non-null; laboratory frame is a local rest frame |
| \(\varphi=\pi\) | \(u_1=u_2\), with any \(\delta\) | Nonzero, non-null; laboratory frame is a local rest frame |
| \(\varphi=0\) | \(u_1=u_2\) and \(\delta=\pi\pmod{2\pi}\) | Complete cancellation, \(u=0\) |

Thus a field at rest and the absence of a field are different endpoints.

### Contrast 1: same direction, strong interference, zero invariant

Take \(F_1=E_0(\sigma_1+I\sigma_2)\) and
\(F_2=e^{I\delta}F_1\). They are co-propagating null fields. Since
\(F_1^2=0\),

$$F_1F_2=F_2F_1=0,\qquad(F_1+F_2)^2=0.$$

Nevertheless, their energy interference is generally nonzero:

$$
\boxed{
u=4u_0\cos^2(\delta/2),\qquad
\mathbf S=cu\,\hat z,\qquad \chi=0,
\quad u_0=\epsilon_0E_0^2.
}
$$

At \(\delta=0\), the amplitude doubles and the energy density quadruples.
At \(\delta=\pi\), the fields cancel completely. The ratio
\(\mathbf S/u\) is undefined at cancellation; it is not a zero-speed
ratio for a nonzero field.

This example makes the distinction between overlaps unavoidable.
A zero bilinear overlap does not mean zero energy interference.
The separate \(u_i\) describe the components taken alone. Conservation
uses the full \(u,\mathbf S\), including cross terms and any sources or
boundary flux involved in preparing the field.

### Contrast 2: opposite directions with unequal profiles

Return to the real traveling profiles at the end of chapter 3:

$$
F=f_+(z-ct)(\sigma_1+I\sigma_2)
 +f_-(z+ct)(\sigma_1-I\sigma_2).
$$

The amplitudes \(f_\pm\) have electric-field units and may have either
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

Where both profiles are nonzero, \(\chi>0\), and the particular
zero-flux boost selected in chapter 2 is

$$
\boxed{
\mathbf v_{\rm rest}
=\frac{\mathbf S}{u+\chi}
=c\frac{|f_+|-|f_-|}{|f_+|+|f_-|}\hat z.
}
$$

For \(f_+=3E_0/2,\ f_-=E_0/2\), the total is the earlier
crossed-field example:
\(\mathbf E=2E_0\hat x,\ c\mathbf B=E_0\hat y\).
Its flux-to-density speed is \(4c/5\), while the boost removing that
flux is only \(c/2\).

If one profile vanishes and the other does not, the total becomes null.
The formal light-speed limit of the rest-boost expression then ceases
to describe a timelike observer. If both vanish, energy and flux vanish
and their ratio is undefined. The field laboratory will use these
distinctions to analyze an entire standing-wave pattern.

## 4.3 Three radiation fields: a triangle in the invariant plane

**Optional extension.** The core route resumes at §4.4.

For three null fields, the square of their sum is the sum of three mutual anticommutators. Define

$$L_{ij}=\sqrt{u_iu_j}(1-\cos\varphi_{ij}),\qquad L_\Sigma=L_{12}+L_{23}+L_{31}.$$

Independent duality rotations change the phases of the three complex mutual invariants by \(\theta_i+\theta_j\). These three phase sums can be prescribed independently: solve the invertible real linear system for the three angles and then reduce modulo \(2\pi\).

The attainable proper energy densities therefore form the interval

$$\boxed{\max(0,2L_{\max}-L_\Sigma)\le\chi\le L_\Sigma.}$$

Zero is attainable if and only if the three lengths satisfy triangle inequalities. The triangle closes in the scalar–pseudoscalar plane, not physical space. A zero invariant is either a null total field or the zero field; with three distinct directions the three nonzero polarization lines have linearly independent representatives (the projective null conic has no three collinear distinct points), so the sum cannot vanish. The last fact can also be verified via a Vandermonde parametrization of the null conic. Global nullity over an extended region is a different, differential question.

## 4.4 When do fields commute?

What does the vanishing of the other part of the geometric product tell
us? Our dictionary gives

$$
[F_1,F_2]\ \longleftrightarrow\
2i\,\mathbf Z_1\times\mathbf Z_2.
$$

For \(\mathbf Z_1\ne0\), a zero complex cross product means the two
vectors are proportional over the complex numbers. To prove this,
choose any nonzero component of \(\mathbf Z_1\); the cross-product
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
that \(a,b\) are constant.

For smooth fields, the multiplier is itself smooth wherever \(F_1\ne0\).
An explicit observer formula is

$$
a+ib=
\frac{\mathbf Z_1^\dagger\mathbf Z_2}
     {\mathbf Z_1^\dagger\mathbf Z_1}.
$$

The denominator is strictly positive there, even if the base field is
null. No Clifford inverse was used to reconstruct this multiplier.

Now add the field equation. If both fields are vacuum and \(F_1\) is
non-null throughout a connected region, chapter 3 forces \(a,b\) to be
constant. **Pointwise commutation plus the differential law gives
regional rigidity.**

The null exception remains visible: a constant null \(F_1\) commutes
with \(a(z-ct)F_1\), and both can be vacuum with a varying \(a\).
At \(F_1=0\), every bivector commutes with it, so the proportionality
statement requires its explicit nonzero hypothesis.

## 4.5 The sandwich product

### What does placing one field on both sides of another do?

Let \(A,B\) be bivectors and set

$$K=\frac12(AB+BA).$$

The scalar–pseudoscalar \(K\) commutes with both. Multiply
\(AB+BA=2K\) on the left by \(A\):

$$A^2B+ABA=2KA.$$

Rearranging gives the elementary sandwich identity

$$\boxed{ABA=2KA-A^2B.}$$

This also proves that \(ABA\) is a bivector: a scalar–pseudoscalar
factor times a bivector is again a bivector.

When using the sandwich as a map of physical fields, we take \(A\)
dimensionless, obtained if necessary by dividing a reference field by a
fixed field scale. Then \(B\) and \(ABA\) have the same units.
The normalized map below is independent of that choice of scale.

### What does the inverse allow for a non-null reference?

If \(A^2\ne0\), divide by its scalar–pseudoscalar square:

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

because \(B^2\) is scalar–pseudoscalar and commutes with \(A\).

Choose \(A=\sigma_3\). Direct multiplication yields

$$
M_A(\sigma_1)=-\sigma_1,\qquad
M_A(\sigma_2)=-\sigma_2,\qquad
M_A(\sigma_3)=\sigma_3.
$$

Since \(I\) commutes with \(A\), the same signs apply to the magnetic
basis \(I\sigma_i\). Thus both \(\mathbf E\) and \(\mathbf B\) undergo a
spatial half-turn about \(z\).

More generally, in a local rest frame of non-null \(A\), its electric and
magnetic vectors share an axis. Choosing that axis as \(z\) gives
\(A=(a+Ib)\sigma_3\). The nonzero scalar–pseudoscalar factor cancels from
\(ABA^{-1}\), leaving the same half-turn in that frame.

This describes the field components at an event. Coordinates and the
spacetime argument of a field have not yet been transformed.

### What survives when the reference is null?

For nonzero null \(A\), there is no inverse and no normalized map \(M_A\).
The unnormalized map instead obeys

$$N_A(B)=ABA=2KA.$$

Every output is a scalar–pseudoscalar multiple of \(A\), so it is null
or zero. These outputs fill a line over the complex scalars.
To check that the map is nonzero, choose
\(\mathbf Z_B=E_*\overline{\mathbf Z_A}\) in the complex-vector
translation, where \(E_*>0\) supplies field units.
Then \(K\) is positive and nonzero. Complex scaling reaches any multiple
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

### Does preserving the field square preserve Maxwell?

Take the constant reference \(A=\sigma_3\) and a vacuum wave moving in
the \(+x\) direction:

$$
B=E_0h(x-ct)(\sigma_2+I\sigma_3),
$$

where \(h\) is any real \(C^1\) dimensionless profile and \(E_0>0\).
Here the plain symbol \(B\) denotes a field bivector; bold
\(\mathbf B\) below denotes the magnetic vector.

Its components are
\(\mathbf E=E_0h\,\hat y,\ c\mathbf B=E_0h\,\hat z\).
They have the correct relation
\(c\mathbf B=\hat x\times\mathbf E\).

The sandwich rotates the components:

$$
B'=M_A(B)=E_0h(x-ct)(-\sigma_2+I\sigma_3).
$$

It preserves \(B'^2=B^2=0\). However, the profile still travels with
\(x-ct\). Wherever \(h\ne0\), the new electric and magnetic components
give flux in the opposite direction.

Write \(h'=dh/d(x-ct)\). Differentiation exposes the problem:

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
transformed pair fails Maxwell wherever \(h'\ne0\), despite having the
same field square and the same pointwise energy density as the input.
A constant profile is the expected exception.

A complete spatial half-turn also rotates where the field is sampled.
It replaces the argument \(x-ct\) by \(-x-ct\):

$$
B_{\rm rot}=E_0h(-x-ct)(-\sigma_2+I\sigma_3).
$$

Now the wave travels in \(-x\), with
\(c\mathbf B_{\rm rot}=(-\hat x)\times\mathbf E_{\rm rot}\).
All four vacuum Maxwell equations hold. The worked solution checks
the spatial and temporal derivatives explicitly.

A transformation of field values and a transformation of a whole field
through spacetime are different operations. Chapter 5 makes that
distinction systematic using rotors, and then asks what changes when
the rotation itself varies from point to point.

## Six core exercises

Use the shared conventions and \(E_0>0\). All overlaps refer to
instantaneous fields in one observer frame. The
[complete worked solutions](solutions/04-superposition-solutions.md)
follow the same order.

1. **Prediction.** Let \(F_1=E_0(\sigma_1+I\sigma_2)\) and
   \(F_2=e^{I\delta}F_1\), with constant \(\delta\). Find
   \(F_1F_2,u,\mathbf S,\chi\) for the sum. Compare \(\delta=0\)
   and \(\delta=\pi\), including the meaning of \(\mathbf S/u\).
   Why does zero bilinear overlap not imply zero energy interference?

2. **Derivation.** For two general fields, derive the scalar and
   pseudoscalar parts of \(K_{12}=(F_1F_2+F_2F_1)/2\), and the
   square of their sum. Translate \(K_{12}\) and the energy cross
   term into their two different complex overlaps. Derive the
   commutator's factor \(2i\) and prove the commuting-multiplier
   criterion where \(F_1\ne0\).

3. **Translation.** Add the real traveling profiles
   \(f_+(z-ct)(\sigma_1+I\sigma_2)\) and
   \(f_-(z+ct)(\sigma_1-I\sigma_2)\). Find
   \(\mathbf E,c\mathbf B,p,q,u,\mathbf S,\chi,\mathbf v_E\), and
   the selected local rest boost wherever it exists.
   At \(f_+=3E_0/2,\ f_-=E_0/2\), recover the chapter-2 values
   \(v_E=4c/5\) and \(v_{\rm rest}=c/2\).
   Distinguish one vanishing profile from two.

4. **Counterexample.** With dimensionless \(A=\sigma_3\), apply
   \(M_A(B)=ABA^{-1}\) to
   \(B=E_0h(x-ct)(\sigma_2+I\sigma_3)\).
   Check its null square and calculate the electric-source sector
   and Faraday residual. Can ordinary electric current make the
   prescribed transformed pair a Maxwell solution where \(h'\ne0\)?
   Check how replacing the argument by \(-x-ct\) repairs it.

5. **Assumption check.** Starting from the crossing formulas for \(u\)
   and \(\chi\), derive the sum-of-squares expression for \(u-\chi\).
   With \(u_i>0\), classify all zero-flux cases for
   \(0<\varphi<\pi,\ \varphi=\pi,\ \varphi=0\).
   Which case has no remaining field? What does this local calculation
   leave undecided about a whole pulse or its total energy?

6. **Transfer.** Derive \(ABA=2KA-A^2B\). Then take the dimensionless
   null \(A=\sigma_1+I\sigma_2\) and
   \(B=E_0(\sigma_1-I\sigma_2)\). Find \(K,N_A(B),N_A^2(B)\).
   Explain the complex-line image and why the map is not a projector.
   Contrast it with the non-null normalized involution.

## Further reading for the core

- Dressel, Bliokh and Nori, [Spacetime algebra as a powerful tool for electromagnetism](https://justindressel.com/papers/PhysRep.589.1.pdf), *Physics Reports* 589, 1–71 (2015), §§3.5.2, 3.6.1 and 3.7: bivector products, cross products and transformations. Their commutator bracket includes a factor \(1/2\); ours is explicitly \(AB-BA\).
- I. Bialynicki-Birula and Z. Bialynicka-Birula, [The role of the Riemann–Silberstein vector in classical and quantum theories of electromagnetism](https://arxiv.org/abs/1211.2655), §2: the distinct complex products giving field invariants, energy and momentum. Their field normalization differs from \(\mathbf Z=\mathbf E+ic\mathbf B\).
- G. Kaiser, [Electromagnetic inertia, reactive energy, and energy flow velocity](https://arxiv.org/abs/1105.4834), §4: local energy flow in a standing plane wave. The flux-to-density ratio is kept distinct here from the boost to a zero-flux observer, as established in chapter 2.

The chapter develops geometric operations within Maxwell theory, with
explicit worked specializations and assumptions. The complete sources
and evidence status of the more demanding results remain in the
[research ledger](../research/ledger.md).

**The core route ends here.** Continue to
[5. Rotating a field](05-rotating-fields.md).
The following material retains the optional angular/Fourier obstruction
and universal classification.

### Optional extension to §4.5: angular residual and finite energy

Consider a constant non-null \(A\) and a vacuum plane wave \(Z_B=\mathbf b h(\mathbf n\cdot\mathbf x-ct)\), with \(\varphi\) the angle of \(\mathbf n\) to the axis of \(A\). The normalized sandwich has exact residual

$$\|\mathcal D(ABA^{-1})\|_{\rm RS}/|\mathbf b|=2|\sin\varphi|\,|h'|.$$

Here the norm denotes the combined Maxwell residual of the complex-vector representation, not a Clifford scalar norm. For a derivation take \(\mathbf n=(\sin\varphi,0,\cos\varphi)\), \(\mathbf b=\cos\varphi\,\hat x-\sin\varphi\,\hat z+i\hat y\) up to complex scaling. The transformed polarization is \(-\mathbf b-2\sin\varphi\,\hat z\); the first term already solves Maxwell's equations and the second has residual magnitude \(2|\sin\varphi|\,|\mathbf b||h'|\). Only the two principal directions survive for a nonconstant wave. Fourier decomposition in that rest frame implies that no nonzero spatially square-integrable vacuum field on all of space can be preserved by this constant sandwich: admissible Fourier support is confined to two lines, a set of measure zero. Assumptions include finite energy in this frame and sufficient regularity for the evolution.

## 4.6 Why nonlinear composition fails universally (advanced)

Let \(\Phi:\mathbb C^3\to\mathbb C^3\) be real \(C^1\), with fixed coordinates, no explicit spacetime dependence, and no field derivatives. Suppose \(\Phi(\mathbf Z(x))\) solves vacuum Maxwell for every smooth vacuum solution \(\mathbf Z(x)\).

Then

$$\boxed{\Phi(\mathbf Z)=\mathbf C+p\mathbf Z,\qquad p\in\mathbb C\text{ constant}.}$$

Proof: at any constant background \(\mathbf Z_0\), consider an exact plane-wave perturbation \(\mathbf Z=\mathbf Z_0+\mathbf b h(\mathbf n\cdot\mathbf x-ct)\), with real \(h\) vanishing at the chosen event and nonzero \(h'\). The chain rule forces \(L=D\Phi_{\mathbf Z_0}\) to preserve every complex polarization line \(L_{\mathbf n}=\{\mathbf b:\mathbf n\cdot\mathbf b=0,\mathbf n\times\mathbf b=-i\mathbf b\}\). Since \(L_{\mathbf n}\oplus L_{-\mathbf n}=\mathbf n^\perp_{\mathbb C}\), it preserves every complexified transverse plane and, by intersection, every complexified real spatial line.

Preserving coordinate lines forces \(L\) to act separately on each complex coordinate. Preserving the line spanned by \(\hat e_j+\hat e_k\) makes these real-linear complex-coordinate actions identical; thus \(L(\mathbf b)=p\mathbf b+q\overline{\mathbf b}\). Conjugation exchanges opposite polarization lines, so preserving each individually forces \(q=0\). This holds at every background. Off-diagonal derivatives vanish, so each output component depends only on its own input component. Their common complex derivative \(p\) must therefore be constant because the input coordinates vary independently. Integration proves the assertion.

For a real \(C^1\) map of \(N\) independent fields the same argument applied to each input gives \(C+\sum_j(a_j+Ib_j)F_j\). In detail, the partial derivative with respect to each complex input field is a scalar times the identity. Across the three spatial output components, dependence is separated into disjoint coordinate groups of all \(N\) inputs, so each common scalar must be constant. This proves the finite-input statement.

Linearity tells us superposition works; this theorem shows that there are no universal nonlinear pointwise substitutes under the stated assumptions. It does not rule out special solution classes, differential symmetries, coordinate transformations or nonlinear physical theories.

### Try it

- Calculate the proper energy density of two oppositely directed null fields of unequal intensity.
- For three equal-intensity fields with mutual angles of 120 degrees, construct duality phases satisfying the triangle criterion.
- Show that the null sandwich map is nilpotent directly from associativity.
- Why does a simultaneous rotation of field and coordinates evade the obstruction in Section 4.5?

The last question leads toward rotors, connections and covariance.

