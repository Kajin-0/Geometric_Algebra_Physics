# 3. Changing a field

**Which changes of amplitude or electric–magnetic mixture preserve a
vacuum field?**

A plane wave can carry an arbitrary smooth pulse profile. Yet multiplying
a known field by an arbitrary function usually spoils Maxwell's equations.
The useful question is not just whether the field is null, but **which
derivatives of the multiplier the field can annihilate**.

**Core route.** Read §3.1 and the six core exercises, then continue to
[Combining fields](04-superposition.md). Candidate-field compatibility and
§§3.2–3.4 are optional extensions. This chapter uses the inverse and
stress-energy map from [chapter 2](02-field-geometry.md), with the
[shared conventions](conventions.md).

We work in a fixed Cartesian inertial frame. Fields and multipliers are
\(C^1\) on the open region being discussed; that is enough for the
first-order calculations below. The multipliers are dimensionless.
“Vacuum” means all four source-free Maxwell equations, not merely a
homogeneous wave equation.

**Make a prediction.** Start with constant perpendicular fields
\(\mathbf E=E_0\hat x,\ c\mathbf B=E_0\hat y\). Which change is admissible:
a common factor \(g((z-ct)/L)\), or a common factor \(g(t/\tau)\)?
Both preserve the field's null square at each event. Does that settle
whether they satisfy Maxwell?

## 3.1 Duality and local modulation

### What does a real amplitude change cost?

Begin with a real scalar \(f\). The ordinary product rule survives, with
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

If the base field satisfies \(\partial F=0\), the entire Maxwell
residual of the changed field is therefore

$$\boxed{\partial(fF)=(\partial f)F.}$$

The residual tests how the proposed amplitude varies through spacetime.
A nonzero residual need not be an ordinary electric source: its vector
part supplies the electric-source sector, while its trivector part
measures failure of the magnetic equations.

For a non-null field, right multiplication by \(F^{-1}\) immediately
forces \(\partial f=0\) if the changed field is also vacuum. For a null
field, the inverse is unavailable. A nonzero gradient may instead lie in
the kernel of multiplication by \(F\). We will turn that algebraic
possibility into a traveling pulse.

### What does a constant duality rotation change?

Because \(I^2=-1\),

$$e^{I\theta}=\cos\theta+I\sin\theta.$$

The pseudoscalar commutes with the bivector \(F\), so multiplication by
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

If \(\theta\) is constant, keeping the multiplier on the right makes the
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

A proper Lorentz change preserves \(p\) and \(q\), whereas duality
generally rotates their pair. For example, \(\theta=\pi/2\) turns a pure
electric field into a pure magnetic field and reverses its nonzero \(p\).

There is also a source restriction. For a field with ordinary electric
source \(J\), the same constant change gives

$$
\partial F'=Je^{I\theta}=J\cos\theta+JI\sin\theta.
$$

The second term is a trivector. Consequently, vacuum duality is not
generally a symmetry of a prescribed ordinary-electric-source problem.
Calling every transformed residual an electric current would conceal
this distinction.

### Can energy reveal a local duality change?

Introduce the more general multiplier

$$h=a+Ib,\qquad a,b\ \text{real}.$$

Its two coefficients describe a scale and an electric–magnetic mixing.
The bivector \(hF\) has real electric and magnetic components; no
time-harmonic or phasor assumption is involved.

For a spacetime vector \(v\), anticommutation with \(I\) gives

$$hvh=(a^2+b^2)v.$$

Also \(\widetilde h=h\), because spacetime reversion leaves the
pseudoscalar unchanged. Using chapter 2's stress-energy map,

$$
\begin{aligned}
T_{hF}(v)
&=\frac{\epsilon_0}{2}(hF)v\,\widetilde{hF}\\
&=\frac{\epsilon_0}{2}F(hvh)\widetilde F\\
&=(a^2+b^2)T_F(v).
\end{aligned}
$$

Hence \(u,\mathbf S,\chi\) all acquire the factor \(a^2+b^2\).
A unit duality multiplier leaves the whole stress-energy map unchanged,
even if its angle varies from event to event.

That is a pointwise algebraic statement. It does **not** say that a
varying duality angle preserves Maxwell. Energy and flux do not retain
all the field information that a derivative can test.

### How does the full product rule work?

Define \(\bar h=a-Ib\), the conjugate in the scalar–pseudoscalar plane.
This is not spacetime reversion: \(\widetilde h=h\).

Although \(h\) commutes with \(F\), it does not generally commute with a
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

In particular, differentiating \(Ib\) puts \(I\) to the **right** of the
vector \(\partial b\). Replacing this with \(I\partial b\) reverses a
sign. Nor may we replace \(\bar h\,\partial F\) by \(h\,\partial F\)
for a sourced base field.

When the base is vacuum, a proposed change remains vacuum precisely when

$$\boxed{\big[\partial a+(\partial b)I\big]F=0.}$$

This is the chapter's main test.

### Why does a non-null field forbid a varying common multiplier?

Suppose both \(F\) and \(hF\) are vacuum on a connected open region, and
\(F\) is non-null everywhere there. Chapter 2 gives the two-sided inverse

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

The proof divides by \(F\), never by \(h\). It therefore includes
multipliers with zeros; the zero constant is allowed.

Where \(h\ne0\), it is sometimes more intuitive to write locally

$$
h=e^{\alpha+I\theta},\qquad
\alpha=\log\sqrt{a^2+b^2}.
$$

A local phase branch supplies \(\theta\). For a vacuum base, the same
product rule becomes

$$
\boxed{
\partial F'=
\big[\partial\alpha+(\partial\theta)I\big]F',
\qquad F'=hF.
}
$$

The Cartesian form \(a+Ib\) remains valid at zeros. The exponential
form cannot represent a zero with finite real \(\alpha\), and a single
phase branch need not exist around a whole loop.

If the base field is non-null only on a dense subset of a connected
region, the rigidity conclusion still holds for \(C^1\) multipliers:
their gradients vanish on that dense set and hence everywhere by
continuity. An isolated null or zero sheet does not automatically give
independent freedom. In an open region where \(F=0\), changing a
multiplier with support inside that region does not change the field.
Open regions of nonzero null field require the kernel analysis next.

These are smooth-field statements. Discontinuous masks must be tested
with their distributional derivatives; the smooth proof cannot simply
be applied across a jump.

### Worked anchor: why can a null wave carry any traveling profile?

Use the constant field already encountered in chapter 1:

$$
F_0=E_0(\sigma_1+I\sigma_2)
   =E_0\gamma_1\ell,\qquad
\ell=\gamma_0+\gamma_3,\qquad E_0\ne0.
$$

Here \(\ell^2=0\), and \(\ell\) anticommutes with \(\gamma_1\). Therefore

$$\ell F_0=-E_0\gamma_1\ell^2=0.$$

This is a nonzero vector annihilating a nonzero field. It is possible
because the field is null and has no Clifford inverse.

Now let

$$
\zeta=z-ct,\qquad
h=a(\zeta)+Ib(\zeta),\qquad
F'=hF_0,
$$

with any real \(C^1\) profiles \(a,b\). The spacetime gradient of
\(\zeta\) has just the required direction:

$$\partial\zeta=-\gamma_0-\gamma_3=-\ell.$$

A prime below denotes a derivative with respect to \(\zeta\). Since
\(\ell IF_0=-I\ell F_0=0\),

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
\(c\mathbf B=\hat z\times\mathbf E\). The two real profiles independently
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

The energy profile moves in the \(+\hat z\) direction with \(\zeta\)
fixed. Where \(a=b=0\), the field and its energy vanish; the ratio
\(\mathbf S/u\) and the polarization angle are then undefined.

Where the multiplier is nonzero, put \(a=r\cos\theta,\ b=r\sin\theta\).
Then

$$
\mathbf E=E_0r(\cos\theta\,\hat x-\sin\theta\,\hat y).
$$

For this particular wave family, increasing the duality angle by
\(\theta\) rotates the electric polarization by the spatial angle
\(-\theta\) about \(+\hat z\). This special correspondence does not make
a general duality operation an observer change. The pure-electric
example already disproves that identification.

The family includes arbitrary amplitude and polarization profiles along
the propagation coordinate. It is uniform across each transverse plane,
so it is an ideal plane-wave model rather than a localized finite-energy
beam.

### Contrast 1: can a pure electric field acquire an arbitrary profile?

Take the non-null base \(F_E=E_0\sigma_1\) and a real multiplier
\(f(t,x,y,z)\). The prescribed observer fields are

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
\(\partial_y f=\partial_z f=0\). Requiring vacuum also forces
\(\partial_x f=\partial_t f=0\), recovering the inverse argument.

For example, \(f=x/L\) gives a uniform charge density
\(\rho=\epsilon_0E_0/L\). The changed field vanishes on \(x=0\), but its
Maxwell residual remains nonzero there. A zero field value does not
erase its derivative. A purely temporal \(f(t)\) instead requires an
electric current even though the charge density is zero.

### Contrast 2: can a null field be switched by a laboratory clock?

Return to the constant null \(F_0\), but use
\(F'=g(t/\tau)F_0\), with \(\tau>0\). This changes both fields everywhere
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

Wherever \(g\ne0\), the field remains null; its square also vanishes
at gate zeros. Nevertheless, Maxwell fails wherever \(g'\ne0\).
The traveling factor \(g((z-ct)/L)\) succeeds because
its spatial and temporal derivatives cancel. **Nullity supplies a
kernel; the multiplier still has to use it.**

### Can amplitude and duality changes cancel each other's residuals?

The traveling construction does not classify every possible multiplier
of a null field. In particular, allowing both \(a\) and \(b\) can permit
transverse changes that a real multiplier cannot.

For the same constant \(F_0\), translate to
\(\mathbf Z_0=E_0(\hat x+i\hat y)\). The ordinary complex number \(i\)
represents \(I\) in the observer's component equations. Write the
multiplier as \(h=a+ib\) in this translation, and define

$$
C=\partial_xh+i\partial_yh,\qquad
D=\frac1c\partial_th+\partial_zh.
$$

Taking the divergence and curl of \(h\mathbf Z_0\) gives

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

For real \(h\), the real and imaginary parts force
\(\partial_xh=\partial_yh=0\), together with
\(\partial_th+c\partial_zh=0\). Locally, \(h\) is a function of \(z-ct\)
alone.

For complex \(h\), the transverse condition instead says

$$
\partial_xa=\partial_yb,\qquad
\partial_ya=-\partial_xb.
$$

These are the Cauchy–Riemann equations: at fixed propagation coordinate,
the transverse dependence must be complex-analytic in \(x+iy\).
It is not an arbitrary smooth function of two transverse coordinates.
No complex-analysis theorem is needed to verify the following example.

Choose \(L>0\) and, back in geometric algebra, let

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
by \(F\), \(\partial a\) and \((\partial b)I\) have different grades.
After multiplication by a null \(F\), their resulting residuals can
occupy the same grades and cancel. Only an inverse would allow us to
remove \(F\) and separate the original gradients.

The example is null off the axis \(x=y=0\), and zero on that axis. Its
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

### Does rigidity forbid reshaping two waves independently?

Consider two oppositely traveling profiles:

$$
F=
A_+(z-ct)(\sigma_1+I\sigma_2)
+
A_-(z+ct)(\sigma_1-I\sigma_2).
$$

Here \(A_+\) and \(A_-\) are real electric-field amplitudes. Each term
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
are generally not expressible as one common multiplier \(hF\) of a
specified original sum.

For a concrete check, equal constant constituents give
\(F_{\rm base}=2E_0\sigma_1\). Multiplying this base by \(a+Ib\) can
produce only an electric field along \(x\) and a magnetic field along
\(x\). Independently reshaping the constituents generally produces the
magnetic field along \(y\) displayed above. It is a different operation.

The lesson is to specify the proposed change before asking what Maxwell
permits. Inversion constrains common multiplication; superposition
permits independent solutions to be added. Chapter 4 follows the energy
and invariant geometry of that addition.

## Six core exercises

Use the shared conventions, \(E_0\ne0\), and \(L,\tau>0\).
[Complete worked solutions](solutions/03-modulation-solutions.md) follow
the same order. A nonzero Maxwell residual must be separated into its
electric-source and magnetic-equation sectors.

1. **Prediction.** Apply the constant duality angle \(\theta=\pi/2\)
   to \(F=E_0\sigma_1\). Find \(\mathbf E',c\mathbf B',p',q',u',
   \mathbf S',\chi'\). Is the result vacuum? Explain why this is a
   change of field rather than merely a change of observer.

2. **Derivation.** Starting from \(\gamma^\mu\partial_\mu(hF)\), derive
   the full product rule for \(h=a+Ib\). Use it to prove common-multiplier
   rigidity on a connected non-null vacuum region. Does the argument
   require \(h\ne0\)?

3. **Translation.** For \(F_0=E_0(\sigma_1+I\sigma_2)\) and
   \(h=a(z-ct)+Ib(z-ct)\), derive both observer fields and check all four
   Maxwell equations. Find \(u,\mathbf S\), and the relation between
   duality angle and spatial polarization angle. State what fails to be
   defined at a profile zero.

4. **Counterexample.** Multiply the same constant null field by
   \(g(t/\tau)\). Calculate the charge and current required by the
   electric-source equations, and the residual in Faraday's law.
   Can ordinary electric sources realize this prescribed field pair
   where \(g'\ne0\)? Why does nullity not settle the question?

5. **Assumption check.** Let \(F_0=E_0\sigma_1\) and \(h=x/L\).
   Compute the full Maxwell residual, including on the zero plane.
   Does a zero of the multiplier evade rigidity? Explain the limitations
   of \(h=e^{\alpha+I\theta}\), the role of connectedness and \(C^1\)
   regularity, and the extension to a dense non-null subset.

6. **Transfer.** Use \(h=(x+Iy)/L\) with the constant null \(F_0\).
   Verify all four vacuum equations and find \(p,q,u,\mathbf S,\chi\).
   Show explicitly how the two multiplier pieces cancel their residuals.
   Contrast this with a real multiplier and explain why the example
   does not establish a finite-energy beam.

## Further reading for the core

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
[4. Combining fields](04-superposition.md). The material below preserves
the more demanding compatibility and quantitative extensions.

## Optional: can a multiplier repair a candidate field?

A related compatibility test starts with a smooth invertible candidate
bivector \(G\), not necessarily a Maxwell solution. Write

$$
(\partial G)G^{-1}=V+WI,
$$

where \(V,W\) are vectors. For \(h=e^{\alpha+I\theta}\), the product rule
and the commutation of \(G\) with \(h\) give

$$
\partial(Gh)=
\left[(\partial G)G^{-1}
+\partial\alpha+(\partial\theta)I\right]Gh.
$$

Both \(G\) and \(h\) are invertible. Separating vector and trivector
grades after right cancellation shows that \(Gh\) is source-free
precisely when

$$V=-\partial\alpha,\qquad W=-\partial\theta.$$

On a simply connected open region, for smooth \(V,W\), these potentials
exist precisely when

$$\partial\wedge V=0,\qquad\partial\wedge W=0.$$

Here the final step is the closed-one-form criterion for a potential,
applied separately to the two vector fields. Without the regional
hypothesis, local potentials need not give a single global choice.
This is a differential compatibility criterion, with connections to
Rainich reconstruction; it is not required for the next core chapter.

## 3.2 How rigid is a nearly null field?

**Optional extension.** This quantifies the preceding core distinction.

The binary distinction above suggests a quantitative question. Write \(\mathbf Z=\mathbf E+ic\mathbf B\) and let \(h\) be a smooth complex multiplier. For a source-free base field,

$$\mathcal D(h\mathbf Z)=M_{\mathbf Z}(s,\mathbf q)
=\begin{pmatrix}\mathbf q\cdot\mathbf Z\\s\mathbf Z+i\mathbf q\times\mathbf Z\end{pmatrix},\quad
s=c^{-1}\partial_t h,\quad\mathbf q=\nabla h.$$

Use positive Euclidean/Hermitian norms in the chosen inertial frame. The four complex singular values squared are

$$\lambda_\pm=E^2+c^2B^2\pm2c|\mathbf E\times\mathbf B|
=\frac{2}{\epsilon_0}(u\pm|\mathbf S|/c),$$

each with complex multiplicity two. To prove this, choose a constant duality rotation making the real and imaginary vectors orthogonal, then choose spatial axes so \(\mathbf Z=a\hat x+ib\hat y\), \(a,b\ge0\). The map splits, in input order \((s,q_z)\) and \((q_x,q_y)\), into two blocks

$$\begin{pmatrix}a&b\\ib&ia\end{pmatrix},\qquad
\begin{pmatrix}a&ib\\-b&-ia\end{pmatrix}.$$

Both have squared singular values \(a^2+b^2\pm2ab\). This proves the formula, including degenerate cases by continuity.

In normalized units the singular values are \(\sqrt{1\pm v_E/c}\). The condition number is \(\sqrt{(1+v_E/c)/(1-v_E/c)}\), infinite for nonzero null fields. For example, it is 1 at zero flux, 4.36 at \(0.9c\), and 14.11 at \(0.99c\).

The sharp pointwise lower bound is

$$\boxed{\|\mathcal D(h\mathbf Z)\|^2\ge\frac{2}{\epsilon_0}(u-|\mathbf S|/c)(|\nabla h|^2+c^{-2}|\partial_t h|^2).}$$

The residual includes electric and magnetic Maxwell equation violations. It is not automatically a physically realizable electric source or a power expenditure. The observer-frame normalization is not Lorentz invariant. The spectral formula has been numerically checked; literature priority is not established.

## 3.3 Null fields: twist and coupled modulation (advanced)

For a nonzero null field let \(\mathbf n=\mathbf S/(cu)\), and define the null one-form \(\ell=c\,dt-\mathbf n\cdot d\mathbf x\). For a real amplitude-only modulation, source-free preservation requires \(d\alpha=f\ell\) for real \(f\). This follows because a real vector annihilating a nonzero null bivector must lie on its unique principal null line.

Exterior differentiation gives \(df\wedge\ell+f\,d\ell=0\), hence

$$f\ell\wedge d\ell=0.$$

If \(\ell\wedge d\ell\ne0\) throughout a connected region, \(\alpha\) must be constant. If \(\ell\wedge d\ell=0\) on an open region, Frobenius' theorem gives a local wavefront coordinate \(U\) with \(\ell=g\,dU\); any \(\alpha(U)\) works locally. Pure duality modulation obeys the same criterion. This is related to established null Rainich theory; global wavefront coordinates need not exist.

For coupled modulation, define \(D_t=\partial_t+c\mathbf n\cdot\nabla\), \(\nabla_\perp=(1-\mathbf n\mathbf n^{\mathsf T})\nabla\). In a local oriented frame with \(\mathbf n=\hat z\), \(\mathbf Z\) is proportional to \(\hat x+i\hat y\). Direct substitution into \(M_{\mathbf Z}\) gives, for \(h=e^{\alpha+i\theta}\),

$$\frac{\|\mathcal D(h\mathbf Z)\|^2}{|h\mathbf Z|^2}
=c^{-2}[(D_t\alpha)^2+(D_t\theta)^2]+|\nabla_\perp\theta-\mathbf n\times\nabla_\perp\alpha|^2.$$

The two terms must vanish independently. Both modulations are advected along the energy flow and their transverse gradients obey a Cauchy–Riemann-like relation. Their transverse gradients have equal lengths and are orthogonal. These are local necessary and sufficient conditions, not a guarantee of nonconstant globally defined multipliers.

## 3.4 Finite duration and aperture (advanced)

On all of space, for a finite-energy vacuum field and sufficiently regular \(Y=h\mathbf Z\) vanishing at \(t=0,T\), use the unitary evolution \(U(t)=e^{-ict\nabla\times}\). The interaction-picture variable \(W(t)=U(-t)Y(t)\) obeys \(W'=U(-t)(\partial_t+ic\nabla\times)Y\). Hilbert-space Dirichlet Poincaré gives

$$\int_0^T\int\|\mathcal D Y\|^2\,dVdt\ge\frac{\pi^2}{c^2T^2}\int_0^T\int|Y|^2\,dVdt.$$

This is sharp for a nonzero vacuum base field using \(h(t)=\sin(\pi t/T)\). The divergence term vanishes for this choice. It measures the residual needed to switch on and off a field globally; it is not a bandwidth or diffraction bound.

For a plane-fronted field \(\mathbf Z=A(\zeta)(\hat x+i\hat y)\), \(\zeta=z-ct\), the residual divided by \(|\mathbf Z|^2\) is

$$c^{-2}|\partial_t h|_\zeta^2+|\partial_xh+i\partial_yh|^2.$$

Let \(h\) vanish on the boundary of a fixed bounded transverse aperture \(\Omega\) and at times \(0,T\) in retarded coordinates. Integrate over the aperture, time and \(\zeta\), with weight \(|\mathbf Z(\zeta)|^2\) and finite nonzero integrals. Integration by parts makes the transverse cross term vanish; the two Dirichlet Poincaré inequalities yield the sharp normalized residual

$$\eta_{\min}^2=\frac{\pi^2}{c^2T^2}+\lambda_1(\Omega),\qquad
\eta^2=\frac{\int\|\mathcal D(h\mathbf Z)\|^2}{\int|h\mathbf Z|^2}.$$

Equality uses the first transverse Dirichlet eigenfunction times the fundamental temporal sine (and any admissible nonzero retarded-coordinate envelope). For a disk of radius \(R\), \(\lambda_1=j_{0,1}^2/R^2\), \(j_{0,1}\simeq2.404826\). The spatial and temporal contributions are equal at \(T=\pi R/(cj_{0,1})\), about 4.36 fs for \(R=1\,\mu\mathrm m\). The ideal base plane front is not spatially finite-energy, but the aperture-confined modification may be.

### Try it

- Recover the null modulation condition directly for \(\mathbf Z=\hat x+i\hat y\).
- Compare the residual for a slowly modulated field with \(v_E=0\) and \(v_E=0.99c\).
- Explain why nonzero twist prohibits independent real amplitude modulation, but does not by itself prohibit coupled complex modulation.

