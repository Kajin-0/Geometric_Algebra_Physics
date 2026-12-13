# Chapter 3: worked solutions

These solutions accompany the [six core exercises](../03-modulation.md#six-core-exercises).
They use the [shared conventions](../conventions.md), a fixed Cartesian
inertial frame, \(E_0\ne0\), and positive scales \(L,\tau\).
The multiplier \(h=a+Ib\) has real scalar coefficients \(a,b\); it is
not a time-harmonic phasor. All source statements refer to ordinary
electric charge and current.

## 1. Prediction — a quarter-turn of duality

Start with the constant pure electric field

$$F=E_0\sigma_1,\qquad\mathbf E=E_0\hat x,\qquad\mathbf B=0.$$

For the constant angle \(\theta=\pi/2\),
\(e^{I\theta}=I\). Multiplication gives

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
More generally, a constant \(I\) anticommutes with each vector basis
factor in the derivative, giving
\(\partial(IF)=-I\partial F=0\) when \(\partial F=0\).

This operation changes the field. It is not merely a change of observer:
a proper Lorentz change preserves \(p\), whereas this duality rotation
reverses its nonzero value. Equal energy and flux in this example do not
make the two bivectors identical.

## 2. Derivation — product rule and non-null rigidity

Let \(a,b\) and the vacuum field \(F\) be \(C^1\). Expand the derivative
one component at a time:

$$
\begin{aligned}
\partial(hF)
&=\gamma^\mu\partial_\mu[(a+Ib)F]\\
&=\gamma^\mu(\partial_\mu a+I\partial_\mu b)F
+\gamma^\mu(a+Ib)\partial_\mu F.
\end{aligned}
$$

In the first term, \(I\) remains to the right of the vector derivative
of \(b\). In the second,
\(\gamma^\mu(a+Ib)=(a-Ib)\gamma^\mu\). Therefore

$$
\boxed{
\partial(hF)
=[\partial a+(\partial b)I]F+(a-Ib)\partial F.
}
$$

The conjugate-looking factor \(a-Ib\) comes from anticommutation with a
spacetime vector. It is not an arbitrary convention in the product rule.

Suppose both \(F\) and \(hF\) satisfy vacuum Maxwell on a connected open
region where \(F\) is non-null. The equation becomes

$$[\partial a+(\partial b)I]F=0.$$

Chapter 2 supplies a two-sided Clifford inverse for \(F\). Multiply on
the right by it:

$$\partial a+(\partial b)I=0.$$

The first term is a spacetime vector and the second a trivector.
Independent grades cannot cancel, so

$$
\partial a=0,\qquad(\partial b)I=0.
$$

Since \(I^{-1}=-I\), also \(\partial b=0\). Every partial derivative of
both real coefficients vanishes. Connectedness then gives

$$\boxed{a=a_0,\qquad b=b_0,\qquad h=a_0+Ib_0.}$$

The multiplier may be zero. The proof never divides by \(h\), only by
the non-null base field \(F\). Thus the zero constant multiplier is
included, and allowing zeros cannot invalidate this rigidity argument.

## 3. Translation — an arbitrary traveling amplitude and polarization

Let

$$
F_0=E_0(\sigma_1+I\sigma_2),\qquad
h=a(\zeta)+Ib(\zeta),\qquad\zeta=z-ct.
$$

Multiply using \(I^2=-1\):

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

A prime below means differentiation with respect to \(\zeta\).
Both divergences vanish because the fields have no longitudinal
components and no \(x,y\) dependence. Faraday's terms are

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

All four vacuum equations therefore hold for arbitrary \(C^1\)
functions \(a,b\).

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

Where \(a^2+b^2>0\), write \(a=r\cos\theta,\ b=r\sin\theta\).
Then

$$
\mathbf E=E_0r(\cos\theta\,\hat x-\sin\theta\,\hat y).
$$

For this particular wave, a duality angle \(+\theta\) rotates its
electric polarization through the spatial angle \(-\theta\) about
\(+\hat z\), using the usual right-handed rotation convention.
The magnetic polarization rotates with it. This special correspondence
does not make general duality an observer change, as exercise 1 shows.
At \(a=b=0\), the field, energy density, and energy flux all vanish.
Its polarization angle and the ratio \(\mathbf S/u\) are then undefined,
although the identity \(\mathbf S=cu\,\hat z\) remains valid.

## 4. Counterexample — switching a null field everywhere at once

Prescribe \(F'=g(t/\tau)F_0\), with the same constant null \(F_0\).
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

It is nonzero wherever \(g'\ne0\), and ordinary electric current does not
enter that equation. Thus the displayed \(\rho,\mathbf j\) satisfy only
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

Although \(F'^2=g^2F_0^2=0\), the differential equation fails where
\(g'\ne0\). Nullity allows particular derivative directions to annihilate
the field; it does not allow an arbitrary multiplier. A gate depending
only on laboratory time differs from a profile traveling with \(z-ct\).

## 5. Assumption check — can a multiplier zero evade rigidity?

Take the non-null base \(F_0=E_0\sigma_1\) and the real multiplier
\(h=x/L\). The candidate field is

$$
F'=\frac{E_0x}{L}\sigma_1,\qquad
\mathbf E'=\frac{E_0x}{L}\hat x,\qquad\mathbf B'=0.
$$

The reciprocal spatial basis gives \(\partial h=-\gamma_1/L\), hence

$$
\boxed{
\partial F'
=-\frac{E_0}{L}\gamma_1\gamma_1\gamma_0
=\frac{E_0}{L}\gamma_0.
}
$$

This is a purely electric source:

$$\boxed{\rho=\frac{\epsilon_0E_0}{L},\qquad\mathbf j=0.}$$

The component calculation agrees: the electric divergence is \(E_0/L\);
all curls, the magnetic divergence and time derivatives vanish.
The configuration satisfies sourced Maxwell, not vacuum Maxwell.

On the plane \(x=0\), both \(h\) and \(F'\) vanish, but the residual does
not. A field value and its derivative contain different information.
The rigidity proof uses the inverse of the base \(F_0\), which is
non-null everywhere, so this zero does not evade it.

The Cartesian parametrization \(h=a+Ib\) includes zeros without difficulty.
The polar form

$$h=e^{\alpha+I\theta}$$

does not: its modulus is \(e^\alpha>0\) for finite real \(\alpha\).
Where \(h\ne0\), one can set
\(\alpha=\log\sqrt{a^2+b^2}\) and choose a phase branch locally.
A single phase branch need not exist globally around a loop.
For \(h=x/L\), the positive and negative half-spaces can be described
separately with phases \(0\) and \(\pi\), but no finite logarithmic
amplitude extends across the zero plane.

The regularity and domain hypotheses also matter. Vanishing gradients
give constants on each connected component. If the base is non-null
only on a dense subset of a connected open region, the same conclusion
still follows for \(C^1\) multipliers: both gradients vanish on that
dense subset and extend as zero by continuity. This argument does not
assume density in an open null region, where additional modulation
freedom may exist.

## 6. Transfer — coupled transverse amplitude and duality

Now use the null base \(F_0=E_0(\sigma_1+I\sigma_2)\), with

$$h=\frac{x+Iy}{L}.$$

The product gives

$$
\boxed{
\mathbf E=\frac{E_0}{L}(x\hat x-y\hat y),\qquad
c\mathbf B=\frac{E_0}{L}(y\hat x+x\hat y).
}
$$

These fields are independent of \(z,t\). Their divergences are

$$
\nabla\cdot\mathbf E=\frac{E_0}{L}(1-1)=0,\qquad
\nabla\cdot\mathbf B=0.
$$

Only the \(z\) components of the curls could be nonzero. But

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
With \(a=x/L\) and \(b=y/L\), direct multiplication gives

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

The field is nonzero and null away from \(x=y=0\); on that axis it
vanishes. Away from the axis, the multiplier has modulus
\(\sqrt{x^2+y^2}/L\) and a local polar angle. Both its amplitude and
duality angle vary across the transverse plane.

For comparison, a real multiplier \(r(t,x,y,z)\) of this same null base
would have to satisfy

$$
\partial_xr=\partial_yr=0,\qquad
\partial_tr+c\,\partial_zr=0,
$$

by Gauss's laws and the curl equations. Locally it is a function of
\(z-ct\) alone. The coupled multiplier escapes that real restriction
through the cancellation just calculated. It does not contradict the
non-null rigidity theorem, because \(F_0\) has no inverse.

The transverse profile grows without bound, and its energy density grows
quadratically with distance from the axis. Extended over all space it
has infinite total energy. It is an exact local vacuum example, not a
finite-energy beam construction.

Return to [chapter 3](../03-modulation.md), or continue to
[Combining fields](../04-superposition.md).
