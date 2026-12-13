# 2. Squaring a field

**Core route.** This chapter develops the field square, energy identity and
local rest observer in §§2.1–2.3, then puts them together in one worked
example with two contrasts. The projector paragraph is an optional
algebraic reformulation. Keep the [convention sheet](conventions.md)
available; [six worked solutions](solutions/02-field-geometry-solutions.md)
complete the chapter. Previous: [One field, one equation](01-one-field.md).
Next: [Changing a field](03-modulation.md).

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
derive the answers: the ratio is \(4c/5\), while one zero-flux observer
moves at \(c/2\).

The algebraic statements below are pointwise. They apply to the field at
an event without first solving its spatial or temporal dependence.
Maxwell's differential equation remains necessary when we propose an
entire field configuration.

## 2.1 The square of the electromagnetic bivector

What survives when the full electromagnetic field multiplies itself?

Use \(F=\mathbf E+Ic\mathbf B\), where \(I^2=-1\) and \(I\) commutes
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

Both \(p\) and \(q\) have units of electric field squared. The answer has
spacetime grades 0 and 4. It contains neither a vector nor a bivector.

The same spacetime object \(F\) may be split by different observers into
different electric and magnetic fields. Its scalar and oriented
four-volume parts do not depend on that split. Thus \(p\) and \(q\) are
invariant under proper Lorentz transformations, which preserve spacetime
orientation. Under an orientation reversal, \(q\) is a pseudoscalar:
its sign reverses. Our orientation remains fixed throughout the core.

The invariants answer two different geometric questions. The scalar
compares electric and magnetic magnitudes. The pseudoscalar measures
their dot product. Either can vanish without the other vanishing.

### Simple, null and zero are different statements

A nonzero bivector is **simple** if it is a single oriented plane element,
\(F=a\wedge b\). For such a field,

$$F\wedge F=a\wedge b\wedge a\wedge b=0.$$

For the electromagnetic bivector, the spacetime grade-4 part of \(F^2\)
is precisely

$$F\wedge F=Iq.$$

In four-dimensional electromagnetism the converse also holds. Here is a
constructive proof. If \(q=0\) and \(\mathbf E\ne0\), choose ordinary
right-handed spatial axes with
\(\mathbf E=e\hat x\), \(c\mathbf B=b\hat y\); orthogonality makes this
possible, with \(b=0\) allowed. Then

$$
F=e\gamma_1\gamma_0+b\gamma_1\gamma_3
=\gamma_1\wedge(e\gamma_0+b\gamma_3).
$$

It is one plane. If \(\mathbf E=0\), a nonzero pure magnetic field is
already a spatial plane after choosing an axis along \(\mathbf B\).
Hence, for nonzero \(F\),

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

### When can we divide by a field?

The geometric product admits a two-sided inverse in the non-null case.
Since \(I\) commutes with \(F\),

$$
(p+Iq)(p-Iq)=p^2+q^2.
$$

If \(p^2+q^2>0\), define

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

Conversely, if \(F^2=0\), an inverse would imply
\(F=F^2F^{-1}=0\), and the zero field itself has no inverse.
For real electromagnetic fields these exhaust the possibilities.

| Nonzero field class | Condition | Simple? | Clifford inverse? |
|---|---|---|---|
| Simple, electric-dominated | \(q=0,\ p>0\) | Yes | Yes |
| Simple, magnetic-dominated | \(q=0,\ p<0\) | Yes | Yes |
| Null | \(p=q=0\) | Yes | No |
| Nonsimple | \(q\ne0\) | No | Yes |

“Clifford inverse” specifies the operation being inverted. For example,
\(F=A\sigma_1\) has \(F^{-1}=\sigma_1/A\), although the contraction map
\(a\mapsto F\cdot a\) annihilates \(\gamma_2\). The full product retains
information that a selected grade can discard. Do not transfer an
invertibility claim from one operation to another.

A useful check is the equal parallel pair
\(\mathbf E=A\hat x,\ c\mathbf B=A\hat x\). Its scalar invariant
vanishes, but

$$p=0,\qquad q=2A^2,\qquad F^2=2IA^2\ne0.$$

It is nonsimple and invertible. Equal electric and magnetic magnitudes
alone do not make a field null.

## 2.2 From algebra to energy transport

How can the two invariants say something about a positive energy density?

For the vacuum electromagnetic field, in SI units, define

$$
u=\frac{\epsilon_0}{2}(E^2+c^2B^2),\qquad
\mathbf S=\epsilon_0c^2\mathbf E\times\mathbf B.
$$

The units are \(\mathrm{J\,m^{-3}}\) for \(u\) and
\(\mathrm{W\,m^{-2}}\) for the Poynting vector \(\mathbf S\).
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

### Derive the invariant energy identity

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

Although \(u\) and \(\mathbf S\) depend on the observer, \(\chi\) is
invariant. It has units of energy density. We call it the **proper
electromagnetic energy density**; §2.3 will show that, for a non-null
field, it is the energy density measured by a zero-flux observer and
the minimum over all observers at that event.

For \(F\ne0\), the energy density is strictly positive. We may form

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

Here \(\mathbf v_E\) is a local flux-to-density ratio, often called the
energy-flow velocity. It is not, in general, the velocity of a material
particle or the boost that removes the flux. Nor does a pointwise ratio
determine a pulse's global motion, a signal velocity in matter, or the
outgoing radiation of a complete apparatus. We will calculate the
zero-flux boost separately.

### Why does a null square not imply zero positive norm?

The complex-vector dictionary makes the distinction particularly clear.
For \(\mathbf Z=\mathbf E+ic\mathbf B\), the bilinear product is

$$\mathbf Z\cdot\mathbf Z=p+iq.$$

It does not complex-conjugate either factor. The positive Hermitian
product does:

$$
\mathbf Z^\dagger\mathbf Z
=\sum_i Z_i^*Z_i=E^2+c^2B^2=\frac{2u}{\epsilon_0}.
$$

For a null amplitude
\(\mathbf Z=A\hat x+iA\hat y\),

$$
\mathbf Z\cdot\mathbf Z=A^2-A^2=0,\qquad
\mathbf Z^\dagger\mathbf Z=2A^2>0.
$$

These products answer different questions: invariant field geometry and
positive energy in a chosen observer's frame. The Hermitian product is
not Lorentz invariant. Confusing the products would erase the physical
distinction we are trying to understand.

## 2.3 Squaring energy transport itself

How do we find an observer who sees no energy flux, and what energy does
that observer measure?

The flux and density belong to the electromagnetic stress-energy map.
This is a linear map from a spacetime direction to an energy-momentum
vector. We will introduce it through its geometric product, verify its
laboratory meaning, and then square the map.

### What does the stress-energy sandwich contain?

For a spacetime vector \(a\), define

$$
\boxed{
T(a)=\frac{\epsilon_0}{2}Fa\widetilde F
=-\frac{\epsilon_0}{2}FaF.
}
$$

The tilde is spacetime **reversion**: it reverses the order of vector
factors. For example,
\(\widetilde{\gamma_1\gamma_0}=\gamma_0\gamma_1
=-\gamma_1\gamma_0\), so \(\widetilde F=-F\) for every bivector.
This is different from complex conjugation of \(\mathbf Z\).

Why is the output a vector? The product \(FaF\) can have only odd
spacetime grades 1 and 3. Reversing it gives

$$\widetilde{FaF}=(-F)a(-F)=FaF.$$

Reversion preserves vectors and reverses trivectors. Thus its trivector
part is zero: the sandwich really does map vectors to vectors.

To check its energy interpretation, use
\(\gamma_0F\gamma_0=-\mathbf E+Ic\mathbf B\). Multiplication gives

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
energy flux divided by \(c\). The other inputs \(T(\gamma_i)\) encode the
remaining momentum and stress components. \(T\) is not scalar
multiplication by \(u\).

One further algebraic property will be useful:

$$\boxed{a\cdot T(b)=T(a)\cdot b.}$$

It says the map is self-adjoint with respect to the spacetime metric.
To verify it, use the cyclicity of the scalar part of a product,
\(\langle AB\rangle_0=\langle BA\rangle_0\). This identity follows by
expanding paired basis blades and extending linearly. Then

$$
a\cdot T(b)
=-\frac{\epsilon_0}{2}\langle aFbF\rangle_0
=-\frac{\epsilon_0}{2}\langle bFaF\rangle_0
=b\cdot T(a).
$$

No matrix representation is required.

### What happens when the map acts twice?

Here \(T^2(a)\) means \(T(T(a))\), composition of maps. It is a different
operation from the field product \(F^2\). Associativity gives

$$
\begin{aligned}
T^2(a)
&=\frac{\epsilon_0^2}{4}F^2a\,\widetilde F^{\,2}\\
&=\frac{\epsilon_0^2}{4}(p+Iq)a(p+Iq).
\end{aligned}
$$

The key sign now comes from a *spacetime* vector: \(Ia=-aI\).
Thus \((p+Iq)a=a(p-Iq)\), and

$$
\boxed{
T^2(a)=\frac{\epsilon_0^2}{4}(p^2+q^2)a
=\chi^2a.
}
$$

This is the algebraic Rainich identity. A map containing energy,
momentum and stress becomes a scalar multiple of the identity when
applied twice. Its invariant scale is exactly the \(\chi\) obtained
from the field square.

### Construct a rest observer directly

Represent an inertial observer by a dimensionless future timelike unit
vector

$$
w=\Gamma_v\left(\gamma_0+\frac{v^i}{c}\gamma_i\right),
\qquad
\Gamma_v=\frac1{\sqrt{1-|\mathbf v|^2/c^2}},
\qquad w^2=1.
$$

The corresponding physical four-velocity is \(cw\). Choosing a frame
with time direction \(w\), the same stress-energy calculation gives

$$
T(w)=u_w w+s_w,\qquad w\cdot s_w=0.
$$

Here \(u_w=w\cdot T(w)\) is that observer's energy density. The spacelike
vector \(s_w\) represents its Poynting vector divided by \(c\).
The observer sees zero local energy flux exactly when \(s_w=0\).

For a non-null field, \(\chi>0\). Form

$$
N=T(\gamma_0)+\chi\gamma_0
=(u+\chi)\gamma_0+\frac{S^i}{c}\gamma_i.
$$

The squared-map identity immediately gives

$$
T(N)=T^2(\gamma_0)+\chi T(\gamma_0)=\chi N.
$$

Thus \(N\) points along a direction whose image under \(T\) has no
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

Since \(T(w_{\rm rest})=\chi w_{\rm rest}\), this observer measures

$$u_{\rm rest}=\chi,\qquad \mathbf S_{\rm rest}=0.$$

Reading its spatial-to-time component ratio yields

$$
\boxed{\mathbf v_{\rm rest}=\frac{\mathbf S}{u+\chi}.}
$$

The speed is strictly below \(c\) when \(\chi>0\). We have constructed
the observer and verified its admissibility, rather than merely assuming
a zero-flux frame exists.

### Why is this the minimum measured energy?

For any future unit observer \(w\), self-adjointness and the squared-map
identity imply

$$
[T(w)]^2=w\cdot T^2(w)=\chi^2.
$$

Using \(T(w)=u_w w+s_w\), with \(s_w\cdot w=0\), gives

$$u_w^2+s_w^2=\chi^2.$$

A vector perpendicular to a timelike vector is spacelike or zero, so
\(s_w^2\le0\). The electromagnetic energy measured by any observer is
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

### Why do the two velocities differ?

The flux ratio and the rest boost are

$$
\mathbf v_E=\frac{\mathbf S}{u},
\qquad
\mathbf v_{\rm rest}=\frac{\mathbf S}{u+\chi}.
$$

For a nonzero field with nonzero flux and \(\chi>0\), the second speed
is smaller. Writing \(\beta_E=v_E/c\) and
\(\beta_{\rm rest}=|\mathbf v_{\rm rest}|/c\),

$$
\boxed{
\beta_{\rm rest}
=\frac{\beta_E}{1+\sqrt{1-\beta_E^2}},
\qquad
\beta_E=\frac{2\beta_{\rm rest}}{1+\beta_{\rm rest}^2}.
}
$$

At \(\beta_E=4/5\), the rest boost is \(1/2\). For small nonzero
\(\beta_E\), it is approximately \(\beta_E/2\).

The reason is that stress-energy has two directional slots. For a fixed
observer \(\gamma_0\), \(T(\gamma_0)\) is a spacetime vector. When the
observer changes to \(w\), the measured energy current becomes \(T(w)\):
the input to the map changes as well. Merely transforming the components
of the old vector \(T(\gamma_0)\) does not calculate the new observer's
energy density and flux.

Thus \(\mathbf S/u\) need not obey the ordinary velocity-addition rule
for the motion of a particle. Keeping the full stress map is what
produces the correct zero-flux observer.

### Is the rest observer unique?

Zero flux means \(\mathbf E'\times\mathbf B'=0\). In a rest frame the
electric and magnetic vectors are parallel, or one vanishes. Choose
their common axis as \(\gamma'_1\), and write

$$
F=(e+Ib)\sigma'_1,\qquad
\sigma'_1=\gamma'_1\gamma'_0,\qquad
\chi=\frac{\epsilon_0}{2}(e^2+b^2).
$$

The same sandwich simplifies to

$$T(a)=-\chi\,\sigma'_1a\sigma'_1.$$

Direct multiplication gives
\(T(\gamma'_0)=\chi\gamma'_0\) and
\(T(\gamma'_1)=\chi\gamma'_1\). Therefore the whole family

$$
w_\eta=\cosh\eta\,\gamma'_0+\sinh\eta\,\gamma'_1
$$

has \(w_\eta^2=1\) and \(T(w_\eta)=\chi w_\eta\).
The parameter \(\eta\) is rapidity; the relative speed along this axis
is \(c\tanh\eta\). All these observers see zero flux and energy density
\(\chi\). Exercise 6 works out the pure electric example fully.

The formula \(\mathbf S/(u+\chi)\) selects the boost along the original
Poynting vector. It does not claim a unique rest observer.

Everything here is local. A single constant observer that sees zero flux
throughout a region must satisfy \(T_x(w)=\chi(x)w\) at every non-null
event in that region. Pointwise existence alone does not establish that
one such \(w\) works everywhere.

### Optional algebraic reformulation: projectors

For readers familiar with linear maps, \(T^2=\chi^2\mathrm{Id}\) gives

$$
P_\pm=\frac12(\mathrm{Id}\pm T/\chi),
\qquad \chi>0.
$$

For example,

$$
P_\pm^2
=\frac14\left(\mathrm{Id}\pm2T/\chi+T^2/\chi^2\right)
=P_\pm.
$$

Similarly, \(P_++P_-=\mathrm{Id}\), \(P_+P_-=0\), and
\(TP_\pm=\pm\chi P_\pm\). They select the two eigenvalue subspaces.
The rest construction is the normalization of

$$P_+(\gamma_0)=\frac{N}{2\chi}.$$

Self-adjointness makes the negative-eigenvalue subspace orthogonal to
the timelike \(w_{\rm rest}\), so its nonzero vectors are spacelike.
The negative eigenvalue concerns stress directions; it does not give
a timelike observer a negative energy density. The direct
construction above already proved the physical existence and positivity
without requiring this projector language.

## 2.4 A field seen by two different observers

What does the abstract rest construction do to a field we can calculate
completely?

### Worked example: crossed fields with unequal magnitudes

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

The vector \(\gamma_1\) is perpendicular to \(w_{\rm rest}\) and squares
to \(-1\). Therefore
\(\sigma'_1=\gamma_1w_{\rm rest}\) is a unit relative spatial direction
for the new observer. The field contains only that electric component:

$$
\boxed{
\mathbf E'=\sqrt3A\hat x',\qquad
\mathbf B'=0.
}
$$

Its energy density is
\(\epsilon_0|\mathbf E'|^2/2=3\epsilon_0A^2/2=\chi\), exactly as predicted.
The laboratory magnetic component belongs to a field that this moving
observer describes as purely electric.

The original nonzero \(\mathbf S\) does not conflict with static energy:
both \(\partial_tu\) and \(\nabla\cdot\mathbf S\) vanish. A nonzero local
Poynting vector alone is not a criterion for outgoing radiation from a
complete source. Boundary conditions and the larger field configuration
are additional information.

### Contrast 1: a pure electric field

For \(\mathbf E=A\hat x,\ \mathbf B=0\),

$$
F=A\sigma_1,\qquad
p=A^2,\quad q=0,\quad
u=\chi=\frac{\epsilon_0A^2}{2},\quad\mathbf S=0.
$$

The field is simple and invertible. The laboratory is already a rest
frame, and the selected boost is zero. Nevertheless, boosts along the
electric axis give other rest observers. “At rest with respect to the
field” specifies a family of observers rather than a unique one.

A pure magnetic field has the corresponding negative \(p\), but still
positive \(u=\chi\) and zero flux in its purely magnetic frame. The sign
of \(p\) classifies the field geometry; it is not the sign of the energy.

### Contrast 2: a nonzero null traveling field

Use the chapter-1 wave

$$
\mathbf E=A h(z-ct)\hat x,\qquad
c\mathbf B=A h(z-ct)\hat y.
$$

At an event with \(h\ne0\),

$$
p=q=0,\qquad
u=\epsilon_0A^2h^2>0,\qquad
\mathbf S=cu\,\hat z,\qquad \chi=0.
$$

Every inertial observer agrees that the field is nonzero and null.
If some timelike observer had \(\mathbf S_w=0\), the invariant energy
identity would require \(u_w=0\). The positive energy formula would
then require both fields to vanish in that frame, contradicting \(F\ne0\).
There is no timelike rest observer.

The expression \(\mathbf S/(u+\chi)=c\hat z\) is algebraically defined
here, but it is not an admissible rest velocity. The normalization
\(\sqrt{2\chi(u+\chi)}\) in the observer construction vanishes.

We can also see how the energy approaches its lower bound without reaching
it. Let \(\ell=\gamma_0+\gamma_3\). Its null square and anticommutation
with \(\gamma_1\) give

$$
\ell a\ell=2(\ell\cdot a)\ell,\qquad
\gamma_1\ell\gamma_1=\ell.
$$

Insert \(F=Ah\,\gamma_1\ell\) and
\(\widetilde F=Ah\,\ell\gamma_1\) in the sandwich. These two identities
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

It tends to zero as \(\beta\to1^-\), but no timelike observer reaches
that limit. In the nonzero null case, \(\chi=0\) is an unattained
infimum of observer energy densities.

At a profile zero, the situation is different: \(F=0\), \(u=0\), and
\(\mathbf S=0\). Every observer then sees zero field and flux. Both
velocity ratios are undefined \(0/0\); neither should be assigned \(c\).
Exercise 5 compares these two sorts of event.

The wave is an ideal plane-fronted field. As in chapter 1, a nonzero
smooth profile extended across an infinite transverse plane does not
have finite total energy on all of space. The local identities do not
need that global idealization.

## 2.5 Six exercises

Use the [worked solutions](solutions/02-field-geometry-solutions.md) to
check both the calculations and their physical scope.

1. **Prediction — equal parallel fields.** Let
   \(\mathbf E=A\hat x,\ c\mathbf B=A\hat x,\ A\ne0\).
   Predict whether the field is null, simple, invertible, and at rest
   in the laboratory. Calculate \(p,q,u,\mathbf S,\chi\) and \(F^{-1}\).
   Explain what \(p=0\) and \(\mathbf S=0\) each fail to imply.
2. **Derivation — square and energy.** Expand \(F^2\) and derive
   \[
   u^2-\frac{|\mathbf S|^2}{c^2}
   =\frac{\epsilon_0^2}{4}(p^2+q^2).
   \]
   Prove the bound \(v_E\le c\), with the precise equality condition.
   State where division by \(u\) is allowed.
3. **Translation — two complex products.** Derive
   \(\mathbf Z\cdot\mathbf Z=p+iq\) and
   \(\mathbf Z^\dagger\mathbf Z=2u/\epsilon_0\). Evaluate both for
   \(\mathbf Z=A\hat x+iA\hat y,\ A\ne0\). Why does a zero
   bilinear square not imply zero positive energy?
4. **Counterexample — static crossed fields.** For
   \(\mathbf E=2A\hat x,\ c\mathbf B=A\hat y\), check vacuum Maxwell
   locally and calculate \(v_E\) and the selected rest boost.
   Use the example to test whether nonzero \(\mathbf S\) alone proves
   outgoing radiation, or whether \(\mathbf S/u\) is the zero-flux
   boost velocity. Determine the rest-frame field magnitudes.
5. **Assumption check — zero versus nonzero null.** Take the
   chapter-1 wave with a smooth \(h\) that has both a zero and a nonzero
   value. At each kind of event evaluate \(F^2,u,\chi\), determine
   whether the velocity ratios are defined, and ask whether a timelike
   zero-flux observer exists. Explain why \(\chi=0\) does not imply
   zero laboratory energy. What additional condition would one constant
   rest observer have to satisfy throughout a non-null region?
6. **Transfer — the whole rest-observer family.** For
   \(F=A\sigma_1,\ A\ne0\), calculate \(T(\gamma_\mu)\). Show that
   \(w_\eta=\cosh\eta\,\gamma_0+\sinh\eta\,\gamma_1\) is a family of
   future unit zero-flux observers. Compare their energy with that of
   \(w_\perp=\cosh\eta\,\gamma_0+\sinh\eta\,\gamma_2\).
   Identify the minimum energy and explain the nonuniqueness.

## Further reading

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
[shared conventions](conventions.md).

We can now classify a field algebraically and construct a local observer
from its energy map. The next chapter asks what changes this geometry
permits: when does multiplying a vacuum field by a varying function
produce another vacuum field? The inverse and the null annihilating
direction will give different answers.

