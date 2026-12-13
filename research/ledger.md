# Research ledger

## Status — 2026-12-13

**First edition v1.0.0 is complete; the completion campaign is closed.**
The five-chapter core, reader entrance, convention reference, closing
capstone and all thirty worked solutions meet the finite endpoint in
[BOOK_PLAN.md](../BOOK_PLAN.md). The [assembled edition](../edition/README.md)
collects the reviewed course and documents its reproducible PDF build.

The full-core audit, mathematical-content comparison, navigation and visual
checks are complete. E7 below records their scope and the final reading
copy. The discovery sequence remains paused after eleven checkpoints;
earlier next-experiment directions are parked. A future erratum or new
edition must have a concrete purpose rather than extending this campaign.

This is a research notebook supporting a textbook, not a claim of publication priority. Eleven checkpoints have been consolidated. The latest checkpoint extends the sixth-jump variance certificate to a full positive resonance moment hierarchy: sharp finite derivative orders, an exterior-volume count certificate, finite-time model reduction, robust spectral localization and response envelopes. A passive unbounded lognormal continuum supplies an all-derivatives counterexample even from rest. Four scripts check the exact algebra and high-precision examples; separate model cross-audits checked the principal proofs. Common damping, scalar nongyroscopic response, positive strengths, control constraints, initial-state scope and data norms are explicit. Earlier unreviewed results retain their stated status. No numerical claims from earlier chat messages are relied on unless rerun here.

The undergraduate/graduate reading level is an entry point, not a limit on
reasoning depth. The first edition now has a fixed scope. Advanced results
remain available through optional studies and complete proof notes.

## Editorial consolidation E1

The project is organized around physical questions and geometric operations,
using chapters 1–5 as the core. [CONCEPT_MAP.md](../CONCEPT_MAP.md) assigns
all GA01–GA60 entries to a core lesson, optional extension or application.
Existing chapter numbers 6–11 remain stable source identifiers; they are
no longer the default required continuation.

The consolidation adds [Reading the field](../text/00-reading-map.md), a
conceptual entrance clarifying observer splits, simple/null/invertible
fields, bilinear versus Hermitian products, and different meanings of
energy velocity. The closing [field laboratory](../text/field-laboratory.md)
reuses two counterpropagating waves to connect Maxwell constraints,
invariants, rest frames, modulation and local frames. A passive Debye coda
extracts the material-state lesson without requiring reconstruction theory.

Two independent editorial reviews identified the main prerequisite gaps:
the explicit Maxwell grade expansion, elementary bivector examples, the
observer split, bilinear versus Hermitian products, and rotor half-angles.
These are the priority of the next core-development pass.
The capstone's physics and scope received a separate internal audit;
root reproduction reduced all 15 checked symbolic identities exactly to
zero. The commands and outputs are recorded in
[verification-editorial-20261213.txt](verification-editorial-20261213.txt).
The active-rotation example explicitly retains its magnetic Maxwell
residual; it is not represented as an ordinary electric current alone.

This is an editorial consolidation, not GA61 or a new novelty claim.
Structural organization and a worked capstone are complete. The chapter
expansions, 30 core exercise solutions and assembled first edition remain
unfinished, with three bounded completion passes in BOOK_PLAN.md.

## Editorial development E2 — chapter 1

[One field, one equation](../text/01-one-field.md) is now a developed
teaching draft. It introduces the geometric product through two explicit
Euclidean calculations, builds the observer's relative algebra inside
spacetime, and derives all four Maxwell equations with SI source factors.
Spacetime grades and observer-relative grades are labeled separately.
A general bivector is not assumed to be a single simple plane.

The repeated-derivative argument includes the symmetry cancellation in
\(\partial^2=\Box\), the continuity equation, and both sourced component
wave equations. The central example checks an arbitrary transverse
traveling profile in components and through the null factorization
\(F_0=E_0\gamma_1(\gamma_0+\gamma_3)\). The left multiplication order is
explained. A locally uniform electric field and a longitudinal traveling
profile supply two contrasts; the latter has nonzero conserved sources
even though its component wave equation is homogeneous.

The [convention sheet](../text/conventions.md) fixes signature, reciprocal
basis, pseudoscalar, reversion, relative grades, source normalization,
SI units and the wave-operator sign. The
[six worked solutions](../text/solutions/01-one-field-solutions.md) cover
prediction, derivation, translation, counterexample, assumption check and
transfer. They explicitly retain the distinction between a vector electric
source and a trivector Maxwell residual, and the nonvarying-profile
exception to polarization constraints.

The mathematical checks are reproducible in
[check_chapter1_core.py](check_chapter1_core.py); execution and review
evidence is recorded in
[verification-chapter1-20261213.txt](verification-chapter1-20261213.txt).
The root reproduction passed 12 groups and 125 exact multivector
identities, checking all 16 Clifford coefficients in each equality.
The arbitrary-direction wave check is a symbolic residual identity, with
unit and transverse constraints explicit; no directions are sampled.
Separate internal reviews cover the signs and the teaching sequence.
These checks are internal mathematical validation, not external peer
review or experimental evidence.

The primary reference is Dressel, Bliokh and Nori,
[Spacetime algebra as a powerful tool for electromagnetism](https://justindressel.com/papers/PhysRep.589.1.pdf),
Physics Reports 589, 1–71 (2015): sections 3.6, 5.1, 5.4 and 7.
The reference's field normalization differs, so the chapter's SI factors
are independently checked. These are established results presented as
teaching material, with no new priority claim or GA61 entry.

Progress: one of five core chapters developed; six of thirty core
exercise solutions complete. The six capstone answer checks from E1
remain complete. Next is chapter 2's field-square and energy narrative;
the full core audit, assembly and versioned first edition remain pending.

## Editorial development E3 — chapter 2

[Squaring a field](../text/02-field-geometry.md) is now a developed teaching
draft. It derives \(F^2=p+Iq\), proves the simple-field criterion
\(q=0\) constructively, and checks the two-sided Clifford inverse.
The equal parallel-field example separates a vanishing scalar invariant
from nullity. An explicit contraction counterexample prevents transferring
Clifford invertibility to a different operation.

The energy narrative includes the sourced Poynting identity, the invariant
\(\chi^2=\epsilon_0^2(p^2+q^2)/4\), and the difference between a complex
bilinear square and a positive observer-dependent Hermitian norm.
The stress-energy sandwich is introduced with reversion, its vector
character, its laboratory energy/flux components, and Lorentz
self-adjointness. Applying it twice gives \(T^2=\chi^2\mathrm{Id}\).

The chapter constructs
\[
w_{\rm rest}=
\frac{(u+\chi)\gamma_0+(S^i/c)\gamma_i}
{\sqrt{2\chi(u+\chi)}}
\]
for \(\chi>0\), proves that it is future unit timelike, and derives
\(\mathbf v_{\rm rest}=\mathbf S/(u+\chi)\).
The observer inequality \(u_w\ge\chi\), with equality exactly at zero
flux, gives the proper energy density its minimum-energy meaning.
Rest observers are not unique; boosts along the common field axis form
a family. Projectors remain an optional reformulation after the direct
physical construction.

The central crossed-field example \(\mathbf E=2A\hat x,\ c\mathbf B=A\hat y\)
has \(v_E=4c/5\), \(v_{\rm rest}=c/2\), and
\(\mathbf E'=\sqrt3A\hat x',\ \mathbf B'=0\).
The factorization \(F=A\gamma_1(2\gamma_0+\gamma_3)\) gives the rest
field directly. Pure electric and null traveling fields provide the two
contrasts. A nonzero null field has positive energy for every timelike
observer, while \(u_\beta=u(1-\beta)/(1+\beta)\) approaches the unattained
infimum zero as \(\beta\to1^-\). A field zero instead makes the velocity
ratios undefined. Local flux, local rest, a regional common observer,
global radiation and signal velocity are distinguished explicitly.

The [six complete solutions](../text/solutions/02-field-geometry-solutions.md)
test prediction, derivation, translation, counterexample, assumptions and
transfer. The pure-electric solution proves
\(u_w=u[1+2(\alpha_2^2+\alpha_3^2)]\), identifying the full rest-observer
family and its energy minimum without an external spectral theorem.
The [convention sheet](../text/conventions.md) now includes dimensionless
observers, the stress map and both velocity definitions.

The focused [verification script](check_chapter2_core.py) reuses the
chapter-1 blade product. The root reproduction passed nine groups and
76 exact multivector identities, comparing all 16 Clifford coefficients
per equality. General fields and observer components remain symbolic;
constraint residuals are explicit rather than replaced by numerical
samples. Separate read-only mathematical and teaching reviews of the
actual chapter and all six solutions passed. The
[verification record](verification-chapter2-20261213.txt) preserves the
command, output, scope and documentary checks.

Primary references were checked: Dressel, Bliokh and Nori §7.5.1 for the
stress-energy sandwich; Ferrando and Sáez, *On the Bel radiative
gravitational fields*, §2, for the electromagnetic Rainich, rest-observer
and energy-minimum results; Kaiser for the invariant energy and flux-ratio
discussion; Johns for the distinction between flux ratio and a zero-flux
boost. Metric and field normalizations are translated explicitly.
These are established results developed for teaching, not a new priority
claim or GA61 entry. Internal checks are not external peer review or
experimental validation.

Progress: two of five core chapters developed, twelve of thirty core
exercise solutions complete. The six capstone answer checks remain
complete. Chapter 3's product-rule and modulation narrative is next;
the full core audit, assembly and versioned first edition remain pending.

## Editorial development E4 — chapter 3

[Changing a field](../text/03-modulation.md) is now a developed teaching
draft, centered on the operation \(F\mapsto hF\), with \(h=a+Ib\).
It begins with a real product rule, introduces constant duality through
its electric/magnetic components, and derives the exact full rule

$$
\partial(hF)=[\partial a+(\partial b)I]F+(a-Ib)\partial F.
$$

The distinction between scalar–pseudoscalar conjugation and spacetime
reversion is explicit. The stress-energy identity
\(T_{hF}=(a^2+b^2)T_F\) shows why even pointwise preservation of the whole
stress map does not establish Maxwell preservation. Constant duality
also generally turns an electric source into a vector-plus-trivector
residual; that is not an ordinary electric current alone.

On a connected non-null vacuum region, right cancellation by \(F^{-1}\)
and grade separation force \(a,b\) to be constant. The proof does not
divide by the multiplier and therefore includes zeros. The chapter
states the \(C^1\), dense-non-null-set, open-zero-region, local polar-branch
and distributional-jump qualifications.

The central example factors
\(F_0=E_0\gamma_1(\gamma_0+\gamma_3)\). Its left null kernel permits
arbitrary \(a(z-ct)+Ib(z-ct)\), with all four component Maxwell equations,
energy, flux and the polarization-angle sign worked out. A pure-electric
profile and a laboratory-time gate provide the two contrasts. The latter
retains null algebraic geometry where nonzero but fails Faraday's law
where the gate changes.

The complete constant-null multiplier equations are
\(h_x+ih_y=0\) and \(h_t/c+h_z=0\). The simple transverse multiplier
\((x+Iy)/L\) makes cancellation between amplitude and duality residuals
concrete. The text states its Cauchy–Riemann restriction, axis zeros and
unbounded energy, and does not identify it as a finite-energy beam.
A short two-wave bridge derives \(F^2=4A_+A_-\) and distinguishes one
common multiplier from independent changes of constituent solutions.

The [six complete solutions](../text/solutions/03-modulation-solutions.md)
cover prediction, derivation, translation, counterexample, assumptions
and transfer. The [convention sheet](../text/conventions.md) now records
the general multiplier, its field components and the full product rule.
The candidate-field compatibility criterion remains optional, with its
factorization and regional exactness assumption explained. Existing
§§3.2–3.4 and their exercises are retained byte-for-byte; their quantitative
and general twist results are not revalidated or promoted by this pass.

The [focused verification script](check_chapter3_core.py) reuses the
chapter-1 16-blade implementation. Root reproduction passed **77 exact
identities in 10 groups**, comparing all 16 Clifford coefficients for
each equality, without numerical sampling.
The [verification record](verification-chapter3-20261213.txt) records
the command, output and scope. An initial author run encountered a SymPy
real-derivative inference limitation; exact real jet substitution corrected
the harness before the successful reproduction. No physical sign error
was exposed.

Separate read-only mathematical and teaching reviews of the actual
chapter and all six solutions passed after two small completeness edits:
the gate-zero wording distinguishes the zero field from a nonzero null
field, and the traveling-wave solution identifies the undefined flux
ratio as well as polarization at a profile zero. These are internal
checks, not external peer review or experimental evidence.

Primary references were checked directly:

- Dressel, Bliokh and Nori, [Spacetime algebra as a powerful tool for electromagnetism](https://justindressel.com/papers/PhysRep.589.1.pdf), *Physics Reports* 589, 1–71 (2015), §§5.2 and 7.4: duality signs and the source restriction.
- I. Bialynicki-Birula, [Electromagnetic vortex lines riding atop null solutions of the Maxwell equations](https://arxiv.org/abs/physics/0309112) (2003 preprint), equations (4)–(13): direct prior art for complex multiplier rigidity, null-background freedom and the transverse complex condition.

These established results are developed for conceptual understanding,
with no new physical prediction, priority claim or GA61 entry.

Progress: **three of five** core chapters developed and **eighteen of
thirty** core exercise solutions complete. The six capstone answer
checks remain complete. Chapter 4's superposition and interference
narrative is next; the full core audit, assembly and versioned first
edition remain pending.

## Editorial development E5 — chapter 4

[Combining fields](../text/04-superposition.md) is now a developed
teaching draft. It starts from linear superposition and derives the
mutual terms in the field square, energy density and Poynting vector.
The full brackets \(\{A,B\}=AB+BA\) and \([A,B]=AB-BA\) fix the
otherwise ambiguous factor of two. The symmetric product is
scalar–pseudoscalar, and the antisymmetric product is a bivector.

The core explicitly distinguishes the bilinear overlap
\(\mathbf Z_1\cdot\mathbf Z_2\) from the Hermitian overlap
\(\mathbf Z_1^\dagger\mathbf Z_2\). The crossing-field construction
derives

$$
\chi=\sqrt{u_1u_2}(1-\cos\varphi),\qquad
u=u_1+u_2+\sqrt{u_1u_2}(1+\cos\varphi)\cos\delta.
$$

The invariant pair depends on the phase sum, while energy interference
depends on the phase difference in the specified transverse bases.
All densities and angles use one observer, and the fields are
instantaneous rather than implicitly time averaged.
The complete-square identity

$$
u-\chi=(\sqrt{u_1}-\sqrt{u_2})^2
+2\sqrt{u_1u_2}(1+\cos\varphi)\cos^2(\delta/2)
$$

gives the exact zero-local-flux conditions and separates a nonzero rest
field from co-propagating cancellation.

The worked equal-amplitude, opposite-duality example cancels the magnetic
field explicitly. A [vector figure](../text/figures/04-crossing-fields.svg)
shows the \(60^\circ\) case, for which \(u=\chi=u_0/2\).
Co-propagating interference and unequal opposite profiles supply the
contrasts. Signed profile amplitudes yield
\(\chi=2\epsilon_0|f_+f_-|\) and
\(\mathbf v_{\rm rest}/c=(|f_+|-|f_-|)\hat z/(|f_+|+|f_-|)\),
with the zero/null exceptions explicit.
The choice \(f_+=3E_0/2,\ f_-=E_0/2\) recovers chapter 2's
\(v_E=4c/5\) and \(v_{\rm rest}=c/2\).

Commutation is proved equivalent to complex proportionality for a nonzero
base; the positive Hermitian denominator supplies a smooth multiplier
even for a null base. Chapter 3 then supplies non-null vacuum rigidity.
The sandwich identity \(ABA=2KA-A^2B\) gives a normalized non-null
involution and an unnormalized null map with complex rank one and square
zero. Operator examples use a dimensionless reference.

The fixed-coordinate half-turn example preserves the field square but
produces both an electric-current sector and a Faraday residual.
Rotating the spatial argument as well restores a vacuum wave.
This gives a direct conceptual transition into rotors and covariance.
Existing §4.3, the angular/Fourier paragraph in §4.5, and §4.6 with its
exercises remain unchanged; their general theorems are not newly audited
or promoted by this pass.

The [six complete solutions](../text/solutions/04-superposition-solutions.md)
cover prediction, derivation, translation, counterexample, assumptions
and transfer. The [shared convention sheet](../text/conventions.md) now
includes mutual products, instantaneous energy interference, and the
distinction between a field square and composition of maps.

Root reproduction of [check_chapter4_core.py](check_chapter4_core.py)
passed **81 exact identities in nine groups**, comparing all 16 Clifford
coefficients per equality without numerical sampling.
The [figure source](plot_chapter4_geometry.py) regenerated a byte-identical
SVG; both the figure author and root inspected the PNG rendering.
Separate read-only mathematical and teaching reviews of the actual core
and answer key passed. The teaching review requested an explicit
\(\mathbf v_E\) vector in solution 3 alongside its magnitude; that
completion is included. The
[verification record](verification-chapter4-20261213.txt) records commands,
versions, outputs, scope and document checks.

Primary foundations were checked directly: Dressel, Bliokh and Nori,
*Spacetime algebra as a powerful tool for electromagnetism*, §§3.5.2
and 3.6.1; Bialynicki-Birula and Bialynicka-Birula, *The role of the
Riemann–Silberstein vector in classical and quantum theories of
electromagnetism*, §2; and Kaiser, *Electromagnetic inertia, reactive
energy, and energy flow velocity*, §4. The text states its normalization
and bracket conventions. These references support the algebra and energy
framework; no priority claim is made for the particular specializations.
The checks are internal review, not external peer review or experiments.

Progress: **four of five** core chapters developed, **twenty-four of
thirty** core exercise solutions complete, and six separate capstone
answer checks retained. Chapter 5 is next; the full audit, assembly and
versioned first-edition release remain pending. This is E5, not GA61
or a reopening of the discovery campaign.

## Editorial development E6 — chapter 5

[Rotating a field](../text/05-rotating-fields.md) is now a developed
teaching draft. The rotor
\(R=e^{-\theta I\sigma_3/2}\) is introduced through an explicit plane
multiplication, fixing the sign and deriving the half-angle.
The \(2\pi\) sign change is distinguished from the unchanged classical
sandwich action. Rotor and duality rotations are compared on the same
pure electric field, and the chapter-4 half-turn is identified on
bivectors without extending that equality to spacetime vectors.

The central spatial-twist example has
\(\mathbf E=E_0(\cos\kappa z\,\hat x+\sin\kappa z\,\hat y)\),
\(\mathbf B=0\). It preserves \(p,q,u,\mathbf S\) pointwise but has
\(\nabla\times\mathbf E=-\kappa\mathbf E\).
Its electric-source sector vanishes; the pure trivector Maxwell residual
cannot be repaired by ordinary electric charge or current for the fixed
field pair. The temporal contrast instead requires
\(\mathbf j=-\epsilon_0\partial_t\mathbf E\), with zero charge,
magnetic residual and local electric work. Its uniform, infinite-energy
idealization and unspecified matter dynamics are explicit.

The product rule is derived with all three terms, including
\(\partial_\mu\widetilde R\). Evenness together with reverse-oddness
establishes that \(W_\mu=(\partial_\mu R)\widetilde R\) is a bivector.
The representation map transforms field, observer, source and reciprocal
basis consistently. It differs from passive coefficient re-expansion,
which uses the inverse convention. Fixed laboratory derivatives and
coordinate labels remain distinct from the represented Clifford factors.

The core proves

$
D_\mu=\partial_\mu-[W_\mu,\cdot],\qquad
D_\mu\Gamma^\nu=0,\qquad
\Gamma^\mu D_\mu F'=R(\partial F)\widetilde R,
$

and then derives the curvature formula by expanding both derivative
orders. For \(A_\mu=-W_\mu\), the derivative and commutator terms
cancel by the right Maurer–Cartan identity. Nonzero connection is
therefore not evidence of curvature. Smoothness, commuting coordinate
derivatives and the absence of an unrestricted global converse are
stated explicitly.

An independent constant connection
\(A_x=\kappa I\sigma_1/2,\ A_y=\kappa I\sigma_2/2\) supplies the
second contrast. It has
\(K_{xy}=-\kappa^2I\sigma_3/2\ne0\);
its response on \(E_0\sigma_1\) is
\(\kappa^2E_0\sigma_2\), whereas its response on
\(E_0\sigma_3\) vanishes. This separates constant coefficients from
flatness and one probe's blindness from zero curvature. The prescribed
connection is additional input, not a derivation of gravity or a claimed
covariant Maxwell solution for the test bivector.

The [six complete solutions](../text/solutions/05-rotating-fields-solutions.md)
match prediction, derivation, translation, counterexample, assumption
check and transfer. The [convention sheet](../text/conventions.md) now
records rotor orientation, the complete representation map, full
commutator and connection signs, \(x^0=ct\) factors and curvature units.
The original noncoordinate-frame paragraph and §§5.4–5.6 with their
research exercises and references are preserved; the optional probe
theorems receive no new promotion or audit status.

Root reproduction of [check_chapter5_core.py](check_chapter5_core.py)
passed **74 exact identities in eight groups**, comparing all 16 Clifford
coefficients per equality without numerical sampling.
The general product and curvature identities use arbitrary function
coefficients. A noncommuting two-angle rotor checks cancellation of
nonzero derivative and commutator contributions, and a varying test
bivector checks the second-derivative covariance.
The harness uses exact exponential simplification when trigonometric
simplification alone leaves equivalent half-angle forms unequal.
The [verification record](verification-chapter5-20261213.txt) records
the reproduction, scope and documentary checks.

Separate read-only conceptual/scope and teaching/answer-key reviews of
the actual final core and all six solutions passed without material
corrections. These are internal reviews, not external peer review or
experimental validation.

Primary references were checked directly:

- Dressel, Bliokh and Nori, [Spacetime algebra as a powerful tool for electromagnetism](https://justindressel.com/papers/PhysRep.589.1.pdf), *Physics Reports* 589, 1–71 (2015), §3.7, especially equation (3.55), for rotor orientation and the two-sided half-angle action.
- Lasenby, Doran and Gull, [Gravity, gauge theories and geometric algebra](https://arxiv.org/abs/gr-qc/0405033), *Philosophical Transactions of the Royal Society A* 356, 487–582 (1998), §§3.2 and 4, especially equations (3.22)–(3.32) and (4.1)–(4.3), for local rotation connections and derivative commutators. Their connection and half-commutator conventions are translated to the signs and full bracket used here.

Progress: **five of five** core chapters developed, **thirty of thirty**
core solutions complete, and six separate capstone answer checks retained.
The core-development pass is complete. The active work moves to focused
full-core audit, then assembly and versioned first-edition closure.
This is E6, not GA61 or a new discovery checkpoint. The finite edition
is not yet released.

## Editorial completion E7 — full-core audit and first edition

The finite first edition is complete as version **1.0.0**. The
[single manuscript](../edition/Geometric_Algebra_and_Electromagnetism_v1.0.0.md)
follows the required route through five chapters, then the worked field
laboratory, convention reference and thirty solutions. Six capstone
questions retain their answer checks. The optional studies and all
GA01–GA60 records remain available with their existing evidence status.

Three separate internal reviews checked foundations, transformations,
and the complete learning/capstone sequence. They found no material
mathematical blocker. The only source correction changes two capstone
uses of “passive frame” to “change of local representation,” matching
chapter 5's explicitly defined map. Its equations were already correct.
The [core audit](core-audit-20261213.md) records the coverage and limits.

An independent assembly check compared **1,783 parsed mathematical
expressions, including 528 display equations**, with the selected source
excerpts. Their order and contents agree exactly. The assembled manuscript
has **163 unique heading IDs** and **63 resolving internal link occurrences**.
It contains **26,619 whitespace-separated words**, including preface and
navigation markup; the required source excerpts contain **26,133**.
The edition remains inside the planned 20,000–30,000-word scope.

The reading PDF is **103 pages**, with vector equations, the existing
crossing-field figure, a linked contents page and the complete answer key.
All **163 internal PDF link annotations** and **96 outline entries**
resolve to valid pages. The final build reports no overfull boxes,
missing characters or undefined references. Visual review covered all
pages in contact sheets and selected pages at full resolution; a short
introductory spill page was removed by local paragraph spacing and the
affected pages were re-inspected. No mathematical content changed.

The [edition guide](../edition/README.md),
[route declaration](../edition/core-route.json),
[builder](build_core_edition.py), and
[manifest](../edition/build-manifest.json) make the selection and assembly
explicit. The [verification record](verification-edition-20261213.txt)
records mathematical preservation, navigation, PDF checksums and the
release boundary. The earlier 433 exact chapter identities in 48 groups,
plus fifteen capstone identities, remain historical verification evidence;
those suites were not rerun during this continuous reading audit.

The nine definition-of-done items in BOOK_PLAN.md are satisfied.
README, the concept map and editorial instructions now record closure.
These are internal mathematical, editorial and document checks, not
external peer review or experimental validation. E7 is completion of a
teaching edition, not GA61, a new physical prediction or a priority claim.

## Recorded research results

| ID | Result | Status / next check |
|---|---|---|
| GA01 | Grade separation of repeated Maxwell derivative; invariants and nullity; stress-energy square and rest-frame boost | Established; check notation consistently in later chapters |
| GA02 | Complex modulation rigidity; local compatibility criterion | Core derivation and six solutions checked in E4; multiplier prior art verified directly; optional compatibility retains its regional exactness assumptions |
| GA03 | Exact modulation singular spectrum and sharp residual bound | Derived; reproducible numerical check below; priority unresolved |
| GA04 | Null twist obstruction and coupled amplitude–phase residual | Established qualitative ingredients; residual derived; review Frobenius scope and sign conventions |
| GA05 | Sharp temporal and plane-fronted aperture residual bounds | Derived from standard Poincaré inequalities; no claim of universal diffraction or power limit |
| GA06 | Two-field crossing-angle and interference laws | Developed core derivation, local zero-flux criterion and six solutions checked in E5; no priority claim |
| GA07 | Three-field triangle criterion and attainable proper-energy interval | Derived pointwise; independent proof review and priority check needed |
| GA08 | Commuting vacuum fields; null and non-null sandwich maps | Core proofs and explicit differential counterexample checked in E5; known ingredients and stated scope |
| GA09 | Constant non-null sandwich angular residual and finite-energy obstruction | Elementary half-turn counterexample checked in E5; general angular/Fourier extension remains optional with independent audit needed |
| GA10 | Universal finite-input pointwise algebraic rigidity | Derived; compare generalized symmetry classification; independent audit needed |
| GA11 | Local rotor product rule, covariant derivative and pure-gauge curvature | Established; chapter-5 core and six solutions checked in E6, with explicit active/representation convention, spatial/time residuals and independent nonflat connection |
| GA12 | Two-probe curvature observability and exact singular spectrum | Separate model proof and full-Gram audit passed; scope clarified: complete calibrated transport responses are assumed, not supplied by Maxwell propagation |
| GA13 | Four-dimensional Hodge invariance and exact conformal Maxwell boundary ambiguity | Established mechanism; fixed two-form/current-three-form convention; boundary metrics match in a neighborhood |
| GA14 | Compact conformal deformation of flat spacetime requires negative averaged null curvature and, under Einstein, negative averaged null energy | Established precedents in Folkestad–Hernández-Cuenca and Ishibashi–Maeda–Mefford; explicit four-dimensional derivation and affine-weight audit |
| GA15 | Sharp inverse-scale contrast/width bound and relaxed-ANEC stability | Derived from the exact averaged identity and Cauchy–Schwarz; sharp smooth-class infimum, not smooth attainment; priority unresolved |
| GA16 | C1 nonlinear derivative-free constitutive laws preserving all vacuum fields are affine with constant axion/admittance and a closed offset | Elementary specialization of known local cohomology; full proof using plane-wave first jets and C1 field-space integration |
| GA17 | Twelve polarized first-jet tests: rank 34 of 36 and sharp constitutive stability coefficient 4−2√2 | Exact symbolic kernel/characteristic-polynomial verification; root independently assembled the block matrix; observer-coordinate normalization explicit |
| GA18 | Four positive-strength null probes are necessary and sufficient for isotropic ideal curvature response | Derived application of established spherical-design geometry; tetrahedron attains condition number 1; transport-data scope retained |
| GA19 | Source-calibrated constitutive reconstruction from nodal fields: 35 of 36 parameters; twelve separable or nine general closed jets are sufficient and minimal | Exact kernels and integer 35-by-35 minors; explicit nine-jet construction using three-for-four mixing; conditional on actual interior fields, derivatives and calibrated currents |
| GA20 | Fifteen-profile sourced design has optimal common static squared weight 2√2, condition number √(4+3√2), and sharp inverse coefficient 1/√(4−2√2) | Full symbolic Gram polynomial; optimum is within the declared one-parameter family and observer normalization, not universal apparatus optimality |
| GA21 | Real-time full field nodes exactly cancel material-gradient terms; source, node and jet errors obey an explicit least-squares bound | Product-rule proof; alternation norm exactly √3; explicit counterexample rules out approximate-node guarantees without a coefficient-gradient bound |
| GA22 | One mixed field recovers the remaining axion four-gradient iff F wedge F is nonzero; balanced parallel E and cB give condition number one | Exact determinant, inverse and full singular spectrum; requires derivatives of recovered trace-free law; regional internal-data uniqueness up to one constant on connected regions |
| GA23 | Full fixed-frequency phasor nodes give only spatial jets: rank 31 and a five-dimensional invisible family for unrestricted K | Exact 56-by-36 design from all fourteen closed spatial-jet basis elements; wedge-self-adjoint restriction reduces that kernel to scalar identity |
| GA24 | Spacetime adjoint Green identity and boundary-collar diffeomorphism invariance expose the local-to-boundary gap | Established mechanisms; explicit source signs, initial/final caps and fixed-source qualifications; no unrestricted boundary reconstruction theorem |
| GA25 | Six prescribed quadratic voltage patterns and calibrated uniform free charge reconstruct any homogeneous SPD permittivity in a ball from six scalar internal readings | Exact forward solution and uniqueness; central potential or fixed off-center field component suffices; six is minimal within the quadratic/uniform-charge control family |
| GA26 | Fixed-charge simplex controls: normalized Gram 6I and material-independent minimax physical condition bound √(M/m) at ρ/q=√(3mM) | Exact spectrum and endpoint lower bound; uniform smallest singular value √6q/√(M/m); physical inverse and normalized parameter conditioning distinguished; finite constrained-data error bound |
| GA27 | Virtual full-field nodes eliminate unrestricted constitutive-gradient nuisance; raw pointwise real data count m≥r+9 when field-value rank is r | Established nullspace-elimination strategy; exact Maxwell specialization: 15 raw profiles at r=6, joint rank 59 and virtual rank 35; general spacetime derivatives required |
| GA28 | Nine actual fixed-charge voltage preparations reconstruct sufficiently small C1,α inhomogeneous perturbations of a constant SPD dielectric | Six quadratic controls plus three reference-voltage additions; frozen measured combinations cancel gradients; Schauder continuity preserves rank; coefficient-space radius not numerically quantified |
| GA29 | Wedge-self-adjoint spatial constitutive reconstruction requires six general real profiles or seven separable real profiles; three coherent profiles suffice for a real matrix with both phase quadratures | Charge-channel lower bound defeats naive five-profile count; exact rank-20 certificates and Gram spectrum; complex unknown response requires six complex profiles |
| GA30 | Every spatial nodal data set is blind to four pure skewon directions | Exact kernel intersection; successful restricted fit cannot certify wedge self-adjointness; independent constitutive evidence or temporal data needed |
| GA31 | Measurement-count and coefficient-class counterexamples: three uniform-field/full-flux tests miss divergence-free inhomogeneity; one quartic field works near isotropy but fails at a specific SPD anisotropy | Explicit compactly supported tensor (Δf)I−Hess f; exact quartic degeneracy at diag(1,1,3+√11); preparation counts tied to measured observables |
| GA32 | One added temporal profile recovers all four spatially hidden skewons iff (∂0F)∧(∂0F)≠0; two separable profiles are necessary and sufficient | Exact determinant −2(u·v)², inverse and rank-two degeneracy; global optimal κ=2/√3; sharp full-jet sensitivity J/√5, or J/√6 for source-free vacuum jets; prior spatial rank-31 calibration required |
| GA33 | Exact temporal-profile resource frontier: Nmin=15,12,9 for at most T=1,2,≥3 temporal profiles; T=0 impossible | Channel bound N+3T≥18 plus N≥9; explicit integer designs and rank-35 minors 16,64,3072; local real instantaneous data model |
| GA34 | Prescribed initial magnetic and excitation data give an informative temporal node near vacuum without using the unknown coefficients in their specification | b=d=−a×x/2, q=j=0; exact constant-K affine solution; ||K−S||≤0.1 gives u·v≥127|a|²/729; compact/variable evolution and internal-state preparation remain explicit assumptions |
| GA35 | Skewon equals failure of instantaneous constitutive work to be an exact one-form; four hidden parameters are oriented work areas | Exact work-curvature norm ||Ω||F=2||Ksk||F and loop formulas; all-history instantaneous passivity criterion has direct Karlsson–Kristensson prior art; distinct from port reciprocity |
| GA36 | Vacuum spatial response plus real instantaneous weakly hyperbolic evolution on the measured time slice leaves only the axion ambiguity | Combined transverse quartic (z²−1)²+(hz²+2rz)²; nonzero hidden parameters force complex speeds and exp(kΓτ) growth; pure subfamilies have direct Perlick/Obukhov–Hehl precedents |
| GA37 | A passive Debye state can produce nonzero current while the field and every derivative vanish near the event | Exact first-jet example with z(0)=p/4; smooth earlier pulse strengthens to all derivative orders; field node does not reset internal polarization |
| GA38 | Opposite gyroscopic biases in passive causal materials remain indistinguishable by all full-phasor-node first-jet measurements across a frequency sweep | Explicit damped oscillator energy identity and pure transpose-skew susceptibility difference at every real nonzero frequency; no global scattering-equivalence claim |
| GA39 | Arbitrary local first-jet data at one frequency retain a 31-complex-dimensional constitutive limit when complex material gradients are unrestricted | Exact K/B nuisance transformation; explicit right inverse realizes every 4×6 gradient nuisance; real instantaneous-gradient case and independent gradient information are excluded |
| GA40 | The differentiated Lorentz input-output law removes hidden polarization; the original law reconstructs its unique constant when a>0 | Exact state-observability and sufficiency proof; a=0 and calibration-offset exceptions preserved |
| GA41 | Two nonparallel fixed current impulses identify all seven scalar-background gyroscopic Lorentz coefficients without reset; one generically suffices | Regular derivative jumps through order four; one-axis all-history counterexample; optimal two-direction Frobenius condition number sqrt(2), three orthogonal directions give one |
| GA42 | Three independent fixed impulses recover twelve coefficients with an unknown SPD instantaneous background | Noncommuting matrix-order inverse checked; plane-invariant counterexample proves the uniform direction lower bound; no parameter-independent conditioning bound |
| GA43 | One prescribed cubic current t^3 e1+t e2 identifies all six known-background coefficients and state on any open interval; polynomial degree three is minimal for a uniform guarantee | Full analytic trajectory, arbitrary initial memory, ideal uniform bulk current; quadratic/linear/constant counterfamilies satisfy original Maxwell and material equations |
| GA44 | Two vector data sets have exact determinant criterion det A=−det M; at most four adaptive weak windows identify the cubic trajectory | Endpoint-zero integration uses measured E and known current only; explicit measured-design perturbation bound; arbitrary preselected windows and uniformly short noisy records excluded |
| GA45 | Two real nonparallel current tones at distinct positive frequencies identify all six coefficients for every strictly damped model | Global rank-six proof for 12-by-6 regression; one-frequency positive scale gauge proves frequency minimality; steady data require transient control, not an exact finite-time reset |
| GA46 | A single-frequency polarization response identifies five inverse-tensor combinations iff its ellipse is neither linear nor circular | Sharp fixed-realized-polarization Frobenius optimum A/B=3/sqrt(2), kappa=7/sqrt(6), sigma_min=norm(P)/sqrt(11); incident polarization does not guarantee internal geometry |
| GA47 | The sixth regular derivative jump measures positive resonance-stiffness variance; all jumps through five can mimic one oscillator | Finite positive nongyroscopic Lorentz mixtures with common damping; exact high-frequency expansion and state-space example; equal active resonances are observationally one resonance |
| GA48 | Waiting at clamped E=0 cannot reset a nonzero finite Lorentz state exactly; bounded material classes admit an explicit energy-decay certificate | Invertible propagator determinant exp(−3 gamma T); quantified stiffness/damping/bias bounds and initial-energy requirement for absolute tolerance |
| GA49 | Causal passive delay families agree on every input over an arbitrary finite horizon yet differ afterwards | Explicit positive storage identity; zero-prehistory counterexample; applies outside the finite Lorentz class |
| GA50 | A complete gyrotropic dielectric tensor at one frequency can calibrate unknown scalar background via epsilon_inf=s−h^2/t | Requires nonzero bias and full tensor; complex square; near-zero-bias ill-conditioning and remaining oscillator scale ambiguity retained |
| GA51 | Positive common-damping resonance moments enter regular field jumps triangularly; known r reconstructs at order 4r, while exact count certification requires 4r+2 | Exact recursion, generalized eigenvalue construction, confluent-Vandermonde Jacobian and implicit-function lower bounds; highest derivative prefixes, not sensor or sample counts |
| GA52 | Delta_r is the next squared spectral-feature height; Delta_1/beta is the squared coupling of observed collective polarization into hidden internal directions | Exact Gram/wedge and Schur-complement identities; wedge belongs to internal spectral space, not spacetime; positivity makes zero Delta_r an exact finite-support certificate |
| GA53 | A positive r-node Gaussian reduction obeys sup field error <= U Delta_r T^(4r+2)/(4r+2)!, with exact first unit-step coefficient −Delta_r | Full proof by Maxwell rank-one Jacobi shift, energy kernel bound and Hermite remainder; finite or compact positive spectra, common gamma >= 0, zero-state or matched incremental responses |
| GA54 | Bounded field noise makes weak or close resonances uniformly uncountable without strength and spacing priors | Explicit sufficient ambiguity U Delta_r T^(4r+2)/(4r+2)! <= 2 eta; equal split Delta_1=beta delta^2; delta is half stiffness splitting; current-constrained exponent 4r+3 distinguished |
| GA55 | Explicit Hermite-cardinal inverse and finite local moment neighborhood quantify strength and spacing sensitivity | Exact inverse differential and conservative finite continuation constants; fixed known count and dimensionless moments; no unjustified conversion from raw field noise |
| GA56 | A polynomial residual certifies spectral-strength concentration and distance to an r-center aggregate despite unstable exact count | Exact tail <= eta/d^(2r), separated-center improvement and transport bounds; validated moment intervals handled by coefficient error sums; aggregate weights not independently inferred |
| GA57 | Positive real-Laplace response has Gaussian lower and endpoint-Radau upper envelopes, with deterministic noisy polynomial certificates | Established quadrature mechanism; sharpness for each stated moment budget, support-floor and singular-rank qualifications explicit; not pointwise time or real-frequency complex ordering |
| GA58 | Fixed total strength, mean and positive stiffness variance permit unbounded static susceptibility when no positive stiffness floor is known | Explicit strictly positive two-node family with the same jumps through seven; soft mode tends to zero; variance-zero exception retained |
| GA59 | Positive common-damping Lorentz continua can have identical zero-state field derivatives to every order but different full causal responses | Classical lognormal moment-indeterminacy family, passive Hilbert-space realization, operator-domain proof and zero Taylor radius at gamma=0; requires unbounded support and does not imply equal finite-window traces |
| GA60 | The lognormal family has an explicit nonzero positive-Laplace transform difference beyond every inverse-power asymptotic order | Contour/residue formula independently checked; three real quadratures agree to 1.95e−62 at 60-digit precision; a calibrated finite-Laplace datum identifies the family parameter; no originality claim for the classical mechanism |

## Verification

On 2026-12-13 a NumPy calculation using default_rng(124) checked 10,000 general electromagnetic fields and 10,000 pairs of null fields in normalized units. The normalized squared singular value discrepancy was 3.775e-15 maximum absolute error; the crossing-angle discrepancy divided by the sum of individual energy densities was 9.291e-16. Reproduce using [checks.py](checks.py). These are consistency checks, not proofs. The two-probe curvature spectrum was additionally checked on 10,000 general complex-vector pairs using default_rng(125); maximum eigenvalue discrepancy divided by a+b was 1.646e-15. Reproducible in checks.py. Additional verification is recorded by checkpoint below; results without such a record retain their earlier status.

### Checkpoint 6 verification

All four scripts were executed successfully in the root workspace. Full output and dependency versions are preserved in [verification-20261213.txt](verification-20261213.txt).

| Verification | Evidence |
|---|---|
| General conformal Hodge matrices | 256 random well-conditioned Lorentz metrics; max relative change 1.254217e-15 |
| Hodge square | Max relative error in star squared plus identity 5.800056e-16 |
| Ricci calculation from the metric and Christoffel symbols | Symbolically gives exactly \(2f''/f\) on a null ray for the test family |
| Physical affine tangent | All four geodesic-equation components simplify to zero |
| Integrated curvature test profile | Exact \(-262144\delta^2/45045\); ratio to sharp contrast bound \(65536/45045>1\) |
| Constitutive first-jet matrix | Exact rank 34, two-dimensional kernel, complete characteristic polynomial verified |
| Constant-background coefficient gradients | Exact rank 8 of 8, forcing both four-gradients to vanish |
| Separate two-probe Gram and spectral check | 500 pairs; max normalized error 1.0680128016601864e-15 |
| Tetrahedral null probes | Squared spectrum \((8/3,8/3,8/3)\); max Gram error 8.8817841970012523e-16 |
| Previous three numerical suites | Rerun; previous discrepancies reproduced |

Scripts: [conformal geometry](check_conformal_geometry.py), [constitutive rigidity](check_constitutive_rigidity.py), [probe design](check_probe_design.py). The exact symbolic tests and separate implementations support the derivations. They do not establish publication priority, full physical realizability, or external peer review.

### Checkpoint 7 verification

The main text is [chapter 7](../text/07-calibrating-the-medium.md), with three complete companion notes: [source tomography](source-tomography.md), [nodal stability and axion gradients](nodal-stability-and-axion-gradient.md), and [boundary versus local data](boundary-versus-local-data.md). Separate model reviewers checked the three proof areas, and then checked the corresponding main-text sections. The root workspace executed both new scripts successfully. Full outputs and dependency versions are in [verification-checkpoint7-20261213.txt](verification-checkpoint7-20261213.txt).

| Verification | Evidence |
|---|---|
| Minimal twelve separable source/jet data sets | Exact rank 35; integer minor 32768; σmin = 0.3167313660562803; quotient condition number 8.938921715806615 |
| Minimal nine general closed source/jet data sets | Exact rank 35; integer minor 131072; three grouping determinants 2, 2, −2; σmin = 0.17769760098223764; condition number 27.48362876050045 |
| Stable fifteen-profile design | Complete symbolic characteristic polynomial for arbitrary static weight w; at w = 2√2, σmin = 1.0823922002923938 and condition number 2.8709999455101505 |
| Sharp current-error amplification | Norm 0.001 of current error produces reconstruction error 0.0009238795325105953; theoretical bound 0.0009238795325112873 |
| Full first-jet alternation | Exact Alt Altᵀ = 3I; full closed-jet dimension 20 |
| Spatial-only node obstruction | Closed spatial-jet dimension 14; complete observation rank 31; exact five-dimensional kernel; intersection with wedge-self-adjoint class is one-dimensional |
| Axion-gradient map | Exact determinant −(e·b)²; left and right inverse checks; Gram polynomial [λ²−Sλ+(e·b)²]² |
| Limiting backgrounds | Pure electric map rank 2; balanced parallel electric/magnetic map has four equal singular values |
| Approximate-node limitation | Explicit symbolic source Mδ at zero constitutive value and zero field derivatives |

Scripts: [check_source_tomography.py](check_source_tomography.py) and [check_nodal_stability.py](check_nodal_stability.py). The minimality claims count pointwise current readouts with measured first jets, for the unrestricted real local linear law. They do not count boundary illuminations, field samples used to estimate derivatives, or the separately centered preparations needed to scan a region.

The fifteen-profile constants require the specified realized design and normalization. Measured designs require their own singular values. Nodal data alone leave an arbitrary scalar function, not merely a constant; reducing it to a global constant requires the additional nondegenerate-field data and neighboring constitutive calibration. An instantaneous real-time node is not a full phasor node, and the cancellation is not established for dispersive memory.

### Checkpoint 8 verification

The main narrative is [chapter 8](../text/08-designing-the-measurement.md). Complete notes cover [controlled dielectric reconstruction](controlled-electrostatic-tomography.md), [inhomogeneous control and counterexamples](controlled-data-audit.md), [virtual Maxwell nodes](virtual-nodal-data.md), and [wedge-self-adjoint spatial reconstruction](skewon-free-spatial-tomography.md). The source-control, inverse-conditioning and local-algebra derivations received separate model audits, followed by focused chapter reviews. Full script output and runtime versions are in [verification-checkpoint8-20261213.txt](verification-checkpoint8-20261213.txt).

| Verification | Evidence |
|---|---|
| Prescribed dielectric-ball forward solution | Symbolic Poisson equation, boundary correction and automatic electric center node; zero magnetic background explicitly assumed for a full EM node |
| Finite scalar readouts | Exact c=2φ(0)/R² and c=Q11+E1(he1)/h; exact measurement-error transfers |
| Six fixed simplex voltage patterns | Explicit Helmert construction, Gram 6I, dense SPD tensor recovered exactly |
| Physical tensor conditioning | Exact actual-Hessian Gram and inverse differential; four unit squared singular values and the remaining quadratic factor |
| Uniform minimax bound | Exact eigenvalue inequality and all four endpoint-eigenvalue multiplicity cases give κ=√(M/m); isotropic endpoints prove minimax in the stated family |
| Finite inverse errors | Exact nonlinear perturbation identity; convex admissible normalized set gives the stated global Lipschitz bound |
| Restricted six real spatial profiles | Exact rank 20, minor 8, σmin=0.4370160244488208, κ=3.8894983144531965; full exact Gram polynomial |
| Restricted seven separable profiles | Exact rank 20, minor −32, σmin=0.27705359493842957, κ=10.407515228636392 |
| Phasor and symmetry scope | Exact closed nonzero-frequency potential construction; three-profile quadrature realification; four invisible pure-skewon directions |
| Sharp restricted inverse constant | Noise norm 0.001 produces error 0.002288245611270741, agreeing with √(3+√5) times the noise norm to rounding |
| Virtual-node general Maxwell design | Exact 60-by-60 joint rank 59, arbitrary nuisance rank 24, field-value rank 6, projected constitutive rank 35 |
| Virtual cancellation with varying constitutive law | Numerical residual 1.2815744444133687e−15; perturbed reconstruction error 4.560505316735602e−5 below proved bound 0.001423231529214938 |
| Preparation-count counterexamples | Exact divergence-free tensor identity, harmonic-quartic rank five at isotropy, anisotropic polynomial solution and exceptional off-diagonal blindness |

Scripts: [controlled electrostatics](check_controlled_electrostatics.py), [controlled-data audit](check_controlled_data_audit.py), [restricted spatial algebra](check_skewon_free_spatial.py), and [virtual nodes](check_virtual_nodes.py). These certify the displayed finite algebra and polynomial examples. The near-homogeneous PDE extension is justified by a written C1,α-to-C2,α continuity proof; no numerical coefficient-space radius or laboratory validation is asserted.

The apparatus model requires an independently known stable bulk free-charge distribution, patterned boundary potentials and internal measurement access. A single connected conducting shell does not realize the nonconstant boundary voltages. Six scalar readings suffice only in the homogeneous quadratic model; the nine-preparation extension needs internal fields and their derivatives. Counts of real profiles, coherent quadrature preparations and complex unknown response parameters are kept separate. The four skewon directions excluded by a prior cannot be ruled out by data that annihilate them.

### Checkpoint 9 verification

The main narrative is [chapter 9](../text/09-time-energy-and-memory.md). Five complete notes cover [temporal inversion](temporal-skewon-tomography.md), [temporal profile counts and complex-frequency nuisance](temporal-data-budget.md), [initial controls and memory](transient-control-and-memory.md), [work and passive gyroscopic response](skewon-physical-scope.md), and [vacuum spatial data with hyperbolicity](vacuum-spatial-hyperbolicity.md). Separate model reviewers cross-checked the central proofs and the main-text sections. All five scripts passed in the root workspace. Full outputs are in [verification-checkpoint9-20261213.txt](verification-checkpoint9-20261213.txt).

| Verification | Evidence |
|---|---|
| Hidden transient source map | Exact q=−ℓ·v, j=ℓ×u−2rv, determinant −2(u·v)², explicit inverse, rank two on the nonzero singular set |
| One-profile optimal conditioning | Exact Frobenius metric diag(6,2,2,2); σmin=1/√2, σmax=√(2/3), κ=2/√3=1.1547005383792515 |
| Sharp noise saturation | Residual noise 0.001 gives constitutive error 0.00141421356237309, matching √2 times noise to rounding |
| Full derivative budgets | Exact closed and vacuum-closed affine fields attain J/√5 and J/√6; spatial curl requirements included |
| Two separable profiles versus one sum | Each map rank two, pair rank four; coherent sum has the same parameter Gram diag(4/3,1,1,1); exact monochromatic instantaneous-node construction |
| Full reconstruction with limited temporal profiles | T=1,2,3 designs have total 15,12,9, rank 35, exact minors 16,64,3072; quotient κ=10.3796506832,25.9145567087,12.5311456175 for displayed amplitudes |
| Fixed-frequency gradient ambiguity | Exact phasor source contribution Tν(r,ℓ)f; arbitrary 4×6 complex nuisance realized using two spatial coefficient derivatives |
| Initial-data controls | Both divergences vanish under a radial cutoff; exact constant-K affine solution; δ=0.1 yields v error 2/9, u error 40/81 and dot-product margin 127/729 |
| Work geometry | Exact curvature congruence and factor-two norm identity; three electric loop works 2πa²ℓi and mixed loop work −2πabr |
| Passive material memory | Exact Debye state and energy identity; gyroscopic oscillator energy balance, opposite-bias susceptibility difference, and spatial phasor-node invisibility |
| Vacuum-class evolution | Exact constrained and full symbols; two longitudinal zero roots separated; exceptional real roots/factorizations; scalar axion drops out |
| Instability rate | Exact Γ formula agrees with eigenvalues: Γ(0.1,0)=0.1, Γ(0,0.1)=0.04968994017403845, Γ(0.1,0.2)=0.19230769230769232 |

The primary verification commands are the five new scripts named in the notes. Exact ranks and polynomials establish the finite results; numerical singular values describe the declared observer norms and amplitudes. The all-orders Debye obstruction is an analytic positive-convolution argument. The hyperbolicity proof uses a sum of squares for every real parameter pair, not a scan. No laboratory realization, global inverse-boundary equivalence, alternative-foliation exclusion or external peer review is asserted.

The interpretation was refined during the pass. A single temporal frequency can suffice for a real instantaneous zero crossing; a full phasor node cannot. The one-added-profile result presumes unrestricted spatial rank-31 information, not six measurements made under a skewon-free prior. Real instantaneous all-history passivity already removes skewons, while passive temporal memory permits complex skew frequency responses. Even arbitrarily small real hidden perturbations in the vacuum spatial-equivalence class fail weak hyperbolicity on the measured time slice, despite possessing special exact affine solutions.

### Checkpoint 10 verification

The main narrative is [chapter 10](../text/10-reading-material-memory.md).
Four complete notes cover [finite records](memory-time-reconstruction.md),
[controlled impulses](memory-impulse-reconstruction.md),
[frequency geometry](memory-frequency-reconstruction.md), and
[state, reset and scope](memory-identifiability-scope.md). Exact verification
outputs and runtime versions are preserved in
[verification-checkpoint10-20261213.txt](verification-checkpoint10-20261213.txt).

The principal analytic proofs were cross-checked by separate model agents.
The impulse matrix order for anisotropic backgrounds, variance recurrence,
cubic uniqueness and degree lower bound, weak-data signs, two-tone global
rank, optimal ellipse metric and modified-energy estimate all passed those
focused checks. These are internal model audits, not external peer review.
One vector/scalar notation correction and one endpoint-weight condition were
corrected before saving. Differentiation of the gyro term was explicitly
checked: the current equation contains Omega cross V-prime.

| Verification | Evidence |
|---|---|
| Impulse memory cancellation | Symbolic arbitrary-state recurrence through order four; generic seven-coefficient inverse; exact numerical example |
| Direction geometry | Exact Frobenius Gram spectra; axial and plane-invariant lower-bound constructions |
| Anisotropic background | Exact twelve-coefficient reconstruction with noncommuting SPD epsilon and Gamma |
| Resonance variance | Symbolic expansion through inverse-Laplace order seven; independent state matrices give H6=−19 versus −35 with identical jumps through five |
| Finite-record reconstruction | Exact six-by-six determinant identity, weak integral signs, state reconstruction and cubic coefficient extraction |
| Polynomial degree lower bound | Symbolic quadratic, linear and constant indistinguishable families, including original constitutive and Maxwell equations |
| Weak-window example | Exact determinant 606043/240945152000000; sigma_min=0.00165653790668; kappa=160.821637046; explicitly unoptimized |
| Fixed two-tone examples | Four rational exact inverses covering isotropic, axial-bias, resonance and general cases; displayed dimensionless kappa approximately 4.267975, 3.035005, 5.988337, 2.818387 |
| Ellipse optimum | Symbolic singular polynomial; Frobenius optimum sigma_min=norm(P)/sqrt(11), kappa=7/sqrt(6) |
| Scope | State residual, Drude exception, zero-input energy, modified-energy derivative, background calibration and positive delay storage verified |

The uniform control class is a homogeneous bulk-current Maxwell mode with
internal vector-field measurement. Polynomial records assume known scalar
background; calibrated impulses can determine it. The steady two-tone method
requires strict damping, while the finite-record and impulse identities allow
zero damping. The count of frequency records, impulse directions and integral
windows refers to different observables. Exact identifiability is kept
separate from a usable noise margin. The general weak-identification method,
positive moment theory and state realization have established precedents;
the specialized inverses and minimality statements retain unverified priority.

### Checkpoint 11 verification

The main narrative is [chapter 11](../text/11-how-many-resonances.md).
Four companion notes give [exact reconstruction and the continuum obstruction](resonance-moment-reconstruction.md),
[finite-time reduction and noise](resonance-resolution-and-noise.md),
[spectral geometry and localization](resonance-geometry-and-prior-art.md), and
[response envelopes](resonance-response-envelopes.md).
All four scripts passed in a fresh root reproduction. Commands, runtime
versions, full outputs and the internal audit record are in
[verification-checkpoint11-20261213.txt](verification-checkpoint11-20261213.txt).

| Verification | Evidence |
|---|---|
| Moment extraction | Formal inverse-series recursion agrees with independent exact Maxwell state generators; new moment m_k enters at derivative 2k+2 |
| Exact reconstruction | Nodes 1,4,9 and strengths 1,2,3 recovered exactly; det M_3=86400 and Delta_3=0 |
| Sharp count distinction | Equal weights at 1,9 and weights 32/81,17/81,32/81 at 1/2,5,19/2 share m_0 through m_3; Delta_2=0 versus 68; jumps through nine coincide, H_10=−499 versus −567 |
| Model reduction | Exact symbolic leading mismatch at orders 6,10,14 for r=1,2,3; nine high-precision trajectories; at T=0.1 the error/bound ratios are about 0.955294, 0.953638, 0.952851 |
| Local inverse conditioning | Exact confluent Jacobian and Hermite inverse; finite-neighborhood continuation proof; arbitrary moment noise is kept distinct from raw trace error |
| Spectral localization | Seven exact check groups; attained two-center example has 2% tail, certified as at most 2.0064% when the measured residual is 0.02 and normalized moment errors are at most 1e−6 |
| Response envelopes | Six exact rational/symbolic groups; nested Gaussian/Radau bounds, square-certificate errors, and the fixed-mean/variance static divergence |
| All-order local ambiguity | Exact Gaussian moment cancellation and passive energy identity; operator-domain proof supplies all derivatives; no finite-support or analyticity assumption imported |
| Explicit continuum response | At sigma=2 and beta=a_*=x=1, F_(1/2)=0.48452388603710 and F_(−1/2)=0.51547611396290; three contour-formula quadratures agree within 1.95e−62 |

The exact moment counts, lower-bound families, operator-domain argument and
passive continuum realization passed a separate model proof audit. The
general finite-time theorem and root-derived response envelopes were
cross-audited; the geometry/noise bounds received a reciprocal review.
The closed lognormal transform was checked independently for contour
orientation, sign, residue and dimensional normalization. A final main-text
audit prompted explicit zero-mean lognormal, regular-current and regular-work
assumptions, plus the measured-residual qualifier in the noise example.
These are internal model audits, not external peer review or physical measurements.

The scope distinctions are essential. Jump differences cancel arbitrary
finite initial memory, while complete response bounds require zero-state or
matched incremental trajectories. The reduction theorem is proved for finite
or compact positive spectra, and is not silently extended to the unbounded
lognormal example. Exact zero certificates are not stable upper mode counts.
The Laplace envelopes concern positive real Laplace variables. The static
counterexample shows why a stiffness floor cannot be inferred from passivity.
The all-derivatives counterexample concerns a local Taylor jet, not identical
time traces on an interval.

### Interpretation corrected and limitations preserved

Chapter 5's two-probe algebra is correct, but its complete transport responses require additional geometric data. The text now states this before the conditioning formulas. It does not claim that two light beams reconstruct a metric from ordinary Maxwell boundary propagation.

The conformal statement is exact for classical test-field Maxwell equations with a fixed current three-form. It does not hold with every index placement, interior clock, or source normalization fixed simultaneously. The energy obstruction assumes the stated flat reference, exterior matching, completeness and Einstein convention. The ANEC condition is conditional, not asserted universally for arbitrary quantum matter.

The nonlinear constitutive theorem concerns every local solution germ and pointwise laws with no derivatives. Its finite matrix is a first-jet test, not a twelve-illumination boundary-reconstruction theorem. Derivative response can contain exact-form freedoms \(dQ[F]\).

## Bibliographic leads

The following are starting points for targeted priority checks, not an exhaustive or newly verified bibliography. Do not claim originality until the primary results and hypotheses are compared.

- C. Doran and A. Lasenby, *Geometric Algebra for Physicists* (Cambridge University Press, 2003).
- J. Dressel, K. Y. Bliokh and F. Nori, *Spacetime algebra as a powerful tool for electromagnetism*, Physics Reports (2015).
- I. Białynicki-Birula, *Electromagnetic vortex lines riding atop null solutions of the Maxwell equations* (2004).
- C. G. Torre, *The spacetime geometry of a null electromagnetic field* (2014).
- G. Kaiser, *Electromagnetic inertia, reactive energy, and energy flow velocity* (2011).
- J. Pohjanpelto and S. C. Anco, [Generalized symmetries of massless free fields on Minkowski space](https://arxiv.org/abs/0801.1892).
- Rainich algebraic and differential reconstruction; Robinson null congruences; Bateman constructions.

- A. Lasenby, C. Doran and S. Gull, [Gravity, gauge theories and geometric algebra](https://arxiv.org/abs/gr-qc/0405033), Phil. Trans. R. Soc. A 356 (1998), 487–582; DOI 10.1098/rsta.1998.0178. Established precedent for rotor connection and curvature.

Verified primary sources for checkpoint 6:

- J. Côté, V. Faraoni and A. Giusti, [Revisiting the conformal invariance of Maxwell's equations in curved spacetime](https://arxiv.org/abs/1905.09968), General Relativity and Gravitation 51, 117 (2019).
- Å. Folkestad and S. Hernández-Cuenca, [Conformal Rigidity from Focusing](https://arxiv.org/abs/2106.09037), Classical and Quantum Gravity 38, 215005 (2021), especially Eq. (3.1) and Theorems 1–2.
- A. Ishibashi, K. Maeda and E. Mefford, [Achronal averaged null energy condition, weak cosmic censorship, and AdS/CFT duality](https://doi.org/10.1103/PhysRevD.100.066008), Physical Review D 100, 066008 (2019), Eq. (3.39): direct prior art for the negative-square averaged-curvature mechanism.
- S. C. Anco and D. The, [Symmetries, conservation laws, and cohomology of Maxwell's equations using potentials](https://arxiv.org/abs/math-ph/0501052), Acta Applicandae Mathematicae 89, 1–52 (2005), Theorem III.1: direct broad precedent for closed local constitutive expressions.
- P. Delsarte, J. M. Goethals and J. J. Seidel, [Spherical codes and designs](https://doi.org/10.1007/BF03187604), Geometriae Dedicata 6, 363–388 (1977), section 5: the established design framework.

No S5/S6 originality claim follows from these precedents or from the new numerical checks. The finite-probe spectral certificate and the quantitative contrast estimates are preserved for their explicit proofs, interpretability and possible further use, with priority unresolved.

Verified primary sources for checkpoint 7:

- Yu. N. Obukhov and F. W. Hehl, [Measuring a piecewise constant axion field in classical electrodynamics](https://arxiv.org/abs/physics/0504172), Physics Letters A 341, 357–365 (2005). Direct precedent for constant bulk-axion invisibility and interface sensitivity to axion differences.
- C. Guo and G. Bal, [Reconstruction of complex-valued tensors in the Maxwell system from knowledge of internal magnetic fields](https://arxiv.org/abs/1308.5872), Inverse Problems and Imaging 8(4), 1033–1051 (2014). A distinct restricted internal-data problem, with rank hypotheses and a two-derivative loss.
- V. Pohjola, [On quantitative Runge approximation for the time harmonic Maxwell equations](https://arxiv.org/abs/2105.15058), Theorems 1.1–1.2. Approximation of same-medium local solutions, quantitative costs and conditional Cauchy stability under explicit positive-definite Lipschitz coefficient hypotheses.
- S. Holman and V. Torega, [Boundary Recovery of Anisotropic Electromagnetic Parameters for the Time Harmonic Maxwell's Equations](https://arxiv.org/abs/2303.06688), DOI 10.1007/s12220-023-01499-0. Boundary recovery and boundary-fixing diffeomorphism nonuniqueness.
- F. W. Hehl, Y. Itin and Yu. N. Obukhov, [On Kottler's path](https://arxiv.org/abs/1607.06159), section 9.4. Wedge-self-adjoint/skewon-free structure is distinct from ordinary port reciprocity.

The exact nine/twelve/fifteen constructions are recorded as derived finite-dimensional results with unresolved priority. No new force law, axion particle, experimentally realized apparatus, general inverse-boundary theorem, or S5/S6 breakthrough is claimed. Their immediate value is a constructive and falsifiable statement about which local data determine which material properties, with exact failures as well as successful inversions.

Verified primary precedents for checkpoint 8:

- G. Bal and G. Uhlmann, [Reconstruction of coefficients in scalar second-order elliptic equations from knowledge of their solutions](https://arxiv.org/abs/1111.5051), Communications on Pure and Applied Mathematics 66 (2013), 1629–1652. Equations (12)–(14) directly precede virtual-node nuisance elimination; theorems 4.1–4.2 precede polynomial internal-field reconstruction and persistence near constant coefficients. No claim that those general methods originated here.
- A. Dargys, [Constitutive relations for electromagnetic field in a form of 6×6 matrices derived from the geometric algebra](https://arxiv.org/abs/1609.04261) (2016). Direct GA constitutive-operator precedent, distinct from priority for the finite protocols.
- The controlled-data audit additionally compares internal current-density and power-density inverse problems, whose observables and preparation counts differ from electric-field or potential data.

The new checkpoint makes a previously conditional local-data proposal concrete for a specified ideal dielectric control model. Its exact sphere solution, simplex conditioning, finite counts and counterexamples are preserved as derived results with unresolved priority. The nearest broad inverse-problem mechanisms have clear prior art. No general hardware realization, unrestricted inhomogeneous recovery theorem, or S5/S6 originality claim follows.

Verified primary precedents for checkpoint 9:

- A. Karlsson and G. Kristensson, [Constitutive relations, dissipation and reciprocity for the Maxwell equations in the time domain](https://lup.lub.lu.se/search/files/6159690/624834.pdf), technical report TEAT-7005, revision 2 (1999), Theorem 4.1 and Appendix D. Direct instantaneous passivity restrictions; their reciprocity condition is a distinct statement.
- V. Perlick, [On the hyperbolicity of Maxwell's equations with a local constitutive law](https://arxiv.org/abs/1011.2536), Journal of Mathematical Physics 52, 042903 (2011). Evolution and constraints; equations (103)–(104) directly contain the pure scalar-skew case after the stated constitutive conversion.
- Yu. N. Obukhov and F. W. Hehl, [On possible skewon effects on light propagation](https://arxiv.org/abs/physics/0409155), Physical Review D 70, 125015 (2004). Equations (53)–(54) contain the scalar law, and equation (74) contains the pure electric-skew propagation obstruction.
- N. L. Gibson, [A Polynomial Chaos Method for Dispersive Electromagnetics](https://sites.science.oregonstate.edu/~gibsonn/Papers/Journal/GibsonJ13.pdf), section 2.2. Standard Maxwell–Debye polarization model; the explicit zero-jet history and earlier-pulse counterexamples are independently derived here.

The constitutive work and propagation mechanisms are established in broader settings. The one-profile inverse, exact temporal resource frontier, norm optima, combined vacuum-class inverse corollary and counterexamples are retained with their full assumptions and unverified priority. This is a constructive and conceptual advance, not an S5/S6 originality claim.

Verified primary precedents for checkpoint 10:

- M. Shinbrot, [On the Analysis of Linear and Nonlinear Dynamical Systems from Transient-Response Data](https://digital.library.unt.edu/ark:/67531/metadc57235/m2/1/high_res_d/19930084000.pdf), NACA TN 3288 (1954), pp. 7–9 and 13–16. Direct precedent for multiplying by method functions, integrating by parts and eliminating initial/final endpoint terms.
- A. E. Pearson and F. C. Lee, [Parameter Identification of Linear Differential Systems via Fourier Based Modulating Functions](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/ADA170169.xhtml), Control–Theory and Advanced Technology 1(4), 239–266 (1985). Authors' abstract explicitly treats finite records without unknown initial/boundary-condition estimation.
- T.-J. Stieltjes, [Recherches sur les fractions continues](https://www.numdam.org/item/AFST_1894_1_8_4_J1_0.pdf), Annales de la Faculté des sciences de Toulouse 8(4), J1–J122 (1894), sections 8 and 24. Positive-pole/moment and Hankel positivity framework for the resonance-mixture continuation.
- B. L. Ho and R. E. Kalman, [Effective construction of linear state-variable models from input/output functions](https://ntrs.nasa.gov/citations/19670049337) (1966), DOI 10.1524/auto.1966.14.112.545. Primary record describes minimal realization from Markov parameters; this record alone is not treated as a detailed proof comparison.

No S5/S6 novelty assessment follows from the present work. The concrete
advance is a closed control-and-identification problem with exact lower
bounds and a new model-order question, presented with reproducible algebra
and unverified publication priority.

Verified primary precedents for checkpoint 11:

- T.-J. Stieltjes, [Recherches sur les fractions continues](https://www.numdam.org/item/AFST_1894_1_8_4_J1_0.pdf) (1894), sections 8, 24 and 55. Positive-pole moments and Hankel positivity; section 55 directly supplies a positive-density moment-indeterminacy precedent.
- R. E. Curto and L. A. Fialkow, [Recursiveness, Positivity, and Truncated Moment Problems](https://hjm.math.uzh.ch/v017n4/0603CURTO.pdf), Houston Journal of Mathematics 17(4), 603–635 (1991). Singular positive moment matrices and finite-support existence/uniqueness.
- G. H. Golub and J. H. Welsch, [Calculation of Gauss Quadrature Rules](https://web.stanford.edu/class/cme335/spr11/S0025-5718-69-99647-1.pdf), Mathematics of Computation 23(106), 221–230 (1969). Jacobi eigenvalues and weights, polynomial exactness and quadrature remainder.
- G. H. Golub and G. Meurant, [Matrices, moments and quadrature](https://www.gerard-meurant.fr/mmq_1993.pdf) (1994), Theorems 3.1–3.2 and 3.4. Direct Gaussian/Radau response-bound and matrix spectral-measure precedents.
- D. Batenkov and Y. Yomdin, [On the Accuracy of Solving Confluent Prony Systems](https://dimabatenkov.info/pdf/batenkov2011accuracy.pdf), SIAM Journal on Applied Mathematics 73(1), 134–154 (2013). Inverse Prony and confluent Vandermonde conditioning. The companion note also compares Liu–Ammari's positive clustered-source results without importing their distinct Fourier measurement rates.

No S5/S6 originality claim follows. The useful advance for this text is a
complete bridge from a Maxwell-controlled field event to exact spectral
counting, geometric closure, bounded-error effective dynamics, incomplete
data prediction and a passive all-orders local obstruction. Classical
mechanisms are credited; priority for the explicit physical specializations
and constants remains unverified.

## Parked research directions

These remain a record of promising possibilities. They are not the active
work queue for the first edition. Resume only as a separately scoped later
investigation or where a specific core error requires one.

1. Replace high derivative estimation with a concrete finite-bandwidth, bounded-current measurement protocol for the positive response certificates. Determine which weighted time integrals provide certified finite-moment or direct Laplace intervals, including truncation, sensor noise and unknown initial memory. Use the present all-derivatives counterexample to select an observable that adds information, and preserve common damping until a separate unequal-damping or matrix-valued extension is proved.
2. Test whether the spatial-kernel/hyperbolicity connection extends to a specified anisotropic positive-energy reference. Do not extrapolate the vacuum sum-of-squares proof to all skewons or all time foliations. Relate any surviving ambiguity to a stable causal dispersive completion.
3. Quantify the nine-voltage inhomogeneous neighborhood or a finite-electrode implementation. Include interior sensor access, charge calibration and boundary-pattern errors. The exact homogeneous sphere result does not supply these apparatus constants.
4. Develop the axion-gradient consistency test: quantify source, coefficient-derivative and mixed-field errors in dp and loop integrals. Compare local reconstruction with interface measurements relative to a calibrated reference.
5. Extend conformal-energy stability to backgrounds with controlled nonzero null curvature, retaining the weighted background-curvature and endpoint terms.
6. Return to quantitative twist and mutual invariants for multiple fields. Preserve complex-multiplier kernel counterexamples and phase compatibility constraints.
7. Investigate derivative and nonlinear response after accounting for exact-form ambiguities. Derive the actual data model before reusing instantaneous nodal cancellations.

## Editorial gates

Develop examples and exercises, verify every proof and normalization, compare against established formulations, add primary bibliographic references and promote reviewed material into the main text. Preserve useful known results regardless of novelty. Research novelty and educational value are separate measures.
