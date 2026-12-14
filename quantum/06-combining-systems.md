# 6. Combining systems: local states and joint geometry

**Guiding question.** How can a closed pair remain in a pure state while each part loses its definite spin direction? What joint measurements distinguish entanglement from ordinary correlation?

In [chapter 5](05-evolution.md), a spin evolving by its own unitary preserved its Bloch-vector length. Here the unitary acts on **two distinguishable qubit subsystems**, \(A\) and \(B\). A local observer has access to only one. We assume the quantum composition rule

\[
\mathcal H_{AB}=\mathbb C^2\otimes_{\mathbb C}\mathbb C^2,
\]

along with the density-operator, Born, and unitary rules already used. This tensor-product postulate is additional physical structure; it does not follow from the single-spin geometric product. Identical-particle exchange and relativistic field theory are outside this model.

The useful operations are separating local and joint algebra sectors, reducing a state to one subsystem, and differentiating the resulting local geometry. We will follow one exactly solvable interaction through a complete cycle from a product state, through maximal entanglement, to another product state.

## 6.1 What must change in the algebra when we add a second spin?

Choose \(|0\rangle=|+z\rangle\) and \(|1\rangle=|-z\rangle\) for each subsystem. A normalized pure joint state has four complex amplitudes:

\[
|\psi\rangle=a|00\rangle+b|01\rangle+c|10\rangle+d|11\rangle,
\qquad |a|^2+|b|^2+|c|^2+|d|^2=1.
\]

The first label refers to \(A\). An operation on \(A\) changes that label; an operation on \(B\) changes the second. Make the two copies of the chapter 1 algebra explicit:

\[
e_i^A=\sigma_i\otimes1_2,\qquad
e_j^B=1_2\otimes\sigma_j.
\]

Within either copy, the usual Pauli/Clifford product holds. Between copies,

\[
\boxed{[e_i^A,e_j^B]=0.}
\]

The labels do not denote six mutually anticommuting spatial vectors. They denote two commuting observable algebras, each with its own three spin directions. Thus \(e_x^Ae_y^B\) is a joint observable: its expectation is the correlation between the two local outcomes. It is not the spatial bivector \(e_xe_y\) of one copy.

The two pseudoscalars also share one physical complex structure:

\[
I_A=e_1^Ae_2^Ae_3^A=i1_4
=e_1^Be_2^Be_3^B=I_B.
\]

This reflects \((i|\psi_A\rangle)\otimes|\psi_B\rangle
=|\psi_A\rangle\otimes(i|\psi_B\rangle)\). The observable algebra is
\(M_2(\mathbb C)\otimes_{\mathbb C}M_2(\mathbb C)\cong M_4(\mathbb C)\), with real dimension \(32\). Its Hermitian part has real dimension \(16\).

**Optional real-algebra bridge.** Starting instead with the unrestricted real tensor product of two \(\mathrm{Cl}(3,0)\) copies gives dimension \(64\) and initially independent \(I_A,I_B\). The central projector

\[
E=\frac12(1-I_AI_B)
\]

satisfies

\[
E^2=E,\qquad I_AE=I_BE,\qquad (I_AE)^2=-E.
\]

Restrict to the ideal selected by \(E\), where \(E\) acts as the identity. This identifies the two imaginary units and leaves the required \(32\) real dimensions. In the displayed matrix representation, the identification is already made and \(E=1_4\). This standard GA construction is the two-subsystem version of the correlator in Havel and Doran [1, equation (3.19)].

We will use the explicit Pauli representation to keep the composite structure visible. Local spatial rotors retain their meaning. A general entangling joint unitary need not factor into local rotors and is not an ordinary rotation of one three-dimensional vector.

## 6.2 What can a local observer determine about a joint state?

Every Hermitian, trace-one joint operator has the expansion

\[
\boxed{
\rho_{AB}=\frac14\left[
1_4+\sum_i r_i e_i^A+\sum_j s_j e_j^B
+\sum_{ij}T_{ij}e_i^Ae_j^B
\right].
}
\]

The \(3+3+9=15\) real coefficients are measurable expectations:

\[
r_i=\operatorname{tr}(\rho_{AB}e_i^A),\quad
s_j=\operatorname{tr}(\rho_{AB}e_j^B),\quad
T_{ij}=\operatorname{tr}(\rho_{AB}e_i^Ae_j^B).
\]

Not every choice of these coefficients is a state; positivity of \(\rho_{AB}\) remains a constraint. We consider positive operators throughout.

For unit measurement axes \(\mathbf a,\mathbf b\), and outcomes
\(\alpha,\beta\in\{+1,-1\}\), multiply the two local projectors and take the trace:

\[
\boxed{
p_{\alpha\beta}(\mathbf a,\mathbf b)
=\frac14\left[
1+\alpha\,\mathbf a\cdot\mathbf r
+\beta\,\mathbf b\cdot\mathbf s
+\alpha\beta\,\mathbf a^TT\mathbf b
\right].
}
\]

Summing over Bob's outcome eliminates both terms containing \(\beta\). Alice's probabilities depend only on \(\mathbf r\); her measurements alone cannot determine \(T\).

This motivates the **reduced state**. It is the unique operator satisfying, for every local observable \(A\),

\[
\operatorname{tr}_{AB}[\rho_{AB}(A\otimes1_2)]
=\operatorname{tr}_A(\rho_AA).
\]

Using \(\operatorname{tr}\sigma_i=0\) and \(\operatorname{tr}1_2=2\),

\[
\boxed{
\rho_A=\operatorname{tr}_B\rho_{AB}
=\frac12(1_2+\mathbf r\cdot\boldsymbol\sigma),
\qquad
\rho_B=\frac12(1_2+\mathbf s\cdot\boldsymbol\sigma).
}
\]

The partial trace keeps the identity sector of the ignored factor, with its trace factor of two. It describes the statistics available to a local observer. It does not itself measure, destroy, or physically remove the other spin [3, section 2.3.1].

Trace orthogonality of the sixteen joint basis elements gives another useful projection:

\[
\boxed{
\mathcal P_{AB}:=\operatorname{tr}\rho_{AB}^2
=\frac14\left(1+|\mathbf r|^2+|\mathbf s|^2+\|T\|_F^2\right),
}
\]

where \(\|T\|_F^2=\sum_{ij}T_{ij}^2\). Meanwhile,
\(\mathcal P_A=(1+|\mathbf r|^2)/2\) and
\(\mathcal P_B=(1+|\mathbf s|^2)/2\). For a pure joint state,

\[
|\mathbf r|^2+|\mathbf s|^2+\|T\|_F^2=3.
\]

This is exact quadratic accounting of purity in local and joint coefficients. It is not a definition of an additive entropy or a universal amount of information.

To identify correlations beyond a product state, define

\[
\boxed{\Gamma=T-\mathbf r\mathbf s^T.}
\]

Expanding \(\rho_A\otimes\rho_B\) shows that \(\Gamma=0\) exactly when the state is a product. A nonzero \(\Gamma\) means correlation, but does not by itself mean entanglement.

Local rotors act separately on the two sets of spin axes. If their three-dimensional rotations are \(O_A,O_B\in SO(3)\), then

\[
\mathbf r\mapsto O_A\mathbf r,\qquad
\mathbf s\mapsto O_B\mathbf s,\qquad
T\mapsto O_ATO_B^T.
\]

Local rotations can reorient the correlation pattern. They preserve its singular values and Frobenius norm, as well as both local purities.

## 6.3 When does local mixedness certify entanglement?

A pure product ket factors as \(|u\rangle_A\otimes|v\rangle_B\).
A mixed state is **separable** if it can be written

\[
\rho_{AB}=\sum_\lambda p_\lambda
\rho_A^{(\lambda)}\otimes\rho_B^{(\lambda)},
\qquad p_\lambda\ge0,\qquad\sum_\lambda p_\lambda=1.
\]

It is entangled if no such decomposition exists. The definition concerns the state, not a preferred ensemble used to describe it. An entangled-ket decomposition of a mixed state does not establish that the state is entangled.

For the four-amplitude pure state of section 6.1, collect the coefficients into a matrix with rows indexed by \(A\) and columns by \(B\):

\[
W=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
\]

Direct reduction gives

\[
\rho_A=WW^\dagger,\qquad
\rho_B=W^TW^*.
\]

The transpose in the second formula follows from the declared index order. Both reduced states have the same nonzero eigenvalues. Indeed, a singular-value decomposition of \(W\) yields the Schmidt form

\[
|\psi\rangle
=\sqrt p\,|a_0b_0\rangle
+\sqrt{1-p}\,|a_1b_1\rangle,
\qquad 0\le p\le1,
\]

with orthonormal local bases. The eigenvalues of each reduced state are \(p,1-p\) [1, equations (3.28)–(3.29); 3, section 2.4].

The ket factors exactly when \(W\) has rank one, equivalently \(ad-bc=0\). For a normalized pure state, the standard pure-state concurrence is

\[
\mathcal C=2|ad-bc|.
\]

Since

\[
\det\rho_A=|ad-bc|^2=\frac{1-|\mathbf r|^2}{4},
\]

we obtain

\[
\boxed{
\mathcal C^2=1-|\mathbf r|^2=1-|\mathbf s|^2,
\qquad
1-\mathcal P_A=1-\mathcal P_B=\frac{\mathcal C^2}{2}.
}
\]

Thus, **given a pure joint state**, local loss of Bloch length measures its entanglement. A product has \(\mathcal C=0\); maximal entanglement has \(\mathcal C=1\) and maximally mixed local states. This is the familiar pure-state relation, expressed in the local geometry [2].

The premise matters. If joint purity is unknown, local mixedness can also arise from independent preparation noise or ordinary correlated randomness. Section 6.6 will give three explicit states with identical local density operators and different entanglement.

There is also a direct bridge to [chapter 4](04-uncertainty.md). For Alice's dimensionless observables \(\mathbf u\cdot\boldsymbol\sigma\) and \(\mathbf v\cdot\boldsymbol\sigma\), its full uncertainty gap becomes

\[
\boxed{\mathcal U_{\mathbf u,\mathbf v}
=|\mathbf u\wedge\mathbf v|^2\mathcal C^2
\quad\text{when the joint state is pure}.}
\]

Nonparallel local observables can therefore diagnose entanglement through their full uncertainty gap if joint purity is independently known. Parallel observables have zero area and give no such diagnostic. This is a consequence of two already derived identities, not a separate uncertainty principle.

## 6.4 Anchor: how does a pure pair lose and recover local spin direction?

Start from \(|00\rangle\), and choose the time-independent interaction

\[
H_{\mathrm{int}}=\frac{\hbar\kappa}{2}X_AY_B,
\qquad \kappa>0,\qquad \theta=\kappa t.
\]

Here \(X_A=e_x^A\), \(Y_B=e_y^B\), and \(\kappa\) has units of inverse time. This is a specified Hamiltonian model, not a coupling law derived from GA.

Let \(K=X_AY_B\). It is Hermitian, \(K^2=1_4\), and
\(K|00\rangle=i|11\rangle\). Expanding its exponential into even and odd powers gives

\[
U(t)=\cos\frac\theta2\,1_4-i\sin\frac\theta2\,K,
\]

and therefore

\[
\boxed{
|\psi_\theta\rangle
=\cos\frac\theta2\,|00\rangle
+\sin\frac\theta2\,|11\rangle.
}
\]

The plus sign is fixed by \(Y|0\rangle=i|1\rangle\). The pair is pure at every time. Taking local and joint expectations gives

\[
\begin{aligned}
\mathbf r&=\mathbf s=\cos\theta\,e_z,\\
T&=\operatorname{diag}(\sin\theta,-\sin\theta,1),\\
\Gamma&=\operatorname{diag}(\sin\theta,-\sin\theta,\sin^2\theta).
\end{aligned}
\]

For example, \(ZZ\) has eigenvalue \(+1\) on both occupied basis states, whereas \(XX\) exchanges them and \(YY\) exchanges them with a minus sign. These operations give \(T_{zz}=1\), \(T_{xx}=\sin\theta\), and \(T_{yy}=-\sin\theta\).

Consequently,

\[
\mathcal P_A=\mathcal P_B=\frac{1+\cos^2\theta}{2},
\qquad \mathcal C=|\sin\theta|.
\]

| Interaction angle | Joint state | Each local Bloch vector | Each local purity | Concurrence |
|---|---|---|---|---|
| \(0\) | \(\lvert00\rangle\) | \(+e_z\) | \(1\) | \(0\) |
| \(\pi/2\) | \(\lvert\Phi^+\rangle=(\lvert00\rangle+\lvert11\rangle)/\sqrt2\) | \(0\) | \(1/2\) | \(1\) |
| \(\pi\) | \(\lvert11\rangle\) | \(-e_z\) | \(1\) | \(0\) |

At the midpoint, every local spin axis gives equal probabilities. Nevertheless, the pair has the definite correlations \(XX=+1\), \(YY=-1\), and \(ZZ=+1\). One Bloch vector cannot encode these joint facts.

The purity accounting makes the redistribution explicit:

\[
|\mathbf r|^2+|\mathbf s|^2=2\cos^2\theta,
\qquad
\|T\|_F^2=1+2\sin^2\theta.
\]

Their sum remains \(3\). Joint unitary evolution has moved the state through configurations with different amounts of locally accessible polarization. At \(\theta=\pi\), the local states are pure again. Reduced mixing can therefore arise and reverse while the complete pair remains pure; no irreversible loss of global purity is required.

## 6.5 What breaks the single-spin rotation equation?

The anchor's Bloch vector changes length. To locate the term responsible, take a general two-qubit Hamiltonian, dropping an irrelevant scalar multiple of the identity:

\[
H=\frac{\hbar}{2}\left[
\boldsymbol\Omega_A\cdot\boldsymbol\sigma^A
+\boldsymbol\Omega_B\cdot\boldsymbol\sigma^B
+\sum_{ij}G_{ij}\sigma_i^A\sigma_j^B
\right].
\]

The coefficients are real and have units of inverse time; they may depend smoothly on time. Write \(\mathbf g_j\) for column \(j\) of \(G\), and \(\mathbf t_j\) for column \(j\) of \(T\). Both are vectors in Alice's coefficient space, indexed by Bob's axis \(j\).

Apply Ehrenfest's equation to the fixed local observable \(\sigma_k^A\). Bob's local Hamiltonian commutes with it. The other terms give

\[
\dot r_k=(\boldsymbol\Omega_A\times\mathbf r)_k
+\sum_{ij\ell}G_{ij}\epsilon_{ki\ell}T_{\ell j}.
\]

The same commutator-to-wedge conversion used in chapter 5 now gives

\[
\dot{\mathbf r}
=\boldsymbol\Omega_A\times\mathbf r
+\sum_j\mathbf g_j\times\mathbf t_j.
\]

Substitute \(T=\mathbf r\mathbf s^T+\Gamma\), and let
\(\boldsymbol\Gamma_j\) be column \(j\) of \(\Gamma\):

\[
\boxed{
\dot{\mathbf r}
=(\boldsymbol\Omega_A+G\mathbf s)\times\mathbf r
+\sum_j\mathbf g_j\times\boldsymbol\Gamma_j.
}
\]

In Alice's GA, each cross product is the dual of a bivector:
\(\mathbf g_j\times\boldsymbol\Gamma_j=-I_A(\mathbf g_j\wedge\boldsymbol\Gamma_j)\). The first term is tangent to a sphere of constant \(|\mathbf r|\), just as in chapter 5. It includes the field generated by Bob's mean polarization. The connected-correlation term need not be perpendicular to \(\mathbf r\).

Differentiate \(\mathcal P_A=(1+|\mathbf r|^2)/2\):

\[
\boxed{
\frac{d\mathcal P_A}{dt}
=\mathbf r\cdot\dot{\mathbf r}
=\sum_j
\mathbf r\cdot
(\mathbf g_j\times\boldsymbol\Gamma_j).
}
\]

This equation separates rotation from change of local purity. A locally applied field only rotates Alice's vector. An interaction can change its length through joint correlations. The equation is not closed in \(\rho_A\): knowledge of Alice's state and the Hamiltonian does not in general supply the missing joint \(T\).

For the anchor, \(G_{xy}=\kappa\) is the only nonzero coupling. Thus
\(\mathbf g_y=\kappa e_x\) and
\(\boldsymbol\Gamma_y=-\sin\theta\,e_y\), giving

\[
\dot{\mathbf r}=-\kappa\sin\theta\,e_z,\qquad
\dot{\mathcal P}_A=-\kappa\sin\theta\cos\theta.
\]

At the initial product state, \(\Gamma=0\), so the first purity derivative vanishes. That does not prevent entanglement from starting:

\[
\mathcal P_A(t)=1-\frac{\kappa^2t^2}{2}+O(t^4).
\]

The first change is quadratic. At maximal entanglement, \(\mathbf r=0\), and the purity derivative again vanishes; the state is at the minimum possible local purity.

Connected correlation is the relevant quantity in this equation, including in mixed joint states. Neither \(\Gamma\ne0\) nor \(\dot{\mathcal P}_A\ne0\) is an entanglement certificate without further assumptions. Exercise 4 supplies an explicitly separable state with a nonzero instantaneous purity derivative.

## 6.6 First contrast: can three different joint states look identical locally?

Compare the Bell state with a correlated mixture of two product states and with two independent maximally mixed spins:

\[
\rho_{\mathrm{Bell}}=|\Phi^+\rangle\langle\Phi^+|,
\qquad
\rho_{\mathrm{cl}}=\frac12\left(|00\rangle\langle00|+|11\rangle\langle11|\right),
\qquad
\rho_{\mathrm{ind}}=\frac14\,1_4.
\]

All three have \(\rho_A=\rho_B=1_2/2\).

| Joint state | \(T\) | Joint purity | Structure |
|---|---|---|---|
| \(\rho_{\mathrm{Bell}}\) | \(\operatorname{diag}(1,-1,1)\) | \(1\) | Entangled |
| \(\rho_{\mathrm{cl}}\) | \(\operatorname{diag}(0,0,1)\) | \(1/2\) | Separable and correlated |
| \(\rho_{\mathrm{ind}}\) | \(0\) | \(1/4\) | Product of two mixed states |

Both the first and second states always give matching \(Z\) outcomes. Their transverse correlations differ. No local measurement on one spin alone can distinguish the three states, even on independently prepared copies.

How much joint data suffices to certify entanglement here? The Bell projector expands as

\[
P_{\Phi^+}=\frac14(1_4+X_AX_B-Y_AY_B+Z_AZ_B).
\]

Its overlap with any state is

\[
F_{\Phi^+}:=\operatorname{tr}(\rho_{AB}P_{\Phi^+})
=\frac14(1+T_{xx}-T_{yy}+T_{zz}).
\]

For a product state with local Bloch vectors \(\mathbf a,\mathbf b\), set
\(D=\operatorname{diag}(1,-1,1)\). Then

\[
F_{\Phi^+}=\frac14(1+\mathbf a\cdot D\mathbf b)
\le\frac14(1+|\mathbf a||\mathbf b|)
\le\frac12.
\]

Linearity extends the bound to every separable mixture. Therefore

\[
\boxed{F_{\Phi^+}>\frac12\quad\Longrightarrow\quad
\rho_{AB}\text{ is entangled}.}
\]

Three calibrated correlation measurements provide this sufficient test within the two-qubit model. The proof does not require a full reconstruction of the density operator.

For the anchor over \(0\le\theta\le\pi\),
\(F_{\Phi^+}=(1+\sin\theta)/2\), so it detects every entangled member of that interval. It is not a complete test: the orthogonal Bell state
\(|\Phi^-\rangle=(|00\rangle-|11\rangle)/\sqrt2\) is maximally entangled but has \(F_{\Phi^+}=0\). Failing one witness does not prove separability.

## 6.7 Second contrast: can a remote measurement change Alice's state?

The answer depends on whether Alice conditions on Bob's recorded outcome.
Let Bob measure a unit axis \(\mathbf b\), with projector
\(P_{\beta\mathbf b}=(1_2+\beta\mathbf b\cdot\boldsymbol\sigma)/2\).
The unnormalized state associated with outcome \(\beta\) is

\[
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
\]

Its trace is the outcome probability,

\[
p_\beta=\frac12(1+\beta\mathbf s\cdot\mathbf b).
\]

If \(p_\beta>0\), divide by it:

\[
\boxed{
\mathbf r_{A|\beta,\mathbf b}
=\frac{\mathbf r+\beta T\mathbf b}
{1+\beta\mathbf s\cdot\mathbf b}.
}
\]

The conditional Bloch vector directly samples the joint correlation tensor. A zero-probability outcome has no normalized conditional state.

For \(|\Phi^+\rangle\), \(\mathbf r=\mathbf s=0\), \(T=D\), and each outcome has probability \(1/2\). Bob's \(Z\) measurement produces Alice's conditional states \(+z,-z\); his \(X\) measurement produces \(+x,-x\). A \(Y\) measurement gives the opposite signs because \(D e_y=-e_y\). Equivalently, conditioning on a general Bob ket prepares its complex conjugate on Alice, in the chosen basis.

In every case, Alice's state averaged over the unavailable label remains

\[
\sum_\beta p_\beta\rho_{A|\beta,\mathbf b}=\frac12\,1_2.
\]

Alice can sort her data into the corresponding ensembles after receiving Bob's outcome record. Bob cannot control which individual outcome occurs, and Alice cannot infer his axis choice from her unconditioned local statistics [3, sections 2.5.2–2.5.3].

The invariance is more general than projective measurements. Model a local, nonselective operation on Bob by operators \(M_k\) satisfying
\(\sum_kM_k^\dagger M_k=1_2\), with all outcomes retained:

\[
\rho'_{AB}=\sum_k(1_2\otimes M_k)\rho_{AB}
(1_2\otimes M_k^\dagger).
\]

For any Alice observable \(A\), cyclicity of the full trace gives

\[
\begin{aligned}
\operatorname{tr}[\rho'_{AB}(A\otimes1_2)]
&=\sum_k\operatorname{tr}[
\rho_{AB}(A\otimes M_k^\dagger M_k)]\\
&=\operatorname{tr}[\rho_{AB}(A\otimes1_2)].
\end{aligned}
\]

Thus \(\rho'_A=\rho_A\). Trace preservation and the inclusion of all outcomes are the assumptions doing the work [4]. Postselection can change a conditional state, but using it requires knowing which outcome was retained.

Bob's operation may still change the joint state: an unrecorded \(Z\) measurement sends \(\rho_{\mathrm{Bell}}\) to \(\rho_{\mathrm{cl}}\), removing its \(XX\) and \(YY\) correlations. That is a physical change in the pair. Simply taking a partial trace is a description of restricted access; it is not that physical measurement.

## 6.8 Which part of the geometry will matter next?

The local rotor still answers questions about rotations of one spin. To answer joint questions, we needed two commuting observable algebras, a common complex structure, and additional correlation coefficients. Reduction discards access to those coefficients; interaction can make the local dynamics depend on them.

[Chapter 2](02-meaning-of-phase.md) compared phases along paths of quantum states. The final chapter will instead allow a phase convention to vary over physical space and time, and ask which connection makes derivatives compatible with that freedom. That will return to electromagnetism through the operator framework of [chapter 3](03-squaring-operators.md), with the two uses of curvature kept distinct.

## Six exercises

1. **Prediction — follow the anchor.** Starting with \(K=X_AY_B\), derive \(U(t)\) and \(|\psi_\theta\rangle\), including the sign of the second amplitude. Compute \(\rho_A,\rho_B,T,\Gamma\), both local purities, the joint purity, and \(\mathcal C\). Explain the states at \(\theta=0,\pi/2,\pi\), and verify the quadratic purity accounting.

2. **Derivation — separate the algebra sectors.** Verify the commuting local copies and their common pseudoscalar. In the unrestricted real tensor product, prove the three displayed identities for \(E\). Starting from trace orthogonality, derive the joint measurement probabilities, reduced states, and joint purity formula. Show that \(\Gamma=0\) exactly characterizes product states and derive the transformation of \(T\) under two local rotations.

3. **Translation and assumption check — read entanglement from a pure state.** For arbitrary normalized complex \(a,b,c,d\), derive \(\rho_A=WW^\dagger\), \(\rho_B=W^TW^*\), the Schmidt form, and \(\mathcal C^2=1-|\mathbf r|^2=1-|\mathbf s|^2\). Show that local unitaries preserve \(\mathcal C\). Combine this with chapter 4's uncertainty gap, and state exactly when the gap diagnoses entanglement.

4. **Transfer — identify the radial motion.** Derive the general equation for \(\dot{\mathbf r}\) and the connected-correlation expression for \(\dot{\mathcal P}_A\). Apply them to the anchor and obtain its initial quadratic purity loss. Then consider the explicitly separable initial state
   \(\rho_*=(|00\rangle\langle00|+|++\rangle\langle++|)/2\), where \(|+\rangle=|+x\rangle\), under \(H_*=\hbar\kappa Y_AX_B/2\). Find \(\dot{\mathbf r}\) and \(\dot{\mathcal P}_A\) at that instant. What inference does this counterexample exclude?

5. **Counterexample — test joint information.** Calculate the local states, \(T\), and joint purity of \(\rho_{\mathrm{Bell}},\rho_{\mathrm{cl}},\rho_{\mathrm{ind}}\). Derive the Bell projector and the separable overlap bound. Evaluate the witness for the anchor and for \(|\Phi^-\rangle\), and explain both what the witness certifies and what it can miss.

6. **Conditional measurements — retain or discard the record.** Derive the general unnormalized conditional state, its probability, and its Bloch vector when that probability is positive. Work out Bob's \(Z,X,Y\) measurements on \(|\Phi^+\rangle\), including Alice's signs and the averaged state. Prove the general nonselective invariance of \(\rho_A\), and explain why Bob's unrecorded \(Z\) measurement changes the Bell joint state although taking a partial trace is not a measurement.

Complete derivations are in the [six worked solutions](solutions/06-combining-systems-solutions.md).

## Sources and scope

The composite GA construction, Schmidt decomposition, pure-state concurrence, reductions, and local-operation invariance are established theory. The organization around local versus joint algebra sectors, and the use of the purity-rate equation to connect earlier chapters, are expository choices. No new physical law or research priority is claimed.

1. T. F. Havel and C. Doran, [*Geometric Algebra in Quantum Information Processing*](https://arxiv.org/abs/quant-ph/0004031), arXiv:quant-ph/0004031, revised 2001. Equation (3.19) identifies the common imaginary structure; equations (3.28)–(3.29) give the singular-value/Schmidt bridge.
2. W. K. Wootters, [*Entanglement of Formation of an Arbitrary State of Two Qubits*](https://doi.org/10.1103/PhysRevLett.80.2245), *Physical Review Letters* **80**, 2245–2248 (1998); [author preprint](https://arxiv.org/abs/quant-ph/9709029). Equations (6)–(8) discuss pure-state concurrence; the article separately treats mixed states.
3. J. Preskill, [*Quantum Information, Chapter 2: Foundations I*](https://www.preskill.caltech.edu/ph219/chap2_15.pdf), updated 2015. Sections 2.3–2.5 cover reductions, Schmidt decomposition, ensemble preparation, and local statistics.
4. J. Preskill, [*Quantum Information, Chapter 3: Foundations II*](https://www.preskill.caltech.edu/ph219/chap3_15.pdf), updated 2015. Generalized measurements and quantum channels supply the operator-sum description used in section 6.7.

The exact checks in [check_q7.py](check_q7.py) verify the finite-dimensional identities and examples. They do not derive the quantum composition or measurement postulates, establish a complete mixed-state entanglement test, specify an experimental interaction, or measure teaching effectiveness.
