# 7. Local phase, electromagnetic curvature, and global consistency

**Guiding question.** If a phase convention can change from one place to another, how can a derivative compare neighboring wavefunctions? What remains observable when the connection is removed locally?

We return to the moving two-component wavefunction of [chapter 3](03-squaring-operators.md), with a separate spatial amplitude and spin degree of freedom. The charge \(q\ne0\) is signed, \(m>0\), and units are SI. Local operator identities use smooth real potentials and smooth test wavefunctions; the worked ring has an explicitly stated self-adjoint domain. The state, Born, and dynamical rules remain physical assumptions.

Three operations organize the chapter: make a derivative transform consistently, commute two such derivatives, and compare transport around a closed loop. The worked example is a charged particle on a ring surrounding excluded magnetic flux. The final comparison returns to chapter 2 and shows how its phase connection and quantum metric enter a spatial kinetic-energy calculation.

## 7.1 What fails when the phase convention changes with position?

A constant phase change \(\psi'=e^{i\lambda}\psi\) commutes with differentiation. A space- and time-dependent one does not:

\[
\partial_\mu(e^{i\lambda}\psi)
=e^{i\lambda}\left(\partial_\mu\psi
+i\,\partial_\mu\lambda\,\psi\right).
\]

The extra term measures the change of convention itself. To compare physical changes between neighboring points, introduce real connection coefficients \(a_\mu\) and define

\[
\mathscr D_\mu=\partial_\mu-i a_\mu.
\]

Requiring \(\mathscr D'_\mu\psi'=e^{i\lambda}\mathscr D_\mu\psi\) fixes their transformation:

\[
\boxed{
\psi'=e^{i\lambda}\psi,\qquad
a'_\mu=a_\mu+\partial_\mu\lambda.
}
\]

A connection specifies how phase conventions at nearby points are compared. Its transformation compensates the product-rule term.

For electromagnetic coupling, identify

\[
a_i=\frac q\hbar A_i,\qquad
a_t=-\frac q\hbar\Phi,\qquad
\lambda=\frac q\hbar\chi.
\]

The resulting transformations are

\[
\mathbf A'=\mathbf A+\nabla\chi,\qquad
\Phi'=\Phi-\partial_t\chi.
\]

The kinetic momentum and energy-valued temporal operator are

\[
\boxed{
\pi_i=-i\hbar\mathscr D_i=-i\hbar\partial_i-qA_i,\qquad
D_t=i\hbar\mathscr D_t=i\hbar\partial_t-q\Phi.
}
\]

Thus \(\mathscr D_t\) has inverse-time units; \(D_t\) is exactly chapter 3's energy-valued operator. The distinction avoids silently changing notation between chapters.

This argument explains why a derivative compatible with a local phase convention contains a connection. Identifying that connection with electromagnetic potentials, calibrating \(q\), choosing the kinetic Hamiltonian, and specifying field dynamics are additional physical inputs. Gauge covariance permits, for example, the different magnetic-moment coefficients discussed in chapter 3.

## 7.2 How does the connection act on the real GA spinor?

Chapter 1 represented a Pauli ket by an even multivector \(\Psi\). Where its density is nonzero, it can be written as a positive amplitude times a unit rotor. With

\[
B_0=I e_3,\qquad B_0^2=-1,
\]

the column-spinor phase change has the equivalent right action

\[
\Psi'=\Psi e^{B_0\lambda}.
\]

The compatible derivative is therefore

\[
\boxed{
\mathscr D_\mu\Psi
=\partial_\mu\Psi-a_\mu\Psi B_0.
}
\]

Differentiate \(\Psi e^{B_0\lambda}\). Its extra term is
\(\Psi e^{B_0\lambda}B_0\,\partial_\mu\lambda\), which is canceled by the transformed connection:

\[
\mathscr D'_\mu\Psi'
=(\mathscr D_\mu\Psi)e^{B_0\lambda}.
\]

The phase generator is a fixed reference bivector acting on the right. It does not rotate the physical spin direction by itself. This is the same even-spinor convention used earlier, now applied point by point. At a wavefunction node the normalized local rotor is undefined; the unnormalized spinor field and its derivative still make sense.

For the remaining differential calculations we use the equivalent column-spinor representation, as in chapter 3. Its imaginary scalar can be represented by the central \(I\). The right \(B_0\) action on even spinors and the central-\(I\) operator notation are two explicitly related representations, not interchangeable multiplication instructions [1, equations (2.11)–(2.13)].

## 7.3 What does changing the order of two derivatives measure?

Act on an arbitrary smooth spinor and retain every product-rule term:

\[
\boxed{
[\mathscr D_\mu,\mathscr D_\nu]\psi
=-i f_{\mu\nu}\psi,\qquad
f_{\mu\nu}=\partial_\mu a_\nu-\partial_\nu a_\mu.
}
\]

Terms differentiating the spinor cancel. The remainder measures a property of the connection. It is unchanged by \(a_\mu\mapsto a_\mu+\partial_\mu\lambda\), because smooth mixed derivatives of \(\lambda\) commute.

The electromagnetic components are

\[
\begin{aligned}
[\mathscr D_i,\mathscr D_j]
&=-\frac{iq}{\hbar}\epsilon_{ijk}B_k,\\
[\mathscr D_t,\mathscr D_i]
&=+\frac{iq}{\hbar}E_i,
\end{aligned}
\]

where \(\mathbf B=\nabla\times\mathbf A\) and
\(\mathbf E=-\nabla\Phi-\partial_t\mathbf A\). Restoring the momentum and energy factors recovers

\[
[\pi_i,\pi_j]=iq\hbar\epsilon_{ijk}B_k,\qquad
[D_t,\pi_i]=iq\hbar E_i.
\]

Both fields are therefore accessible through the failure of covariant differentiations to commute.

The spatial GA product makes the magnetic part especially transparent. Define
\(\boldsymbol{\mathscr D}=\sum_i e_i\mathscr D_i\). Pairing its cross terms,

\[
\begin{aligned}
\boldsymbol{\mathscr D}^{\,2}
&=\sum_i\mathscr D_i^2
+\sum_{i<j}e_i e_j[\mathscr D_i,\mathscr D_j]\\
&=\sum_i\mathscr D_i^2+\frac q\hbar\mathbf B.
\end{aligned}
\]

Here \(i\) is represented by \(I\), and the last field vector is the Pauli/GA operator acting on spin. With \(K=-I\hbar\boldsymbol{\mathscr D}\), this is
\(K^2=\pi^2-q\hbar\mathbf B\). The connection curvature and the magnetic term in chapter 3's operator square are the same noncommutativity viewed in two calculations.

There is also an integrability constraint. Package the coefficients into the dimensionless one-form

\[
a=\frac q\hbar(\mathbf A\cdot d\mathbf x-\Phi\,dt),
\qquad f=da.
\]

A one-form assigns a phase increment to a displacement. The exterior derivative collects its antisymmetric coordinate derivatives; its wedges here act on coordinate differentials, rather than on chapter 1's spatial Clifford basis. Explicitly,

\[
f=\frac q\hbar\left[
B_x\,dy\wedge dz+B_y\,dz\wedge dx+B_z\,dx\wedge dy
-\sum_i E_i\,dt\wedge dx_i
\right].
\]

Commuting smooth derivatives gives \(df=d^2a=0\). Its components are

\[
\boxed{
\nabla\cdot\mathbf B=0,\qquad
\partial_t\mathbf B+\nabla\times\mathbf E=0.
}
\]

Equivalently, these follow from the Jacobi identity for the momentum and energy operators; exercise 2 checks both signs. They are the homogeneous Maxwell identities in the smooth potential region. The equations relating fields to charge and current require field dynamics. Singularities, excluded regions, and patch transitions also require global treatment rather than extending a local calculation through them.

## 7.4 Can a flat connection still leave a phase around a loop?

Along a specified path \(C:s\mapsto x^\mu(s)\), connection-parallel transport means

\[
\left(\frac d{ds}-i a_\mu\frac{dx^\mu}{ds}\right)\psi=0.
\]

Its solution is

\[
\boxed{
\psi_{\mathrm{end}}=U(C)\psi_{\mathrm{start}},
\qquad
U(C)=\exp\left(i\int_C a\right).
}
\]

This equation defines comparison by the connection; it is not the full Schrödinger equation. Actual evolution can include kinetic, internal, and other dynamical contributions.

Under a gauge change, an open-path factor gains endpoint phases:

\[
U'(C)=e^{i\lambda_{\mathrm{end}}}U(C)e^{-i\lambda_{\mathrm{start}}}.
\]

For a closed loop and a single-valued gauge factor \(e^{i\lambda}\), these cancel. The gauge-invariant loop factor is called the holonomy. For a static magnetic configuration,

\[
U(C)=\exp\left(\frac{iq}{\hbar}
\oint_C\mathbf A\cdot d\mathbf x\right).
\]

Two coherent paths with common endpoints can compare this relative connection phase, after accounting for their other phase contributions. This is the structure behind the magnetic Aharonov–Bohm effect [2].

If \(C\) bounds a surface wholly within a smooth gauge patch, Stokes' theorem gives
\(\oint_C a=\int_S f\). A flat connection has trivial transport around sufficiently small contractible loops. On a contractible patch it can be removed throughout the patch.

A loop surrounding an excluded region need not bound any surface in the accessible domain. There, \(f=0\) locally can coexist with nontrivial \(U(C)\). Applying Stokes to a disk that crosses the excluded flux does not imply zero circulation: that disk includes the field or leaves the domain where flatness was assumed.

## 7.5 Worked anchor: where does the flux go when we remove the potential?

Take an ideal one-dimensional ring of circumference \(L\), with arc coordinate \(0\le x<L\). A static magnetic flux \(\Phi_B\) threads its inaccessible interior. The magnetic field vanishes in a neighborhood of the accessible ring. Choose a tangential potential and zero scalar potential:

\[
A_\parallel=\frac{\Phi_B}{L},\qquad \Phi=0.
\]

We assume the effective one-dimensional Hamiltonian

\[
H=\frac1{2m}\left(-i\hbar\partial_x-\frac{q\Phi_B}{L}\right)^2.
\]

Flux-independent confinement energies are omitted. The spin is a fixed normalized laboratory spinor multiplying the spatial amplitude. No rotating spin frame, spin-orbit coupling, or spin-following dynamics is introduced. Merely going around the spatial coordinate does not impose a spinor minus sign.

The Hilbert-space norm is \(\int_0^L|f(x)|^2dx\). The Hamiltonian domain consists of functions with square-integrable weak derivatives through second order and

\[
f(L)=f(0),\qquad
(\partial_x f)(L)=(\partial_x f)(0).
\]

The periodic Fourier modes form an orthonormal basis:

\[
f_n(x)=\frac1{\sqrt L}e^{i2\pi n x/L},\qquad n\in\mathbb Z.
\]

Define

\[
h=2\pi\hbar,\qquad
\alpha=\frac{q\Phi_B}{h},\qquad
E_*=\frac{h^2}{2mL^2}.
\]

Acting with the kinetic momentum gives
\(\pi f_n=[h(n-\alpha)/L]f_n\), hence

\[
\boxed{
E_n(\Phi_B)=E_*(n-\alpha)^2.
}
\]

The differential expression contains no local magnetic force term, but its energies depend on the enclosed flux. The ring holonomy is

\[
U_{\mathrm{ring}}=e^{iq\Phi_B/\hbar}=e^{i2\pi\alpha}.
\]

Now try to remove the potential. On the cut interval, choose

\[
\chi(x)=-\frac{\Phi_B x}{L},\qquad
f'(x)=e^{-i2\pi\alpha x/L}f(x).
\]

Then \(A'_\parallel=0\), and the Hamiltonian's differential expression becomes
\(-\hbar^2\partial_x^2/(2m)\). But the transformed functions obey

\[
\boxed{
\begin{aligned}
f'(L)&=e^{-i2\pi\alpha}f'(0),\\
(\partial_x f')(L)&=e^{-i2\pi\alpha}(\partial_x f')(0).
\end{aligned}
}
\]

The flux is now in the domain. The allowed free-operator modes are
\(L^{-1/2}e^{i2\pi(n-\alpha)x/L}\), giving exactly the same energies.
Transforming only the differential expression and then imposing ordinary periodicity would solve a different physical problem.

For noninteger \(\alpha\), this is a unitary change from the periodic-domain description to a twisted-domain description on a cut. It is not a globally single-valued gauge transformation within the original periodic scalar-wavefunction domain. The removal factor is single-valued on the circle exactly when

\[
\alpha\in\mathbb Z.
\]

What must be single-valued is the \(U(1)\) factor \(e^{iq\chi/\hbar}\); a real representative \(\chi\) may change by an amount corresponding to an integer \(2\pi\) phase. This boundary-condition formulation is standard [3].

The spectrum as a set repeats because

\[
E_{n+1}(\alpha+1)=E_n(\alpha).
\]

The positive flux period is

\[
\boxed{\Phi_0=\frac h{|q|}.}
\]

The levels are relabeled under a period shift. The applied flux itself can vary continuously; no quantization of that external flux has been deduced. Equal exterior spectra also do not make two different magnetic fields inside the solenoid gauge-equivalent over all of space.

There is a second measurable consequence in this ideal model. In mode \(n\), the velocity is \(v_n=h(n-\alpha)/(mL)\), and one particle's charge current through a cut of the ring is \(qv_n/L\):

\[
\boxed{
I_n=\frac{qh}{mL^2}(n-\alpha)
=-\frac{\partial E_n}{\partial\Phi_B}.
}
\]

The derivative is taken on a fixed eigenstate branch. The ground energy is

\[
E_{\mathrm{gs}}=E_*\operatorname{dist}(\alpha,\mathbb Z)^2.
\]

Away from half-integers, its minimizing integer is the nearest one. Let
\(I_*=qh/(mL^2)\), which retains the sign of the charge:

| \(\alpha\) | Ground-state label(s) | \(E_{\mathrm{gs}}/E_*\) | Branch current(s) |
|---|---|---|---|
| \(0\) | \(n=0\) | \(0\) | \(0\) |
| \(1/4\) | \(n=0\) | \(1/16\) | \(-I_*/4\) |
| \(1/2\) | \(n=0,1\) | \(1/4\) | \(-I_*/2,+I_*/2\) |
| \(1\) | \(n=1\) | \(0\) | \(0\) |

At a half-integer, the two ground branches are degenerate and the minimized energy has a cusp. Its derivative does not define a unique current there. The state or mixture within the degenerate subspace must be specified. The current formula describes the stipulated ideal stationary state, without a claim about thermal occupation, disorder, or a particular laboratory ring.

## 7.6 First contrast: is changing the wavefunction's phase always a gauge change?

For the spin-independent Schrödinger kinetic Hamiltonian
\(H=\pi^2/(2m)+q\Phi\), let
\(\rho=\psi^\dagger\psi\). Its continuity equation can be written
\(\partial_t\rho+\nabla\cdot\mathbf j=0\), with probability current

\[
\mathbf j
=\frac{\hbar}{m}\operatorname{Im}(\psi^\dagger\nabla\psi)
-\frac q m\mathbf A\,\rho.
\]

Under the simultaneous transformation of \(\psi,\mathbf A,\Phi\), the first term gains
\((\hbar/m)\rho\nabla\lambda\), while the change in \(\mathbf A\) cancels it. Thus \(\rho\) and \(\mathbf j\) are invariant. This calculation uses the stated kinetic model and its current; no additional spin-magnetization current is being inferred.

If we instead change only the state, holding the potentials fixed, then

\[
\boxed{
\mathbf j_{\mathrm{new}}-\mathbf j
=\frac{\hbar}{m}\rho\,\nabla\lambda.
}
\]

That operation can change physical motion. For an explicit normalizable one-dimensional example, take \(\mathbf A=0\), \(\Phi=0\), and

\[
f_0(x)=\frac1{(\pi w^2)^{1/4}}e^{-x^2/(2w^2)},
\qquad
f_k(x)=e^{ikx}f_0(x),
\qquad w>0.
\]

The density stays the same, but

\[
\langle p\rangle_k=\hbar k,\qquad
\langle H\rangle_k-\langle H\rangle_0
=\frac{\hbar^2k^2}{2m}.
\]

The initial real Gaussian has zero mean momentum, so there is no energy cross term. Producing this phase imprint physically requires a state-changing interaction. It is different from changing the joint state-and-potential description by a gauge convention.

For a time-dependent gauge, the Hamiltonian also transforms:

\[
H'=UHU^\dagger+i\hbar(\partial_tU)U^\dagger
=UHU^\dagger-\hbar\,\partial_t\lambda,
\qquad U=e^{i\lambda}.
\]

Thus covariance of the dynamics does not assert invariance of every instantaneous Hamiltonian eigenvalue under an arbitrary time-dependent change of description. The ring comparison used a static gauge, where the operator and transformed domain are unitarily equivalent without that extra temporal term.

## 7.7 Second contrast: are the electromagnetic and Berry connections the same field?

Both connections compare phases, but their input data differ. Chapter 2 defined
\(\mathcal A_{\mathrm B}=-i\langle u|du\rangle\) from a family of normalized internal kets. The electromagnetic connection \(a\) was supplied through the physical potentials and charge.

| Question | Electromagnetic connection | Berry connection in this volume |
|---|---|---|
| What supplies it? | Potentials and the particle's charge | A chosen family of internal rays |
| Where is it defined? | Physical spacetime | The ray family's parameter space |
| What is its curvature? | \(da\) | \(d\mathcal A_{\mathrm B}\) |
| What is the displayed transport phase? | \(+\oint a\) | \(-\oint\mathcal A_{\mathrm B}\) |

An internal ray can depend on physical position and time, so its Berry connection can be pulled back to spacetime. The distinction is its origin and role, not a prohibition on using spatial parameters. The signs in the final row follow from the transport conventions already established [4].

To see how the connections combine, choose a specified smooth normalized spinor \(u(\mathbf x,t)\) and consider wavefunctions of the form

\[
\psi(\mathbf x,t)=\varphi(\mathbf x,t)u(\mathbf x,t),
\qquad u^\dagger u=1.
\]

Project the electromagnetic derivative onto this internal state:

\[
\begin{aligned}
u^\dagger\mathscr D_\mu(\varphi u)
&=\partial_\mu\varphi
+\varphi\,u^\dagger\partial_\mu u-i a_\mu\varphi\\
&=\left[\partial_\mu-i
(a_\mu-\mathcal A_{\mathrm B,\mu})\right]\varphi.
\end{aligned}
\]

Thus the coefficient sees the effective connection

\[
\boxed{a_{\mathrm{eff}}=a-\mathcal A_{\mathrm B}.}
\]

The minus sign has an immediate consistency check. If we rephase the internal basis \(u'=e^{i\beta}u\), the same total wavefunction requires
\(\varphi'=e^{-i\beta}\varphi\). Then
\(\mathcal A'_{\mathrm B}=\mathcal A_{\mathrm B}+d\beta\) and
\(a'_{\mathrm{eff}}=a_{\mathrm{eff}}-d\beta\), exactly the connection law for a coefficient with phase change \(-\beta\).

Its curvature is \(da_{\mathrm{eff}}=da-d\mathcal A_{\mathrm B}\). This affects the projected coefficient description. It does not replace the physical electromagnetic field by a different one.

What did the projection discard? Let \(Q=1-uu^\dagger\), and restrict the next calculation to spatial derivatives. The full derivative decomposes exactly as

\[
\boxed{
\mathscr D_i(\varphi u)
=u\,\mathscr D_{\mathrm{eff},i}\varphi
+\varphi\,Q\partial_i u.
}
\]

The two terms are orthogonal in the internal Hilbert space. Squaring their norms therefore gives

\[
\sum_i\|\mathscr D_i(\varphi u)\|^2
=\sum_i|\mathscr D_{\mathrm{eff},i}\varphi|^2
+|\varphi|^2\sum_i g_{ii},
\]

where
\(g_{ij}=\operatorname{Re}\langle\partial_i u|Q|\partial_j u\rangle\)
is chapter 2's quantum metric pulled back to physical space.

The kinetic quadratic form consequently contains the positive scalar term

\[
\boxed{
W_{\mathrm{geom}}
=\frac{\hbar^2}{2m}\sum_i g_{ii}
=\frac{\hbar^2}{8m}\sum_i|\partial_i\mathbf n|^2
}
\]

for a pure qubit ray with Bloch direction \(\mathbf n\).
The first term in the norm identity tracks the coefficient's phase-compatible motion. The second measures the cost of changing the internal direction perpendicular to the ray. Removing a parallel phase contribution cannot remove that perpendicular change.

For example, take a spin direction with fixed polar angle \(\vartheta\) and spatially rotating azimuth:

\[
u(x)=
\begin{pmatrix}
\cos(\vartheta/2)\\
e^{ikx}\sin(\vartheta/2)
\end{pmatrix}.
\]

Then

\[
\mathcal A_{\mathrm B,x}=k\sin^2(\vartheta/2),
\qquad
g_{xx}=\frac{k^2}{4}\sin^2\vartheta,
\qquad
W_{\mathrm{geom}}=\frac{\hbar^2k^2}{8m}\sin^2\vartheta.
\]

The connection is constant and its curvature vanishes in this one-dimensional static example, yet the metric cost is positive when the spin direction actually varies. At \(\vartheta=0\) or \(\pi\), the ray is constant and the metric cost vanishes, including when the chosen ket still has a position-dependent phase.

These are exact identities for the specified family of wavefunctions and its kinetic quadratic form, with suitable support or compatible boundary conditions. Treating the projected coefficient as an autonomous dynamical degree of freedom additionally requires an invariant subspace or a controlled adiabatic approximation. The discarded internal direction can otherwise be populated. The geometric vector and scalar potentials, including this positive metric term, have direct established precedent [5, equations (6)–(9)].

## 7.8 What has the sequence of operations taught us?

The product rule required a comparison rule for local phases. A commutator exposed its curvature; the geometric square turned spatial curvature into a spin operator; a closed loop exposed global information that the local curvature could miss. On the ring, the same flux appeared in either the operator or its boundary domain. Projecting onto a varying internal ray produced both a phase connection and the metric cost of the discarded derivative.

These connections join the earlier chapters without identifying their different mathematical spaces or adding a new dynamical postulate by notation. The [closing capstone](capstone.md) combines them in one charged spinor on a flux-threaded ring, connecting local spin geometry, reduced-state uncertainty, current, kinetic energy and exact evolution.

## Six exercises

1. **Derivation — repair the product rule.** Starting from a local phase change, derive the connection transformation, both electromagnetic potential transformations, and covariance of \(\pi_i,D_t\). Give the even-GA right-action version with \(B_0=Ie_3\), including its curvature action. Derive the time-dependent transformation of the Hamiltonian and explain which physical inputs the covariance argument leaves unspecified.

2. **Transfer — recover fields from operator order.** Derive the two covariant-derivative commutators and the spatial Clifford square. Use the spatial and mixed Jacobi identities to obtain \(\nabla\cdot\mathbf B=0\) and \(\partial_t\mathbf B+\nabla\times\mathbf E=0\), with all factors and signs. Explain why the source equations and a magnetic-moment coefficient do not follow from these identities alone.

3. **Prediction — solve the flux-threaded ring.** With the stated periodic domain, derive its normalized eigenfunctions, energies, holonomy, and one-particle charge current. Find the ground labels, energies, and branch currents at \(\alpha=0,1/4,1/2,1\). Explain the ambiguity at a half-integer crossing and the spectral period for either sign of \(q\).

4. **Assumption check — remove the potential without losing the physics.** Gauge away the ring potential on a cut and derive both transformed boundary conditions. Recover the energy spectrum with the resulting free differential expression. State when the removal factor is globally single-valued, distinguish that condition from single-valuedness of a real \(\chi\), and explain why Stokes' theorem does not erase the holonomy of a loop around excluded flux.

5. **Counterexample — change phase at fixed potentials.** Derive the stated current and its transformation under a simultaneous gauge change. Then change only the wavefunction and compute the current shift. For the normalized Gaussian \(f_0\) and its imprinted version \(f_k\), calculate \(\langle p\rangle,\langle p^2\rangle,\langle H\rangle\), and the current. Explain why equal densities do not imply that the operation was only a change of convention.

6. **Translation and projection — retain both parts of the derivative.** For a specified smooth normalized \(u(\mathbf x,t)\), derive \(a_{\mathrm{eff}}=a-\mathcal A_{\mathrm B}\) and its transformation under internal basis rephasing. Prove the spatial norm decomposition and metric energy term. Evaluate \(\mathcal A_{\mathrm B,x},g_{xx},W_{\mathrm{geom}}\) for the rotating-azimuth spinor in section 7.7, including its constant-ray limits. Explain the origin of the two loop-phase signs and the additional assumptions required for closed projected dynamics.

See the [six worked solutions](solutions/07-local-phase-and-em-solutions.md) for all derivations.

## Sources and scope

1. R. Gurtler and D. Hestenes, [*Consistency in the formulation of the Dirac, Pauli, and Schrödinger theories*](https://doi.org/10.1063/1.522555), *Journal of Mathematical Physics* **16**, 573–584 (1975); [author-hosted text](https://davidhestenes.net/geocalc/pdf/Consistency.pdf), equations (2.11)–(2.13). This supplies direct precedent for the GA right-acting phase generator and covariant kinetic operators. The chapter retains its own SI and signed-charge conventions.
2. Y. Aharonov and D. Bohm, [*Significance of Electromagnetic Potentials in the Quantum Theory*](https://doi.org/10.1103/PhysRev.115.485), *Physical Review* **115**, 485–491 (1959). The original field-excluded interference argument and multiply connected gauge obstruction are in section 2.
3. P. A. Lee, [*Theory of Solids I, Lecture 14*](https://ocw.mit.edu/courses/8-511-theory-of-solids-i-fall-2004/resources/lec14/), MIT OpenCourseWare (2004), for removing a ring flux from the operator at the price of a twisted boundary condition. R. L. Jaffe's [original quantum-theory notes](https://ocw.mit.edu/courses/8-06-quantum-physics-iii-spring-2016/3e3e804176b9c697b16abd811b5dfa89_MIT8_06S16_Supplementry.pdf), section 4, provide an additional Aharonov–Bohm discussion.
4. M. V. Berry, [*Quantal phase factors accompanying adiabatic changes*](https://doi.org/10.1098/rspa.1984.0023), *Proceedings of the Royal Society A* **392**, 45–57 (1984). Chapter 2's convention \(\mathcal A_{\mathrm B}=-i\langle u|du\rangle\) makes the horizontal phase \(-\oint\mathcal A_{\mathrm B}\).
5. J. Dalibard, F. Gerbier, G. Juzeliūnas, and P. Öhberg, [*Colloquium: Artificial gauge potentials for neutral atoms*](https://doi.org/10.1103/RevModPhys.83.1523), *Reviews of Modern Physics* **83**, 1523–1543 (2011); [author preprint](https://arxiv.org/abs/1008.5378), equations (6)–(9). Their momentum-valued geometric vector potential is \(-\hbar\mathcal A_{\mathrm B}\) in this volume's convention. Their dynamical application states the adiabatic assumptions separately.

The gauge, curvature, Aharonov–Bohm, and projected geometric-potential mechanisms are established theory. Their assembly into the course's sequence is an expository choice. Neither new physical law nor research priority is claimed. The [exact checks](check_q8.py) verify local identities and the worked examples; they do not replace domain arguments, physical dynamical assumptions, an adiabatic error bound, or evidence of teaching effectiveness.
