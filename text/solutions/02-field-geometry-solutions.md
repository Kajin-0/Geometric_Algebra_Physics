# Chapter 2: worked solutions

These solutions accompany the [six exercises in chapter 2](../02-field-geometry.md#25-six-exercises).
The [convention sheet](../conventions.md) fixes the signs, SI factors and
observer notation. All field classifications below are pointwise.
The amplitude \(A\) is real and nonzero unless a zero field is explicitly
being considered.

## 1. Prediction — equal parallel fields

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
\(F\wedge F=2IA^2\ne0\). A single plane element would have zero wedge
with itself.

The inverse formula gives

$$
F^{-1}=F\frac{-2IA^2}{4A^4}
=-\frac{IF}{2A^2}
=\boxed{\frac{(1-I)\sigma_1}{2A}}.
$$

Check it directly: \(I\) commutes with \(\sigma_1\), so
\((1+I)(1-I)\sigma_1^2=2\). Multiplication in either order with the
displayed inverse gives 1.

For energy and flux,

$$
u=\epsilon_0A^2,\qquad
\mathbf S=0,\qquad
\chi=\epsilon_0A^2.
$$

Thus \(v_E=0\), and the laboratory is already a rest observer.
Zero Poynting flux does not require a simple field: parallel electric
and magnetic parts have no cross product but can have a nonzero dot
product. Likewise, \(p=0\) does not imply nullity; both invariants must
vanish.

## 2. Derivation — field square and energy bound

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
\(\mathbf E\mathbf B+\mathbf B\mathbf E\) cancel. The two surviving
spacetime grades are scalar and pseudoscalar.

Now use the ordinary spatial identity

$$
|\mathbf E\times\mathbf B|^2
=E^2B^2-(\mathbf E\cdot\mathbf B)^2.
$$

The definitions of \(u\) and \(\mathbf S\) then give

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

The right side is a sum of squares. At a nonzero field, \(u>0\), so
division by \(u^2\) is legitimate:

$$
\boxed{
\frac{v_E}{c}
=\sqrt{1-\frac{\chi^2}{u^2}}\le1.
}
$$

Equality holds precisely when \(\chi=0\), equivalently \(p=q=0\).
For a nonzero field this is the null condition \(F^2=0\).
The zero field must be treated separately because its ratio
\(|\mathbf S|/u\) is undefined.

The result concerns the local electromagnetic energy-flux ratio in the
chosen observer frame. It does not identify a global pulse velocity or
the signal speed of a material system.

## 3. Translation — two complex products with different meanings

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

we have \(\mathbf Z=A(\hat x+i\hat y)\), so

$$
\mathbf Z\cdot\mathbf Z=A^2(1+i^2)=0,
\qquad
\mathbf Z^\dagger\mathbf Z=2A^2.
$$

Consequently,

$$u=\epsilon_0A^2>0,\qquad
\mathbf S=\epsilon_0cA^2\hat z,\qquad\chi=0.$$

A vanishing bilinear square does not imply a zero vector or zero energy.
There is no time average hidden here: \(\mathbf E\) and \(\mathbf B\)
are instantaneous real fields. The imaginary unit packages two field
parts, not a sinusoidal-time assumption.

## 4. Counterexample — constant crossed fields

Take constant fields

$$\mathbf E=2A\hat x,\qquad c\mathbf B=A\hat y.$$

Every spacetime derivative vanishes. Thus \(\partial F=0\) locally, and
all four Maxwell equations hold with \(\rho=\mathbf j=0\).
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

In that rest frame \(q=0\) still holds and the electric and magnetic
fields have zero cross product. They must therefore have at least one
zero member. Since \(p=3A^2>0\), the magnetic field is zero and the electric
field has magnitude \(\sqrt3\,|A|\). Its energy density is
\(\epsilon_0(3A^2)/2=\chi\), as required.

The laboratory has nonzero \(\mathbf S\) even though these fields are
stationary. For any bounded region contained in this constant-field
domain,

$$
\oint_{\partial V}\mathbf S\cdot\hat n\,dA
=\int_V\nabla\cdot\mathbf S\,dV=0.
$$

A steady flux can enter one part of the boundary and leave another.
The value of \(\mathbf S\) at an event alone does not establish an outgoing
radiation field from a localized source. That interpretation requires
spatial, temporal and boundary information.

## 5. Assumption check — zero field, null field, and a regional rest frame

Use the chapter 1 traveling wave

$$
F=F_0h(z-ct),\qquad
F_0=A(\sigma_1+I\sigma_2),\qquad F_0^2=0.
$$

Suppose the smooth profile has both a zero and a nonzero value.

At an event where \(h=0\), the field itself vanishes:

$$F=0,\qquad F^2=0,\qquad
u=0,\qquad\mathbf S=0,\qquad\chi=0.$$

Every observer measures zero field and zero flux at that event.
Nevertheless, neither \(|\mathbf S|/u\) nor
\(\mathbf S/(u+\chi)\) is defined there: both are \(0/0\).
A formula that divides by field energy cannot select a distinguished
observer at a field zero.

At an event where \(h\ne0\), the field is nonzero and null:

$$
F\ne0,\qquad F^2=0,\qquad
u=\epsilon_0A^2h^2>0,\qquad
\mathbf S=cu\,\hat z,\qquad
\chi=0,\qquad v_E=c.
$$

Here the formal expression \(\mathbf S/(u+\chi)=c\hat z\) is algebraically
defined. It does not give an admissible timelike rest velocity.
The normalized rest-observer construction, derived for \(\chi>0\),
is singular.

No timelike observer can have zero flux there. If such an observer
existed, its energy identity would read
\(u_w^2=0\), because \(\chi=0\) and \(\mathbf S_w=0\).
Positive electromagnetic energy would then require both its electric
and magnetic fields to vanish. An invertible Lorentz change of observer
cannot turn a nonzero \(F\) into zero, giving a contradiction.

Thus \(\chi=0\) alone does not distinguish a field zero from a nonzero
null field, and does not imply zero laboratory energy.
The word *null* in this text excludes the zero field.

The rest-observer theorem for \(\chi>0\) is also pointwise.
At each event it constructs a suitable observer. A single inertial
observer over a region would require one constant future unit vector
\(w\) satisfying

$$T_x(w)=\chi(x)w$$

at every event \(x\) in that region. Pointwise existence does not establish
this common-vector condition. Even variation of the particular velocity
\(\mathbf S/(u+\chi)\) is not by itself a proof of global impossibility:
the local rest observer is not unique. One must test the regional
condition.

## 6. Transfer — the family of pure-electric rest observers

Let

$$
F=A\sigma_1=A\gamma_1\gamma_0,\qquad
u=\chi=\frac{\epsilon_0A^2}{2}.
$$

Spacetime reversion gives \(\widetilde F=-F\). Hence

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

For example, \(\sigma_1\gamma_0\sigma_1=-\gamma_0\).
The bivector \(\sigma_1\) commutes with \(\gamma_2,\gamma_3\), so
its square \(+1\) produces the last two signs.

For any real rapidity parameter \(\eta\), set

$$w=\cosh\eta\,\gamma_0+\sinh\eta\,\gamma_1.$$

It is a future unit timelike observer because

$$w^2=\cosh^2\eta-\sinh^2\eta=1,\qquad w^0=\cosh\eta>0.$$

Its velocity is \(c\tanh\eta\,\hat x\), along the electric field.
Linearity gives \(T(w)=uw\). Therefore its measured energy is
\(u_w=w\cdot T(w)=u\). The part of \(T(w)\) orthogonal to \(w\),
which represents energy flux divided by \(c\), is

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
\(w=\alpha_0\gamma_0+\alpha_1\gamma_1+
\alpha_2\gamma_2+\alpha_3\gamma_3\). Its unit condition is
\(\alpha_0^2-\alpha_1^2-\alpha_2^2-\alpha_3^2=1\).
The basis action gives

$$
u_w
=u(\alpha_0^2-\alpha_1^2+\alpha_2^2+\alpha_3^2)
=u\left[1+2(\alpha_2^2+\alpha_3^2)\right].
$$

Thus the minimum energy is \(\chi=u\), attained by exactly the observers
with no velocity component perpendicular to the electric axis.
The minimum energy is unique as a value, while the observers attaining
it form a family.

Return to [chapter 2](../02-field-geometry.md), or continue to
[Changing a field](../03-modulation.md).
