# Closing capstone: one spinor, one ring, seven viewpoints

**Guiding question.** Can the same state have a pure local spin direction, a mixed spin state when position is ignored, zero electric current, and positive kinetic energy? Which of those statements determines whether the state is stationary?

This closing problem combines the seven chapters in one exactly solvable model. Every operation answers a different physical question: a rotor extracts the local spin direction, a partial trace restricts the accessible measurements, an uncertainty product probes the reduced state, a covariant derivative compares neighboring phases, and a Hamiltonian determines motion. Keeping those questions separate lets us connect their answers without identifying different physical quantities.

## C.1 What is the physical system and what state is prepared?

Take the ideal ring of chapter 7, with circumference \(L>0\), mass \(m>0\), signed charge \(q\ne0\), and static excluded flux \(\Phi_B\). The accessible ring has zero magnetic field. In a fixed laboratory spin basis,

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

Choose integers \(n,w\) with \(w\ne0\), and \(0\le\theta\le\pi\). Write \(c=\cos(\theta/2)\), \(s=\sin(\theta/2)\). Here \(c\) is a dimensionless amplitude, not the speed of light. Prepare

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

Its normalization follows from \(c^2+s^2=1\). The position density is uniform:

$$
p(x)=\Psi^\dagger(x)\Psi(x)=\frac1L.
$$

The two modes define an effective orbital qubit inside the full orbital Hilbert space. The two subsystems here are orbital and spin degrees of freedom of one particle. They are not two spatially separated particles. Chapter 6's tensor-product and partial-trace calculations apply to this declared factorization.

## C.2 What geometry is visible at a specified position?

At each \(x\), the normalized local spin state is \(u(x)\). Its projector is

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

The vector has unit length everywhere. For \(0<\theta<\pi\), it winds \(w\) times around a latitude of the Bloch sphere as the physical coordinate goes around the ring. At \(\theta=0,\pi\), the direction is constant. Position-resolved spin statistics can reveal this pattern; a finite position bin averages its directions over that bin.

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

The rightmost factor carries the common orbital phase. The sandwich for \(\mathbf n\) removes it, retaining the spin direction. Although the outer two factors of \(R\) each acquire \((-1)^w\) after one circuit, their signs cancel: \(R\), \(u\), and the full state are periodic. Traversing the coordinate ring does not automatically impose an antiperiodic spinor boundary condition.

## C.3 What changes when position is ignored?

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

Equivalently, average the position-resolved projectors with weight \(dx/L\); the transverse directions cancel. The pure directions at specified positions and the shorter vector of the reduced state answer different measurement questions.

The spin purity is

$$
\mathcal P_{\rm spin}
=c^4+s^4
=1-2c^2s^2
=\frac{1+\cos^2\theta}{2}.
$$

The whole state is pure by preparation. Its two Schmidt amplitudes are \(c,s\), so on the two-mode orbital support the pure-state concurrence is

$$
\boxed{\mathcal C=2cs=\sin\theta.}
$$

For \(0<\theta<\pi\), spin is entangled with the orbital degree of freedom. The spin mixture is obtained by restricting attention to spin observables; no physical dephasing operation has been performed.

Now apply chapter 4 to the dimensionless spin observables \(X,Y\). For the reduced state,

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

At a specified position, the spin state is pure and its full qubit gap is zero. Averaging over the unobserved position makes the gap positive. For physical spin components \(S_x=\hbar X/2\) and \(S_y=\hbar Y/2\), multiply this gap by \(\hbar^4/16\). Its interpretation as entanglement requires the known purity of the whole state.

## C.4 What phase and metric does the spin pattern carry?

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

The chosen section \(u(x)\) is periodic. Its horizontal geometric phase is

$$
\boxed{
\gamma_{\mathrm B}=-\oint\mathcal A_{\mathrm B}
=-2\pi w s^2\pmod{2\pi}.
}
$$

This equals minus half the oriented solid angle traced by \(\mathbf n\), with winding included. It describes phase comparison along the curve of spin rays. It is not automatically the complete dynamical phase of a particle circulating around the ring.

The perpendicular part of the derivative determines the quantum metric. Define

$$
Q(x)=1-u(x)u^\dagger(x),\qquad
v(x)=\begin{pmatrix}-s\\ce^{ikx}\end{pmatrix}.
$$

Then \(v^\dagger u=0\), \(v^\dagger v=1\), and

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
\(|\partial_x\mathbf n|^2=k^2\sin^2\theta\) and \(g_{xx}=|\partial_x\mathbf n|^2/4\).

The electromagnetic connection along the ring is \(a_x=2\pi\alpha/L\). Chapter 7's coefficient connection is therefore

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

Both connections are locally flat in this static one-dimensional example. Their loop comparisons can nevertheless be nontrivial. Rephasing \(u\) changes its connection and inversely rephases its coefficient; the total state and its predictions stay fixed.

## C.5 How much energy and current does the state carry?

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

Now calculate geometrically. For a normalized coefficient \(f_n\), chapter 7's exact derivative-norm identity gives the scalar contribution

$$
\boxed{
W_{\rm geom}
=\frac{\hbar^2g_{xx}}{2m}
=E_*w^2c^2s^2
=\frac{\operatorname{Var}(\pi)}{2m}.
}
$$

The effective connection gives the remaining term \(E_*(n+ws^2-\alpha)^2\). Direct spectral averaging and geometric decomposition agree.

We have obtained, for this declared pure helical family with \(w\ne0\),

$$
\boxed{
\mathcal C^2
=\mathcal U_{XY}
=2(1-\mathcal P_{\rm spin})
=\frac{4W_{\rm geom}}{E_*w^2}.
}
$$

This connects four questions: orbital-spin entanglement, spin preparation uncertainty, reduced-state purity, and the spatial kinetic cost of the spin pattern. It is a family-specific identity, not a universal energy definition of entanglement. Holding \(\theta\) fixed and doubling \(|w|\) preserves concurrence while quadrupling the metric contribution.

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

where the derivative holds the prepared labels \(n,w,\theta\) fixed. Thus zero current occurs at \(\alpha=n+ws^2\), where the energy in this family is entirely \(W_{\rm geom}\). An energy minimum with respect to flux for a fixed prepared family does not by itself make that state a stationary state of \(H\).

## C.6 Does the spin pattern actually remain fixed?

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

For \(0<\theta<\pi\), this particular state is stationary up to its common phase exactly when \(\Delta E=0\), or

$$
\alpha=n+\frac w2.
$$

At \(\theta=0,\pi\), only one energy eigenstate is occupied and the state is stationary for every flux.

### A direct test of projection error

Keep the original prescribed ray \(u(x)\) fixed. Its perpendicular projector is \(Q(x)\) from C.4. Direct application of the Hamiltonian yields

$$
\boxed{
H\Psi
=\langle H\rangle\Psi
+cs\,\Delta E\,f_n v.
}
$$

The second term is orthogonal to the entire fixed-ray family
\(\{\varphi(x)u(x)\}\). Its norm is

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

This is a probability weight outside the selected family, not a loss of total probability. No adiabatic approximation was used. A stationary choice of one Fourier mode does not make the entire fixed-ray family invariant: at the same flux the residual for the next Fourier label is nonzero when \(csw\ne0\).

The same calculation gives

$$
(\Delta H)^2=c^2s^2(\Delta E)^2,
\qquad
\frac{ds_{\rm FS}}{dt}
=\frac{\Delta H}{\hbar}
=\frac{cs|\Delta E|}{\hbar}.
$$

This is chapter 5's pure-state projective speed, now for the whole state in its two-dimensional occupied subspace. The symbol \(\Delta E\) here is the difference of two energy eigenvalues; \(\Delta H\) is the state's nonnegative energy standard deviation.

### A particularly revealing prepared state

Set \(n=0,w=1,\theta=\pi/2,\alpha=1/2\). Then

$$
|\Psi\rangle
=\frac{|0\rangle|\uparrow\rangle+|1\rangle|\downarrow\rangle}{\sqrt2},
\qquad
\langle H\rangle=W_{\rm geom}=\frac{E_*}{4}.
$$

The two orbital-spin components have opposite mechanical momenta \(\mp h/(2L)\). Their mean current cancels, but their kinetic energies add. Their energies are equal, so the entire ray is stationary.

| Question | Exact answer for this state |
|---|---|
| Position density | \(1/L\) |
| Local spin direction | \(\cos(2\pi x/L)e_1+\sin(2\pi x/L)e_2\) |
| Spin reduction | \(1_2/2\), purity \(1/2\) |
| Orbital-spin concurrence | \(1\) |
| Dimensionless \(X,Y\) uncertainty gap | \(1\) |
| Electromagnetic loop phase | \(+\pi\) modulo \(2\pi\) |
| Internal horizontal phase | \(-\pi\) modulo \(2\pi\) |
| Effective coefficient loop factor | \(1\) |
| Charge current | \(0\) |
| Energy and metric contribution | \(E_*/4\) |
| Energy variance and projective speed | \(0\) |

The cancellation of the two comparison phases does not remove the perpendicular spin derivative. It is that derivative which supplies the positive metric contribution. A stationary quantum ray can have nontrivial spatial structure and nonzero kinetic energy.

This state lies in the degenerate ground space of the specified ideal Hamiltonian. That space also contains product states. The degeneracy and energy alone do not select the entangled preparation.

More generally, at \(\alpha=n+w/2\), every \(\theta\) in the two-mode family has the same total energy \(E_*w^2/4\). Its split is

$$
\frac{\langle\pi\rangle^2}{2m}
=\frac{E_*w^2}{4}\cos^2\theta,\qquad
W_{\rm geom}=\frac{E_*w^2}{4}\sin^2\theta.
$$

Increasing entanglement here redistributes this decomposition at fixed total energy. For \(|w|>1\), these stationary states are excited states of the ideal ring.

![Energy split at half flux, and distinct zeroes of current and the mode-energy difference.](figures/capstone-energy-and-current.svg)

**Figure C.1.** Both panels use \(n=0,w=1\). In panel A, \(\alpha=1/2\)
makes the two orbital energies equal. Every prepared state is stationary,
while its fixed total energy \(E_*/4\) divides between the mean-momentum term
\(E_*\cos^2\theta/4\) and the metric term
\(W_{\rm geom}=E_*\sin^2\theta/4\). In panel B, \(\theta=\pi/3\):
the current \(I/I_*=1/4-\alpha\), with \(I_*=qh/(mL^2)\), vanishes at
\(\alpha=1/4\); the mode gap \(\Delta E/E_*=1-2\alpha\) vanishes at
\(\alpha=1/2\). Zero current and a stationary ray therefore impose different
conditions. The curves evaluate the exact expressions above.

## C.7 Two contrasts that fix the interpretation

**First contrast: the same orbital mode.** Set \(w=0\) in the original wavefunction before taking the partial trace. Then

$$
|\Psi\rangle=|n\rangle(c|\uparrow\rangle+s|\downarrow\rangle)
$$

is a product, and

$$
\rho_{\rm spin}=
\begin{pmatrix}c^2&cs\\cs&s^2\end{pmatrix}.
$$

The spin state is pure, its full uncertainty gap vanishes, and \(g_{xx}=W_{\rm geom}=0\). The diagonal reduction in C.3 used distinct-mode orthogonality and cannot be continued to \(w=0\). This is a change in the overlap assumption, not a mysterious discontinuity of purity.

**Second contrast: remove the joint coherence.** For \(w\ne0\) and \(0<\theta<\pi\), compare the pure preparation with

$$
\rho_{\rm mix}
=c^2|n,\uparrow\rangle\langle n,\uparrow|
+s^2|n+w,\downarrow\rangle\langle n+w,\downarrow|.
$$

This separable mixture has the same spin reduction, position density, energy, current, and spin-only uncertainty gap. It has no orbital-spin entanglement. Its position-resolved spin is mixed, so the pure spin-ray description \(u(x)\) is no longer the description of that local state.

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

Knowledge of the joint purity was therefore essential when the spin uncertainty gap was interpreted as concurrence squared. The equality in C.5 organizes the properties of a specified coherent preparation; it does not make the listed coarse observables an entanglement test for arbitrary states. At \(\theta=0,\pi\), the two preparations coincide as a single pure product state, and this distinction disappears.

## C.8 Six closing checks, with answers

Try each check before reading its answer. These consolidate the course; the seven chapters retain their separate 42 worked exercises.

1. **Predict a reduced state.** For \(n=0,w=1,\theta=\pi/3\), find the spin purity, concurrence and dimensionless \(X,Y\) gap. Which direction remains in its Bloch vector?

   **Answer.** \(c^2=3/4,s^2=1/4\), so \(\mathbf r=e_3/2\), \(\mathcal P_{\rm spin}=5/8\), \(\mathcal C=\sqrt3/2\), and \(\mathcal U_{XY}=3/4\). The transverse local directions average to zero.

2. **Compare two energy calculations.** In the same state, set \(\alpha=0\). Obtain \(\langle H\rangle/E_*\) by spectral averaging and by connection plus metric.

   **Answer.** Spectral averaging gives \((3/4)0^2+(1/4)1^2=1/4\). The geometric calculation gives \((1/4)^2+3/16=1/4\). The charge current is \(qh/(4mL^2)\), and \(\gamma_{\mathrm B}=-\pi/2\).

3. **Test whether zero current implies stationarity.** Keep \(\theta=\pi/3,n=0,w=1\), but set \(\alpha=1/4\). Find the current, energy, relative frequency and maximum weight outside the initial fixed-ray family.

   **Answer.** \(I=0\), \(\langle H\rangle=3E_*/16=W_{\rm geom}\), but \(\Delta E=E_*/2\). The spin azimuth changes at \(-E_*/(2\hbar)\). The departure weight is \((3/4)\sin^2(E_*t/(4\hbar))\), with maximum \(3/4\). Zero mean current does not force the energy spread to vanish.

4. **Test whether stationarity implies zero current.** Keep \(\theta=\pi/3,n=0,w=1\), and instead set \(\alpha=1/2\).

   **Answer.** \(E_0=E_1=E_*/4\), so the ray is stationary and \(\Delta H=0\). Its current is \(-qh/(4mL^2)\). The unequal component weights leave a nonzero mean mechanical momentum despite equal energies.

5. **Change the winding without changing entanglement.** Compare \(\theta=\pi/2,n=0\) with \(w=1,\alpha=1/2\) and with \(w=2,\alpha=1\).

   **Answer.** Both have \(\mathcal C=1\), spin purity \(1/2\), gap \(1\), zero current and a stationary ray. Their metric energies are \(E_*/4\) and \(E_*\), respectively. The second is an excited state: at \(\alpha=1\), the orbital mode \(j=1\) has zero energy. The same entanglement need not have the same kinetic cost.

6. **Identify the missing observation.** A preparation has spin density \(1_2/2\), energy \(E_*/4\) and zero current at \(\alpha=1/2\). Do these observations establish the coherent state in C.6?

   **Answer.** No. The equal incoherent mixture of its two product components has those observations as well. The coherent state gives \(\langle X_{\rm orb}X_{\rm spin}\rangle=1\), while that mixture gives zero. Position-resolved transverse spin measurements also distinguish their local states. A partial trace does not retain all joint information.

## C.9 What operation should you try next?

The capstone closes the course with a reusable method, not an additional research program.

| Physical question | Operation | Information revealed |
|---|---|---|
| Which direction does a local pure spin define? | Rotor sandwich | Bloch direction; common phase removed |
| What can spin measurements alone predict? | Partial trace | Reduced density and purity |
| How much room remains in the uncertainty relation? | Centered product and Gram determinant | Full preparation-uncertainty gap |
| How do neighboring phase conventions compare? | Covariant derivative | Connection and global loop comparison |
| What does a spatially changing ray cost? | Parallel/perpendicular derivative split | Connection contribution and quantum metric |
| Does a selected family describe the motion? | Apply \(H\) and inspect its perpendicular component | Exact projection residual |
| What changes with time? | Evolve the complete state | Conserved reductions and changing conditional correlations |

The geometric algebra keeps multiplication, orientation and rotation in one consistent language. Tensor products, domains, quantum postulates and the chosen Hamiltonian still carry physical information that must be supplied explicitly. The payoff is a disciplined way to select an operation and ask what observable statement survives it.

## Sources and scope

This is a self-contained teaching synthesis of established mechanisms. The GA/Pauli and composite-system bridge has precedent in T. F. Havel and C. J. L. Doran, [*Geometric Algebra in Quantum Information Processing*](https://arxiv.org/abs/quant-ph/0004031). The excluded-flux phase has its original treatment in Y. Aharonov and D. Bohm, [*Significance of Electromagnetic Potentials in the Quantum Theory*](https://doi.org/10.1103/PhysRev.115.485). The connection and geometric scalar potential for a varying internal state appear in J. Dalibard et al., [*Colloquium: Artificial gauge potentials for neutral atoms*](https://doi.org/10.1103/RevModPhys.83.1523), especially equations (7)-(9); that article also explains the extra conditions needed for adiabatic dynamics. The projective-speed interpretation is established in J. Anandan and Y. Aharonov, [*Geometry of quantum evolution*](https://doi.org/10.1103/PhysRevLett.65.1697).

The identities above are derived for the explicitly prepared two-mode pure family and the stipulated ring Hamiltonian. They do not assert research priority, a universal relation between energy and entanglement, or an experimental realization. Exact computational checks accompany the written derivations in [the capstone verification script](check_capstone.py).
