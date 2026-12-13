# 6. What can light reveal about spacetime?

**Optional application study: light, scale and geometry.** Start with §§6.1–6.5 for the conceptual role of invariance. The energy and constitutive classifications are advanced branches. The five-chapter core closes with the [field laboratory](field-laboratory.md); this study is selected through the [concept map](../CONCEPT_MAP.md).

Can we learn the whole geometry of spacetime by sending light through it? If we could control every incident waveform and polarization and measure the complete outgoing electromagnetic field, what would remain unknown?

The answer separates three kinds of information: the information contained in Maxwell propagation, the information supplied by clocks and geometric transport, and the information supplied by gravitational dynamics. Following that distinction takes us from one elementary scaling calculation to an inverse problem and an energy-condition rigidity theorem.

The entrance to this chapter needs the geometric product and duality from the earlier chapters. Sections 6.6 onward develop the advanced consequences. The associated research notes give complete hypotheses and further proofs.

## 6.1 Changing scale is a different operation from rotating

A rotor changes directions while preserving inner products. Consider instead a local rescaling of the metric:

$$\widetilde g_{\mu\nu}(x)=\Omega(x)^2g_{\mu\nu}(x),\qquad \Omega(x)>0.$$

The metric specifies intervals through \(ds^2=g_{\mu\nu}dx^\mu dx^\nu\). Multiplying it by a positive factor preserves which intervals are null, timelike or spacelike, while changing nonzero lengths and proper times. This is a conformal, or Weyl, rescaling. It changes a prescribed geometry; it is not a coordinate transformation.

The change can vary from point to point. A sufficiently general nonconstant factor can turn a flat metric into a curved one without changing its light cones.

Our question is therefore concrete: which terms in Maxwell's equations notice \(\Omega\)?

## 6.2 Isolate the operation in which the metric enters

In the preceding chapters the electromagnetic field was represented by a Clifford bivector. For this comparison it helps to retain the corresponding **covariant two-form**

$$\mathcal F=\frac12 F_{\mu\nu}\,dx^\mu\wedge dx^\nu.$$

A two-form assigns flux to an oriented area. This uses the same exterior-product geometry already contained in geometric algebra. Its components with both indices down will be held fixed when the metric changes. Its raised components and its orthonormal-frame components will generally change.

Two operations describe vacuum electromagnetism:

- \(d\), the exterior derivative, takes an antisymmetric derivative without using a metric.
- \(\star_g\), the Hodge dual, uses the metric and orientation to associate complementary oriented plane elements.

On two-forms in four-dimensional Lorentzian spacetime, \(\star_g^2=-1\). In an oriented Clifford representation this is the duality operation associated with the pseudoscalar, with its sign fixed by the dual convention. Thus the geometric imaginary unit encountered earlier now carries the metric dependence that we want to inspect.

With a fixed vacuum admittance absorbed into the source normalization, Maxwell's equations are

$$\boxed{d\mathcal F=0,\qquad d(\star_g\mathcal F)=\mathcal J.}$$

Here \(\mathcal J\) is the electric-current three-form. Applying \(d\) again gives \(d\mathcal J=0\), the same charge conservation law found by grade separation in chapter 1.

This formulation has exposed a useful target for experimentation: change the metric and calculate what happens to its duality operator.

## 6.3 The four-dimensional cancellation

For a covariant \(p\)-form in \(n\) dimensions, the metric volume element supplies a factor \(\Omega^n\). Raising its \(p\) indices supplies \(\Omega^{-2p}\). Consequently

$$\boxed{\star_{\Omega^2g}\omega_p=\Omega^{n-2p}\star_g\omega_p.}$$

Electromagnetism has \(p=2\). In four spacetime dimensions,

$$n-2p=4-4=0,$$

and therefore

$$\boxed{\star_{\Omega^2g}\mathcal F=\star_g\mathcal F.}$$

No derivative of \(\Omega\) survives: the dual operator on two-forms is exactly the same pointwise operator. Hence

$$d\mathcal F=0,\quad d(\star_g\mathcal F)=\mathcal J
\quad\Longleftrightarrow\quad
d\mathcal F=0,\quad d(\star_{\Omega^2g}\mathcal F)=\mathcal J.$$

**Every solution two-form is shared by the two metrics.** This includes arbitrary waveforms and polarizations. It is an exact statement about the field equations, rather than a short-wavelength approximation.

The result also explains why the dimension matters. A field strength of degree \(p\) has this middle-degree cancellation in dimension \(n=2p\). It does not single out four dimensions for every conceivable field theory; it singles out four for the ordinary electromagnetic two-form.

This is established conformal invariance. Côté, Faraoni and Giusti [1] discuss its field and source weights in detail.

### What has been held fixed?

The two-form equality should not be translated into a claim that every observer measures the same amplitude. Corresponding unit timelike observers satisfy \(\widetilde u^a=\Omega^{-1}u^a\), and corresponding orthonormal frame vectors scale in the same way. In that frame,

$$\widetilde{\mathbf E}=\Omega^{-2}\mathbf E,\qquad
\widetilde{\mathbf B}=\Omega^{-2}\mathbf B,\qquad
\widetilde u_{\rm EM}=\Omega^{-4}u_{\rm EM}.$$

The same phase has a locally measured frequency scaled by \(\Omega^{-1}\). A fixed current three-form corresponds to \(\widetilde j^a=\Omega^{-4}j^a\). Keeping a differently normalized source or an interior clock fixed would define a different comparison.

## 6.4 Can a curved interior have exactly the same external electromagnetic response?

Yes, as a prescribed-background problem.

The electromagnetic fields are test fields: their gravitational backreaction is excluded from this comparison.

Start with Minkowski spacetime, whose flat metric is \(\eta\), and choose a smooth function \(\alpha\) supported entirely inside a bounded spacetime region. Set

$$\widetilde g=e^{2\alpha}\eta.$$

Outside that region, and in an open neighborhood of the measurement boundary, \(\alpha=0\), so the metrics and observer calibrations agree. Inside, the metric is generally curved.

Nevertheless, the Maxwell equations for the covariant two-form are identical everywhere. Any specified compatible initial condition, exterior current three-form and boundary illumination therefore leads to the same exterior field in both backgrounds, wherever the corresponding forward problem is uniquely solvable.

A definition that does not presume a particular well-posed boundary prescription is the **boundary trace relation**

$$\mathscr C_g=
\left\{\left(\iota^*\mathcal F,\iota^*\star_g\mathcal F\right):
d\mathcal F=d\star_g\mathcal F=0\right\},$$

with the same chosen initial or exterior admissibility conditions. Here \(\iota\) includes the measurement boundary into spacetime. Exact conformal invariance gives

$$\boxed{\mathscr C_{e^{2\alpha}g}=\mathscr C_g.}$$

Thus the ambiguity is infinite-dimensional: one smooth function of spacetime can be changed without changing this classical electromagnetic data. More frequencies or more accurate polarization measurements cannot reveal a parameter to which the complete forward operator is exactly insensitive.

This is not a construction of a physical cloak or of matter supporting the altered geometry. The next question is precisely whether such a geometry can satisfy additional physical laws.

## 6.5 What information does remain in light?

The characteristic covectors of vacuum Maxwell theory lie on the metric null cone. To see why, take the leading rapidly varying part of a field with phase \(S\), and write \(k=dS\). Its polarization bivector \(f_0\) obeys the principal-symbol equation

$$kf_0=0.$$

Multiplying by \(k\) gives \(k^2f_0=0\). A nonzero polarization therefore requires \(k^2=0\). In two-form language, \(k\wedge f_0=0\) gives \(f_0=k\wedge a\), and the other Maxwell constraint removes the longitudinal component. A null direction has the familiar two real transverse polarizations.

The complete local cone determines a Lorentzian quadratic form up to scale. An elementary proof uses a frame in which the reference cone is \(k=(1,n)\), \(|n|=1\). If another symmetric quadratic form \(q\) vanishes on all these covectors, then

$$q_{00}+2q_{0i}n_i+q_{ij}n_in_j=0.$$

Replacing \(n\) by \(-n\) makes \(q_{0i}=0\). A symmetric spatial quadratic form constant on the unit sphere is proportional to the identity, so \(q_{ij}=-q_{00}\delta_{ij}\). The two Lorentzian forms are proportional.

This establishes the local geometric content of the characteristic cone. It does not prove that an arbitrary boundary experiment can reconstruct every interior cone: that is an additional inverse problem.

### Why two curvature probes did not remove this ambiguity

Chapter 5 solved an algebraic problem: given \(F_1,F_2\) and their complete geometric transport responses

$$C_j=[D_\mu,D_\nu]F_j,$$

recover one curvature bivector \(K_{\mu\nu}\).

Those responses contain information that ordinary Maxwell propagation does not automatically supply. Forming the covariant derivatives requires a connection or an independently calibrated transport experiment. The connection changes under a conformal rescaling even when the solution two-form does not.

| Data supplied | What the calculation establishes |
|---|---|
| Complete local Maxwell characteristic cones | Conformal metric, with its scale undetermined |
| Complete Maxwell boundary trace relation in the comparison above | An exact conformal ambiguity remains |
| Full, calibrated bivector transport responses | The conditional curvature reconstruction of chapter 5 |
| Independent clocks, matter dynamics or gravitational assumptions | Potential information about the missing scale |

The distinction prevents us from treating an assumed measurement as a consequence of the equations being measured.

## 6.6 Can gravity exclude the electromagnetically invisible change?

Now pursue the geometric ambiguity as far as its physical consequences lead.

Keep the flat reference metric and write

$$\widetilde g=\Omega^2\eta,\qquad f=\Omega^{-1}.$$

Follow a straight Minkowski null line \(x(\lambda)\), with tangent \(k=dx/d\lambda\). Fix its affine normalization using the exterior inertial frame; for example take \(k^0=1\), with \(\lambda\) in length units. Along the line, primes denote \(d/d\lambda\).

For the curvature convention specified in the [proof note](../research/conformal-energy-rigidity.md), the conformal Ricci formula simplifies under null contraction to

$$\boxed{\widetilde R_{ab}k^ak^b=2\frac{f''}{f}.}$$

This substitution is revealing. In terms of \(\alpha=\log\Omega\), the expression is \(-2\alpha''+2(\alpha')^2\). Replacing \(\alpha\) by \(f=e^{-\alpha}\) turns it into a simple convexity condition.

Suppose the Einstein equation holds:

$$\widetilde G_{ab}+\Lambda\widetilde g_{ab}
=\varkappa\widetilde T_{ab},\qquad
\varkappa=\frac{8\pi G}{c^4}.$$

Null contraction removes the trace term and the cosmological constant. If the total matter satisfies the null energy condition, \(\widetilde T_{ab}k^ak^b\ge0\), then \(f''\ge0\).

But \(f=1\) before and after the compact perturbation. A convex function with those constant exterior values must be identically one. Therefore a nontrivial compact conformal deformation cannot meet this energy condition along every null direction.

The broad rigidity mechanism is established; Folkestad and Hernández-Cuenca [2] prove substantially more general versions. Here the elementary reduction shows exactly how an additional physical assumption constrains information missing from Maxwell propagation.

## 6.7 Averaging produces a stronger exact identity

The preceding condition was pointwise. What if negative null energy is allowed locally, provided its complete-ray average is nonnegative?

The same line remains a null geodesic for \(\widetilde g\), but its physical affine parameter changes:

$$d\widetilde\lambda=f^{-2}d\lambda,\qquad
\widetilde k=f^2k.$$

This change of weighting is essential. Using the flat affine tangent in an averaged energy condition for the new metric would give the wrong answer.

Define the averaged null curvature

$$\mathcal I_R[\gamma]=
\int_{-\infty}^{\infty}
\widetilde R_{ab}\widetilde k^a\widetilde k^b\,d\widetilde\lambda.$$

Substituting the two preceding identities gives

$$\mathcal I_R=2\int f f''\,d\lambda
=2[ff']_{-\infty}^{\infty}-2\int(f')^2d\lambda.$$

The boundary term vanishes for the compact perturbation. Hence

$$\boxed{\mathcal I_R[\gamma]=-2\int(f')^2\,d\lambda.}$$

The average is strictly negative on every line where the conformal factor actually varies. Rays that miss the perturbation have zero integral. At least one ray is affected by any nontrivial compact perturbation.

Using Einstein's equation converts this to the exact required averaged stress:

$$\boxed{\mathcal I_T[\gamma]
:=\int\widetilde T_{ab}\widetilde k^a\widetilde k^b\,d\widetilde\lambda
=-\frac{c^4}{4\pi G}\int(f')^2\,d\lambda.}$$

The smooth positive compact deformation leaves these null lines complete and achronal. Therefore it violates the averaged null energy condition, ANEC, on each affected line. This is a conditional result: ANEC is an extra restriction on the allowed source class, not a universal assertion about arbitrary quantum matter.

The negative-square averaged-curvature mechanism also has direct prior art, including Ishibashi, Maeda and Mefford [3]. The present value is its derivation and its explicit connection to the electromagnetic ambiguity.

## 6.8 How much negative average is required?

Assume a particular ray traverses the perturbation during a flat affine interval of length \(L\). Define its maximum inverse-scale contrast by

$$\delta=\max|f-1|=\max|\Omega^{-1}-1|.$$

If the maximum is reached a distance \(s\) from the entry point, Cauchy–Schwarz on the rising and falling parts gives

$$\int(f')^2d\lambda
\ge\frac{\delta^2}{s}+\frac{\delta^2}{L-s}
\ge\frac{4\delta^2}{L}.$$

Thus

$$\boxed{-\mathcal I_R\ge\frac{8\delta^2}{L},\qquad
-\mathcal I_T\ge\frac{c^4}{\pi G}\frac{\delta^2}{L}.}$$

The coefficient is sharp as an infimum. A symmetric triangular profile of \(f-1\) attains the derivative-energy bound in \(H^1\); positive smooth profiles can approach it, but a nontrivial smooth compact profile does not attain equality. This is why a smooth extremizer should not be claimed.

The inverse version is an information bound. If the allowed total averaged-energy deficit is at most \(\mathcal E\), meaning \(\mathcal I_T\ge-\mathcal E\), then

$$\boxed{\delta\le\sqrt{\frac{\varkappa L\mathcal E}{8}}.}$$

This constrains the hidden conformal scale using an energy assumption. It is not a finite-noise reconstruction theorem for optical measurements, and \(\mathcal I_T\) is a null contraction integrated along a ray, not the total energy in a spatial volume.

The flat reference and the exterior matching matter. For a general reference metric,

$$\mathcal I_R=
\int f^2R_{ab}k^ak^b\,d\lambda
+2[ff']_{\rm ends}-2\int(f')^2d\lambda.$$

Background curvature and boundary terms can support behavior excluded in the compact flat-reference case.

## 6.9 A second ambiguity: can a different constitutive law mimic all of vacuum electromagnetism?

The geometric question has a material counterpart. Let

$$\mathcal H=\Phi(x,\mathcal F),\qquad d\mathcal F=0,\quad d\mathcal H=0,$$

where \(\Phi\) is a \(C^1\) local law with no field derivatives. Suppose every local Minkowski vacuum field remains a solution. A direct polarization argument proves

$$\boxed{\Phi(x,\mathcal F)=C(x)+a\mathcal F+b\star_\eta\mathcal F,\qquad
dC=0,\quad a,b\ \hbox{constant}.}$$

The full solution family is exactly the vacuum family when \(b\ne0\). Requiring zero excitation at zero field removes \(C\).

This includes nonlinear candidates: preserving all vacuum fields forces their pointwise field dependence to become affine. The proof perturbs an arbitrary constant background by an exact plane wave, constrains the constitutive Jacobian using both transverse polarizations, and integrates the resulting field-space restrictions. Constant-background tests then force the two remaining coefficients to be spatially and temporally constant.

The physical ambiguity is explicit. Source-free field-strength equations do not determine an overall excitation normalization or a constant axion term. Calibrated sources, interfaces or additional excitation data change the information available.

### A finite and quantitative algebraic test

For a linear constitutive matrix \(K\), use six axial null directions and two transverse coordinate polarizations per direction. These twelve tests assemble a real \(48\times36\) matrix \(\mathscr C\). It has rank \(34\), with

$$\ker\mathscr C=\operatorname{span}_{\mathbb R}\{\mathrm{Id},\star_\eta\}.$$

With the precise observer-frame normalization in the [constitutive proof note](../research/constitutive-rigidity.md),

$$\boxed{\|\mathscr C(K)\|^2\ge
(4-2\sqrt2)\,
\operatorname{dist}_{F}\!\left(K,\operatorname{span}\{\mathrm{Id},\star_\eta\}\right)^2.}$$

The coefficient is optimal. The condition number on the observable 34-dimensional quotient is

$$\sqrt{4+2\sqrt2}\simeq2.6131.$$

These are local polarization and first-derivative tests, not a guarantee that twelve external illuminations recover an arbitrary medium. The proof, exact Gram spectrum and symbolic verification are in the companion note.

This classification is consistent with the broader local-cohomology theorem of Anco and The [4]. Once derivative-dependent response is permitted, adding \(dQ[\mathcal F]\) to \(\mathcal H\) leaves \(d\mathcal H\) unchanged because \(d^2=0\). That additional freedom identifies a natural next problem: determine which equivalence class a specified real measurement can recover, rather than demanding an unobservable parametrization.

## 6.10 What this experiment teaches

The mathematical operations have identified both inaccessible information and the assumptions that can constrain it.

First, conformal scaling cancels out of the duality operation on electromagnetic two-forms. That yields an exact propagation ambiguity. Second, writing the inverse conformal factor turns the gravitational null-curvature condition into convexity. Third, integrating with the correct affine weight converts the curvature change into a negative square. Finally, testing local constitutive maps against plane-wave polarizations classifies another set of undetectable changes.

None of these steps adds a new physical law to Maxwell theory. They expose which conclusions follow from Maxwell theory and which follow only after another law or measurement is supplied. That distinction is essential in inverse physics.

### Questions and experiments

1. Derive the Hodge scaling factor \(\Omega^{n-2p}\) from its index formula. For a two-form in five dimensions, which scale factor remains?
2. In a frame rescaled by \(\Omega\), derive the electric-field weight \(\Omega^{-2}\) and the measured energy-density weight \(\Omega^{-4}\).
3. Explain why a metric can have the same null cones everywhere and a different Ricci tensor.
4. Show that the two-probe theorem of chapter 5 assumes more data than the source-free Maxwell equation supplies.
5. Starting from \(\widetilde R_{kk}=2f''/f\), derive the averaged identity using both the affine tangent and affine measure. What incorrect expression results if only one is transformed?
6. Find the infimum of \(\int(f')^2\) at fixed width and peak contrast. Explain why its tent profile is not a smooth spacetime metric.
7. For the noncompact factor \(f(\lambda)=A+B\lambda\), examine which positivity, completeness and matching assumptions fail if one tries to evade the compact rigidity result.
8. Reproduce the exact constitutive rank and spectrum. Which information is lost if only one polarization is tested at each direction?
9. Research question: for a nonflat background with controlled \(R_{kk}\), what quantitative ambiguity in \(\Omega\) is compatible with a given averaged-energy budget?
10. Research question: which physically accessible measurements yield a stable inverse theorem after conformal, coordinate and constitutive ambiguities have been explicitly removed?

## Sources, proof packets and status

1. J. Côté, V. Faraoni and A. Giusti, [*Revisiting the conformal invariance of Maxwell's equations in curved spacetime*](https://arxiv.org/abs/1905.09968), General Relativity and Gravitation **51**, 117 (2019), DOI [10.1007/s10714-019-2599-x](https://doi.org/10.1007/s10714-019-2599-x).
2. Å. Folkestad and S. Hernández-Cuenca, [*Conformal Rigidity from Focusing*](https://arxiv.org/abs/2106.09037), Classical and Quantum Gravity **38**, 215005 (2021), DOI [10.1088/1361-6382/ac27ef](https://doi.org/10.1088/1361-6382/ac27ef).
3. A. Ishibashi, K. Maeda and E. Mefford, [*Achronal averaged null energy condition, weak cosmic censorship, and AdS/CFT duality*](https://doi.org/10.1103/PhysRevD.100.066008), Physical Review D **100**, 066008 (2019), especially Eq. (3.39).
4. S. C. Anco and D. The, [*Symmetries, conservation laws, and cohomology of Maxwell's equations using potentials*](https://arxiv.org/abs/math-ph/0501052), Acta Applicandae Mathematicae **89**, 1–52 (2005), Theorem III.1.

The conformal invariance, energy-condition rigidity and local-cohomology mechanisms are established. The exact finite-probe calculation and the contrast bounds are derived presentations whose publication priority has not been established. The [conformal proof packet](../research/conformal-energy-rigidity.md), [constitutive proof packet](../research/constitutive-rigidity.md) and [chapter 5 audit](../research/chapter5-audit-and-probe-design.md) state their assumptions and review status. Computational checks support the algebra; they do not replace the proofs or external peer review.
