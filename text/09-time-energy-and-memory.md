# 9. What can a field's zero crossing reveal?

**Optional application study: time, work and material state.** Conceptual entries are §§9.2–9.3 (derivative geometry), §9.6 (work), and §9.8 (memory). The full reading assumes the earlier constitutive-inference model. See the [concept map](../CONCEPT_MAP.md) for prerequisites.

Spatial field patterns can leave parts of a material response invisible.
Does observing the field change in time reveal what those patterns miss?
The answer depends on the geometry of that change and on what we assume
about the material.

This chapter follows one question through three kinds of reasoning. A
determinant tells us which temporal measurement is informative. A work
integral explains what the hidden response would mean in a memory-free
material. A propagation equation asks whether that response admits stable
time evolution. Finally, a passive material with memory shows why the
instantaneous assumptions matter.

The same exterior product appears in the geometry of a field derivative,
the oriented area of a field history, and the distinction between data and
material hypotheses.

## 9.1 What did spatial measurements fail to see?

Retain the two-form coordinates

$$f=(e,b),\qquad e=\mathbf E,\quad b=-c\mathbf B,\quad x^0=ct.$$

The material maps the field strength to the excitation:

$$H=KF,\qquad dF=0,\qquad dH=J.$$

For the moment, \(K\) is a real, local, instantaneous linear map on the
six-dimensional field space. It may vary smoothly in spacetime. At a full
field node, \(F=0\), the product rule removes derivatives of \(K\) from
the source equation.

Chapter 7 found that all closed spatial first derivatives together leave
five constitutive directions invisible. One is the scalar identity, which
is the axion ambiguity. The other four can be written

$$\boxed{
\Delta K(r,\ell)=
\begin{pmatrix}
rI_3&0\\
[\ell]_\times&-rI_3
\end{pmatrix},
\qquad [\ell]_\times x=\ell\times x.
}$$

The scalar \(r\) and vector \(\ell\) belong to the wedge-antisymmetric
constitutive sector, called the skewon. They are only four of that sector's
fifteen possible components.

Assume spatial measurements have already determined the remaining
31-dimensional quotient. Subtract the response predicted by a representative
of that quotient. What additional measurement determines \(r,\ell\)?

This premise is stronger than the six-profile reconstruction made under a
skewon-free prior in chapter 8. Six profiles under that prior plus one new
measurement do not automatically identify an unrestricted material.

## 9.2 Look at the geometry of the first temporal change

At the field node define

$$u=\partial_0e,\qquad v=\partial_0b.$$

Let \(E\) and \(M\) denote spatial derivative matrices, so
\(\partial_i e=E_{:i}\) and \(\partial_i b=M_{:i}\). The homogeneous
Maxwell equation says

$$v=\nabla\times e,\qquad \operatorname{tr}M=0.$$

In particular, a nonzero magnetic time derivative requires a spatial
electric curl. Time derivatives cannot be specified independently of field
closure.

For the four hidden material directions, the residual source equation
reduces to

$$\boxed{q=-\ell\cdot v,\qquad j=\ell\times u-2rv.}$$

Here \(q,j\) are the fixed signed current-three-form coefficients used in
chapter 7. The residual includes the subtraction of the already determined
constitutive response.

This is a four-by-four linear system on \(r,\ell\):

$$T(u,v)=
\begin{pmatrix}
0&-v^T\\
-2v&-[u]_\times
\end{pmatrix},
\qquad
\boxed{\det T=-2(u\cdot v)^2.}$$

Therefore a single additional profile determines all four parameters exactly
when

$$\boxed{u\cdot v\neq0.}$$

The inverse can be written without a matrix inversion:

$$\boxed{
r=-\frac{u\cdot j}{2u\cdot v},
\qquad
\ell=\frac{v\times j-qu}{u\cdot v}.
}$$

Dotting the current equation with \(u\) gives the first formula. A vector
triple-product identity gives the second.

### The geometric-algebra meaning

The time derivative is itself an electromagnetic bivector, or equivalently a
two-form. Its wedge square is

$$\boxed{
(\partial_0F)\wedge(\partial_0F)
=2(u\cdot v)\,dx^{0123}.
}$$

Thus the measurement succeeds when the temporal derivative is **nonsimple**:
it cannot be expressed as one wedge of two vectors. In geometric algebra,
the pseudoscalar part of its square is nonzero.

The field itself vanishes. The geometry of how it leaves zero carries the
missing information.

In physical variables the criterion is
\(\dot{\mathbf E}\cdot\dot{\mathbf B}\neq0\); the sign and factors of \(c\)
do not affect whether it holds. Parallel nonzero slopes are particularly
useful. The choice of time direction belongs to the observer, while the
wedge-square test for that chosen derivative is coordinate independent.

There is also a sharp failure case. If \(u\cdot v=0\) but the slopes are
not both zero, the hidden-response map has rank exactly two. It does not
gradually lose one direction and become rank three. After rescaling \(r\)
and changing one output sign, the map is antisymmetric, so its rank is even.

## 9.3 Why one wave is insufficient and two can be enough

Can a simple traveling wave provide the required temporal geometry?

A separable closed first derivative has

$$\partial_\mu F=k_\mu f,\qquad k\wedge f=0.$$

Its temporal derivative is proportional to a simple two-form. Consequently
\(u\cdot v=0\), and it measures at most two of the four hidden directions.

Two differently polarized waves can supply complementary information.
Use opposite spatial directions and the polarizations

$$
k_+=(1,e_3),\quad f_+=(e_1,e_2),\qquad
k_-=(1,-e_3),\quad f_-=(e_2,e_1).
$$

The ordered pairs \(f_\pm\) give the electric and magnetic two-form
coordinates. Each is a vacuum plane-wave polarization. Their temporal
slopes are \((e_1,e_2)\) and \((e_2,e_1)\).

Measured separately, these are two rank-two maps whose combined rank is four.
Their coherent sum has

$$u=v=e_1+e_2,$$

so one measurement of the combined field is informative. For this particular
pair, the four-output and eight-output measurement maps have the same
four-by-four parameter Gram matrix \(T^TT\) in the declared norms.

An exact monochromatic vacuum example is

$$F(\tau,x)=
f_+\sin[\nu(\tau+x^3)]
+f_-\sin[\nu(\tau-x^3)],\qquad \tau=x^0.$$

At the origin, \(F=0\) and
\(u=v=\nu(e_1+e_2)\). Broadband excitation is therefore unnecessary for
this instantaneous model.

### Two different meanings of a field node

For a phasor,

$$F(x,t)=\operatorname{Re}\!\left[\widehat F(x)e^{-i\omega t}\right],$$

a **full phasor node** \(\widehat F(x_0)=0\) has zero time derivative at
every phase. It retains the spatial-data obstruction.

A **real instantaneous node** can occur at one phase while the phasor is
nonzero. Its time derivative can carry the information above. Confusing
these two conditions would incorrectly discard an informative measurement.

The displayed waves prove compatible fields. Maintaining those exact waves
inside an arbitrary unknown material is a separate control problem: the
required sources generally depend on the material.

## 9.4 How accurately, and with how many experiments?

The constitutive Frobenius norm of the hidden perturbation is

$$\|\Delta K\|_F^2=6r^2+2|\ell|^2.$$

For the simple choice \(u=v=e_3\),

$$q=-\ell_3,\qquad j=(\ell_2,-\ell_1,-2r).$$

In orthonormal constitutive coordinates the singular values are

$$\left\{\sqrt{\frac23},\frac1{\sqrt2},
\frac1{\sqrt2},\frac1{\sqrt2}\right\},$$

and

$$\boxed{\kappa_{\min}=\frac2{\sqrt3}\simeq1.154701.}$$

This is the global one-profile condition-number optimum in the stated
norms. If the slopes make an angle \(\theta\), every informative profile
obeys

$$\kappa\geq\frac{2}{\sqrt3|\cos\theta|}.$$

The divergence as the slopes become perpendicular is the quantitative
version of the determinant's geometric obstruction.

To compare absolute error resistance, include the spatial derivatives that
closure requires. Define the observer-dependent full derivative budget

$$\mathcal J^2=|u|^2+|v|^2+\|E\|_F^2+\|M\|_F^2.$$

The best smallest singular value among all closed jets is

$$\boxed{\sigma_{\min}\leq\frac{\mathcal J}{\sqrt5}.}$$

Balanced parallel slopes with \(E=\tfrac12[v]_\times\) and \(M=0\)
attain it. If the profile must also be source-free
in normalized vacuum, the sharp bound becomes
\(\sigma_{\min}\leq\mathcal J/\sqrt6\). These are derivative-budget
statements, not energy or acquisition-time bounds.

### Time resolution is a separate experimental resource

For full unrestricted reconstruction, let \(T\) be the available number of
profiles with nonzero temporal derivatives. The exact count is

| Available temporal profiles | Spatial profiles in an attaining design | Minimum total |
|---:|---:|---:|
| 0 | Any number | Impossible |
| 1 | 14 | 15 |
| 2 | 10 | 12 |
| 3 or more | 6 | 9 |

Why does one temporal profile require so much prior spatial information?
The lower two blocks \((C,D)\) of a general constitutive matrix contain
18 independent parameters. Each profile supplies one charge equation on
them. Only temporal profiles supply the three additional current equations.
Thus

$$N+3T\geq18,$$

along with the overall bound \(4N\geq35\). Explicit small-integer designs
attain both limits. The
[temporal data-budget note](../research/temporal-data-budget.md)
provides their profiles, exact minors and conditioning.

## 9.5 Can initial data guarantee an informative zero crossing?

There is a controlled construction if initial magnetic and excitation fields
can be prescribed internally. This is a stronger capability than ordinary
boundary illumination and must be stated as part of the experiment.

Write the signed excitation coordinates as

$$\begin{pmatrix}h\\d\end{pmatrix}
=
\begin{pmatrix}A&B\\C&D\end{pmatrix}
\begin{pmatrix}e\\b\end{pmatrix}.$$

Choose a known nonzero vector \(a\) and prescribe

$$\boxed{
b(0,x)=d(0,x)=-\frac12a\times x,\qquad q=j=0.
}$$

Both divergence constraints hold independently of the unknown \(K\).
At the origin, \(b=d=0\). If \(C\) is invertible, then \(e=0\) as well,
so the full field node is guaranteed.

For normalized vacuum

$$S=\begin{pmatrix}0&I\\-I&0\end{pmatrix},$$

the resulting slopes are \(u=v=a\). The exact affine solution is

$$e=\tau a+\frac12a\times x,\qquad
b=\tau a-\frac12a\times x.$$

For an unknown constant \(K\) with invertible \(C\), an explicit affine
solution still exists. Its slopes depend on the material and are measured
as part of the experiment. Their informative geometry has a quantitative
neighborhood:

$$\boxed{
\|K-S\|_2\leq0.1
\quad\Longrightarrow\quad
u\cdot v\geq\frac{127}{729}|a|^2>0.
}$$

The proof bounds the slope changes by
\(|v-a|\leq2|a|/9\) and \(|u-a|\leq40|a|/81\).

The affine field is a local construction; extending it over all space gives
unbounded energy. Smooth radial cutoffs preserve the initial divergence
constraints. Evolving those compact data, or allowing variable coefficients,
requires a suitable well-posed evolution. Existence of one exact affine
solution does not prove that nearby initial states evolve stably [2].

The [control and memory note](../research/transient-control-and-memory.md)
states these preparation and evolution assumptions and gives the complete
formulas.

## 9.6 What would a hidden response do to work?

Before treating \(r,\ell\) as possible properties of an ordinary material,
ask whether the corresponding instantaneous law can be passive.

Use consistently normalized physical vectors with \(c=1\), so
\(f=(\mathbf E,-\mathbf B)\) and \(Kf=(-\mathbf H,-\mathbf D)\).
Electromagnetic work entering the material is

$$W=\int
\left(\mathbf E\cdot\dot{\mathbf D}
+\mathbf H\cdot\dot{\mathbf B}\right)\,dt.$$

For a stationary instantaneous law, regard

$$\omega=\mathbf E\cdot d\mathbf D+\mathbf H\cdot d\mathbf B$$

as a one-form on the six-dimensional space of field values
\((\mathbf E,\mathbf B)\). Here \(d\) differentiates in field-value space,
not spacetime.

If \(\omega=dU\), the material has a field-only energy function. Closed
field histories give zero work. If \(d\omega\neq0\), a small closed loop can
enclose nonzero work; reversing the loop reverses its sign.

The calculation gives

$$\boxed{
d\omega=0
\iff
\mathsf P K=K^T\mathsf P,\qquad
\mathsf P=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
}$$

The same wedge self-adjointness used in the inverse problem is therefore
the integrability condition for instantaneous constitutive work.

For the four hidden parameters,

$$\boxed{
\Delta W=
-\oint\mathbf E\cdot[\ell]_\times\,d\mathbf E
-2r\oint\mathbf E\cdot d\mathbf B.
}$$

The vector \(\ell\) couples to an oriented electric-field area. The scalar
\(r\) couples to a mixed electric/magnetic area. Three circular electric
loops and one mixed loop measure these four coefficients in a different
readout model.

If the model has no memory or internal state, a loop returns it to its
initial state. A nonzero loop work has one orientation that supplies net
energy indefinitely on repetition. Local passivity for every smooth field
history therefore forbids an instantaneous skewon. This constraint has a
direct established precedent in Karlsson and Kristensson [1].

More precisely, the real stationary instantaneous model is locally passive
exactly when \(K\) is wedge self-adjoint and its electric and magnetic
energy matrices are positive semidefinite. Wedge symmetry alone does not
establish energy positivity or ordinary port reciprocity.

## 9.7 Can stable propagation remove an ambiguity without measuring it?

Consider the special case in which the entire spatial nodal response agrees
with normalized vacuum. The remaining candidate laws have

$$K=S+\alpha I+\Delta K(r,\ell).$$

Does every such matrix define an acceptable time evolution? Choose the same
observer's time coordinate as in the measurements. Freeze the coefficients
at the point and examine plane waves.

The axion \(\alpha I\) drops out of the principal Maxwell equation by
field closure. Choose a spatial propagation direction \(n\) parallel to
\(\ell\), write \(\ell=hn\), and put
\(z=\omega/|k|\). If \(\ell=0\), any direction can be used.
The transverse dispersion equation is

$$\boxed{
P(z)=(z^2-1)^2+(hz^2+2rz)^2=0.
}$$

For real \(z\), both squares must vanish. Thus \(z=\pm1\), with \(+1\)
requiring \(h+2r=0\) and \(-1\) requiring \(h-2r=0\).
All four characteristic roots can be real only when \(r=h=0\).
For a nonzero perturbation, a possible real root has multiplicity two and
the remaining roots include a complex conjugate pair.

A root with positive imaginary part produces growth
\(\exp[|k|\operatorname{Im}z\,\tau]\). Arbitrarily short wavelengths grow
arbitrarily fast. This violates the real-characteristic requirement for weak
hyperbolicity on this time slice.

Consequently,

$$\boxed{
\begin{gathered}
\text{vacuum spatial nodal response}\\
+\ \text{real instantaneous law}\\
+\ \text{weakly hyperbolic evolution in the measured time}\\
\Longrightarrow\quad K=S+\alpha I.
\end{gathered}
}$$

Stable evolution is supplying information that the spatial measurements
alone lack. This conclusion concerns the vacuum spatial-equivalence class;
it is not a theorem that every skewon in every constitutive model destroys
hyperbolicity.

The pure scalar and pure electric-skew limits have direct propagation
precedents in Perlick and Obukhov–Hehl [2,3]. The
[hyperbolicity note](../research/vacuum-spatial-hyperbolicity.md)
gives the combined derivation, exceptional roots and growth rates.

## 9.8 Why passive memory changes the answer

Does a field node also reset the material? A simple polarization model shows
that it does not.

Take a passive Debye response,

$$\tau_m\dot z+z=\mathbf E,\qquad
\mathbf D=\varepsilon_\infty\mathbf E+\Delta\varepsilon z,
\qquad \varepsilon_\infty,\Delta\varepsilon,\tau_m>0.$$

The internal variable \(z\) remembers the field. The model obeys

$$\mathbf E\cdot\dot{\mathbf D}
=\frac{d}{dt}\left(
\frac{\varepsilon_\infty}2|\mathbf E|^2+
\frac{\Delta\varepsilon}2|z|^2\right)
+\Delta\varepsilon\tau_m|\dot z|^2.$$

It stores nonnegative energy and dissipates the last nonnegative term.
The Debye equation is a standard causal polarization model [4].

For a spatially uniform history with the causal polarization state initialized
at rest in the remote past, choose \(p\neq0\) and

$$\mathbf E(t)=p(t/\tau_m)^2e^{t/\tau_m},\quad t\leq0,\qquad
\mathbf B=\mathbf H=0.$$

the field and its entire first derivative vanish at zero, but

$$z(0)=p/4,\qquad
\dot{\mathbf D}(0)=-\frac{\Delta\varepsilon}{4\tau_m}p\neq0.$$

The free current required by Maxwell's equations is therefore nonzero.
An instantaneous law would predict zero source from that zero field jet.

The obstruction persists even if the applied field has been exactly zero
for a whole interval before the measurement. A smooth earlier pulse leaves
a decaying polarization state while every derivative of the electromagnetic
field at the measurement is zero.
Additional derivatives at the event do not replace knowledge of the
material state or its history.

### A passive ambiguity that survives a frequency sweep

Memory also permits transpose-antisymmetric frequency responses without
violating passivity. Consider a damped gyroscopic polarization oscillator:

$$\ddot p+\gamma\dot p+\omega_0^2p+
\Omega_g e_3\times\dot p=g\mathbf E,$$

$$\mathbf D=\varepsilon_\infty\mathbf E+gp,\qquad
\mathbf H=\mu^{-1}\mathbf B.$$

Take \(\omega_0,\varepsilon_\infty,\mu,\gamma>0\) and
\(g\Omega_g\neq0\), so the bias comparison is nontrivial.

The gyroscopic force does no instantaneous work because
\(\dot p\cdot(e_3\times\dot p)=0\). Its energy balance has positive
field/oscillator energy and dissipation \(\gamma|\dot p|^2\).

The two bias choices \(+\Omega_g\) and \(-\Omega_g\) have identical
symmetric frequency response and opposite transpose-skew electric response.
Their constitutive difference lies exactly in the lower-left skew block
invisible to full phasor-node first-derivative data.

For \(\gamma>0\), both responses are causal, damped and passive, with this
ambiguity at every real nonzero frequency. A frequency sweep restricted to
those local nodal measurements cannot determine the bias sign. Nonnodal
observations, excitation data, or global scattering can supply different
information; equality of their complete boundary responses is not claimed.

The [physical-scope note](../research/skewon-physical-scope.md)
proves the energy identity and frequency response explicitly.

### Unknown material gradients can absorb a frequency-domain signal

For a general complex \(K_\omega(x)\), a nonzero phasor does not
automatically solve the problem. Temporal differentiation is represented by
multiplication of the phasor by \(-i\omega\), so its temporal contribution is
fixed by its value. The contribution of a
spatially hidden constitutive perturbation can then be absorbed into
unknown complex spatial derivatives of the material.

The data-budget note proves an exact pointwise transformation preserving
all source/field first-jet observations at one frequency. It leaves at
most 31 complex constitutive dimensions identifiable when those gradients
are unrestricted. This does not apply to a real instantaneous law with
real gradients, where the two phase quadratures distinguish the terms.

## 9.9 What have the operations taught us?

The informative operation was to square the field's temporal derivative and
inspect its pseudoscalar part. The resulting criterion identifies a field
geometry, an exceptional rank-two case, and an optimal measurement.

The next operation was to differentiate constitutive work in field-value
space. Its two-form measures oriented work area and explains the role of
the skewon under an instantaneous passivity assumption.

Finally, factoring a propagation polynomial showed that weak hyperbolicity
can remove the hidden directions in a specified vacuum-equivalent class.
Adding an internal polarization state then demonstrated the limits of both
instantaneous arguments.

The next question is therefore more specific: for a stated passive memory
model, which additional state information, reset, or nonnodal measurement
restores a finite and well-conditioned reconstruction?

### Exercises

1. Derive the factor of two in \(j=\ell\times u-2rv\) directly from
   \(d(\Delta KF)\).
2. Prove the explicit inverse using only dot and cross products. Where is
   \(u\cdot v\neq0\) needed?
3. Explain why a nonzero real antisymmetric four-by-four matrix with zero
   determinant has rank two.
4. Verify the two monochromatic wave polarizations and their instantaneous
   node. What changes if the two electric polarizations are the same?
5. Derive the lower bound \(N+3T\geq18\), and explain why it is stronger
   than counting all source outputs together when \(T=1\).
6. Evaluate the work of an electric circle for \(\ell=\ell_3e_3\), then
   reverse its orientation.
7. Factor \(P(z)\) when \(h=2r\neq0\). Why does the surviving real
   propagation direction not establish weak hyperbolicity?
8. Compute the Debye state \(z(0)\) by integrating its causal convolution.
   Then replace the history by a nonnegative smooth pulse ending before zero.
9. Identify which conclusions require a real instantaneous law, a stationary
   law, all-history passivity, or a specified time slice.

### Primary sources and full proofs

1. A. Karlsson and G. Kristensson,
   [Constitutive relations, dissipation and reciprocity for the Maxwell
   equations in the time domain](https://lup.lub.lu.se/search/files/6159690/624834.pdf),
   technical report TEAT-7005, revision 2 (1999), Theorem 4.1 and Appendix D.
2. V. Perlick,
   [On the hyperbolicity of Maxwell's equations with a local constitutive law](https://arxiv.org/abs/1011.2536)
   (2011), especially the evolution framework and biisotropic example.
3. Y. N. Obukhov and F. W. Hehl,
   [On possible skewon effects on light propagation](https://arxiv.org/abs/physics/0409155)
   (2004), isotropic skewon and electric Faraday-type examples.
4. N. L. Gibson,
   [A Polynomial Chaos Method for Dispersive Electromagnetics](https://sites.science.oregonstate.edu/~gibsonn/Papers/Journal/GibsonJ13.pdf),
   section 2.2, Maxwell–Debye polarization.

Complete notes:
[temporal inversion and sharp norms](../research/temporal-skewon-tomography.md),
[profile counts and frequency-domain nuisance](../research/temporal-data-budget.md),
[initial controls and memory](../research/transient-control-and-memory.md),
[work and passive gyroscopic response](../research/skewon-physical-scope.md),
and [vacuum spatial data and hyperbolicity](../research/vacuum-spatial-hyperbolicity.md).

The general passivity and skewon-propagation mechanisms have established
precedents. The finite inverse designs, exact resource frontier and
particular combined presentations are derived here with priority unresolved.
