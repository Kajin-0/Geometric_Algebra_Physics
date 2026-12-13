# Field laboratory: two waves, one field, five operations

Can the operations in the five core chapters explain one familiar field
from beginning to end?

We will combine two oppositely traveling waves, inspect their square and
energy flow, test a proposed modulation, and express the result in a
changing frame. No further reconstruction theory is needed.

The model is an ideal plane field in vacuum, or a local/periodic model.
It does not have finite total energy on all of three-dimensional space.
Our conclusions about invariants and flux are local unless stated otherwise.

## 1. Before calculating, what do you expect?

Let \(A_+(z,t)\) and \(A_-(z,t)\) be real electric-field amplitudes satisfying

$$
\partial_tA_+=-c\,\partial_zA_+,\qquad
\partial_tA_-=c\,\partial_zA_-.
\tag{1}
$$

They can be arbitrary smooth functions of \(z-ct\) and \(z+ct\),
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

## 2. Does the proposed field satisfy Maxwell?

Both divergences vanish: the fields depend on \(z,t\), while their vectors
point along \(x,y\). The curl equations reduce to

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
\(\partial F=0\), and differentiating again also gives \(\Box F=0\).

Checking only the latter would not have been enough. For example,
\(\mathbf E=h(z-ct)\hat z,\mathbf B=0\) obeys the component wave equation
but generally violates source-free Gauss's law.

## 3. What does squaring the total field reveal?

Use \(F=\mathbf E+Ic\mathbf B\) and \(F^2=p+Iq\). Since the total electric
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

The sum is simple wherever nonzero because \(F\wedge F=Iq=0\).
It is nevertheless usually non-null. Simplicity and nullity are different
properties.

## 4. How can two light fields have a local rest frame?

The quadratic energy quantities simplify:

$$
\boxed{
u=\epsilon_0(A_+^2+A_-^2),\qquad
S_z=\epsilon_0c(A_+^2-A_-^2),\qquad
\chi=2\epsilon_0|A_+A_-|.
}
\tag{6}
$$

The cross terms in electric and magnetic energy cancel in \(u\). The net
flux is the difference of the two traveling energy fluxes. The invariant
proper energy depends on their product.

They obey

$$u^2-\frac{S_z^2}{c^2}=\chi^2.$$

Where \(u>0\), the energy-flow speed is

$$
v_E=c\frac{|A_+^2-A_-^2|}{A_+^2+A_-^2}.
\tag{7}
$$

Where both amplitudes are nonzero, the signed boost along \(z\) that removes
the local flux is

$$
\boxed{
v_{\rm rest}=\frac{S_z}{u+\chi}
=c\frac{|A_+|-|A_-|}{|A_+|+|A_-|}.
}
\tag{8}
$$

If the magnitudes are equal, \(S_z=0\) in the original frame. If only one
wave remains, \(v_E=c\), while the putative rest speed reaches \(c\),
which a timelike observer cannot attain. At the zero field the ratios are
undefined.

This local rest frame does not stop an individual light ray. It describes
the energy and stress of the combined field.

## 5. What changes in a familiar standing wave?

Choose

$$
A_+=E_0\cos(kz-\omega t),\qquad
A_-=E_0\cos(kz+\omega t),\qquad
\omega=ck,\quad E_0,k>0.
$$

Write \(a=kz,\ b=\omega t\). Addition gives

$$
\mathbf E=2E_0\cos a\cos b\,\hat x,\qquad
c\mathbf B=2E_0\sin a\sin b\,\hat y.
\tag{9}
$$

Equation (5) becomes

$$p=2E_0^2[\cos(2a)+\cos(2b)],\qquad q=0.$$

The field moves through different local geometric types:

| Event \((a,b)\) | \(E_x\) | \(cB_y\) | Classification |
|---|---:|---:|---|
| \((0,0)\) | \(2E_0\) | 0 | Pure electric, non-null |
| \((\pi/2,\pi/2)\) | 0 | \(2E_0\) | Pure magnetic, non-null |
| \((\pi/4,\pi/4)\) | \(E_0\) | \(E_0\) | Nonzero null |
| \((\pi/2,0)\) | 0 | 0 | Zero field |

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

Since \(\omega=kc\),

$$\boxed{\partial_tu+\partial_zS_z=0.}$$

The local energy changes through the spatial variation of its flux.
The time-averaged Poynting vector is zero over a period, but the
instantaneous Poynting vector need not vanish.

For a concrete velocity comparison, at \(a=b=\pi/8\),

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

## 6. Why can we reshape each wave but not freely rescale their sum?

Suppose a real \(C^1\) multiplier \(h(x)\) makes \(hF\) another vacuum
solution. The product rule gives

$$0=\partial(hF)=(\partial h)F.$$

At a non-null event \(F\) has an inverse, so \(\partial h=0\).
For the standing wave, the non-null events are dense in every open
spacetime region: the exceptional sets lie on the sheets
\(\cos(a-b)=0\) or \(\cos(a+b)=0\). Continuity of \(\partial h\) extends
its vanishing to those sheets. On a connected open domain,

$$\boxed{h\text{ must be constant}.}$$

Being null on some sheets does not give the full field the freedom of a
field that is null throughout an open region.

Yet (1) permits arbitrary separate traveling profiles for \(A_+\) and
\(A_-\). There is no contradiction. Changing the two profiles separately
usually changes the electric and magnetic components in different
proportions. It is not multiplication of the original total field by one
common function.

For a single traveling constituent the relevant operator has a null
annihilating direction. For the generic overlap it is invertible. The
kernel/inverse distinction explains the different freedoms.

## 7. Does rotating the field preserve its physics?

A rotor preserves the algebraic invariants under

$$F'=RF\widetilde R.$$

If \(R\) varies, the derivative introduces another term:

$$
\partial_\mu F'
=R(\partial_\mu F)\widetilde R
+\frac12[\Omega_\mu,F'],\qquad
\Omega_\mu=2(\partial_\mu R)\widetilde R.
\tag{12}
$$

An actively rotated field at fixed laboratory coordinates therefore needs
a fresh Maxwell check.

For example, physically rotate both fields of (9) about \(z\) through
\(\theta(t)\). Their Faraday residual is

$$
\partial_t\mathbf B'+\nabla\times\mathbf E'
=\dot\theta\,\hat z\times\mathbf B'.
\tag{13}
$$

It is generally nonzero. Ampère's equation would also require
\(\mathbf j=-\epsilon_0\dot\theta\,\hat z\times\mathbf E'\), but that
electric current cannot repair the Faraday residual. Preserving \(F^2\)
did not preserve a physically admissible Maxwell solution with ordinary
electric sources alone.

For a current-only example, use a spatially uniform pure electric field
rotating in time with \(\mathbf B=0\). Its required current is
\(-\epsilon_0\partial_t\mathbf E\), as in chapter 5.

If instead \(R(x)\) changes the description of the same physical field,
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

## 8. A short coda: what changes when matter has memory?

The vacuum example uses the electromagnetic field as its dynamical field
variable. A material can require an additional state.

Consider one scalar relaxing polarization,

$$\tau\dot P+P=\alpha E,\qquad \tau,\alpha>0.$$

Clamp \(E=0\) after some instant. The polarization need not vanish:

$$P(t)=P(0)e^{-t/\tau}.$$

It produces polarization current \(\dot P\) while the electric field and
all its time derivatives remain zero. In the uniform Maxwell realization
with \(D=\varepsilon E+P\), the clamp requires the compensating free current
\(J_{\rm free}=-\dot P\).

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

## Six closing questions

1. Verify the two divergences and two curl equations for (3). Give a field
   that satisfies a component wave equation but fails a vacuum Maxwell
   constraint.
2. Classify the four events in the standing-wave table. Explain why
   \(F^2=0\) alone does not license dividing by \(u\).
3. Derive local energy conservation from (10). Explain the physical
   difference between zero time-averaged flux and zero instantaneous flux.
4. Derive (8) and evaluate both velocities at \(a=b=\pi/8\).
5. Can a smooth nonconstant common multiplier switch the standing field
   on and off while keeping it source-free? Explain why changing the two
   constituent profiles separately is a different operation.
6. Does preserving the field invariants suffice to preserve a Maxwell
   solution? Compare active rotation with a change of local representation,
   and explain whether either operation introduces spacetime curvature.

## Answer checks

1. The divergences vanish by transversality. Equations (1) give both curls
   as in (4). A longitudinal \(h(z-ct)\hat z\) electric field generally has
   nonzero divergence despite satisfying its component wave equation.
2. The four types are non-null electric, non-null magnetic, nonzero null,
   and zero. At the last event \(u=0\), so energy-speed ratios are undefined.
3. The two derivatives cancel because \(\omega=ck\). A periodic flux can
   alternate in sign and average to zero while transporting energy locally
   during each part of the cycle.
4. Factor \(u+\chi=\epsilon_0(|A_+|+|A_-|)^2\). The velocities are
   \(c/3\) and \((3-2\sqrt2)c\).
5. No, on a connected open domain under the stated smoothness assumption.
   Invertibility on the dense non-null set forces a constant multiplier.
   Independent profile changes are not generally a common multiplication.
6. No. Equation (13) gives an explicit failure. A change of local representation
   transforms the derivative and preserves the physical solution; its
   constructed connection has zero curvature. An active rotation changes
   the field, not the spacetime geometry.

Return to the [reading map](00-reading-map.md), or choose an optional
application from the [concept map](../CONCEPT_MAP.md). The derivations above
use the results of core chapters 1–5; the material coda specializes the
passive memory example in [chapter 9](09-time-energy-and-memory.md).
