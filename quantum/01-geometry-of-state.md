# 1. The geometry of a state

**Guiding question.** Two preparations give the same probabilities in a Stern–Gerlach experiment. Are they necessarily the same quantum state? What operation would reveal the difference?

This chapter assumes the state and Born postulates of elementary quantum mechanics, and introduces the geometric algebra needed for a two-level spin system. No claim is made that those postulates follow from classical geometry. We consider the spin degree of freedom only; orbital and environment variables are excluded or have already been traced out.

## 1.1 From a rotation plane to a spinor

Take three orthonormal Euclidean vectors \(e_1,e_2,e_3\). The geometric product is \(ab=a\cdot b+a\wedge b\), and the oriented volume element is \(I=e_1e_2e_3\). Then \(I^2=-1\), \(I\) commutes with all elements, and \(ab=a\cdot b+I(a\times b)\). Euclidean reversion reverses the order of factors; it fixes vectors, negates bivectors and negates \(I\). It is different from spacetime reversion applied to the relative vectors of volume I.

The Pauli matrices supply a faithful real-algebra representation of \(\mathrm{Cl}(3,0)\): \(e_1\) maps to \(X\), \(e_2\) to \(Y\), \(e_3\) to \(Z\), and \(I\) to \(i\) times the identity, where

$$
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\qquad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

These matrices obey the same product rule. The eight real dimensions of the algebra correspond to those of all complex two-by-two matrices. In this representation Euclidean reversion becomes Hermitian adjoint. The complex trace of any element is twice its scalar plus \(i\) times twice its pseudoscalar coefficient.

An even element has four real coefficients:
$$R=a+I(be_1+ce_2+de_3),\qquad R\widetilde R=a^2+b^2+c^2+d^2.$$
To verify the norm, multiply \((a+Iv)(a-Iv)=a^2+v^2\), where \(v=be_1+ce_2+de_3\). A normalized \(R\) is a rotor. Multiplication on the reference ket \(|+z\rangle\) gives
$$|\psi\rangle=R|+z\rangle=(a+id,-c+ib)^T.$$
The ket notation in this equation means action in the matrix representation. Conversely for amplitudes \(\alpha,\beta\), \(a=\operatorname{Re}\alpha\), \(d=\operatorname{Im}\alpha\), \(c=-\operatorname{Re}\beta\), and \(b=\operatorname{Im}\beta\). Every normalized pair corresponds uniquely to a rotor for the chosen reference ket; this is not an assertion that all higher-dimensional quantum states are single three-dimensional rotors.

The reference projector is \(P_+=(1+e_3)/2\). Multiplying on both sides gives
$$\rho=RP_+\widetilde R=(1+n)/2,\qquad n=Re_3\widetilde R.$$
The result corresponds to \(|\psi\rangle\langle\psi|\), since \(P_+\) is the matrix \(\operatorname{diag}(1,0)\). Also \(n^2=1\) by cancellation of adjacent inverse rotors. The sandwich extracts a unit direction from the three real parameters of a normalized spinor. What is lost?

Right-multiply \(R\) by \(\exp(Ie_3\alpha)\). This unit rotor commutes with \(e_3\), so \(n\) remains unchanged. Its action on the reference ket is \(\exp(i\alpha)\). Conversely if \(R\) and \(S\) give the same \(n\), the relative rotor \(R^{-1}S\) commutes with \(e_3\). In the even basis only \(1\) and \(Ie_3\) commute with \(e_3\); normalization thus makes it \(\exp(Ie_3\alpha)\). This is exactly the ray equivalence: the lost parameter is global phase, not an independent observable of an isolated spin.

A left rotor \(U=\exp(-Im\theta/2)\) instead rotates the state about unit \(m\) through angle \(\theta\). Multiplying out both sides gives the usual rotation, with in-plane sine and cosine of \(\theta\) from the half-angles in \(U\). At \(\theta=2\pi\), \(U=-1\); the ray is unchanged, while the spinor representative changes sign. Only a relative sign with a coherent reference can affect interference. Neither description treats spin as a literal spinning classical body.

## 1.2 What does the square of a density operator reveal?

A statistical ensemble with probabilities \(w_j\) and pure-state projectors \(P_j\) has density operator \(\rho=\sum_j w_jP_j\). Probabilities are nonnegative and sum to one. Therefore
$$\rho=(1+r)/2,\qquad r=\sum_j w_j n_j.$$
The weighted vector can be shorter than one. More generally every Hermitian trace-one two-by-two matrix has this form because the identity and three Pauli matrices span the real Hermitian matrices. The requirement of positivity is precisely \(|r|\le1\): the eigenvalues are \((1+|r|)/2\) and \((1-|r|)/2\), from \(r^2=|r|^2\). Conversely a vector in the closed unit ball is a convex combination of antipodal pure directions with these weights (at zero choose any axis). This proves the Bloch ball characterization, not just a drawing.

Square the operator:
$$\rho^2=\tfrac14(1+2r+|r|^2),\qquad \rho^2-\rho=\tfrac14(|r|^2-1).$$
The scalar on the right multiplies the identity. The trace gives
$$\operatorname{tr}\rho^2=(1+|r|^2)/2.$$
The purity is one exactly on the sphere; at the center it is one half. A mixed state cannot be a single unit-rotor sandwich of \(P_+\), since this would retain idempotence. The square measures something a normalized direction alone would discard. In particular \(r=0\) has no direction to normalize.

The Born rule for ideal spin measurement along unit \(m\) uses projectors \(P_{+m}=(1+m)/2\) and \(P_{-m}=(1-m)/2\). Taking the trace of their products,
$$p_\pm=\operatorname{tr}(\rho P_{\pm m})=(1\pm r\cdot m)/2.$$
Thus the spin expectation along \(m\) is \((\hbar/2)r\cdot m\). Three calibrated axes suffice for reconstructing \(r\) from repeated preparations: \(r_i=2p_{+e_i}-1\). This is not a three-shot guarantee, and the three components are not simultaneous sharp spin values. Sampling uncertainty and experimental calibration matter.

## 1.3 Worked anchor: same populations, different physics

Prepare the coherent ket
$$|\psi\rangle=\sqrt p\,|+z\rangle+e^{i\phi}\sqrt{1-p}\,|-z\rangle,\quad 0\le p\le1.$$
Compare it with the mixture having weights \(p\) and \(1-p\) on the same basis states. Multiplying the ket by its adjoint yields
$$\rho_{\rm coh}=\begin{pmatrix}p&\sqrt{p(1-p)}e^{-i\phi}\\\sqrt{p(1-p)}e^{i\phi}&1-p\end{pmatrix}.$$
The mixture is the same diagonal without off-diagonal entries. In GA:
$$r_{\rm coh}=2\sqrt{p(1-p)}(\cos\phi\,e_1+\sin\phi\,e_2)+(2p-1)e_3,\qquad r_{\rm mix}=(2p-1)e_3.$$
Both have the same \(z\) projection. The difference is the entire transverse vector, which records the relative amplitude phase. The transverse vector vanishes at \(p=0\) or \(1\), where relative phase is undefined and irrelevant. Otherwise the phase is determined by the transverse direction, not a hidden additional degree beyond the full pure-state Bloch vector.

At \(p=1/2\) and \(\phi=0\), \(r_{\rm coh}=e_1\), \(r_{\rm mix}=0\). Measurement along \(x\) gives probabilities \(1\) and \(1/2\) respectively; along \(z\) both give \(1/2\). Measuring along \(y\) would also give identical probabilities for this particular phase. Changing \(\phi\) to \(\pi/2\) rotates the transverse direction to \(e_2\), so now \(y\) distinguishes the preparations.

The operation that discards coherence in the \(z\) basis can be written without a matrix:
$$\mathcal D_m(\rho)=P_{+m}\rho P_{+m}+P_{-m}\rho P_{-m}=\tfrac12(\rho+m\rho m).$$
It is the ideal nonselective projective measurement, or complete dephasing in that basis. The equality follows by expanding both sandwiches; the cross terms cancel. The identity \(mrm=2(m\cdot r)m-r\), for unit \(m\), follows from \(mr+rm=2m\cdot r\). Thus
$$\mathcal D_m(\rho)=\tfrac12[1+(r\cdot m)m].$$
It is orthogonal projection of the Bloch vector onto the measurement axis. Unlike a rotor, this operation is generally irreversible as a map on the reduced state. A selective measurement with a known outcome has a different conditional state; no outcome record is retained in this formula.

The purity loss is exactly
$$\operatorname{tr}\rho^2-\operatorname{tr}\mathcal D_m(\rho)^2=\tfrac12|r\wedge m|^2,$$
where the wedge norm is the positive Euclidean area norm, not its Clifford square. Here a geometric area measures the component of information erased by the chosen measurement basis.

How large a change in any spin outcome probability can that loss cause? Let \(d=r-(r\cdot m)m\). For any unit axis \(k\) the probability difference is \(d\cdot k/2\), so its maximum absolute value is \(|d|/2\), attained along \(d/|d|\) if nonzero. If \(d=0\) every axis gives equal probabilities. This maximum is also the trace distance between the states: the difference operator is \(d/2\), with eigenvalues \(\pm|d|/2\), so half the sum of absolute eigenvalues is \(|d|/2\). More generally any two qubit densities have trace distance \(D=|r-s|/2\). This is the maximum over all measurement events, not just spin measurements: a positive effect \(E\) with \(0\le E\le1\) has diagonal entries between zero and one in the eigenbasis of the difference, so the trace of its product with the difference has magnitude at most \(D\). The positive-eigenvalue projector attains it.

For equal prior probabilities of the two preparations, the optimum single-copy binary decision succeeds with \((1+D)/2\); label the positive-difference outcome as the first state. With the equatorial pure state and maximally mixed state, \(D=1/2\), so the optimum is \(3/4\), not certainty. The statistics become distinguishable by repeated preparations. In general for dephasing,
$$\Delta\mathrm{purity}=2D^2,\qquad D=\tfrac12|r\wedge m|.$$
This is an exact qubit identity. It is basis dependent, not a general definition of coherence in arbitrary dimension.

For a less symmetric example, take \(r=(3e_1+4e_3)/5\). Dephasing along \(z\) leaves \(4e_3/5\). Purity falls from \(1\) to \(41/50\), trace distance is \(3/10\), and optimal discrimination succeeds with \(13/20\) for equal priors. These three measures refer to different questions but are controlled by the same omitted transverse component.

## 1.4 Two contrasts: lost measurement information and lost preparation information

First, a single measured probability defines a disk in the Bloch ball. If the measured \(z\) expectation is \(z_0\), the compatible states have \(r_z=z_0\) and \(r_x^2+r_y^2\le1-z_0^2\). At \(z_0=0\) the disk contains pure equatorial states and the maximally mixed center. Its maximum pairwise trace distance is \(\sqrt{1-z_0^2}\), attained at opposite boundary points of the disk. At \(|z_0|=1\) only one state remains. Two specified spin probabilities can therefore leave substantial ambiguity; three independent calibrated axes remove it. A single probability is not a state.

Second, even knowing the complete density does not determine the ensemble of pure preparations. For instance \((P_{+z}+P_{-z})/2=(P_{+x}+P_{-x})/2=1/2\). All spin measurement statistics and, by linearity, every single-system quantum measurement agree. Independent copies drawn from the same fixed density give the same product density; correlated source labels or accessible purifying systems are different data models.

A geometric measure of ensemble spread makes the loss transparent:
$$1-|r|^2=\sum_j w_j|n_j-r|^2=\tfrac12\sum_{j,k}w_jw_k|n_j-n_k|^2.$$
Expand the squares, use \(\sum_jw_j=1\) and \(\sum_jw_jn_j=r\). Consequently purity deficit equals half the weighted squared spread. It does not identify the directions or weights uniquely. In particular if two distinct directions occur with positive weights, the deficit is positive. For two pure directions \(n\) and \(v\) with weights \(p\) and \(1-p\),
$$1-\operatorname{tr}\rho^2=\tfrac12 p(1-p)|n-v|^2.$$
This does not distinguish classical ignorance from entanglement with an unobserved system. Both can produce the same reduced state. The distinction will become operational when we introduce joint measurements in chapter 6.

## 1.5 What we have learned

The rotor-to-projector sandwich removes exactly the unobservable global phase of a normalized pure qubit; it retains the relative amplitude phase in its direction. A single measurement projection can remove physically detectable transverse information. Averaging an ensemble removes its preparation labels but retains everything necessary for isolated-system statistics. These are three different losses of information. They must not be conflated.

In the next chapter we will compare several pure states. Each ray has its own irrelevant phase convention, yet ordered cyclic products can retain orientation information missed by pairwise probabilities. This will give a direct path to geometric phase and curvature.

## Six core exercises

1. Prediction: compare the coherent ket \((|+z\rangle+i|-z\rangle)/\sqrt{2}\) and the equal \(z\) mixture along \(x,y,z\). Which axis separates them most strongly?
2. Derivation: show that \(R=a+I(be_1+ce_2+de_3)\) has the stated norm and gives the ket \((a+id,-c+ib)^T\). Show how right phase leaves the projector unchanged; distinguish the \(2\pi\) sign of a rotor from a change of ray.
3. Translation: derive the eigenvalues and purity of \((1+r)/2\) and reconstruct \(r\) from the three plus probabilities \(0.8,0.5,0.9\). Is the state valid and pure?
4. Counterexample: show that equal antipodal mixtures along \(x\) and \(z\) have identical density and all local outcome probabilities. Why does this not prove equality of source histories?
5. Assumption check: derive the arbitrary-axis nonselective measurement map, purity loss and optimal probability difference. Give the case where no information is lost and explain why these results do not describe a selected measurement outcome.
6. Transfer: given \(P(+z)=0.9\), find the largest trace distance between compatible states and give a pair attaining it. Find the distance and optimal equal-prior success probability between either extremal state and its \(z\)-dephased state.

[Worked solutions](solutions/01-state-solutions.md).

## References and status
The GA spinor and density-operator dictionary has direct precedent in Havel and Doran, Geometric Algebra in Quantum Information Processing, https://arxiv.org/abs/quant-ph/0004031. The Bloch-ball and trace-distance results are standard quantum information; see also the single-qubit module at https://linqs.stanford.edu/EducationalModules/2026_QuantumHardware/m6.html and https://qm.qft.org/quantum-information/density-operators-for-qi/. No novelty claim for these identities. The chapter's educational synthesis is the distinction between quotienting phase, projecting measurements and averaging ensembles. See [conventions](conventions.md) and [checks](check_q2.py).
