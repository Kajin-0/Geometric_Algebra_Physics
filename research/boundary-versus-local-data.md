# From local constitutive tests to boundary measurements

## Physical question

Suppose a finite collection of local field values and derivatives determines most of a constitutive law. Does sending the same number of waves into an object determine that law from measurements outside it?

There are three separate questions:

1. **Local algebra:** which constitutive coefficients are distinguished by specified field values and derivatives at a point?
2. **Field access:** can a chosen source and boundary apparatus create the needed fields in the actual medium, and can their interior values be measured?
3. **Boundary inversion:** can the constitutive coefficients be recovered from the traces that the apparatus actually records?

The finite-rank calculation in [constitutive-rigidity.md](constitutive-rigidity.md) answers the first question. It does not, by itself, answer the other two. This note gives an exact identity connecting interior contrast with boundary data, an exact obstruction to unrestricted boundary reconstruction, and useful conditions under which a more restricted reconstruction program can proceed.

**Status.** The underlying Green identities, boundary-fixing diffeomorphism ambiguity, Runge approximation, and differentiation-induced instability are established mathematics. The derivations below organize those facts around the project's local constitutive tests. No new boundary uniqueness theorem or experimentally validated reconstruction protocol is claimed.

## 1. What data are being compared?

Work on an oriented four-dimensional spacetime region \(D\), with the book's signature \(+---\). Denote the electromagnetic field-strength two-form by \(F\), the excitation two-form by \(H\), and the physical electric current three-form by \(J\). With an orientation fixed, the usual distinction between twisted and untwisted forms can be suppressed here. Maxwell's equations are

\[
dF=0,\qquad dH=J,\qquad H=K(x)F.
\tag{1}
\]

The constitutive map \(K(x):\Lambda^2\to\Lambda^2\) has 36 real coefficients before material restrictions. It is local and linear in this note. No assertion of passivity, hyperbolicity, or realizability is made for an arbitrary choice of those coefficients. Those properties must be imposed when setting up a physical forward problem.

The current in (1) is a prescribed or measured physical current. Writing down \(d(KF)\) for a trial field does not establish that an apparatus supplied that current.

For a source-free region, a useful geometric boundary data set is

\[
\mathcal C_K
=\big\{(\iota^*F,\iota^*H):dF=0,\ dH=0,\ H=KF\big\},
\tag{2}
\]

where \(\iota:\partial D\hookrightarrow D\) is inclusion. Initial conditions, allowed sources outside the region, and restrictions on accessible boundary components can be added to this definition. An input-output map requires a well-posed forward problem and a specified division into inputs and outputs; the Cauchy data set (2) avoids assuming such a division prematurely.

In a time-domain experiment on \([0,T]\times\Omega\), the full spacetime boundary contains the initial and final time slices as well as the lateral surface \([0,T]\times\partial\Omega\). A spacetime Stokes identity cannot discard the time-slice contributions without a reason.

The four-dimensional two-form \(H\) is not the three-dimensional magnetic field \(\mathbf H\). This distinction matters when comparing (1) with the literature on internal magnetic-field measurements.

## 2. An exact boundary-to-interior identity

### 2.1 The correct adjoint for two-forms

The wedge product of two two-forms is symmetric:

\[
U\wedge V=V\wedge U.
\]

After choosing a nonzero volume form, this defines a nondegenerate bilinear pairing on the six-dimensional space of two-forms. Define the **wedge adjoint** by

\[
(KU)\wedge V=U\wedge K^\dagger V.
\tag{3}
\]

This is an indefinite bilinear adjoint. It is not a Euclidean transpose or a Hermitian adjoint.

In the ordered basis used in the constitutive-rigidity note,

\[
(dx^0\wedge dx^1,dx^0\wedge dx^2,dx^0\wedge dx^3,
dx^2\wedge dx^3,dx^3\wedge dx^1,dx^1\wedge dx^2),
\]

write a two-form as a six-vector \(u=(e,b)\). If \(\mathrm{vol}=dx^0\wedge dx^1\wedge dx^2\wedge dx^3\), then

\[
U\wedge V=u^TPv\,\mathrm{vol},\qquad
P=\begin{pmatrix}0&I_3\\ I_3&0\end{pmatrix},\qquad
K^\dagger=PK^TP.
\tag{4}
\]

The signature of this pairing is \((3,3)\). For complexified fields, (3) and (4) remain bilinear: they contain no complex conjugation.

### 2.2 Derivation with physical sources included

Assume \(F_j=dA_j\) for globally defined one-form potentials on \(D\), and

\[
H_j=K_jF_j,\qquad dH_j=J_j,\qquad j=1,2.
\]

Global exactness holds, for example, on a contractible region. On a region with nontrivial flux topology, potentials may require patches and the corresponding additional terms must be included.

The product rule gives

\[
d(A_1\wedge H_2)=F_1\wedge H_2-A_1\wedge J_2.
\]

Subtracting the same expression with the labels exchanged yields

\[
\boxed{
d(A_1\wedge H_2-A_2\wedge H_1)
=F_1\wedge(K_2-K_1^\dagger)F_2
-A_1\wedge J_2+A_2\wedge J_1.
}
\tag{5}
\]

The only nontrivial algebraic step is

\[
F_2\wedge K_1F_1
=(K_1F_1)\wedge F_2
=F_1\wedge K_1^\dagger F_2.
\]

Stokes' theorem now converts an interior integral into a boundary integral:

\[
\boxed{
\int_{\partial D}(A_1\wedge H_2-A_2\wedge H_1)
=\int_D F_1\wedge(K_2-K_1^\dagger)F_2
-\int_D A_1\wedge J_2
+\int_D A_2\wedge J_1.
}
\tag{6}
\]

All forms on the left are pulled back to the boundary. This is the direct spacetime Green identity. Its derivation is a particularly economical example of the physical value of exterior products and grade-aware differentiation. Differential forms and geometric algebra encode the same exterior operations; neither formalism has an exclusive claim to the identity. Differential-form treatments of electromagnetic reaction and reciprocity long predate this project [1].

### 2.3 Comparing an arbitrary medium with an adjoint medium

To obtain exactly the contrast \(K_2-K_1\) for general 36-parameter maps, use a comparison field satisfying

\[
H_1^{\rm ad}=K_1^\dagger F_1,\qquad dH_1^{\rm ad}=J_1^{\rm ad}.
\]

Since \((K_1^\dagger)^\dagger=K_1\), equation (6) becomes

\[
\boxed{
\int_D F_1\wedge(K_2-K_1)F_2
=\int_{\partial D}(A_1\wedge H_2-A_2\wedge H_1^{\rm ad})
+\int_D A_1\wedge J_2
-\int_D A_2\wedge J_1^{\rm ad}.
}
\tag{7}
\]

In a source-free comparison, the last two terms vanish. If \(K_1=K_1^\dagger\), the same background medium supplies the comparison solution. Otherwise the adjoint solution can be a mathematical solution used in an inversion algorithm; its physical generation has not been established merely by writing (7).

Equation (7) says precisely what boundary pairing measures: a **weighted interior constitutive contrast**. The weights are two actual solutions of the relevant forward and adjoint Maxwell systems. They are not arbitrary independent values of \(F_1\) and \(F_2\) at every point.

Recovering a coefficient from all these weighted integrals requires an additional completeness or controllability argument, together with removal or characterization of the data's ambiguities. An integral identity is a bridge to an inverse problem, rather than a solution of it.

### 2.4 Gauge and boundary qualifications

The potentials in (6) do not make a pointwise potential value into a directly measured quantity. For a closed full boundary,

\[
\int_{\partial D}d\chi\wedge H
=-\int_{\partial D}\chi J.
\tag{8}
\]

Consequently the source-free boundary pairing is unchanged by \(A\mapsto A+d\chi\). With sources meeting the boundary, gauge changes in the boundary and volume terms cancel in the full identity; this follows from \(dJ=0\). A chosen gauge with \(\chi=0\) on the boundary is another convenient option.

To compute the boundary integral from field-strength traces, one must reconstruct a boundary potential in a specified gauge and account for any topological periods. Complete excitation data and only exterior electric/magnetic scattering data are also different data sets.

A useful check is a constant axion shift:

\[
K\mapsto K+aI,\qquad d[(K+aI)F]=d(KF)
\quad (da=0, dF=0).
\tag{9}
\]

The bulk electric-current equations cannot detect this shift. Nevertheless the formal excitation trace changes by \(a\iota^*F\). Whether that shift is measured depends on the excitation convention and the boundary or exterior reference medium. A common constant axion shift applied everywhere is not made observable by introducing an artificial boundary; an interface with a known exterior probes an axion contrast. The integral identity must be used with the actual measurement definition.

## 3. Wedge symmetry is not ordinary port reciprocity

The condition \(K=K^\dagger\) means that the constitutive bilinear form is symmetric. In the standard principal/skewon/axion decomposition, it removes the 15-component skewon part and leaves 20 principal components and one axion component [2].

For blocks \(K=\begin{pmatrix}A&B\\C&D\end{pmatrix}\), equation (4) gives

\[
K=K^\dagger
\quad\Longleftrightarrow\quad
D=A^T,\qquad B=B^T,\qquad C=C^T.
\tag{10}
\]

This condition should be called **wedge symmetry** or **variational symmetry** here. Calling it ordinary electromagnetic reciprocity would silently change the meaning of reciprocity.

For comparison, write a frequency-domain constitutive law in the conventional form

\[
\begin{pmatrix}\mathbf D\\\mathbf B\end{pmatrix}
=
\begin{pmatrix}\varepsilon&\xi\\\zeta&\mu\end{pmatrix}
\begin{pmatrix}\mathbf E\\\mathbf H\end{pmatrix}.
\tag{11}
\]

The usual same-frequency Lorentz source-receiver reciprocity conditions are

\[
\varepsilon^T=\varepsilon,\qquad
\mu^T=\mu,\qquad
\xi^T=-\zeta.
\tag{12}
\]

They are bilinear transpose conditions, not Hermitian conditions. The frequency convention, time-reversal operation, and definitions of the material blocks matter when translating from (10).

An elementary counterexample to conflating the two conditions is an axion/Tellegen coupling. In a conventional three-dimensional notation, let

\[
\mathbf D=\varepsilon\mathbf E+a\mathbf B,
\qquad
\mathbf H=\mu^{-1}\mathbf B-a\mathbf E,
\]

with scalar \(\varepsilon,\mu,a\). Solving for \(\mathbf B\) gives

\[
\mathbf B=\mu\mathbf H+\mu a\mathbf E,\qquad
\mathbf D=(\varepsilon+\mu a^2)\mathbf E+\mu a\mathbf H.
\]

Thus \(\xi=\zeta=\mu a I_3\), which fails (12) when \(a\ne0\). Yet the four-dimensional axion contribution \(aI\) is wedge-symmetric. Hehl, Itin, and Obukhov explicitly distinguish the principal/skewon/axion decomposition from reciprocity and discuss this axion example [2, pp. 41–42, Eqs. (112)–(116)].

The spacetime identity (7) remains valid. A reduction to a conventional harmonic reciprocity formula must retain the temporal contributions or make the appropriate paired-frequency/adjoint construction. The word “adjoint” is incomplete until its pairing and boundary conditions have been specified.

## 4. An exact obstruction: an interior deformation can leave all boundary data unchanged

### 4.1 Proposition

Let \(\varphi:D\to D\) be a smooth orientation-preserving diffeomorphism equal to the identity in an open collar of the entire measured boundary. Define the transformed constitutive map on sections by

\[
\widetilde K
=\varphi^*\circ K\circ(\varphi^{-1})^*.
\tag{13}
\]

If \((F,H,J)\) obeys (1), then

\[
\widetilde F=\varphi^*F,\qquad
\widetilde H=\varphi^*H,\qquad
\widetilde J=\varphi^*J
\tag{14}
\]

obeys the transformed Maxwell system with law \(\widetilde K\).

**Proof.** Pullback commutes with exterior differentiation:

\[
d\widetilde F=\varphi^*(dF)=0,
\qquad
d\widetilde H=\varphi^*(dH)=\widetilde J.
\]

Equation (13) gives \(\widetilde H=\widetilde K\widetilde F\). Because \(\varphi\) is exactly the identity in the collar, \(\widetilde F=F\), \(\widetilde H=H\), and \(\widetilde K=K\) there. The inverse diffeomorphism supplies the inverse correspondence between solution sets. In particular,

\[
\boxed{\mathcal C_{\widetilde K}=\mathcal C_K}
\tag{15}
\]

for the source-free data set, although generally \(\widetilde K\ne K\) in the interior. \(\square\)

The collar condition is stronger than fixing only boundary points. It makes equality of all boundary field traces and all collar derivatives immediate. The ambiguity therefore survives ideal noiseless measurements with arbitrarily many boundary illuminations and arbitrarily fine boundary resolution.

### 4.2 This need not involve a singular cloak

Take a smooth vector field \(X\) supported strictly inside \(D\), and let \(\varphi_s\) be its flow for small \(s\). The transformation is smooth, invertible, and exactly the identity near the boundary. A small interior shear is sufficient to change a generic constitutive law in the fixed laboratory coordinate representation.

For vacuum,

\[
K=\star_g,
\qquad
\widetilde K=\star_{\varphi^*g},
\tag{16}
\]

by naturality of the Hodge star. If \(g\) is Minkowski, \(\varphi^*g\) is still intrinsically flat. If laboratory geometry is held fixed instead, the same transformed response is interpreted as an anisotropic material law in that geometry. Boundary electromagnetism alone does not supply an independent calibration of interior coordinates.

For a static spatial deformation \(\varphi(t,x)=(t,\psi(x))\), identity in a spatial boundary collar gives identical lateral boundary data. Zero initial fields are preserved even though \(\psi\) need not be the identity on the interior of the initial slice. For an identity on the complete boundary of a finite spacetime cylinder, choose the generating vector field to vanish near both time slices as well.

This is the established boundary-fixing diffeomorphism ambiguity of anisotropic inverse electromagnetism. Kurylev, Lassas, and Somersalo characterize the nonuniqueness in their scalar-impedance anisotropic setting [3]. Holman and Torega explicitly exhibit its role in time-harmonic anisotropic boundary recovery [4]. These papers do not establish an unrestricted recovery theorem for every 36-parameter law.

### 4.3 The linearized boundary problem has an exact kernel

Suppose a well-defined boundary response map \(\mathcal R(K)\) is differentiable for the chosen material class. Differentiating (13) along an interior flow gives

\[
\delta K=[\mathcal L_X,K]
=\mathcal L_X\circ K-K\circ\mathcal L_X.
\tag{17}
\]

Although \(\mathcal L_X\) differentiates a field, the derivative-of-field terms in this commutator cancel: \(\delta K\) is a pointwise constitutive variation. Equation (15) implies

\[
\boxed{D\mathcal R(K)[\mathcal L_X,K]=0.}
\tag{18}
\]

For generic interior shears this variation is nonzero. Thus the unrestricted spatially varying inverse boundary problem has genuine zero sensitivity directions. Increasing the number of external illuminations cannot produce a positive smallest singular value on a parameter space containing these directions.

This is stronger than a statement about poor signal-to-noise ratio: distinct laws can give exactly the same complete boundary response. It is compatible with the local rank theorem because the theorem compares field jets in the same calibrated interior coordinates, while (14) transforms the interior fields as well as the law.

### 4.4 Fixed internal sources can break this ambiguity

Equation (14) transforms the current too. Therefore it does **not** prove equality of experiments that keep an arbitrary calibrated interior current \(J\) fixed in laboratory coordinates.

The exact same-source conclusion follows when

\[
\varphi^*J=J.
\tag{19}
\]

This includes the source-free interior and sources supported entirely in the collar where \(\varphi\) is the identity. A collection of calibrated interior drives can destroy part or all of this symmetry. Measurements of the interior field in independently calibrated coordinates provide another way to distinguish the transformed experiments.

No claim that the boundary gauge survives every internal-source experiment should be drawn from (15). Conversely, simply knowing that an experimental current exists does not remove the gauge: its spatial distribution and calibration must be part of the specified data.

## 5. Why Runge approximation does not create arbitrary vacuum test fields in an unknown medium

The twelve first-jet tests in the constitutive-rigidity note use prescribed vacuum-compatible jets. The fact that a vacuum field is available mathematically does not make it a source-free solution of the unknown constitutive law.

There is a short exact test of any proposed Runge argument. Suppose \(G_n\) are source-free fields for a fixed unknown \(K\), and

\[
G_n\longrightarrow F_{\rm target}
\quad\text{in }C^1(U)
\]

on a neighborhood \(U\), with \(K\in C^1(U)\). Since \(d(KG_n)=0\), continuity gives

\[
d(KF_{\rm target})=0.
\tag{20}
\]

A target with nonzero constitutive residual cannot be approximated arbitrarily well in this sense by source-free solutions of that medium. In fact, suitable local \(L^2\) convergence is already enough to pass this equation to the distributional limit.

Runge approximation says, under hypotheses, that **local solutions of a particular Maxwell system** can be approximated by global solutions of that same system with appropriately supported boundary inputs. It does not replace the local solution space by the vacuum solution space.

Pohjola's quantitative theorem assumes a bounded Lipschitz domain, symmetric uniformly positive definite real \(\varepsilon,\mu\in W^{1,\infty}\), and a fixed frequency with a well-posed electric tangential-boundary problem [5]. Inputs can be supported in a nonempty open boundary set \(\Gamma\). The target region \(A\Subset\Omega\) has Lipschitz boundary and connected exterior \(\Omega\setminus\overline A\). Targets are same-medium Maxwell solutions with additional \(L^p\), \(p>2\), integrability.

Writing \(u=(\mathbf E,\mathbf H)\), Theorem 1.1 gives local \(H(\mathrm{curl})\) approximation error \(O(j^{-1})\) and

\[
\|u_j\|_{H(\mathrm{curl};\Omega)^2}
\le C\exp(Cj^{2/m})\|u\|_{L^2(A)^6},
\qquad C,m>0.
\tag{21}
\]

This is an upper bound on the cost of a construction, not a theorem that every experiment must incur exactly that growth. It nevertheless supplies no uniform low-cost guarantee. Moreover, \(H(\mathrm{curl})\) approximation is not automatically pointwise control of all first derivatives. A first-jet application needs additional regularity and a separate estimate upgrading the approximation to the required data norm.

Its Theorem 1.2 gives conditional logarithmic Cauchy stability with an a priori interior field bound.

## 6. A local singular value does not include the cost of measuring derivatives

The twelve-probe algebraic estimate uses ideal local output data and the specified coefficient norms. Its condition number \(\sqrt{4+2\sqrt2}\approx2.6131\) concerns that finite matrix on its observable quotient. It does not include the stability of recovering the input field derivatives from a detector's measurements.

For a simple example, assume independent errors of standard deviation \(\sigma\) in three field samples at \(x-h,x,x+h\). The centered first and second differences have noise standard deviations

\[
\operatorname{sd}\!\left[\frac{f(x+h)-f(x-h)}{2h}\right]
=\frac{\sigma}{\sqrt2\,h},
\]

\[
\operatorname{sd}\!\left[\frac{f(x+h)-2f(x)+f(x-h)}{h^2}\right]
=\frac{\sqrt6\,\sigma}{h^2}.
\tag{22}
\]

These are elementary variance calculations, not a model of every detector. They show why reducing the sampling interval can amplify noise even when the coefficient matrix is well conditioned. With sufficiently smooth fields, both difference formulas have an \(O(h^2)\) truncation bias; choosing the resolution requires a bias-noise tradeoff.

A concrete Maxwell inverse result displays this issue directly. Guo and Bal recover a complex symmetric admittivity tensor \(\gamma=\sigma+i\omega\varepsilon\) from internal magnetic fields, with known constant isotropic magnetic permeability and local rank hypotheses [6]. Their setup uses a smooth bounded spatial domain, smooth uniformly elliptic permittivity and conductivity, and a fixed nonresonant frequency \(\omega>0\). Their stability estimate loses two derivatives: coefficient errors of order \(s\) are controlled by magnetic-field errors of order \(s+2\). Their constructive near-scalar results use six suitable full vector magnetic fields; broader anisotropic local results use redundant measurements and Runge approximation. These are internal-data results for a restricted constitutive class.

All components of the internal magnetic field are required. Their work supplies a constructive precedent with explicit data and conditioning assumptions.

### Optional example: exponential loss before differentiation

Even in a uniform lossless medium, field continuation can amplify errors exponentially. Use phasors with time dependence \(e^{-i\omega t}\), put \(k^2=\omega^2\mu\varepsilon\), and choose \(q>k\). The source-free field

\[
\mathbf E=(0,1,0)e^{iqx-\alpha z},\qquad
\mathbf H=\frac1{\omega\mu}(-i\alpha,0,q)e^{iqx-\alpha z},
\qquad
\alpha=\sqrt{q^2-k^2}
\tag{23}
\]

satisfies

\[
\nabla\times\mathbf E=i\omega\mu\mathbf H,
\qquad
\nabla\times\mathbf H=-i\omega\varepsilon\mathbf E.
\]

Both fields, and their tangential traces on planes of constant \(z\), shrink by \(e^{-\alpha d}\) over distance \(d\). Reconstructing the amplitude at \(z=0\) from the trace at \(z=d\) multiplies its absolute noise by \(e^{\alpha d}\). A polynomial derivative weight in \(q\) cannot cancel that exponential factor.

This is an exact continuation example, not a proof that every complete-boundary inverse experiment has the same singular spectrum. It is enough to show why a local algebraic constant cannot provide a universal detector-to-coefficient stability constant independent of geometry and bandwidth.

## 7. A realizable research route

There are two coherent ways to continue. They require different data and should be developed as distinct protocols.

**A. Calibrated local reconstruction.** Specify a homogeneous or locally controlled constitutive class; generate known physical currents; measure the actual interior fields and their needed derivatives in calibrated coordinates. Form the reconstruction matrix from those measured fields. Check its smallest observable singular value and propagate current, field, and derivative uncertainties. When the law varies in space or time, its derivatives enter \(d(KF)\); matched field values or another explicit treatment of those nuisance terms is required. The source-calibrated first-jet work addresses this route. It can determine a constitutive scale that source-free bulk tests leave undetermined, while a global constant axion remains invisible to the same bulk-current equations.

**B. A restricted boundary inverse problem.** Begin with a material class for which a well-posed forward problem and an appropriate uniqueness theorem are available, or a specified finite-dimensional model whose remaining symmetries have been removed. Isotropic coefficients with known geometry, or suitably restricted anisotropic classes, are natural starting points. Use (7) to derive sensitivities in terms of actual forward and adjoint solutions, then choose boundary drives and measure the sensitivity matrix of the declared apparatus. Establish its rank and noise amplification for the actual parameter model. A prior theorem concerning a different material class or a different data set cannot supply this step automatically.

Kenig, Salo, and Uhlmann provide primary examples of boundary uniqueness results in specific admissible anisotropic geometries and coefficient classes [7]. Their theorem is not unrestricted uniqueness for arbitrary tensor fields. Guo and Bal provide an especially relevant route when internal magnetic data are available [6].

The useful bridge to experiment is therefore a chain of checked statements:

\[
\text{admissible material class}
\ \longrightarrow\ \text{actual controllable solutions}
\ \longrightarrow\ \text{specified measured data}
\ \longrightarrow\ \text{rank and stability}.
\]

The present note proves the integral identity and the exact ambiguity. It identifies relevant existing theorems and their assumptions. It leaves quantitative reconstruction from a concrete boundary apparatus open.

## 8. Exercises and checks

1. Starting from \(U\wedge V=u^TPv\,\mathrm{vol}\), derive (4). Verify that the vacuum matrix \(J_0=\begin{pmatrix}0&I_3\\-I_3&0\end{pmatrix}\) satisfies \(J_0^2=-I_6\) and \(J_0^\dagger=J_0\), despite \(J_0^T=-J_0\).
2. Redo the product-rule calculation in (5), keeping the degree of every form visible. Explain why the current terms have the displayed signs.
3. For a smooth compactly supported interior vector field, verify that its flow leaves a full boundary collar fixed. Show that a source supported in that collar is unchanged by pullback.
4. Explain why a fixed known magnetic permeability can remove many of the transformations allowed when both permittivity and permeability are unrestricted. Identify which assumption changed.
5. Verify both curls in (23). Given an amplitude dynamic range \(R\), show that resolving a single such mode across distance \(d\) requires \(\sqrt{q^2-k^2}\,d\lesssim\log R\) in this simple model.
6. Explain why a local target field with \(d(KF_{\rm target})\ne0\) cannot be approximated in \(C^1\) by source-free solutions of that same \(K\), no matter how many boundary controls are available.

## Primary references and scope

1. **Georges A. Deschamps**, “Electromagnetics and Differential Forms,” *Proceedings of the IEEE* **69**(6), 676–696 (1981), especially Section IV-A. [Primary article PDF](https://faculty.washington.edu/seattle/physics544/2011-lectures/deschamps.pdf). An early direct differential-form presentation of electromagnetic reciprocity and its Stokes-theorem derivation. It is a precedent for the method, not a claim that every general-constitutive identity above appears there verbatim.
2. **Friedrich W. Hehl, Yakov Itin, and Yuri N. Obukhov**, “On Kottler's path: origin and evolution of the premetric program in gravity and in electrodynamics” (2016), [arXiv:1607.06159](https://arxiv.org/abs/1607.06159), particularly Section 9 and pp. 41–42, Eqs. (112)–(116). Constitutive decomposition, source-receiver reciprocity, and the distinction between reciprocity and principal/skewon/axion pieces.
3. **Yaroslav Kurylev, Matti Lassas, and Erkki Somersalo**, “Maxwell's Equations with Scalar Impedance: Direct and Inverse Problems” (2002 preprint), [arXiv:math/0212291](https://arxiv.org/abs/math/0212291). Dynamic anisotropic inverse problem in the scalar-impedance class; reconstruction of the travel-time metric and impedance and characterization of the corresponding coordinate ambiguity. The later article is “Maxwell's equations with a polarization independent wave velocity: Direct and inverse problems,” *Journal de Mathématiques Pures et Appliquées* **86** (2006), 237–270, [publisher record](https://www.sciencedirect.com/science/article/pii/S0021782406000092).
4. **Sean Holman and Vasiliki Torega**, “Boundary Recovery of Anisotropic Electromagnetic Parameters for the Time Harmonic Maxwell's Equations,” [arXiv:2303.06688](https://arxiv.org/abs/2303.06688); published article [DOI:10.1007/s12220-023-01499-0](https://doi.org/10.1007/s12220-023-01499-0). Real anisotropic permittivity and permeability on a three-dimensional manifold; boundary-fixing diffeomorphism nonuniqueness and conditional boundary-jet recovery. Theorem 2 and its proof make the invariance explicit.
5. **Valter Pohjola**, “On quantitative Runge approximation for the time harmonic Maxwell equations,” [arXiv:2105.15058v2](https://arxiv.org/abs/2105.15058), Theorems 1.1 and 1.2. [Full text](https://arxiv.org/html/2105.15058v2). Positive definite symmetric Lipschitz coefficients, a nonresonant/well-posed fixed-frequency boundary problem, quantitative approximation of same-medium local solutions, and conditional Cauchy stability.
6. **Chenxi Guo and Guillaume Bal**, “Reconstruction of complex-valued tensors in the Maxwell system from knowledge of internal magnetic fields,” *Inverse Problems and Imaging* **8**(4), 1033–1051 (2014), [DOI:10.3934/ipi.2014.8.1033](https://doi.org/10.3934/ipi.2014.8.1033), [arXiv:1308.5872](https://arxiv.org/abs/1308.5872). [Full text](https://arxiv.org/html/1308.5872v2). Symmetric complex admittivity with known constant scalar permeability; internal full-vector magnetic data, local rank conditions, two-derivative loss, and restricted six-measurement reconstruction statements.
7. **Carlos E. Kenig, Mikko Salo, and Gunther Uhlmann**, “Inverse problems for the anisotropic Maxwell equations,” *Duke Mathematical Journal* **157**(2), 369–419 (2011), [arXiv:0905.3275](https://arxiv.org/abs/0905.3275), [DOI:10.1215/00127094-1272903](https://doi.org/10.1215/00127094-1272903). Boundary uniqueness in admissible anisotropic settings, not for arbitrary 36-parameter constitutive laws.
