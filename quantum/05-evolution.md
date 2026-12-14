# 5. Evolution, generators, and conserved geometry

**Guiding question.** A Hamiltonian can keep acting while a quantum state remains unchanged. What part of the generator actually moves the state, what does that motion preserve, and when does energy uncertainty determine its speed?

We return to the spin-only two-dimensional Hilbert space of [chapter 1](01-geometry-of-state.md). Spatial wavefunctions and uncontrolled coupling to other systems are excluded from this chapter's qubit model. We assume differentiable unitary evolution, with piecewise smooth driving allowed, and the state and Born rules already used in the preceding chapters. These assumptions determine a mathematical form for the generator; GA does not select the physical Hamiltonian or derive the unitary postulate.

The operations are differentiation, conjugation by a rotor, and composition in a specified order. The [conventions](conventions.md) remain Euclidean \(\mathrm{Cl}(3,0)\), \(I=e_1e_2e_3\), \(I^2=-1\), and the faithful Pauli representation \(e_j\leftrightarrow\sigma_j\), \(I\leftrightarrow i1\).

## 5.1 What does an infinitesimal unitary transformation tell us?

Let \(U(t)\) evolve a ket from time zero, with \(U(0)=1\) and \(U^\dagger U=UU^\dagger=1\). Differentiate the second identity:

\[
\dot U U^\dagger+U\dot U^\dagger=0.
\]

Thus \(\dot U U^\dagger\) is anti-Hermitian. Multiplying by \(i\hbar\) defines a Hermitian generator with energy units:

\[
\boxed{H(t)=i\hbar\dot U U^\dagger.}
\]

Multiplication on the right by \(U\) gives \(i\hbar\dot U=HU\). For \(|\psi(t)\rangle=U(t)|\psi(0)\rangle\),

\[
i\hbar|\dot\psi\rangle=H(t)|\psi\rangle.
\]

Conversely, a Hermitian finite-dimensional \(H(t)\), with these regularity assumptions, generates a unitary solution: substituting \(\dot U=-iHU/\hbar\) into \(d(U^\dagger U)/dt\) gives zero. We have connected the unitary and differential descriptions. Identifying the generator with the physical energy, and specifying its coupling to an apparatus or field, are physical inputs.

For a density operator,

\[
\rho(t)=U(t)\rho(0)U^\dagger(t)
\quad\Longrightarrow\quad
\boxed{\dot\rho=-\frac{i}{\hbar}[H,\rho].}
\]

This equation already gives a stationarity criterion. For a constant \(H\), a density operator is stationary exactly when \([H,\rho]=0\). A nonzero generator need not produce a nonzero change in a particular state.

## 5.2 Why does the qubit generator become a rotation plane?

Every Hermitian two-by-two Hamiltonian has the form

\[
H(t)=h_0(t)1+\frac{\hbar}{2}
\boldsymbol\Omega(t)\cdot\boldsymbol\sigma,
\]

where \(h_0\) is real and \(\boldsymbol\Omega\) is a real vector with units of inverse time. The scalar term shifts both energy levels equally. In the column-spinor representation, factor it out:

\[
U(t)=e^{-i\phi_0(t)}R(t),
\qquad
\phi_0(t)=\frac1\hbar\int_0^t h_0(s)\,ds.
\]

The remaining evolution has the GA form

\[
\boxed{
\dot R=-\frac12 I\boldsymbol\Omega R,\qquad
R(0)=1,\qquad R\widetilde R=1.
}
\]

The generator \(I\boldsymbol\Omega\) is a bivector: it specifies an oriented rotation plane perpendicular to \(\boldsymbol\Omega\). The unitary \(U\) includes the overall phase; \(R\) is its even rotor part. The GA image \(e^{-I\phi_0}\) of the scalar complex phase is not generally even, so it must not be confused with \(R\).

To connect with chapter 1's even representative of a normalized ket, call that state rotor \(S_\psi\). The same evolving ket is represented by

\[
S_\psi(t)
=R(t)S_\psi(0)e^{-I e_3\phi_0(t)}.
\]

The rightmost factor acts on the reference \(|+z\rangle\) as \(e^{-i\phi_0}\). This is the established right-phase convention; the propagator rotor acts on the left.

Overall phase cancels from the density operator. Therefore, for pure or mixed qubits,

\[
\mathbf r(t)=R(t)\mathbf r(0)\widetilde R(t).
\]

Differentiate this sandwich, using
\(\dot{\widetilde R}=\widetilde R I\boldsymbol\Omega/2\):

\[
\dot{\mathbf r}
=-\frac I2(\boldsymbol\Omega\mathbf r-\mathbf r\boldsymbol\Omega)
=-I(\boldsymbol\Omega\wedge\mathbf r).
\]

Since \(\boldsymbol\Omega\wedge\mathbf r
=I(\boldsymbol\Omega\times\mathbf r)\),

\[
\boxed{\dot{\mathbf r}=\boldsymbol\Omega\times\mathbf r.}
\]

The commutator has become the tangent to a rotation. Its direction is perpendicular to both the generator axis and the current Bloch vector.

For constant nonzero \(\boldsymbol\Omega\), put
\(\omega=|\boldsymbol\Omega|\) and \(\mathbf m=\boldsymbol\Omega/\omega\). Split
\(\mathbf r_0=\mathbf r_\parallel+\mathbf r_\perp\) relative to \(\mathbf m\). Then

\[
\begin{aligned}
R(t)&=\cos\frac{\omega t}{2}
-I\mathbf m\sin\frac{\omega t}{2},\\
\mathbf r(t)&=\mathbf r_\parallel
+\mathbf r_\perp\cos\omega t
+(\mathbf m\times\mathbf r_\perp)\sin\omega t.
\end{aligned}
\]

If \(\boldsymbol\Omega=0\), take \(R=1\); every density operator is stationary even if \(h_0(t)\) produces a changing phase.

For the prescribed spatially uniform magnetic field of the spin part of [chapter 3](03-squaring-operators.md), the chosen \(g=2\) Pauli model has

\[
H_{\rm spin}=-\frac{q\hbar}{2m}
\mathbf B\cdot\boldsymbol\sigma,
\qquad
\boldsymbol\Omega=-\frac qm\mathbf B.
\]

Thus
\(\dot{\langle\mathbf S\rangle}
=(q/m)\langle\mathbf S\rangle\times\mathbf B\).
The sign uses signed charge \(q\). This spin-only description assumes that orbital or environmental variables do not become coupled to the spin in a way that changes its reduced dynamics. A spatially varying field can violate that assumption.

## 5.3 Which quantities does unitary motion preserve?

Differentiate the squared Bloch length:

\[
\frac{d}{dt}|\mathbf r|^2
=2\mathbf r\cdot(\boldsymbol\Omega\times\mathbf r)=0.
\]

The trajectory stays on a sphere of fixed radius inside the Bloch ball. Hence

\[
\operatorname{tr}\rho^2=\frac{1+|\mathbf r|^2}{2}
\]

is constant. More generally, conjugation by a unitary preserves every eigenvalue of \(\rho\): if \(\rho_0|v\rangle=p|v\rangle\), then
\(\rho(t)U|v\rangle=pU|v\rangle\). All spectral functions, including \(\operatorname{tr}\rho^k\), are preserved. This remains true for a time-dependent Hamiltonian.

Energy conservation has an additional condition. For an observable \(A(t)\), differentiating \(\operatorname{tr}(\rho A)\) and cycling the trace gives

\[
\boxed{
\frac{d}{dt}\langle A\rangle
=\langle\partial_t A\rangle
+\frac{i}{\hbar}\langle[H,A]\rangle.
}
\]

For fixed \(H\) and \(A\), \([H,A]=0\) is sufficient for \(\langle A\rangle\) to be constant for every initial state. It is also necessary for that all-state statement: the Hermitian operator \(i[H,A]\) must have zero expectation in every pure state, which forces all its eigenvalues to vanish. An expectation can remain constant in one selected state even when the commutator is nonzero.

Putting \(A=H(t)\) instead gives

\[
\frac{d}{dt}\langle H\rangle=\langle\partial_t H\rangle.
\]

A fixed Hamiltonian conserves energy expectation. A driven unitary can change it while preserving the state's spectrum and purity. These are different conservation statements.

There are also two equivalent ways to organize the calculation. In the Schrödinger picture the state evolves. In the Heisenberg picture define

\[
A_H(t)=U^\dagger(t)A(t)U(t).
\]

Then
\(\operatorname{tr}[\rho(t)A(t)]
=\operatorname{tr}[\rho(0)A_H(t)]\).
For a fixed observable, its coefficient axis is rotated back by
\(\widetilde R A R\). For example, with \(H=h_0+\hbar\omega\sigma_z/2\),

\[
(\sigma_x)_H
=\sigma_x\cos\omega t-\sigma_y\sin\omega t.
\]

The minus sign is required: the measurement axis rotates oppositely to the actively evolving state. Both pictures give the same probabilities. For general driven \(H\), the Heisenberg generator is \(H_H=U^\dagger H(t)U\), so
\(\dot A_H=(\partial_t A)_H+(i/\hbar)[H_H,A_H]\).

## 5.4 Worked anchor: what changes in a precessing spin?

Take the constant Hamiltonian and initial density

\[
H=h_0+\frac{\hbar\omega}{2}\sigma_z,
\qquad \omega>0,
\qquad
\rho_0=\frac12(1+\eta\sigma_x),
\qquad 0\le\eta\le1.
\]

Here \(\eta\) is the initial Bloch length. At one it is a pure \(+x\) spin; at zero it is maximally mixed. Evolution gives

\[
\boxed{
\mathbf r(t)=\eta(\cos\omega t\,e_1+\sin\omega t\,e_2),
\qquad
p_{+x}(t)=\frac{1+\eta\cos\omega t}{2}.
}
\]

The experiment repeatedly prepares the same initial density, evolves for a chosen duration, and measures \(x\)-spin. The probability changes through the relative phase generated between the two energy eigenstates. At the pure endpoint,

\[
|\psi(t)\rangle
=\frac{e^{-ih_0t/\hbar}}{\sqrt2}
\left(e^{-i\omega t/2}|+z\rangle
+e^{i\omega t/2}|-z\rangle\right).
\]

The overall factor cancels from the probability; the relative phase does not.

| Time | Bloch vector | \(p_{+x}\) |
|---|---|---|
| \(0\) | \(\eta e_1\) | \((1+\eta)/2\) |
| \(\pi/(2\omega)\) | \(\eta e_2\) | \(1/2\) |
| \(\pi/\omega\) | \(-\eta e_1\) | \((1-\eta)/2\) |
| \(2\pi/\omega\) | \(\eta e_1\) | \((1+\eta)/2\) |

Throughout the motion,

\[
\operatorname{tr}\rho^2=\frac{1+\eta^2}{2},
\qquad
\langle H\rangle=h_0,
\qquad
(\Delta H)^2=\frac{\hbar^2\omega^2}{4}.
\]

Every member of this family has the same energy distribution: equal populations in the two energy levels. Their transverse coherences, and therefore their motion, differ.

We can watch chapter 4's uncertainties redistribute. For the fixed observables \(X=\sigma_x,Y=\sigma_y\), put \(c=\cos\omega t,s=\sin\omega t\). Then

\[
\begin{aligned}
V_X&=1-\eta^2c^2,&
V_Y&=1-\eta^2s^2,\\
C_{XY}&=-\eta^2cs,&
M_{XY}&=0.
\end{aligned}
\]

Their full Robertson–Schrödinger gap stays fixed:

\[
\boxed{
\mathcal U_{XY}=V_XV_Y-C_{XY}^2-M_{XY}^2=1-\eta^2.
}
\]

More generally, chapter 4's formula
\(\mathcal U_{AB}=|\mathbf a\wedge\mathbf b|^2(1-|\mathbf r|^2)\)
shows that this gap is constant for any fixed pair of qubit observables under any unitary evolution. Individual variances need not be constant.

Chapter 1's trace distance gives a second view:

\[
D(\rho_0,\rho(t))
=\frac12|\mathbf r(t)-\mathbf r_0|
=\eta\left|\sin\frac{\omega t}{2}\right|.
\]

At half a revolution it reaches \(\eta\). Only \(\eta=1\) gives orthogonal states, with distance one. Opposite Bloch vectors inside the ball describe overlapping mixed states.

## 5.5 First contrast: how can energy spread exist without motion?

Compare the anchor with a density aligned with the same generator:

\[
\rho_{\parallel}
=\frac12(1+\eta\sigma_z),
\qquad 0\le\eta\le1.
\]

It commutes with \(H\), so it is stationary. Nevertheless,

\[
(\Delta H)^2
=\frac{\hbar^2\omega^2}{4}(1-\eta^2).
\]

For \(\eta<1\), this is positive. Different energy outcomes occur in the stationary ensemble. Energy spread alone does not imply that its density operator changes. At \(\eta=1\), the pure energy eigenstate accumulates only an overall phase and has zero variance.

The distinction has an exact geometric form. For an arbitrary qubit and its instantaneous Hamiltonian,

\[
(\Delta H)^2
=\frac{\hbar^2}{4}
\left[|\boldsymbol\Omega|^2
-(\boldsymbol\Omega\cdot\mathbf r)^2\right].
\]

Meanwhile,

\[
|\dot{\mathbf r}|^2
=|\boldsymbol\Omega\times\mathbf r|^2
=|\boldsymbol\Omega|^2|\mathbf r|^2
-(\boldsymbol\Omega\cdot\mathbf r)^2.
\]

Subtract:

\[
\boxed{
\frac{4(\Delta H)^2}{\hbar^2}
=|\dot{\mathbf r}|^2
+|\boldsymbol\Omega|^2(1-|\mathbf r|^2).
}
\]

The first term records motion of the Bloch vector. The second is a nonnegative mixedness contribution to the energy variance. It does not identify whether the mixed state arose from an ensemble of preparations or from ignoring another system.

The Bloch speed is operationally related to infinitesimal trace distance:

\[
v_D(t)
:=\lim_{\epsilon\downarrow0}
\frac{D(\rho(t+\epsilon),\rho(t))}{\epsilon}
=\frac12|\dot{\mathbf r}|
\le\frac{\Delta H}{\hbar}.
\]

For nonzero \(\boldsymbol\Omega\), equality holds exactly for pure states. When \(\boldsymbol\Omega=0\), both sides vanish for every state. These statements concern the instantaneous rate, not a claim that a finite trace distance equals integrated speed.

At the center of the Bloch ball, \(\rho=1/2\) is stationary under every qubit unitary, while \(\Delta H=\hbar|\boldsymbol\Omega|/2\) for a nonzero generator. This is the most direct counterexample to identifying energy uncertainty with mixed-state motion.

## 5.6 How quickly can a pure state become distinguishable?

For a normalized pure ket, a phase change alone should contribute no distance. Subtract its component along the ray:

\[
|\dot\psi_\perp\rangle
=(1-|\psi\rangle\langle\psi|)|\dot\psi\rangle
=-\frac{i}{\hbar}(H-\langle H\rangle)|\psi\rangle.
\]

Chapter 2's metric, with its stated normalization, is

\[
ds^2
=\langle d\psi|d\psi\rangle
-|\langle\psi|d\psi\rangle|^2.
\]

Taking the norm of the perpendicular velocity gives

\[
\boxed{\frac{ds}{dt}=\frac{\Delta H}{\hbar}.}
\]

This is exact for pure-state Schrödinger evolution. It does not require a constant Hamiltonian. For a pure qubit with unit Bloch vector \(\mathbf n\), the same metric is
\(ds^2=|d\mathbf n|^2/4\), in agreement with the preceding variance identity.

For two pure qubit endpoints, let their Bloch angle be \(\gamma\in[0,\pi]\). Their overlap has magnitude \(\cos(\gamma/2)\), and the shortest path in this metric has length \(\gamma/2\). Thus the endpoint distance is

\[
d_{\rm FS}
=\arccos|\langle\psi(0)|\psi(T)\rangle|.
\]

A path cannot be shorter than that shortest arc:

\[
\boxed{
\arccos|\langle\psi(0)|\psi(T)\rangle|
\le \frac1\hbar\int_0^T\Delta H(t)\,dt.
}
\]

For a constant Hamiltonian, both \(\langle H\rangle\) and \(\langle H^2\rangle\) are conserved, so \(\Delta H\) is constant. Reaching an orthogonal ray therefore requires

\[
\boxed{
T_\perp\ge\frac{\pi\hbar}{2\Delta H},
\qquad \Delta H>0.
}
\]

This is the Mandelstam–Tamm orthogonalization bound. The energy-uncertainty/path-length relation is established geometric quantum mechanics, associated with Anandan and Aharonov. Metric normalizations matter: multiplying \(ds^2\) by four doubles both reported distances and speeds, leaving the time bound unchanged.

The pure equatorial anchor attains the bound: \(\Delta H=\hbar\omega/2\), its path is a great semicircle, and \(T_\perp=\pi/\omega\). Equality in the endpoint inequality requires a shortest geodesic segment without retracing; continuing around the same orbit need not preserve endpoint equality.

A lower bound is not a guarantee that the target can be reached. If a pure initial Bloch vector makes polar angle \(\theta\) with the fixed generator axis, the rotation formula gives

\[
|\langle\psi(0)|\psi(t)\rangle|^2
=1-\sin^2\theta\,\sin^2\frac{\omega t}{2}.
\]

Unless \(\theta=\pi/2\), this never vanishes. For an energy eigenstate, \(\Delta H=0\) and the ray is stationary; do not divide by zero to define an orthogonalization time.

There is also a local observable version. For a fixed \(A\), the expectation equation and chapter 4's commutator bound give

\[
\left|\frac{d}{dt}\langle A\rangle\right|
\le\frac{2\Delta H\,\Delta A}{\hbar}.
\]

If the derivative is nonzero, the time scale
\(\tau_A=\Delta A/|d\langle A\rangle/dt|\) obeys
\(\tau_A\Delta H\ge\hbar/2\).
Here time is the evolution parameter. No time operator or measurement-duration uncertainty has been assumed.

## 5.7 Second contrast: why do two pulse orders give different states?

For a fixed Hamiltonian, \(U(t)=e^{-iHt/\hbar}\). For a driven Hamiltonian, replacing \(Ht\) by \(\int H\,dt\) is generally insufficient. A short later interval acts on the state produced by all earlier intervals, so its factor appears on the left.

Consider two ideal quarter-turn pulses, with the scalar energy offsets set to zero:

\[
U_x=e^{-i\pi X/4}=\frac{1-iX}{\sqrt2},
\qquad
U_z=e^{-i\pi Z/4}=\frac{1-iZ}{\sqrt2}.
\]

Their GA forms replace \(iX,iZ\) by \(Ie_1,Ie_3\). Multiplying in order,

\[
\begin{aligned}
U_zU_x&=\frac12[1-i(X+Y+Z)],\\
U_xU_z&=\frac12[1-i(X-Y+Z)].
\end{aligned}
\]

The oriented \(Y\) contribution changes sign. On an initial \(+z\) state:

| First pulse, then second | Bloch-vector path | Final \(p_{+x}\) |
|---|---|---|
| \(x\), then \(z\) | \(e_3\to-e_2\to e_1\) | \(1\) |
| \(z\), then \(x\) | \(e_3\to e_3\to-e_2\) | \(1/2\) |

The two protocols have the same Hamiltonian integral,
\(\int H\,dt=\hbar\pi(X+Z)/4\), but different propagators and final probabilities. The integral does not record the order.

For a general driven qubit,

\[
[H(t),H(t')]
=\frac{i\hbar^2}{2}
[\boldsymbol\Omega(t)\times\boldsymbol\Omega(t')]
\cdot\boldsymbol\sigma.
\]

Pairwise commutation at all times is a sufficient condition for the ordinary exponential

\[
U(T)=\exp\left[-\frac{i}{\hbar}\int_0^T H(t)\,dt\right].
\]

For example, it holds if the generator always points along one fixed axis, even when its magnitude changes. Without such a condition, the general prescription is

\[
U(T)=\mathcal T\exp\left[-\frac{i}{\hbar}\int_0^T H(t)\,dt\right],
\]

where \(\mathcal T\) denotes the limit of chronological products with later factors on the left. We use commutation as a sufficient simplification criterion, not as a claim that every exceptional endpoint equality requires it.

Time ordering here is the physical consequence of composing rotations in different planes.

## 5.8 What changes when the spin is part of a larger system?

An isolated qubit unitary preserves Bloch length, purity, and the fixed-observable uncertainty gap. If a spin's reduced purity changes, this description needs additional degrees of freedom or a different dynamical model. Chapter 6 will introduce the joint-state structure and show how unitary evolution of a composite system can change the state and purity of one part. It will also distinguish information stored locally from information stored in correlations.

## Six core exercises

1. **Prediction.** For the precession anchor, obtain \(\rho(t)\), \(p_{+x}(t)\), the four-time table, purity, energy mean and variance, and the fixed-\(X,Y\) uncertainty gap. Derive its trace distance from \(\rho_0\). Why does a half-turn give orthogonal states only at \(\eta=1\)?
2. **Derivation.** Starting with \(UU^\dagger=1\), prove that \(H=i\hbar\dot U U^\dagger\) is Hermitian and derive the density evolution equation. For the qubit Hamiltonian, derive the rotor equation, Bloch equation, and length conservation. Explain the overall scalar phase and its translation into the even state rotor's right phase. What physical assumption entered before this derivation?
3. **Translation.** Derive the expectation evolution equation and the all-state conservation criterion for fixed \(H,A\). Give a state in which \(\langle X\rangle\) stays constant under a nonzero \(Z\) generator even though \([H,X]\ne0\). Calculate \(X_H(t)\) with its sign. For \(H(t)=\hbar\omega(t)Z/2\) and an initial \(+z\) state, calculate purity and energy change.
4. **Counterexample.** Derive the general qubit energy-variance/motion identity. Evaluate it for the stationary \(\rho_\parallel\) and the maximally mixed state. Derive the infinitesimal trace-distance speed and its equality cases. Include \(\boldsymbol\Omega=0\), and explain why mixedness does not identify a unique preparation history.
5. **Assumption check.** Derive the pure-state metric speed by removing the phase component of \(|\dot\psi\rangle\). Obtain the endpoint and orthogonalization bounds, and show that the pure equatorial anchor attains them up to its first orthogonal point. For an initial polar angle \(\theta=\pi/3\), calculate \(\Delta H\), the minimum survival probability, and the orthogonalization lower bound; explain why the orbit nevertheless never becomes orthogonal. Derive the local observable time-scale inequality and state its nonzero-derivative condition.
6. **Transfer.** Multiply both quarter-turn pulse orders explicitly and apply them to \(|+z\rangle\), retaining enough phase information to verify the final Bloch vectors and \(p_{+x}\). Show that their Hamiltonian integrals agree, and derive the different-time commutator and a sufficient condition for eliminating time ordering. For the uniform magnetic spin Hamiltonian of chapter 3, identify \(\boldsymbol\Omega\) for signed \(q\), explain the electron sign, and state the assumption permitting a spin-only unitary model.

[Worked solutions](solutions/05-evolution-solutions.md).

## References and status

- D. Hestenes, *Oersted Medal Lecture 2002: Reforming the mathematical language of physics*, American Journal of Physics **71**, 104–121 (2003), [DOI](https://doi.org/10.1119/1.1522700), [author's manuscript](https://davidhestenes.net/geocalc/pdf/OerstedMedalLecture.pdf). Equations (101)–(105) give direct precedent for the rotor derivative, spin precession, and magnetic rotor equation. The mathematical equivalence is used here without adopting additional interpretations of spin as literal internal motion.
- J. Anandan and Y. Aharonov, *Geometry of quantum evolution*, Physical Review Letters **65**, 1697–1700 (1990), [DOI](https://doi.org/10.1103/PhysRevLett.65.1697), [author-hosted article](https://www.tau.ac.il/~yakir/yahp/yh64). Direct precedent for the relation between energy uncertainty and length in projective state space.
- S. Todadri, MIT 8.321 *Quantum Theory I* (2017), notes prepared by A. Turner: [lecture 7](https://ocw.mit.edu/courses/8-321-quantum-theory-i-fall-2017/resources/mit8_321f17_lec7/) for spin precession and pictures, and [lecture 8](https://ocw.mit.edu/courses/8-321-quantum-theory-i-fall-2017/resources/mit8_321f17_lec8/) for driven evolution and chronological products. These provide a conventional Hilbert-space comparison.

The mechanisms are established quantum mechanics or elementary qubit consequences. The instructional contribution intended here is the connected route from an infinitesimal generator to rotation, conservation, uncertainty, distinguishability, and order of operations. No research-priority or measured teaching-effectiveness claim is made. See the [exact checks](check_q6.py) and [internal audit](audits/05-evolution-audit.md).
