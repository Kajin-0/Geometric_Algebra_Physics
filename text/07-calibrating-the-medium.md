# 7. What must we measure to learn the medium?

**Optional application study: what measurements reveal about matter.** Start with §§7.1–7.2 for the field/material distinction and the product-rule advantage of a node. The later reconstruction counts and sensitivity bounds require additional inverse-problem machinery. See the [concept map](../CONCEPT_MAP.md) for the route.

Suppose a material changes an electromagnetic field. How much of its response can we learn from the field, its local variation, and the electric charge and current producing it?

Chapter 6 found an ambiguity by asking which constitutive laws preserve every vacuum solution. We now change the experiment: supply calibrated electric sources and measure the field locally. A useful sequence of operations follows. Evaluate a product rule at a zero of the field. Find the kernel of the resulting measurement map. Mix field profiles to remove redundant constraints. Finally, use the pseudoscalar electromagnetic invariant to recover a coefficient gradient that the zero-field measurements cannot see.

These operations give a precise local inverse problem. They also show why an algebraic reconstruction formula and an experiment performed only from a sample's boundary are different achievements.

## 7.1 Separate the field equation from the material law

Retain the two-form notation of chapter 6:

$$d\mathcal F=0,\qquad d\mathcal H=\mathcal J,\qquad
\mathcal H=K(x)\mathcal F.$$

The field-strength two-form \(\mathcal F\) contains the electric and magnetic fields. The excitation two-form \(\mathcal H\) contains the electric displacement and magnetic excitation. The electric-current three-form \(\mathcal J\) contains charge density and current. Orientation is fixed, so we suppress the distinction between twisted and untwisted forms in the component calculations.

We study a real, instantaneous, local, linear constitutive law. Thus \(K(x)\) is a real linear map on the six-dimensional space of two-forms: a \(6\times6\) matrix with 36 entries. It is continuously differentiable in spacetime. There is no field-independent excitation offset, no dependence on field derivatives, and no temporal memory in this model. A fixed reference admittance can be absorbed into \(\mathcal H\) and \(\mathcal J\), making the entries of \(K\) dimensionless.

No reciprocity or passivity assumption is needed for the following algebra. Those restrictions, and well-posed evolution, matter when selecting an actual material model and source-control system.

The geometric algebra connection remains direct: the exterior derivative is the antisymmetric, grade-raising derivative; the wedge product is already part of the geometric product. We use forms to keep the field strength, excitation and source distinct while varying the constitutive map.

## 7.2 Measure a field where its value is zero

Expand the sourced equation:

$$\mathcal J
=\sum_{\mu=0}^3dx^\mu\wedge
\left[(\partial_\mu K)\mathcal F+K\partial_\mu\mathcal F\right].$$

Ordinarily this mixes two unknowns: the response \(K\), and its variation \(\partial_\mu K\). At an event \(x_0\) where the entire instantaneous field vanishes,

$$\mathcal F(x_0)=0,$$

the first term disappears exactly:

$$\boxed{\mathcal J(x_0)=
\sum_{\mu=0}^3dx^\mu\wedge K(x_0)\partial_\mu\mathcal F(x_0).}$$

**The field value can vanish while its derivatives still measure the material.** The disappearance of the coefficient-gradient term is a product-rule fact, so it remains true in an inhomogeneous medium.

The field value and all first derivatives at an event are called its first jet. Here the value is zero, so our input data are the four two-forms

$$P_\mu=\partial_\mu\mathcal F(x_0).$$

They obey the homogeneous Maxwell constraint

$$\sum_\mu dx^\mu\wedge P_\mu=0.$$

A simple example is

$$\mathcal F(x)=s f,\qquad s=k_\mu(x-x_0)^\mu,\qquad k\wedge f=0.$$

Its node is at \(x_0\), and \(P_\mu=k_\mu f\). We call this a separable jet because one spacetime covector multiplies one field polarization. The sourced equation becomes

$$\boxed{\mathcal J(x_0)=k\wedge K(x_0)f.}$$

Field derivatives must be measured in time as well as space; \(\partial_0=c^{-1}\partial_t\). The material state must be reproducible across the separate preparations being compared.

## 7.3 Which part of the material remains invisible?

If \(K\) is replaced by \(K+a\,\mathrm{Id}\), a nodal measurement changes by

$$a\sum_\mu dx^\mu\wedge P_\mu=0.$$

Therefore every nodal experiment is blind to the scalar multiple of the identity on two-forms. Write

$$K=\overline K+a\,\mathrm{Id},\qquad
a=\frac16\operatorname{tr}K,\qquad \operatorname{tr}\overline K=0.$$

There are 35 potentially observable entries in \(\overline K\). In an inhomogeneous medium, nodal data leave an arbitrary scalar function \(a(x)\) undetermined. They do not yet reduce this freedom to a constant.

This coefficient is the constitutive **axion** part. Here that word names a pseudoscalar magnetoelectric response coefficient; it does not assume a new particle or a dynamical equation for that coefficient.

The twelve null probes of chapter 6 have a larger kernel:

$$\ker\mathscr C_0=\operatorname{span}\{\mathrm{Id},\star\}.$$

They cannot distinguish either an axion shift or a constant multiple of the vacuum admittance. A sourced, longitudinal electric profile can see the latter. It has nonzero electric divergence, so the charge needed to maintain it depends on the constitutive scale. Source calibration supplies information absent from the homogeneous vacuum equations.

For explicit computations use

$$f=(e,b),\qquad e=\mathbf E,\qquad b=-c\mathbf B,$$

in the two-form basis

$$\left(dx^{01},dx^{02},dx^{03},dx^{23},dx^{31},dx^{12}\right).$$

In this basis,

$$S=\begin{pmatrix}0&I_3\\-I_3&0\end{pmatrix},\qquad
W(k)(e,b)=\begin{pmatrix}n\cdot b\\k_0b-n\times e\end{pmatrix},
\qquad k=(k_0,n).$$

Here \(S\) represents \(\star\), and \(W(k)\) represents \(k\wedge\). The four output coordinates have fixed signs relative to the ordered three-form basis; no unannounced identification of their first entry with positive physical charge density is needed.

The null profiles are \(k=(1,n)\), \(f=(e,n\times e)\), with \(|n|=1\) and \(e\perp n\). A longitudinal electric profile is \(k=(0,n)\), \(f=(n,0)\). Both are closed, but only the former also obey \(W(k)Sf=0\).

## 7.4 How many local profiles are necessary?

Each experiment supplies one electric-current three-form, with four real components. Recovering 35 independent coefficients therefore requires at least

$$N\geq\left\lceil\frac{35}{4}\right\rceil=9.$$

This is a count within the stated pointwise data model: the measured field derivatives are the design, and the current values are the response. It is not a universal lower bound for every conceivable electromagnetic measurement.

Separable jets have an additional algebraic constraint. Since

$$\mathcal J=k\wedge Kf,$$

we have \(k\wedge\mathcal J=0\). For nonzero \(k\), the image of \(k\wedge:\Lambda^2\to\Lambda^3\) has dimension three. Such a profile supplies at most three independent scalar equations, so it requires

$$N_{\rm separable}\geq\left\lceil\frac{35}{3}\right\rceil=12.$$

Both lower bounds are attained.

### Twelve simple profiles

Begin with the twelve axial null profiles: six directions \(n=\pm e_i\), with two transverse coordinate polarizations for each. Remove the profile \(n=-e_1,e=e_2\), and insert the longitudinal electric profile \(k=(0,e_1),f=(e_1,0)\).

The resulting \(48\times36\) measurement matrix has rank 35 and kernel exactly \(\mathbb R\,\mathrm{Id}\). A specified integer \(35\times35\) minor is \(32768\), furnishing an exact rank certificate. The complete matrix and proof appear in [Source-calibrated constitutive tomography](../research/source-tomography.md).

### Nine mixed profiles

The twelve simple profiles can be grouped into three sets of four, with four linearly independent covectors in each set. Within a group, let the jets be \(P_1,P_2,P_3,P_4\). Replace four experiments by three:

$$P_1+P_4,\qquad P_2+P_4,\qquad P_3+P_4.$$

Why is no constitutive information lost? Apply the measurements to a possible difference between two material maps, and call the four original responses \(J_i\). If the three mixed responses vanish, then

$$J_1=J_2=J_3=-J_4.$$

Each original response obeys \(k_i\wedge J_i=0\). Hence the common three-form is annihilated by wedging with all four independent covectors. It must be zero. Thus the mixed measurements have exactly the same kernel as the original four.

Applying this argument to the three groups gives nine closed jets and retains rank 35. A \(35\times35\) minor of their \(36\times36\) matrix is \(131072\).

$$\boxed{\text{Nine general closed nodal jets are sufficient and minimal.}}$$

The construction is especially revealing: superposition changes the information carried by one experiment. Each simple profile has a known direction-dependent constraint; appropriately mixing different directions removes that constraint from the combined readout.

## 7.5 The fewest experiments need not give the best accuracy

Use the observer's Euclidean component norm and Frobenius matrix norm. Normalize field amplitudes and spacetime derivative scales before comparing matrices. The following numbers use exactly the profiles and weights in the companion note.

| Design | Number of profiles | Rank | Smallest nonzero singular value | Quotient condition number |
|---|---:|---:|---:|---:|
| Original axial null profiles | 12 | 34 | 1.082392 | 2.613126 on the 34-dimensional quotient |
| Minimal separable sourced design | 12 | 35 | 0.316731 | 8.938922 |
| Minimal mixed design | 9 | 35 | 0.177698 | 27.483629 |
| Symmetric sourced design below | 15 | 35 | 1.082392 | 2.871000 |

The stable fifteen-profile design keeps all twelve null profiles and adds one longitudinal electric profile along each coordinate axis. Give each added squared residual a common weight \(w\). Within this one-parameter family, the best condition number occurs at

$$w=2\sqrt2.$$

The exact extremal positive eigenvalues of the Gram matrix are

$$\lambda_{\min}^+=4-2\sqrt2,\qquad
\lambda_{\max}=4+4\sqrt2,$$

so

$$\boxed{\kappa=\sqrt{4+3\sqrt2}\simeq2.87099995.}$$

For the realized fifteen-profile design just specified, if the field jets are known exactly and the normalized current data have error \(n\), least squares on the trace-free subspace gives the sharp bound

$$\boxed{\|\widehat K-\overline K\|_F
\leq\frac{\|n\|_2}{\sqrt{4-2\sqrt2}}
\simeq0.923880\,\|n\|_2.}$$

These condition numbers are observer- and normalization-dependent. Weighting also changes the noise norm. The result is an exact statement about this family of measurement maps, not a proof of global experimental optimality under a fixed energy, bandwidth or acquisition-time budget.

### Imperfect nodes and imperfect derivatives

Let \(A\) be the actual measurement map on trace-free matrices, \(s=\sigma_{\min}(A)>0\), and \(\widehat A=A+E\) its measured approximation, with \(\|E\|\leq\epsilon<s\). Define

$$B_Kv=\sum_\mu dx^\mu\wedge(\partial_\mu K)v,\qquad
\delta_0=\left(\sum_r w_r\|\mathcal F_r(x_0)\|^2\right)^{1/2}.$$

The quantity \(\delta_0\) measures failure to hit the nodes. If \(M=\|B_K\|\), then

$$\boxed{\|\widehat K-\overline K\|_F
\leq\frac{\|n\|+M\delta_0+\epsilon\|\overline K\|_F}{s-\epsilon}.}$$

The three terms have separate meanings: current error, residual field multiplied by material variation, and error in the measured field derivatives. Without a bound on material variation, an approximate node has no uniform guarantee. The fit is explicitly restricted to trace-free matrices; measurement noise must not create artificial evidence for an observable axion value.

The [stability note](../research/nodal-stability-and-axion-gradient.md) derives this estimate and bounds \(\epsilon\) in terms of the individual field-derivative errors.

## 7.6 A physical distinction: an instantaneous node and a phasor node

At a zero crossing, a real field can satisfy \(\mathcal F(x_0)=0\) while \(\partial_t\mathcal F(x_0)\ne0\). Those time derivatives are part of the information used above.

By contrast, for a single-frequency complex field,

$$\mathcal F(x,t)=\widehat{\mathcal F}(x)e^{-i\omega t},$$

a zero of the entire phasor \(\widehat{\mathcal F}(x_0)=0\) also gives a zero time derivative there. Only spatial jets remain. The full space of closed spatial jets then yields rank 31, even with arbitrarily many such local profiles. Its invisible constitutive matrices are exactly

$$\boxed{K=\begin{pmatrix}aI_3&0\\C&dI_3\end{pmatrix},\qquad C^T=-C.}$$

There are five free parameters: \(a,d\), and the three entries of the skew matrix \(C\). This contains the scalar identity ambiguity and four additional directions.

The proof uses \(\nabla\times e=0\) and \(\nabla\cdot b=0\) at a spatial-only closed jet. A scalar multiple of \(e\) remains curl-free; the divergence of \(Ce\) vanishes because a skew matrix contracts to zero with the symmetric derivative of a curl-free field. The companion note proves that these exhaust the kernel.

This rank-31 statement concerns the unrestricted 36-parameter law. For the narrower class of wedge-self-adjoint, or skewon-free, laws, intersecting the displayed kernel with that class leaves only \(a=d\) and \(C=0\): the scalar identity. Additional material structure can therefore change what spatial-only data determine. Wedge self-adjointness is defined in section 7.8 and should not be identified automatically with ordinary port reciprocity.

Consequently, the nine- and fifteen-profile protocols concern time-resolved jets for an instantaneous constitutive law. A dispersive frequency-domain model needs its own identifiability analysis.

## 7.7 Use a nonzero field to reveal the missing gradient

The very operation that removed material gradients also removed the gradient of the axion coefficient. Restore a nonzero field and substitute

$$K=\overline K+a\,\mathrm{Id}.$$

Since \(d\mathcal F=0\),

$$\mathcal J=d(\overline K\mathcal F)+da\wedge\mathcal F.$$

After accounting for the recovered trace-free response, define

$$r=\mathcal J-d(\overline K\mathcal F),\qquad p=da.$$

Then

$$\boxed{r=p\wedge\mathcal F.}$$

The unknown \(p\) has four components: one temporal and three spatial derivatives. Can one field configuration determine all four?

In our component convention the map \(p\mapsto p\wedge\mathcal F\) is

$$M_{\mathcal F}=\begin{pmatrix}0&b^T\\b&[e]_\times\end{pmatrix},$$

where \([e]_\times v=e\times v\). Its determinant is

$$\det M_{\mathcal F}=-(e\cdot b)^2.$$

Therefore

$$\boxed{p\text{ is uniquely recoverable from }r
\iff\mathcal F\wedge\mathcal F\ne0
\iff\mathbf E\cdot\mathbf B\ne0.}$$

This gives the pseudoscalar electromagnetic invariant an operational meaning: it decides whether one electromagnetic configuration can sense every component of a local constitutive axion gradient.

There is a simple geometric explanation. A nonzero simple two-form has the form \(\mathcal F=u\wedge v\). Every covector in the plane spanned by \(u,v\) obeys \(p\wedge\mathcal F=0\), leaving two blind gradient directions. In four dimensions, \(\mathcal F\wedge\mathcal F\ne0\) is precisely the condition that the two-form is nondegenerate and has no such wedge kernel.

This is stronger than the condition that the Clifford bivector have an inverse. A pure electric field has nonzero Clifford square, yet its associated two-form is simple and cannot recover all four components of \(p\). The inverse must match the operator that the measurement actually supplies.

### Which field gives the most balanced sensitivity?

Let

$$U=\|e\|^2+\|b\|^2,\qquad q=e\cdot b.$$

The four squared singular values are

$$\boxed{\lambda_\pm=\frac{U\pm\sqrt{U^2-4q^2}}2,\qquad
\text{each with multiplicity two}.}$$

At fixed \(U\), the best-conditioned choice has parallel or antiparallel electric and magnetic fields with equal normalized magnitudes:

$$\mathbf E\parallel\mathbf B,\qquad |\mathbf E|=c|\mathbf B|.$$

Then every singular value equals \(\sqrt{U/2}\), and the condition number is exactly one. A plane radiation field has \(\mathbf E\cdot\mathbf B=0\), so one such field cannot recover the entire gradient. A mixed electric-magnetic configuration can supply information that one radiation profile misses.

Computing \(r\) requires derivatives of \(\overline K\), as well as its value. Thus this second stage needs nearby constitutive data or a separate derivative estimate. One nodal point measurement does not provide that information automatically.

### From a gradient to a coefficient

If an actual rank-35 nodal design is available at every point of a connected region and the extra field has \(\mathcal F\wedge\mathcal F\ne0\) everywhere, the complete constitutive law is determined up to a single additive constant multiplying \(\mathrm{Id}\). Indeed, any two laws agreeing with the nodal data differ by \(a(x)\mathrm{Id}\); agreeing with the extra data gives \(da\wedge\mathcal F=0\), hence \(da=0\).

Constructively, integrate \(p\) from a reference point. On a simply connected patch, the consistency condition is \(dp=0\); globally, all loop integrals must also vanish. Failure of these tests in measured data diagnoses noise, calibration error or failure of the scalar-coefficient model. A reference value fixes the remaining constant.

Here "throughout a region" means locally centered, repeatable preparations as the point is varied. Nine fixed fields cannot all vanish at every point while retaining nonzero derivatives. This is not a ten-illumination global experiment.

The constant bulk axion ambiguity and sensitivity to differences at interfaces are established physics; Obukhov and Hehl [1] give an explicit interface measurement analysis. Our contribution here is the finite local data construction and its elementary rank and conditioning account; publication priority for those particular constructions remains open.

## 7.8 Can boundary illumination supply these data?

The algebra must be assembled from **actual measured jets**, with its rank and smallest singular value checked after acquisition. A convenient hypothetical field profile is not automatically a solution generated inside an unknown medium by an accessible source.

Local compatibility is easy to show. Write \(f=k\wedge a_1\), with \(a_1\) a constant one-form, and choose

$$A=\tfrac12s^2a_1,\qquad \mathcal F=dA=s f.$$

A smooth cutoff of the potential, equal to one near \(x_0\), preserves the desired local jet while keeping \(d\mathcal F=0\). The mathematically compatible impressed source \(\mathcal J=d(K\mathcal F)\) is automatically conserved, since \(d\mathcal J=0\), distributionally when the coefficients are only continuously differentiable. This establishes compatible local sources. Their required values depend on the unknown material; it does not prove that a prescribed collection of boundary drives realizes the design.

There is also a genuine boundary nonuniqueness. If an orientation-preserving diffeomorphism \(\phi\) equals the identity in a boundary collar, define

$$\widetilde K=\phi^*\circ K\circ(\phi^{-1})^*.$$

Pullback maps solutions into solutions and preserves their boundary traces. Arbitrary anisotropic constitutive laws can therefore differ in the interior while having the same source-free boundary data. For a causal experiment the transformation must also preserve the specified time and initial-data protocol; a time-preserving spatial diffeomorphism with zero initial fields provides such an example. Fixed, calibrated interior source positions and field-coordinate measurements generally do not share this symmetry.

An exact identity explains how boundary and interior information are connected. For \(\mathcal F_i=dA_i\), \(\mathcal H_i=K_i\mathcal F_i\), and \(d\mathcal H_i=\mathcal J_i\), define the wedge adjoint by

$$U\wedge KV=(K^\dagger U)\wedge V.$$

Then

$$d(A_1\wedge\mathcal H_2-A_2\wedge\mathcal H_1)
=\mathcal F_1\wedge(K_2-K_1^\dagger)\mathcal F_2
-A_1\wedge\mathcal J_2+A_2\wedge\mathcal J_1.$$

Integrating gives a spacetime Green identity. To expose the contrast \(K_2-K_1\) for a general material, the first field belongs to the adjoint medium. On a finite time interval, the initial and final caps belong to the boundary integral. Wedge self-adjointness is not automatically the same condition as ordinary port reciprocity.

The [boundary-versus-local-data note](../research/boundary-versus-local-data.md) gives the full proof, source and gauge terms, and literature comparison. Existing Maxwell inverse problems do reconstruct restricted constitutive tensors from internal data [2], while quantitative Runge theorems approximate suitable local solutions from the boundary under specified material and geometric assumptions [3]. Those theorems do not establish unrestricted control of the jets used here, and boundary diffeomorphism ambiguities must be retained [4].

## 7.9 What have these manipulations taught us?

The product rule suggests a way to separate a material from its gradients. The kernel tells us which coefficient the chosen experiment cannot see. The exterior product explains why a simple profile loses one current component, while superposition can restore it. Finally, squaring the field's exterior part exposes the criterion for recovering the remaining coefficient gradient.

These are transferable methods. Given a new response law, one can ask which background values cancel nuisance terms, which grades carry independent data, which invariants control inversion, and which ambiguities survive even perfect measurements. The result can be a reconstruction, an error bound, or a proof that a proposed measurement cannot answer the question.

### Exercises

1. Show directly that \(k\wedge:\Lambda^2\to\Lambda^3\) has rank three for every nonzero covector \(k\). Explain why no metric is required for this statement.
2. Verify the three-for-four mixing argument. Where is linearity of the constitutive response used?
3. For \(e=(E,0,0)\), \(b=0\), find all gradients \(p\) invisible to \(p\wedge\mathcal F\). Repeat for \(b=(B,0,0)\) with \(EB\ne0\).
4. Derive the singular values of \(M_{\mathcal F}\) when \(e\) and \(b\) are parallel. Why do equal normalized magnitudes minimize the worst-case error at fixed \(U\)?
5. Let a material vary on a short spatial scale. Use the imperfect-node error bound to explain why a small residual field alone is insufficient to certify an accurate reconstruction.
6. Show that \(\widehat{\mathcal F}=0\) at a fixed-frequency phasor node removes the time-derivative information. Verify the five-dimensional invisible family in section 7.6.
7. Suppose reconstructed gradient data have nonzero integral around a small closed loop. Which exact hypothesis of the scalar axion model has failed?

## Sources and status

1. Yu. N. Obukhov and F. W. Hehl, [Measuring a piecewise constant axion field in classical electrodynamics](https://arxiv.org/abs/physics/0504172), Physics Letters A 341, 357–365 (2005). Established bulk and interface axion distinction.
2. C. Guo and G. Bal, [Reconstruction of complex-valued tensors in the Maxwell system from knowledge of internal magnetic fields](https://arxiv.org/abs/1308.5872) (2013), hypotheses 2.1–2.2 and theorem 2.4. A different, restricted time-harmonic inverse problem, with internal magnetic fields and a loss of two derivatives.
3. V. Pohjola, [On quantitative Runge approximation for the time harmonic Maxwell equations](https://arxiv.org/abs/2105.15058), theorem 1.1. Symmetric positive definite Lipschitz permittivity/permeability, a well-posed frequency, and explicit approximation-cost estimates.
4. S. Holman and V. Torega, [Boundary Recovery of Anisotropic Electromagnetic Parameters for the Time Harmonic Maxwell's Equations](https://arxiv.org/abs/2303.06688) (2023). Boundary reconstruction and its diffeomorphism nonuniqueness.
5. F. W. Hehl, Y. Itin and Yu. N. Obukhov, [On Kottler's path: origin and evolution of the premetric program in gravity and in electrodynamics](https://arxiv.org/abs/1607.06159), especially section 9.4. The material decomposition and ordinary electromagnetic reciprocity require distinct symmetry statements.

The finite matrices, integer rank certificates, exact fifteen-profile Gram polynomial, nodal-noise estimate and axion-gradient calculations have received separate model derivation checks and reproducible symbolic/numerical verification. This is not external peer review or a priority determination. The scripts certify the stated local algebra; they do not certify an experimental apparatus or a general boundary inverse theorem.
