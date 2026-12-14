# 3. Squaring quantum operators

**Guiding question.** How can squaring a momentum operator produce an interaction between spin and a magnetic field?

For an ordinary vector, its geometric square is its squared length. For a differential operator coupled to an electromagnetic field, the same cancellation need not occur: its components can fail to commute. We will follow that failure through to an energy splitting and a particularly revealing cancellation in a uniform magnetic field.

The essential calculation uses the algebra of chapter 1 and the product rule for derivatives. Familiarity with wavefunctions and the harmonic oscillator is helpful; the required ladder calculation is given here. A later section explains why a relativistic first-order equation selects the particular square we use. The final extension can be read after the main argument.

## 3.1 What changes when a spin state can move?

Chapters 1 and 2 treated a two-level spin state. A particle with position as well as spin requires a wavefunction

$$
\psi(\mathbf x,t)=
\begin{pmatrix}\psi_+(\mathbf x,t)\\ \psi_-(\mathbf x,t)\end{pmatrix},
\qquad
\int_{\mathbb R^3}\psi^\dagger\psi\,d^3x=1.
$$

Thus the state space is now \(L^2(\mathbb R^3,\mathbb C^2)\). The quantity \(\psi^\dagger\psi\) is a probability density, not a pointwise normalization to one. Where that density is nonzero, normalizing the two components recovers the local spin ray of chapter 1. At a node the local ray is undefined. Integrating over position can give a mixed spin state even when the full wavefunction is pure.

We keep the oriented Euclidean algebra

$$
e_i e_j=\delta_{ij}+I\epsilon_{ijk}e_k,\qquad
I=e_1e_2e_3,\qquad I^2=-1.
$$

The constant basis vectors act on the two spin components by their faithful Pauli representation \(e_i\mapsto\sigma_i\), and \(I\mapsto i1_2\). Spatial derivatives act on the wavefunction's coefficients. In the differential calculations below we use this column-spinor action. We are not replacing chapter 1's right-acting phase operation on even rotors by an unannounced left action.

Use SI units, mass \(m>0\), and signed electric charge \(q\). In particular an electron has \(q=-e\), with \(e>0\). Let \(\mathbf A(\mathbf x,t)\) and \(\Phi(\mathbf x,t)\) be prescribed real electromagnetic potentials, with

$$
\mathbf B=\nabla\times\mathbf A,\qquad
\mathbf E=-\nabla\Phi-\partial_t\mathbf A.
$$

For the operator identities, take smooth potentials and smooth compactly supported test spinors in a Cartesian region. This supplies the needed product rules and commuting coordinate derivatives. Energy statements will additionally specify a self-adjoint realization or the corresponding positive quadratic form; boundaries cannot be discarded silently.

**Physical input.** We assume the quantum state and Born rules, the spin-\(1/2\) representation, the canonical momentum operator, and minimal electromagnetic coupling:

$$
p_i=-i\hbar\partial_i,\qquad
\pi_i=p_i-qA_i.
$$

Here \(A_i\) acts by multiplication. The \(\pi_i\) are kinetic, or mechanical, momenta. Minimal coupling is the choice of interaction made at this stage; it is not a consequence of the geometric product alone.

## 3.2 Which cancellation fails when we square?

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

Here \([A,B]=AB-BA\). The second expression follows by pairing the \(ij\) and \(ji\) terms and using \(e_j e_i=-e_i e_j\) for \(i\ne j\). It tells us exactly where an interaction could survive: the geometric plane \(e_i e_j\) multiplies a momentum commutator.

Now replace \(p_i\) by \(\pi_i\). To find the commutator, act on an arbitrary smooth component \(f\):

$$
[p_i,A_j]f
=-i\hbar\partial_i(A_j f)+i\hbar A_j\partial_i f
=-i\hbar(\partial_i A_j)f.
$$

The derivative of the product is essential. Since multiplication by \(A_i\) and \(A_j\) commutes,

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

In the matrix representation \(K=\boldsymbol\sigma\cdot\boldsymbol\pi\). Substituting the commutators into the paired expansion gives

$$
\begin{aligned}
K^2
&=\pi^2+e_1e_2[\pi_1,\pi_2]
             +e_2e_3[\pi_2,\pi_3]
             +e_1e_3[\pi_1,\pi_3]\\
&=\pi^2-q\hbar(B_1e_1+B_2e_2+B_3e_3).
\end{aligned}
$$

For example, the \(12\) term is
\((Ie_3)(Iq\hbar B_3)=-q\hbar B_3e_3\). Thus

$$
\boxed{
K^2=\pi^2-q\hbar\mathbf B
\quad\longleftrightarrow\quad
(\boldsymbol\sigma\cdot\boldsymbol\pi)^2
=\pi^2\,1_2-q\hbar\,\boldsymbol\sigma\cdot\mathbf B.
}
$$

The field vector in the GA expression represents the usual magnetic pseudovector in our fixed oriented frame. The geometrical content is the pairing of an oriented plane with the noncommutativity of the corresponding kinetic-momentum operations. Two antisymmetric structures survive together.

There is a small but important notation distinction. In GA write \(\pi_i=-I\hbar\partial_i-qA_i\). These operators commute with the fixed Clifford basis vectors, but not generally with one another. Their algebra-valued factors \(1\) and \(I\) lie in the center of \(\mathrm{Cl}(3,0)\); their derivative actions must still be composed in order. Consequently \(K\) is not an ordinary real grade-one vector, and its square need not be a real scalar. Likewise \(\pi^2\) means an operator proportional to the identity in spin space, not a real scalar constant. Calling it a spin-independent operator avoids confusing these meanings.

For completeness, its action on either spin component is

$$
\pi^2 f=
-\hbar^2\nabla^2 f
+iq\hbar\left[(\nabla\cdot\mathbf A)f
                    +2\mathbf A\cdot\nabla f\right]
+q^2|\mathbf A|^2f.
$$

Dropping \(\nabla\cdot\mathbf A\) requires an actual gauge choice. Replacing this whole expression by the square of three commuting numbers would remove the mechanism we are studying.

## 3.3 When does the square become a magnetic energy?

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
\(\mathbf S=(\hbar/2)\boldsymbol\sigma\). For \(q\ne0\), identifying the last term with
\(-\boldsymbol\mu\cdot\mathbf B\) gives

$$
\boldsymbol\mu=\frac{q}{m}\mathbf S
=g\frac{q}{2m}\mathbf S,\qquad g=2.
$$

Thus the coefficient is fixed *within this Hamiltonian*. For \(q=0\), the minimally coupled model has zero magnetic moment and the displayed definition cannot determine \(g\). Sections 3.6 and 3.7 will distinguish what follows from the algebra from what selects this dynamics.

For a uniform field \(B e_3\) with \(B>0\), let
\(\sigma_3\chi_\eta=\eta\chi_\eta\), \(\eta=\pm1\). The spin energy is

$$
E_{\rm spin}(\eta)=-\frac{q\hbar B}{2m}\eta.
$$

For an electron, spin parallel to \(\mathbf B\), namely \(\eta=+1\), has the higher energy. Its magnetic moment points opposite to its spin. Reversing the charge reverses this ordering. Comparing the two spin orientations while keeping the orbital state fixed gives a splitting of magnitude

$$
\Delta E_{\rm spin}=\frac{|q|\hbar B}{m}.
$$

The dimensions are consistent: \(q\hbar B\) has dimensions of momentum squared, so dividing by \(m\) gives energy. This spin splitting does not include the orbital response of the particle to the same field. We now calculate both together.

## 3.4 Worked anchor: why can the lowest transverse energy vanish?

Take a static uniform field \(\mathbf B=B e_3\), \(\Phi=0\), with \(qB\ne0\), on all of space. The Landau gauge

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

The orbital motion perpendicular to the field is therefore an oscillator. Its normalizable ground states satisfy \(a f=0\); successive applications of \(a^\dagger\) give oscillator numbers \(n=0,1,2,\ldots\). There is a separate degeneracy associated with the orbit's center, which does not change these energies. We do not need its counting here.

The spin term commutes with this orbital oscillator. For an orbital level \(n\), a spin eigenvalue \(\eta\), and longitudinal momentum \(p_z\),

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
| \(\eta=s\) | \(\hbar\omega_c(n+\tfrac12)\) | \(-\tfrac12\hbar\omega_c\) | \(n\hbar\omega_c\) |
| \(\eta=-s\) | \(\hbar\omega_c(n+\tfrac12)\) | \(+\tfrac12\hbar\omega_c\) | \((n+1)\hbar\omega_c\) |

The lowest transverse energy is zero for \(n=0,\eta=s\). This is the cancellation of the positive orbital zero-point energy by the negative spin interaction energy. It does not mean that the state vanishes, that \(\pi_x\) and \(\pi_y\) have sharp zero values, or that the orbital kinetic energy is zero.

The factorization explains why the cancellation stops at zero. For a normalized spinor in a suitable domain and \(\Phi=0\),

$$
\langle H_{\rm P}\rangle
=\frac{\langle\psi,K^2\psi\rangle}{2m}
=\frac{\|K\psi\|^2}{2m}\ge0.
$$

This identity uses integration by parts with no surviving boundary term, or a self-adjoint \(K\) and its square. Equivalently, define the nonnegative Hamiltonian by the closed quadratic form \(\|K\psi\|^2/(2m)\). The formula is not a claim about arbitrary independently imposed boundary conditions.

In the transverse two-dimensional problem, define \(K_\perp=e_1\pi_x+e_2\pi_y\). The zero modes satisfy the first-order equation \(K_\perp\psi=0\). Exercise 4 constructs a normalized Gaussian example in the symmetric gauge. Its orbital kinetic energy is still \(\hbar\omega_c/2\).

On \(\mathbb R^3\), a state with exactly \(p_z=0\) is constant along the field and is not square-integrable there. The exact normalized zero mode just discussed is a transverse state. A normalized three-dimensional packet has longitudinal kinetic energy; the spectral infimum can be zero without a normalizable three-dimensional zero-energy eigenvector. A finite periodic longitudinal direction supplies a different, explicitly specified model.

For an electron with \(B>0\), \(s=-1\), so the lowest ladder has spin antiparallel to the field. All energies above are measured relative to the rest energy, within the \(g=2\) Pauli model. Using that model as the leading limit of Dirac dynamics requires the occupied orbital and longitudinal scales to be nonrelativistic; for example
\((2n+1)\hbar\omega_c\ll mc^2\) and \(p_z^2/(2m)\ll mc^2\).
The cancellation is exact within the stated model, not a claim that every physical magnetic moment is exactly its minimal Dirac value.

## 3.5 First contrast: what if the local magnetic field is zero?

If \(\mathbf B=0\), the spatial momentum commutators vanish and
\(K^2=\pi^2\). This removes the local magnetic spin term. It does not by itself remove an electric field or a global phase effect.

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
\(\mathbf A'=\mathbf A+\nabla\chi\),
\(\Phi'=\Phi-\partial_t\chi\), and
\(\psi'=U_\chi\psi\)
give \(\pi_i'\psi'=U_\chi\pi_i\psi\).

A zero local curl does not ensure a globally single-valued \(\chi\) on a multiply connected region, nor preserve every boundary condition automatically. Chapter 7 will study that distinction. The electromagnetic connection here lives over physical spacetime; chapter 2's phase connection lived over a family of quantum rays. Their curvature mechanisms can be compared without identifying the two fields.

## 3.6 Second contrast: does the free square uniquely determine the interaction?

For free momenta,

$$
\frac{(\boldsymbol\sigma\cdot\mathbf p)^2}{2m}
=\frac{p^2}{2m}1_2.
$$

Now compare two instructions for introducing a field.

| Instruction | Coupled Hamiltonian |
|---|---|
| Keep the first-order factor, couple it, then square | \(H_2=(\boldsymbol\sigma\cdot\boldsymbol\pi)^2/(2m)+q\Phi\) |
| First replace the free square by \(p^2 1_2\), then minimally couple that expression | \(H_0=\pi^2 1_2/(2m)+q\Phi\) |

Their free Hamiltonians agree. Their coupled Hamiltonians differ:

$$
H_2-H_0=-\frac{q\hbar}{2m}\boldsymbol\sigma\cdot\mathbf B.
$$

The free simplification used \([p_i,p_j]=0\). It cannot be carried through a substitution that changes this commutator. A first-order factorization therefore retains information that a free scalar dispersion relation alone does not retain.

Both Hamiltonians can be defined on two-component spinor wavefunctions. \(H_0\) then describes a spin-degenerate model with no magnetic moment term. This comparison does not rule out scalar quantum theories; it demonstrates that the same free energy formula can admit different interactions.

Indeed, rotations and electromagnetic gauge covariance allow the entire family

$$
H_g=\frac{\pi^2}{2m}+q\Phi
-g\frac{q}{2m}\mathbf S\cdot\mathbf B.
$$

Those symmetries alone do not fix \(g\). Choosing \(K^2/(2m)\) fixes it to two. Additional nonminimal interactions, radiative effects, or internal structure require additional physics and can change the magnetic moment. The algebraic identity has not failed when a different physical model has a different \(g\).

## 3.7 Why does a minimally coupled Dirac equation choose this square?

We can justify the factorized Hamiltonian by a limited relativistic calculation. This introduces a larger state space explicitly; it does not pretend that a four-component Dirac spinor is the same object as a single spin rotor.

The free relativistic dispersion relation is

$$
E^2=c^2p^2+m^2c^4.
$$

Seek a Hermitian first-order Hamiltonian

$$
H_{\rm D,0}=c\sum_i\alpha_i p_i+\beta mc^2
$$

whose square has exactly this form for arbitrary commuting \(p_i\). Comparing coefficients requires

$$
\{\alpha_i,\alpha_j\}=2\delta_{ij}1,\qquad
\{\alpha_i,\beta\}=0,\qquad
\beta^2=1,
$$

where \(\{A,B\}=AB+BA\). This is another geometric-product rule: anticommuting directions remove the unwanted cross terms.

Three Pauli matrices provide the spatial generators, but a two-by-two Hermitian mass matrix cannot anticommute with all three. Any two-by-two Hermitian spatial triple obeying these relations consists of traceless orthonormal Pauli combinations, so testing this basis loses no generality; exercise 5 supplies the short proof. Write a candidate as \(\beta=b_0 1_2+\sum_j b_j\sigma_j\). Then
\(\{\beta,\sigma_i\}=2b_0\sigma_i+2b_i1_2=0\) for every \(i\), forcing \(\beta=0\), incompatible with \(\beta^2=1\). A two-component Hermitian realization of this three-dimensional massive linear ansatz is therefore impossible.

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

On a slowly varying positive-energy state, the kinetic coupling and gauge-covariant residual-energy scales are small compared with \(mc^2\). Expanding the second equation to leading order gives

$$
w\simeq\frac{Ku}{2mc}.
$$

This is a low-energy expansion on the relevant states, not a norm expansion valid on the whole unbounded momentum space. Field variation must also be slow enough that the neglected residual derivatives do not compete with the rest-energy gap. For stationary smooth potentials, put \(\varepsilon=E-mc^2\). The same approximation follows from
\(w=(2mc^2+\varepsilon-q\Phi)^{-1}cKu\)
when \(\varepsilon-q\Phi\) is small on the occupied region and the kinetic coupling is nonrelativistic.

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

This supplies the dynamical reason for the Pauli square. The lower components are small but mediate the leading kinetic term; setting them identically to zero would erase that term. The reduced \(u\) has the usual Pauli normalization only to the retained order. Higher-order elimination requires attention to both operator ordering and normalization.

The hierarchy is now explicit: spinor algebra plus minimal coupling gives the square identity; a chosen first-order relativistic equation gives the factorized leading dynamics; that dynamics gives \(g=2\). No claim that the Born rule or all quantum dynamics follows from GA is needed.

## 3.8 Further step: what can squaring an equation lose?

There are two traps worth distinguishing.

First, a squared equation can have more solutions than its first-order parent. At rest and with no field,

$$
i\hbar\partial_t\Psi=\beta mc^2\Psi
$$

requires the sign of the frequency to match the eigenvalue of \(\beta\). The squared equation only requires the frequency magnitude \(mc^2/\hbar\). A positive-frequency time dependence attached to a negative-\(\beta\) eigenspinor satisfies the square but violates the original equation. Squaring gives a necessary consequence; reconstructing the original dynamics requires the missing first-order constraint.

Second, time and space derivatives also fail to commute after electromagnetic coupling. With the energy-valued \(D_t\) defined above,

$$
[D_t,\pi_i]=iq\hbar E_i.
$$

Let
\(K_{\rm D}=c\boldsymbol\alpha\cdot\boldsymbol\pi+\beta mc^2\)
and \(\Sigma_i=\operatorname{diag}(\sigma_i,\sigma_i)\).
Multiplying \((D_t-K_{\rm D})\Psi=0\) on the left by \(D_t+K_{\rm D}\) gives

$$
\boxed{
\left[
D_t^2-c^2\pi^2-m^2c^4
+q\hbar c^2\boldsymbol\Sigma\cdot\mathbf B
-iq\hbar c\boldsymbol\alpha\cdot\mathbf E
\right]\Psi=0.
}
$$

The magnetic term comes from spatial commutators; the electric term comes from \(-[D_t,K_{\rm D}]\). Exercise 6 derives the signs. This is an exact second-order consequence of the stated minimally coupled Dirac equation, not an additional nonrelativistic Hamiltonian or a separate imaginary energy observable. The electric term is part of a second-order differential equation.

If instead one uses the full \(H_{\rm D}=K_{\rm D}+q\Phi\), direct time differentiation gives

$$
(i\hbar\partial_t)^2\Psi
=H_{\rm D}^2\Psi+i\hbar(\partial_t H_{\rm D})\Psi.
$$

One cannot substitute \(H_{\rm D}^2\) alone when the Hamiltonian depends explicitly on time. Even static nonuniform scalar potentials produce the electric commutator in the covariant formulation.

## 3.9 What physical information did the operation expose?

The productive operation was to square while preserving order. A geometric plane multiplied a momentum commutator, and that commutator measured electromagnetic curvature. The result became a magnetic energy after the dynamics was specified. In the uniform-field example the same factorization controlled both a spectral shift and a positivity bound.

This is an established mechanism, expressible equally through Pauli matrices or Clifford multiplication. GA makes its geometric organization easy to see: the terms discarded when ordinary components commute are exactly the terms that become physically consequential when a connection is introduced.

The next chapter asks what the symmetric and antisymmetric parts of products say about fluctuations and incompatible sharp values. The momentum commutator found here will provide a concrete example for that uncertainty analysis.

## Six core exercises

1. **Prediction.** For \(B>0\), compare two particles of equal mass and charges \(+e\) and \(-e\) in the \(g=2\) model. Give the lower spin orientation, the spin splitting at a fixed orbital state, and the lowest two distinct transverse energies. Explain why zero total transverse energy does not imply zero orbital kinetic energy.
2. **Derivation.** Starting from \([p_i,A_j]f\), derive the general momentum commutator, the full expansion of \(\pi^2f\), and \(K^2=\pi^2-q\hbar\mathbf B\). Identify the particular invalid step that would make the magnetic term disappear.
3. **Translation and gauge.** For arbitrary smooth real \(\chi(\mathbf x,t)\), prove both \(\pi_i'\psi'=U_\chi\pi_i\psi\) and \(D_t'\psi'=U_\chi D_t\psi\). Deduce covariance of the Pauli equation. Apply this to potentials obtained by gauging the free problem, and explain why \(\mathbf B=0\) alone is a weaker statement.
4. **Transfer.** In the two-dimensional transverse problem use \(\mathbf A=(-By/2,Bx/2,0)\) and \(qB\ne0\). Normalize
   \(f(x,y)=C\exp[-(x^2+y^2)/(4\ell_B^2)]\).
   Show that \(a f=0\), that \(f\chi_s\) is a zero mode of \(K_\perp\), and that its orbital kinetic energy is \(\hbar\omega_c/2\). What obstructs simply declaring this a normalized zero-energy state on \(\mathbb R^3\)?
5. **Assumption check.** Prove the obstruction to a two-by-two Hermitian mass matrix and verify the stated four-by-four free factorization. Starting from the two block equations, obtain the leading Pauli Hamiltonian. Explain why free dispersion and rotation/gauge covariance alone do not fix \(g\).
6. **Counterexample and extension.** Give an explicit rest-frame solution of the squared free equation that fails the first-order Dirac equation. Then derive \([D_t,\pi_i]\) and the full electromagnetic second-order equation in section 3.8. Which two distinct errors arise from treating the squared equation as an automatically equivalent scalar wave equation?

[Worked solutions](solutions/03-squaring-solutions.md).

## References and status

- R. Gurtler and D. Hestenes, *Consistency in the formulation of the Dirac, Pauli, and Schrödinger theories*, Journal of Mathematical Physics **16**, 573–584 (1975), [DOI](https://doi.org/10.1063/1.522555), [author-hosted text](https://davidhestenes.net/geocalc/pdf/Consistency.pdf), section 2, especially equation (2.13). Direct GA precedent for the reduction and operator identities. We use that mathematical precedent without adopting every interpretive proposal in the paper.
- Ben Simons, *Advanced Quantum Mechanics*, [course page](https://www.tcm.phy.cam.ac.uk/~bds10/aqp.html), [lectures 22–24](https://www.tcm.phy.cam.ac.uk/~bds10/aqp/lec22-24.pdf), the final “Low energy limit of the Dirac equation” section. A conventional signed-charge derivation for comparison.
- David Tong, *The Quantum Hall Effect*, [chapter 1](https://www.damtp.cam.ac.uk/user/tong/qhe/one.pdf), section 1.4, for the orbital Landau problem and its degeneracy. Charge conventions should be translated before comparing ladder operators.

The Pauli square, minimal-Dirac value \(g=2\), Landau spectrum, and second-order Dirac equation are established physics. The intended contribution here is their teaching sequence and explicit separation of algebra, dynamics, and domain assumptions. The written derivations and [focused exact checks](check_q4.py) support the mathematical statements; they do not establish research novelty or measured learning effectiveness. The [audit record](audits/03-squaring-audit.md) records the scope of internal verification.
