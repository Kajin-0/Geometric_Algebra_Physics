---
title: "Geometric Algebra and Quantum Mechanics"
subtitle: "Learning physics through states, phases, and operations"
date: "Volume II - First edition - Version 1.0.0 - 13 December 2026"
lang: en-US
---

# Before you begin: learn physics by choosing an operation {#reading}

What can a mathematical representation help you notice? This book approaches geometric algebra through that question. It begins with a familiar physical system, a spin one-half degree of freedom, and introduces an algebraic operation when it answers a concrete question about the state.

The goal is to learn a habit of reasoning: choose an operation, carry it out, identify the physical information it exposes, and state the assumptions that make the interpretation valid. A shorter formula is useful when it makes that chain easier to see.

## Who is this book for? {#reading-who-is-this-book-for}

The intended reader knows introductory quantum mechanics and is comfortable with complex amplitudes, inner products, two-by-two matrices, probability and expectation values, basic differentiation and integration, and the Schrödinger equation. Familiarity with elementary electromagnetism helps in chapters 3 and 7. No previous course in geometric algebra or differential geometry is required.

The opening chapter constructs the necessary three-dimensional geometric algebra and its Pauli-matrix representation. Later chapters explain each enlargement of the mathematical setting: from a spin alone to a moving spinor, from one subsystem to a tensor product, and from a local derivative identity to an operator with boundary conditions.

This is a conceptually organized companion to quantum mechanics. The Born rule, state space, tensor-product composition, and appropriate dynamical laws are physical inputs. The book shows what geometric manipulations reveal after those inputs have been specified. It does not claim that real algebra alone selects all the postulates of quantum theory.

## The route through seven questions {#reading-the-route-through-seven-questions}

Read the chapters in order on a first pass. Each core chapter contains a guiding question, a worked central example, two illuminating comparisons and six exercises. Complete solutions follow the main text.

| Chapter | Physical question | Main operation | A conclusion to understand |
|---|---|---|---|
| [1. State geometry](#ch1) | What does a spin direction retain and discard? | Rotor sandwich, projector, density square | Quotienting global phase, dephasing and ensemble averaging remove different information |
| [2. Quantum phase](#ch2) | What do cyclic comparisons reveal? | Ordered products and parallel transport | Pairwise probabilities can miss orientation and geometric phase |
| [3. Operator squares](#ch3) | Where do dispersion and magnetic spin terms enter? | Factorization with noncommuting derivatives | The antisymmetric part of a kinetic square retains magnetic curvature |
| [4. Uncertainty](#ch4) | What prevents simultaneous sharp values? | Centered products and a Gram determinant | Covariance and commutator expectation jointly constrain preparation spreads |
| [5. Evolution](#ch5) | What does unitary motion preserve? | Differentiation and rotor evolution | Purity, energy conservation and projective speed answer distinct questions |
| [6. Combining systems](#ch6) | What does entanglement change locally? | Tensor products, reductions and correlations | A pure joint state can have mixed reductions; correlations contain information absent locally |
| [7. Local phase and electromagnetism](#ch7) | How should nearby phases be compared? | Covariant derivative, curvature and holonomy | A locally removable potential can leave a global boundary twist; ray variation contributes kinetic energy |

Chapter 2's controlled-comparison paragraph gives an operational preview of an auxiliary system. Its formal tensor-product setting is developed in chapter 6; the intervening geometric-phase derivation can be followed directly using projectors and overlaps.

The [closing capstone](#capstone) uses one charged spinor on a flux-threaded ring to connect these conclusions. Its six answer checks include states with zero current but changing conditional spin, states with nonzero current but a stationary ray, and a mixed preparation that reproduces selected observations of an entangled state.

## Three representations, with an explicit bridge {#reading-three-representations-with-an-explicit-bridge}

The same two-level spin calculation may appear in three forms:

| Description | Object | What it makes easy to inspect |
|---|---|---|
| Geometric algebra | Vectors, bivectors, rotors and projectors in $\mathrm{Cl}(3,0)$ | Orientation, rotation, symmetric and antisymmetric products |
| Column-spinor representation | Complex two-component vectors and Pauli matrices | Amplitudes, components and comparison with standard courses |
| Density-operator representation | $\rho=(1+\mathbf r\cdot\boldsymbol\sigma)/2$ | Mixed states, accessible statistics and partial traces |

These descriptions are related explicitly. A single three-dimensional rotor represents a pure qubit after a reference ket is chosen. An arbitrary mixed state requires a density operator. Composite systems require the tensor-product bridge in chapter 6. A wavefunction that also depends on position carries more information than a spin-only Bloch vector.

Watch the side on which an operation acts. A physical spin rotation is a left rotor action. A column-spinor phase becomes a right action by the fixed reference bivector in the even-GA representation. Chapter 1 derives the distinction; the convention reference keeps it available later.

## A practical way to work through a section {#reading-a-practical-way-to-work-through-a-section}

Before following an equation, say what is being held fixed: the prepared state, its phase convention, the measuring axis, the potential, or the operator domain. Then identify the operation. Are you squaring a density, multiplying projectors in an order, tracing a subsystem, commuting derivatives, or evolving with a Hamiltonian?

After the calculation, ask what the result lets you predict. A purity is a state property. A probability needs a specified measurement. A loop phase needs a comparison prescription. A kinetic-energy identity needs a Hamiltonian or quadratic form. Finally, check one limiting case and one case in which a required assumption fails.

The worked exercises follow this pattern. They include prediction, derivation, translation, counterexample, assumption checking and transfer to a new setting. Attempt the problem before reading its solution; the full derivations are supplied so that an incorrect sign or hidden assumption can be located.

## Four distinctions to keep visible {#reading-four-distinctions-to-keep-visible}

**Local and global.** A differential identity holds where its fields are smooth. A statement about a ring, a closed surface or a wavefunction domain also needs global information. Chapter 7 makes the difference operational through a flux-dependent spectrum.

**Pure and mixed.** A unit Bloch direction describes a pure spin ray. Shortening the Bloch vector changes the density and its purity. A reduction of a pure composite state can be mixed, and the same reduced state can also arise from a separable mixture. Joint information decides which preparation is present.

**Identity and dynamics.** Multiplying operators or decomposing a derivative can produce an exact identity. Choosing a Hamiltonian, asserting autonomous dynamics in a selected family, or making an adiabatic approximation is a further step. The capstone calculates the perpendicular residual that tests such a projection.

**Representation and physical input.** Geometric algebra reveals useful relations among established quantities. Equivalent matrix, vector and differential-form descriptions can reproduce the same predictions. The educational aim is to make the relations and their physical meaning easier to discover and remember.

## What completion means {#reading-what-completion-means}

By the end, you should be able to translate a pure spinor into a rotor and projector, retain phase information in ordered products, square a kinetic operator without losing commutators, evaluate a full preparation-uncertainty gap, distinguish conserved state geometry from energy conservation, reduce a composite state correctly, and track both local curvature and global phase consistency.

The seven chapters, 42 worked exercise solutions, convention reference and closing capstone form the complete course. More general Dirac geometry, many-body theory and research extensions are possible subsequent subjects; they are not prerequisites left unfinished here.

Keep the [convention reference](#conventions) nearby when comparing sources. In particular, this volume uses $\mathcal A_{\mathrm B}=-i\langle u|du\rangle$, so horizontal geometric phase has the sign $-\oint\mathcal A_{\mathrm B}$. The definitions, rather than an isolated remembered sign, determine every calculation.


# 1. The geometry of a state {#ch1}

**Guiding question.** Two preparations give the same probabilities in a Stern–Gerlach experiment. Are they necessarily the same quantum state? What operation would reveal the difference?

This chapter assumes the state and Born postulates of elementary quantum mechanics, and introduces the geometric algebra needed for a two-level spin system. No claim is made that those postulates follow from classical geometry. We consider the spin degree of freedom only; orbital and environment variables are excluded or have already been traced out.

## 1.1 From a rotation plane to a spinor {#ch1-11-from-a-rotation-plane-to-a-spinor}

Take three orthonormal Euclidean vectors $e_1,e_2,e_3$. The geometric product is $ab=a\cdot b+a\wedge b$, and the oriented volume element is $I=e_1e_2e_3$. Then $I^2=-1$, $I$ commutes with all elements, and $ab=a\cdot b+I(a\times b)$. Euclidean reversion reverses the order of factors; it fixes vectors, negates bivectors and negates $I$. It is different from spacetime reversion applied to the relative vectors of volume I.

The Pauli matrices supply a faithful real-algebra representation of $\mathrm{Cl}(3,0)$: $e_1$ maps to $X$, $e_2$ to $Y$, $e_3$ to $Z$, and $I$ to $i$ times the identity, where

$$
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\qquad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

These matrices obey the same product rule. The eight real dimensions of the algebra correspond to those of all complex two-by-two matrices. In this representation Euclidean reversion becomes Hermitian adjoint. The complex trace of any element is twice its scalar plus $i$ times twice its pseudoscalar coefficient.

An even element has four real coefficients:
$$R=a+I(be_1+ce_2+de_3),\qquad R\widetilde R=a^2+b^2+c^2+d^2.$$
To verify the norm, multiply $(a+Iv)(a-Iv)=a^2+v^2$, where $v=be_1+ce_2+de_3$. A normalized $R$ is a rotor. Multiplication on the reference ket $|+z\rangle$ gives
$$|\psi\rangle=R|+z\rangle=(a+id,-c+ib)^T.$$
The ket notation in this equation means action in the matrix representation. Conversely for amplitudes $\alpha,\beta$, $a=\operatorname{Re}\alpha$, $d=\operatorname{Im}\alpha$, $c=-\operatorname{Re}\beta$, and $b=\operatorname{Im}\beta$. Every normalized pair corresponds uniquely to a rotor for the chosen reference ket; this is not an assertion that all higher-dimensional quantum states are single three-dimensional rotors.

The reference projector is $P_+=(1+e_3)/2$. Multiplying on both sides gives
$$\rho=RP_+\widetilde R=(1+n)/2,\qquad n=Re_3\widetilde R.$$
The result corresponds to $|\psi\rangle\langle\psi|$, since $P_+$ is the matrix $\operatorname{diag}(1,0)$. Also $n^2=1$ by cancellation of adjacent inverse rotors. The sandwich extracts a unit direction from the three real parameters of a normalized spinor. What is lost?

Right-multiply $R$ by $\exp(Ie_3\alpha)$. This unit rotor commutes with $e_3$, so $n$ remains unchanged. Its action on the reference ket is $\exp(i\alpha)$. Conversely if $R$ and $S$ give the same $n$, the relative rotor $R^{-1}S$ commutes with $e_3$. In the even basis only $1$ and $Ie_3$ commute with $e_3$; normalization thus makes it $\exp(Ie_3\alpha)$. This is exactly the ray equivalence: the lost parameter is global phase, not an independent observable of an isolated spin.

A left rotor $U=\exp(-Im\theta/2)$ instead rotates the state about unit $m$ through angle $\theta$. Multiplying out both sides gives the usual rotation, with in-plane sine and cosine of $\theta$ from the half-angles in $U$. At $\theta=2\pi$, $U=-1$; the ray is unchanged, while the spinor representative changes sign. Only a relative sign with a coherent reference can affect interference. Neither description treats spin as a literal spinning classical body.

## 1.2 What does the square of a density operator reveal? {#ch1-12-what-does-the-square-of-a-density-operator-reveal}

A statistical ensemble with probabilities $w_j$ and pure-state projectors $P_j$ has density operator $\rho=\sum_j w_jP_j$. Probabilities are nonnegative and sum to one. Therefore
$$\rho=(1+r)/2,\qquad r=\sum_j w_j n_j.$$
The weighted vector can be shorter than one. More generally every Hermitian trace-one two-by-two matrix has this form because the identity and three Pauli matrices span the real Hermitian matrices. The requirement of positivity is precisely $|r|\le1$: the eigenvalues are $(1+|r|)/2$ and $(1-|r|)/2$, from $r^2=|r|^2$. Conversely a vector in the closed unit ball is a convex combination of antipodal pure directions with these weights (at zero choose any axis). This proves the Bloch ball characterization, not just a drawing.

Square the operator:
$$\rho^2=\tfrac14(1+2r+|r|^2),\qquad \rho^2-\rho=\tfrac14(|r|^2-1).$$
The scalar on the right multiplies the identity. The trace gives
$$\operatorname{tr}\rho^2=(1+|r|^2)/2.$$
The purity is one exactly on the sphere; at the center it is one half. A mixed state cannot be a single unit-rotor sandwich of $P_+$, since this would retain idempotence. The square measures something a normalized direction alone would discard. In particular $r=0$ has no direction to normalize.

The Born rule for ideal spin measurement along unit $m$ uses projectors $P_{+m}=(1+m)/2$ and $P_{-m}=(1-m)/2$. Taking the trace of their products,
$$p_\pm=\operatorname{tr}(\rho P_{\pm m})=(1\pm r\cdot m)/2.$$
Thus the spin expectation along $m$ is $(\hbar/2)r\cdot m$. Three calibrated axes suffice for reconstructing $r$ from repeated preparations: $r_i=2p_{+e_i}-1$. This is not a three-shot guarantee, and the three components are not simultaneous sharp spin values. Sampling uncertainty and experimental calibration matter.

## 1.3 Worked anchor: same populations, different physics {#ch1-13-worked-anchor-same-populations-different-physics}

Prepare the coherent ket
$$|\psi\rangle=\sqrt p\,|+z\rangle+e^{i\phi}\sqrt{1-p}\,|-z\rangle,\quad 0\le p\le1.$$
Compare it with the mixture having weights $p$ and $1-p$ on the same basis states. Multiplying the ket by its adjoint yields
$$\rho_{\rm coh}=\begin{pmatrix}p&\sqrt{p(1-p)}e^{-i\phi}\\\sqrt{p(1-p)}e^{i\phi}&1-p\end{pmatrix}.$$
The mixture is the same diagonal without off-diagonal entries. In GA:
$$r_{\rm coh}=2\sqrt{p(1-p)}(\cos\phi\,e_1+\sin\phi\,e_2)+(2p-1)e_3,\qquad r_{\rm mix}=(2p-1)e_3.$$
Both have the same $z$ projection. The difference is the entire transverse vector, which records the relative amplitude phase. The transverse vector vanishes at $p=0$ or $1$, where relative phase is undefined and irrelevant. Otherwise the phase is determined by the transverse direction, not a hidden additional degree beyond the full pure-state Bloch vector.

At $p=1/2$ and $\phi=0$, $r_{\rm coh}=e_1$, $r_{\rm mix}=0$. Measurement along $x$ gives probabilities $1$ and $1/2$ respectively; along $z$ both give $1/2$. Measuring along $y$ would also give identical probabilities for this particular phase. Changing $\phi$ to $\pi/2$ rotates the transverse direction to $e_2$, so now $y$ distinguishes the preparations.

The operation that discards coherence in the $z$ basis can be written without a matrix:
$$\mathcal D_m(\rho)=P_{+m}\rho P_{+m}+P_{-m}\rho P_{-m}=\tfrac12(\rho+m\rho m).$$
It is the ideal nonselective projective measurement, or complete dephasing in that basis. The equality follows by expanding both sandwiches; the cross terms cancel. The identity $mrm=2(m\cdot r)m-r$, for unit $m$, follows from $mr+rm=2m\cdot r$. Thus
$$\mathcal D_m(\rho)=\tfrac12[1+(r\cdot m)m].$$
It is orthogonal projection of the Bloch vector onto the measurement axis. Unlike a rotor, this operation is generally irreversible as a map on the reduced state. A selective measurement with a known outcome has a different conditional state; no outcome record is retained in this formula.

The purity loss is exactly
$$\operatorname{tr}\rho^2-\operatorname{tr}\mathcal D_m(\rho)^2=\tfrac12|r\wedge m|^2,$$
where the wedge norm is the positive Euclidean area norm, not its Clifford square. Here a geometric area measures the component of information erased by the chosen measurement basis.

How large a change in any spin outcome probability can that loss cause? Let $d=r-(r\cdot m)m$. For any unit axis $k$ the probability difference is $d\cdot k/2$, so its maximum absolute value is $|d|/2$, attained along $d/|d|$ if nonzero. If $d=0$ every axis gives equal probabilities. This maximum is also the trace distance between the states: the difference operator is $d/2$, with eigenvalues $\pm|d|/2$, so half the sum of absolute eigenvalues is $|d|/2$. More generally any two qubit densities have trace distance $D=|r-s|/2$. This is the maximum over all measurement events, not just spin measurements: a positive effect $E$ with $0\le E\le1$ has diagonal entries between zero and one in the eigenbasis of the difference, so the trace of its product with the difference has magnitude at most $D$. The positive-eigenvalue projector attains it.

For equal prior probabilities of the two preparations, the optimum single-copy binary decision succeeds with $(1+D)/2$; label the positive-difference outcome as the first state. With the equatorial pure state and maximally mixed state, $D=1/2$, so the optimum is $3/4$, not certainty. The statistics become distinguishable by repeated preparations. In general for dephasing,
$$\Delta\mathrm{purity}=2D^2,\qquad D=\tfrac12|r\wedge m|.$$
This is an exact qubit identity. It is basis dependent, not a general definition of coherence in arbitrary dimension.

For a less symmetric example, take $r=(3e_1+4e_3)/5$. Dephasing along $z$ leaves $4e_3/5$. Purity falls from $1$ to $41/50$, trace distance is $3/10$, and optimal discrimination succeeds with $13/20$ for equal priors. These three measures refer to different questions but are controlled by the same omitted transverse component.

## 1.4 Two contrasts: lost measurement information and lost preparation information {#ch1-14-two-contrasts-lost-measurement-information-and-lost-preparation-information}

First, a single measured probability defines a disk in the Bloch ball. If the measured $z$ expectation is $z_0$, the compatible states have $r_z=z_0$ and $r_x^2+r_y^2\le1-z_0^2$. At $z_0=0$ the disk contains pure equatorial states and the maximally mixed center. Its maximum pairwise trace distance is $\sqrt{1-z_0^2}$, attained at opposite boundary points of the disk. At $|z_0|=1$ only one state remains. Two specified spin probabilities can therefore leave substantial ambiguity; three independent calibrated axes remove it. A single probability is not a state.

Second, even knowing the complete density does not determine the ensemble of pure preparations. For instance $(P_{+z}+P_{-z})/2=(P_{+x}+P_{-x})/2=1/2$. All spin measurement statistics and, by linearity, every single-system quantum measurement agree. Independent copies drawn from the same fixed density give the same product density; correlated source labels or accessible purifying systems are different data models.

A geometric measure of ensemble spread makes the loss transparent:
$$1-|r|^2=\sum_j w_j|n_j-r|^2=\tfrac12\sum_{j,k}w_jw_k|n_j-n_k|^2.$$
Expand the squares, use $\sum_jw_j=1$ and $\sum_jw_jn_j=r$. Consequently purity deficit equals half the weighted squared spread. It does not identify the directions or weights uniquely. In particular if two distinct directions occur with positive weights, the deficit is positive. For two pure directions $n$ and $v$ with weights $p$ and $1-p$,
$$1-\operatorname{tr}\rho^2=\tfrac12 p(1-p)|n-v|^2.$$
This does not distinguish classical ignorance from entanglement with an unobserved system. Both can produce the same reduced state. The distinction will become operational when we introduce joint measurements in chapter 6.

## 1.5 What we have learned {#ch1-15-what-we-have-learned}

The rotor-to-projector sandwich removes exactly the unobservable global phase of a normalized pure qubit; it retains the relative amplitude phase in its direction. A single measurement projection can remove physically detectable transverse information. Averaging an ensemble removes its preparation labels but retains everything necessary for isolated-system statistics. These are three different losses of information. They must not be conflated.

In the next chapter we will compare several pure states. Each ray has its own irrelevant phase convention, yet ordered cyclic products can retain orientation information missed by pairwise probabilities. This will give a direct path to geometric phase and curvature.

## Six core exercises {#ch1-six-core-exercises}

1. Prediction: compare the coherent ket $(|+z\rangle+i|-z\rangle)/\sqrt{2}$ and the equal $z$ mixture along $x,y,z$. Which axis separates them most strongly?
2. Derivation: show that $R=a+I(be_1+ce_2+de_3)$ has the stated norm and gives the ket $(a+id,-c+ib)^T$. Show how right phase leaves the projector unchanged; distinguish the $2\pi$ sign of a rotor from a change of ray.
3. Translation: derive the eigenvalues and purity of $(1+r)/2$ and reconstruct $r$ from the three plus probabilities $0.8,0.5,0.9$. Is the state valid and pure?
4. Counterexample: show that equal antipodal mixtures along $x$ and $z$ have identical density and all local outcome probabilities. Why does this not prove equality of source histories?
5. Assumption check: derive the arbitrary-axis nonselective measurement map, purity loss and optimal probability difference. Give the case where no information is lost and explain why these results do not describe a selected measurement outcome.
6. Transfer: given $P(+z)=0.9$, find the largest trace distance between compatible states and give a pair attaining it. Find the distance and optimal equal-prior success probability between either extremal state and its $z$-dephased state.

[Worked solutions](#solutions1).

## References and status {#ch1-references-and-status}
The GA spinor and density-operator dictionary has direct precedent in Havel and Doran, Geometric Algebra in Quantum Information Processing, https://arxiv.org/abs/quant-ph/0004031. The Bloch-ball and trace-distance results are standard quantum information; see also the single-qubit module at https://linqs.stanford.edu/EducationalModules/2026_QuantumHardware/m6.html and https://qm.qft.org/quantum-information/density-operators-for-qi/. No novelty claim for these identities. The chapter's educational synthesis is the distinction between quotienting phase, projecting measurements and averaging ensembles. See [conventions](#conventions) and [checks](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/check_q2.py).


# 2. The meaning of quantum phase {#ch2}

**Guiding question.** If multiplying a ket by a constant phase changes no probabilities, how can a closed sequence of quantum states carry a measurable phase?

The answer involves relationships among rays rather than an absolute phase of a single ray. We will multiply projectors, compare nearby representatives, and differentiate the resulting phase rule. The same geometric product will ultimately describe both a distance and an oriented area.

Read [chapter 1](#ch1) first. All states here are normalized pure two-level states unless indicated otherwise. We use Euclidean Cl(3,0), $I=e_1e_2e_3$, its faithful Pauli representation, and the complex trace with $\operatorname{tr}1=2$. The matrix imaginary unit is $i$; the algebra's pseudoscalar is $I$.

## 2.1 What does a product of projectors retain? {#ch2-21-what-does-a-product-of-projectors-retain}

Let the unit Bloch vectors $\mathbf a,\mathbf b,\mathbf c$ correspond to the normalized representatives $|a\rangle,|b\rangle,|c\rangle$. Then $P_a=(1+\mathbf a)/2=|a\rangle\langle a|$.

Two projectors give
$$p_{ab}=\operatorname{tr}(P_aP_b)=|\langle a|b\rangle|^2=(1+\mathbf a\cdot\mathbf b)/2.$$
This is the ideal Born transition probability for preparation $a$ and a successful projection onto $b$. It contains the mutual angle, but no phase of the overlap.

What happens if we multiply three instead? Define the ordered Bargmann invariant
$$\mathcal B_{abc}=\operatorname{tr}(P_aP_bP_c).$$
Expand:
$$8P_aP_bP_c=1+\mathbf a+\mathbf b+\mathbf c+\mathbf a\mathbf b+\mathbf a\mathbf c+\mathbf b\mathbf c+\mathbf a\mathbf b\mathbf c.$$
The trace removes vector and bivector grades. Pair products contribute their scalar parts; the triple product contributes its pseudoscalar part, $\mathbf a\wedge\mathbf b\wedge\mathbf c=I\,\mathbf a\cdot(\mathbf b\times\mathbf c)$. Hence
$$\boxed{\mathcal B_{abc}=\frac{1+\mathbf a\cdot\mathbf b+\mathbf b\cdot\mathbf c+\mathbf c\cdot\mathbf a+i\,\mathbf a\cdot(\mathbf b\times\mathbf c)}4.}$$
The factor of $1/4$, rather than $1/8$, follows from $\operatorname{tr}1=2$. The scalar records mutual angles. The pseudoscalar records the orientation of the ordered triple. In ordinary ket notation the same expression is
$$\mathcal B_{abc}=\langle a|b\rangle\langle b|c\rangle\langle c|a\rangle.$$
Every independently chosen ket phase occurs once with each sign, so the product is gauge invariant. Cyclic relabeling preserves it; reversing order conjugates it.

Since the magnitude squared is $p_{ab}p_{bc}p_{ca}$, the real and imaginary parts obey
$$\Re\mathcal B=(p_{ab}+p_{bc}+p_{ca}-1)/2,$$
$$(\Im\mathcal B)^2=p_{ab}p_{bc}p_{ca}-(p_{ab}+p_{bc}+p_{ca}-1)^2/4.$$
Thus exact pair probabilities fix the magnitude of the imaginary part, not necessarily its sign. This is a restricted data model: full tomography in a common calibrated frame would determine all three vectors and therefore their orientation.

There is a useful geometric proof. Form the real Gram matrix $G_{jk}=\mathbf n_j\cdot\mathbf n_k$ of the ordered triple. Its determinant is the squared scalar triple product. If it is positive, two triples with the same Gram matrix differ by an orthogonal map. There are two classes under common proper rotations, one for each sign of the triple product. An improper reflection changes that sign. If the rank is at most two, reflection of an unused perpendicular direction can change the determinant of an extending orthogonal map without affecting the vectors. No orientation ambiguity between proper-rotation classes then remains. In particular if any two rays are orthogonal (antipodal Bloch vectors), $\mathcal B=0$ and its argument is undefined. A real nonzero $\mathcal B$ may have phase zero or pi; zero imaginary part does not by itself mean zero phase.

## 2.2 Worked anchor: an oriented triangle of spin states {#ch2-22-worked-anchor-an-oriented-triangle-of-spin-states}

Consider the ordered preparations
$$\mathbf a=e_3,\quad\mathbf b=e_1,\quad\mathbf c=e_2.$$
All three pair probabilities equal $1/2$. Their mutual scalar products vanish and $\mathbf a\cdot(\mathbf b\times\mathbf c)=1$, so $\mathcal B_+=(1+i)/4$, with argument $+\pi/4$. Replace only $e_2$ by $-e_2$. The pair probabilities do not change but $\mathcal B_-=(1-i)/4$, with argument $-\pi/4$.

These configurations differ by orientation, not by a phase convention of any one state. The cyclic phases are separated by $\pi/2$.

Can we measure the complex invariant? Prepare three independent systems in $|a,b,c\rangle$, and define a cyclic permutation $C|a,b,c\rangle=|b,c,a\rangle$. Then $\langle C\rangle=\mathcal B_{abc}$. An ancilla prepared in $(|0\rangle+|1\rangle)/\sqrt2$ coherently controls whether $C$ is applied. The final joint state is $(|0\rangle|\xi\rangle+|1\rangle C|\xi\rangle)/\sqrt2$ with $|\xi\rangle=|a,b,c\rangle$. Its ancilla density has upper-right entry $\mathcal B^*/2$, so the ancilla X and Y expectations are respectively $\Re\mathcal B,\Im\mathcal B$. These are ensemble estimates. The apparatus uses coherent control of the permutation, not ordinary recorded spin transitions alone. Cycle tests are established quantum-information methods; this example is their simplest geometric interpretation.

A different operation is to start at $|a\rangle$, project onto $b$, then $c$, then $a$, retaining the successful branch:
$$P_aP_cP_b|a\rangle=\mathcal B_{abc}^*|a\rangle.$$
The operator on the right acts first. This conjugation is crucial. The ordered overlap product has phase $+\arg\mathcal B$, whereas forward transport through the stated sequence has phase $-\arg\mathcal B$. The unnormalized success amplitude has magnitude $|\mathcal B|$; the success probability is its square, $1/8$ in the octant example. Measuring only whether the projections succeed does not reveal the phase; observing the phase requires a coherent comparison with a reference.

**First contrast.** If $a=b$, then $\mathcal B_{aac}=p_{ac}$ is real and nonnegative. With nonorthogonal endpoints it has zero phase. A two-step return alone has no oriented triangle.

## 2.3 From discrete comparisons to continuous transport {#ch2-23-from-discrete-comparisons-to-continuous-transport}

Suppose we follow a smooth curve of rays represented locally by normalized kets $|\psi(s)\rangle$. Differentiating normalization gives
$$\langle\psi|d\psi\rangle+\langle d\psi|\psi\rangle=0.$$
The first term is purely imaginary. Define the real one-form
$$\mathcal A=-i\langle\psi|d\psi\rangle.$$
A one-form assigns a number to a small displacement in parameter space; in coordinates $\lambda^\mu$, it is $\mathcal A_\mu d\lambda^\mu$. For a nearby state,
$$\langle\psi(s)|\psi(s+ds)\rangle=1+i\mathcal A_s ds+O(ds^2).$$
Thus the phase of a product of consecutive forward overlaps approaches the integral $\int\mathcal A$. For a closed loop, include the final overlap with the initial representative, or use a periodic local representative. For a smooth loop lying in a patch with such a representative and a partition of vanishing mesh, the accumulated phase tends to $+\oint\mathcal A$; the forward product of projections has the conjugate phase. This follows by expanding the logarithms of near-unit overlaps, with the sum of quadratic errors tending to zero. The limiting phase is modulo $2\pi$.

Under a local rephasing $|\psi'\rangle=e^{i\alpha}|\psi\rangle$,
$$\mathcal A'=\mathcal A+d\alpha.$$
Thus $\mathcal A$ depends on the local representative. Its closed-loop phase is independent of any single-valued gauge factor (changes can be integer multiples of $2\pi$). If multiple patches are required, one must also include their transition phases.

We can alternatively choose a representative that changes only in the direction perpendicular to itself in Hilbert space:
$$\langle\psi_h|d\psi_h\rangle=0.$$
This is horizontal, or parallel, transport of the phase. Writing $\psi_h=e^{i\alpha}\psi$ makes the condition $d\alpha=-\mathcal A$ along the path. For a closed path in one gauge patch its final representative differs from the initial one by
$$\boxed{\gamma_h=-\oint\mathcal A\pmod{2\pi}.}$$
Our sign convention is deliberate: many texts call $i\langle\psi|d\psi\rangle=-\mathcal A$ the Berry connection. Here we retain the same $\mathcal A$ as the forward-overlap phase and keep the horizontal phase's minus sign explicit.

For two distinct nonantipodal rays, choose their representatives so $\langle a|b\rangle>0$. With angular distance $\theta$ between their Bloch vectors, decompose $b=\cos(\theta/2)a+\sin(\theta/2)v$ with $v$ orthogonal to $a$ and normalized. The curve
$$|\psi(s)\rangle=\cos(s/2)|a\rangle+\sin(s/2)|v\rangle,\quad 0\le s\le\theta$$
is normalized and obeys $\langle\psi|\partial_s\psi\rangle=0$. In the orthonormal basis $a,v$, its Bloch coordinates are $(\sin s,0,\cos s)$, so it follows a shortest great-circle arc. Each horizontal edge therefore ends in the phase-adjusted endpoint with positive overlap. Combining the three edges produces the horizontal phase $-\arg\mathcal B_{abc}$. Antipodal endpoints have zero overlap and no unique shortest arc, so this construction excludes them. Coincident endpoints use a constant edge. This proves the discrete-to-continuous connection for geodesic triangles without importing a solid-angle formula.

## 2.4 Differentiate the connection: curvature and solid angle {#ch2-24-differentiate-the-connection-curvature-and-solid-angle}

Use spherical coordinates for the Bloch vector and the normalized north-patch spinor
$$\mathbf n=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta),\qquad
|\psi_N\rangle=\begin{pmatrix}\cos(\theta/2)\\e^{i\phi}\sin(\theta/2)\end{pmatrix}.$$
Direct differentiation yields
$$\langle\psi_N|\partial_\theta\psi_N\rangle=0,\qquad
\langle\psi_N|\partial_\phi\psi_N\rangle=i\sin^2(\theta/2).$$
Therefore
$$\mathcal A_N=\sin^2(\theta/2)d\phi.$$
For a real one-form $A=A_\theta d\theta+A_\phi d\phi$, its exterior derivative is $dA=(\partial_\theta A_\phi-\partial_\phi A_\theta)d\theta\wedge d\phi$. Here the wedge acts on parameter-space displacements, not on the physical spatial basis vectors. This antisymmetric derivative measures the oriented small-loop circulation per coordinate area, as follows from the elementary two-dimensional circulation theorem.

Applying it gives
$$\boxed{\mathcal F=d\mathcal A_N=\tfrac12\sin\theta\,d\theta\wedge d\phi.}$$
The same derivative of $d\alpha$ vanishes for smooth $\alpha$, so $\mathcal F$ is gauge invariant. The spherical area element is $\sin\theta\,d\theta\,d\phi$, obtained from the norm of the cross product of the two tangent derivatives of $\mathbf n$. Stokes' theorem (the surface version of the circulation theorem) now gives
$$\gamma_h=-\frac{\Omega}{2}\pmod{2\pi},$$
where $\Omega$ is the oriented solid angle of a spanning surface. Initially take a surface within the patch; patch changes or the complementary surface alter the integral by an integer multiple of $2\pi$. This is a state-space phase, not a magnetic flux through ordinary space.

For a latitude $\theta=\theta_0$ traversed with increasing $\phi$ from 0 to $2\pi$,
$$\oint\mathcal A_N=\pi(1-\cos\theta_0),\qquad
\gamma_h=-\pi(1-\cos\theta_0).$$
At the equator the phase is $-\pi$; at $\theta_0=\pi/3$ it is $-\pi/2$. At the north pole the ray is constant and the phase is zero. The octant triangle of section 2.2 encloses oriented solid angle $\pi/2$, as one eighth of the sphere. It gives $\gamma_h=-\pi/4$, matching the forward projection calculation. Reversing orientation reverses the phase.

The phase calculated here is geometric, independent of traversal rate. Actual Hamiltonian evolution may add a dynamical phase. The computation does not assume that a given laboratory protocol automatically produces horizontal transport.

## 2.5 Second contrast: how can a flat rotor have curved phase? {#ch2-25-second-contrast-how-can-a-flat-rotor-have-curved-phase}

This question connects directly to volume I. In the Pauli representation the north-patch rotor is
$$R_N=\begin{pmatrix}\cos(\theta/2)&-e^{-i\phi}\sin(\theta/2)\\e^{i\phi}\sin(\theta/2)&\cos(\theta/2)\end{pmatrix},$$
whose first column is $\psi_N$. In GA this is
$$R_N=e^{-I e_3\phi/2}e^{-I e_2\theta/2}e^{+I e_3\phi/2}.$$
Use the left rotor derivative $W_\mu=\widetilde R\,\partial_\mu R$, as distinguished from volume I's right derivative $(\partial_\mu R)\widetilde R$. Differentiate $\widetilde R R=1$ to find $\partial_\mu\widetilde R=-\widetilde R(\partial_\mu R)\widetilde R$. Commuting second coordinate derivatives then gives
$$\partial_\mu W_\nu-\partial_\nu W_\mu+[W_\mu,W_\nu]=0.$$
The full connection is flat wherever a smooth local rotor is defined. Each $W_\mu$ is a bivector since it is even and reverse-odd.

Project onto $I e_3$ in the fixed reference frame. Its coefficient is $-i\langle +z|W_\mu|+z\rangle=-i\langle\psi|\partial_\mu\psi\rangle=\mathcal A_\mu$. The other two generators, $I e_1,I e_2$, do not commute:
$$[I e_1,I e_2]=-2I e_3.$$
Projecting the flatness equation thus yields
$$\mathcal F_{\mu\nu}=-\bigl([W_\mu,W_\nu]\bigr)_{I e_3}.$$
The subscript on the right means the real coefficient of the bivector, not a grade projection. The noncommuting transverse terms have precisely the phase-direction component needed to cancel the derivative contribution before projection. Discarding them destroys that cancellation. For the north-patch section it is $-\sin\theta/2$ in the theta-phi commutator.

The two mathematical objects answer different questions. The full rotor connection describes a change of representative in a three-generator rotation group. The projected one describes phase transport of a ray. Flatness of the former does not imply flatness of the latter.

## 2.6 The sphere cannot have one smooth choice of spinor {#ch2-26-the-sphere-cannot-have-one-smooth-choice-of-spinor}

The north-patch ket has a phase-dependent limit at the south pole. Set
$$|\psi_S\rangle=e^{-i\phi}|\psi_N\rangle
=\begin{pmatrix}e^{-i\phi}\cos(\theta/2)\\\sin(\theta/2)\end{pmatrix}.$$
It is smooth at the south pole, but not the north pole. The north representative is smooth away from the south pole; for example its second component can be written $(n_x+i n_y)/\sqrt{2(1+n_z)}$, with first component $\sqrt{(1+n_z)/2}$. The analogous south formula has the denominator $\sqrt{2(1-n_z)}$. On their overlap,
$$\mathcal A_S=\mathcal A_N-d\phi,\qquad d\mathcal A_S=d\mathcal A_N.$$
The local curvatures agree even where no one phase convention works everywhere.

Integrate the curvature over the sphere:
$$\int_{S^2}\mathcal F=\tfrac12(2\pi)\int_0^\pi\sin\theta\,d\theta=2\pi.$$
Suppose a globally smooth normalized representative existed. Its globally defined one-form $\mathcal A$ would give an exact curvature $d\mathcal A$, whose integral on the closed sphere would vanish by Stokes. Contradiction. Thus no single globally smooth normalized ket (or corresponding reference rotor) can represent all pure spin directions. This is a topological obstruction to a global section of the Hopf bundle. In the present sign convention the normalized curvature flux is $+1$; the opposite connection convention reverses it. It does not imply that a single ket cannot be chosen at any particular point.

## 2.7 One product for distance and orientation {#ch2-27-one-product-for-distance-and-orientation}

We can now ask whether transition probabilities and phase curvature are independent mathematical structures. Let $P=(1+\mathbf n)/2$ depend smoothly on parameters $\lambda^\mu$. Define
$$Q_{\mu\nu}=\operatorname{tr}(P\,\partial_\mu P\,\partial_\nu P).$$
Since $\partial_\mu P=\partial_\mu\mathbf n/2$, the same trace calculation as in section 2.1 gives
$$\boxed{Q_{\mu\nu}=\tfrac14\left[\partial_\mu\mathbf n\cdot\partial_\nu\mathbf n+i\mathbf n\cdot(\partial_\mu\mathbf n\times\partial_\nu\mathbf n)\right].}$$
This is the quantum geometric tensor in a pure-state two-level system. To connect to conventional notation, differentiate $P=|\psi\rangle\langle\psi|$: $(\partial_\mu P)|\psi\rangle=(1-P)|\partial_\mu\psi\rangle$. By taking the adjoint on the other factor,
$$Q_{\mu\nu}=\langle\partial_\mu\psi|(1-P)|\partial_\nu\psi\rangle.$$
The symmetric real part $g_{\mu\nu}=\Re Q_{\mu\nu}$ gives the leading distinguishability between nearby rays. For a small real coordinate displacement $d\lambda$,
$$1-p(\mathbf n,\mathbf n+d\mathbf n)=\tfrac14|d\mathbf n|^2+o(|d\lambda|^2)=g_{\mu\nu}d\lambda^\mu d\lambda^\nu+o(|d\lambda|^2).$$
In the first equality $d\mathbf n$ denotes the first-order tangent increment; use the exact unit-vector chord formula $1-p=|\mathbf n'-\mathbf n|^2/4$ to justify it. Differentiating $\mathcal A_\mu=-i\langle\psi|\partial_\mu\psi\rangle$ gives
$$\mathcal F_{\mu\nu}=2\Im Q_{\mu\nu}=\tfrac12\mathbf n\cdot(\partial_\mu\mathbf n\times\partial_\nu\mathbf n).$$
The removed parallel term in $Q$ is real because each normalized-ket inner product $\langle\psi|\partial_\mu\psi\rangle$ is purely imaginary.

For two parameters $u,v$, both tangent derivatives are perpendicular to unit $\mathbf n$. Their cross product is parallel to $\mathbf n$ (or zero). Thus the elementary area identity gives
$$\boxed{\mathcal F_{uv}^2=4(g_{uu}g_{vv}-g_{uv}^2).}$$
The local metric determines the magnitude, but not orientation, of the curvature in this pure-qubit setting. The spherical example has $g_{\theta\theta}=1/4,\ g_{\phi\phi}=\sin^2\theta/4,\ g_{\theta\phi}=0$. The determinant identity holds also at a rank-deficient parameterization, where both sides vanish. It does not hold as an equality for arbitrary higher-dimensional pure states, and mixed-state geometry needs separate definitions.

The triple-projector formula and this local formula are two scales of the same construction. A small triangle based at $\mathbf n$ with vertices displaced by $\delta u,\delta v$ has $\Im\mathcal B=\mathbf n\cdot(\partial_u\mathbf n\times\partial_v\mathbf n)\delta u\delta v/4+o(\epsilon^2)$ when both displacements are $O(\epsilon)$. Since the real part tends to one, its forward-overlap phase is $\mathcal F_{uv}\delta u\delta v/2+o(\epsilon^2)$. The factor $1/2$ is the triangular rather than rectangular area. Thus orientation in a finite comparison becomes curvature density in the infinitesimal limit.

## Six core exercises {#ch2-six-core-exercises}

1. Prediction: calculate $\mathcal B$ for $e_3,e_1,\pm e_2$, all pair probabilities, and the phase and success probability of forward successive projections. What information is missing from the success probabilities?
2. Derivation: expand three projectors, obtain the scalar and pseudoscalar trace formula, prove rephasing invariance and the imaginary-part-squared identity. Explain what changes under an improper reflection.
3. Translation: calculate the north-patch phase connection, curvature and horizontal phase of a latitude at $\theta=\pi/3$. Explain how the phase changes for reverse traversal and under a periodic gauge.
4. Counterexample: use the left rotor derivative to prove flatness of the full form, and explain why projection onto $I e_3$ does not preserve it. Give the explicit noncommuting bracket.
5. Assumption check: derive the south-patch connection from its transition phase, prove the global section obstruction, and explain why orthogonal rays are excluded from the three-state phase construction.
6. Transfer: derive $Q_{uv}$ from the projector, show the local metric-curvature equality, and calculate both quantities for coordinates $(u,v)=(\theta,2\phi)$, i.e. the state family $\mathbf n(u,v)=(\sin u\cos(v/2),\sin u\sin(v/2),\cos u)$. Repeat the sign reasoning for the reflected family with $\phi=-v/2$. What happens at a coordinate pole?

[Worked solutions](#solutions2). The next chapter uses an operator square to connect geometric multiplication to spin dynamics. Chapter 4 will revisit the symmetric/antisymmetric split in the setting of uncertainty.

## References and status {#ch2-references-and-status}

- M. V. Berry, Quantal phase factors accompanying adiabatic changes, Proc. R. Soc. A 392 (1984), https://doi.org/10.1098/rspa.1984.0023.
- S. Chaturvedi et al., Bargmann invariants, null phase curves, and a theory of the geometric phase, Phys. Rev. A 67, 042114 (2003), https://doi.org/10.1103/PhysRevA.67.042114. Direct precedent for an invariant-first formulation of geometric phase.
- M. Oszmaniec, D. J. Brod and E. F. Galvão, Measuring relational information between quantum states, and applications, New J. Phys. 26, 013053 (2024), https://doi.org/10.1088/1367-2630/ad1a27. Direct precedent for cycle tests and relational information.
- Experimental measurement of the quantum geometric tensor using coupled qubits in diamond, Natl. Sci. Rev. 7, 254–260 (2020), https://doi.org/10.1093/nsr/nwz193. Includes the two-level metric and curvature.

The mechanisms and identities here are established or elementary specializations. The pedagogical sequence is the intended contribution. No research novelty or educational efficacy claim follows from the [symbolic checks](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/check_q3.py).


# 3. Squaring quantum operators {#ch3}

**Guiding question.** How can squaring a momentum operator produce an interaction between spin and a magnetic field?

For an ordinary vector, its geometric square is its squared length. For a differential operator coupled to an electromagnetic field, the same cancellation need not occur: its components can fail to commute. We will follow that failure through to an energy splitting and a particularly revealing cancellation in a uniform magnetic field.

The essential calculation uses the algebra of chapter 1 and the product rule for derivatives. Familiarity with wavefunctions and the harmonic oscillator is helpful; the required ladder calculation is given here. A later section explains why a relativistic first-order equation selects the particular square we use. The final extension can be read after the main argument.

## 3.1 What changes when a spin state can move? {#ch3-31-what-changes-when-a-spin-state-can-move}

Chapters 1 and 2 treated a two-level spin state. A particle with position as well as spin requires a wavefunction

$$
\psi(\mathbf x,t)=
\begin{pmatrix}\psi_+(\mathbf x,t)\\ \psi_-(\mathbf x,t)\end{pmatrix},
\qquad
\int_{\mathbb R^3}\psi^\dagger\psi\,d^3x=1.
$$

Thus the state space is now $L^2(\mathbb R^3,\mathbb C^2)$. The quantity $\psi^\dagger\psi$ is a probability density, not a pointwise normalization to one. Where that density is nonzero, normalizing the two components recovers the local spin ray of chapter 1. At a node the local ray is undefined. Integrating over position can give a mixed spin state even when the full wavefunction is pure.

We keep the oriented Euclidean algebra

$$
e_i e_j=\delta_{ij}+I\epsilon_{ijk}e_k,\qquad
I=e_1e_2e_3,\qquad I^2=-1.
$$

The constant basis vectors act on the two spin components by their faithful Pauli representation $e_i\mapsto\sigma_i$, and $I\mapsto i1_2$. Spatial derivatives act on the wavefunction's coefficients. In the differential calculations below we use this column-spinor action. We are not replacing chapter 1's right-acting phase operation on even rotors by an unannounced left action.

Use SI units, mass $m>0$, and signed electric charge $q$. In particular an electron has $q=-e$, with $e>0$. Let $\mathbf A(\mathbf x,t)$ and $\Phi(\mathbf x,t)$ be prescribed real electromagnetic potentials, with

$$
\mathbf B=\nabla\times\mathbf A,\qquad
\mathbf E=-\nabla\Phi-\partial_t\mathbf A.
$$

For the operator identities, take smooth potentials and smooth compactly supported test spinors in a Cartesian region. This supplies the needed product rules and commuting coordinate derivatives. Energy statements will additionally specify a self-adjoint realization or the corresponding positive quadratic form; boundaries cannot be discarded silently.

**Physical input.** We assume the quantum state and Born rules, the spin-$1/2$ representation, the canonical momentum operator, and minimal electromagnetic coupling:

$$
p_i=-i\hbar\partial_i,\qquad
\pi_i=p_i-qA_i.
$$

Here $A_i$ acts by multiplication. The $\pi_i$ are kinetic, or mechanical, momenta. Minimal coupling is the choice of interaction made at this stage; it is not a consequence of the geometric product alone.

## 3.2 Which cancellation fails when we square? {#ch3-32-which-cancellation-fails-when-we-square}

First consider the free operator

$$
K_0=\sum_i e_i p_i.
$$

When the coordinate derivatives commute,

$$
K_0^2
=\sum_i p_i^2+\sum_{i<j}e_i e_j[p_i,p_j]
=\sum_i p_i^2.
$$

Here $[A,B]=AB-BA$. The second expression follows by pairing the $ij$ and $ji$ terms and using $e_j e_i=-e_i e_j$ for $i\ne j$. It tells us exactly where an interaction could survive: the geometric plane $e_i e_j$ multiplies a momentum commutator.

Now replace $p_i$ by $\pi_i$. To find the commutator, act on an arbitrary smooth component $f$:

$$
[p_i,A_j]f
=-i\hbar\partial_i(A_j f)+i\hbar A_j\partial_i f
=-i\hbar(\partial_i A_j)f.
$$

The derivative of the product is essential. Since multiplication by $A_i$ and $A_j$ commutes,

$$
\boxed{
[\pi_i,\pi_j]
=iq\hbar(\partial_iA_j-\partial_jA_i)
=iq\hbar\epsilon_{ijk}B_k.
}
$$

This is an operator identity: the right side multiplies a wavefunction by the local field. It holds for nonuniform fields as well as uniform ones. Momentum measurements in two directions need not be compatible in a magnetic field, even though the underlying coordinate derivatives commute.

Define

$$
K=\sum_i e_i\pi_i,\qquad
\pi^2=\sum_i\pi_i^2.
$$

In the matrix representation $K=\boldsymbol\sigma\cdot\boldsymbol\pi$. Substituting the commutators into the paired expansion gives

$$
\begin{aligned}
K^2
&=\pi^2+e_1e_2[\pi_1,\pi_2]
             +e_2e_3[\pi_2,\pi_3]
             +e_1e_3[\pi_1,\pi_3]\\
&=\pi^2-q\hbar(B_1e_1+B_2e_2+B_3e_3).
\end{aligned}
$$

For example, the $12$ term is
$(Ie_3)(Iq\hbar B_3)=-q\hbar B_3e_3$. Thus

$$
\boxed{
K^2=\pi^2-q\hbar\mathbf B
\quad\longleftrightarrow\quad
(\boldsymbol\sigma\cdot\boldsymbol\pi)^2
=\pi^2\,1_2-q\hbar\,\boldsymbol\sigma\cdot\mathbf B.
}
$$

The field vector in the GA expression represents the usual magnetic pseudovector in our fixed oriented frame. The geometrical content is the pairing of an oriented plane with the noncommutativity of the corresponding kinetic-momentum operations. Two antisymmetric structures survive together.

There is a small but important notation distinction. In GA write $\pi_i=-I\hbar\partial_i-qA_i$. These operators commute with the fixed Clifford basis vectors, but not generally with one another. Their algebra-valued factors $1$ and $I$ lie in the center of $\mathrm{Cl}(3,0)$; their derivative actions must still be composed in order. Consequently $K$ is not an ordinary real grade-one vector, and its square need not be a real scalar. Likewise $\pi^2$ means an operator proportional to the identity in spin space, not a real scalar constant. Calling it a spin-independent operator avoids confusing these meanings.

For completeness, its action on either spin component is

$$
\pi^2 f=
-\hbar^2\nabla^2 f
+iq\hbar\left[(\nabla\cdot\mathbf A)f
                    +2\mathbf A\cdot\nabla f\right]
+q^2|\mathbf A|^2f.
$$

Dropping $\nabla\cdot\mathbf A$ requires an actual gauge choice. Replacing this whole expression by the square of three commuting numbers would remove the mechanism we are studying.

## 3.3 When does the square become a magnetic energy? {#ch3-33-when-does-the-square-become-a-magnetic-energy}

An operator identity is not yet a law of motion. Choose the factorized nonrelativistic Hamiltonian

$$
H_{\rm P}=\frac{K^2}{2m}+q\Phi,\qquad
i\hbar\partial_t\psi=H_{\rm P}\psi.
$$

The square then gives the Pauli Hamiltonian,

$$
\boxed{
H_{\rm P}=
\frac{\pi^2}{2m}+q\Phi
-\frac{q\hbar}{2m}\boldsymbol\sigma\cdot\mathbf B.
}
$$

Write the spin observable as
$\mathbf S=(\hbar/2)\boldsymbol\sigma$. For $q\ne0$, identifying the last term with
$-\boldsymbol\mu\cdot\mathbf B$ gives

$$
\boldsymbol\mu=\frac{q}{m}\mathbf S
=g\frac{q}{2m}\mathbf S,\qquad g=2.
$$

Thus the coefficient is fixed *within this Hamiltonian*. For $q=0$, the minimally coupled model has zero magnetic moment and the displayed definition cannot determine $g$. Sections 3.6 and 3.7 will distinguish what follows from the algebra from what selects this dynamics.

For a uniform field $B e_3$ with $B>0$, let
$\sigma_3\chi_\eta=\eta\chi_\eta$, $\eta=\pm1$. The spin energy is

$$
E_{\rm spin}(\eta)=-\frac{q\hbar B}{2m}\eta.
$$

For an electron, spin parallel to $\mathbf B$, namely $\eta=+1$, has the higher energy. Its magnetic moment points opposite to its spin. Reversing the charge reverses this ordering. Comparing the two spin orientations while keeping the orbital state fixed gives a splitting of magnitude

$$
\Delta E_{\rm spin}=\frac{|q|\hbar B}{m}.
$$

The dimensions are consistent: $q\hbar B$ has dimensions of momentum squared, so dividing by $m$ gives energy. This spin splitting does not include the orbital response of the particle to the same field. We now calculate both together.

## 3.4 Worked anchor: why can the lowest transverse energy vanish? {#ch3-34-worked-anchor-why-can-the-lowest-transverse-energy-vanish}

Take a static uniform field $\mathbf B=B e_3$, $\Phi=0$, with $qB\ne0$, on all of space. The Landau gauge

$$
\mathbf A=(0,Bx,0)
$$

gives

$$
\pi_x=p_x,\qquad
\pi_y=p_y-qBx,\qquad
\pi_z=p_z,\qquad
[\pi_x,\pi_y]=iq\hbar B.
$$

Define the charge-field sign, magnetic length, and positive cyclotron frequency:

$$
s=\operatorname{sgn}(qB),\qquad
\ell_B=\sqrt{\frac{\hbar}{|qB|}},\qquad
\omega_c=\frac{|qB|}{m}.
$$

The sign in the annihilation operator is determined by the commutator:

$$
a=\frac{\pi_x+is\pi_y}{\sqrt{2\hbar|qB|}},
\qquad
a^\dagger=\frac{\pi_x-is\pi_y}{\sqrt{2\hbar|qB|}}.
$$

Indeed,

$$
[a,a^\dagger]
=\frac{-2is[\pi_x,\pi_y]}{2\hbar|qB|}
=1.
$$

Multiplying in the specified order also gives

$$
a^\dagger a
=\frac{\pi_x^2+\pi_y^2-\hbar|qB|}{2\hbar|qB|},
\qquad
\frac{\pi_x^2+\pi_y^2}{2m}
=\hbar\omega_c\left(a^\dagger a+\frac12\right).
$$

The orbital motion perpendicular to the field is therefore an oscillator. Its normalizable ground states satisfy $a f=0$; successive applications of $a^\dagger$ give oscillator numbers $n=0,1,2,\ldots$. There is a separate degeneracy associated with the orbit's center, which does not change these energies. We do not need its counting here.

The spin term commutes with this orbital oscillator. For an orbital level $n$, a spin eigenvalue $\eta$, and longitudinal momentum $p_z$,

$$
\boxed{
E_{n,\eta,p_z}
=\frac{p_z^2}{2m}
+\hbar\omega_c\left(n+\frac12-\frac{s\eta}{2}\right).
}
$$

The two transverse ladders are therefore

| Spin orientation | Orbital contribution | Spin contribution | Total transverse energy |
|---|---|---|---|
| $\eta=s$ | $\hbar\omega_c(n+\tfrac12)$ | $-\tfrac12\hbar\omega_c$ | $n\hbar\omega_c$ |
| $\eta=-s$ | $\hbar\omega_c(n+\tfrac12)$ | $+\tfrac12\hbar\omega_c$ | $(n+1)\hbar\omega_c$ |

The lowest transverse energy is zero for $n=0,\eta=s$. This is the cancellation of the positive orbital zero-point energy by the negative spin interaction energy. It does not mean that the state vanishes, that $\pi_x$ and $\pi_y$ have sharp zero values, or that the orbital kinetic energy is zero.

The factorization explains why the cancellation stops at zero. For a normalized spinor in a suitable domain and $\Phi=0$,

$$
\langle H_{\rm P}\rangle
=\frac{\langle\psi,K^2\psi\rangle}{2m}
=\frac{\|K\psi\|^2}{2m}\ge0.
$$

This identity uses integration by parts with no surviving boundary term, or a self-adjoint $K$ and its square. Equivalently, define the nonnegative Hamiltonian by the closed quadratic form $\|K\psi\|^2/(2m)$. The formula is not a claim about arbitrary independently imposed boundary conditions.

In the transverse two-dimensional problem, define $K_\perp=e_1\pi_x+e_2\pi_y$. The zero modes satisfy the first-order equation $K_\perp\psi=0$. Exercise 4 constructs a normalized Gaussian example in the symmetric gauge. Its orbital kinetic energy is still $\hbar\omega_c/2$.

On $\mathbb R^3$, a state with exactly $p_z=0$ is constant along the field and is not square-integrable there. The exact normalized zero mode just discussed is a transverse state. A normalized three-dimensional packet has longitudinal kinetic energy; the spectral infimum can be zero without a normalizable three-dimensional zero-energy eigenvector. A finite periodic longitudinal direction supplies a different, explicitly specified model.

For an electron with $B>0$, $s=-1$, so the lowest ladder has spin antiparallel to the field. All energies above are measured relative to the rest energy, within the $g=2$ Pauli model. Using that model as the leading limit of Dirac dynamics requires the occupied orbital and longitudinal scales to be nonrelativistic; for example
$(2n+1)\hbar\omega_c\ll mc^2$ and $p_z^2/(2m)\ll mc^2$.
The cancellation is exact within the stated model, not a claim that every physical magnetic moment is exactly its minimal Dirac value.

## 3.5 First contrast: what if the local magnetic field is zero? {#ch3-35-first-contrast-what-if-the-local-magnetic-field-is-zero}

If $\mathbf B=0$, the spatial momentum commutators vanish and
$K^2=\pi^2$. This removes the local magnetic spin term. It does not by itself remove an electric field or a global phase effect.

For a sharper comparison, consider potentials that are pure gauge on a simply connected spacetime patch:

$$
\mathbf A=\nabla\chi,\qquad
\Phi=-\partial_t\chi,\qquad
U_\chi=e^{iq\chi/\hbar}.
$$

Both electromagnetic fields vanish. The product rule gives

$$
(-i\hbar\nabla-q\nabla\chi)(U_\chi f)
=U_\chi(-i\hbar\nabla f),
$$

and

$$
(i\hbar\partial_t+q\partial_t\chi)(U_\chi f)
=U_\chi i\hbar\partial_t f.
$$

Thus the apparently nonzero potentials describe the same local dynamics as the free problem, with a changed phase representative. More generally,
$\mathbf A'=\mathbf A+\nabla\chi$,
$\Phi'=\Phi-\partial_t\chi$, and
$\psi'=U_\chi\psi$
give $\pi_i'\psi'=U_\chi\pi_i\psi$.

A zero local curl does not ensure a globally single-valued $\chi$ on a multiply connected region, nor preserve every boundary condition automatically. Chapter 7 will study that distinction. The electromagnetic connection here lives over physical spacetime; chapter 2's phase connection lived over a family of quantum rays. Their curvature mechanisms can be compared without identifying the two fields.

## 3.6 Second contrast: does the free square uniquely determine the interaction? {#ch3-36-second-contrast-does-the-free-square-uniquely-determine-the-interaction}

For free momenta,

$$
\frac{(\boldsymbol\sigma\cdot\mathbf p)^2}{2m}
=\frac{p^2}{2m}1_2.
$$

Now compare two instructions for introducing a field.

| Instruction | Coupled Hamiltonian |
|---|---|
| Keep the first-order factor, couple it, then square | $H_2=(\boldsymbol\sigma\cdot\boldsymbol\pi)^2/(2m)+q\Phi$ |
| First replace the free square by $p^2 1_2$, then minimally couple that expression | $H_0=\pi^2 1_2/(2m)+q\Phi$ |

Their free Hamiltonians agree. Their coupled Hamiltonians differ:

$$
H_2-H_0=-\frac{q\hbar}{2m}\boldsymbol\sigma\cdot\mathbf B.
$$

The free simplification used $[p_i,p_j]=0$. It cannot be carried through a substitution that changes this commutator. A first-order factorization therefore retains information that a free scalar dispersion relation alone does not retain.

Both Hamiltonians can be defined on two-component spinor wavefunctions. $H_0$ then describes a spin-degenerate model with no magnetic moment term. This comparison does not rule out scalar quantum theories; it demonstrates that the same free energy formula can admit different interactions.

Indeed, rotations and electromagnetic gauge covariance allow the entire family

$$
H_g=\frac{\pi^2}{2m}+q\Phi
-g\frac{q}{2m}\mathbf S\cdot\mathbf B.
$$

Those symmetries alone do not fix $g$. Choosing $K^2/(2m)$ fixes it to two. Additional nonminimal interactions, radiative effects, or internal structure require additional physics and can change the magnetic moment. The algebraic identity has not failed when a different physical model has a different $g$.

## 3.7 Why does a minimally coupled Dirac equation choose this square? {#ch3-37-why-does-a-minimally-coupled-dirac-equation-choose-this-square}

We can justify the factorized Hamiltonian by a limited relativistic calculation. This introduces a larger state space explicitly; it does not pretend that a four-component Dirac spinor is the same object as a single spin rotor.

The free relativistic dispersion relation is

$$
E^2=c^2p^2+m^2c^4.
$$

Seek a Hermitian first-order Hamiltonian

$$
H_{\rm D,0}=c\sum_i\alpha_i p_i+\beta mc^2
$$

whose square has exactly this form for arbitrary commuting $p_i$. Comparing coefficients requires

$$
\{\alpha_i,\alpha_j\}=2\delta_{ij}1,\qquad
\{\alpha_i,\beta\}=0,\qquad
\beta^2=1,
$$

where $\{A,B\}=AB+BA$. This is another geometric-product rule: anticommuting directions remove the unwanted cross terms.

Three Pauli matrices provide the spatial generators, but a two-by-two Hermitian mass matrix cannot anticommute with all three. Any two-by-two Hermitian spatial triple obeying these relations consists of traceless orthonormal Pauli combinations, so testing this basis loses no generality; exercise 5 supplies the short proof. Write a candidate as $\beta=b_0 1_2+\sum_j b_j\sigma_j$. Then
$\{\beta,\sigma_i\}=2b_0\sigma_i+2b_i1_2=0$ for every $i$, forcing $\beta=0$, incompatible with $\beta^2=1$. A two-component Hermitian realization of this three-dimensional massive linear ansatz is therefore impossible.

A four-component realization is

$$
\alpha_i=
\begin{pmatrix}0&\sigma_i\\ \sigma_i&0\end{pmatrix},
\qquad
\beta=
\begin{pmatrix}1_2&0\\0&-1_2\end{pmatrix}.
$$

These relations and this representation suffice for the following reduction. Establishing the full Lorentz transformation law, antiparticle interpretation, and quantum field theory is a larger task than factorizing the free dispersion relation.

Now **assume minimally coupled Dirac dynamics**

$$
i\hbar\partial_t\Psi
=\left(c\boldsymbol\alpha\cdot\boldsymbol\pi+\beta mc^2+q\Phi\right)\Psi.
$$

Remove the positive rest-energy phase and split into two two-component fields:

$$
\Psi=e^{-imc^2t/\hbar}\begin{pmatrix}u\\w\end{pmatrix},
\qquad D_t=i\hbar\partial_t-q\Phi.
$$

The exact block equations are

$$
D_tu=cKw,\qquad
(2mc^2+D_t)w=cKu.
$$

On a slowly varying positive-energy state, the kinetic coupling and gauge-covariant residual-energy scales are small compared with $mc^2$. Expanding the second equation to leading order gives

$$
w\simeq\frac{Ku}{2mc}.
$$

This is a low-energy expansion on the relevant states, not a norm expansion valid on the whole unbounded momentum space. Field variation must also be slow enough that the neglected residual derivatives do not compete with the rest-energy gap. For stationary smooth potentials, put $\varepsilon=E-mc^2$. The same approximation follows from
$w=(2mc^2+\varepsilon-q\Phi)^{-1}cKu$
when $\varepsilon-q\Phi$ is small on the occupied region and the kinetic coupling is nonrelativistic.

Substitute the leading expression into the upper equation:

$$
D_tu\simeq\frac{K^2}{2m}u,
\qquad
i\hbar\partial_tu\simeq
\left[
\frac{\pi^2}{2m}+q\Phi
-\frac{q\hbar}{2m}\boldsymbol\sigma\cdot\mathbf B
\right]u.
$$

This supplies the dynamical reason for the Pauli square. The lower components are small but mediate the leading kinetic term; setting them identically to zero would erase that term. The reduced $u$ has the usual Pauli normalization only to the retained order. Higher-order elimination requires attention to both operator ordering and normalization.

The hierarchy is now explicit: spinor algebra plus minimal coupling gives the square identity; a chosen first-order relativistic equation gives the factorized leading dynamics; that dynamics gives $g=2$. No claim that the Born rule or all quantum dynamics follows from GA is needed.

## 3.8 Further step: what can squaring an equation lose? {#ch3-38-further-step-what-can-squaring-an-equation-lose}

There are two traps worth distinguishing.

First, a squared equation can have more solutions than its first-order parent. At rest and with no field,

$$
i\hbar\partial_t\Psi=\beta mc^2\Psi
$$

requires the sign of the frequency to match the eigenvalue of $\beta$. The squared equation only requires the frequency magnitude $mc^2/\hbar$. A positive-frequency time dependence attached to a negative-$\beta$ eigenspinor satisfies the square but violates the original equation. Squaring gives a necessary consequence; reconstructing the original dynamics requires the missing first-order constraint.

Second, time and space derivatives also fail to commute after electromagnetic coupling. With the energy-valued $D_t$ defined above,

$$
[D_t,\pi_i]=iq\hbar E_i.
$$

Let
$K_{\rm D}=c\boldsymbol\alpha\cdot\boldsymbol\pi+\beta mc^2$
and $\Sigma_i=\operatorname{diag}(\sigma_i,\sigma_i)$.
Multiplying $(D_t-K_{\rm D})\Psi=0$ on the left by $D_t+K_{\rm D}$ gives

$$
\boxed{
\left[
D_t^2-c^2\pi^2-m^2c^4
+q\hbar c^2\boldsymbol\Sigma\cdot\mathbf B
-iq\hbar c\boldsymbol\alpha\cdot\mathbf E
\right]\Psi=0.
}
$$

The magnetic term comes from spatial commutators; the electric term comes from $-[D_t,K_{\rm D}]$. Exercise 6 derives the signs. This is an exact second-order consequence of the stated minimally coupled Dirac equation, not an additional nonrelativistic Hamiltonian or a separate imaginary energy observable. The electric term is part of a second-order differential equation.

If instead one uses the full $H_{\rm D}=K_{\rm D}+q\Phi$, direct time differentiation gives

$$
(i\hbar\partial_t)^2\Psi
=H_{\rm D}^2\Psi+i\hbar(\partial_t H_{\rm D})\Psi.
$$

One cannot substitute $H_{\rm D}^2$ alone when the Hamiltonian depends explicitly on time. Even static nonuniform scalar potentials produce the electric commutator in the covariant formulation.

## 3.9 What physical information did the operation expose? {#ch3-39-what-physical-information-did-the-operation-expose}

The productive operation was to square while preserving order. A geometric plane multiplied a momentum commutator, and that commutator measured electromagnetic curvature. The result became a magnetic energy after the dynamics was specified. In the uniform-field example the same factorization controlled both a spectral shift and a positivity bound.

This is an established mechanism, expressible equally through Pauli matrices or Clifford multiplication. GA makes its geometric organization easy to see: the terms discarded when ordinary components commute are exactly the terms that become physically consequential when a connection is introduced.

The next chapter asks what the symmetric and antisymmetric parts of products say about fluctuations and incompatible sharp values. The momentum commutator found here will provide a concrete example for that uncertainty analysis.

## Six core exercises {#ch3-six-core-exercises}

1. **Prediction.** For $B>0$, compare two particles of equal mass and charges $+e$ and $-e$ in the $g=2$ model. Give the lower spin orientation, the spin splitting at a fixed orbital state, and the lowest two distinct transverse energies. Explain why zero total transverse energy does not imply zero orbital kinetic energy.
2. **Derivation.** Starting from $[p_i,A_j]f$, derive the general momentum commutator, the full expansion of $\pi^2f$, and $K^2=\pi^2-q\hbar\mathbf B$. Identify the particular invalid step that would make the magnetic term disappear.
3. **Translation and gauge.** For arbitrary smooth real $\chi(\mathbf x,t)$, prove both $\pi_i'\psi'=U_\chi\pi_i\psi$ and $D_t'\psi'=U_\chi D_t\psi$. Deduce covariance of the Pauli equation. Apply this to potentials obtained by gauging the free problem, and explain why $\mathbf B=0$ alone is a weaker statement.
4. **Transfer.** In the two-dimensional transverse problem use $\mathbf A=(-By/2,Bx/2,0)$ and $qB\ne0$. Normalize
   $f(x,y)=C\exp[-(x^2+y^2)/(4\ell_B^2)]$.
   Show that $a f=0$, that $f\chi_s$ is a zero mode of $K_\perp$, and that its orbital kinetic energy is $\hbar\omega_c/2$. What obstructs simply declaring this a normalized zero-energy state on $\mathbb R^3$?
5. **Assumption check.** Prove the obstruction to a two-by-two Hermitian mass matrix and verify the stated four-by-four free factorization. Starting from the two block equations, obtain the leading Pauli Hamiltonian. Explain why free dispersion and rotation/gauge covariance alone do not fix $g$.
6. **Counterexample and extension.** Give an explicit rest-frame solution of the squared free equation that fails the first-order Dirac equation. Then derive $[D_t,\pi_i]$ and the full electromagnetic second-order equation in section 3.8. Which two distinct errors arise from treating the squared equation as an automatically equivalent scalar wave equation?

[Worked solutions](#solutions3).

## References and status {#ch3-references-and-status}

- R. Gurtler and D. Hestenes, *Consistency in the formulation of the Dirac, Pauli, and Schrödinger theories*, Journal of Mathematical Physics **16**, 573–584 (1975), [DOI](https://doi.org/10.1063/1.522555), [author-hosted text](https://davidhestenes.net/geocalc/pdf/Consistency.pdf), section 2, especially equation (2.13). Direct GA precedent for the reduction and operator identities. We use that mathematical precedent without adopting every interpretive proposal in the paper.
- Ben Simons, *Advanced Quantum Mechanics*, [course page](https://www.tcm.phy.cam.ac.uk/~bds10/aqp.html), [lectures 22–24](https://www.tcm.phy.cam.ac.uk/~bds10/aqp/lec22-24.pdf), the final “Low energy limit of the Dirac equation” section. A conventional signed-charge derivation for comparison.
- David Tong, *The Quantum Hall Effect*, [chapter 1](https://www.damtp.cam.ac.uk/user/tong/qhe/one.pdf), section 1.4, for the orbital Landau problem and its degeneracy. Charge conventions should be translated before comparing ladder operators.

The Pauli square, minimal-Dirac value $g=2$, Landau spectrum, and second-order Dirac equation are established physics. The intended contribution here is their teaching sequence and explicit separation of algebra, dynamics, and domain assumptions. The written derivations and [focused exact checks](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/check_q4.py) support the mathematical statements; they do not establish research novelty or measured learning effectiveness. The [audit record](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/audits/03-squaring-audit.md) records the scope of internal verification.


# 4. Uncertainty, covariance, and geometric area {#ch4}

**Guiding question.** What prevents two observables from both having sharp values, and what does a zero uncertainty bound actually tell us?

Chapter 3 showed that the antisymmetric part of an operator product can carry a magnetic field. Here we retain both parts of a product of fluctuations. Its real symmetric part will describe covariance; its imaginary antisymmetric part will describe the expectation of a commutator. For a single qubit, their combination gives an exact identity whose remaining gap measures mixedness.

The main example uses spin measurements on identically prepared systems. One measures $A$ on some copies and $B$ on others, then estimates the distributions. These are preparation uncertainties: the spreads predicted for a specified state. A theorem about those spreads does not by itself specify the accuracy or disturbance of a joint measuring apparatus. The state and Born postulates remain the physical input.

## 4.1 What information is in a product of fluctuations? {#ch4-41-what-information-is-in-a-product-of-fluctuations}

For a normalized density operator $\rho$, let

$$
\langle O\rangle=\operatorname{tr}(\rho O),\qquad
\delta A=A-\langle A\rangle1,\qquad
V_A=\langle(\delta A)^2\rangle=(\Delta A)^2.
$$

$V_A$ is the variance and $\Delta A$ its nonnegative square root. The symbol $\delta A$ denotes a centered operator, not a standard deviation. We initially take Hermitian operators on a finite-dimensional Hilbert space.

Split the ordered product:

$$
\delta A\,\delta B
=\frac12\{\delta A,\delta B\}+\frac12[A,B].
$$

Here $\{A,B\}=AB+BA$ and $[A,B]=AB-BA$. Define the two real numbers

$$
C_{AB}=\frac12\langle\{\delta A,\delta B\}\rangle,\qquad
M_{AB}=\frac{1}{2i}\langle[A,B]\rangle.
$$

Then

$$
\boxed{\langle\delta A\,\delta B\rangle=C_{AB}+iM_{AB}.}
$$

The symmetric number $C_{AB}$ is the covariance. The antisymmetric number $M_{AB}$ is a state-dependent commutator expectation. The distinction between an operator and its expectation will be essential: $[A,B]\ne0$ does not imply $M_{AB}\ne0$ in every state.

When $A$ and $B$ have the same physical units, covariance can be obtained from variances of separately measured observables:

$$
C_{AB}=\frac12\left[V_{A+B}-V_A-V_B\right].
$$

Expand $(\delta A+\delta B)^2$ to verify this. Thus symmetrized covariance is operationally meaningful without assuming simultaneous sharp values or an ordinary joint probability distribution for incompatible observables. For spin, a nonzero $A+B$ is another spin component multiplied by a known scale.

## 4.2 Why must that product obey an uncertainty bound? {#ch4-42-why-must-that-product-obey-an-uncertainty-bound}

Start with a pure state $|\psi\rangle$. The two fluctuation vectors are

$$
|u\rangle=\delta A|\psi\rangle,\qquad
|v\rangle=\delta B|\psi\rangle.
$$

Their squared lengths are $V_A,V_B$, and their inner product is $C_{AB}+iM_{AB}$. Cauchy–Schwarz therefore gives

$$
\boxed{V_AV_B\ge C_{AB}^2+M_{AB}^2.}
$$

This is the Robertson–Schrödinger preparation uncertainty relation. Dropping the nonnegative covariance term gives the weaker Robertson form,

$$
\Delta A\,\Delta B\ge |M_{AB}|.
$$

For a mixed state, use the matrices $U=\delta A\sqrt\rho$ and $V=\delta B\sqrt\rho$, where $\sqrt\rho$ is the positive square root of the density operator. Regard their entries as components of vectors, with inner product $(U,V)=\operatorname{tr}(U^\dagger V)$. Cyclicity of trace gives the same squared lengths and inner product. Cauchy–Schwarz proves the identical bound for arbitrary density operators.

Equivalently, the table of these inner products is the positive semidefinite Gram matrix

$$
G=
\begin{pmatrix}
V_A&C_{AB}+iM_{AB}\\
C_{AB}-iM_{AB}&V_B
\end{pmatrix},
\qquad \det G\ge0.
$$

The inequality is a positivity statement about a product we already know how to form. It is not an additional postulate about experimental errors.

What does equality require? The two fluctuation vectors must be linearly dependent. If $V_A>0$, this means

$$
\delta B\sqrt\rho=z\,\delta A\sqrt\rho,\qquad
z=\frac{C_{AB}+iM_{AB}}{V_A}.
$$

If either fluctuation vector is zero, the determinant already vanishes; no division by a zero variance is needed. Both variances vanish exactly when the state's support lies in a common eigenspace of the two observables for their respective mean eigenvalues. Operators can fail to commute elsewhere on the Hilbert space while sharing such a subspace. Equality in the commutator-only bound additionally requires $C_{AB}=0$. “Saturation” means equality for that state and those observables. It does not necessarily mean the variance product is the smallest obtainable product across all states.

For the differential operators later in the chapter, assume normalized wavefunctions with finite required moments on a common domain where the displayed products and integrations by parts are valid. Our explicit oscillator and magnetic examples are smooth rapidly decaying functions, so those operations are justified.

## 4.3 What does the geometric product add for a spin? {#ch4-43-what-does-the-geometric-product-add-for-a-spin}

Return to the qubit of chapter 1:

$$
\rho=\frac{1+\mathbf r}{2},\qquad |\mathbf r|\le1.
$$

The GA vectors act by the faithful Pauli representation $e_i\mapsto\sigma_i$, $I\mapsto i1_2$. Write two Hermitian observables, after removing irrelevant identity offsets, as

$$
A=\mathbf a\longleftrightarrow\mathbf a\cdot\boldsymbol\sigma,
\qquad
B=\mathbf b\longleftrightarrow\mathbf b\cdot\boldsymbol\sigma.
$$

The real vectors $\mathbf a,\mathbf b$ may include observable scale factors; they need not be unit vectors. The geometric product

$$
\mathbf a\mathbf b
=\mathbf a\cdot\mathbf b+\mathbf a\wedge\mathbf b
=\mathbf a\cdot\mathbf b+I(\mathbf a\times\mathbf b)
$$

and the trace dictionary give

$$
\langle A\rangle=\mathbf a\cdot\mathbf r,\qquad
V_A=|\mathbf a|^2-(\mathbf a\cdot\mathbf r)^2,
$$

$$
C_{AB}=\mathbf a\cdot\mathbf b
-(\mathbf a\cdot\mathbf r)(\mathbf b\cdot\mathbf r),
\qquad
M_{AB}=\mathbf r\cdot(\mathbf a\times\mathbf b).
$$

The covariance starts from a dot product and subtracts the mean contributions. The commutator expectation takes the component of the spin polarization perpendicular to the measurement plane. The bivector itself need not vanish when that particular component does.

Define the gap in the full inequality,

$$
\mathcal U_{AB}=V_AV_B-C_{AB}^2-M_{AB}^2.
$$

For qubits, direct expansion gives an exact factorization:

$$
\boxed{
\mathcal U_{AB}
=|\mathbf a\wedge\mathbf b|^2(1-|\mathbf r|^2)
=2|\mathbf a\wedge\mathbf b|^2
\left(1-\operatorname{tr}\rho^2\right).
}
$$

Here the positive Euclidean bivector coefficient norm is
$|\mathbf a\wedge\mathbf b|^2=|\mathbf a|^2|\mathbf b|^2-(\mathbf a\cdot\mathbf b)^2$. The bivector's geometric square itself is negative; the norm in this formula is positive.

To verify the factorization, put $x=\mathbf a\cdot\mathbf r$, $y=\mathbf b\cdot\mathbf r$, and $d=\mathbf a\cdot\mathbf b$. Expanding the two real terms gives

$$
V_AV_B-C_{AB}^2
=|\mathbf a|^2|\mathbf b|^2-d^2
-|\mathbf b|^2x^2-|\mathbf a|^2y^2+2dxy.
$$

The determinant of the real Gram matrix of $\mathbf a,\mathbf b,\mathbf r$ equals their squared scalar triple product:

$$
M_{AB}^2
=|\mathbf r|^2\left(|\mathbf a|^2|\mathbf b|^2-d^2\right)
-|\mathbf b|^2x^2-|\mathbf a|^2y^2+2dxy.
$$

Subtracting proves the result. Exercise 2 also proves the determinant statement using an orthonormal frame in the measurement plane.

The two factors have distinct meanings. The area vanishes for parallel observables, where the measurements are functions of the same spin component. The other factor vanishes for a pure state, whose Bloch vector reaches the sphere. Therefore, for nonparallel nonzero qubit observables, full uncertainty saturation is equivalent to purity. For parallel or zero vectors, every state saturates and the gap supplies no purity information.

Why does every pure qubit saturate? Both $\delta A|\psi\rangle$ and $\delta B|\psi\rangle$ are orthogonal to $|\psi\rangle$. In a two-dimensional complex Hilbert space, that orthogonal complement has dimension one. The two fluctuation vectors must be dependent. This explains the equality geometrically without interpreting a pure spin as having definite values along every direction.

For physical spin components $S_{\mathbf a}=(\hbar/2)\mathbf a\cdot\boldsymbol\sigma$, variances, covariance, and $M$ each acquire $\hbar^2/4$. The whole gap acquires $\hbar^4/16$. Keep these factors when translating the dimensionless Pauli examples into angular momentum units.

## 4.4 Worked anchor: a zero commutator expectation with nonzero uncertainty {#ch4-44-worked-anchor-a-zero-commutator-expectation-with-nonzero-uncertainty}

Prepare

$$
\mathbf r=\lambda\frac{e_1+e_2}{\sqrt2},
\qquad 0\le\lambda\le1,
\qquad A=\sigma_x,\quad B=\sigma_y.
$$

Operationally this family is the mixture
$\rho_\lambda=\lambda P_{\mathbf n}+(1-\lambda)1_2/2$, with
$\mathbf n=(e_1+e_2)/\sqrt2$. For $\lambda>0$ it has the same polarization direction and varying length; at zero it is unpolarized. The ideal plus probabilities along $x,y$ are both
$(1+\lambda/\sqrt2)/2$.

The moments are

$$
V_A=V_B=1-\frac{\lambda^2}{2},\qquad
C_{AB}=-\frac{\lambda^2}{2},\qquad M_{AB}=0.
$$

The operators still satisfy $[\sigma_x,\sigma_y]=2i\sigma_z$; only its expectation vanishes. The commutator-only lower bound is zero throughout the family. The complete identity reads

$$
\boxed{
\left(1-\frac{\lambda^2}{2}\right)^2
=\underbrace{\frac{\lambda^4}{4}}_{\text{covariance squared}}
+\underbrace{0}_{\text{commutator expectation squared}}
+\underbrace{1-\lambda^2}_{\text{mixedness gap}}.
}
$$

| Preparation | $V_A=V_B$ | $C_{AB}$ | Variance product | Full lower bound | Gap |
|---|---|---|---|---|---|
| $\lambda=1$, pure | $1/2$ | $-1/2$ | $1/4$ | $1/4$ | $0$ |
| $\lambda=1/\sqrt2$ | $3/4$ | $-1/4$ | $9/16$ | $1/16$ | $1/2$ |
| $\lambda=0$, maximally mixed | $1$ | $0$ | $1$ | $0$ | $1$ |

At the pure endpoint, covariance supplies the entire lower bound. Its negative sign has a direct meaning: the state is an eigenstate of $A+B=\sqrt2\,\mathbf n\cdot\boldsymbol\sigma$, so $V_{A+B}=0$. Consequently $C_{AB}=-(V_A+V_B)/2=-1/2$, and $\delta B|\psi\rangle=-\delta A|\psi\rangle$. Each separate spin component fluctuates, while the combined component is sharp.

At the center, the noncommuting operators remain the same, but both terms on the right of the inequality are zero. The exact identity records the positive gap that the bound alone leaves unspecified.

For nonparallel directions, the gap determines

$$
\operatorname{tr}\rho^2
=1-\frac{\mathcal U_{AB}}{2|\mathbf a\wedge\mathbf b|^2}.
$$

This requires the covariance and commutator expectation as well as both variances. Two variances alone do not generally determine purity. The identity also cannot identify why a state is mixed: different ensembles or an inaccessible entangled partner can produce the same local density operator, as chapter 1 explained. No reduction in measurement cost is implied.

## 4.5 First contrast: can a saturated bound still hide incompatibility? {#ch4-45-first-contrast-can-a-saturated-bound-still-hide-incompatibility}

Take the pure $+x$ state and continue to measure $A=\sigma_x,B=\sigma_y$. Then

$$
V_A=0,\qquad V_B=1,\qquad C_{AB}=M_{AB}=0.
$$

Even the full product relation is the saturated statement $0\ge0$. This is consistent with a sharp $x$ component and an uncertain $y$ component. It supplies no positive product lower bound across all states, because an eigenstate of either observable makes that product zero.

To ask whether both components could become sharp, use their variance sum. For unit measurement directions $\mathbf a,\mathbf b$,

$$
V_A+V_B
=2-\mathbf r^{T}
\left(\mathbf a\mathbf a^{T}+\mathbf b\mathbf b^{T}\right)\mathbf r.
$$

Put $d=\mathbf a\cdot\mathbf b$. In their plane, $\mathbf a+\mathbf b$ and $\mathbf a-\mathbf b$ are eigenvectors of the real matrix in parentheses with eigenvalues $1+d$ and $1-d$. A perpendicular vector has eigenvalue zero. The parallel endpoints follow directly or by continuity.

Since the largest eigenvalue is $1+|d|$ and $|\mathbf r|\le1$,

$$
\boxed{V_A+V_B\ge1-|\mathbf a\cdot\mathbf b|.}
$$

For nonparallel axes the bound is positive and forbids both variances vanishing. It is independent of the prepared state.

This is the best possible lower bound on this sum. For $d>0$, choose a pure polarization along $\mathbf a+\mathbf b$; for $d<0$, choose it along $\mathbf a-\mathbf b$. When $d=0$, every pure direction in the measurement plane attains the bound. When $|d|=1$, a shared spin eigenstate attains zero. Attainability of this sum bound does not mean it describes every allowed pair of variances; complete uncertainty regions contain more information.

For $x,y$, the sum is at least one. Both the sharp-$x$ state with variances $(0,1)$ and the diagonal pure state with $(1/2,1/2)$ attain it. A $+z$ state instead has variances $(1,1)$ and $M_{AB}=1$; it saturates the full product relation with product one. Thus full-product saturation can occur at products zero, one quarter, or one in these three pure preparations. It should not be confused with a universal minimum product.

The $+z$ state and the maximally mixed state also have the same $x,y$ variances. Their commutator expectations are respectively one and zero. This is a concrete reason that two variances alone do not recover the mixedness gap.

## 4.6 Second contrast: does purity imply saturation outside a qubit? {#ch4-46-second-contrast-does-purity-imply-saturation-outside-a-qubit}

Change mathematical space explicitly: consider a one-dimensional particle wavefunction in $L^2(\mathbb R)$. In dimensionless oscillator coordinates, take

$$
Q\psi(\xi)=\xi\psi(\xi),\qquad
P\psi(\xi)=-i\partial_\xi\psi(\xi),\qquad [Q,P]=i.
$$

For a harmonic oscillator define

$$
Q=\frac{a_{\rm osc}+a_{\rm osc}^\dagger}{\sqrt2},
\qquad
P=\frac{a_{\rm osc}-a_{\rm osc}^\dagger}{i\sqrt2}.
$$

The number state $|n\rangle$ has
$\langle a_{\rm osc}\rangle=\langle a_{\rm osc}^2\rangle=0$ and
$\langle a_{\rm osc}^\dagger a_{\rm osc}\rangle=n$.
Expanding the squares and the symmetrized product gives

$$
V_Q=V_P=n+\frac12,\qquad C_{QP}=0,\qquad M_{QP}=\frac12.
$$

Therefore

$$
\mathcal U_{QP}=\left(n+\frac12\right)^2-\frac14=n(n+1).
$$

The ground state saturates. The first excited state is also pure, but its variance product is $9/4$, its lower bound is $1/4$, and its gap is two. Its normalized wavefunction is

$$
\psi_1(\xi)=\sqrt2\,\pi^{-1/4}\xi e^{-\xi^2/2}.
$$

Exercise 5 verifies the moments directly from this function. No finite-dimensional matrices are being substituted for the canonical commutator.

For physical position and momentum,
$x=\sqrt{\hbar/(m\omega)}\,Q$ and
$p=\sqrt{m\hbar\omega}\,P$, so the variance product and its gap acquire a factor $\hbar^2$.

The failure of pure-state saturation is now easy to interpret. The orthogonal complement of $|\psi\rangle$ is no longer one-dimensional. Its two fluctuation vectors need not be dependent. The exact mixedness factorization in section 4.3 is a qubit result, not a general identity identifying uncertainty with mixedness.

## 4.7 How does uncertainty recover the magnetic zero-point energy? {#ch4-47-how-does-uncertainty-recover-the-magnetic-zero-point-energy}

Return to chapter 3's transverse wavefunction and a static uniform field $\mathbf B=B e_3$, with $qB\ne0$. The kinetic momenta satisfy

$$
[\pi_x,\pi_y]=iq\hbar B.
$$

The full uncertainty relation gives

$$
V_{\pi_x}V_{\pi_y}
\ge C_{\pi_x,\pi_y}^2+\frac{q^2\hbar^2B^2}{4}.
$$

Using the arithmetic–geometric mean inequality for the nonnegative variances,

$$
V_{\pi_x}+V_{\pi_y}
\ge2\sqrt{V_{\pi_x}V_{\pi_y}}
\ge\hbar|qB|.
$$

The second moments also contain the squared means. Thus, without solving the complete spectrum,

$$
\boxed{
E_{\rm orbital}
=\frac{\langle\pi_x^2+\pi_y^2\rangle}{2m}
\ge\frac{\hbar|qB|}{2m}
=\frac12\hbar\omega_c.
}
$$

The same magnetic curvature that produced the spin term now enforces positive orbital kinetic energy through an uncertainty bound.

For attainment, each inequality used must be an equality. The kinetic-momentum means must vanish, the variances must be equal, the covariance must vanish, and the full uncertainty relation must be saturated.

The chapter 3 normalized Gaussian in symmetric gauge has precisely those properties:

$$
f(x,y)=\frac{1}{\sqrt{2\pi\ell_B^2}}
e^{-(x^2+y^2)/(4\ell_B^2)},\qquad
\ell_B^2=\frac{\hbar}{|qB|},
$$

$$
\langle\pi_x\rangle=\langle\pi_y\rangle=0,\qquad
V_{\pi_x}=V_{\pi_y}=\frac{\hbar|qB|}{2},\qquad
C_{\pi_x,\pi_y}=0.
$$

With $s=\operatorname{sgn}(qB)$, its equality condition is

$$
\pi_yf=is\,\pi_xf,
\qquad\text{equivalently}\qquad
(\pi_x+is\pi_y)f=0.
$$

This is exactly the annihilation equation used in chapter 3. Attainment of the uncertainty bound and membership in the lowest orbital level meet in the same first-order condition here.

These orbital moments are independent of a separate spin factor. The uncertainty relation alone does not select the spin orientation. In the $g=2$ Pauli model, choosing the spin branch $\sigma_z=s$ adds the energy $-\hbar\omega_c/2$, canceling the positive orbital term. The cancellation leaves the momentum fluctuations intact.

For a spatially varying field, the commutator contribution is instead

$$
M_{\pi_x,\pi_y}=\frac{q\hbar}{2}\langle B_z\rangle.
$$

The expectation is taken in the state. One cannot replace it by a pointwise field, an RMS field, or $\langle|B_z|\rangle$. A vanishing average can make this particular lower bound uninformative. The uniform-field energy formula used constancy explicitly.

## 4.8 What should we carry into dynamics? {#ch4-48-what-should-we-carry-into-dynamics}

The ordered fluctuation product separates covariance from a commutator expectation. Positivity gives an inequality; the qubit geometric product refines it to an exact identity. That identity separates measurement geometry from state mixedness, while its exceptional cases explain why a vanishing lower bound can be misleading.

For fixed qubit observables, rotating the state can change individual variances, covariance, and commutator expectation, but leaves their combined gap unchanged: a rotation preserves $|\mathbf r|$. This follows immediately from the area-times-mixedness factorization. Chapter 5 will turn to evolution and ask what is preserved by unitary dynamics, and how the rotation itself follows from a generator.

## Six core exercises {#ch4-six-core-exercises}

1. **Prediction.** For $A=\sigma_x,B=\sigma_y$, calculate $V_A,V_B,C_{AB},M_{AB}$, the full gap, and the purity for $\mathbf r=(e_1+e_2)/\sqrt2$, $\mathbf r=(e_1+e_2)/2$, and $\mathbf r=0$. Which bounds are saturated? Why does $M_{AB}=0$ not make these observables compatible?
2. **Derivation.** Starting with the geometric product, derive all qubit moments and the exact gap. Prove the Gram-determinant identity by resolving $\mathbf a,\mathbf b,\mathbf r$ in an orthonormal measurement-plane frame. Include parallel and zero-vector cases. Restore the factors for physical spin observables.
3. **Translation.** Prove the Gram positivity argument for a mixed state and the full equality condition, including zero variance. Derive covariance from $V_{A+B}$. Explain what is being measured and why saturation need not minimize the product across all states.
4. **Assumption check.** Derive the optimal variance-sum lower bound for unit qubit directions and give attaining states for positive, negative, and zero $\mathbf a\cdot\mathbf b$. Compare the $+x$, $+z$, and maximally mixed states for $A=\sigma_x,B=\sigma_y$. Can the two variances alone identify purity?
5. **Counterexample.** Normalize $\psi_1(\xi)$, calculate its position and derivative-momentum moments directly, and show that this pure state does not saturate the full relation. Restore the physical $x,p$ units. Identify the dimension-dependent step of the pure-qubit argument that fails.
6. **Transfer.** Use the signed symmetric-gauge Gaussian to calculate the two kinetic-momentum means, second moments, and ordered cross moment. Recover both uncertainty saturation and the orbital energy bound. State the extra spin choice needed for the Pauli cancellation and the correct commutator expectation for nonuniform $B_z$.

[Worked solutions](#solutions4).

## References and status {#ch4-references-and-status}

- E. Schrödinger, *About Heisenberg Uncertainty Relation* (1930), [translated and annotated text](https://arxiv.org/abs/quant-ph/9903100). The covariance improvement and product-based derivation are established.
- S. Mal, T. Pramanik, and A. S. Majumdar, *Detecting mixedness of qutrit systems using the uncertainty relation*, Physical Review A **87**, 012105 (2013), [DOI](https://doi.org/10.1103/PhysRevA.87.012105), [author preprint](https://arxiv.org/abs/1206.0884). Despite its title, equation (5) gives the exact single-qubit area-times-mixedness identity used here for unit axes. The [erratum](https://doi.org/10.1103/PhysRevA.87.039909) corrects qutrit formulas (10) and (14); the qubit result is separate.
- A. A. Abbott, P.-L. Alzieu, M. J. W. Hall, and C. Branciard, *Tight State-Independent Uncertainty Relations for Qubits*, Mathematics **4**, 8 (2016), [article](https://doi.org/10.3390/math4010008), [preprint](https://arxiv.org/abs/1512.02383). Geometric treatment of allowed uncertainty regions, including the distinction between an attainable sum bound and a complete region.
- J. C. Gutiérrez-Vega, *Robertson–Schrödinger uncertainty relation for qubits: a visual approach*, European Journal of Physics **42**, 035401 (2021), [DOI](https://doi.org/10.1088/1361-6404/abd98a), [author's institutional record](https://research.tec.mx/vivo-tec/display/AcademicArticleSCO_85102169184). Direct precedent for a conceptual Bloch-sphere treatment of covariance and pure-qubit equality.

The identities and physical mechanisms are established. The contribution intended here is their organization into an explicit route from geometric multiplication to fluctuation statistics and magnetic energy, with assumptions and exceptional cases visible. See the [exact checks](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/check_q5.py) and [internal audit](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/audits/04-uncertainty-audit.md). Neither verification nor this teaching sequence establishes research novelty or measured learning effectiveness.


# 5. Evolution, generators, and conserved geometry {#ch5}

**Guiding question.** A Hamiltonian can keep acting while a quantum state remains unchanged. What part of the generator actually moves the state, what does that motion preserve, and when does energy uncertainty determine its speed?

We return to the spin-only two-dimensional Hilbert space of [chapter 1](#ch1). Spatial wavefunctions and uncontrolled coupling to other systems are excluded from this chapter's qubit model. We assume differentiable unitary evolution, with piecewise smooth driving allowed, and the state and Born rules already used in the preceding chapters. These assumptions determine a mathematical form for the generator; GA does not select the physical Hamiltonian or derive the unitary postulate.

The operations are differentiation, conjugation by a rotor, and composition in a specified order. The [conventions](#conventions) remain Euclidean $\mathrm{Cl}(3,0)$, $I=e_1e_2e_3$, $I^2=-1$, and the faithful Pauli representation $e_j\leftrightarrow\sigma_j$, $I\leftrightarrow i1$.

## 5.1 What does an infinitesimal unitary transformation tell us? {#ch5-51-what-does-an-infinitesimal-unitary-transformation-tell-us}

Let $U(t)$ evolve a ket from time zero, with $U(0)=1$ and $U^\dagger U=UU^\dagger=1$. Differentiate the second identity:

$$
\dot U U^\dagger+U\dot U^\dagger=0.
$$

Thus $\dot U U^\dagger$ is anti-Hermitian. Multiplying by $i\hbar$ defines a Hermitian generator with energy units:

$$
\boxed{H(t)=i\hbar\dot U U^\dagger.}
$$

Multiplication on the right by $U$ gives $i\hbar\dot U=HU$. For $|\psi(t)\rangle=U(t)|\psi(0)\rangle$,

$$
i\hbar|\dot\psi\rangle=H(t)|\psi\rangle.
$$

Conversely, a Hermitian finite-dimensional $H(t)$, with these regularity assumptions, generates a unitary solution: substituting $\dot U=-iHU/\hbar$ into $d(U^\dagger U)/dt$ gives zero. We have connected the unitary and differential descriptions. Identifying the generator with the physical energy, and specifying its coupling to an apparatus or field, are physical inputs.

For a density operator,

$$
\rho(t)=U(t)\rho(0)U^\dagger(t)
\quad\Longrightarrow\quad
\boxed{\dot\rho=-\frac{i}{\hbar}[H,\rho].}
$$

This equation already gives a stationarity criterion. For a constant $H$, a density operator is stationary exactly when $[H,\rho]=0$. A nonzero generator need not produce a nonzero change in a particular state.

## 5.2 Why does the qubit generator become a rotation plane? {#ch5-52-why-does-the-qubit-generator-become-a-rotation-plane}

Every Hermitian two-by-two Hamiltonian has the form

$$
H(t)=h_0(t)1+\frac{\hbar}{2}
\boldsymbol\Omega(t)\cdot\boldsymbol\sigma,
$$

where $h_0$ is real and $\boldsymbol\Omega$ is a real vector with units of inverse time. The scalar term shifts both energy levels equally. In the column-spinor representation, factor it out:

$$
U(t)=e^{-i\phi_0(t)}R(t),
\qquad
\phi_0(t)=\frac1\hbar\int_0^t h_0(s)\,ds.
$$

The remaining evolution has the GA form

$$
\boxed{
\dot R=-\frac12 I\boldsymbol\Omega R,\qquad
R(0)=1,\qquad R\widetilde R=1.
}
$$

The generator $I\boldsymbol\Omega$ is a bivector: it specifies an oriented rotation plane perpendicular to $\boldsymbol\Omega$. The unitary $U$ includes the overall phase; $R$ is its even rotor part. The GA image $e^{-I\phi_0}$ of the scalar complex phase is not generally even, so it must not be confused with $R$.

To connect with chapter 1's even representative of a normalized ket, call that state rotor $S_\psi$. The same evolving ket is represented by

$$
S_\psi(t)
=R(t)S_\psi(0)e^{-I e_3\phi_0(t)}.
$$

The rightmost factor acts on the reference $|+z\rangle$ as $e^{-i\phi_0}$. This is the established right-phase convention; the propagator rotor acts on the left.

Overall phase cancels from the density operator. Therefore, for pure or mixed qubits,

$$
\mathbf r(t)=R(t)\mathbf r(0)\widetilde R(t).
$$

Differentiate this sandwich, using
$\dot{\widetilde R}=\widetilde R I\boldsymbol\Omega/2$:

$$
\dot{\mathbf r}
=-\frac I2(\boldsymbol\Omega\mathbf r-\mathbf r\boldsymbol\Omega)
=-I(\boldsymbol\Omega\wedge\mathbf r).
$$

Since $\boldsymbol\Omega\wedge\mathbf r
=I(\boldsymbol\Omega\times\mathbf r)$,

$$
\boxed{\dot{\mathbf r}=\boldsymbol\Omega\times\mathbf r.}
$$

The commutator has become the tangent to a rotation. Its direction is perpendicular to both the generator axis and the current Bloch vector.

For constant nonzero $\boldsymbol\Omega$, put
$\omega=|\boldsymbol\Omega|$ and $\mathbf m=\boldsymbol\Omega/\omega$. Split
$\mathbf r_0=\mathbf r_\parallel+\mathbf r_\perp$ relative to $\mathbf m$. Then

$$
\begin{aligned}
R(t)&=\cos\frac{\omega t}{2}
-I\mathbf m\sin\frac{\omega t}{2},\\
\mathbf r(t)&=\mathbf r_\parallel
+\mathbf r_\perp\cos\omega t
+(\mathbf m\times\mathbf r_\perp)\sin\omega t.
\end{aligned}
$$

If $\boldsymbol\Omega=0$, take $R=1$; every density operator is stationary even if $h_0(t)$ produces a changing phase.

For the prescribed spatially uniform magnetic field of the spin part of [chapter 3](#ch3), the chosen $g=2$ Pauli model has

$$
H_{\rm spin}=-\frac{q\hbar}{2m}
\mathbf B\cdot\boldsymbol\sigma,
\qquad
\boldsymbol\Omega=-\frac qm\mathbf B.
$$

Thus
$\dot{\langle\mathbf S\rangle}
=(q/m)\langle\mathbf S\rangle\times\mathbf B$.
The sign uses signed charge $q$. This spin-only description assumes that orbital or environmental variables do not become coupled to the spin in a way that changes its reduced dynamics. A spatially varying field can violate that assumption.

## 5.3 Which quantities does unitary motion preserve? {#ch5-53-which-quantities-does-unitary-motion-preserve}

Differentiate the squared Bloch length:

$$
\frac{d}{dt}|\mathbf r|^2
=2\mathbf r\cdot(\boldsymbol\Omega\times\mathbf r)=0.
$$

The trajectory stays on a sphere of fixed radius inside the Bloch ball. Hence

$$
\operatorname{tr}\rho^2=\frac{1+|\mathbf r|^2}{2}
$$

is constant. More generally, conjugation by a unitary preserves every eigenvalue of $\rho$: if $\rho_0|v\rangle=p|v\rangle$, then
$\rho(t)U|v\rangle=pU|v\rangle$. All spectral functions, including $\operatorname{tr}\rho^k$, are preserved. This remains true for a time-dependent Hamiltonian.

Energy conservation has an additional condition. For an observable $A(t)$, differentiating $\operatorname{tr}(\rho A)$ and cycling the trace gives

$$
\boxed{
\frac{d}{dt}\langle A\rangle
=\langle\partial_t A\rangle
+\frac{i}{\hbar}\langle[H,A]\rangle.
}
$$

For fixed $H$ and $A$, $[H,A]=0$ is sufficient for $\langle A\rangle$ to be constant for every initial state. It is also necessary for that all-state statement: the Hermitian operator $i[H,A]$ must have zero expectation in every pure state, which forces all its eigenvalues to vanish. An expectation can remain constant in one selected state even when the commutator is nonzero.

Putting $A=H(t)$ instead gives

$$
\frac{d}{dt}\langle H\rangle=\langle\partial_t H\rangle.
$$

A fixed Hamiltonian conserves energy expectation. A driven unitary can change it while preserving the state's spectrum and purity. These are different conservation statements.

There are also two equivalent ways to organize the calculation. In the Schrödinger picture the state evolves. In the Heisenberg picture define

$$
A_H(t)=U^\dagger(t)A(t)U(t).
$$

Then
$\operatorname{tr}[\rho(t)A(t)]
=\operatorname{tr}[\rho(0)A_H(t)]$.
For a fixed observable, its coefficient axis is rotated back by
$\widetilde R A R$. For example, with $H=h_0+\hbar\omega\sigma_z/2$,

$$
(\sigma_x)_H
=\sigma_x\cos\omega t-\sigma_y\sin\omega t.
$$

The minus sign is required: the measurement axis rotates oppositely to the actively evolving state. Both pictures give the same probabilities. For general driven $H$, the Heisenberg generator is $H_H=U^\dagger H(t)U$, so
$\dot A_H=(\partial_t A)_H+(i/\hbar)[H_H,A_H]$.

## 5.4 Worked anchor: what changes in a precessing spin? {#ch5-54-worked-anchor-what-changes-in-a-precessing-spin}

Take the constant Hamiltonian and initial density

$$
H=h_0+\frac{\hbar\omega}{2}\sigma_z,
\qquad \omega>0,
\qquad
\rho_0=\frac12(1+\eta\sigma_x),
\qquad 0\le\eta\le1.
$$

Here $\eta$ is the initial Bloch length. At one it is a pure $+x$ spin; at zero it is maximally mixed. Evolution gives

$$
\boxed{
\mathbf r(t)=\eta(\cos\omega t\,e_1+\sin\omega t\,e_2),
\qquad
p_{+x}(t)=\frac{1+\eta\cos\omega t}{2}.
}
$$

The experiment repeatedly prepares the same initial density, evolves for a chosen duration, and measures $x$-spin. The probability changes through the relative phase generated between the two energy eigenstates. At the pure endpoint,

$$
|\psi(t)\rangle
=\frac{e^{-ih_0t/\hbar}}{\sqrt2}
\left(e^{-i\omega t/2}|+z\rangle
+e^{i\omega t/2}|-z\rangle\right).
$$

The overall factor cancels from the probability; the relative phase does not.

| Time | Bloch vector | $p_{+x}$ |
|---|---|---|
| $0$ | $\eta e_1$ | $(1+\eta)/2$ |
| $\pi/(2\omega)$ | $\eta e_2$ | $1/2$ |
| $\pi/\omega$ | $-\eta e_1$ | $(1-\eta)/2$ |
| $2\pi/\omega$ | $\eta e_1$ | $(1+\eta)/2$ |

Throughout the motion,

$$
\operatorname{tr}\rho^2=\frac{1+\eta^2}{2},
\qquad
\langle H\rangle=h_0,
\qquad
(\Delta H)^2=\frac{\hbar^2\omega^2}{4}.
$$

Every member of this family has the same energy distribution: equal populations in the two energy levels. Their transverse coherences, and therefore their motion, differ.

We can watch chapter 4's uncertainties redistribute. For the fixed observables $X=\sigma_x,Y=\sigma_y$, put $c=\cos\omega t,s=\sin\omega t$. Then

$$
\begin{aligned}
V_X&=1-\eta^2c^2,&
V_Y&=1-\eta^2s^2,\\
C_{XY}&=-\eta^2cs,&
M_{XY}&=0.
\end{aligned}
$$

Their full Robertson–Schrödinger gap stays fixed:

$$
\boxed{
\mathcal U_{XY}=V_XV_Y-C_{XY}^2-M_{XY}^2=1-\eta^2.
}
$$

More generally, chapter 4's formula
$\mathcal U_{AB}=|\mathbf a\wedge\mathbf b|^2(1-|\mathbf r|^2)$
shows that this gap is constant for any fixed pair of qubit observables under any unitary evolution. Individual variances need not be constant.

Chapter 1's trace distance gives a second view:

$$
D(\rho_0,\rho(t))
=\frac12|\mathbf r(t)-\mathbf r_0|
=\eta\left|\sin\frac{\omega t}{2}\right|.
$$

At half a revolution it reaches $\eta$. Only $\eta=1$ gives orthogonal states, with distance one. Opposite Bloch vectors inside the ball describe overlapping mixed states.

## 5.5 First contrast: how can energy spread exist without motion? {#ch5-55-first-contrast-how-can-energy-spread-exist-without-motion}

Compare the anchor with a density aligned with the same generator:

$$
\rho_{\parallel}
=\frac12(1+\eta\sigma_z),
\qquad 0\le\eta\le1.
$$

It commutes with $H$, so it is stationary. Nevertheless,

$$
(\Delta H)^2
=\frac{\hbar^2\omega^2}{4}(1-\eta^2).
$$

For $\eta<1$, this is positive. Different energy outcomes occur in the stationary ensemble. Energy spread alone does not imply that its density operator changes. At $\eta=1$, the pure energy eigenstate accumulates only an overall phase and has zero variance.

The distinction has an exact geometric form. For an arbitrary qubit and its instantaneous Hamiltonian,

$$
(\Delta H)^2
=\frac{\hbar^2}{4}
\left[|\boldsymbol\Omega|^2
-(\boldsymbol\Omega\cdot\mathbf r)^2\right].
$$

Meanwhile,

$$
|\dot{\mathbf r}|^2
=|\boldsymbol\Omega\times\mathbf r|^2
=|\boldsymbol\Omega|^2|\mathbf r|^2
-(\boldsymbol\Omega\cdot\mathbf r)^2.
$$

Subtract:

$$
\boxed{
\frac{4(\Delta H)^2}{\hbar^2}
=|\dot{\mathbf r}|^2
+|\boldsymbol\Omega|^2(1-|\mathbf r|^2).
}
$$

The first term records motion of the Bloch vector. The second is a nonnegative mixedness contribution to the energy variance. It does not identify whether the mixed state arose from an ensemble of preparations or from ignoring another system.

The Bloch speed is operationally related to infinitesimal trace distance:

$$
v_D(t)
:=\lim_{\epsilon\downarrow0}
\frac{D(\rho(t+\epsilon),\rho(t))}{\epsilon}
=\frac12|\dot{\mathbf r}|
\le\frac{\Delta H}{\hbar}.
$$

For nonzero $\boldsymbol\Omega$, equality holds exactly for pure states. When $\boldsymbol\Omega=0$, both sides vanish for every state. These statements concern the instantaneous rate, not a claim that a finite trace distance equals integrated speed.

At the center of the Bloch ball, $\rho=1/2$ is stationary under every qubit unitary, while $\Delta H=\hbar|\boldsymbol\Omega|/2$ for a nonzero generator. This is the most direct counterexample to identifying energy uncertainty with mixed-state motion.

## 5.6 How quickly can a pure state become distinguishable? {#ch5-56-how-quickly-can-a-pure-state-become-distinguishable}

For a normalized pure ket, a phase change alone should contribute no distance. Subtract its component along the ray:

$$
|\dot\psi_\perp\rangle
=(1-|\psi\rangle\langle\psi|)|\dot\psi\rangle
=-\frac{i}{\hbar}(H-\langle H\rangle)|\psi\rangle.
$$

Chapter 2's metric, with its stated normalization, is

$$
ds^2
=\langle d\psi|d\psi\rangle
-|\langle\psi|d\psi\rangle|^2.
$$

Taking the norm of the perpendicular velocity gives

$$
\boxed{\frac{ds}{dt}=\frac{\Delta H}{\hbar}.}
$$

This is exact for pure-state Schrödinger evolution. It does not require a constant Hamiltonian. For a pure qubit with unit Bloch vector $\mathbf n$, the same metric is
$ds^2=|d\mathbf n|^2/4$, in agreement with the preceding variance identity.

For two pure qubit endpoints, let their Bloch angle be $\gamma\in[0,\pi]$. Their overlap has magnitude $\cos(\gamma/2)$, and the shortest path in this metric has length $\gamma/2$. Thus the endpoint distance is

$$
d_{\rm FS}
=\arccos|\langle\psi(0)|\psi(T)\rangle|.
$$

A path cannot be shorter than that shortest arc:

$$
\boxed{
\arccos|\langle\psi(0)|\psi(T)\rangle|
\le \frac1\hbar\int_0^T\Delta H(t)\,dt.
}
$$

For a constant Hamiltonian, both $\langle H\rangle$ and $\langle H^2\rangle$ are conserved, so $\Delta H$ is constant. Reaching an orthogonal ray therefore requires

$$
\boxed{
T_\perp\ge\frac{\pi\hbar}{2\Delta H},
\qquad \Delta H>0.
}
$$

This is the Mandelstam–Tamm orthogonalization bound. The energy-uncertainty/path-length relation is established geometric quantum mechanics, associated with Anandan and Aharonov. Metric normalizations matter: multiplying $ds^2$ by four doubles both reported distances and speeds, leaving the time bound unchanged.

The pure equatorial anchor attains the bound: $\Delta H=\hbar\omega/2$, its path is a great semicircle, and $T_\perp=\pi/\omega$. Equality in the endpoint inequality requires a shortest geodesic segment without retracing; continuing around the same orbit need not preserve endpoint equality.

A lower bound is not a guarantee that the target can be reached. If a pure initial Bloch vector makes polar angle $\theta$ with the fixed generator axis, the rotation formula gives

$$
|\langle\psi(0)|\psi(t)\rangle|^2
=1-\sin^2\theta\,\sin^2\frac{\omega t}{2}.
$$

Unless $\theta=\pi/2$, this never vanishes. For an energy eigenstate, $\Delta H=0$ and the ray is stationary; do not divide by zero to define an orthogonalization time.

There is also a local observable version. For a fixed $A$, the expectation equation and chapter 4's commutator bound give

$$
\left|\frac{d}{dt}\langle A\rangle\right|
\le\frac{2\Delta H\,\Delta A}{\hbar}.
$$

If the derivative is nonzero, the time scale
$\tau_A=\Delta A/|d\langle A\rangle/dt|$ obeys
$\tau_A\Delta H\ge\hbar/2$.
Here time is the evolution parameter. No time operator or measurement-duration uncertainty has been assumed.

## 5.7 Second contrast: why do two pulse orders give different states? {#ch5-57-second-contrast-why-do-two-pulse-orders-give-different-states}

For a fixed Hamiltonian, $U(t)=e^{-iHt/\hbar}$. For a driven Hamiltonian, replacing $Ht$ by $\int H\,dt$ is generally insufficient. A short later interval acts on the state produced by all earlier intervals, so its factor appears on the left.

Consider two ideal quarter-turn pulses, with the scalar energy offsets set to zero:

$$
U_x=e^{-i\pi X/4}=\frac{1-iX}{\sqrt2},
\qquad
U_z=e^{-i\pi Z/4}=\frac{1-iZ}{\sqrt2}.
$$

Their GA forms replace $iX,iZ$ by $Ie_1,Ie_3$. Multiplying in order,

$$
\begin{aligned}
U_zU_x&=\frac12[1-i(X+Y+Z)],\\
U_xU_z&=\frac12[1-i(X-Y+Z)].
\end{aligned}
$$

The oriented $Y$ contribution changes sign. On an initial $+z$ state:

| First pulse, then second | Bloch-vector path | Final $p_{+x}$ |
|---|---|---|
| $x$, then $z$ | $e_3\to-e_2\to e_1$ | $1$ |
| $z$, then $x$ | $e_3\to e_3\to-e_2$ | $1/2$ |

The two protocols have the same Hamiltonian integral,
$\int H\,dt=\hbar\pi(X+Z)/4$, but different propagators and final probabilities. The integral does not record the order.

For a general driven qubit,

$$
[H(t),H(t')]
=\frac{i\hbar^2}{2}
[\boldsymbol\Omega(t)\times\boldsymbol\Omega(t')]
\cdot\boldsymbol\sigma.
$$

Pairwise commutation at all times is a sufficient condition for the ordinary exponential

$$
U(T)=\exp\left[-\frac{i}{\hbar}\int_0^T H(t)\,dt\right].
$$

For example, it holds if the generator always points along one fixed axis, even when its magnitude changes. Without such a condition, the general prescription is

$$
U(T)=\mathcal T\exp\left[-\frac{i}{\hbar}\int_0^T H(t)\,dt\right],
$$

where $\mathcal T$ denotes the limit of chronological products with later factors on the left. We use commutation as a sufficient simplification criterion, not as a claim that every exceptional endpoint equality requires it.

Time ordering here is the physical consequence of composing rotations in different planes.

## 5.8 What changes when the spin is part of a larger system? {#ch5-58-what-changes-when-the-spin-is-part-of-a-larger-system}

An isolated qubit unitary preserves Bloch length, purity, and the fixed-observable uncertainty gap. If a spin's reduced purity changes, this description needs additional degrees of freedom or a different dynamical model. Chapter 6 will introduce the joint-state structure and show how unitary evolution of a composite system can change the state and purity of one part. It will also distinguish information stored locally from information stored in correlations.

## Six core exercises {#ch5-six-core-exercises}

1. **Prediction.** For the precession anchor, obtain $\rho(t)$, $p_{+x}(t)$, the four-time table, purity, energy mean and variance, and the fixed-$X,Y$ uncertainty gap. Derive its trace distance from $\rho_0$. Why does a half-turn give orthogonal states only at $\eta=1$?
2. **Derivation.** Starting with $UU^\dagger=1$, prove that $H=i\hbar\dot U U^\dagger$ is Hermitian and derive the density evolution equation. For the qubit Hamiltonian, derive the rotor equation, Bloch equation, and length conservation. Explain the overall scalar phase and its translation into the even state rotor's right phase. What physical assumption entered before this derivation?
3. **Translation.** Derive the expectation evolution equation and the all-state conservation criterion for fixed $H,A$. Give a state in which $\langle X\rangle$ stays constant under a nonzero $Z$ generator even though $[H,X]\ne0$. Calculate $X_H(t)$ with its sign. For $H(t)=\hbar\omega(t)Z/2$ and an initial $+z$ state, calculate purity and energy change.
4. **Counterexample.** Derive the general qubit energy-variance/motion identity. Evaluate it for the stationary $\rho_\parallel$ and the maximally mixed state. Derive the infinitesimal trace-distance speed and its equality cases. Include $\boldsymbol\Omega=0$, and explain why mixedness does not identify a unique preparation history.
5. **Assumption check.** Derive the pure-state metric speed by removing the phase component of $|\dot\psi\rangle$. Obtain the endpoint and orthogonalization bounds, and show that the pure equatorial anchor attains them up to its first orthogonal point. For an initial polar angle $\theta=\pi/3$, calculate $\Delta H$, the minimum survival probability, and the orthogonalization lower bound; explain why the orbit nevertheless never becomes orthogonal. Derive the local observable time-scale inequality and state its nonzero-derivative condition.
6. **Transfer.** Multiply both quarter-turn pulse orders explicitly and apply them to $|+z\rangle$, retaining enough phase information to verify the final Bloch vectors and $p_{+x}$. Show that their Hamiltonian integrals agree, and derive the different-time commutator and a sufficient condition for eliminating time ordering. For the uniform magnetic spin Hamiltonian of chapter 3, identify $\boldsymbol\Omega$ for signed $q$, explain the electron sign, and state the assumption permitting a spin-only unitary model.

[Worked solutions](#solutions5).

## References and status {#ch5-references-and-status}

- D. Hestenes, *Oersted Medal Lecture 2002: Reforming the mathematical language of physics*, American Journal of Physics **71**, 104–121 (2003), [DOI](https://doi.org/10.1119/1.1522700), [author's manuscript](https://davidhestenes.net/geocalc/pdf/OerstedMedalLecture.pdf). Equations (101)–(105) give direct precedent for the rotor derivative, spin precession, and magnetic rotor equation. The mathematical equivalence is used here without adopting additional interpretations of spin as literal internal motion.
- J. Anandan and Y. Aharonov, *Geometry of quantum evolution*, Physical Review Letters **65**, 1697–1700 (1990), [DOI](https://doi.org/10.1103/PhysRevLett.65.1697), [author-hosted article](https://www.tau.ac.il/~yakir/yahp/yh64). Direct precedent for the relation between energy uncertainty and length in projective state space.
- S. Todadri, MIT 8.321 *Quantum Theory I* (2017), notes prepared by A. Turner: [lecture 7](https://ocw.mit.edu/courses/8-321-quantum-theory-i-fall-2017/resources/mit8_321f17_lec7/) for spin precession and pictures, and [lecture 8](https://ocw.mit.edu/courses/8-321-quantum-theory-i-fall-2017/resources/mit8_321f17_lec8/) for driven evolution and chronological products. These provide a conventional Hilbert-space comparison.

The mechanisms are established quantum mechanics or elementary qubit consequences. The instructional contribution intended here is the connected route from an infinitesimal generator to rotation, conservation, uncertainty, distinguishability, and order of operations. No research-priority or measured teaching-effectiveness claim is made. See the [exact checks](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/check_q6.py) and [internal audit](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/audits/05-evolution-audit.md).


# 6. Combining systems: local states and joint geometry {#ch6}

**Guiding question.** How can a closed pair remain in a pure state while each part loses its definite spin direction? What joint measurements distinguish entanglement from ordinary correlation?

In [chapter 5](#ch5), a spin evolving by its own unitary preserved its Bloch-vector length. Here the unitary acts on **two distinguishable qubit subsystems**, $A$ and $B$. A local observer has access to only one. We assume the quantum composition rule

$$
\mathcal H_{AB}=\mathbb C^2\otimes_{\mathbb C}\mathbb C^2,
$$

along with the density-operator, Born, and unitary rules already used. This tensor-product postulate is additional physical structure; it does not follow from the single-spin geometric product. Identical-particle exchange and relativistic field theory are outside this model.

The useful operations are separating local and joint algebra sectors, reducing a state to one subsystem, and differentiating the resulting local geometry. We will follow one exactly solvable interaction through a complete cycle from a product state, through maximal entanglement, to another product state.

## 6.1 What must change in the algebra when we add a second spin? {#ch6-61-what-must-change-in-the-algebra-when-we-add-a-second-spin}

Choose $|0\rangle=|+z\rangle$ and $|1\rangle=|-z\rangle$ for each subsystem. A normalized pure joint state has four complex amplitudes:

$$
|\psi\rangle=a|00\rangle+b|01\rangle+c|10\rangle+d|11\rangle,
\qquad |a|^2+|b|^2+|c|^2+|d|^2=1.
$$

The first label refers to $A$. An operation on $A$ changes that label; an operation on $B$ changes the second. Make the two copies of the chapter 1 algebra explicit:

$$
e_i^A=\sigma_i\otimes1_2,\qquad
e_j^B=1_2\otimes\sigma_j.
$$

Within either copy, the usual Pauli/Clifford product holds. Between copies,

$$
\boxed{[e_i^A,e_j^B]=0.}
$$

The labels do not denote six mutually anticommuting spatial vectors. They denote two commuting observable algebras, each with its own three spin directions. Thus $e_x^Ae_y^B$ is a joint observable: its expectation is the correlation between the two local outcomes. It is not the spatial bivector $e_xe_y$ of one copy.

The two pseudoscalars also share one physical complex structure:

$$
I_A=e_1^Ae_2^Ae_3^A=i1_4
=e_1^Be_2^Be_3^B=I_B.
$$

This reflects $(i|\psi_A\rangle)\otimes|\psi_B\rangle
=|\psi_A\rangle\otimes(i|\psi_B\rangle)$. The observable algebra is
$M_2(\mathbb C)\otimes_{\mathbb C}M_2(\mathbb C)\cong M_4(\mathbb C)$, with real dimension $32$. Its Hermitian part has real dimension $16$.

**Optional real-algebra bridge.** Starting instead with the unrestricted real tensor product of two $\mathrm{Cl}(3,0)$ copies gives dimension $64$ and initially independent $I_A,I_B$. The central projector

$$
E=\frac12(1-I_AI_B)
$$

satisfies

$$
E^2=E,\qquad I_AE=I_BE,\qquad (I_AE)^2=-E.
$$

Restrict to the ideal selected by $E$, where $E$ acts as the identity. This identifies the two imaginary units and leaves the required $32$ real dimensions. In the displayed matrix representation, the identification is already made and $E=1_4$. This standard GA construction is the two-subsystem version of the correlator in Havel and Doran [1, equation (3.19)].

We will use the explicit Pauli representation to keep the composite structure visible. Local spatial rotors retain their meaning. A general entangling joint unitary need not factor into local rotors and is not an ordinary rotation of one three-dimensional vector.

## 6.2 What can a local observer determine about a joint state? {#ch6-62-what-can-a-local-observer-determine-about-a-joint-state}

Every Hermitian, trace-one joint operator has the expansion

$$
\boxed{
\rho_{AB}=\frac14\left[
1_4+\sum_i r_i e_i^A+\sum_j s_j e_j^B
+\sum_{ij}T_{ij}e_i^Ae_j^B
\right].
}
$$

The $3+3+9=15$ real coefficients are measurable expectations:

$$
r_i=\operatorname{tr}(\rho_{AB}e_i^A),\quad
s_j=\operatorname{tr}(\rho_{AB}e_j^B),\quad
T_{ij}=\operatorname{tr}(\rho_{AB}e_i^Ae_j^B).
$$

Not every choice of these coefficients is a state; positivity of $\rho_{AB}$ remains a constraint. We consider positive operators throughout.

For unit measurement axes $\mathbf a,\mathbf b$, and outcomes
$\alpha,\beta\in\{+1,-1\}$, multiply the two local projectors and take the trace:

$$
\boxed{
p_{\alpha\beta}(\mathbf a,\mathbf b)
=\frac14\left[
1+\alpha\,\mathbf a\cdot\mathbf r
+\beta\,\mathbf b\cdot\mathbf s
+\alpha\beta\,\mathbf a^TT\mathbf b
\right].
}
$$

Summing over Bob's outcome eliminates both terms containing $\beta$. Alice's probabilities depend only on $\mathbf r$; her measurements alone cannot determine $T$.

This motivates the **reduced state**. It is the unique operator satisfying, for every local observable $A$,

$$
\operatorname{tr}_{AB}[\rho_{AB}(A\otimes1_2)]
=\operatorname{tr}_A(\rho_AA).
$$

Using $\operatorname{tr}\sigma_i=0$ and $\operatorname{tr}1_2=2$,

$$
\boxed{
\rho_A=\operatorname{tr}_B\rho_{AB}
=\frac12(1_2+\mathbf r\cdot\boldsymbol\sigma),
\qquad
\rho_B=\frac12(1_2+\mathbf s\cdot\boldsymbol\sigma).
}
$$

The partial trace keeps the identity sector of the ignored factor, with its trace factor of two. It describes the statistics available to a local observer. It does not itself measure, destroy, or physically remove the other spin [3, section 2.3.1].

Trace orthogonality of the sixteen joint basis elements gives another useful projection:

$$
\boxed{
\mathcal P_{AB}:=\operatorname{tr}\rho_{AB}^2
=\frac14\left(1+|\mathbf r|^2+|\mathbf s|^2+\|T\|_F^2\right),
}
$$

where $\|T\|_F^2=\sum_{ij}T_{ij}^2$. Meanwhile,
$\mathcal P_A=(1+|\mathbf r|^2)/2$ and
$\mathcal P_B=(1+|\mathbf s|^2)/2$. For a pure joint state,

$$
|\mathbf r|^2+|\mathbf s|^2+\|T\|_F^2=3.
$$

This is exact quadratic accounting of purity in local and joint coefficients. It is not a definition of an additive entropy or a universal amount of information.

To identify correlations beyond a product state, define

$$
\boxed{\Gamma=T-\mathbf r\mathbf s^T.}
$$

Expanding $\rho_A\otimes\rho_B$ shows that $\Gamma=0$ exactly when the state is a product. A nonzero $\Gamma$ means correlation, but does not by itself mean entanglement.

Local rotors act separately on the two sets of spin axes. If their three-dimensional rotations are $O_A,O_B\in SO(3)$, then

$$
\mathbf r\mapsto O_A\mathbf r,\qquad
\mathbf s\mapsto O_B\mathbf s,\qquad
T\mapsto O_ATO_B^T.
$$

Local rotations can reorient the correlation pattern. They preserve its singular values and Frobenius norm, as well as both local purities.

## 6.3 When does local mixedness certify entanglement? {#ch6-63-when-does-local-mixedness-certify-entanglement}

A pure product ket factors as $|u\rangle_A\otimes|v\rangle_B$.
A mixed state is **separable** if it can be written

$$
\rho_{AB}=\sum_\lambda p_\lambda
\rho_A^{(\lambda)}\otimes\rho_B^{(\lambda)},
\qquad p_\lambda\ge0,\qquad\sum_\lambda p_\lambda=1.
$$

It is entangled if no such decomposition exists. The definition concerns the state, not a preferred ensemble used to describe it. An entangled-ket decomposition of a mixed state does not establish that the state is entangled.

For the four-amplitude pure state of section 6.1, collect the coefficients into a matrix with rows indexed by $A$ and columns by $B$:

$$
W=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
$$

Direct reduction gives

$$
\rho_A=WW^\dagger,\qquad
\rho_B=W^TW^*.
$$

The transpose in the second formula follows from the declared index order. Both reduced states have the same nonzero eigenvalues. Indeed, a singular-value decomposition of $W$ yields the Schmidt form

$$
|\psi\rangle
=\sqrt p\,|a_0b_0\rangle
+\sqrt{1-p}\,|a_1b_1\rangle,
\qquad 0\le p\le1,
$$

with orthonormal local bases. The eigenvalues of each reduced state are $p,1-p$ [1, equations (3.28)–(3.29); 3, section 2.4].

The ket factors exactly when $W$ has rank one, equivalently $ad-bc=0$. For a normalized pure state, the standard pure-state concurrence is

$$
\mathcal C=2|ad-bc|.
$$

Since

$$
\det\rho_A=|ad-bc|^2=\frac{1-|\mathbf r|^2}{4},
$$

we obtain

$$
\boxed{
\mathcal C^2=1-|\mathbf r|^2=1-|\mathbf s|^2,
\qquad
1-\mathcal P_A=1-\mathcal P_B=\frac{\mathcal C^2}{2}.
}
$$

Thus, **given a pure joint state**, local loss of Bloch length measures its entanglement. A product has $\mathcal C=0$; maximal entanglement has $\mathcal C=1$ and maximally mixed local states. This is the familiar pure-state relation, expressed in the local geometry [2].

The premise matters. If joint purity is unknown, local mixedness can also arise from independent preparation noise or ordinary correlated randomness. Section 6.6 will give three explicit states with identical local density operators and different entanglement.

There is also a direct bridge to [chapter 4](#ch4). For Alice's dimensionless observables $\mathbf u\cdot\boldsymbol\sigma$ and $\mathbf v\cdot\boldsymbol\sigma$, its full uncertainty gap becomes

$$
\boxed{\mathcal U_{\mathbf u,\mathbf v}
=|\mathbf u\wedge\mathbf v|^2\mathcal C^2
\quad\text{when the joint state is pure}.}
$$

Nonparallel local observables can therefore diagnose entanglement through their full uncertainty gap if joint purity is independently known. Parallel observables have zero area and give no such diagnostic. This is a consequence of two already derived identities, not a separate uncertainty principle.

## 6.4 Anchor: how does a pure pair lose and recover local spin direction? {#ch6-64-anchor-how-does-a-pure-pair-lose-and-recover-local-spin-direction}

Start from $|00\rangle$, and choose the time-independent interaction

$$
H_{\mathrm{int}}=\frac{\hbar\kappa}{2}X_AY_B,
\qquad \kappa>0,\qquad \theta=\kappa t.
$$

Here $X_A=e_x^A$, $Y_B=e_y^B$, and $\kappa$ has units of inverse time. This is a specified Hamiltonian model, not a coupling law derived from GA.

Let $K=X_AY_B$. It is Hermitian, $K^2=1_4$, and
$K|00\rangle=i|11\rangle$. Expanding its exponential into even and odd powers gives

$$
U(t)=\cos\frac\theta2\,1_4-i\sin\frac\theta2\,K,
$$

and therefore

$$
\boxed{
|\psi_\theta\rangle
=\cos\frac\theta2\,|00\rangle
+\sin\frac\theta2\,|11\rangle.
}
$$

The plus sign is fixed by $Y|0\rangle=i|1\rangle$. The pair is pure at every time. Taking local and joint expectations gives

$$
\begin{aligned}
\mathbf r&=\mathbf s=\cos\theta\,e_z,\\
T&=\operatorname{diag}(\sin\theta,-\sin\theta,1),\\
\Gamma&=\operatorname{diag}(\sin\theta,-\sin\theta,\sin^2\theta).
\end{aligned}
$$

For example, $ZZ$ has eigenvalue $+1$ on both occupied basis states, whereas $XX$ exchanges them and $YY$ exchanges them with a minus sign. These operations give $T_{zz}=1$, $T_{xx}=\sin\theta$, and $T_{yy}=-\sin\theta$.

Consequently,

$$
\mathcal P_A=\mathcal P_B=\frac{1+\cos^2\theta}{2},
\qquad \mathcal C=|\sin\theta|.
$$

| Interaction angle | Joint state | Each local Bloch vector | Each local purity | Concurrence |
|---|---|---|---|---|
| $0$ | $\lvert00\rangle$ | $+e_z$ | $1$ | $0$ |
| $\pi/2$ | $\lvert\Phi^+\rangle=(\lvert00\rangle+\lvert11\rangle)/\sqrt2$ | $0$ | $1/2$ | $1$ |
| $\pi$ | $\lvert11\rangle$ | $-e_z$ | $1$ | $0$ |

At the midpoint, every local spin axis gives equal probabilities. Nevertheless, the pair has the definite correlations $XX=+1$, $YY=-1$, and $ZZ=+1$. One Bloch vector cannot encode these joint facts.

The purity accounting makes the redistribution explicit:

$$
|\mathbf r|^2+|\mathbf s|^2=2\cos^2\theta,
\qquad
\|T\|_F^2=1+2\sin^2\theta.
$$

Their sum remains $3$. Joint unitary evolution has moved the state through configurations with different amounts of locally accessible polarization. At $\theta=\pi$, the local states are pure again. Reduced mixing can therefore arise and reverse while the complete pair remains pure; no irreversible loss of global purity is required.

## 6.5 What breaks the single-spin rotation equation? {#ch6-65-what-breaks-the-single-spin-rotation-equation}

The anchor's Bloch vector changes length. To locate the term responsible, take a general two-qubit Hamiltonian, dropping an irrelevant scalar multiple of the identity:

$$
H=\frac{\hbar}{2}\left[
\boldsymbol\Omega_A\cdot\boldsymbol\sigma^A
+\boldsymbol\Omega_B\cdot\boldsymbol\sigma^B
+\sum_{ij}G_{ij}\sigma_i^A\sigma_j^B
\right].
$$

The coefficients are real and have units of inverse time; they may depend smoothly on time. Write $\mathbf g_j$ for column $j$ of $G$, and $\mathbf t_j$ for column $j$ of $T$. Both are vectors in Alice's coefficient space, indexed by Bob's axis $j$.

Apply Ehrenfest's equation to the fixed local observable $\sigma_k^A$. Bob's local Hamiltonian commutes with it. The other terms give

$$
\dot r_k=(\boldsymbol\Omega_A\times\mathbf r)_k
+\sum_{ij\ell}G_{ij}\epsilon_{ki\ell}T_{\ell j}.
$$

The same commutator-to-wedge conversion used in chapter 5 now gives

$$
\dot{\mathbf r}
=\boldsymbol\Omega_A\times\mathbf r
+\sum_j\mathbf g_j\times\mathbf t_j.
$$

Substitute $T=\mathbf r\mathbf s^T+\Gamma$, and let
$\boldsymbol\Gamma_j$ be column $j$ of $\Gamma$:

$$
\boxed{
\dot{\mathbf r}
=(\boldsymbol\Omega_A+G\mathbf s)\times\mathbf r
+\sum_j\mathbf g_j\times\boldsymbol\Gamma_j.
}
$$

In Alice's GA, each cross product is the dual of a bivector:
$\mathbf g_j\times\boldsymbol\Gamma_j=-I_A(\mathbf g_j\wedge\boldsymbol\Gamma_j)$. The first term is tangent to a sphere of constant $|\mathbf r|$, just as in chapter 5. It includes the field generated by Bob's mean polarization. The connected-correlation term need not be perpendicular to $\mathbf r$.

Differentiate $\mathcal P_A=(1+|\mathbf r|^2)/2$:

$$
\boxed{
\frac{d\mathcal P_A}{dt}
=\mathbf r\cdot\dot{\mathbf r}
=\sum_j
\mathbf r\cdot
(\mathbf g_j\times\boldsymbol\Gamma_j).
}
$$

This equation separates rotation from change of local purity. A locally applied field only rotates Alice's vector. An interaction can change its length through joint correlations. The equation is not closed in $\rho_A$: knowledge of Alice's state and the Hamiltonian does not in general supply the missing joint $T$.

For the anchor, $G_{xy}=\kappa$ is the only nonzero coupling. Thus
$\mathbf g_y=\kappa e_x$ and
$\boldsymbol\Gamma_y=-\sin\theta\,e_y$, giving

$$
\dot{\mathbf r}=-\kappa\sin\theta\,e_z,\qquad
\dot{\mathcal P}_A=-\kappa\sin\theta\cos\theta.
$$

At the initial product state, $\Gamma=0$, so the first purity derivative vanishes. That does not prevent entanglement from starting:

$$
\mathcal P_A(t)=1-\frac{\kappa^2t^2}{2}+O(t^4).
$$

The first change is quadratic. At maximal entanglement, $\mathbf r=0$, and the purity derivative again vanishes; the state is at the minimum possible local purity.

Connected correlation is the relevant quantity in this equation, including in mixed joint states. Neither $\Gamma\ne0$ nor $\dot{\mathcal P}_A\ne0$ is an entanglement certificate without further assumptions. Exercise 4 supplies an explicitly separable state with a nonzero instantaneous purity derivative.

## 6.6 First contrast: can three different joint states look identical locally? {#ch6-66-first-contrast-can-three-different-joint-states-look-identical-locally}

Compare the Bell state with a correlated mixture of two product states and with two independent maximally mixed spins:

$$
\rho_{\mathrm{Bell}}=|\Phi^+\rangle\langle\Phi^+|,
\qquad
\rho_{\mathrm{cl}}=\frac12\left(|00\rangle\langle00|+|11\rangle\langle11|\right),
\qquad
\rho_{\mathrm{ind}}=\frac14\,1_4.
$$

All three have $\rho_A=\rho_B=1_2/2$.

| Joint state | $T$ | Joint purity | Structure |
|---|---|---|---|
| $\rho_{\mathrm{Bell}}$ | $\operatorname{diag}(1,-1,1)$ | $1$ | Entangled |
| $\rho_{\mathrm{cl}}$ | $\operatorname{diag}(0,0,1)$ | $1/2$ | Separable and correlated |
| $\rho_{\mathrm{ind}}$ | $0$ | $1/4$ | Product of two mixed states |

Both the first and second states always give matching $Z$ outcomes. Their transverse correlations differ. No local measurement on one spin alone can distinguish the three states, even on independently prepared copies.

How much joint data suffices to certify entanglement here? The Bell projector expands as

$$
P_{\Phi^+}=\frac14(1_4+X_AX_B-Y_AY_B+Z_AZ_B).
$$

Its overlap with any state is

$$
F_{\Phi^+}:=\operatorname{tr}(\rho_{AB}P_{\Phi^+})
=\frac14(1+T_{xx}-T_{yy}+T_{zz}).
$$

For a product state with local Bloch vectors $\mathbf a,\mathbf b$, set
$D=\operatorname{diag}(1,-1,1)$. Then

$$
F_{\Phi^+}=\frac14(1+\mathbf a\cdot D\mathbf b)
\le\frac14(1+|\mathbf a||\mathbf b|)
\le\frac12.
$$

Linearity extends the bound to every separable mixture. Therefore

$$
\boxed{F_{\Phi^+}>\frac12\quad\Longrightarrow\quad
\rho_{AB}\text{ is entangled}.}
$$

Three calibrated correlation measurements provide this sufficient test within the two-qubit model. The proof does not require a full reconstruction of the density operator.

For the anchor over $0\le\theta\le\pi$,
$F_{\Phi^+}=(1+\sin\theta)/2$, so it detects every entangled member of that interval. It is not a complete test: the orthogonal Bell state
$|\Phi^-\rangle=(|00\rangle-|11\rangle)/\sqrt2$ is maximally entangled but has $F_{\Phi^+}=0$. Failing one witness does not prove separability.

## 6.7 Second contrast: can a remote measurement change Alice's state? {#ch6-67-second-contrast-can-a-remote-measurement-change-alices-state}

The answer depends on whether Alice conditions on Bob's recorded outcome.
Let Bob measure a unit axis $\mathbf b$, with projector
$P_{\beta\mathbf b}=(1_2+\beta\mathbf b\cdot\boldsymbol\sigma)/2$.
The unnormalized state associated with outcome $\beta$ is

$$
\begin{aligned}
\widetilde\rho_{A|\beta,\mathbf b}
&=\operatorname{tr}_B[
(1_2\otimes P_{\beta\mathbf b})\rho_{AB}
(1_2\otimes P_{\beta\mathbf b})]\\
&=\frac14\left[
(1+\beta\mathbf s\cdot\mathbf b)1_2
+(\mathbf r+\beta T\mathbf b)\cdot\boldsymbol\sigma
\right].
\end{aligned}
$$

Its trace is the outcome probability,

$$
p_\beta=\frac12(1+\beta\mathbf s\cdot\mathbf b).
$$

If $p_\beta>0$, divide by it:

$$
\boxed{
\mathbf r_{A|\beta,\mathbf b}
=\frac{\mathbf r+\beta T\mathbf b}
{1+\beta\mathbf s\cdot\mathbf b}.
}
$$

The conditional Bloch vector directly samples the joint correlation tensor. A zero-probability outcome has no normalized conditional state.

For $|\Phi^+\rangle$, $\mathbf r=\mathbf s=0$, $T=D$, and each outcome has probability $1/2$. Bob's $Z$ measurement produces Alice's conditional states $+z,-z$; his $X$ measurement produces $+x,-x$. A $Y$ measurement gives the opposite signs because $D e_y=-e_y$. Equivalently, conditioning on a general Bob ket prepares its complex conjugate on Alice, in the chosen basis.

In every case, Alice's state averaged over the unavailable label remains

$$
\sum_\beta p_\beta\rho_{A|\beta,\mathbf b}=\frac12\,1_2.
$$

Alice can sort her data into the corresponding ensembles after receiving Bob's outcome record. Bob cannot control which individual outcome occurs, and Alice cannot infer his axis choice from her unconditioned local statistics [3, sections 2.5.2–2.5.3].

The invariance is more general than projective measurements. Model a local, nonselective operation on Bob by operators $M_k$ satisfying
$\sum_kM_k^\dagger M_k=1_2$, with all outcomes retained:

$$
\rho'_{AB}=\sum_k(1_2\otimes M_k)\rho_{AB}
(1_2\otimes M_k^\dagger).
$$

For any Alice observable $A$, cyclicity of the full trace gives

$$
\begin{aligned}
\operatorname{tr}[\rho'_{AB}(A\otimes1_2)]
&=\sum_k\operatorname{tr}[
\rho_{AB}(A\otimes M_k^\dagger M_k)]\\
&=\operatorname{tr}[\rho_{AB}(A\otimes1_2)].
\end{aligned}
$$

Thus $\rho'_A=\rho_A$. Trace preservation and the inclusion of all outcomes are the assumptions doing the work [4]. Postselection can change a conditional state, but using it requires knowing which outcome was retained.

Bob's operation may still change the joint state: an unrecorded $Z$ measurement sends $\rho_{\mathrm{Bell}}$ to $\rho_{\mathrm{cl}}$, removing its $XX$ and $YY$ correlations. That is a physical change in the pair. Simply taking a partial trace is a description of restricted access; it is not that physical measurement.

## 6.8 Which part of the geometry will matter next? {#ch6-68-which-part-of-the-geometry-will-matter-next}

The local rotor still answers questions about rotations of one spin. To answer joint questions, we needed two commuting observable algebras, a common complex structure, and additional correlation coefficients. Reduction discards access to those coefficients; interaction can make the local dynamics depend on them.

[Chapter 2](#ch2) compared phases along paths of quantum states. The final chapter will instead allow a phase convention to vary over physical space and time, and ask which connection makes derivatives compatible with that freedom. That will return to electromagnetism through the operator framework of [chapter 3](#ch3), with the two uses of curvature kept distinct.

## Six exercises {#ch6-six-exercises}

1. **Prediction — follow the anchor.** Starting with $K=X_AY_B$, derive $U(t)$ and $|\psi_\theta\rangle$, including the sign of the second amplitude. Compute $\rho_A,\rho_B,T,\Gamma$, both local purities, the joint purity, and $\mathcal C$. Explain the states at $\theta=0,\pi/2,\pi$, and verify the quadratic purity accounting.

2. **Derivation — separate the algebra sectors.** Verify the commuting local copies and their common pseudoscalar. In the unrestricted real tensor product, prove the three displayed identities for $E$. Starting from trace orthogonality, derive the joint measurement probabilities, reduced states, and joint purity formula. Show that $\Gamma=0$ exactly characterizes product states and derive the transformation of $T$ under two local rotations.

3. **Translation and assumption check — read entanglement from a pure state.** For arbitrary normalized complex $a,b,c,d$, derive $\rho_A=WW^\dagger$, $\rho_B=W^TW^*$, the Schmidt form, and $\mathcal C^2=1-|\mathbf r|^2=1-|\mathbf s|^2$. Show that local unitaries preserve $\mathcal C$. Combine this with chapter 4's uncertainty gap, and state exactly when the gap diagnoses entanglement.

4. **Transfer — identify the radial motion.** Derive the general equation for $\dot{\mathbf r}$ and the connected-correlation expression for $\dot{\mathcal P}_A$. Apply them to the anchor and obtain its initial quadratic purity loss. Then consider the explicitly separable initial state
   $\rho_*=(|00\rangle\langle00|+|++\rangle\langle++|)/2$, where $|+\rangle=|+x\rangle$, under $H_*=\hbar\kappa Y_AX_B/2$. Find $\dot{\mathbf r}$ and $\dot{\mathcal P}_A$ at that instant. What inference does this counterexample exclude?

5. **Counterexample — test joint information.** Calculate the local states, $T$, and joint purity of $\rho_{\mathrm{Bell}},\rho_{\mathrm{cl}},\rho_{\mathrm{ind}}$. Derive the Bell projector and the separable overlap bound. Evaluate the witness for the anchor and for $|\Phi^-\rangle$, and explain both what the witness certifies and what it can miss.

6. **Conditional measurements — retain or discard the record.** Derive the general unnormalized conditional state, its probability, and its Bloch vector when that probability is positive. Work out Bob's $Z,X,Y$ measurements on $|\Phi^+\rangle$, including Alice's signs and the averaged state. Prove the general nonselective invariance of $\rho_A$, and explain why Bob's unrecorded $Z$ measurement changes the Bell joint state although taking a partial trace is not a measurement.

Complete derivations are in the [six worked solutions](#solutions6).

## Sources and scope {#ch6-sources-and-scope}

The composite GA construction, Schmidt decomposition, pure-state concurrence, reductions, and local-operation invariance are established theory. The organization around local versus joint algebra sectors, and the use of the purity-rate equation to connect earlier chapters, are expository choices. No new physical law or research priority is claimed.

1. T. F. Havel and C. Doran, [*Geometric Algebra in Quantum Information Processing*](https://arxiv.org/abs/quant-ph/0004031), arXiv:quant-ph/0004031, revised 2001. Equation (3.19) identifies the common imaginary structure; equations (3.28)–(3.29) give the singular-value/Schmidt bridge.
2. W. K. Wootters, [*Entanglement of Formation of an Arbitrary State of Two Qubits*](https://doi.org/10.1103/PhysRevLett.80.2245), *Physical Review Letters* **80**, 2245–2248 (1998); [author preprint](https://arxiv.org/abs/quant-ph/9709029). Equations (6)–(8) discuss pure-state concurrence; the article separately treats mixed states.
3. J. Preskill, [*Quantum Information, Chapter 2: Foundations I*](https://www.preskill.caltech.edu/ph219/chap2_15.pdf), updated 2015. Sections 2.3–2.5 cover reductions, Schmidt decomposition, ensemble preparation, and local statistics.
4. J. Preskill, [*Quantum Information, Chapter 3: Foundations II*](https://www.preskill.caltech.edu/ph219/chap3_15.pdf), updated 2015. Generalized measurements and quantum channels supply the operator-sum description used in section 6.7.

The exact checks in [check_q7.py](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/check_q7.py) verify the finite-dimensional identities and examples. They do not derive the quantum composition or measurement postulates, establish a complete mixed-state entanglement test, specify an experimental interaction, or measure teaching effectiveness.


# 7. Local phase, electromagnetic curvature, and global consistency {#ch7}

**Guiding question.** If a phase convention can change from one place to another, how can a derivative compare neighboring wavefunctions? What remains observable when the connection is removed locally?

We return to the moving two-component wavefunction of [chapter 3](#ch3), with a separate spatial amplitude and spin degree of freedom. The charge $q\ne0$ is signed, $m>0$, and units are SI. Local operator identities use smooth real potentials and smooth test wavefunctions; the worked ring has an explicitly stated self-adjoint domain. The state, Born, and dynamical rules remain physical assumptions.

Three operations organize the chapter: make a derivative transform consistently, commute two such derivatives, and compare transport around a closed loop. The worked example is a charged particle on a ring surrounding excluded magnetic flux. The final comparison returns to chapter 2 and shows how its phase connection and quantum metric enter a spatial kinetic-energy calculation.

## 7.1 What fails when the phase convention changes with position? {#ch7-71-what-fails-when-the-phase-convention-changes-with-position}

A constant phase change $\psi'=e^{i\lambda}\psi$ commutes with differentiation. A space- and time-dependent one does not:

$$
\partial_\mu(e^{i\lambda}\psi)
=e^{i\lambda}\left(\partial_\mu\psi
+i\,\partial_\mu\lambda\,\psi\right).
$$

The extra term measures the change of convention itself. To compare physical changes between neighboring points, introduce real connection coefficients $a_\mu$ and define

$$
\mathscr D_\mu=\partial_\mu-i a_\mu.
$$

Requiring $\mathscr D'_\mu\psi'=e^{i\lambda}\mathscr D_\mu\psi$ fixes their transformation:

$$
\boxed{
\psi'=e^{i\lambda}\psi,\qquad
a'_\mu=a_\mu+\partial_\mu\lambda.
}
$$

A connection specifies how phase conventions at nearby points are compared. Its transformation compensates the product-rule term.

For electromagnetic coupling, identify

$$
a_i=\frac q\hbar A_i,\qquad
a_t=-\frac q\hbar\Phi,\qquad
\lambda=\frac q\hbar\chi.
$$

The resulting transformations are

$$
\mathbf A'=\mathbf A+\nabla\chi,\qquad
\Phi'=\Phi-\partial_t\chi.
$$

The kinetic momentum and energy-valued temporal operator are

$$
\boxed{
\pi_i=-i\hbar\mathscr D_i=-i\hbar\partial_i-qA_i,\qquad
D_t=i\hbar\mathscr D_t=i\hbar\partial_t-q\Phi.
}
$$

Thus $\mathscr D_t$ has inverse-time units; $D_t$ is exactly chapter 3's energy-valued operator. The distinction avoids silently changing notation between chapters.

This argument explains why a derivative compatible with a local phase convention contains a connection. Identifying that connection with electromagnetic potentials, calibrating $q$, choosing the kinetic Hamiltonian, and specifying field dynamics are additional physical inputs. Gauge covariance permits, for example, the different magnetic-moment coefficients discussed in chapter 3.

## 7.2 How does the connection act on the real GA spinor? {#ch7-72-how-does-the-connection-act-on-the-real-ga-spinor}

Chapter 1 represented a Pauli ket by an even multivector $\Psi$. Where its density is nonzero, it can be written as a positive amplitude times a unit rotor. With

$$
B_0=I e_3,\qquad B_0^2=-1,
$$

the column-spinor phase change has the equivalent right action

$$
\Psi'=\Psi e^{B_0\lambda}.
$$

The compatible derivative is therefore

$$
\boxed{
\mathscr D_\mu\Psi
=\partial_\mu\Psi-a_\mu\Psi B_0.
}
$$

Differentiate $\Psi e^{B_0\lambda}$. Its extra term is
$\Psi e^{B_0\lambda}B_0\,\partial_\mu\lambda$, which is canceled by the transformed connection:

$$
\mathscr D'_\mu\Psi'
=(\mathscr D_\mu\Psi)e^{B_0\lambda}.
$$

The phase generator is a fixed reference bivector acting on the right. It does not rotate the physical spin direction by itself. This is the same even-spinor convention used earlier, now applied point by point. At a wavefunction node the normalized local rotor is undefined; the unnormalized spinor field and its derivative still make sense.

For the remaining differential calculations we use the equivalent column-spinor representation, as in chapter 3. Its imaginary scalar can be represented by the central $I$. The right $B_0$ action on even spinors and the central-$I$ operator notation are two explicitly related representations, not interchangeable multiplication instructions [1, equations (2.11)–(2.13)].

## 7.3 What does changing the order of two derivatives measure? {#ch7-73-what-does-changing-the-order-of-two-derivatives-measure}

Act on an arbitrary smooth spinor and retain every product-rule term:

$$
\boxed{
[\mathscr D_\mu,\mathscr D_\nu]\psi
=-i f_{\mu\nu}\psi,\qquad
f_{\mu\nu}=\partial_\mu a_\nu-\partial_\nu a_\mu.
}
$$

Terms differentiating the spinor cancel. The remainder measures a property of the connection. It is unchanged by $a_\mu\mapsto a_\mu+\partial_\mu\lambda$, because smooth mixed derivatives of $\lambda$ commute.

The electromagnetic components are

$$
\begin{aligned}
[\mathscr D_i,\mathscr D_j]
&=-\frac{iq}{\hbar}\epsilon_{ijk}B_k,\\
[\mathscr D_t,\mathscr D_i]
&=+\frac{iq}{\hbar}E_i,
\end{aligned}
$$

where $\mathbf B=\nabla\times\mathbf A$ and
$\mathbf E=-\nabla\Phi-\partial_t\mathbf A$. Restoring the momentum and energy factors recovers

$$
[\pi_i,\pi_j]=iq\hbar\epsilon_{ijk}B_k,\qquad
[D_t,\pi_i]=iq\hbar E_i.
$$

Both fields are therefore accessible through the failure of covariant differentiations to commute.

The spatial GA product makes the magnetic part especially transparent. Define
$\boldsymbol{\mathscr D}=\sum_i e_i\mathscr D_i$. Pairing its cross terms,

$$
\begin{aligned}
\boldsymbol{\mathscr D}^{\,2}
&=\sum_i\mathscr D_i^2
+\sum_{i<j}e_i e_j[\mathscr D_i,\mathscr D_j]\\
&=\sum_i\mathscr D_i^2+\frac q\hbar\mathbf B.
\end{aligned}
$$

Here $i$ is represented by $I$, and the last field vector is the Pauli/GA operator acting on spin. With $K=-I\hbar\boldsymbol{\mathscr D}$, this is
$K^2=\pi^2-q\hbar\mathbf B$. The connection curvature and the magnetic term in chapter 3's operator square are the same noncommutativity viewed in two calculations.

There is also an integrability constraint. Package the coefficients into the dimensionless one-form

$$
a=\frac q\hbar(\mathbf A\cdot d\mathbf x-\Phi\,dt),
\qquad f=da.
$$

A one-form assigns a phase increment to a displacement. The exterior derivative collects its antisymmetric coordinate derivatives; its wedges here act on coordinate differentials, rather than on chapter 1's spatial Clifford basis. Explicitly,

$$
f=\frac q\hbar\left[
B_x\,dy\wedge dz+B_y\,dz\wedge dx+B_z\,dx\wedge dy
-\sum_i E_i\,dt\wedge dx_i
\right].
$$

Commuting smooth derivatives gives $df=d^2a=0$. Its components are

$$
\boxed{
\nabla\cdot\mathbf B=0,\qquad
\partial_t\mathbf B+\nabla\times\mathbf E=0.
}
$$

Equivalently, these follow from the Jacobi identity for the momentum and energy operators; exercise 2 checks both signs. They are the homogeneous Maxwell identities in the smooth potential region. The equations relating fields to charge and current require field dynamics. Singularities, excluded regions, and patch transitions also require global treatment rather than extending a local calculation through them.

## 7.4 Can a flat connection still leave a phase around a loop? {#ch7-74-can-a-flat-connection-still-leave-a-phase-around-a-loop}

Along a specified path $C:s\mapsto x^\mu(s)$, connection-parallel transport means

$$
\left(\frac d{ds}-i a_\mu\frac{dx^\mu}{ds}\right)\psi=0.
$$

Its solution is

$$
\boxed{
\psi_{\mathrm{end}}=U(C)\psi_{\mathrm{start}},
\qquad
U(C)=\exp\left(i\int_C a\right).
}
$$

This equation defines comparison by the connection; it is not the full Schrödinger equation. Actual evolution can include kinetic, internal, and other dynamical contributions.

Under a gauge change, an open-path factor gains endpoint phases:

$$
U'(C)=e^{i\lambda_{\mathrm{end}}}U(C)e^{-i\lambda_{\mathrm{start}}}.
$$

For a closed loop and a single-valued gauge factor $e^{i\lambda}$, these cancel. The gauge-invariant loop factor is called the holonomy. For a static magnetic configuration,

$$
U(C)=\exp\left(\frac{iq}{\hbar}
\oint_C\mathbf A\cdot d\mathbf x\right).
$$

Two coherent paths with common endpoints can compare this relative connection phase, after accounting for their other phase contributions. This is the structure behind the magnetic Aharonov–Bohm effect [2].

If $C$ bounds a surface wholly within a smooth gauge patch, Stokes' theorem gives
$\oint_C a=\int_S f$. A flat connection has trivial transport around sufficiently small contractible loops. On a contractible patch it can be removed throughout the patch.

A loop surrounding an excluded region need not bound any surface in the accessible domain. There, $f=0$ locally can coexist with nontrivial $U(C)$. Applying Stokes to a disk that crosses the excluded flux does not imply zero circulation: that disk includes the field or leaves the domain where flatness was assumed.

## 7.5 Worked anchor: where does the flux go when we remove the potential? {#ch7-75-worked-anchor-where-does-the-flux-go-when-we-remove-the-potential}

Take an ideal one-dimensional ring of circumference $L$, with arc coordinate $0\le x<L$. A static magnetic flux $\Phi_B$ threads its inaccessible interior. The magnetic field vanishes in a neighborhood of the accessible ring. Choose a tangential potential and zero scalar potential:

$$
A_\parallel=\frac{\Phi_B}{L},\qquad \Phi=0.
$$

We assume the effective one-dimensional Hamiltonian

$$
H=\frac1{2m}\left(-i\hbar\partial_x-\frac{q\Phi_B}{L}\right)^2.
$$

Flux-independent confinement energies are omitted. The spin is a fixed normalized laboratory spinor multiplying the spatial amplitude. No rotating spin frame, spin-orbit coupling, or spin-following dynamics is introduced. Merely going around the spatial coordinate does not impose a spinor minus sign.

The Hilbert-space norm is $\int_0^L|f(x)|^2dx$. The Hamiltonian domain consists of functions with square-integrable weak derivatives through second order and

$$
f(L)=f(0),\qquad
(\partial_x f)(L)=(\partial_x f)(0).
$$

The periodic Fourier modes form an orthonormal basis:

$$
f_n(x)=\frac1{\sqrt L}e^{i2\pi n x/L},\qquad n\in\mathbb Z.
$$

Define

$$
h=2\pi\hbar,\qquad
\alpha=\frac{q\Phi_B}{h},\qquad
E_*=\frac{h^2}{2mL^2}.
$$

Acting with the kinetic momentum gives
$\pi f_n=[h(n-\alpha)/L]f_n$, hence

$$
\boxed{
E_n(\Phi_B)=E_*(n-\alpha)^2.
}
$$

The differential expression contains no local magnetic force term, but its energies depend on the enclosed flux. The ring holonomy is

$$
U_{\mathrm{ring}}=e^{iq\Phi_B/\hbar}=e^{i2\pi\alpha}.
$$

Now try to remove the potential. On the cut interval, choose

$$
\chi(x)=-\frac{\Phi_B x}{L},\qquad
f'(x)=e^{-i2\pi\alpha x/L}f(x).
$$

Then $A'_\parallel=0$, and the Hamiltonian's differential expression becomes
$-\hbar^2\partial_x^2/(2m)$. But the transformed functions obey

$$
\boxed{
\begin{aligned}
f'(L)&=e^{-i2\pi\alpha}f'(0),\\
(\partial_x f')(L)&=e^{-i2\pi\alpha}(\partial_x f')(0).
\end{aligned}
}
$$

The flux is now in the domain. The allowed free-operator modes are
$L^{-1/2}e^{i2\pi(n-\alpha)x/L}$, giving exactly the same energies.
Transforming only the differential expression and then imposing ordinary periodicity would solve a different physical problem.

For noninteger $\alpha$, this is a unitary change from the periodic-domain description to a twisted-domain description on a cut. It is not a globally single-valued gauge transformation within the original periodic scalar-wavefunction domain. The removal factor is single-valued on the circle exactly when

$$
\alpha\in\mathbb Z.
$$

What must be single-valued is the $U(1)$ factor $e^{iq\chi/\hbar}$; a real representative $\chi$ may change by an amount corresponding to an integer $2\pi$ phase. This boundary-condition formulation is standard [3].

The spectrum as a set repeats because

$$
E_{n+1}(\alpha+1)=E_n(\alpha).
$$

The positive flux period is

$$
\boxed{\Phi_0=\frac h{|q|}.}
$$

The levels are relabeled under a period shift. The applied flux itself can vary continuously; no quantization of that external flux has been deduced. Equal exterior spectra also do not make two different magnetic fields inside the solenoid gauge-equivalent over all of space.

There is a second measurable consequence in this ideal model. In mode $n$, the velocity is $v_n=h(n-\alpha)/(mL)$, and one particle's charge current through a cut of the ring is $qv_n/L$:

$$
\boxed{
I_n=\frac{qh}{mL^2}(n-\alpha)
=-\frac{\partial E_n}{\partial\Phi_B}.
}
$$

The derivative is taken on a fixed eigenstate branch. The ground energy is

$$
E_{\mathrm{gs}}=E_*\operatorname{dist}(\alpha,\mathbb Z)^2.
$$

Away from half-integers, its minimizing integer is the nearest one. Let
$I_*=qh/(mL^2)$, which retains the sign of the charge:

| $\alpha$ | Ground-state label(s) | $E_{\mathrm{gs}}/E_*$ | Branch current(s) |
|---|---|---|---|
| $0$ | $n=0$ | $0$ | $0$ |
| $1/4$ | $n=0$ | $1/16$ | $-I_*/4$ |
| $1/2$ | $n=0,1$ | $1/4$ | $-I_*/2,+I_*/2$ |
| $1$ | $n=1$ | $0$ | $0$ |

At a half-integer, the two ground branches are degenerate and the minimized energy has a cusp. Its derivative does not define a unique current there. The state or mixture within the degenerate subspace must be specified. The current formula describes the stipulated ideal stationary state, without a claim about thermal occupation, disorder, or a particular laboratory ring.

## 7.6 First contrast: is changing the wavefunction's phase always a gauge change? {#ch7-76-first-contrast-is-changing-the-wavefunctions-phase-always-a-gauge-change}

For the spin-independent Schrödinger kinetic Hamiltonian
$H=\pi^2/(2m)+q\Phi$, let
$\rho=\psi^\dagger\psi$. Its continuity equation can be written
$\partial_t\rho+\nabla\cdot\mathbf j=0$, with probability current

$$
\mathbf j
=\frac{\hbar}{m}\operatorname{Im}(\psi^\dagger\nabla\psi)
-\frac q m\mathbf A\,\rho.
$$

Under the simultaneous transformation of $\psi,\mathbf A,\Phi$, the first term gains
$(\hbar/m)\rho\nabla\lambda$, while the change in $\mathbf A$ cancels it. Thus $\rho$ and $\mathbf j$ are invariant. This calculation uses the stated kinetic model and its current; no additional spin-magnetization current is being inferred.

If we instead change only the state, holding the potentials fixed, then

$$
\boxed{
\mathbf j_{\mathrm{new}}-\mathbf j
=\frac{\hbar}{m}\rho\,\nabla\lambda.
}
$$

That operation can change physical motion. For an explicit normalizable one-dimensional example, take $\mathbf A=0$, $\Phi=0$, and

$$
f_0(x)=\frac1{(\pi w^2)^{1/4}}e^{-x^2/(2w^2)},
\qquad
f_k(x)=e^{ikx}f_0(x),
\qquad w>0.
$$

The density stays the same, but

$$
\langle p\rangle_k=\hbar k,\qquad
\langle H\rangle_k-\langle H\rangle_0
=\frac{\hbar^2k^2}{2m}.
$$

The initial real Gaussian has zero mean momentum, so there is no energy cross term. Producing this phase imprint physically requires a state-changing interaction. It is different from changing the joint state-and-potential description by a gauge convention.

For a time-dependent gauge, the Hamiltonian also transforms:

$$
H'=UHU^\dagger+i\hbar(\partial_tU)U^\dagger
=UHU^\dagger-\hbar\,\partial_t\lambda,
\qquad U=e^{i\lambda}.
$$

Thus covariance of the dynamics does not assert invariance of every instantaneous Hamiltonian eigenvalue under an arbitrary time-dependent change of description. The ring comparison used a static gauge, where the operator and transformed domain are unitarily equivalent without that extra temporal term.

## 7.7 Second contrast: are the electromagnetic and Berry connections the same field? {#ch7-77-second-contrast-are-the-electromagnetic-and-berry-connections-the-same-field}

Both connections compare phases, but their input data differ. Chapter 2 defined
$\mathcal A_{\mathrm B}=-i\langle u|du\rangle$ from a family of normalized internal kets. The electromagnetic connection $a$ was supplied through the physical potentials and charge.

| Question | Electromagnetic connection | Berry connection in this volume |
|---|---|---|
| What supplies it? | Potentials and the particle's charge | A chosen family of internal rays |
| Where is it defined? | Physical spacetime | The ray family's parameter space |
| What is its curvature? | $da$ | $d\mathcal A_{\mathrm B}$ |
| What is the displayed transport phase? | $+\oint a$ | $-\oint\mathcal A_{\mathrm B}$ |

An internal ray can depend on physical position and time, so its Berry connection can be pulled back to spacetime. The distinction is its origin and role, not a prohibition on using spatial parameters. The signs in the final row follow from the transport conventions already established [4].

To see how the connections combine, choose a specified smooth normalized spinor $u(\mathbf x,t)$ and consider wavefunctions of the form

$$
\psi(\mathbf x,t)=\varphi(\mathbf x,t)u(\mathbf x,t),
\qquad u^\dagger u=1.
$$

Project the electromagnetic derivative onto this internal state:

$$
\begin{aligned}
u^\dagger\mathscr D_\mu(\varphi u)
&=\partial_\mu\varphi
+\varphi\,u^\dagger\partial_\mu u-i a_\mu\varphi\\
&=\left[\partial_\mu-i
(a_\mu-\mathcal A_{\mathrm B,\mu})\right]\varphi.
\end{aligned}
$$

Thus the coefficient sees the effective connection

$$
\boxed{a_{\mathrm{eff}}=a-\mathcal A_{\mathrm B}.}
$$

The minus sign has an immediate consistency check. If we rephase the internal basis $u'=e^{i\beta}u$, the same total wavefunction requires
$\varphi'=e^{-i\beta}\varphi$. Then
$\mathcal A'_{\mathrm B}=\mathcal A_{\mathrm B}+d\beta$ and
$a'_{\mathrm{eff}}=a_{\mathrm{eff}}-d\beta$, exactly the connection law for a coefficient with phase change $-\beta$.

Its curvature is $da_{\mathrm{eff}}=da-d\mathcal A_{\mathrm B}$. This affects the projected coefficient description. It does not replace the physical electromagnetic field by a different one.

What did the projection discard? Let $Q=1-uu^\dagger$, and restrict the next calculation to spatial derivatives. The full derivative decomposes exactly as

$$
\boxed{
\mathscr D_i(\varphi u)
=u\,\mathscr D_{\mathrm{eff},i}\varphi
+\varphi\,Q\partial_i u.
}
$$

The two terms are orthogonal in the internal Hilbert space. Squaring their norms therefore gives

$$
\sum_i\|\mathscr D_i(\varphi u)\|^2
=\sum_i|\mathscr D_{\mathrm{eff},i}\varphi|^2
+|\varphi|^2\sum_i g_{ii},
$$

where
$g_{ij}=\operatorname{Re}\langle\partial_i u|Q|\partial_j u\rangle$
is chapter 2's quantum metric pulled back to physical space.

The kinetic quadratic form consequently contains the positive scalar term

$$
\boxed{
W_{\mathrm{geom}}
=\frac{\hbar^2}{2m}\sum_i g_{ii}
=\frac{\hbar^2}{8m}\sum_i|\partial_i\mathbf n|^2
}
$$

for a pure qubit ray with Bloch direction $\mathbf n$.
The first term in the norm identity tracks the coefficient's phase-compatible motion. The second measures the cost of changing the internal direction perpendicular to the ray. Removing a parallel phase contribution cannot remove that perpendicular change.

For example, take a spin direction with fixed polar angle $\vartheta$ and spatially rotating azimuth:

$$
u(x)=
\begin{pmatrix}
\cos(\vartheta/2)\\
e^{ikx}\sin(\vartheta/2)
\end{pmatrix}.
$$

Then

$$
\mathcal A_{\mathrm B,x}=k\sin^2(\vartheta/2),
\qquad
g_{xx}=\frac{k^2}{4}\sin^2\vartheta,
\qquad
W_{\mathrm{geom}}=\frac{\hbar^2k^2}{8m}\sin^2\vartheta.
$$

The connection is constant and its curvature vanishes in this one-dimensional static example, yet the metric cost is positive when the spin direction actually varies. At $\vartheta=0$ or $\pi$, the ray is constant and the metric cost vanishes, including when the chosen ket still has a position-dependent phase.

These are exact identities for the specified family of wavefunctions and its kinetic quadratic form, with suitable support or compatible boundary conditions. Treating the projected coefficient as an autonomous dynamical degree of freedom additionally requires an invariant subspace or a controlled adiabatic approximation. The discarded internal direction can otherwise be populated. The geometric vector and scalar potentials, including this positive metric term, have direct established precedent [5, equations (6)–(9)].

## 7.8 What has the sequence of operations taught us? {#ch7-78-what-has-the-sequence-of-operations-taught-us}

The product rule required a comparison rule for local phases. A commutator exposed its curvature; the geometric square turned spatial curvature into a spin operator; a closed loop exposed global information that the local curvature could miss. On the ring, the same flux appeared in either the operator or its boundary domain. Projecting onto a varying internal ray produced both a phase connection and the metric cost of the discarded derivative.

These connections join the earlier chapters without identifying their different mathematical spaces or adding a new dynamical postulate by notation. The [closing capstone](#capstone) combines them in one charged spinor on a flux-threaded ring, connecting local spin geometry, reduced-state uncertainty, current, kinetic energy and exact evolution.

## Six exercises {#ch7-six-exercises}

1. **Derivation — repair the product rule.** Starting from a local phase change, derive the connection transformation, both electromagnetic potential transformations, and covariance of $\pi_i,D_t$. Give the even-GA right-action version with $B_0=Ie_3$, including its curvature action. Derive the time-dependent transformation of the Hamiltonian and explain which physical inputs the covariance argument leaves unspecified.

2. **Transfer — recover fields from operator order.** Derive the two covariant-derivative commutators and the spatial Clifford square. Use the spatial and mixed Jacobi identities to obtain $\nabla\cdot\mathbf B=0$ and $\partial_t\mathbf B+\nabla\times\mathbf E=0$, with all factors and signs. Explain why the source equations and a magnetic-moment coefficient do not follow from these identities alone.

3. **Prediction — solve the flux-threaded ring.** With the stated periodic domain, derive its normalized eigenfunctions, energies, holonomy, and one-particle charge current. Find the ground labels, energies, and branch currents at $\alpha=0,1/4,1/2,1$. Explain the ambiguity at a half-integer crossing and the spectral period for either sign of $q$.

4. **Assumption check — remove the potential without losing the physics.** Gauge away the ring potential on a cut and derive both transformed boundary conditions. Recover the energy spectrum with the resulting free differential expression. State when the removal factor is globally single-valued, distinguish that condition from single-valuedness of a real $\chi$, and explain why Stokes' theorem does not erase the holonomy of a loop around excluded flux.

5. **Counterexample — change phase at fixed potentials.** Derive the stated current and its transformation under a simultaneous gauge change. Then change only the wavefunction and compute the current shift. For the normalized Gaussian $f_0$ and its imprinted version $f_k$, calculate $\langle p\rangle,\langle p^2\rangle,\langle H\rangle$, and the current. Explain why equal densities do not imply that the operation was only a change of convention.

6. **Translation and projection — retain both parts of the derivative.** For a specified smooth normalized $u(\mathbf x,t)$, derive $a_{\mathrm{eff}}=a-\mathcal A_{\mathrm B}$ and its transformation under internal basis rephasing. Prove the spatial norm decomposition and metric energy term. Evaluate $\mathcal A_{\mathrm B,x},g_{xx},W_{\mathrm{geom}}$ for the rotating-azimuth spinor in section 7.7, including its constant-ray limits. Explain the origin of the two loop-phase signs and the additional assumptions required for closed projected dynamics.

See the [six worked solutions](#solutions7) for all derivations.

## Sources and scope {#ch7-sources-and-scope}

1. R. Gurtler and D. Hestenes, [*Consistency in the formulation of the Dirac, Pauli, and Schrödinger theories*](https://doi.org/10.1063/1.522555), *Journal of Mathematical Physics* **16**, 573–584 (1975); [author-hosted text](https://davidhestenes.net/geocalc/pdf/Consistency.pdf), equations (2.11)–(2.13). This supplies direct precedent for the GA right-acting phase generator and covariant kinetic operators. The chapter retains its own SI and signed-charge conventions.
2. Y. Aharonov and D. Bohm, [*Significance of Electromagnetic Potentials in the Quantum Theory*](https://doi.org/10.1103/PhysRev.115.485), *Physical Review* **115**, 485–491 (1959). The original field-excluded interference argument and multiply connected gauge obstruction are in section 2.
3. P. A. Lee, [*Theory of Solids I, Lecture 14*](https://ocw.mit.edu/courses/8-511-theory-of-solids-i-fall-2004/resources/lec14/), MIT OpenCourseWare (2004), for removing a ring flux from the operator at the price of a twisted boundary condition. R. L. Jaffe's [original quantum-theory notes](https://ocw.mit.edu/courses/8-06-quantum-physics-iii-spring-2016/3e3e804176b9c697b16abd811b5dfa89_MIT8_06S16_Supplementry.pdf), section 4, provide an additional Aharonov–Bohm discussion.
4. M. V. Berry, [*Quantal phase factors accompanying adiabatic changes*](https://doi.org/10.1098/rspa.1984.0023), *Proceedings of the Royal Society A* **392**, 45–57 (1984). Chapter 2's convention $\mathcal A_{\mathrm B}=-i\langle u|du\rangle$ makes the horizontal phase $-\oint\mathcal A_{\mathrm B}$.
5. J. Dalibard, F. Gerbier, G. Juzeliūnas, and P. Öhberg, [*Colloquium: Artificial gauge potentials for neutral atoms*](https://doi.org/10.1103/RevModPhys.83.1523), *Reviews of Modern Physics* **83**, 1523–1543 (2011); [author preprint](https://arxiv.org/abs/1008.5378), equations (6)–(9). Their momentum-valued geometric vector potential is $-\hbar\mathcal A_{\mathrm B}$ in this volume's convention. Their dynamical application states the adiabatic assumptions separately.

The gauge, curvature, Aharonov–Bohm, and projected geometric-potential mechanisms are established theory. Their assembly into the course's sequence is an expository choice. Neither new physical law nor research priority is claimed. The [exact checks](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/check_q8.py) verify local identities and the worked examples; they do not replace domain arguments, physical dynamical assumptions, an adiabatic error bound, or evidence of teaching effectiveness.


# Closing capstone: one spinor, one ring, seven viewpoints {#capstone}

**Guiding question.** Can the same state have a pure local spin direction, a mixed spin state when position is ignored, zero electric current, and positive kinetic energy? Which of those statements determines whether the state is stationary?

This closing problem combines the seven chapters in one exactly solvable model. Every operation answers a different physical question: a rotor extracts the local spin direction, a partial trace restricts the accessible measurements, an uncertainty product probes the reduced state, a covariant derivative compares neighboring phases, and a Hamiltonian determines motion. Keeping those questions separate lets us connect their answers without identifying different physical quantities.

## C.1 What is the physical system and what state is prepared? {#capstone-c1-what-is-the-physical-system-and-what-state-is-prepared}

Take the ideal ring of chapter 7, with circumference $L>0$, mass $m>0$, signed charge $q\ne0$, and static excluded flux $\Phi_B$. The accessible ring has zero magnetic field. In a fixed laboratory spin basis,

$$
\mathcal H=L^2([0,L])\otimes\mathbb C^2,\qquad
H=\frac{\pi^2}{2m}\otimes1_{\rm spin},\qquad
\pi=-i\hbar\partial_x-\frac{q\Phi_B}{L}.
$$

Both spin components have periodic value and first derivative on the second-derivative domain. The scalar potential vanishes. We stipulate this one-dimensional effective Hamiltonian and omit a flux-independent confinement energy. There is no spin-orbit term, local Zeeman field, or rotating spin frame in the model.

Use

$$
h=2\pi\hbar,\qquad
\alpha=\frac{q\Phi_B}{h},\qquad
E_*=\frac{h^2}{2mL^2},\qquad
f_j(x)=L^{-1/2}e^{i2\pi jx/L}.
$$

The orbital modes are orthonormal for integer labels and satisfy

$$
H(f_j|\sigma\rangle)=E_jf_j|\sigma\rangle,
\qquad E_j=E_*(j-\alpha)^2.
$$

Choose integers $n,w$ with $w\ne0$, and $0\le\theta\le\pi$. Write $c=\cos(\theta/2)$, $s=\sin(\theta/2)$. Here $c$ is a dimensionless amplitude, not the speed of light. Prepare

$$
\boxed{
|\Psi\rangle
=c\,|n\rangle|\uparrow\rangle
+s\,|n+w\rangle|\downarrow\rangle.
}
$$

In position space this becomes

$$
\Psi(x)=f_n(x)u(x),\qquad
u(x)=
\begin{pmatrix}c\\s e^{ikx}\end{pmatrix},
\qquad k=\frac{2\pi w}{L}.
$$

Its normalization follows from $c^2+s^2=1$. The position density is uniform:

$$
p(x)=\Psi^\dagger(x)\Psi(x)=\frac1L.
$$

The two modes define an effective orbital qubit inside the full orbital Hilbert space. The two subsystems here are orbital and spin degrees of freedom of one particle. They are not two spatially separated particles. Chapter 6's tensor-product and partial-trace calculations apply to this declared factorization.

## C.2 What geometry is visible at a specified position? {#capstone-c2-what-geometry-is-visible-at-a-specified-position}

At each $x$, the normalized local spin state is $u(x)$. Its projector is

$$
\rho_{\rm spin}(x)=u(x)u^\dagger(x)
=\frac{1+\mathbf n(x)\cdot\boldsymbol\sigma}{2},
$$

with

$$
\boxed{
\mathbf n(x)=
\sin\theta\cos(kx)e_1+
\sin\theta\sin(kx)e_2+
\cos\theta\,e_3.
}
$$

The vector has unit length everywhere. For $0<\theta<\pi$, it winds $w$ times around a latitude of the Bloch sphere as the physical coordinate goes around the ring. At $\theta=0,\pi$, the direction is constant. Position-resolved spin statistics can reveal this pattern; a finite position bin averages its directions over that bin.

The native GA representative makes the rotations explicit:

$$
R(x)=
e^{-Ie_3kx/2}\,
e^{-Ie_2\theta/2}\,
e^{+Ie_3kx/2},
\qquad
\mathbf n(x)=R(x)e_3\widetilde R(x).
$$

In the Pauli representation,

$$
R(x)=
\begin{pmatrix}
c&-s e^{-ikx}\\
s e^{ikx}&c
\end{pmatrix},
\qquad R(x)|+z\rangle=u(x).
$$

Thus the even-GA wavefunction for the chosen reference ket is

$$
\Psi_{\rm GA}(x)=
\frac1{\sqrt L}R(x)e^{Ie_3\,2\pi nx/L}.
$$

The rightmost factor carries the common orbital phase. The sandwich for $\mathbf n$ removes it, retaining the spin direction. Although the outer two factors of $R$ each acquire $(-1)^w$ after one circuit, their signs cancel: $R$, $u$, and the full state are periodic. Traversing the coordinate ring does not automatically impose an antiperiodic spinor boundary condition.

## C.3 What changes when position is ignored? {#capstone-c3-what-changes-when-position-is-ignored}

For any measurement that acts on spin alone, take the orbital partial trace. Orthogonality of the distinct modes gives

$$
\int_0^L f_n(x)f_{n+w}^*(x)\,dx=0,
$$

and hence

$$
\boxed{
\rho_{\rm spin}
=\begin{pmatrix}c^2&0\\0&s^2\end{pmatrix}
=\frac{1+\cos\theta\,e_3}{2}.
}
$$

Equivalently, average the position-resolved projectors with weight $dx/L$; the transverse directions cancel. The pure directions at specified positions and the shorter vector of the reduced state answer different measurement questions.

The spin purity is

$$
\mathcal P_{\rm spin}
=c^4+s^4
=1-2c^2s^2
=\frac{1+\cos^2\theta}{2}.
$$

The whole state is pure by preparation. Its two Schmidt amplitudes are $c,s$, so on the two-mode orbital support the pure-state concurrence is

$$
\boxed{\mathcal C=2cs=\sin\theta.}
$$

For $0<\theta<\pi$, spin is entangled with the orbital degree of freedom. The spin mixture is obtained by restricting attention to spin observables; no physical dephasing operation has been performed.

Now apply chapter 4 to the dimensionless spin observables $X,Y$. For the reduced state,

$$
V_X=V_Y=1,\qquad
C_{XY}=0,\qquad
M_{XY}=\frac{\langle[X,Y]\rangle}{2i}
=\cos\theta.
$$

Therefore the full preparation-uncertainty gap is

$$
\boxed{
\mathcal U_{XY}
=V_XV_Y-C_{XY}^2-M_{XY}^2
=\sin^2\theta
=\mathcal C^2.
}
$$

At a specified position, the spin state is pure and its full qubit gap is zero. Averaging over the unobserved position makes the gap positive. For physical spin components $S_x=\hbar X/2$ and $S_y=\hbar Y/2$, multiply this gap by $\hbar^4/16$. Its interpretation as entanglement requires the known purity of the whole state.

## C.4 What phase and metric does the spin pattern carry? {#capstone-c4-what-phase-and-metric-does-the-spin-pattern-carry}

Use chapter 2's connection convention

$$
\mathcal A_{\mathrm B,x}=-iu^\dagger\partial_xu.
$$

Differentiation gives

$$
\partial_xu=
\begin{pmatrix}0\\ikse^{ikx}\end{pmatrix},
\qquad
\boxed{\mathcal A_{\mathrm B,x}=ks^2.}
$$

The chosen section $u(x)$ is periodic. Its horizontal geometric phase is

$$
\boxed{
\gamma_{\mathrm B}=-\oint\mathcal A_{\mathrm B}
=-2\pi w s^2\pmod{2\pi}.
}
$$

This equals minus half the oriented solid angle traced by $\mathbf n$, with winding included. It describes phase comparison along the curve of spin rays. It is not automatically the complete dynamical phase of a particle circulating around the ring.

The perpendicular part of the derivative determines the quantum metric. Define

$$
Q(x)=1-u(x)u^\dagger(x),\qquad
v(x)=\begin{pmatrix}-s\\ce^{ikx}\end{pmatrix}.
$$

Then $v^\dagger u=0$, $v^\dagger v=1$, and

$$
Q\partial_xu=ikcs\,v.
$$

Consequently

$$
\boxed{
g_{xx}
=\|Q\partial_xu\|^2
=k^2c^2s^2
=\frac{k^2}{4}\sin^2\theta.
}
$$

The same answer follows from the GA direction:
$|\partial_x\mathbf n|^2=k^2\sin^2\theta$ and $g_{xx}=|\partial_x\mathbf n|^2/4$.

The electromagnetic connection along the ring is $a_x=2\pi\alpha/L$. Chapter 7's coefficient connection is therefore

$$
a_{{\rm eff},x}
=a_x-\mathcal A_{\mathrm B,x}
=\frac{2\pi}{L}(\alpha-ws^2),
$$

with loop comparison factor

$$
\boxed{
U_{\rm eff}
=e^{i2\pi(\alpha-ws^2)}
=e^{i2\pi\alpha}e^{i\gamma_{\mathrm B}}.
}
$$

Both connections are locally flat in this static one-dimensional example. Their loop comparisons can nevertheless be nontrivial. Rephasing $u$ changes its connection and inversely rephases its coefficient; the total state and its predictions stay fixed.

## C.5 How much energy and current does the state carry? {#capstone-c5-how-much-energy-and-current-does-the-state-carry}

First calculate directly from the two orbital components:

$$
\langle H\rangle
=c^2E_n+s^2E_{n+w}
=E_*\left[c^2(n-\alpha)^2+s^2(n+w-\alpha)^2\right].
$$

Complete the square:

$$
\boxed{
\langle H\rangle
=E_*(n+ws^2-\alpha)^2
+E_*w^2c^2s^2.
}
$$

The first term uses the mean mechanical momentum. The second is positive and comes from its spread. Indeed,

$$
\langle\pi\rangle=\frac hL(n+ws^2-\alpha),
\qquad
\operatorname{Var}(\pi)=\frac{h^2w^2}{L^2}c^2s^2,
$$

so

$$
\langle H\rangle
=\frac{\langle\pi\rangle^2}{2m}
+\frac{\operatorname{Var}(\pi)}{2m}.
$$

Now calculate geometrically. For a normalized coefficient $f_n$, chapter 7's exact derivative-norm identity gives the scalar contribution

$$
\boxed{
W_{\rm geom}
=\frac{\hbar^2g_{xx}}{2m}
=E_*w^2c^2s^2
=\frac{\operatorname{Var}(\pi)}{2m}.
}
$$

The effective connection gives the remaining term $E_*(n+ws^2-\alpha)^2$. Direct spectral averaging and geometric decomposition agree.

We have obtained, for this declared pure helical family with $w\ne0$,

$$
\boxed{
\mathcal C^2
=\mathcal U_{XY}
=2(1-\mathcal P_{\rm spin})
=\frac{4W_{\rm geom}}{E_*w^2}.
}
$$

This connects four questions: orbital-spin entanglement, spin preparation uncertainty, reduced-state purity, and the spatial kinetic cost of the spin pattern. It is a family-specific identity, not a universal energy definition of entanglement. Holding $\theta$ fixed and doubling $|w|$ preserves concurrence while quadrupling the metric contribution.

The probability current is uniform:

$$
j=\frac{\hbar}{m}\operatorname{Im}(\Psi^\dagger\partial_x\Psi)
-\frac{qA_\parallel}{m}\Psi^\dagger\Psi
=\frac{h}{mL^2}(n+ws^2-\alpha).
$$

The charge current is

$$
\boxed{
I=qj=\frac{qh}{mL^2}(n+ws^2-\alpha)
=-\frac{\partial\langle H\rangle}{\partial\Phi_B},
}
$$

where the derivative holds the prepared labels $n,w,\theta$ fixed. Thus zero current occurs at $\alpha=n+ws^2$, where the energy in this family is entirely $W_{\rm geom}$. An energy minimum with respect to flux for a fixed prepared family does not by itself make that state a stationary state of $H$.

## C.6 Does the spin pattern actually remain fixed? {#capstone-c6-does-the-spin-pattern-actually-remain-fixed}

The Hamiltonian acts only on the orbital factor, so solve the evolution before projecting:

$$
\Psi(x,t)
=e^{-iE_nt/\hbar}f_n(x)
\begin{pmatrix}
c\\
s e^{ikx-i\Delta E\,t/\hbar}
\end{pmatrix},
$$

where

$$
\boxed{
\Delta E=E_{n+w}-E_n
=E_*w[2(n-\alpha)+w].
}
$$

The position density, spin reduction, concurrence, energy and charge current remain constant. The position-resolved spin azimuth becomes

$$
\phi(x,t)=kx-\frac{\Delta E}{\hbar}t.
$$

A changing conditional spin pattern can therefore coexist with an unchanged spin-only density operator. The orbital unitary changes the correlations with position while preserving entanglement across the orbital-spin partition.

For $0<\theta<\pi$, this particular state is stationary up to its common phase exactly when $\Delta E=0$, or

$$
\alpha=n+\frac w2.
$$

At $\theta=0,\pi$, only one energy eigenstate is occupied and the state is stationary for every flux.

### A direct test of projection error {#capstone-a-direct-test-of-projection-error}

Keep the original prescribed ray $u(x)$ fixed. Its perpendicular projector is $Q(x)$ from C.4. Direct application of the Hamiltonian yields

$$
\boxed{
H\Psi
=\langle H\rangle\Psi
+cs\,\Delta E\,f_n v.
}
$$

The second term is orthogonal to the entire fixed-ray family
$\{\varphi(x)u(x)\}$. Its norm is

$$
\|QH\Psi\|=cs|\Delta E|.
$$

Hence a scalar Hamiltonian obtained by keeping only the projected component reproduces this state's energy expectation, but generally misses a component of its evolution. The exact later departure from that fixed-ray family is

$$
\boxed{
\|Q\Psi(t)\|^2
=\sin^2\theta\,
\sin^2\!\left(\frac{\Delta E\,t}{2\hbar}\right).
}
$$

This is a probability weight outside the selected family, not a loss of total probability. No adiabatic approximation was used. A stationary choice of one Fourier mode does not make the entire fixed-ray family invariant: at the same flux the residual for the next Fourier label is nonzero when $csw\ne0$.

The same calculation gives

$$
(\Delta H)^2=c^2s^2(\Delta E)^2,
\qquad
\frac{ds_{\rm FS}}{dt}
=\frac{\Delta H}{\hbar}
=\frac{cs|\Delta E|}{\hbar}.
$$

This is chapter 5's pure-state projective speed, now for the whole state in its two-dimensional occupied subspace. The symbol $\Delta E$ here is the difference of two energy eigenvalues; $\Delta H$ is the state's nonnegative energy standard deviation.

### A particularly revealing prepared state {#capstone-a-particularly-revealing-prepared-state}

Set $n=0,w=1,\theta=\pi/2,\alpha=1/2$. Then

$$
|\Psi\rangle
=\frac{|0\rangle|\uparrow\rangle+|1\rangle|\downarrow\rangle}{\sqrt2},
\qquad
\langle H\rangle=W_{\rm geom}=\frac{E_*}{4}.
$$

The two orbital-spin components have opposite mechanical momenta $\mp h/(2L)$. Their mean current cancels, but their kinetic energies add. Their energies are equal, so the entire ray is stationary.

| Question | Exact answer for this state |
|---|---|
| Position density | $1/L$ |
| Local spin direction | $\cos(2\pi x/L)e_1+\sin(2\pi x/L)e_2$ |
| Spin reduction | $1_2/2$, purity $1/2$ |
| Orbital-spin concurrence | $1$ |
| Dimensionless $X,Y$ uncertainty gap | $1$ |
| Electromagnetic loop phase | $+\pi$ modulo $2\pi$ |
| Internal horizontal phase | $-\pi$ modulo $2\pi$ |
| Effective coefficient loop factor | $1$ |
| Charge current | $0$ |
| Energy and metric contribution | $E_*/4$ |
| Energy variance and projective speed | $0$ |

The cancellation of the two comparison phases does not remove the perpendicular spin derivative. It is that derivative which supplies the positive metric contribution. A stationary quantum ray can have nontrivial spatial structure and nonzero kinetic energy.

This state lies in the degenerate ground space of the specified ideal Hamiltonian. That space also contains product states. The degeneracy and energy alone do not select the entangled preparation.

More generally, at $\alpha=n+w/2$, every $\theta$ in the two-mode family has the same total energy $E_*w^2/4$. Its split is

$$
\frac{\langle\pi\rangle^2}{2m}
=\frac{E_*w^2}{4}\cos^2\theta,\qquad
W_{\rm geom}=\frac{E_*w^2}{4}\sin^2\theta.
$$

Increasing entanglement here redistributes this decomposition at fixed total energy. For $|w|>1$, these stationary states are excited states of the ideal ring.

![Energy split at half flux, and distinct zeroes of current and the mode-energy difference.](../figures/capstone-energy-and-current.svg)

**Figure C.1.** Both panels use $n=0,w=1$. In panel A, $\alpha=1/2$
makes the two orbital energies equal. Every prepared state is stationary,
while its fixed total energy $E_*/4$ divides between the mean-momentum term
$E_*\cos^2\theta/4$ and the metric term
$W_{\rm geom}=E_*\sin^2\theta/4$. In panel B, $\theta=\pi/3$:
the current $I/I_*=1/4-\alpha$, with $I_*=qh/(mL^2)$, vanishes at
$\alpha=1/4$; the mode gap $\Delta E/E_*=1-2\alpha$ vanishes at
$\alpha=1/2$. Zero current and a stationary ray therefore impose different
conditions. The curves evaluate the exact expressions above.

## C.7 Two contrasts that fix the interpretation {#capstone-c7-two-contrasts-that-fix-the-interpretation}

**First contrast: the same orbital mode.** Set $w=0$ in the original wavefunction before taking the partial trace. Then

$$
|\Psi\rangle=|n\rangle(c|\uparrow\rangle+s|\downarrow\rangle)
$$

is a product, and

$$
\rho_{\rm spin}=
\begin{pmatrix}c^2&cs\\cs&s^2\end{pmatrix}.
$$

The spin state is pure, its full uncertainty gap vanishes, and $g_{xx}=W_{\rm geom}=0$. The diagonal reduction in C.3 used distinct-mode orthogonality and cannot be continued to $w=0$. This is a change in the overlap assumption, not a mysterious discontinuity of purity.

**Second contrast: remove the joint coherence.** For $w\ne0$ and $0<\theta<\pi$, compare the pure preparation with

$$
\rho_{\rm mix}
=c^2|n,\uparrow\rangle\langle n,\uparrow|
+s^2|n+w,\downarrow\rangle\langle n+w,\downarrow|.
$$

This separable mixture has the same spin reduction, position density, energy, current, and spin-only uncertainty gap. It has no orbital-spin entanglement. Its position-resolved spin is mixed, so the pure spin-ray description $u(x)$ is no longer the description of that local state.

A joint measurement distinguishes the preparations. On the two-mode support, define

$$
X_{\rm orb}=|n\rangle\langle n+w|+|n+w\rangle\langle n|.
$$

At preparation time,

$$
\langle X_{\rm orb}\otimes X_{\rm spin}\rangle_{\Psi}
=2cs=\sin\theta,\qquad
\langle X_{\rm orb}\otimes X_{\rm spin}\rangle_{\rm mix}=0.
$$

Knowledge of the joint purity was therefore essential when the spin uncertainty gap was interpreted as concurrence squared. The equality in C.5 organizes the properties of a specified coherent preparation; it does not make the listed coarse observables an entanglement test for arbitrary states. At $\theta=0,\pi$, the two preparations coincide as a single pure product state, and this distinction disappears.

## C.8 Six closing checks, with answers {#capstone-c8-six-closing-checks-with-answers}

Try each check before reading its answer. These consolidate the course; the seven chapters retain their separate 42 worked exercises.

1. **Predict a reduced state.** For $n=0,w=1,\theta=\pi/3$, find the spin purity, concurrence and dimensionless $X,Y$ gap. Which direction remains in its Bloch vector?

   **Answer.** $c^2=3/4,s^2=1/4$, so $\mathbf r=e_3/2$, $\mathcal P_{\rm spin}=5/8$, $\mathcal C=\sqrt3/2$, and $\mathcal U_{XY}=3/4$. The transverse local directions average to zero.

2. **Compare two energy calculations.** In the same state, set $\alpha=0$. Obtain $\langle H\rangle/E_*$ by spectral averaging and by connection plus metric.

   **Answer.** Spectral averaging gives $(3/4)0^2+(1/4)1^2=1/4$. The geometric calculation gives $(1/4)^2+3/16=1/4$. The charge current is $qh/(4mL^2)$, and $\gamma_{\mathrm B}=-\pi/2$.

3. **Test whether zero current implies stationarity.** Keep $\theta=\pi/3,n=0,w=1$, but set $\alpha=1/4$. Find the current, energy, relative frequency and maximum weight outside the initial fixed-ray family.

   **Answer.** $I=0$, $\langle H\rangle=3E_*/16=W_{\rm geom}$, but $\Delta E=E_*/2$. The spin azimuth changes at $-E_*/(2\hbar)$. The departure weight is $(3/4)\sin^2(E_*t/(4\hbar))$, with maximum $3/4$. Zero mean current does not force the energy spread to vanish.

4. **Test whether stationarity implies zero current.** Keep $\theta=\pi/3,n=0,w=1$, and instead set $\alpha=1/2$.

   **Answer.** $E_0=E_1=E_*/4$, so the ray is stationary and $\Delta H=0$. Its current is $-qh/(4mL^2)$. The unequal component weights leave a nonzero mean mechanical momentum despite equal energies.

5. **Change the winding without changing entanglement.** Compare $\theta=\pi/2,n=0$ with $w=1,\alpha=1/2$ and with $w=2,\alpha=1$.

   **Answer.** Both have $\mathcal C=1$, spin purity $1/2$, gap $1$, zero current and a stationary ray. Their metric energies are $E_*/4$ and $E_*$, respectively. The second is an excited state: at $\alpha=1$, the orbital mode $j=1$ has zero energy. The same entanglement need not have the same kinetic cost.

6. **Identify the missing observation.** A preparation has spin density $1_2/2$, energy $E_*/4$ and zero current at $\alpha=1/2$. Do these observations establish the coherent state in C.6?

   **Answer.** No. The equal incoherent mixture of its two product components has those observations as well. The coherent state gives $\langle X_{\rm orb}X_{\rm spin}\rangle=1$, while that mixture gives zero. Position-resolved transverse spin measurements also distinguish their local states. A partial trace does not retain all joint information.

## C.9 What operation should you try next? {#capstone-c9-what-operation-should-you-try-next}

The capstone closes the course with a reusable method, not an additional research program.

| Physical question | Operation | Information revealed |
|---|---|---|
| Which direction does a local pure spin define? | Rotor sandwich | Bloch direction; common phase removed |
| What can spin measurements alone predict? | Partial trace | Reduced density and purity |
| How much room remains in the uncertainty relation? | Centered product and Gram determinant | Full preparation-uncertainty gap |
| How do neighboring phase conventions compare? | Covariant derivative | Connection and global loop comparison |
| What does a spatially changing ray cost? | Parallel/perpendicular derivative split | Connection contribution and quantum metric |
| Does a selected family describe the motion? | Apply $H$ and inspect its perpendicular component | Exact projection residual |
| What changes with time? | Evolve the complete state | Conserved reductions and changing conditional correlations |

The geometric algebra keeps multiplication, orientation and rotation in one consistent language. Tensor products, domains, quantum postulates and the chosen Hamiltonian still carry physical information that must be supplied explicitly. The payoff is a disciplined way to select an operation and ask what observable statement survives it.

## Sources and scope {#capstone-sources-and-scope}

This is a self-contained teaching synthesis of established mechanisms. The GA/Pauli and composite-system bridge has precedent in T. F. Havel and C. J. L. Doran, [*Geometric Algebra in Quantum Information Processing*](https://arxiv.org/abs/quant-ph/0004031). The excluded-flux phase has its original treatment in Y. Aharonov and D. Bohm, [*Significance of Electromagnetic Potentials in the Quantum Theory*](https://doi.org/10.1103/PhysRev.115.485). The connection and geometric scalar potential for a varying internal state appear in J. Dalibard et al., [*Colloquium: Artificial gauge potentials for neutral atoms*](https://doi.org/10.1103/RevModPhys.83.1523), especially equations (7)-(9); that article also explains the extra conditions needed for adiabatic dynamics. The projective-speed interpretation is established in J. Anandan and Y. Aharonov, [*Geometry of quantum evolution*](https://doi.org/10.1103/PhysRevLett.65.1697).

The identities above are derived for the explicitly prepared two-mode pure family and the stipulated ring Hamiltonian. They do not assert research priority, a universal relation between energy and entanglement, or an experimental realization. Exact computational checks accompany the written derivations in [the capstone verification script](https://github.com/Kajin-0/Geometric_Algebra_Physics/blob/quantum-mechanics/quantum/check_capstone.py).


# Quantum volume conventions (chapters 1–7 and capstone) {#conventions}

- Euclidean $\mathrm{Cl}(3,0)$, $e_i^2=1$, and central $I=e_1e_2e_3$ with $I^2=-1$. The Q1 research note uses $J$ for the same pseudoscalar. This is not the electromagnetic current $J$. Euclidean reverse is the matrix adjoint in the Pauli representation; do not import spacetime reverse on relative vectors.
- The $e_i$ map to Pauli $X,Y,Z$. The scalar identity is $1$; the physical imaginary unit in the matrix translation is $i$. Trace is complex matrix trace, with $\operatorname{tr}1_2=2$.
- Unit rotor $R$ is even with $R\widetilde R=1$. The reference ket is $|+z\rangle$. Right multiplication by $e^{Ie_3\alpha}$ represents global phase; left multiplication by $e^{-I\mathbf m\theta/2}$ actively rotates the spin about unit $\mathbf m$. A full $2\pi$ rotation changes the spinor sign but leaves the ray unchanged.
- State $\rho=(1+\mathbf r)/2$, $|\mathbf r|\le1$; pure states have unit $\mathbf r=\mathbf n$. The spin observable along unit $\mathbf m$ is $(\hbar/2)\mathbf m$. Projectors are $P_{\pm\mathbf m}=(1\pm\mathbf m)/2$. Born probabilities are assumed, not derived from geometry.
- Wedge norms in the Euclidean algebra are positive coefficient norms. In particular $|\mathbf r\wedge\mathbf m|^2=|\mathbf r|^2-(\mathbf r\cdot\mathbf m)^2$ for unit $\mathbf m$.
- $D(\rho,\sigma)=\tfrac12\operatorname{tr}|\rho-\sigma|$ is trace distance; for qubits it is half the Euclidean Bloch-vector distance. $\mathcal D_{\mathbf m}$ denotes complete nonselective dephasing in axis $\mathbf m$, not the distance function.
- No generalization of these single-qubit formulas to higher dimension is automatic. Chapters 2 and 7 distinguish the state-space phase connection from the electromagnetic spacetime connection.

## Chapter 2 phase conventions {#conventions-chapter-2-phase-conventions}

- For normalized pure rays, $P_a=(1+\mathbf a)/2$, $p_{ab}=\operatorname{tr}(P_aP_b)$. Ordered invariant $\mathcal B_{abc}=\operatorname{tr}(P_aP_bP_c)=\langle a|b\rangle\langle b|c\rangle\langle c|a\rangle$. Its argument is undefined at zero.
- Forward projections $a\to b\to c\to a$ yield amplitude $\mathcal B_{abc}^*$. Forward overlap phase is $+\arg\mathcal B$; horizontal transport on shortest geodesics is $-\arg\mathcal B$. Orthogonal consecutive rays are excluded.
- $\mathcal A=-i\langle\psi|d\psi\rangle$, $\mathcal A'=\mathcal A+d\alpha$ under $e^{i\alpha}$ rephasing. Horizontal phase is $-\oint\mathcal A$ modulo $2\pi$ in one patch; include gauge transitions on multiple patches. $\mathcal F=d\mathcal A$, flux $+2\pi$ on the outward-oriented pure-qubit sphere. A common Berry-connection convention is $-\mathcal A$.
- Left rotor form $W_\mu=\widetilde R\partial_\mu R$: flatness is $\partial_\mu W_\nu-\partial_\nu W_\mu+[W_\mu,W_\nu]=0$ with full commutator. It differs from the right form used in volume I. Projecting onto the coefficient of $I e_3$ need not preserve flatness.
- $Q_{\mu\nu}=\operatorname{tr}(P\,\partial_\mu P\,\partial_\nu P)$, $g=\Re Q$, $\mathcal F_{\mu\nu}=2\Im Q_{\mu\nu}$. For pure qubits with two parameters, $\mathcal F_{uv}^2=4\det g$. Parameter-space wedge products are distinguished from spatial GA wedge products. The state-space curvature is not electromagnetic spacetime curvature.

## Chapter 3 operator and field conventions {#conventions-chapter-3-operator-and-field-conventions}

- Moving Pauli states lie in $L^2(\mathbb R^3,\mathbb C^2)$, globally normalized by an integral. A pointwise spin ray exists only where the local density is nonzero. Operators use the faithful column-spinor representation; the even-rotor right phase in chapter 1 is a distinct action convention.
- SI units, signed charge $q$, electron $q=-e$ with $e>0$, and $m>0$. Real smooth potentials $\mathbf A,\Phi$, with $\mathbf B=\nabla\times\mathbf A$ and $\mathbf E=-\nabla\Phi-\partial_t\mathbf A$.
- $p_i=-i\hbar\partial_i$, $\pi_i=p_i-qA_i$, $K=\sum e_i\pi_i\leftrightarrow\boldsymbol\sigma\cdot\boldsymbol\pi$, and $\pi^2=\sum\pi_i^2$. The coefficient operators commute with the fixed Clifford basis, but need not commute with one another. Their Clifford factors are $1,I$; $K$ is not an ordinary real grade-one vector. “Spin independent” means proportional to the spin identity, not necessarily a real scalar GA grade.
- Full commutator $[A,B]=AB-BA$. Then $[\pi_i,\pi_j]=iq\hbar\epsilon_{ijk}B_k$ and $K^2=\pi^2-q\hbar\mathbf B$. Derivatives act on everything to their right unless parentheses specify otherwise.
- $H_{\rm P}=K^2/(2m)+q\Phi$, with $i\hbar\partial_t\psi=H_{\rm P}\psi$, is a dynamical choice or the leading limit of minimally coupled Dirac dynamics. For nonzero $q$, its spin term has $g=2$, with $\mathbf S=(\hbar/2)\boldsymbol\sigma$ and $\boldsymbol\mu=gq\mathbf S/(2m)$. For $q=0$ this definition cannot determine $g$; the minimal neutral model has zero moment. GA and gauge covariance alone do not determine the Hamiltonian.
- Gauge transformation: $\mathbf A'=\mathbf A+\nabla\chi$, $\Phi'=\Phi-\partial_t\chi$, $\psi'=e^{iq\chi/\hbar}\psi$. The energy-valued temporal operator is $D_t=i\hbar\partial_t-q\Phi$, so $[D_t,\pi_i]=iq\hbar E_i$.
- Uniform $\mathbf B=B e_3$, $qB\ne0$: $s=\operatorname{sgn}(qB)$, $\ell_B=\sqrt{\hbar/|qB|}$, $\omega_c=|qB|/m>0$, $\sigma_3\chi_\eta=\eta\chi_\eta$. The annihilator is $a=(\pi_x+is\pi_y)/\sqrt{2\hbar|qB|}$. Transverse zero modes have $\eta=s$; no normalizable full-space three-dimensional zero state is inferred.
- The Dirac bridge uses four complex components, $\alpha_i=\begin{pmatrix}0&\sigma_i\\\sigma_i&0\end{pmatrix}$, $\beta=\operatorname{diag}(1_2,-1_2)$, and $\Sigma_i=\operatorname{diag}(\sigma_i,\sigma_i)$. With $K_{\rm D}=c\boldsymbol\alpha\cdot\boldsymbol\pi+\beta mc^2$, the ordered product is $(D_t+K_{\rm D})(D_t-K_{\rm D})=D_t^2-c^2\pi^2-m^2c^4+q\hbar c^2\boldsymbol\Sigma\cdot\mathbf B-iq\hbar c\boldsymbol\alpha\cdot\mathbf E$. The second-order equation is a consequence, not an unrestricted converse, of the first-order equation.
- Formal identities use smooth test spinors. Positivity needs integration by parts with no boundary term or an appropriate self-adjoint square/closed quadratic form. The low-energy reduction is an approximation on the relevant states, not an operator-norm expansion over all momenta.

## Chapter 4 uncertainty conventions {#conventions-chapter-4-uncertainty-conventions}

- $\langle O\rangle=\operatorname{tr}(\rho O)$, $\delta A=A-\langle A\rangle1$, and $V_A=\langle(\delta A)^2\rangle=(\Delta A)^2$. The centered operator $\delta A$ and the nonnegative standard deviation $\Delta A$ are different objects.
- $C_{AB}=\frac12\langle\{\delta A,\delta B\}\rangle$ is the real symmetrized covariance, and $M_{AB}=\frac1{2i}\langle[A,B]\rangle$ is the real commutator expectation. Thus $\langle\delta A\delta B\rangle=C_{AB}+iM_{AB}$. Here $M_{AB}$ is neither a magnetic field nor a magnetic moment.
- The full Robertson–Schrödinger relation is $V_AV_B\ge C_{AB}^2+M_{AB}^2$, with gap $\mathcal U_{AB}=V_AV_B-C_{AB}^2-M_{AB}^2$. The weaker Robertson bound is $\Delta A\Delta B\ge|M_{AB}|$. These describe preparation statistics; they are not measurement-disturbance bounds.
- Full equality means that $\delta A\sqrt\rho$ and $\delta B\sqrt\rho$ are linearly dependent in the Hilbert–Schmidt inner product. For $V_A>0$, the second equals $(C_{AB}+iM_{AB})/V_A$ times the first. A zero fluctuation vector is handled separately. Equality in the weaker bound also requires $C_{AB}=0$.
- For $A=\mathbf a\cdot\boldsymbol\sigma$, $B=\mathbf b\cdot\boldsymbol\sigma$, and $\rho=(1+\mathbf r\cdot\boldsymbol\sigma)/2$, the vectors $\mathbf a,\mathbf b$ need not be unit. Then $V_A=|\mathbf a|^2-(\mathbf a\cdot\mathbf r)^2$, $C_{AB}=\mathbf a\cdot\mathbf b-(\mathbf a\cdot\mathbf r)(\mathbf b\cdot\mathbf r)$, $M_{AB}=\mathbf r\cdot(\mathbf a\times\mathbf b)$, and $\mathcal U_{AB}=|\mathbf a\wedge\mathbf b|^2(1-|\mathbf r|^2)$. The bivector norm is positive; the geometric square of that Euclidean bivector is its negative.
- If $|\mathbf a\wedge\mathbf b|>0$, full qubit equality holds exactly for pure states. Parallel or zero observables have zero gap for every state and cannot diagnose purity this way. Equality need not minimize the variance product across states, and pure-state equality does not extend automatically to larger Hilbert spaces.
- Physical spin observables $S_a=(\hbar/2)\mathbf a\cdot\boldsymbol\sigma$ multiply $V,C,M$ by $\hbar^2/4$ and the gap by $\hbar^4/16$. For unit axes, the attainable sum bound is $V_A+V_B\ge1-|\mathbf a\cdot\mathbf b|$; this single bound does not describe the complete allowed variance-pair region.
- The oscillator contrast uses dimensionless $Q=\xi$, $P=-i\partial_\xi$, and $[Q,P]=i$. Physical $x=\sqrt{\hbar/(m\omega)}Q$ and $p=\sqrt{m\hbar\omega}P$ multiply the variance product and its gap by $\hbar^2$. The normalized first excited state has $V_Q=V_P=3/2$, $C_{QP}=0$, $M_{QP}=1/2$, and gap $2$.
- For magnetic momenta, $M_{\pi_x\pi_y}=q\hbar\langle B_z\rangle/2$. In chapter 3's uniform-field Gaussian, both means vanish, $V_{\pi_x}=V_{\pi_y}=\hbar|qB|/2$, $C_{\pi_x\pi_y}=0$, and $\pi_y f=is\pi_x f$. The orbital energy floor is $\hbar|qB|/(2m)$. Choosing the spin eigenvalue $s=\operatorname{sgn}(qB)$ is an additional step needed for the Pauli cancellation.

## Chapter 5 evolution conventions {#conventions-chapter-5-evolution-conventions}

- The chapter returns to a spin-only two-level Hilbert space. Differentiable unitary dynamics, with piecewise smooth driving allowed, is assumed. $U(0)=1$, $H=i\hbar\dot U U^\dagger$, and $\dot\rho=-(i/\hbar)[H,\rho]$. Identifying a Hermitian generator does not select the physical Hamiltonian or derive the unitary postulate.
- $H=h_0(t)1+(\hbar/2)\boldsymbol\Omega(t)\cdot\boldsymbol\sigma$, with real $h_0$ in energy units and real $\boldsymbol\Omega$ in inverse-time units. In the column-spinor representation, $U=e^{-i\phi_0}R$, $\phi_0=\hbar^{-1}\int h_0\,dt$. The even rotor obeys $\dot R=-(I\boldsymbol\Omega/2)R$. The central GA phase $e^{-I\phi_0}$ is not generally even.
- A normalized pure ket's even state representative is denoted $S_\psi$ to distinguish it from the propagator rotor: $S_\psi(t)=R(t)S_\psi(0)e^{-I e_3\phi_0(t)}$. Overall scalar column phase becomes the chapter 1 right phase; the physical rotation acts on the left.
- For pure or mixed qubits, $\mathbf r(t)=R\mathbf r_0\widetilde R$ and $\dot{\mathbf r}=\boldsymbol\Omega\times\mathbf r$. Unitary evolution preserves the state spectrum and purity even for time-dependent $H$. For constant nonzero $\boldsymbol\Omega$, $\omega=|\boldsymbol\Omega|>0$ and $\mathbf m=\boldsymbol\Omega/\omega$; $\boldsymbol\Omega=0$ is treated without introducing an axis.
- $\frac{d}{dt}\langle A\rangle=\langle\partial_t A\rangle+(i/\hbar)\langle[H,A]\rangle$. For fixed $H,A$, conservation for every initial state is equivalent to $[H,A]=0$. A constant expectation in one chosen state is weaker. In general $d\langle H\rangle/dt=\langle\partial_t H\rangle$, so unitarity alone does not imply energy conservation.
- $A_H=U^\dagger A U$, $H_H=U^\dagger H(t)U$, and $\dot A_H=(\partial_t A)_H+(i/\hbar)[H_H,A_H]$. The coefficient axis of a fixed observable is conjugated by the inverse rotor. For constant $H=h_0+\hbar\omega Z/2$, $X_H=X\cos\omega t-Y\sin\omega t$, whereas the active image of $X$ has the plus sign.
- In the precession anchor, $0\le\eta\le1$ denotes the initial Bloch length and $\mathbf r_0=\eta e_1$. Then $\mathbf r(t)=\eta(\cos\omega t\,e_1+\sin\omega t\,e_2)$, $p_{+x}=(1+\eta\cos\omega t)/2$, $\Delta H=\hbar\omega/2$, and the fixed-$X,Y$ gap is $1-\eta^2$. The trace distance from the initial state is $\eta|\sin(\omega t/2)|$; opposite interior Bloch vectors are not orthogonal mixed states.
- For any qubit under the stated dynamics, $4(\Delta H)^2/\hbar^2=|\dot{\mathbf r}|^2+|\boldsymbol\Omega|^2(1-|\mathbf r|^2)$. Infinitesimal trace-distance speed is $v_D=|\dot{\mathbf r}|/2\le\Delta H/\hbar$. With $\boldsymbol\Omega\ne0$, equality holds exactly for pure states; with $\boldsymbol\Omega=0$, both sides vanish for every state.
- The pure-state metric is $ds^2=\langle d\psi|d\psi\rangle-|\langle\psi|d\psi\rangle|^2$, so $ds/dt=\Delta H/\hbar$ and, for pure qubits, $ds^2=|d\mathbf n|^2/4$. The endpoint distance is $d_{\rm FS}=\arccos|\langle\psi_0|\psi_T\rangle|$. Path length bounds endpoint distance; a shortest geodesic segment attains equality. These pure-state metric statements are not assigned to a mixed density without an additional metric definition.
- For constant $H$, orthogonalization requires $T_\perp\ge\pi\hbar/(2\Delta H)$ when $\Delta H>0$; this does not guarantee target reachability. At $\Delta H=0$, the ray is stationary. For fixed $A$ with nonzero expectation derivative, $\tau_A=\Delta A/|d\langle A\rangle/dt|$ obeys $\tau_A\Delta H\ge\hbar/2$. Time remains an evolution parameter.
- Chronological products put the first action on the right. $U_x=(1-iX)/\sqrt2$, $U_z=(1-iZ)/\sqrt2$: $U_zU_x$ sends $+z$ to $+x$, while $U_xU_z$ sends it to $-y$, up to phase. Pairwise commutation $[H(t),H(t')]=0$ is sufficient for replacing the time-ordered propagator by the ordinary exponential of $-i\int H\,dt/\hbar$.
- In the prescribed uniform-field $g=2$ Pauli spin model, $\boldsymbol\Omega=-q\mathbf B/m$. For an electron, $\boldsymbol\Omega=+e\mathbf B/m$. The spin-only evolution assumes no coupling to unobserved degrees of freedom that changes its reduced dynamics.

## Chapter 6 composite-system conventions {#conventions-chapter-6-composite-system-conventions}

- Two distinguishable qubit subsystems use $\mathcal H_{AB}=\mathbb C^2\otimes_{\mathbb C}\mathbb C^2$, an assumed composition rule. The basis is $|00\rangle,|01\rangle,|10\rangle,|11\rangle$, with the first index belonging to $A$, $0=+z$, and $1=-z$. Tensor factors are subsystem labels, not additional spatial directions.
- $e_i^A=\sigma_i\otimes1_2$, $e_j^B=1_2\otimes\sigma_j$, and $[e_i^A,e_j^B]=0$. Both pseudoscalars equal $i1_4$. The resulting joint algebra is $M_4(\mathbb C)$, real dimension $32$. Starting with the real tensor product of two $\mathrm{Cl}(3,0)$ copies, the central projector $E=(1-I_AI_B)/2$ selects the ideal with $I_AE=I_BE$ and $(I_AE)^2=-E$; $E$ is its identity. This is not the algebra of six anticommuting Euclidean basis vectors.
- $\rho_{AB}=\frac14[1_4+\sum_i r_i e_i^A+\sum_j s_j e_j^B+\sum_{ij}T_{ij}e_i^Ae_j^B]$. The real coefficients are the corresponding expectations; positivity remains an additional constraint on them. The first tensor index belongs to $A$. $\rho_A=(1_2+\mathbf r\cdot\boldsymbol\sigma)/2$, $\rho_B=(1_2+\mathbf s\cdot\boldsymbol\sigma)/2$, and the partial trace is a restriction of accessible observables, not a physical measurement.
- $\mathcal P_{AB}=\operatorname{tr}\rho_{AB}^2=[1+|\mathbf r|^2+|\mathbf s|^2+\|T\|_F^2]/4$, where $\|T\|_F^2=\sum_{ij}T_{ij}^2$. This quadratic identity is not an additive entropy law. The connected tensor is $\Gamma=T-\mathbf r\mathbf s^T$; $\Gamma=0$ exactly characterizes a product state. Separable mixtures may have nonzero $\Gamma$. Local rotations act as $T'=O_ATO_B^T$.
- For a normalized pure ket $a|00\rangle+b|01\rangle+c|10\rangle+d|11\rangle$, the coefficient matrix $W=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ gives $\rho_A=WW^\dagger$ and $\rho_B=W^TW^*$. Pure-state concurrence is $\mathcal C=2|ad-bc|$, with $\mathcal C^2=1-|\mathbf r|^2=1-|\mathbf s|^2$ and $1-\mathcal P_A=\mathcal C^2/2$. These are not formulas for the entanglement of an arbitrary mixed joint state.
- For a pure joint state, chapter 4's local full uncertainty gap is $\mathcal U_{\mathbf u,\mathbf v}=|\mathbf u\wedge\mathbf v|^2\mathcal C^2$ for dimensionless Alice observables $\mathbf u\cdot\boldsymbol\sigma,\mathbf v\cdot\boldsymbol\sigma$. Its entanglement interpretation requires independently known joint purity and a nonzero observable area. Physical spin gaps carry the factor $\hbar^4/16$.
- The anchor uses $H_{\rm int}=\hbar\kappa X_AY_B/2$, $\kappa>0$, $\theta=\kappa t$, and $|\psi_0\rangle=|00\rangle$. Then $|\psi_\theta\rangle=\cos(\theta/2)|00\rangle+\sin(\theta/2)|11\rangle$, $\mathbf r=\mathbf s=\cos\theta\,e_z$, and $T=\operatorname{diag}(\sin\theta,-\sin\theta,1)$. The rate $\kappa$ has inverse-time units and is distinct from chapter 3's magnetic $g$-factor.
- For $H=(\hbar/2)[\boldsymbol\Omega_A\cdot\boldsymbol\sigma^A+\boldsymbol\Omega_B\cdot\boldsymbol\sigma^B+\sum_{ij}G_{ij}\sigma_i^A\sigma_j^B]$, all coefficients have inverse-time units. With columns $\mathbf g_j=G_{:j}$ and $\boldsymbol\Gamma_j=\Gamma_{:j}$, $\dot{\mathbf r}=(\boldsymbol\Omega_A+G\mathbf s)\times\mathbf r+\sum_j\mathbf g_j\times\boldsymbol\Gamma_j$ and $\dot{\mathcal P}_A=\sum_j\mathbf r\cdot(\mathbf g_j\times\boldsymbol\Gamma_j)$. These hold for pure or mixed joint states. Nonzero correlation or purity rate alone does not certify entanglement.
- $P_{\Phi^+}=(1_4+XX-YY+ZZ)/4$. The overlap $F_{\Phi^+}=\operatorname{tr}(\rho P_{\Phi^+})=(1+T_{xx}-T_{yy}+T_{zz})/4$ exceeds $1/2$ only for entangled states. It is a sufficient witness within the calibrated two-qubit model; an overlap at or below $1/2$ does not prove separability.
- For a unit Bob axis $\mathbf b$ and outcome $\beta=\pm1$, $p_\beta=(1+\beta\mathbf s\cdot\mathbf b)/2$ and $\widetilde\rho_{A|\beta,\mathbf b}=[(1+\beta\mathbf s\cdot\mathbf b)1_2+(\mathbf r+\beta T\mathbf b)\cdot\boldsymbol\sigma]/4$. The normalized conditional Bloch vector is $(\mathbf r+\beta T\mathbf b)/(1+\beta\mathbf s\cdot\mathbf b)$ only when $p_\beta>0$. For $\Phi^+$, it is $\beta\,\operatorname{diag}(1,-1,1)\mathbf b$; the $Y$ sign reverses.
- A Bob operation $\rho'=\sum_k(1_2\otimes M_k)\rho(1_2\otimes M_k^\dagger)$ with $\sum_kM_k^\dagger M_k=1_2$ preserves $\rho_A$ when all outcomes are retained. Conditional changes require the outcome record; the joint state can change even when the unconditioned local state does not.

## Chapter 7 phase-connection and global conventions {#conventions-chapter-7-phase-connection-and-global-conventions}

- The electromagnetic chapter uses signed $q\ne0$, $m>0$, SI units, and smooth local fields. The dimensionless phase is $\lambda=q\chi/\hbar$. The connection one-form is $a=(q/\hbar)(\mathbf A\cdot d\mathbf x-\Phi\,dt)$, with $a_i=qA_i/\hbar$ and $a_t=-q\Phi/\hbar$. Thus $\mathscr D_\mu=\partial_\mu-i a_\mu$, $\psi'=e^{i\lambda}\psi$, and $a'=a+d\lambda$.
- $\mathscr D_t$ is the inverse-time covariant derivative; chapter 3's energy-valued operator remains $D_t=i\hbar\mathscr D_t=i\hbar\partial_t-q\Phi$. The mechanical momenta are $\pi_i=-i\hbar\mathscr D_i$. A time-dependent gauge has $H'=UHU^\dagger-\hbar\,\partial_t\lambda$, with $U=e^{i\lambda}$; instantaneous Hamiltonian spectra are not asserted invariant under arbitrary time-dependent gauges.
- In the even-GA representation, $B_0=Ie_3$ is a fixed reference bivector, $\Psi'=\Psi e^{B_0\lambda}$, and $\mathscr D_\mu\Psi=\partial_\mu\Psi-a_\mu\Psi B_0$. Then $\mathscr D'_\mu\Psi'=(\mathscr D_\mu\Psi)e^{B_0\lambda}$ and $[\mathscr D_\mu,\mathscr D_\nu]\Psi=-f_{\mu\nu}\Psi B_0$. No varying spin frame is implied; normalized rotors require nonzero density.
- $f_{\mu\nu}=\partial_\mu a_\nu-\partial_\nu a_\mu$, $f=da$, and $[\mathscr D_\mu,\mathscr D_\nu]=-if_{\mu\nu}$. The field components are $f_{ij}=(q/\hbar)\epsilon_{ijk}B_k$ and $f_{ti}=-(q/\hbar)E_i$. Coordinate-form wedges in $f$ are distinct from spatial Clifford products. The local identity $df=0$, equivalently the operator Jacobi identities, yields the homogeneous Maxwell identities in the smooth region; it does not select source equations or field dynamics.
- The spatial Clifford operator satisfies $\boldsymbol{\mathscr D}^{\,2}=\sum_i\mathscr D_i^2+(q/\hbar)\mathbf B$, in the column-spinor/central-$I$ representation. With $K=-I\hbar\boldsymbol{\mathscr D}$, this recovers $K^2=\pi^2-q\hbar\mathbf B$. The identity does not itself choose the Hamiltonian.
- Connection-parallel transport is $U(C)=\exp(i\int_C a)$, with endpoint transformation $U'(C)=e^{i\lambda_{\rm end}}U(C)e^{-i\lambda_{\rm start}}$. It is a comparison rule, not the full Schrödinger dynamics. Closed-loop holonomy is invariant under single-valued $U(1)$ gauge factors, whose real phase representatives may wind by $2\pi N$. Flatness on an accessible region does not imply trivial holonomy for a loop enclosing an excluded region.
- The ideal ring has length $L$, fixed laboratory spinor, static excluded magnetic flux $\Phi_B$, $A_\parallel=\Phi_B/L$, and $\Phi=0$. Its kinetic Hamiltonian acts on the periodic second-derivative domain, with both $f(L)=f(0)$ and $(\partial_xf)(L)=(\partial_xf)(0)$. The norm is $\int_0^L|f|^2dx$. Flux-independent confinement energies are omitted; no spinor sign is attached automatically to traversing the spatial ring.
- Define $h=2\pi\hbar$, $\alpha=q\Phi_B/h$, $E_*=h^2/(2mL^2)$. Then $f_n=L^{-1/2}e^{i2\pi nx/L}$, $n\in\mathbb Z$, $E_n=E_*(n-\alpha)^2$, $U_{\rm ring}=e^{i2\pi\alpha}$, and $I_n=qh(n-\alpha)/(mL^2)=-\partial E_n/\partial\Phi_B$ on a fixed branch. The positive flux period is $h/|q|$, with mode relabeling; the external flux need not be quantized.
- Removing $A_\parallel$ on a cut uses $f'=e^{-i2\pi\alpha x/L}f$. Both its value and first derivative acquire boundary factor $e^{-i2\pi\alpha}$. For noninteger $\alpha$, this is a unitary map to a twisted domain, not a single-valued gauge within the original periodic domain. The removal factor is single-valued exactly for integer $\alpha$. The ground label is a nearest integer to $\alpha$; half-integer crossings have two orbital ground branches and no unique current without a specified state.
- For the stated spin-independent Schrödinger model, $\mathbf j=(\hbar/m)\operatorname{Im}(\psi^\dagger\nabla\psi)-(q/m)\mathbf A\,\psi^\dagger\psi$ is the probability current; charge current is $q\mathbf j$. A simultaneous gauge transformation preserves it. Rephasing only the state at fixed potentials changes it by $(\hbar/m)\rho\nabla\lambda$. The one-dimensional Gaussian example explicitly takes $\mathbf A=0,\Phi=0$, width $w>0$, and imprint $e^{ikx}$: $\langle p\rangle=\hbar k$, $\langle p^2\rangle=\hbar^2/(2w^2)+\hbar^2k^2$.
- For a specified normalized internal state $u(\mathbf x,t)$ and $\psi=\varphi u$, $\mathcal A_{\mathrm B}=-i u^\dagger du$, $Q=1-uu^\dagger$, and $a_{\rm eff}=a-\mathcal A_{\mathrm B}$. Internal rephasing $u'=e^{i\beta}u$ requires $\varphi'=e^{-i\beta}\varphi$ to retain the same total wavefunction. Consequently $a'_{\rm eff}=a_{\rm eff}-d\beta$. The electromagnetic comparison phase is $+\int a$; chapter 2's horizontal internal-ray phase is $-\int\mathcal A_{\mathrm B}$.
- For spatial indices only, $\mathscr D_i(\varphi u)=u\,\mathscr D_{{\rm eff},i}\varphi+\varphi Q\partial_i u$, and orthogonality gives $\sum_i\|\mathscr D_i(\varphi u)\|^2=\sum_i|\mathscr D_{{\rm eff},i}\varphi|^2+|\varphi|^2\sum_i g_{ii}$. Thus the compressed kinetic quadratic form contains $W_{\rm geom}=\hbar^2\sum_i g_{ii}/(2m)=\hbar^2\sum_i|\partial_i\mathbf n|^2/(8m)$ for a pure qubit ray. This exact identity does not establish invariant or adiabatic dynamics in the selected internal family.
- For $u(x)=(\cos(\vartheta/2),e^{ikx}\sin(\vartheta/2))^T$, with constant $\vartheta,k$, $\mathcal A_{\mathrm B,x}=k\sin^2(\vartheta/2)$, $g_{xx}=k^2\sin^2\vartheta/4$, and $W_{\rm geom}=\hbar^2k^2\sin^2\vartheta/(8m)$. The one-dimensional static curvature vanishes while the metric cost can be positive. At $\vartheta=0,\pi$, the ray is constant and the metric cost vanishes.

## Closing capstone conventions {#conventions-closing-capstone-conventions}

- The model is the chapter 7 periodic ring with a fixed laboratory spin basis and $H=\pi^2/(2m)\otimes1_{\rm spin}$. The pure state is $c|n,\uparrow\rangle+s|n+w,\downarrow\rangle$, where $c=\cos(\theta/2)$, $s=\sin(\theta/2)$, $0\le\theta\le\pi$, $n,w$ are integers and $w\ne0$. Here $c$ is an amplitude, not the speed of light. The two orbital modes supply the effective two-dimensional subsystem; the full orbital Hilbert space remains infinite-dimensional.
- Put $k=2\pi w/L$, $u=(c,se^{ikx})^T$, and $\Psi=f_nu$. The position density is $1/L$. Its position-resolved spin direction is $\mathbf n=(\sin\theta\cos kx,\sin\theta\sin kx,\cos\theta)$. The orbital partial trace is instead $\rho_{\rm spin}=\operatorname{diag}(c^2,s^2)$. These are different measurement restrictions.
- The pure-state concurrence on the two-mode support is $\mathcal C=\sin\theta$. Spin purity is $\mathcal P_{\rm spin}=(1+\cos^2\theta)/2$, and the dimensionless transverse full uncertainty gap is $\mathcal U_{XY}=\sin^2\theta$. The physical-spin gap has factor $\hbar^4/16$.
- $\mathcal A_{\mathrm B,x}=ks^2$, $g_{xx}=k^2c^2s^2$, $\gamma_{\mathrm B}=-2\pi ws^2$ modulo $2\pi$, and $a_{{\rm eff},x}=2\pi(\alpha-ws^2)/L$. The effective coefficient holonomy is $e^{i2\pi(\alpha-ws^2)}$.
- $\langle H\rangle=E_*[(n+ws^2-\alpha)^2+w^2c^2s^2]$, $I=qh(n+ws^2-\alpha)/(mL^2)$, and $W_{\rm geom}=E_*w^2c^2s^2=\operatorname{Var}(\pi)/(2m)$. Only within this declared pure helical family, $\mathcal C^2=\mathcal U_{XY}=2(1-\mathcal P_{\rm spin})=4W_{\rm geom}/(E_*w^2)$. The relation does not diagnose entanglement of an arbitrary state with matching energy and reduced data.
- $\Delta E=E_{n+w}-E_n=E_*w[2(n-\alpha)+w]$ is a signed eigenvalue difference. The state's energy standard deviation is $\Delta H=cs|\Delta E|$. Exact evolution replaces $kx$ by $kx-\Delta Et/\hbar$ in the local spin azimuth while preserving the spin reduction and concurrence.
- With the original fixed $u$, $Q=1-uu^\dagger$ and $v=(-s,ce^{ikx})^T$, $H\Psi=\langle H\rangle\Psi+cs\Delta E f_nv$. The exact departure weight from $\{\varphi u\}$ is $\|Q\Psi(t)\|^2=\sin^2\theta\sin^2(\Delta Et/(2\hbar))$. The norm here is the global ring norm. It is not a loss of total probability.
- For $0<\theta<\pi$, the selected state is stationary exactly at $\alpha=n+w/2$. One stationary Fourier choice does not make the full fixed-ray family invariant. Zero current instead occurs at $\alpha=n+ws^2$. At degeneracy, the total energy $E_*w^2/4$ is independent of $\theta$, although its mean-momentum and metric contributions vary. These stationary states are orbital ground states only for $|w|=1$.
- The $w=0$ comparison is recalculated before the trace and is a product with pure spin; the distinct-mode diagonal reduction does not apply. The incoherent mixture of the two product components for $w\ne0$ has the same reduced spin, energy, current and spin uncertainty gap but is separable. The prepared pure state has joint $X_{\rm orb}X_{\rm spin}$ expectation $\sin\theta$; that mixture has zero.


# Chapter 1 — Worked solutions {#solutions1}

## 1. Prediction {#solutions1-1-prediction}

The coherent ket has $\mathbf r=e_2$, because its off-diagonal entries are $-i/2$ and $i/2$. The mixture has $\mathbf r=0$. Along $x$ and $z$, both have plus probability $1/2$. Along $y$, the coherent state gives $+$ with probability one, the mixture with probability $1/2$. For any unit $\mathbf m$, the difference is $m_y/2$; $y$ or $-y$ attains its maximum magnitude. A single shot does not perfectly distinguish these preparations.

## 2. Derivation {#solutions1-2-derivation}

Set $\mathbf v=b e_1+c e_2+d e_3$. Since $I$ commutes with $\mathbf v$ and reverses sign,

$$
(a+I\mathbf v)(a-I\mathbf v)
=a^2+|\mathbf v|^2
=a^2+b^2+c^2+d^2.
$$

In the Pauli representation, the first column of $a1+i(bX+cY+dZ)$ is

$$
\begin{pmatrix}a+id\\-c+ib\end{pmatrix}.
$$

Conversely, the four real coefficients are the real and imaginary parts with the indicated signs. Right multiplying by $V=\exp(Ie_3\alpha)$ multiplies the reference ket by $\exp(i\alpha)$. The rotor $V$ commutes with $e_3$ and $P_+$, so

$$
RVP_+\widetilde V\widetilde R
=RP_+\widetilde R.
$$

A spatial $2\pi$ rotor is $-1$, and its sandwich is the identity. The spinor's sign changes, but its isolated ray does not. With a controlled rotation relative to a coherent unrotated path, that sign is a relative phase.

## 3. Translation {#solutions1-3-translation}

The two eigenvalues of $\mathbf r$ are $\pm|\mathbf r|$, because $\mathbf r^2=|\mathbf r|^2$ and $\operatorname{tr}\mathbf r=0$. Hence $\rho$ has eigenvalues $(1\pm|\mathbf r|)/2$, including the equal center eigenvalues if $\mathbf r=0$. Positivity is equivalent to $|\mathbf r|\le1$. Squaring and tracing yields

$$
\operatorname{tr}\rho^2=\frac{1+|\mathbf r|^2}{2}.
$$

The three data give $\mathbf r=(0.6,0,0.8)$, with

$$
|\mathbf r|^2=0.36+0.64=1,
$$

so this is valid and pure. A finite sample estimate outside the ball would not itself be a valid state and would require statistical analysis.

## 4. Counterexample {#solutions1-4-counterexample}

The projectors $P_{+\mathbf m}=(1+\mathbf m)/2$ and $P_{-\mathbf m}=(1-\mathbf m)/2$ sum to $1$ for any unit $\mathbf m$. Their equal mixture is $1/2$, independent of $\mathbf m$. For every effect $E$, the probability is $\operatorname{tr}(E)/2$ in either case. No measurement solely on an identically prepared reduced state distinguishes them. Source labels, correlations between preparations, or a purification with accessible extra degrees of freedom can distinguish preparation mechanisms. The equality of the local density is not equality of all possible joint states.

## 5. Assumption check {#solutions1-5-assumption-check}

Expand

$$
\frac{(1+\mathbf m)\rho(1+\mathbf m)}{4}
+\frac{(1-\mathbf m)\rho(1-\mathbf m)}{4}
=\frac{\rho+\mathbf m\rho\mathbf m}{2}.
$$

With $\rho=(1+\mathbf r)/2$ and
$\mathbf m\mathbf r\mathbf m=2(\mathbf m\cdot\mathbf r)\mathbf m-\mathbf r$, the result is

$$
\frac{1+(\mathbf m\cdot\mathbf r)\mathbf m}{2}.
$$

The initial purity is $(1+|\mathbf r|^2)/2$ and the final purity is $[1+(\mathbf m\cdot\mathbf r)^2]/2$; their difference is $|\mathbf r\wedge\mathbf m|^2/2$. The difference vector

$$
\mathbf d=\mathbf r-(\mathbf m\cdot\mathbf r)\mathbf m
$$

gives a probability difference $\mathbf d\cdot\mathbf k/2$ along $\mathbf k$. Cauchy–Schwarz gives $|\mathbf d|/2$, attained for $\mathbf k$ parallel or antiparallel to $\mathbf d$. This equals trace distance because the difference density has eigenvalues $\pm|\mathbf d|/2$.

If $\mathbf r$ is parallel to $\mathbf m$, including zero, then $\mathbf d=0$ and there is no loss. Nonselective measurement averages the outcomes; conditioned on a nonzero-probability result, the spin projector is instead $P_{+\mathbf m}$ or $P_{-\mathbf m}$. A zero-probability outcome has no conditional state.

## 6. Transfer {#solutions1-6-transfer}

The measured expectation is $z_0=0.8=4/5$. The transverse disk has radius

$$
\sqrt{1-\frac{16}{25}}=\frac35.
$$

The diameter is $6/5$, so the largest trace distance is $3/5$. A pair attaining it is

$$
\mathbf r_+=\left(\frac35,0,\frac45\right),
\qquad
\mathbf r_-=\left(-\frac35,0,\frac45\right),
$$

both pure. Their difference is along $x$; $x$ gives respective plus probabilities $0.8$ and $0.2$. Each has the same dephased vector $(0,0,4/5)$. The distance from either to it is $3/10$, and the best equal-prior single-copy success probability is

$$
\frac{1+3/10}{2}=\frac{13}{20}.
$$

The purity loss is $2(3/10)^2=9/50$, in agreement with the direct purity $41/50$ after dephasing. These are exact ideal measurement statistics, not estimates from a finite number of shots.


# Chapter 2 — Worked solutions {#solutions2}

## 1. Prediction {#solutions2-1-prediction}

All pairwise dot products vanish, giving $p_{ab}=p_{bc}=p_{ca}=1/2$. The ordered scalar triple product is $+1$ for $\mathbf c=e_2$ and $-1$ for $\mathbf c=-e_2$, so $\mathcal B=(1\pm i)/4$, with argument $\pm\pi/4$. Successive projection $a\to b\to c\to a$ gives

$$
\begin{aligned}
P_aP_cP_b|a\rangle
&=\langle a|c\rangle\langle c|b\rangle
  \langle b|a\rangle\,|a\rangle\\
&=\mathcal B^*|a\rangle.
\end{aligned}
$$

The normalized successful representative carries phase $\mp\pi/4$ relative to the chosen initial representative. Its squared unnormalized norm is $1/8$ for either sign. Ordinary success statistics therefore miss orientation. To observe this phase requires a coherent reference or a suitable relational interference test.

## 2. Derivation {#solutions2-2-derivation}

The product of the three factors $1+\mathbf a$, $1+\mathbf b$, $1+\mathbf c$ contains a scalar $1$, three vectors, three ordered pair products, and the ordered triple product. The trace extracts twice the complex scalar-pseudoscalar combination, so

$$
\mathcal B=\frac14\left[
1+\mathbf a\cdot\mathbf b+\mathbf b\cdot\mathbf c
+\mathbf c\cdot\mathbf a
+i\mathbf a\cdot(\mathbf b\times\mathbf c)
\right].
$$

Under rephasing by $\alpha_a,\alpha_b,\alpha_c$, the three overlaps gain respective phases $\alpha_b-\alpha_a,\alpha_c-\alpha_b,\alpha_a-\alpha_c$. They cancel. From $p_{ab}=(1+\mathbf a\cdot\mathbf b)/2$,

$$
\Re\mathcal B=\frac{p_{ab}+p_{bc}+p_{ca}-1}{2}.
$$

Taking the modulus squared in the ket product gives

$$
|\mathcal B|^2=p_{ab}p_{bc}p_{ca}.
$$

Subtract the squared real part to obtain the requested formula. An improper reflection preserves dot products but flips the oriented scalar triple product, so it conjugates the invariant. A proper rotation preserves both. If the scalar triple product vanishes, this particular invariant is unchanged under reflection.

## 3. Translation {#solutions2-3-translation}

With $c=\cos(\theta/2)$, $s=\sin(\theta/2)$,

$$
\psi_N=\begin{pmatrix}c\\e^{i\phi}s\end{pmatrix},
\qquad
\partial_\theta\psi_N
=\frac12\begin{pmatrix}-s\\e^{i\phi}c\end{pmatrix},
\qquad
\partial_\phi\psi_N
=\begin{pmatrix}0\\i e^{i\phi}s\end{pmatrix}.
$$

The respective derivative inner products with $\psi_N$ are zero and $is^2$. Therefore

$$
\mathcal A_N=s^2\,d\phi,
\qquad
\mathcal F=\frac12\sin\theta\,d\theta\wedge d\phi.
$$

At $\theta=\pi/3$, $s^2=1/4$, so the integral for increasing $\phi$ is $2\pi/4=\pi/2$, and horizontal phase is $-\pi/2$. Reverse traversal gives $+\pi/2$. A single-valued periodic gauge factor changes the connection integral by $2\pi k$ for integer $k$; the phase modulo $2\pi$ is unchanged. The geometric contribution is distinct from dynamical phase.

## 4. Counterexample {#solutions2-4-counterexample}

From $W_\nu=\widetilde R\partial_\nu R$, the derivative of the inverse gives

$$
\partial_\mu W_\nu
=-W_\mu W_\nu+\widetilde R\partial_\mu\partial_\nu R.
$$

Subtracting its reversed-index form gives $-[W_\mu,W_\nu]$, so the full curvature vanishes for a $C^2$ local rotor and commuting coordinate derivatives. The fixed-axis projection $\Pi$ returns the coefficient of $Ie_3$. Although $\Pi(Ie_1)=\Pi(Ie_2)=0$,

$$
[Ie_1,Ie_2]=-2Ie_3,
\qquad
\Pi([Ie_1,Ie_2])=-2.
$$

Projection is not a Lie-algebra homomorphism. It gives

$$
\partial_\mu\mathcal A_\nu-\partial_\nu\mathcal A_\mu
=-\Pi([W_\mu,W_\nu]),
$$

which may be nonzero. For the north section, $\mathcal F_{\theta\phi}=(\sin\theta)/2$, establishing an actual curved phase connection from a flat rotor connection. This is on ray space; no physical spacetime curvature has been asserted.

## 5. Assumption check {#solutions2-5-assumption-check}

The gauge factor $e^{-i\phi}$ has local phase derivative $-d\phi$. Thus

$$
\mathcal A_S=\mathcal A_N-d\phi
=-\cos^2(\theta/2)\,d\phi,
$$

giving the same curvature on the overlap. The flux is $2\pi$; a globally smooth normalized section would yield one globally defined connection with exact curvature and zero flux by Stokes, an impossibility. Each patch remains smooth on its declared domain, and the curvature is global. At antipodal Bloch directions the overlap is zero, so the Bargmann product vanishes and no argument can be assigned. The shortest arc is also not unique. A phase formula requiring nonzero overlaps cannot be extended to that case by assigning an arbitrary value.

## 6. Transfer {#solutions2-6-transfer}

Since $\partial_\mu P=(\partial_\mu\mathbf n)/2$, multiply and take the trace to obtain

$$
\begin{aligned}
Q_{\mu\nu}
&=\frac14\,\partial_\mu\mathbf n\cdot\partial_\nu\mathbf n\\
&\quad+\frac{i}{4}\,
\mathbf n\cdot(\partial_\mu\mathbf n\times\partial_\nu\mathbf n).
\end{aligned}
$$

Normalization makes both derivatives tangent to the sphere. Therefore

$$
\begin{aligned}
\bigl[\mathbf n\cdot
(\partial_u\mathbf n\times\partial_v\mathbf n)\bigr]^2
&=|\partial_u\mathbf n|^2|\partial_v\mathbf n|^2\\
&\quad-(\partial_u\mathbf n\cdot\partial_v\mathbf n)^2.
\end{aligned}
$$

Since $g=\Re Q$ and $\mathcal F=2\Im Q$,

$$
\mathcal F_{uv}^2=4\det g.
$$

The coordinate change $\theta=u,\phi=v/2$ gives

$$
|\partial_u\mathbf n|=1,\qquad
|\partial_v\mathbf n|=\frac{|\sin u|}{2},\qquad
\partial_u\mathbf n\cdot\partial_v\mathbf n=0,
$$

and oriented area $(\sin u)/2$. Thus

$$
g_{uu}=\frac14,\qquad
g_{vv}=\frac{\sin^2u}{16},\qquad
g_{uv}=0,\qquad
\mathcal F_{uv}=\frac{\sin u}{4}.
$$

Then $4\det g=\sin^2u/16=\mathcal F_{uv}^2$. For $\phi=-v/2$, the $v$ tangent reverses relative orientation, giving the same metric and opposite curvature. At a coordinate pole, the $v$ derivative vanishes: the pulled-back metric determinant and curvature component both vanish. This is coordinate degeneracy, not disappearance of the sphere's intrinsic curvature. The equality is a special feature of pure qubits; it is not a claim that probabilities fix orientation.


# Worked solutions: chapter 3 {#solutions3}

These solutions use the signed charge $q$, SI units, and the column-spinor action of $\mathrm{Cl}(3,0)$ specified in [chapter 3](#ch3). The potentials are smooth and real. Differential identities are first understood on a common smooth test-function domain; the transverse Gaussian below belongs to the natural whole-plane magnetic operator domain.

## 1. Prediction: charge, spin, and the lowest energies {#solutions3-1-prediction-charge-spin-and-the-lowest-energies}

For $B>0$, a $\sigma_3$ eigenstate with eigenvalue $\eta$ has

$$
E_{\rm spin}=-\frac{q\hbar B}{2m}\eta.
$$

A positive charge has lower energy for $\eta=+1$, with spin parallel to the field. A negative charge has lower energy for $\eta=-1$, with spin antiparallel to the field. In both cases the magnetic moment aligns with the field in the lower-energy state.

At fixed orbital state the separation is

$$
\left|E_{\rm spin}(+1)-E_{\rm spin}(-1)\right|
=\frac{e\hbar B}{m}=\hbar\omega_c.
$$

For either charge sign, the favored transverse ladder is $n\hbar\omega_c$, and the other is $(n+1)\hbar\omega_c$. The lowest two distinct transverse energies are $0$ and $\hbar\omega_c$. The first excited energy occurs both at $n=1,\eta=s$ and at $n=0,\eta=-s$, in addition to each level's orbital-center degeneracy.

At the transverse ground level,

$$
E_{\rm orbital}=\frac12\hbar\omega_c,\qquad
E_{\rm spin}=-\frac12\hbar\omega_c.
$$

Their sum vanishes while the orbital kinetic energy remains positive. Since $[\pi_x,\pi_y]=iq\hbar B\ne0$, a nonzero state cannot have both momenta sharply equal to zero: applying their commutator to such a state would give both zero and $iq\hbar B\psi$.

## 2. Derivation: keep the product rule and the order {#solutions3-2-derivation-keep-the-product-rule-and-the-order}

For any smooth $f$,

$$
\begin{aligned}
[p_i,A_j]f
&=-i\hbar\left[(\partial_iA_j)f+A_j\partial_i f\right]
  +i\hbar A_j\partial_i f\\
&=-i\hbar(\partial_iA_j)f.
\end{aligned}
$$

Expanding the kinetic-momentum commutator gives

$$
\begin{aligned}
[\pi_i,\pi_j]
&=[p_i,p_j]-q[p_i,A_j]-q[A_i,p_j]+q^2[A_i,A_j]\\
&=iq\hbar(\partial_iA_j-\partial_jA_i)
=iq\hbar\epsilon_{ijk}B_k.
\end{aligned}
$$

The first and last commutators vanish because coordinate derivatives commute and the potentials multiply by ordinary functions. The middle terms do not vanish.

For one component of the spinor,

$$
\begin{aligned}
\pi_i^2 f
&=(-i\hbar\partial_i-qA_i)(-i\hbar\partial_i f-qA_i f)\\
&=-\hbar^2\partial_i^2 f+iq\hbar(\partial_iA_i)f
+2iq\hbar A_i\partial_i f+q^2 A_i^2f.
\end{aligned}
$$

Summing over $i$ gives the full $\pi^2 f$ in section 3.2. This operator is spin independent but still has derivatives and position-dependent coefficients.

Pair the off-diagonal terms in the Clifford square:

$$
K^2=\sum_i\pi_i^2+
\sum_{i<j}e_i e_j(\pi_i\pi_j-\pi_j\pi_i).
$$

The contributions are

$$
\begin{aligned}
e_1e_2[\pi_1,\pi_2]&=(Ie_3)(Iq\hbar B_3)=-q\hbar B_3e_3,\\
e_2e_3[\pi_2,\pi_3]&=(Ie_1)(Iq\hbar B_1)=-q\hbar B_1e_1,\\
e_1e_3[\pi_1,\pi_3]&=(-Ie_2)(-Iq\hbar B_2)=-q\hbar B_2e_2.
\end{aligned}
$$

Hence $K^2=\pi^2-q\hbar\mathbf B$.

Replacing $\pi_i\pi_j$ by $\pi_j\pi_i$ would be invalid. In cross-product notation, declaring $\boldsymbol\pi\times\boldsymbol\pi=0$ makes the same mistake. Another wrong route is making $[p_i,A_j]=0$ by omitting the derivative of $A_j$.

## 3. Translation and gauge covariance {#solutions3-3-translation-and-gauge-covariance}

Write

$$
U=e^{iq\chi/\hbar},\qquad
A_i'=A_i+\partial_i\chi,\qquad
\Phi'=\Phi-\partial_t\chi,\qquad
\psi'=U\psi.
$$

Since $\partial_iU=(iq/\hbar)(\partial_i\chi)U$,

$$
\begin{aligned}
\pi_i'(U\psi)
&=-i\hbar(\partial_iU)\psi-i\hbar U\partial_i\psi
-q(A_i+\partial_i\chi)U\psi\\
&=U(-i\hbar\partial_i-qA_i)\psi
=U\pi_i\psi.
\end{aligned}
$$

For the temporal energy operator,

$$
\begin{aligned}
D_t'(U\psi)
&=i\hbar(\partial_tU)\psi+i\hbar U\partial_t\psi
-q(\Phi-\partial_t\chi)U\psi\\
&=U(i\hbar\partial_t-q\Phi)\psi
=UD_t\psi.
\end{aligned}
$$

Here $i\hbar\partial_tU=-q(\partial_t\chi)U$, so the gauge terms cancel with the stated signs.

The Pauli matrices commute with the scalar phase, so $K'(U\psi)=UK\psi$. Apply this identity again to $K\psi$:

$$
K'^2(U\psi)=UK^2\psi,\qquad
\left(D_t'-\frac{K'^2}{2m}\right)\psi'
=U\left(D_t-\frac{K^2}{2m}\right)\psi.
$$

The transformed Pauli equation is satisfied whenever the original one is. The phase need not be spatially or temporally constant.

Starting from $\mathbf A=0,\Phi=0$ produces
$\mathbf A'=\nabla\chi,\Phi'=-\partial_t\chi$, with both fields zero. The transformed wavefunction gives the same probability density and covariantly transformed mechanical observables.

By contrast, $\mathbf B=0$ alone allows $\mathbf E\ne0$. For example $\mathbf A=0,\Phi=-E_0x$ gives a uniform electric field. Even when both fields vanish locally, a global phase transformation must respect topology and boundary conditions. The calculation proves no general claim that every curl-free potential can be removed everywhere.

## 4. Transfer: a normalized transverse zero mode {#solutions3-4-transfer-a-normalized-transverse-zero-mode}

Put $\ell=\ell_B$, so $qB=s\hbar/\ell^2$, with $s=\pm1$. For

$$
f=C\exp\left[-\frac{x^2+y^2}{4\ell^2}\right],
$$

normalization on the plane requires

$$
1=|C|^2\int_0^{2\pi}d\theta\int_0^\infty
r e^{-r^2/(2\ell^2)}\,dr=|C|^2\,2\pi\ell^2.
$$

Choose the irrelevant overall phase so $C=1/\sqrt{2\pi\ell^2}$.
In the symmetric gauge,

$$
\pi_x=-i\hbar\partial_x+\frac{qB}{2}y,\qquad
\pi_y=-i\hbar\partial_y-\frac{qB}{2}x.
$$

Since $\partial_x f=-x f/(2\ell^2)$ and likewise for $y$,

$$
\pi_x f=\frac{\hbar}{2\ell^2}(ix+sy)f,\qquad
\pi_y f=\frac{\hbar}{2\ell^2}(iy-sx)f.
$$

Their required combination vanishes:

$$
(\pi_x+is\pi_y)f
=\frac{\hbar}{2\ell^2}
\bigl[ix+sy+is(iy-sx)\bigr]f=0.
$$

Therefore $a f=0$. The transverse first-order matrix is

$$
K_\perp=\sigma_x\pi_x+\sigma_y\pi_y
=\begin{pmatrix}0&\pi_x-i\pi_y\\\pi_x+i\pi_y&0\end{pmatrix}.
$$

If $s=+1$, take $\chi_s=(1,0)^T$; its only possible output is the lower component $(\pi_x+i\pi_y)f=0$. If $s=-1$, take $\chi_s=(0,1)^T$; its only possible output is the upper component $(\pi_x-i\pi_y)f=0$. In either case $K_\perp(f\chi_s)=0$.

The ladder identity gives

$$
(\pi_x^2+\pi_y^2)f
=2\hbar|qB|\left(a^\dagger a+\frac12\right)f
=\hbar|qB|f.
$$

The orbital energy is $\hbar|qB|/(2m)=\hbar\omega_c/2$.
The spin interaction is its negative, since $qB\,s=|qB|$.

The same planar wavefunction extended constantly in $z$ has infinite norm on $\mathbb R^3$. Instead take a normalized smooth longitudinal packet $g(z)$. Then

$$
\psi(\mathbf x)=f(x,y)\chi_s g(z),\qquad
\langle H_{\rm P}\rangle
=\frac{\hbar^2}{2m}\int_{\mathbb R}|g'(z)|^2\,dz.
$$

This is positive for every normalized $g$ in the kinetic-energy form domain: zero derivative would make it constant, and no nonzero constant lies in $L^2(\mathbb R)$. Broadening a fixed normalized packet makes its energy arbitrarily small. More generally the transverse Hamiltonian and $p_z^2/(2m)$ are separately nonnegative, so any full zero-energy eigenstate would have to satisfy $\partial_z\psi=0$ and could not be normalized on all of $\mathbb R^3$. The spectral infimum is zero without a normalizable three-dimensional zero eigenstate. Transverse zero energy and a three-dimensional bound state are different statements.

## 5. Assumption check: factorization and the low-energy limit {#solutions3-5-assumption-check-factorization-and-the-low-energy-limit}

Every Hermitian two-by-two matrix can be written
$\beta=b_0 1_2+b_j\sigma_j$, with real coefficients. Thus

$$
\{\beta,\sigma_i\}=2b_0\sigma_i+2b_i1_2.
$$

Linear independence forces $b_0=b_1=b_2=b_3=0$ if all three anticommutators vanish. This contradicts $\beta^2=1$.

Why is choosing the three Pauli matrices general enough? For any two-by-two Hermitian triple obeying the spatial Clifford relations, each $\alpha_i$ is conjugated to $-\alpha_i$ by another generator. Its trace is therefore zero. Write $\alpha_i=\mathbf a_i\cdot\boldsymbol\sigma$; their anticommutators require $\mathbf a_i\cdot\mathbf a_j=\delta_{ij}$. These three vectors span all traceless Hermitian matrices. Anticommutation with this whole span is the same obstruction just proved. This excludes the stated massive, three-dimensional, Hermitian linear ansatz in two components, not every two-component relativistic model in every dimension.

For the four-by-four matrices in the chapter, block multiplication gives

$$
\alpha_i\alpha_j=
\begin{pmatrix}\sigma_i\sigma_j&0\\0&\sigma_i\sigma_j\end{pmatrix},
\qquad
\alpha_i\beta=-\beta\alpha_i,\qquad
\beta^2=1_4.
$$

Therefore

$$
\begin{aligned}
H_{\rm D,0}^2
&=c^2\sum_i p_i^2
+c^2\sum_{i<j}\{\alpha_i,\alpha_j\}p_i p_j\\
&\quad+mc^3\sum_i\{\alpha_i,\beta\}p_i+m^2c^4\\
&=(c^2p^2+m^2c^4)1_4.
\end{aligned}
$$

The free momenta commute; this is where their order could be interchanged.
After minimal coupling and removing the rest-energy phase, the exact equations are

$$
D_tu=cKw,\qquad (2mc^2+D_t)w=cKu.
$$

Neglecting $D_tw$ compared with $2mc^2w$ at leading order gives
$w\simeq Ku/(2mc)$. Substitution, without commuting $K$ through a position-dependent quantity, gives

$$
D_tu\simeq\frac{K^2u}{2m}
=\left(\frac{\pi^2}{2m}
-\frac{q\hbar}{2m}\boldsymbol\sigma\cdot\mathbf B\right)u.
$$

Adding $q\Phi u$ produces the Pauli Hamiltonian. The approximation needs small kinetic couplings and residual covariant derivatives on the relevant positive-energy states. It is not justified merely by a gauge choice making a displayed potential small, and is not uniform over arbitrarily high momenta. Higher-order terms require the normalization correction as well as operator ordering.

Finally, every

$$
H_g=\frac{\pi^2}{2m}+q\Phi-g\frac{q}{2m}\mathbf S\cdot\mathbf B
$$

has the same free limit and is rotation covariant and electromagnetically gauge covariant. For nonzero $q$, these facts cannot distinguish $g=0,2$, or another value. The minimally coupled Dirac parent supplies the dynamical input selecting $g=2$ at this order. For $q=0$, the charge-based definition does not determine $g$. The Born rule and spin representation were assumed throughout.

## 6. Counterexample and extension: a square need not be an equivalent equation {#solutions3-6-counterexample-and-extension-a-square-need-not-be-an-equivalent-equation}

### A first-order constraint lost on squaring {#solutions3-a-first-order-constraint-lost-on-squaring}

Take a free periodic box of volume $V$ so a constant spatial wavefunction is normalizable. Let

$$
v_-=\begin{pmatrix}0\\0\\1\\0\end{pmatrix},
\qquad \beta v_-=-v_-,
\qquad
\Psi(t,\mathbf x)=V^{-1/2}e^{-imc^2t/\hbar}v_-.
$$

It has zero spatial momentum and satisfies

$$
\bigl[(i\hbar\partial_t)^2-m^2c^4\bigr]\Psi=0.
$$

But

$$
(i\hbar\partial_t-\beta mc^2)\Psi
=(mc^2+mc^2)\Psi=2mc^2\Psi\ne0.
$$

The negative-$\beta$ eigenspinor requires $e^{+imc^2t/\hbar}$ in the first-order free equation. Squaring lost the relation between the time dependence and the internal component. This enlarged solution set is a mathematical fact, independent of the subsequent physical interpretation of the negative-energy sector.

### The electric commutator {#solutions3-the-electric-commutator}

Acting on a smooth test component,

$$
\begin{aligned}
[D_t,\pi_i]
&=[i\hbar\partial_t,-qA_i]+[-q\Phi,-i\hbar\partial_i]\\
&=-iq\hbar\partial_t A_i-iq\hbar\partial_i\Phi
=iq\hbar E_i.
\end{aligned}
$$

The other commutators vanish because ordinary coordinate derivatives commute and multiplication by the potentials commutes.

The block algebra gives

$$
K_{\rm D}^2
=c^2\left(\pi^2-q\hbar\boldsymbol\Sigma\cdot\mathbf B\right)+m^2c^4,
\qquad
[D_t,K_{\rm D}]
=iq\hbar c\,\boldsymbol\alpha\cdot\mathbf E.
$$

Preserve the factor order:

$$
\begin{aligned}
(D_t+K_{\rm D})(D_t-K_{\rm D})
&=D_t^2-D_tK_{\rm D}+K_{\rm D}D_t-K_{\rm D}^2\\
&=D_t^2-K_{\rm D}^2-[D_t,K_{\rm D}].
\end{aligned}
$$

Any solution of the first-order Dirac equation therefore satisfies

$$
\left[
D_t^2-c^2\pi^2-m^2c^4
+q\hbar c^2\boldsymbol\Sigma\cdot\mathbf B
-iq\hbar c\boldsymbol\alpha\cdot\mathbf E
\right]\Psi=0.
$$

The multiplication order fixes the minus sign of the electric term. Reversing the two first-order factors is a different operator calculation.

There are two errors in calling this an automatically equivalent scalar wave equation. Dropping commutators discards the actual magnetic and electric matrix terms. Even the correct squared equation admits solutions excluded by the original first-order constraint.

For an explicitly time-dependent Hamiltonian, the product rule also gives

$$
\begin{aligned}
(i\hbar\partial_t)^2\Psi
&=i\hbar\partial_t(H_{\rm D}\Psi)\\
&=i\hbar(\partial_tH_{\rm D})\Psi
+H_{\rm D}(i\hbar\partial_t\Psi)\\
&=\left[i\hbar(\partial_tH_{\rm D})+H_{\rm D}^2\right]\Psi.
\end{aligned}
$$

The electric term in the covariant equation is not an imaginary energy assigned to the particle. It belongs to a second-order differential consequence of a Hermitian first-order dynamics, with its inherited constraints.

[Return to chapter 3](#ch3).


# Worked solutions: chapter 4 {#solutions4}

Use $V_A=\langle(\delta A)^2\rangle$, $C_{AB}=\langle\{\delta A,\delta B\}\rangle/2$, and $M_{AB}=\langle[A,B]\rangle/(2i)$. The full gap is $\mathcal U_{AB}=V_AV_B-C_{AB}^2-M_{AB}^2$. All spin examples below first use dimensionless Pauli observables; the physical spin factors are restored explicitly.

## 1. Prediction: a zero expectation is not a zero commutator {#solutions4-1-prediction-a-zero-expectation-is-not-a-zero-commutator}

For $A=\sigma_x,B=\sigma_y$,

$$
V_A=1-r_x^2,\quad V_B=1-r_y^2,\quad
C_{AB}=-r_xr_y,\quad M_{AB}=r_z,
\quad \mathcal U_{AB}=1-|\mathbf r|^2.
$$

Thus:

| Bloch vector | $V_A=V_B$ | $C_{AB}$ | $M_{AB}$ | Gap | Purity |
|---|---|---|---|---|---|
| $(e_1+e_2)/\sqrt2$ | $1/2$ | $-1/2$ | $0$ | $0$ | $1$ |
| $(e_1+e_2)/2$ | $3/4$ | $-1/4$ | $0$ | $1/2$ | $3/4$ |
| $0$ | $1$ | $0$ | $0$ | $1$ | $1/2$ |

The variance products are $1/4,9/16,1$; the full lower bounds are $1/4,1/16,0$. Only the first preparation saturates the full relation. None saturates the commutator-only relation, because each standard-deviation product is positive while $|M_{AB}|=0$. Their variance sums are $1,3/2,2$, so only the first saturates the $x,y$ sum bound.

The operator commutator remains $2i\sigma_z$ in all three cases. Its expectation vanishes because the states have no $z$ polarization. For the first state, $A+B$ has a sharp value $\sqrt2$, so its zero variance requires the negative covariance $C_{AB}=-1/2$. That statement does not assign simultaneous values to the separate $x$ and $y$ measurements.

## 2. Derivation: the exact geometric gap {#solutions4-2-derivation-the-exact-geometric-gap}

The Clifford product and trace give

$$
AB=(\mathbf a\cdot\mathbf b)1
+i\boldsymbol\sigma\cdot(\mathbf a\times\mathbf b),
$$

$$
\langle A\rangle=\mathbf a\cdot\mathbf r,\qquad
\langle A^2\rangle=|\mathbf a|^2,
$$

and

$$
\langle\delta A\delta B\rangle
=\mathbf a\cdot\mathbf b
-(\mathbf a\cdot\mathbf r)(\mathbf b\cdot\mathbf r)
+i\mathbf r\cdot(\mathbf a\times\mathbf b).
$$

Taking real and imaginary parts yields the chapter's formulas for covariance and commutator expectation.

Put $x=\mathbf a\cdot\mathbf r$, $y=\mathbf b\cdot\mathbf r$, $d=\mathbf a\cdot\mathbf b$. Expansion gives

$$
V_AV_B-C_{AB}^2
=|\mathbf a|^2|\mathbf b|^2-d^2
-|\mathbf b|^2x^2-|\mathbf a|^2y^2+2dxy.
$$

To calculate the remaining triple product geometrically, first suppose $\mathbf a,\mathbf b$ are nonparallel and nonzero. Choose an orthonormal frame $u,v,w$ with

$$
\mathbf a=a_0u,\qquad
\mathbf b=b_\parallel u+b_\perp v,\qquad
\mathbf r=r_1u+r_2v+r_3w,\qquad w=u\times v.
$$

The matrix whose columns are these vectors in this frame is

$$
T=\begin{pmatrix}
a_0&b_\parallel&r_1\\
0&b_\perp&r_2\\
0&0&r_3
\end{pmatrix}.
$$

Its determinant is the scalar triple product $a_0b_\perp r_3$. Its Gram matrix is

$$
T^TT=
\begin{pmatrix}
|\mathbf a|^2&d&x\\
d&|\mathbf b|^2&y\\
x&y&|\mathbf r|^2
\end{pmatrix}.
$$

Since $\det(T^TT)=(\det T)^2=M_{AB}^2$, expanding the last determinant gives

$$
M_{AB}^2
=|\mathbf r|^2(|\mathbf a|^2|\mathbf b|^2-d^2)
-|\mathbf b|^2x^2-|\mathbf a|^2y^2+2dxy.
$$

Subtracting proves

$$
\boxed{\mathcal U_{AB}
=|\mathbf a\wedge\mathbf b|^2(1-|\mathbf r|^2).}
$$

For parallel vectors, the centered observables are proportional, so the Gram determinant and the area both vanish. A zero vector gives a zero centered observable and the same conclusion. This handles those cases without choosing an undefined measurement-plane frame.

For nonzero area, the physical Bloch-ball condition implies that the gap is zero exactly for a pure state. Its relation to purity is

$$
\mathcal U_{AB}
=2|\mathbf a\wedge\mathbf b|^2(1-\operatorname{tr}\rho^2).
$$

For $S_{\mathbf a}=(\hbar/2)A$, $S_{\mathbf b}=(\hbar/2)B$, each variance, covariance, and commutator quantity is multiplied by $\hbar^2/4$. Hence

$$
V_{S_{\mathbf a}}V_{S_{\mathbf b}}
-C_{S_{\mathbf a},S_{\mathbf b}}^2
-M_{S_{\mathbf a},S_{\mathbf b}}^2
=\frac{\hbar^4}{16}
|\mathbf a\wedge\mathbf b|^2(1-|\mathbf r|^2).
$$

The norm is the positive bivector coefficient norm, not the bivector's negative geometric square.

## 3. Translation: positivity, covariance, and equality {#solutions4-3-translation-positivity-covariance-and-equality}

Set $U=\delta A\sqrt\rho$, $V=\delta B\sqrt\rho$. Then

$$
\operatorname{tr}(U^\dagger U)=V_A,\qquad
\operatorname{tr}(V^\dagger V)=V_B,
$$

$$
\operatorname{tr}(U^\dagger V)
=\operatorname{tr}(\rho\,\delta A\delta B)=C_{AB}+iM_{AB}.
$$

For any complex $z_1,z_2$, the squared matrix norm of $z_1U+z_2V$ is nonnegative. It equals

$$
\begin{pmatrix}z_1^*&z_2^*\end{pmatrix}
G\begin{pmatrix}z_1\\z_2\end{pmatrix}.
$$

Thus $G$ is positive semidefinite and
$V_AV_B\ge C_{AB}^2+M_{AB}^2$.

Equality in Cauchy–Schwarz means that $U,V$ are linearly dependent. If $V_A>0$, writing $V=zU$ and taking the inner product with $U$ gives

$$
z=(C_{AB}+iM_{AB})/V_A.
$$

If $V_A=0$, then $U=0$, its inner product with $V$ is zero, and the determinant vanishes automatically. The case $V_B=0$ is analogous. For both variances to vanish, the support of $\rho$ must lie in the intersection of the eigenspaces $A=\langle A\rangle$ and $B=\langle B\rangle$.

The commutator-only bound is saturated precisely when the full relation is saturated and $C_{AB}=0$, since the omitted term is nonnegative.

For a pure qubit, $\langle\psi|\delta A|\psi\rangle=\langle\psi|\delta B|\psi\rangle=0$. Both fluctuation vectors lie in the one-dimensional complex orthogonal complement of $|\psi\rangle$. This proves their dependence, including when one is zero.

For equal-unit observables, expanding the centered sum gives

$$
V_{A+B}=V_A+V_B+\langle\delta A\delta B+\delta B\delta A\rangle
=V_A+V_B+2C_{AB}.
$$

The three variances can be estimated on separate subsets of identically prepared copies. For Pauli observables, measuring $A+B\ne0$ means measuring along $(\mathbf a+\mathbf b)/|\mathbf a+\mathbf b|$ and multiplying outcomes by $|\mathbf a+\mathbf b|$. If the sum is zero, its variance is zero directly.

This experiment concerns preparation statistics. No joint sharp measurement of $A,B$ or disturbance model has been assumed. Saturation is also state dependent: for $x,y$, pure $+x$, diagonal equatorial, and $+z$ states all saturate the full relation while their variance products are $0,1/4,1$.

## 4. Assumption check: a lower bound on the sum {#solutions4-4-assumption-check-a-lower-bound-on-the-sum}

For unit vectors, let $S=\mathbf a\mathbf a^T+\mathbf b\mathbf b^T$ and $d=\mathbf a\cdot\mathbf b$. Direct multiplication gives

$$
S(\mathbf a+\mathbf b)=(1+d)(\mathbf a+\mathbf b),
$$

$$
S(\mathbf a-\mathbf b)=(1-d)(\mathbf a-\mathbf b).
$$

Any vector perpendicular to their plane has eigenvalue zero. The maximum eigenvalue is $1+|d|$. Therefore

$$
V_A+V_B=2-\mathbf r^TS\mathbf r
\ge2-(1+|d|)|\mathbf r|^2\ge1-|d|.
$$

For $d>0$, choose
$\mathbf r=(\mathbf a+\mathbf b)/\sqrt{2+2d}$.
Then both variances are $(1-d)/2$, attaining the lower bound.
For $d<0$, choose
$\mathbf r=(\mathbf a-\mathbf b)/\sqrt{2-2d}$.
Both variances are $(1+d)/2$, again attaining it.
For $d=0$, any unit vector in the measurement plane has
$(\mathbf a\cdot\mathbf r)^2+(\mathbf b\cdot\mathbf r)^2=1$, so the sum is one.
At $d=\pm1$, choose a shared spin eigenstate along $\mathbf a$; both variances vanish.

For $A=\sigma_x,B=\sigma_y$, the requested comparisons are:

| State | $V_A$ | $V_B$ | $C_{AB}$ | $M_{AB}$ | Gap | Purity |
|---|---|---|---|---|---|---|
| $+x$ | $0$ | $1$ | $0$ | $0$ | $0$ | $1$ |
| $+z$ | $1$ | $1$ | $0$ | $1$ | $0$ | $1$ |
| $1_2/2$ | $1$ | $1$ | $0$ | $0$ | $1$ | $1/2$ |

The $+x$ state saturates the sum bound. The $+z$ and maximally mixed states have identical two variances and covariance, yet different purity and commutator expectation. Thus two variances alone do not identify purity. Attainment proves that the sum bound cannot be increased; it does not prove that every variance pair satisfying the sum inequality is physically realizable.

## 5. Counterexample: a pure state with a positive gap {#solutions4-5-counterexample-a-pure-state-with-a-positive-gap}

Take $Q=\xi$, $P=-i\partial_\xi$, and

$$
\psi_1(\xi)=\sqrt2\,\pi^{-1/4}\xi e^{-\xi^2/2}.
$$

The Gaussian moments

$$
\int_{\mathbb R}e^{-\xi^2}d\xi=\sqrt\pi,\quad
\int_{\mathbb R}\xi^2e^{-\xi^2}d\xi=\frac{\sqrt\pi}{2},\quad
\int_{\mathbb R}\xi^4e^{-\xi^2}d\xi=\frac{3\sqrt\pi}{4}
$$

give $\int|\psi_1|^2d\xi=1$. Parity gives $\langle Q\rangle=0$.
Also $\langle P\rangle=-i\int\psi_1\psi_1'd\xi=0$ by the vanishing boundary term.

The coordinate second moment is

$$
\langle Q^2\rangle
=\frac{2}{\sqrt\pi}\int\xi^4e^{-\xi^2}d\xi=\frac32.
$$

Since

$$
P\psi_1=-i\sqrt2\,\pi^{-1/4}(1-\xi^2)e^{-\xi^2/2},
$$

integration by parts, or the norm of $P\psi_1$, gives

$$
\langle P^2\rangle
=\frac{2}{\sqrt\pi}\int(1-2\xi^2+\xi^4)e^{-\xi^2}d\xi
=\frac32.
$$

The ordered cross moment is

$$
\langle QP\rangle
=-\frac{i}{2}\int \xi\,\partial_\xi(\psi_1^2)d\xi
=\frac{i}{2}.
$$

Thus $C_{QP}=0$, $M_{QP}=1/2$, and

$$
\mathcal U_{QP}=\frac32\frac32-\frac14=2.
$$

The state has purity one but does not saturate. Its fluctuation vectors occupy an orthogonal complement of dimension greater than one, so orthogonality to $|\psi_1\rangle$ no longer forces their linear dependence.

With $x=\sqrt{\hbar/(m\omega)}Q$, $p=\sqrt{m\hbar\omega}P$,

$$
V_x=\frac{3\hbar}{2m\omega},\qquad
V_p=\frac{3m\hbar\omega}{2},\qquad
C_{xp}=0,\qquad M_{xp}=\frac{\hbar}{2}.
$$

The variance product is $9\hbar^2/4$ and the gap is $2\hbar^2$. The qubit mixedness formula cannot be applied to this infinite-dimensional system.

## 6. Transfer: magnetic uncertainty and the orbital energy floor {#solutions4-6-transfer-magnetic-uncertainty-and-the-orbital-energy-floor}

Use a transverse state on $\mathbb R^2$, and put
$\ell^2=\hbar/|qB|$, $s=\operatorname{sgn}(qB)$. The normalized density is

$$
|f|^2=\frac{1}{2\pi\ell^2}
e^{-(x^2+y^2)/(2\ell^2)}.
$$

Its coordinate moments are
$\langle x\rangle=\langle y\rangle=\langle xy\rangle=0$ and
$\langle x^2\rangle=\langle y^2\rangle=\ell^2$.
In symmetric gauge,

$$
\pi_x f=\frac{\hbar}{2\ell^2}(ix+sy)f,\qquad
\pi_y f=\frac{\hbar}{2\ell^2}(iy-sx)f.
$$

The means vanish by parity. Since the boundary terms vanish,

$$
\langle\pi_x^2\rangle=\|\pi_x f\|^2
=\frac{\hbar^2}{4\ell^4}\langle x^2+y^2\rangle
=\frac{\hbar^2}{2\ell^2}
=\frac{\hbar|qB|}{2}.
$$

The same expression holds for $\pi_y$. For the ordered cross moment,

$$
\begin{aligned}
\langle\pi_x\pi_y\rangle
&=(\pi_x f,\pi_y f)\\
&=\frac{\hbar^2}{4\ell^4}
\left\langle(-ix+sy)(iy-sx)\right\rangle\\
&=\frac{is\hbar^2}{4\ell^4}\langle x^2+y^2\rangle
=\frac{iq\hbar B}{2}.
\end{aligned}
$$

Hence the covariance is zero, $M_{\pi_x,\pi_y}=q\hbar B/2$, and the variance product exactly equals $M_{\pi_x,\pi_y}^2$. Equivalently $\pi_yf=is\pi_xf$, which is the equality condition with zero means.

For an arbitrary state in the common domain and uniform field,

$$
\begin{aligned}
2mE_{\rm orbital}
&=V_{\pi_x}+V_{\pi_y}
+\langle\pi_x\rangle^2+\langle\pi_y\rangle^2\\
&\ge2\sqrt{V_{\pi_x}V_{\pi_y}}
\ge\hbar|qB|.
\end{aligned}
$$

The Gaussian attains this lower bound because it has zero means, equal variances, zero covariance, and uncertainty saturation.

Tensoring this orbital state with either spin orientation leaves these orbital moments unchanged. To cancel the orbital energy in the $g=2$ Pauli Hamiltonian, one must additionally choose $\sigma_z=s$. Its spin energy is $-q\hbar B s/(2m)=-\hbar|qB|/(2m)$. Momentum fluctuations do not vanish under that cancellation.

For nonuniform $B_z$, the operator identity gives

$$
\langle[\pi_x,\pi_y]\rangle=iq\hbar\langle B_z\rangle,
\qquad M_{\pi_x,\pi_y}=\frac{q\hbar}{2}\langle B_z\rangle.
$$

The squared commutator contribution is therefore $q^2\hbar^2\langle B_z\rangle^2/4$. It cannot be replaced by an average of $B_z^2$, an average of $|B_z|$, or a value at a selected point.

[Return to chapter 4](#ch4).


# Chapter 5 — worked solutions {#solutions5}

These solutions use the [chapter's definitions](#ch5) and the shared [conventions](#conventions). The identity operator is written $1$; $I$ is the GA pseudoscalar and $i$ its scalar complex image in the matrix representation.

## 1. Prediction: one orbit, several kinds of change {#solutions5-1-prediction-one-orbit-several-kinds-of-change}

For $H=h_0+\hbar\omega Z/2$, the scalar phase cancels from the density conjugation. In the $Z$ basis,

$$
U(t)=e^{-ih_0t/\hbar}
\begin{pmatrix}
e^{-i\omega t/2}&0\\0&e^{i\omega t/2}
\end{pmatrix},
\qquad
\rho_0=\frac12\begin{pmatrix}1&\eta\\\eta&1\end{pmatrix}.
$$

Therefore

$$
\rho(t)=\frac12
\begin{pmatrix}
1&\eta e^{-i\omega t}\\
\eta e^{i\omega t}&1
\end{pmatrix}
=\frac12[1+\eta(\cos\omega t\,X+\sin\omega t\,Y)].
$$

The plus-$x$ projector is $P_{+x}=(1+X)/2$, so
$$
p_{+x}=\operatorname{tr}(\rho P_{+x})
=\frac{1+\eta\cos\omega t}{2}.
$$

| Time | $\mathbf r(t)$ | $p_{+x}(t)$ |
|---|---|---|
| $0$ | $\eta e_1$ | $(1+\eta)/2$ |
| $\pi/(2\omega)$ | $\eta e_2$ | $1/2$ |
| $\pi/\omega$ | $-\eta e_1$ | $(1-\eta)/2$ |
| $2\pi/\omega$ | $\eta e_1$ | $(1+\eta)/2$ |

The eigenvalues are $(1\pm\eta)/2$, independent of time. Consequently
$\operatorname{tr}\rho^2=(1+\eta^2)/2$.
Because $\langle Z\rangle=0$,
$$
\langle H\rangle=h_0,\qquad
\langle H^2\rangle=h_0^2+\frac{\hbar^2\omega^2}{4},
\qquad
(\Delta H)^2=\frac{\hbar^2\omega^2}{4}.
$$

Let $c=\cos\omega t,s=\sin\omega t$. The chapter 4 formulas give
$$
V_X=1-\eta^2c^2,\quad V_Y=1-\eta^2s^2,
\quad C_{XY}=-\eta^2cs,\quad M_{XY}=\langle Z\rangle=0.
$$
Thus
$$
\begin{aligned}
\mathcal U_{XY}
&=(1-\eta^2c^2)(1-\eta^2s^2)-\eta^4c^2s^2\\
&=1-\eta^2(c^2+s^2)=1-\eta^2.
\end{aligned}
$$

The squared displacement is
$$
|\mathbf r(t)-\mathbf r_0|^2
=\eta^2[(c-1)^2+s^2]
=4\eta^2\sin^2(\omega t/2).
$$
Chapter 1 therefore gives
$$
D(\rho_0,\rho(t))=\eta|\sin(\omega t/2)|.
$$
At half a turn the distance is $\eta$. For $0\le\eta<1$, both eigenvalues are positive, so the two mixed states have overlapping full supports and cannot be orthogonal. At $\eta=1$, their supports are the orthogonal rays $+x,-x$, and $D=1$.

The energy probabilities do not change: the diagonal entries stay $1/2$. The transverse coherence changes its phase, and its magnitude $\eta/2$ determines the oscillation contrast.

## 2. Derivation: the generator and the rotation plane {#solutions5-2-derivation-the-generator-and-the-rotation-plane}

Write $K=\dot U U^\dagger$. Differentiation of $UU^\dagger=1$ gives $K^\dagger=U\dot U^\dagger=-K$. Hence
$$
H^\dagger=(i\hbar K)^\dagger=-i\hbar K^\dagger=H.
$$
Right multiplication by $U$ yields $\dot U=-iHU/\hbar$, and its adjoint is $\dot U^\dagger=iU^\dagger H/\hbar$. Substitution into the product derivative gives
$$
\dot\rho
=\dot U\rho_0U^\dagger+U\rho_0\dot U^\dagger
=-\frac{i}{\hbar}(H\rho-\rho H).
$$

For $H=h_0+\hbar\boldsymbol\Omega\cdot\boldsymbol\sigma/2$, set
$\dot\phi_0=h_0/\hbar$ and $U=e^{-i\phi_0}R$. The scalar terms cancel from $i\hbar\dot U=HU$, leaving
$$
\dot R=-\frac{i}{2}(\boldsymbol\Omega\cdot\boldsymbol\sigma)R
\ \longleftrightarrow\
-\frac12 I\boldsymbol\Omega R.
$$
The bivector has reverse $-I\boldsymbol\Omega$, so the derivative of $\widetilde R R$ is zero. Starting with $R(0)=1$, it stays a unit rotor.

Then
$$
\begin{aligned}
\dot{\mathbf r}
&=\dot R\mathbf r_0\widetilde R
+R\mathbf r_0\dot{\widetilde R}\\
&=-\frac I2(\boldsymbol\Omega\mathbf r-\mathbf r\boldsymbol\Omega)\\
&=-I(\boldsymbol\Omega\wedge\mathbf r)
=-I^2(\boldsymbol\Omega\times\mathbf r)
=\boldsymbol\Omega\times\mathbf r.
\end{aligned}
$$
Its scalar product with $\mathbf r$ vanishes, proving length conservation. The factor $1/2$ in the rotor generator becomes a full angular velocity after the two sides of the sandwich are differentiated.

The phase $e^{-i\phi_0}$ shifts both ket amplitudes equally. In the even-state convention,
$$
S_\psi(t)=R(t)S_\psi(0)e^{-I e_3\phi_0}.
$$
Because $e_3|+z\rangle=|+z\rangle$, the rightmost factor produces the required scalar phase. The three-dimensional rotor $R$ and the generally non-even central factor $e^{-I\phi_0}$ play different roles.

Differentiable unitary dynamics was assumed at the start. The derivation identifies its Hermitian generator; it does not derive the state postulate, Born rule, isolation assumption, or physical choice of $H$.

## 3. Translation: conservation and the two pictures {#solutions5-3-translation-conservation-and-the-two-pictures}

Differentiate the expectation and use trace cyclicity:
$$
\begin{aligned}
\frac{d}{dt}\langle A\rangle
&=\operatorname{tr}(\dot\rho A)+\operatorname{tr}(\rho\,\partial_t A)\\
&=-\frac{i}{\hbar}\operatorname{tr}[(H\rho-\rho H)A]
+\langle\partial_t A\rangle\\
&=\frac{i}{\hbar}\langle[H,A]\rangle
+\langle\partial_t A\rangle.
\end{aligned}
$$
For fixed $H,A$, a zero commutator makes every expectation constant. Conversely, constancy for every initial pure state implies that the Hermitian $i[H,A]$ has zero expectation in each of its eigenstates, so every eigenvalue is zero. Therefore $[H,A]=0$.

For the counterexample to an inference from only one state, take
$$
H=\frac{\hbar\omega}{2}Z,\quad \omega\ne0,
\qquad \rho=P_{+z}.
$$
The state is stationary and $\langle X\rangle=0$ at every time, even though
$[H,X]=i\hbar\omega Y\ne0$.
The zero expectation comes from the state, not from the commutator operator vanishing.

With $c_2=\cos(\omega t/2),s_2=\sin(\omega t/2)$,
$$
\begin{aligned}
X_H
&=(c_2+iZs_2)X(c_2-iZs_2)\\
&=(c_2^2-s_2^2)X-2c_2s_2Y\\
&=X\cos\omega t-Y\sin\omega t.
\end{aligned}
$$
Here $ZX=iY$, $XZ=-iY$, and $ZXZ=-X$. Its expectation in the anchor's fixed $\rho_0$ is $\eta\cos\omega t$, as in the Schrödinger calculation.

For a varying $\omega(t)$, all the $Z$-Hamiltonians commute. Let
$\Theta(t)=\int_0^t\omega(s)\,ds$. An initial $+z$ ket becomes
$$
|\psi(t)\rangle=e^{-i\Theta(t)/2}|+z\rangle.
$$
The density remains $P_{+z}$ and purity stays one. Its instantaneous energy and rate of change are
$$
\langle H(t)\rangle=\frac{\hbar\omega(t)}2,
\qquad
\frac{d}{dt}\langle H\rangle=\frac{\hbar\dot\omega(t)}2.
$$
This is $\langle\partial_t H\rangle$. Unitarity preserves the state spectrum, while the external change of the Hamiltonian changes its energy eigenvalue.

## 4. Counterexample: energy spread without density motion {#solutions5-4-counterexample-energy-spread-without-density-motion}

Put $B_\Omega=\boldsymbol\Omega\cdot\boldsymbol\sigma$ temporarily. Its square is $B_\Omega^2=|\boldsymbol\Omega|^2 1$, and its mean is $\boldsymbol\Omega\cdot\mathbf r$. The scalar shift $h_0$ cancels from the variance:
$$
(\Delta H)^2
=\frac{\hbar^2}{4}
\left[|\boldsymbol\Omega|^2-(\boldsymbol\Omega\cdot\mathbf r)^2\right].
$$
The cross-product norm gives
$$
|\dot{\mathbf r}|^2
=|\boldsymbol\Omega|^2|\mathbf r|^2
-(\boldsymbol\Omega\cdot\mathbf r)^2.
$$
Subtracting proves
$$
\frac{4(\Delta H)^2}{\hbar^2}
-|\dot{\mathbf r}|^2
=|\boldsymbol\Omega|^2(1-|\mathbf r|^2).
$$
No constant-$H$ assumption was used; this is an instantaneous identity.

For $\boldsymbol\Omega=\omega e_3$ and $\rho_\parallel=(1+\eta Z)/2$,
$$
\dot{\mathbf r}=0,\qquad
\langle H\rangle=h_0+\frac{\hbar\omega\eta}{2},\qquad
(\Delta H)^2=\frac{\hbar^2\omega^2}{4}(1-\eta^2).
$$
The mixture's two energy outcomes have probabilities $(1\pm\eta)/2$. They need not produce a changing density operator. At $\eta=0$, the maximally mixed state has the largest possible energy variance for this Hamiltonian, $\hbar^2\omega^2/4$, and still does not move.

Differentiability gives
$\mathbf r(t+\epsilon)-\mathbf r(t)=\epsilon\dot{\mathbf r}+o(\epsilon)$.
Using the exact qubit trace-distance formula,
$$
v_D=\lim_{\epsilon\downarrow0}
\frac{|\epsilon\dot{\mathbf r}+o(\epsilon)|}{2\epsilon}
=\frac{|\dot{\mathbf r}|}{2}.
$$
Since $|\mathbf r|\le1$, the variance identity yields
$v_D\le\Delta H/\hbar$.
For $\boldsymbol\Omega\ne0$, equality is equivalent to $|\mathbf r|=1$. This includes stationary pure eigenstates, for which both sides are zero. For $\boldsymbol\Omega=0$, $H=h_0(t)1$, and both sides vanish for every state.

The positive mixedness contribution is a property of $\rho$, not a reconstruction of its preparation. As chapter 1 showed, many ensembles can yield the same density; a subsystem of an entangled state can yield it as well. The identity does not distinguish those origins.

## 5. Assumption check: pure-state speed and target reachability {#solutions5-5-assumption-check-pure-state-speed-and-target-reachability}

Normalization makes $\langle\psi|\dot\psi\rangle$ purely imaginary. The part of the tangent parallel to $|\psi\rangle$ therefore changes only its phase. Schrödinger evolution gives
$$
(1-|\psi\rangle\langle\psi|)|\dot\psi\rangle
=-\frac{i}{\hbar}(H-\langle H\rangle)|\psi\rangle.
$$
Its squared norm is
$$
\langle\dot\psi|\dot\psi\rangle
-|\langle\psi|\dot\psi\rangle|^2
=\frac{\langle H^2\rangle-\langle H\rangle^2}{\hbar^2}.
$$
Thus the metric speed is $ds/dt=\Delta H/\hbar$, with the metric used in chapter 2.

For a qubit the Bloch sphere has metric radius $1/2$. If the Bloch endpoints are separated by angle $\gamma$, the shortest length is $\gamma/2$, and the overlap magnitude is $\cos(\gamma/2)$. The actual length is at least the shortest length, proving
$$
\arccos|\langle\psi_0|\psi_T\rangle|
\le\int_0^T\frac{\Delta H(t)}{\hbar}\,dt.
$$
With constant $H$, its first two moments and variance are constant. Orthogonal endpoints have distance $\pi/2$, giving $T_\perp\ge\pi\hbar/(2\Delta H)$ when $\Delta H>0$.

For the pure equatorial anchor,
$$
|\langle\psi_0|\psi_t\rangle|=|\cos(\omega t/2)|,
\qquad \Delta H=\frac{\hbar\omega}{2}.
$$
For $0\le t\le\pi/\omega$, the endpoint distance is $\omega t/2$, equal to the accumulated length. At $t=\pi/\omega$ the endpoints are orthogonal and the bound is attained. Longer traversal can add length without increasing endpoint distance.

For a general initial polar angle, the Bloch scalar product is
$$
\mathbf n_0\cdot\mathbf n(t)
=\cos^2\theta+\sin^2\theta\cos\omega t.
$$
The pure-state transition probability is half of one plus this product:
$$
p_{\rm surv}(t)
=1-\sin^2\theta\sin^2(\omega t/2).
$$
For $\theta=\pi/3$,
$$
\Delta H=\frac{\sqrt3\,\hbar\omega}{4},
\qquad
\min_t p_{\rm surv}=\frac14,
\qquad
T_\perp\ge\frac{2\pi}{\sqrt3\,\omega}
\quad\text{if orthogonalization were to occur}.
$$
The positive minimum proves that it never occurs for this fixed orbit. The speed bound constrains possible target-reaching times; it does not supply a reachable target. For $\theta=0,\pi$, energy variance is zero and the ray is stationary, so the quotient defining the bound is not used.

Finally, for a fixed observable,
$$
\left|\frac{d}{dt}\langle A\rangle\right|
=\frac{|\langle[H,A]\rangle|}{\hbar}
\le\frac{2\Delta H\,\Delta A}{\hbar}.
$$
When the left-hand side is nonzero, divide to obtain
$$
\tau_A=\frac{\Delta A}{|d\langle A\rangle/dt|},
\qquad
\tau_A\Delta H\ge\frac{\hbar}{2}.
$$
If the derivative is zero, this finite time-scale definition is unavailable. The bound itself still holds. It is a bound on a rate of change of an expectation, not a relation involving a newly assumed time observable.

## 6. Transfer: composition order and a magnetic realization {#solutions5-6-transfer-composition-order-and-a-magnetic-realization}

Using $ZX=iY$ and $XZ=-iY$,
$$
\begin{aligned}
U_zU_x
&=\frac12(1-iZ)(1-iX)
=\frac12[1-i(X+Y+Z)],\\
U_xU_z
&=\frac12(1-iX)(1-iZ)
=\frac12[1-i(X-Y+Z)].
\end{aligned}
$$
Their difference is $-iY$. The first action is the rightmost factor.

Applying them to $|+z\rangle=(1,0)^T$ gives
$$
U_zU_x|+z\rangle
=\frac12\binom{1-i}{1-i}
=e^{-i\pi/4}|+x\rangle,
$$
and
$$
U_xU_z|+z\rangle
=\frac12\binom{1-i}{-1-i}
=e^{-i\pi/4}\frac{|+z\rangle-i|-z\rangle}{\sqrt2}
=e^{-i\pi/4}|-y\rangle.
$$
The Bloch vectors are $e_1$ and $-e_2$. Thus $p_{+x}=1$ and $1/2$, respectively. Their different rays cannot be made identical by a phase convention.

If each pulse has angular area $\pi/2$, its integrated Hamiltonian is $\hbar\pi X/4$ or $\hbar\pi Z/4$. Adding them gives the same $\hbar\pi(X+Z)/4$ in either protocol. Ordinary integration loses the order retained by the propagator product.

For general qubit Hamiltonians at two times, the scalar terms commute and
$$
\begin{aligned}
[H(t),H(t')]
&=\frac{\hbar^2}{4}
[\boldsymbol\Omega(t)\cdot\boldsymbol\sigma,
\boldsymbol\Omega(t')\cdot\boldsymbol\sigma]\\
&=\frac{i\hbar^2}{2}
[\boldsymbol\Omega(t)\times\boldsymbol\Omega(t')]
\cdot\boldsymbol\sigma.
\end{aligned}
$$
If these cross products vanish for every pair of times, the Hamiltonians commute pairwise. Products of their exponentials can then be combined into the exponential of the sum, yielding the ordinary integrated exponential in the continuum limit. A fixed axis with arbitrary scalar amplitude, including sign changes, satisfies this condition. The condition is sufficient; accidental equalities at particular endpoints need not imply pairwise commutation.

In the prescribed uniform-field $g=2$ spin model,
$$
H_{\rm spin}
=-\frac{q\hbar}{2m}\mathbf B\cdot\boldsymbol\sigma
=\frac{\hbar}{2}\boldsymbol\Omega\cdot\boldsymbol\sigma,
$$
so $\boldsymbol\Omega=-q\mathbf B/m$. For an electron, $q=-e$ with $e>0$, and $\boldsymbol\Omega=+e\mathbf B/m$. A positive $z$-directed field therefore rotates an initial $+x$ Bloch vector toward $+y$ in these conventions.

Equivalently, $\langle\mathbf S\rangle=\hbar\mathbf r/2$ obeys
$$
\dot{\langle\mathbf S\rangle}
=-\frac qm\mathbf B\times\langle\mathbf S\rangle
=\frac qm\langle\mathbf S\rangle\times\mathbf B
=\langle\boldsymbol\mu\rangle\times\mathbf B.
$$
This uses $\boldsymbol\mu=q\mathbf S/m$, the chapter 3 Pauli choice. It assumes a prescribed field and a spin degree of freedom whose dynamics is not altered by coupling to unobserved orbital or environmental variables. Spatially dependent spin coupling can require a joint-state description, which is the subject of the next chapter.


# Solutions to chapter 6: combining systems {#solutions6}

These solutions use the assumptions and index conventions of [chapter 6](#ch6). In particular, the first ket index belongs to $A$, $Y|0\rangle=i|1\rangle$, and a joint density operator is positive with trace one. The composite system is $\mathbb C^2\otimes_{\mathbb C}\mathbb C^2$.

## 1. Prediction — follow the anchor {#solutions6-1-prediction-follow-the-anchor}

Local operators on different factors commute. Therefore
$K^2=(X_A)^2(Y_B)^2=1_4$, and its exponential is

$$
U=\exp(-i\theta K/2)
=\cos(\theta/2)1_4-i\sin(\theta/2)K.
$$

Since $X|0\rangle=|1\rangle$ and $Y|0\rangle=i|1\rangle$,
$K|00\rangle=i|11\rangle$. Put $c=\cos(\theta/2)$,
$s=\sin(\theta/2)$. The evolved state is

$$
|\psi_\theta\rangle=c|00\rangle+s|11\rangle,\qquad
\rho_{AB}=
\begin{pmatrix}
c^2&0&0&cs\\
0&0&0&0\\
0&0&0&0\\
cs&0&0&s^2
\end{pmatrix}.
$$

Both reductions are

$$
\rho_A=\rho_B=\begin{pmatrix}c^2&0\\0&s^2\end{pmatrix}
=\frac12(1_2+\cos\theta\,Z).
$$

Thus $\mathbf r=\mathbf s=\cos\theta\,e_z$.
The $XX$ expectation is $2cs=\sin\theta$.
Because $YY|00\rangle=-|11\rangle$ and
$YY|11\rangle=-|00\rangle$, its expectation is
$-2cs$. Both occupied basis states have $ZZ=+1$.
The $XY$ and $YX$ expectations vanish because the amplitudes are real; products with exactly one transverse and one $Z$ operator connect to the unoccupied $|01\rangle,|10\rangle$ sector. Therefore

$$
T=\operatorname{diag}(\sin\theta,-\sin\theta,1),\qquad
\Gamma=T-\mathbf r\mathbf s^T
=\operatorname{diag}(\sin\theta,-\sin\theta,\sin^2\theta).
$$

The state is a normalized rank-one projector, so
$\mathcal P_{AB}=1$. Locally,

$$
\mathcal P_A=\mathcal P_B=c^4+s^4
=\frac{1+\cos^2\theta}{2},\qquad
\mathcal C=2|cs|=|\sin\theta|.
$$

At $\theta=0$ the state is $|00\rangle$, with local vector $+e_z$, local purity $1$, and zero concurrence. At $\theta=\pi/2$ it is $|\Phi^+\rangle$, with zero local vectors, local purity $1/2$, and concurrence $1$. At $\theta=\pi$ it is $|11\rangle$, with local vector $-e_z$, local purity $1$, and zero concurrence.

Finally,

$$
|\mathbf r|^2+|\mathbf s|^2+\|T\|_F^2
=2\cos^2\theta+1+2\sin^2\theta=3.
$$

This identity concerns the full joint purity. The local purities need not be conserved by a joint interaction.

## 2. Derivation — separate the algebra sectors {#solutions6-2-derivation-separate-the-algebra-sectors}

Tensor multiplication gives

$$
(\sigma_i\otimes1)(1\otimes\sigma_j)
=\sigma_i\otimes\sigma_j
=(1\otimes\sigma_j)(\sigma_i\otimes1).
$$

Within each factor,
$\sigma_i\sigma_j=\delta_{ij}1+i\epsilon_{ijk}\sigma_k$.
Consequently the local pseudoscalars both equal $i1_4$ in the complex tensor representation.

For the optional unrestricted real tensor product, set
$Q=I_AI_B$. The two pseudoscalars commute, square to $-1$, and are central, so $Q^2=1$. Hence

$$
E^2=\frac{1-2Q+Q^2}{4}=E.
$$

Also

$$
I_AE=\frac{I_A+I_B}{2}=I_BE,\qquad
(I_AE)^2=I_A^2E^2=-E.
$$

The common $i$ representation selects $Q=-1_4$, so $E=1_4$ there.

Set $\sigma_0=1_2$ and
$B_{\mu\nu}=\sigma_\mu\otimes\sigma_\nu$, with
$\mu,\nu=0,1,2,3$. Then

$$
\operatorname{tr}(B_{\mu\nu}B_{\alpha\beta})
=4\delta_{\mu\alpha}\delta_{\nu\beta}.
$$

Writing
$\rho=\frac14\sum_{\mu\nu}c_{\mu\nu}B_{\mu\nu}$
therefore gives $c_{\mu\nu}=\operatorname{tr}(\rho B_{\mu\nu})$,
where $c_{00}=1$, $c_{i0}=r_i$, $c_{0j}=s_j$, and $c_{ij}=T_{ij}$.
The local projector product is

$$
P_{\alpha\mathbf a}\otimes P_{\beta\mathbf b}
=\frac14\left[
1+\alpha a_i e_i^A+\beta b_j e_j^B
+\alpha\beta a_i b_j e_i^Ae_j^B
\right],
$$

with repeated spatial indices summed. Taking its expectation yields

$$
p_{\alpha\beta}
=\frac14(1+\alpha\mathbf a\cdot\mathbf r
+\beta\mathbf b\cdot\mathbf s
+\alpha\beta\mathbf a^TT\mathbf b).
$$

Taking a partial trace instead uses
$\operatorname{tr}_B B_{\mu\nu}=2\delta_{\nu0}\sigma_\mu$:

$$
\rho_A=\frac12(1+\mathbf r\cdot\boldsymbol\sigma),
\qquad
\rho_B=\frac12(1+\mathbf s\cdot\boldsymbol\sigma).
$$

Squaring the expansion and taking the full trace gives

$$
\operatorname{tr}\rho^2
=\frac14\sum_{\mu\nu}c_{\mu\nu}^2
=\frac14(1+|\mathbf r|^2+|\mathbf s|^2+\|T\|_F^2).
$$

Expanding $\rho_A\otimes\rho_B$ has joint coefficient
$r_i s_j$. Uniqueness of the trace-orthogonal expansion therefore gives
$\rho=\rho_A\otimes\rho_B$ if and only if $T=\mathbf r\mathbf s^T$.

For a local unitary representing a rotation, write
$U_A\sigma_jU_A^\dagger=\sum_i(O_A)_{ij}\sigma_i$, and similarly for $B$.
Conjugating the joint expansion gives

$$
r'_i=(O_A)_{ik}r_k,\quad
s'_j=(O_B)_{j\ell}s_\ell,\quad
T'_{ij}=(O_A)_{ik}T_{k\ell}(O_B)_{j\ell}.
$$

Thus $T'=O_ATO_B^T$. Orthogonal left and right multiplication preserve singular values and the Frobenius norm.

## 3. Translation and assumption check — read entanglement from a pure state {#solutions6-3-translation-and-assumption-check-read-entanglement-from-a-pure-state}

Write the ket as $\sum_{ij}W_{ij}|i\rangle|j\rangle$. Directly tracing its projector gives

$$
(\rho_A)_{ii'}=\sum_jW_{ij}W^*_{i'j},\qquad
(\rho_B)_{jj'}=\sum_iW_{ij}W^*_{ij'}.
$$

In matrix form,

$$
\rho_A=WW^\dagger,\qquad
\rho_B=W^TW^*.
$$

For clarity, the second matrix has upper-right entry $ab^*+cd^*$.
It is generally not $W^\dagger W$, whose upper-right entry is
$a^*b+c^*d$. These two matrices have the same eigenvalues but different entries in general.

Take a singular-value decomposition
$W=U\operatorname{diag}(\sqrt p,\sqrt{1-p})V^\dagger$.
Normalization makes the squared singular values sum to one. Using columns of $U$ for Alice's kets and columns of $V^*$ for Bob's gives

$$
|\psi\rangle=\sqrt p\,|a_0b_0\rangle
+\sqrt{1-p}\,|a_1b_1\rangle.
$$

Both reduced states therefore have eigenvalues $p,1-p$.
A nonzero $W$ is a product coefficient matrix exactly when it has rank one, which for a two-by-two matrix is equivalent to $\det W=ad-bc=0$.
Since

$$
\det\rho_A=\det\rho_B=|\det W|^2
=p(1-p),
$$

and the eigenvalues of $(1+\mathbf r\cdot\boldsymbol\sigma)/2$ are
$(1\pm|\mathbf r|)/2$,

$$
\mathcal C^2=4|ad-bc|^2
=1-|\mathbf r|^2=1-|\mathbf s|^2.
$$

The local purity is $p^2+(1-p)^2=1-\mathcal C^2/2$.
The bounds $0\le p(1-p)\le1/4$ give $0\le\mathcal C\le1$.

Under local unitaries the coefficient matrix becomes
$W'=U_AWU_B^T$. Both unitary determinants have modulus one, so
$|\det W'|=|\det W|$. Concurrence is consequently invariant.

Chapter 4 gives, for Alice's dimensionless observables,

$$
\mathcal U_{\mathbf u,\mathbf v}
=|\mathbf u\wedge\mathbf v|^2(1-|\mathbf r|^2)
=|\mathbf u\wedge\mathbf v|^2\mathcal C^2.
$$

When the pair is known to be pure and the observable axes have nonzero area, a positive full gap is equivalent to entanglement. A zero gap then means a product pure state. Parallel or zero observables have no resolving power. If joint purity is unknown, the local gap measures local mixedness but does not identify its origin; exercise 5 supplies counterexamples. For physical spin observables, multiply the displayed gap by $\hbar^4/16$.

## 4. Transfer — identify the radial motion {#solutions6-4-transfer-identify-the-radial-motion}

Use $\dot r_k=(i/\hbar)\langle[H,\sigma_k^A]\rangle$.
Bob's local term commutes with Alice's observable. For the interaction,

$$
[\sigma_i^A\sigma_j^B,\sigma_k^A]
=2i\epsilon_{ik\ell}\sigma_\ell^A\sigma_j^B.
$$

Multiplying by $i/2$ changes
$-\epsilon_{ik\ell}$ into $\epsilon_{ki\ell}$. Hence

$$
\dot r_k=\epsilon_{ki\ell}(\Omega_A)_i r_\ell
+\sum_{ij\ell}G_{ij}\epsilon_{ki\ell}T_{\ell j}.
$$

Define columns $\mathbf g_j=G_{:j}$, $\mathbf t_j=T_{:j}$.
The equation is

$$
\dot{\mathbf r}=\boldsymbol\Omega_A\times\mathbf r
+\sum_j\mathbf g_j\times\mathbf t_j.
$$

Since $\mathbf t_j=s_j\mathbf r+\boldsymbol\Gamma_j$,

$$
\dot{\mathbf r}
=(\boldsymbol\Omega_A+G\mathbf s)\times\mathbf r
+\sum_j\mathbf g_j\times\boldsymbol\Gamma_j.
$$

Every vector cross itself has zero projection onto itself. Dotting with $\mathbf r$ gives

$$
\dot{\mathcal P}_A
=\mathbf r\cdot\dot{\mathbf r}
=\sum_j\mathbf r\cdot
(\mathbf g_j\times\boldsymbol\Gamma_j).
$$

For the anchor,
$\mathbf g_y=\kappa e_x$ and
$\mathbf t_y=\boldsymbol\Gamma_y=-\sin\theta\,e_y$.
Therefore

$$
\dot{\mathbf r}=-\kappa\sin\theta\,e_z,\qquad
\dot{\mathcal P}_A=-\kappa\sin\theta\cos\theta.
$$

Expanding the exact purity near $t=0$,

$$
\frac{1+\cos^2(\kappa t)}2
=1-\frac{\kappa^2t^2}{2}+O(t^4).
$$

An initially zero purity derivative is compatible with a quadratic purity loss. The concurrence itself grows as $\mathcal C=\kappa t+O(t^3)$ for small positive $t$.

For the separable counterexample,

$$
\mathbf r=\mathbf s=\frac12(e_x+e_z),\qquad
T=\frac12\operatorname{diag}(1,0,1),
$$

because it is the equally weighted mixture of $+z,+z$ and $+x,+x$ products. Its connected tensor is

$$
\Gamma=\frac14
\begin{pmatrix}
1&0&-1\\
0&0&0\\
-1&0&1
\end{pmatrix}.
$$

Now $G_{yx}=\kappa$, so
$\mathbf g_x=\kappa e_y$ and $\mathbf t_x=e_x/2$. At the stated instant,

$$
\boxed{
\dot{\mathbf r}=-\frac\kappa2e_z,\qquad
\dot{\mathcal P}_A
=\frac12(e_x+e_z)\cdot\left(-\frac\kappa2e_z\right)
=-\frac\kappa4.
}
$$

The initial local purity is $3/4$. The state is explicitly separable at that instant despite its nonzero purity derivative. This excludes using that derivative alone as a certificate of pre-existing entanglement. It does not assert that the subsequent interacting state remains separable.

## 5. Counterexample — test joint information {#solutions6-5-counterexample-test-joint-information}

For $\rho_{\mathrm{Bell}}$, exercise 1 at $\theta=\pi/2$ gives
$\mathbf r=\mathbf s=0$,
$T=\operatorname{diag}(1,-1,1)$, and joint purity $1$.
For $\rho_{\mathrm{cl}}$, averaging the two product states cancels both local $Z$ polarizations but preserves $ZZ=1$. Thus
$\mathbf r=\mathbf s=0$,
$T=\operatorname{diag}(0,0,1)$, and joint purity $1/2$.
For $\rho_{\mathrm{ind}}=1_4/4$, every traceless expectation vanishes and its four eigenvalues are $1/4$, so $T=0$ and joint purity $1/4$.

Every local state is $1_2/2$, with purity $1/2$. The second joint state has an explicit product-state mixture and the third is a product of its marginals. Neither is entangled.

Insert the Bell moments into the complete joint expansion:

$$
P_{\Phi^+}=\frac14(1_4+XX-YY+ZZ).
$$

For any joint state,

$$
F_{\Phi^+}=\operatorname{tr}(\rho P_{\Phi^+})
=\frac14(1+T_{xx}-T_{yy}+T_{zz}).
$$

For a product state, $T=\mathbf a\mathbf b^T$, where
$|\mathbf a|,|\mathbf b|\le1$. With
$D=\operatorname{diag}(1,-1,1)$, Cauchy–Schwarz gives

$$
F_{\Phi^+}=\frac14(1+\mathbf a\cdot D\mathbf b)
\le\frac14(1+|\mathbf a||D\mathbf b|)
\le\frac12.
$$

Since $|D\mathbf b|=|\mathbf b|$, the last bound holds even for mixed local factors. Convexity then gives the same upper bound for every separable mixture. Therefore exceeding $1/2$ proves entanglement.

The three comparison states have overlaps $1,1/2,1/4$, respectively.
For the anchor,

$$
F_{\Phi^+}
=|\langle\Phi^+|\psi_\theta\rangle|^2
=\frac12\left(\cos\frac\theta2+\sin\frac\theta2\right)^2
=\frac{1+\sin\theta}{2}.
$$

It exceeds $1/2$ exactly on $0<\theta<\pi$ in the stated interval. The endpoints are products. The distinct maximally entangled state $|\Phi^-\rangle$ has zero overlap with $|\Phi^+\rangle$ and is missed completely. A witness is a sufficient test, not a full classification. Its three correlation measurements also assume the local two-level observable calibration used in the derivation.

## 6. Conditional measurements — retain or discard the record {#solutions6-6-conditional-measurements-retain-or-discard-the-record}

Let $P=(1+\beta\mathbf b\cdot\boldsymbol\sigma)/2$, with
$|\mathbf b|=1$ and $\beta=\pm1$. Then $P^2=P$,
$\operatorname{tr}P=1$, and
$\operatorname{tr}(\sigma_jP)=\beta b_j$.
For operators acting only on the traced factor, partial-trace cyclicity gives

$$
\operatorname{tr}_B[(1\otimes P)\rho(1\otimes P)]
=\operatorname{tr}_B[\rho(1\otimes P)].
$$

Apply these trace identities term by term to the joint expansion:

$$
\widetilde\rho_{A|\beta,\mathbf b}
=\frac14\left[
(1+\beta\mathbf s\cdot\mathbf b)1
+(\mathbf r+\beta T\mathbf b)\cdot\boldsymbol\sigma
\right].
$$

Its trace is
$p_\beta=(1+\beta\mathbf s\cdot\mathbf b)/2$.
When $p_\beta>0$, division puts it in the normalized Bloch form and yields

$$
\mathbf r_{A|\beta,\mathbf b}
=\frac{\mathbf r+\beta T\mathbf b}
{1+\beta\mathbf s\cdot\mathbf b}.
$$

For a physical state a zero-probability branch is a positive operator of trace zero, hence the zero operator. It has no normalized conditional state; division at that point is invalid.

For $|\Phi^+\rangle$, $T=D$ and both local vectors vanish. Thus
$p_\beta=1/2$ and $\mathbf r_{A|\beta,\mathbf b}=\beta D\mathbf b$:

| Bob's measurement | Alice if $\beta=+1$ | Alice if $\beta=-1$ |
|---|---|---|
| $Z$ | $+e_z$ | $-e_z$ |
| $X$ | $+e_x$ | $-e_x$ |
| $Y$ | $-e_y$ | $+e_y$ |

For an arbitrary Bob ket $|v\rangle=v_0|0\rangle+v_1|1\rangle$,
$(1\otimes\langle v|)|\Phi^+\rangle=|v^*\rangle/\sqrt2$.
Complex conjugation reverses the $Y$ Bloch component. This conditional assignment is not a deterministic operation implementing complex conjugation on an arbitrary unknown state.

Summing the unnormalized branches gives

$$
\sum_\beta\widetilde\rho_{A|\beta,\mathbf b}
=\frac12(1+\mathbf r\cdot\boldsymbol\sigma)=\rho_A.
$$

In particular, every Bell example above averages to $1_2/2$.

For general Bob operators with
$\sum_kM_k^\dagger M_k=1_2$, take any Alice observable $A$. Full-trace cyclicity and the separation of tensor factors give

$$
\begin{aligned}
\operatorname{tr}[\rho'_{AB}(A\otimes1)]
&=\sum_k\operatorname{tr}[
(1\otimes M_k)\rho_{AB}(1\otimes M_k^\dagger)(A\otimes1)]\\
&=\operatorname{tr}\left[
\rho_{AB}\left(A\otimes\sum_kM_k^\dagger M_k\right)\right]\\
&=\operatorname{tr}[\rho_{AB}(A\otimes1)].
\end{aligned}
$$

Equality for every $A$ proves $\rho'_A=\rho_A$.
Keeping only a selected branch removes the completeness step and changes the normalized conditional state. The outcome record is needed to identify that subensemble.

Finally, applying Bob's unrecorded $Z$ projectors to the Bell projector gives

$$
\sum_{\beta=\pm1}
(1\otimes P_{\beta z})P_{\Phi^+}(1\otimes P_{\beta z})
=\frac12(|00\rangle\langle00|+|11\rangle\langle11|)
=\rho_{\mathrm{cl}}.
$$

The joint off-diagonal terms disappear; $XX$ and $YY$ correlations vanish; joint purity falls from $1$ to $1/2$. Alice's reduced density remains $1_2/2$. Taking the partial trace alone had never changed the pair—it only specified which of its statistics Alice could access.


# Solutions to chapter 7: local phase and electromagnetic coupling {#solutions7}

Use the [chapter's conventions](#ch7): $q\ne0$ is signed, $m>0$, $h=2\pi\hbar$, $\mathscr D_\mu=\partial_\mu-i a_\mu$, $a_i=qA_i/\hbar$, and $a_t=-q\Phi/\hbar$. Coordinate derivatives commute on the smooth test fields used for local operator identities.

## 1. Derivation — repair the product rule {#solutions7-1-derivation-repair-the-product-rule}

With $\psi'=e^{i\lambda}\psi$,

$$
\begin{aligned}
\mathscr D'_\mu\psi'
&=(\partial_\mu-i a'_\mu)(e^{i\lambda}\psi)\\
&=e^{i\lambda}
\left[\partial_\mu\psi+i(\partial_\mu\lambda-a'_\mu)\psi\right].
\end{aligned}
$$

This equals $e^{i\lambda}\mathscr D_\mu\psi$ for every $\psi$ exactly when
$a'_\mu=a_\mu+\partial_\mu\lambda$.
Putting $\lambda=q\chi/\hbar$ gives

$$
A'_i=A_i+\partial_i\chi,\qquad
\Phi'=\Phi-\partial_t\chi.
$$

Multiplying the spatial covariant derivative by $-i\hbar$ gives
$\pi_i=-i\hbar\partial_i-qA_i$. Multiplying its temporal counterpart by $i\hbar$ gives $D_t=i\hbar\partial_t-q\Phi$. Both inherit covariance:

$$
\pi'_i\psi'=e^{i\lambda}\pi_i\psi,\qquad
D'_t\psi'=e^{i\lambda}D_t\psi.
$$

For the even-GA representative, let $U_R=e^{B_0\lambda}$, with fixed
$B_0=Ie_3$. Since $\partial_\mu U_R=U_R B_0\partial_\mu\lambda$ and $U_R$ commutes with $B_0$,

$$
\begin{aligned}
\mathscr D'_\mu(\Psi U_R)
&=(\partial_\mu\Psi)U_R
+\Psi U_RB_0\partial_\mu\lambda
-(a_\mu+\partial_\mu\lambda)\Psi U_RB_0\\
&=(\partial_\mu\Psi-a_\mu\Psi B_0)U_R.
\end{aligned}
$$

Expanding the two ordered derivatives gives

$$
[\mathscr D_\mu,\mathscr D_\nu]\Psi
=-(\partial_\mu a_\nu-\partial_\nu a_\mu)\Psi B_0.
$$

The connection coefficients commute and the terms with derivatives of $\Psi$ cancel. No local variation of $B_0$ has been assumed.

For the time-dependent Hamiltonian law, differentiate $\psi'=U\psi$, with $U=e^{i\lambda}$:

$$
i\hbar\partial_t\psi'
=\left(UHU^\dagger+i\hbar(\partial_tU)U^\dagger\right)\psi'.
$$

Thus

$$
H'=UHU^\dagger-\hbar\,\partial_t\lambda.
$$

For the minimally coupled Schrödinger Hamiltonian, this is exactly the change supplied by $\Phi'=\Phi-(\hbar/q)\partial_t\lambda$, together with the covariant spatial operator.

The argument specifies how a chosen derivative must transform. It does not determine the quantum state/Born rules, the numerical charge, a physical Hamiltonian, a magnetic moment coefficient, or equations governing the electromagnetic field itself.

## 2. Transfer — recover fields from operator order {#solutions7-2-transfer-recover-fields-from-operator-order}

Expand the ordered product on a test spinor:

$$
\mathscr D_\mu\mathscr D_\nu\psi
=\partial_\mu\partial_\nu\psi
-i(\partial_\mu a_\nu)\psi
-i a_\nu\partial_\mu\psi
-i a_\mu\partial_\nu\psi
-a_\mu a_\nu\psi.
$$

Subtract the expression with $\mu,\nu$ exchanged:

$$
[\mathscr D_\mu,\mathscr D_\nu]\psi
=-i(\partial_\mu a_\nu-\partial_\nu a_\mu)\psi.
$$

The spatial curvature is
$f_{ij}=(q/\hbar)(\partial_iA_j-\partial_jA_i)
=(q/\hbar)\epsilon_{ijk}B_k$.
The time–space curvature is
$$
f_{ti}=\frac q\hbar(\partial_tA_i+\partial_i\Phi)
=-\frac q\hbar E_i.
$$

Consequently,

$$
[\mathscr D_i,\mathscr D_j]
=-\frac{iq}{\hbar}\epsilon_{ijk}B_k,\qquad
[\mathscr D_t,\mathscr D_i]
=+\frac{iq}{\hbar}E_i.
$$

The factors $(-i\hbar)^2=-\hbar^2$ and
$(i\hbar)(-i\hbar)=+\hbar^2$ give

$$
[\pi_i,\pi_j]=iq\hbar\epsilon_{ijk}B_k,\qquad
[D_t,\pi_i]=iq\hbar E_i.
$$

For the spatial Clifford square, pairing off-diagonal terms yields

$$
\boldsymbol{\mathscr D}^{\,2}
=\sum_i\mathscr D_i^2
+e_1e_2[\mathscr D_1,\mathscr D_2]
+e_2e_3[\mathscr D_2,\mathscr D_3]
+e_1e_3[\mathscr D_1,\mathscr D_3].
$$

Use $e_1e_2=Ie_3$, $e_2e_3=Ie_1$, and $e_1e_3=-Ie_2$, with $i\leftrightarrow I$. The cross terms sum to
$(q/\hbar)(B_1e_1+B_2e_2+B_3e_3)$.
Multiplication by $-\hbar^2$ recovers
$$
K^2=\pi^2-q\hbar\mathbf B,\qquad
K=-I\hbar\boldsymbol{\mathscr D}.
$$

For the Jacobi identities, a scalar multiplication operator $F$ obeys

$$
[\pi_i,F]=-i\hbar\,\partial_iF,\qquad
[D_t,F]=i\hbar\,\partial_tF.
$$

Associativity of the operators on the common smooth domain implies

$$
\begin{aligned}
0&=[\pi_x,[\pi_y,\pi_z]]
+[\pi_y,[\pi_z,\pi_x]]
+[\pi_z,[\pi_x,\pi_y]]\\
&=q\hbar^2(\partial_xB_x+\partial_yB_y+\partial_zB_z).
\end{aligned}
$$

Since $q\ne0$, $\nabla\cdot\mathbf B=0$.
For the mixed identity,

$$
\begin{aligned}
0&=[D_t,[\pi_x,\pi_y]]
+[\pi_x,[\pi_y,D_t]]
+[\pi_y,[D_t,\pi_x]]\\
&=-q\hbar^2
(\partial_tB_z+\partial_xE_y-\partial_yE_x).
\end{aligned}
$$

The other two cyclic spatial pairs give the remaining components of
$\partial_t\mathbf B+\nabla\times\mathbf E=0$.

These are consistency identities for a smooth potential connection. No source density or field action entered the calculation, so the inhomogeneous Maxwell equations have not been derived. Likewise the Pauli square becomes a particular magnetic interaction only after selecting a factorized Hamiltonian; covariance alone permits additional gauge-invariant terms and different magnetic-moment coefficients.

## 3. Prediction — solve the flux-threaded ring {#solutions7-3-prediction-solve-the-flux-threaded-ring}

The periodic modes
$$
f_n(x)=L^{-1/2}e^{i2\pi nx/L},\qquad n\in\mathbb Z,
$$
obey both boundary conditions, have norm one, and form the Fourier basis of $L^2([0,L])$ with periodic identification. Their kinetic momenta are

$$
\pi f_n
=\left(\frac{hn}{L}-\frac{q\Phi_B}{L}\right)f_n
=\frac hL(n-\alpha)f_n.
$$

Therefore

$$
E_n=E_*(n-\alpha)^2,\qquad E_*=\frac{h^2}{2mL^2}.
$$

The Fourier representation makes this realization self-adjoint: it is multiplication of the Fourier coefficients by the real sequence $E_n$, on the domain where $\sum_n E_n^2|c_n|^2<\infty$. Since $E_n$ grows quadratically with $|n|$, this is the displayed periodic second-derivative domain. The mode calculation therefore gives the full spectrum of the stipulated one-dimensional model.

The connection integral is
$$
\oint a=\frac q\hbar\frac{\Phi_B}{L}L=2\pi\alpha,
\qquad U_{\mathrm{ring}}=e^{i2\pi\alpha}.
$$

For the probability current of a normalized mode,

$$
j_n
=\frac{\hbar}{m}\operatorname{Im}(f_n^*\partial_x f_n)
-\frac q m\frac{\Phi_B}{L}|f_n|^2
=\frac h{mL^2}(n-\alpha).
$$

Thus
$$
I_n=qj_n=\frac{qh}{mL^2}(n-\alpha).
$$

Direct differentiation of the energy at fixed $n$ gives
$$
-\frac{\partial E_n}{\partial\Phi_B}
=2E_*(n-\alpha)\frac qh
=I_n.
$$

The ground label minimizes $(n-\alpha)^2$. At $\alpha=0$, it is $n=0$, with energy and current zero. At $\alpha=1/4$, it is $n=0$, with energy $E_*/16$ and current $-I_*/4$, where $I_*=qh/(mL^2)$. At $\alpha=1/2$, $n=0,1$ both have energy $E_*/4$, with currents $-I_*/2,+I_*/2$. At $\alpha=1$, $n=1$ has energy and current zero.

At a general crossing $\alpha=k+1/2$, the two orbital ground modes have opposite branch currents. Their mixtures and coherent superpositions can have intermediate current expectations, including zero. The cusp of the minimized energy does not select a state within that degenerate space. Fixed-branch derivatives remain well-defined.

For either charge sign, increasing the flux by $h/|q|$ changes
$\alpha$ by $s=\operatorname{sgn}(q)$, and
$$
E_{n+s}(\alpha+s)=E_n(\alpha).
$$
This relabels the spectrum and the corresponding current branches. It is a period of the model's exterior response, not a quantization condition on the applied flux.

## 4. Assumption check — remove the potential without losing the physics {#solutions7-4-assumption-check-remove-the-potential-without-losing-the-physics}

On $0\le x\le L$, define
$$
g(x)=e^{-i2\pi\alpha x/L},\qquad f'(x)=g(x)f(x).
$$

This comes from $\chi=-\Phi_Bx/L$, so
$A'_\parallel=A_\parallel+\partial_x\chi=0$.
Multiplication by $g$ preserves the norm and is invertible. The value boundary condition becomes

$$
f'(L)=g(L)f(L)=e^{-i2\pi\alpha}f'(0).
$$

Differentiating the transformed function,
$$
\partial_x f'=g(x)\left(\partial_xf-\frac{i2\pi\alpha}{L}f\right).
$$

Since both $f$ and $\partial_xf$ are periodic,
$$
(\partial_xf')(L)
=e^{-i2\pi\alpha}(\partial_xf')(0).
$$

The differential expression is free, but its self-adjoint domain is twisted. Its modes satisfy
$e^{ikL}=e^{-i2\pi\alpha}$, giving
$$
k=\frac{2\pi}{L}(n-\alpha),\qquad
f'_n=L^{-1/2}e^{ikx},\qquad
E_n=\frac{\hbar^2k^2}{2m}.
$$
This is precisely the spectrum in solution 3. The derivative boundary condition is part of the operator domain; retaining only an algebraic change to the differential expression is insufficient.

The factor $g$ defines a single-valued function on the circle exactly when
$$
g(L)=g(0)
\quad\Longleftrightarrow\quad
e^{-i2\pi\alpha}=1
\quad\Longleftrightarrow\quad
\alpha\in\mathbb Z.
$$

A real phase representative may change by $2\pi N$ around the circle while its exponential is single-valued. Requiring the real $\chi$ itself to be globally periodic would incorrectly exclude such integer-winding gauge factors.

For a closed loop, a permitted gauge factor changes the circulation of the connection by $2\pi N$ at most, leaving its exponential unchanged. On a contractible flat patch, a single-valued phase can be constructed by integrating the connection from a base point, and it removes the connection. On the annular accessible domain surrounding a solenoid, a winding loop has no spanning disk wholly inside that domain. A disk through the hole includes the excluded flux. Stokes' theorem therefore does not turn the nonzero circulation into zero.

At noninteger $\alpha$, the cut-interval transformation remains a valid unitary map to a different domain; it is not an admissible single-valued gauge within the original periodic description. At integer $\alpha$, the domain is periodic again and the spectrum matches the zero-flux spectrum after relabeling. The magnetic field in the inaccessible solenoid can still differ physically from the zero-flux field.

## 5. Counterexample — change phase at fixed potentials {#solutions7-5-counterexample-change-phase-at-fixed-potentials}

For $i\hbar\partial_t\psi=[\pi^2/(2m)+q\Phi]\psi$, differentiate
$\rho=\psi^\dagger\psi$. The real scalar potential cancels:

$$
\partial_t\rho
=\frac{i}{2m\hbar}
\left[(\pi^2\psi)^\dagger\psi-\psi^\dagger\pi^2\psi\right].
$$

Expand $\pi^2$, keeping the product-rule terms from the vector potential. Rearranging as a divergence gives

$$
\partial_t\rho=-\nabla\cdot\left[
\frac{\hbar}{2mi}
\left(\psi^\dagger\nabla\psi-(\nabla\psi^\dagger)\psi\right)
-\frac q m\mathbf A\,\rho
\right].
$$

The bracket is
$$
\mathbf j
=\frac{\hbar}{m}\operatorname{Im}(\psi^\dagger\nabla\psi)
-\frac q m\mathbf A\,\rho.
$$

Under $\psi'=e^{i\lambda}\psi$,
$$
(\psi')^\dagger\nabla\psi'
=\psi^\dagger\nabla\psi+i\rho\nabla\lambda.
$$

With $\mathbf A'=\mathbf A+(\hbar/q)\nabla\lambda$, the extra contributions to $\mathbf j$ cancel, proving $\mathbf j'=\mathbf j$. The density is also unchanged.

If $\mathbf A$ is held fixed instead, no cancellation occurs:
$$
\mathbf j_{\mathrm{new}}-\mathbf j
=\frac{\hbar}{m}\rho\nabla\lambda.
$$

For the one-dimensional Gaussian, specialize to the free Hamiltonian $H=p^2/(2m)$, with both potentials zero:
$$
f_0(x)=(\pi w^2)^{-1/4}e^{-x^2/(2w^2)},
\qquad
|f_0|^2=\frac{e^{-x^2/w^2}}{\sqrt\pi\,w},
$$
the Gaussian integral gives normalization one and
$\langle x^2\rangle=w^2/2$.
Since $\partial_xf_0=-x f_0/w^2$,
$$
\langle p\rangle_0=0,\qquad
\langle p^2\rangle_0
=\hbar^2\int|\partial_x f_0|^2dx
=\frac{\hbar^2}{2w^2},\qquad
\langle H\rangle_0=\frac{\hbar^2}{4mw^2}.
$$

Integration by parts has no boundary term because of Gaussian decay. Acting on $f_k=e^{ikx}f_0$,
$$
p f_k=e^{ikx}(p+\hbar k)f_0.
$$

Therefore, at the imprint time,
$$
\begin{aligned}
\langle p\rangle_k&=\hbar k,\\
\langle p^2\rangle_k&=\frac{\hbar^2}{2w^2}+\hbar^2k^2,\\
\langle H\rangle_k&=\frac{\hbar^2}{4mw^2}+\frac{\hbar^2k^2}{2m},\\
j_k(x)&=\frac{\hbar k}{m}|f_0(x)|^2.
\end{aligned}
$$

The original current is zero and the density has not changed. The state has nevertheless acquired mean momentum and kinetic energy. A real implementation of that imprint must change the state through an interaction. By comparison, a simultaneous gauge change would also introduce $A'=\hbar k/q$, canceling the change in kinetic momentum and current.

The calculation concerns the stipulated spin-independent Schrödinger model. It does not select an additional magnetization-current convention from a relativistic spin theory.

## 6. Translation and projection — retain both parts of the derivative {#solutions7-6-translation-and-projection-retain-both-parts-of-the-derivative}

Let $u^\dagger u=1$, $\psi=\varphi u$, and
$$
\mathcal A_{\mathrm B,\mu}=-i u^\dagger\partial_\mu u,\qquad
Q=1-uu^\dagger.
$$

Normalization makes $u^\dagger\partial_\mu u$ purely imaginary, equal to
$i\mathcal A_{\mathrm B,\mu}$. Thus
$$
u^\dagger\mathscr D_\mu(\varphi u)
=\partial_\mu\varphi+i\mathcal A_{\mathrm B,\mu}\varphi-i a_\mu\varphi
=\mathscr D_{\mathrm{eff},\mu}\varphi,
$$
where
$$
\mathscr D_{\mathrm{eff},\mu}
=\partial_\mu-i(a_\mu-\mathcal A_{\mathrm B,\mu}).
$$

Under an internal basis rephasing $u'=e^{i\beta}u$, fixed total $\psi$ requires
$\varphi'=e^{-i\beta}\varphi$.
Direct differentiation gives
$$
\mathcal A'_{\mathrm B}=\mathcal A_{\mathrm B}+d\beta,\qquad
a'_{\mathrm{eff}}=a_{\mathrm{eff}}-d\beta.
$$

Hence
$$
\mathscr D'_{\mathrm{eff}}\varphi'
=e^{-i\beta}\mathscr D_{\mathrm{eff}}\varphi.
$$

For a spatial derivative,
$$
\partial_i u=u(u^\dagger\partial_i u)+Q\partial_i u.
$$
Substitution yields the full decomposition
$$
\mathscr D_i(\varphi u)
=u\,\mathscr D_{\mathrm{eff},i}\varphi
+\varphi Q\partial_i u.
$$

Because $u^\dagger Q=0$, the cross term in the squared norm vanishes:
$$
\|\mathscr D_i(\varphi u)\|^2
=|\mathscr D_{\mathrm{eff},i}\varphi|^2
+|\varphi|^2\langle\partial_i u|Q|\partial_i u\rangle.
$$

The last matrix element is $g_{ii}\ge0$. Summing over Cartesian spatial indices and integrating gives the exact compressed kinetic quadratic form

$$
\frac{\hbar^2}{2m}\int\sum_i
\|\mathscr D_i(\varphi u)\|^2\,d^3x
=\int\left[
\frac{\hbar^2}{2m}\sum_i|\mathscr D_{\mathrm{eff},i}\varphi|^2
+W_{\mathrm{geom}}|\varphi|^2
\right]d^3x,
$$

$$
W_{\mathrm{geom}}=\frac{\hbar^2}{2m}\sum_i g_{ii}.
$$

Use compact support or the compatible form domain. The sum is spatial; a time derivative is not part of this positive kinetic-energy norm.

For a pure qubit ray, chapter 2 gives
$$
g_{ij}=\frac14\partial_i\mathbf n\cdot\partial_j\mathbf n,
$$
so
$$
W_{\mathrm{geom}}
=\frac{\hbar^2}{8m}\sum_i|\partial_i\mathbf n|^2.
$$

For the explicit rotating-azimuth spinor, write
$c=\cos(\vartheta/2)$, $s=\sin(\vartheta/2)$, with $\vartheta$ constant:
$$
u(x)=\begin{pmatrix}c\\s e^{ikx}\end{pmatrix},
\qquad
\partial_xu=\begin{pmatrix}0\\ik s e^{ikx}\end{pmatrix}.
$$
It follows that
$$
\mathcal A_{\mathrm B,x}
=-i u^\dagger\partial_xu=ks^2,
$$
and
$$
g_{xx}
=\|\partial_xu\|^2-|u^\dagger\partial_xu|^2
=k^2s^2-k^2s^4
=\frac{k^2}{4}\sin^2\vartheta.
$$
Therefore
$$
W_{\mathrm{geom}}=\frac{\hbar^2k^2}{8m}\sin^2\vartheta.
$$

At $\vartheta=0$, the ket is constant. At $\vartheta=\pi$, its only variation is the overall phase $e^{ikx}$. In either case the ray is constant and $g_{xx}=W_{\mathrm{geom}}=0$. At other polar angles and $k\ne0$, the spin direction varies and the metric cost is positive. The constant one-dimensional connection has zero curvature; curvature alone does not determine this metric cost.

The phase signs follow the objects being transported. Electromagnetic parallel transport solves $(d-ia)\psi=0$, giving $+\int a$. A horizontal lift of the internal ray, written $e^{i\gamma}u$, satisfies
$$
0=\langle e^{i\gamma}u|d(e^{i\gamma}u)\rangle
=i\,d\gamma+i\mathcal A_{\mathrm B},
$$
so $d\gamma=-\mathcal A_{\mathrm B}$. Equivalently, with $a=0$, the projected coefficient has $a_{\mathrm{eff}}=-\mathcal A_{\mathrm B}$ and its connection phase is $-\int\mathcal A_{\mathrm B}$. Closed-loop formulas include any required transition phases if one smooth representative does not cover the loop.

Finally, an exact decomposition of derivatives does not prove that the full Hamiltonian preserves the selected internal ray family. Perpendicular components can generate transitions into $Q$. A closed projected evolution requires an invariant subspace or a controlled approximation, commonly adiabatic following with an appropriate gap and slow motion. The effective curvature $da-d\mathcal A_{\mathrm B}$ governs that coefficient description; it does not change the actual electromagnetic field strength.
