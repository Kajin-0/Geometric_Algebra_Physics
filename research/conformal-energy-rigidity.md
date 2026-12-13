# Conformal electromagnetic invisibility and energy-condition rigidity

**Proof and scope audit — 2026-12-13.** This note supports chapter 6. The calculations below received a separate model derivation check within the project; that is not external peer review. The conformal invariance, qualitative null-curvature rigidity and negative-square averaged-curvature mechanism have established precedents. We derive their four-dimensional presentation explicitly. Publication priority for the additional contrast-versus-width and stability presentations remains unverified.

The physical question is: if classical electromagnetic propagation cannot distinguish two conformally related metrics, can a gravitational energy condition distinguish them?

## 1. Conventions and the experiment being compared

Use an oriented four-dimensional Lorentzian manifold, signature \(+---\), and \(x^0=ct\). The electromagnetic variable in this note is a **covariant two-form** \(F\). Under the metric identification it represents the same electromagnetic field as the bivector of the earlier chapters, but raising indices or choosing an orthonormal frame introduces metric dependence. Keeping the two-form fixed does not mean keeping every bivector component or every observer's measured field fixed.

Let \(\lambda_0>0\) be a fixed vacuum admittance. Write

$$H=\lambda_0 *_gF,\qquad dF=0,\qquad dH=\mathcal J,$$

where \(\mathcal J\) is the electric current three-form, satisfying \(d\mathcal J=0\). One can absorb \(\lambda_0\) into the normalization of \(\mathcal J\). There are no magnetic sources. Constitutive properties, topology, orientation, identification of points and boundary protocols are held fixed unless explicitly varied.

For curvature use

$$R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}
+\Gamma^a_{ce}\Gamma^e_{db}-\Gamma^a_{de}\Gamma^e_{cb},\qquad
R_{bd}=R^a{}_{bad}.$$

When an Einstein equation is imposed, its convention is

$$G_{ab}+\Lambda g_{ab}=\frac{8\pi G}{c^4}T_{ab}.$$

This convention makes null convergence, \(R_{ab}k^ak^b\ge0\), equivalent to the null energy condition under the Einstein equation. The curvature convention and Einstein sign must be changed together if a different convention is used.

## 2. Exact equivalence of the Maxwell boundary relation

Let

$$\widetilde g=\Omega^2g,\qquad \Omega>0.$$

For a covariant \(p\)-form on an \(n\)-dimensional manifold,

$$*_{\widetilde g}=\Omega^{n-2p}*_g.$$

This follows directly from the Hodge-star formula: the metric volume form contributes \(\Omega^n\), while the \(p\) inverse metrics contribute \(\Omega^{-2p}\). For \(n=4,p=2\), these factors cancel exactly:

$$\boxed{*_{\widetilde g}F=*_gF.}$$

Consequently \(dF=0\) and \(d(\lambda_0*_gF)=\mathcal J\) are the same equations for the two metrics when the two-form \(F\) and current three-form \(\mathcal J\) are identified. This statement includes arbitrary smooth wavelengths and waveforms. It does not use the geometric-optics approximation. See [1] for the conformal transformations of the field, current and associated equations.

To specify a boundary measurement without imposing too much boundary data, let \(\mathcal U\) be a common spacetime domain with a measurement boundary \(\mathcal B\) and inclusion \(\iota:\mathcal B\hookrightarrow\overline{\mathcal U}\). Fix an admissible source and initial-data prescription. Define the boundary relation

$$\mathscr C_g=
\left\{\left(\iota^*F,\iota^*H\right):
dF=0,\ dH=\mathcal J,\ H=\lambda_0*_gF,
\text{with the prescribed initial/source conditions}\right\}.$$

**Boundary equivalence proposition.** Under the preceding assumptions,

$$\boxed{\mathscr C_{\widetilde g}=\mathscr C_g.}$$

**Proof.** The set of interior solution two-forms is identical, and \(H\) is identical for each such solution. Their boundary pullbacks therefore agree. No boundary uniqueness theorem is needed for this equality of relations. If a selected well-posed experiment prescribes incoming boundary data and records outgoing data, its response map is likewise identical. The relation formulation does not assert that both traces can be prescribed independently.

For a literal comparison of external measurements, assume further that \(\Omega=1\) in a neighborhood of \(\mathcal B\), including the locations of sources and detectors. Then metric-dependent normalizations, boundary observers, clocks, field components and the incoming/outgoing splitting agree there. This hypothesis removes an otherwise separate measurement-calibration issue.

### What remains fixed, and what scales?

For the same covariant two-form and the same current three-form,

$$\widetilde F_{ab}=F_{ab},\qquad
\widetilde F^{ab}=\Omega^{-4}F^{ab},\qquad
\widetilde J^a=\Omega^{-4}J^a.$$

The last identity follows from \(\mathcal J=\iota_J\operatorname{vol}_g\), since \(\operatorname{vol}_{\widetilde g}=\Omega^4\operatorname{vol}_g\). If \(e_{\hat a}\) is an orthonormal tetrad, the corresponding tetrad is \(\widetilde e_{\hat a}=\Omega^{-1}e_{\hat a}\). Thus the measured electric and magnetic components scale as \(\Omega^{-2}\), and measured electromagnetic energy density as \(\Omega^{-4}\).

These observations prevent the overstatement that every electromagnetic observable everywhere is unchanged. The exact nonidentifiability concerns the specified field equations and boundary experiment. Interior massive clocks, charged-particle dynamics, material response, or separately calibrated transport provide additional information.

## 3. A curved interior with the same exterior Maxwell experiment

Take \(g=\eta\) on \(\mathbb R^{1,3}\), and choose

$$\alpha\in C_c^\infty(\mathbb R^4),\qquad
\Omega=e^\alpha,\qquad \widetilde g=e^{2\alpha}\eta.$$

The two metrics agree outside a compact spacetime set and have the same Maxwell boundary relation on a surrounding measurement boundary. A nontrivial choice of \(\alpha\) generally gives nonzero interior Ricci curvature. More strongly, the energy-condition argument below rules out a nontrivial compact conformal factor whose resulting metric is everywhere flat.

Because \(\Omega\) is smooth, positive and constant outside a compact set, it has finite positive upper and lower bounds. The conformal change preserves causal relations and unparameterized null geodesics. Every complete Minkowski null line remains complete after affine reparameterization and remains achronal. The altered geometry is not an event horizon, a coordinate relabeling, or a change in topology.

At this stage the metric is a prescribed background. The construction has not shown that a chosen matter model can produce it. The next sections determine what its total stress tensor would have to satisfy under Einstein gravity.

## 4. Null curvature reduces to one scalar second derivative

The conformal Ricci formula in dimension \(n\) is

$$\widetilde R_{ab}=R_{ab}-(n-2)\nabla_a\nabla_b\alpha
-g_{ab}\Box\alpha
+(n-2)\left(\nabla_a\alpha\nabla_b\alpha
-g_{ab}(\nabla\alpha)^2\right).$$

Let \(\gamma(\lambda)\) be a \(g\)-affinely parameterized null geodesic, \(k^a=dx^a/d\lambda\), and use a prime for \(d/d\lambda\) along that geodesic. Define

$$f=\Omega^{-1}=e^{-\alpha}.$$

Contracting with \(k^ak^b\) removes both terms proportional to \(g_{ab}\). Affine geodesic motion gives \(k^ak^b\nabla_a\nabla_b\alpha=\alpha''\), while

$$\frac{f''}{f}=-\alpha''+(\alpha')^2.$$

Therefore

$$\boxed{\widetilde R_{ab}k^ak^b=R_{ab}k^ak^b+(n-2)\frac{f''}{f}.}$$

This is the formula used as Eq. (3.1) of [2]. For Minkowski space in four dimensions it becomes

$$\boxed{\widetilde R_{kk}=2\frac{f''}{f}.}$$

The tangent \(k\) here is flat-affine, not generally affine for \(\widetilde g\). This distinction is harmless for the pointwise sign, but is essential for the averaged result.

### Pointwise rigidity

If \(\widetilde R_{kk}\ge0\), then \(f''\ge0\): the inverse conformal factor is convex along the line. For a compact perturbation \(f=1\) before and after the affected interval. Such a convex function must be constant. Since every spacetime point lies on a complete null line, null convergence everywhere forces \(f\equiv1\).

Thus a nontrivial compact conformal deformation of Minkowski violates null convergence somewhere. Under the Einstein equation it violates the NEC somewhere. This qualitative rigidity is established prior art: [2] proves substantially more general versions for complete backgrounds of zero null curvature, bounded conformal factors and appropriate asymptotic conditions.

## 5. Exact averaged null curvature and energy

The conformal affine parameter is fixed by

$$d\widetilde\lambda=\Omega^2d\lambda=f^{-2}d\lambda,
\qquad \widetilde k^a=\frac{dx^a}{d\widetilde\lambda}=f^2k^a.$$

The constant affine normalization is chosen so that the tangents agree in the unperturbed exterior. For numerical bounds one can further take \(k^0=1\) in the exterior Minkowski frame, so \(\lambda\) has units of length because \(x^0=ct\). A constant rescaling of the affine parameter rescales averaged null energy; comparisons must use the same exterior normalization. Equation (4.2) of [2] supplies the affine transformation law.

In four-dimensional Minkowski space,

$$\begin{aligned}
\mathcal I_R[\gamma]
&:=\int_{-\infty}^{\infty}
\widetilde R_{ab}\widetilde k^a\widetilde k^b\,d\widetilde\lambda\\
&=2\int_{-\infty}^{\infty}f f''\,d\lambda\\
&=2[ff']_{-\infty}^{\infty}-2\int_{-\infty}^{\infty}(f')^2d\lambda.
\end{aligned}$$

For compact modulation \(f'=0\) at both ends, yielding the exact identity

$$\boxed{\mathcal I_R[\gamma]=-2\int_{-\infty}^{\infty}(f')^2d\lambda\le0.}$$

The negative-square mechanism has direct prior art. Equation (3.39) of [3] gives the five-dimensional counterpart, \(-3\int (a')^2/a^4\,d\xi\), and the following text notes the corresponding even-dimensional behavior. Setting \(f=1/a\) identifies the integrand as \((f')^2\). The formula above is the four-dimensional version, not a new averaged-curvature principle. The \(O(\epsilon)\) term in that paper's particular application belongs to its additional background perturbation; the flat-reference identity derived here is exact.

Equality holds exactly when \(f\) is constant along that complete line, hence equal to one there. A perturbation can avoid some rays, and it can equal one on particular rays passing through its enclosing region. Those rays have zero integral. Every ray on which \(f\) actually varies has a strictly negative integral. A nontrivial compact bump necessarily has at least one such ray; any line through a point where \(f\ne1\) is affected.

Null contraction of the Einstein equation removes both its trace term and \(\Lambda\widetilde g_{ab}\), so

$$\boxed{\mathcal I_T[\gamma]
:=\int\widetilde T_{ab}\widetilde k^a\widetilde k^b\,d\widetilde\lambda
=-\frac{c^4}{4\pi G}\int(f')^2d\lambda.}$$

This violates ANEC on each affected complete achronal null geodesic. ANEC is an additional hypothesis, not a universal theorem being assumed here about arbitrary quantum matter. The formula gives the averaged total stress required by the prescribed metric if the Einstein equation holds.

### General-background version

For a general reference metric, the same calculation gives

$$\boxed{\int\widetilde R_{\widetilde k\widetilde k}\,d\widetilde\lambda
=\int f^2R_{kk}\,d\lambda
+(n-2)[ff']_{\rm ends}-(n-2)\int(f')^2d\lambda.}$$

Background null curvature or a nonzero boundary term can change the conclusion. It is incorrect to extend the strict negative-integral statement to arbitrary reference geometries or asymptotics without retaining these terms.

## 6. A sharp contrast-versus-width bound

Suppose along one exterior-normalized Minkowski null line the modulation lies in \([a,b]\), with \(L=b-a>0\), and \(f(a)=f(b)=1\). Let

$$\delta=\max_{[a,b]}|f-1|.$$

If \(\delta>0\), choose an interior extremum \(\lambda_0\) at which this maximum is attained. Cauchy–Schwarz on each side gives

$$\int_a^{\lambda_0}(f')^2d\lambda\ge\frac{\delta^2}{\lambda_0-a},
\qquad
\int_{\lambda_0}^b(f')^2d\lambda\ge\frac{\delta^2}{b-\lambda_0}.$$

Adding and minimizing over the extremum's location yields

$$\boxed{\int_a^b(f')^2d\lambda\ge\frac{4\delta^2}{L}.}$$

Together with the exact averaged identity, this gives

$$\boxed{\mathcal I_R[\gamma]\le-\frac{8\delta^2}{L},
\qquad
\mathcal I_T[\gamma]\le-\frac{c^4}{\pi G}\frac{\delta^2}{L}.}$$

The contrast is that of \(f=1/\Omega\), not \(\Omega\) or a curvature scalar. The width is a reference-affine width, not an arbitrary coordinate length or proper length of a null segment.

### Stability with an allowed averaged-energy deficit

Let \(\varkappa=8\pi G/c^4\). If the permitted source class satisfies the relaxed condition

$$\mathcal I_T[\gamma]\ge-\mathcal E,\qquad \mathcal E\ge0,$$

then the preceding bound implies

$$\boxed{\delta\le\sqrt{\frac{\varkappa L\mathcal E}{8}}.}$$

Exact ANEC corresponds to \(\mathcal E=0\) and eliminates the conformal contrast along that ray. A small allowed deficit permits at most a square-root-sized contrast at fixed width and affine normalization. This is a conditional stability estimate inside the conformal ambiguity class, not a reconstruction or noise-stability theorem for the complete Maxwell inverse problem. The lower bound on total averaged stress is additional physical information, not something determined by the identical optical data.

### Sharpness and regularity

The coefficient four in the derivative-energy bound is optimal in \(H^1\). Equality is attained by the centered tent

$$f(\lambda)=1\pm\delta\left(1-\frac{2|\lambda-(a+b)/2|}{L}\right)
\quad(a\le\lambda\le b),$$

continued as one outside the interval. The plus choice is positive for every \(\delta\ge0\); the minus choice requires \(\delta<1\). The tent is not a smooth metric profile. Smooth positive profiles supported inside the interval can approach its derivative energy and preserve the prescribed maximum, so the same value is a sharp infimum in the smooth class. A nontrivial smooth compact profile cannot attain equality, because equality in both Cauchy–Schwarz steps requires incompatible nonzero constant slopes on the two halves.

The standard Dirichlet Poincare inequality also gives

$$\int_a^b(f')^2d\lambda\ge\frac{\pi^2}{L^2}\int_a^b(f-1)^2d\lambda,$$

and hence

$$\boxed{-\mathcal I_R[\gamma]\ge
\frac{2\pi^2}{L^2}\int_a^b(f-1)^2d\lambda.}$$

Its \(H_0^1\) extremal profile is a sine. Again the coefficient is a sharp infimum, rather than an attained equality, when the whole profile must extend smoothly as one outside the interval. These bounds quantify an established rigidity mechanism; their elementary derivation is not evidence of new publication priority.

## 7. What the result does and does not establish

1. **Maxwell test fields on prescribed metrics:** the specified boundary experiment cannot distinguish the conformal bump. Both electric and magnetic field data, polarization and arbitrary waveforms are included in the differential-form equivalence.
2. **Adding Einstein gravity with an arbitrary source:** the geometry requires the total stress given by its Einstein tensor, and its averaged null contraction is negative on every affected line. This does not supply a physical matter model that realizes the source.
3. **Adding ANEC, the exterior matching and completeness:** nontrivial compact conformal bumps are excluded. The extra restriction comes from gravity and the energy condition, not from Maxwell propagation.

Probe fields are treated as test fields. Their backreaction is not included in the identical-background experiment. A finite-amplitude self-consistent Einstein–Maxwell experiment is a different inverse problem; the same metric and same field need not solve that coupled system. Classical Maxwell stress itself satisfies the NEC and therefore cannot alone support the nontrivial compact bump under these assumptions.

Nor does this imply that every physically different metric invisible to some Maxwell experiment is conformally related to Minkowski. Establishing the full ambiguity of a specified inverse problem requires its own assumptions on accessible boundary data, domains, topology and coordinate gauge.

The two-probe algebraic result in chapter 5 is compatible with this limitation. It assumes access to the full transport response \([\nabla_\mu,\nabla_\nu]F\). Maxwell boundary propagation supplies the contracted Maxwell equations, not an independent measurement of all covariant second derivatives. The connection and those derivatives change with the conformal metric even when the solution two-form is unchanged.

## 8. Literature and audit status

**[1]** Jeremy Côté, Valerio Faraoni and Andrea Giusti, *Revisiting the conformal invariance of Maxwell's equations in curved spacetime*, General Relativity and Gravitation **51**, 117 (2019). [arXiv:1905.09968](https://arxiv.org/abs/1905.09968); [primary PDF](https://arxiv.org/pdf/1905.09968); [DOI:10.1007/s10714-019-2599-x](https://doi.org/10.1007/s10714-019-2599-x). The paper explicitly treats the current and distinguishes metric Weyl rescalings from coordinate transformations of flat conformal symmetry.

**[2]** Åsmund Folkestad and Sergio Hernández-Cuenca, *Conformal Rigidity from Focusing*, Classical and Quantum Gravity **38**, 215005 (2021). [arXiv:2106.09037](https://arxiv.org/abs/2106.09037); [primary PDF](https://arxiv.org/pdf/2106.09037); [DOI:10.1088/1361-6382/ac27ef](https://doi.org/10.1088/1361-6382/ac27ef). Equation (3.1) gives the inverse-conformal-factor null-curvature relation; Eq. (4.2) gives affine reparameterization. Theorems 1–2 prove general bounded-factor rigidity and Theorems 4–5 treat asymptotic applications.

**[3]** Akihiro Ishibashi, Kengo Maeda and Eric Mefford, *Achronal averaged null energy condition, weak cosmic censorship, and AdS/CFT duality*, Physical Review D **100**, 066008 (2019). [DOI:10.1103/PhysRevD.100.066008](https://doi.org/10.1103/PhysRevD.100.066008); [primary PDF](https://inspirehep.net/files/f7b94386ef9e8c4e0edfad055aafbb4d). Equations (3.37)–(3.39) display the negative-square averaged-curvature calculation in five dimensions; the adjacent text explicitly connects it to the even-dimensional case. The stress-energy expectation value of the boundary field theory in that paper must not be confused with the classical Einstein source of its prescribed boundary metric. Our conversion from curvature to total stress is separately conditioned on the Einstein equation.

The relevant portions of all three primary PDFs were read during this derivation audit. The four-dimensional averaged identity follows from the established transformation mechanism and integration by parts. The contrast, stability and Poincare bounds follow from standard one-dimensional inequalities. The present check verified algebra, signs, affine weights, equality conditions and physical scope. It is not an exhaustive prior-art review, a numerical validation, or external peer review. No S5/S6 originality claim is made for these results.
