# Chapter 5 — worked solutions

These solutions use the [chapter's definitions](../05-evolution.md) and the shared [conventions](../conventions.md). The identity operator is written \(1\); \(I\) is the GA pseudoscalar and \(i\) its scalar complex image in the matrix representation.

## 1. Prediction: one orbit, several kinds of change

For \(H=h_0+\hbar\omega Z/2\), the scalar phase cancels from the density conjugation. In the \(Z\) basis,

\[
U(t)=e^{-ih_0t/\hbar}
\begin{pmatrix}
e^{-i\omega t/2}&0\\0&e^{i\omega t/2}
\end{pmatrix},
\qquad
\rho_0=\frac12\begin{pmatrix}1&\eta\\\eta&1\end{pmatrix}.
\]

Therefore

\[
\rho(t)=\frac12
\begin{pmatrix}
1&\eta e^{-i\omega t}\\
\eta e^{i\omega t}&1
\end{pmatrix}
=\frac12[1+\eta(\cos\omega t\,X+\sin\omega t\,Y)].
\]

The plus-\(x\) projector is \(P_{+x}=(1+X)/2\), so
\[
p_{+x}=\operatorname{tr}(\rho P_{+x})
=\frac{1+\eta\cos\omega t}{2}.
\]

| Time | \(\mathbf r(t)\) | \(p_{+x}(t)\) |
|---|---|---|
| \(0\) | \(\eta e_1\) | \((1+\eta)/2\) |
| \(\pi/(2\omega)\) | \(\eta e_2\) | \(1/2\) |
| \(\pi/\omega\) | \(-\eta e_1\) | \((1-\eta)/2\) |
| \(2\pi/\omega\) | \(\eta e_1\) | \((1+\eta)/2\) |

The eigenvalues are \((1\pm\eta)/2\), independent of time. Consequently
\(\operatorname{tr}\rho^2=(1+\eta^2)/2\).
Because \(\langle Z\rangle=0\),
\[
\langle H\rangle=h_0,\qquad
\langle H^2\rangle=h_0^2+\frac{\hbar^2\omega^2}{4},
\qquad
(\Delta H)^2=\frac{\hbar^2\omega^2}{4}.
\]

Let \(c=\cos\omega t,s=\sin\omega t\). The chapter 4 formulas give
\[
V_X=1-\eta^2c^2,\quad V_Y=1-\eta^2s^2,
\quad C_{XY}=-\eta^2cs,\quad M_{XY}=\langle Z\rangle=0.
\]
Thus
\[
\begin{aligned}
\mathcal U_{XY}
&=(1-\eta^2c^2)(1-\eta^2s^2)-\eta^4c^2s^2\\
&=1-\eta^2(c^2+s^2)=1-\eta^2.
\end{aligned}
\]

The squared displacement is
\[
|\mathbf r(t)-\mathbf r_0|^2
=\eta^2[(c-1)^2+s^2]
=4\eta^2\sin^2(\omega t/2).
\]
Chapter 1 therefore gives
\[
D(\rho_0,\rho(t))=\eta|\sin(\omega t/2)|.
\]
At half a turn the distance is \(\eta\). For \(0\le\eta<1\), both eigenvalues are positive, so the two mixed states have overlapping full supports and cannot be orthogonal. At \(\eta=1\), their supports are the orthogonal rays \(+x,-x\), and \(D=1\).

The energy probabilities do not change: the diagonal entries stay \(1/2\). The transverse coherence changes its phase, and its magnitude \(\eta/2\) determines the oscillation contrast.

## 2. Derivation: the generator and the rotation plane

Write \(K=\dot U U^\dagger\). Differentiation of \(UU^\dagger=1\) gives \(K^\dagger=U\dot U^\dagger=-K\). Hence
\[
H^\dagger=(i\hbar K)^\dagger=-i\hbar K^\dagger=H.
\]
Right multiplication by \(U\) yields \(\dot U=-iHU/\hbar\), and its adjoint is \(\dot U^\dagger=iU^\dagger H/\hbar\). Substitution into the product derivative gives
\[
\dot\rho
=\dot U\rho_0U^\dagger+U\rho_0\dot U^\dagger
=-\frac{i}{\hbar}(H\rho-\rho H).
\]

For \(H=h_0+\hbar\boldsymbol\Omega\cdot\boldsymbol\sigma/2\), set
\(\dot\phi_0=h_0/\hbar\) and \(U=e^{-i\phi_0}R\). The scalar terms cancel from \(i\hbar\dot U=HU\), leaving
\[
\dot R=-\frac{i}{2}(\boldsymbol\Omega\cdot\boldsymbol\sigma)R
\ \longleftrightarrow\
-\frac12 I\boldsymbol\Omega R.
\]
The bivector has reverse \(-I\boldsymbol\Omega\), so the derivative of \(\widetilde R R\) is zero. Starting with \(R(0)=1\), it stays a unit rotor.

Then
\[
\begin{aligned}
\dot{\mathbf r}
&=\dot R\mathbf r_0\widetilde R
+R\mathbf r_0\dot{\widetilde R}\\
&=-\frac I2(\boldsymbol\Omega\mathbf r-\mathbf r\boldsymbol\Omega)\\
&=-I(\boldsymbol\Omega\wedge\mathbf r)
=-I^2(\boldsymbol\Omega\times\mathbf r)
=\boldsymbol\Omega\times\mathbf r.
\end{aligned}
\]
Its scalar product with \(\mathbf r\) vanishes, proving length conservation. The factor \(1/2\) in the rotor generator becomes a full angular velocity after the two sides of the sandwich are differentiated.

The phase \(e^{-i\phi_0}\) shifts both ket amplitudes equally. In the even-state convention,
\[
S_\psi(t)=R(t)S_\psi(0)e^{-I e_3\phi_0}.
\]
Because \(e_3|+z\rangle=|+z\rangle\), the rightmost factor produces the required scalar phase. The three-dimensional rotor \(R\) and the generally non-even central factor \(e^{-I\phi_0}\) play different roles.

Differentiable unitary dynamics was assumed at the start. The derivation identifies its Hermitian generator; it does not derive the state postulate, Born rule, isolation assumption, or physical choice of \(H\).

## 3. Translation: conservation and the two pictures

Differentiate the expectation and use trace cyclicity:
\[
\begin{aligned}
\frac{d}{dt}\langle A\rangle
&=\operatorname{tr}(\dot\rho A)+\operatorname{tr}(\rho\,\partial_t A)\\
&=-\frac{i}{\hbar}\operatorname{tr}[(H\rho-\rho H)A]
+\langle\partial_t A\rangle\\
&=\frac{i}{\hbar}\langle[H,A]\rangle
+\langle\partial_t A\rangle.
\end{aligned}
\]
For fixed \(H,A\), a zero commutator makes every expectation constant. Conversely, constancy for every initial pure state implies that the Hermitian \(i[H,A]\) has zero expectation in each of its eigenstates, so every eigenvalue is zero. Therefore \([H,A]=0\).

For the counterexample to an inference from only one state, take
\[
H=\frac{\hbar\omega}{2}Z,\quad \omega\ne0,
\qquad \rho=P_{+z}.
\]
The state is stationary and \(\langle X\rangle=0\) at every time, even though
\([H,X]=i\hbar\omega Y\ne0\).
The zero expectation comes from the state, not from the commutator operator vanishing.

With \(c_2=\cos(\omega t/2),s_2=\sin(\omega t/2)\),
\[
\begin{aligned}
X_H
&=(c_2+iZs_2)X(c_2-iZs_2)\\
&=(c_2^2-s_2^2)X-2c_2s_2Y\\
&=X\cos\omega t-Y\sin\omega t.
\end{aligned}
\]
Here \(ZX=iY\), \(XZ=-iY\), and \(ZXZ=-X\). Its expectation in the anchor's fixed \(\rho_0\) is \(\eta\cos\omega t\), as in the Schrödinger calculation.

For a varying \(\omega(t)\), all the \(Z\)-Hamiltonians commute. Let
\(\Theta(t)=\int_0^t\omega(s)\,ds\). An initial \(+z\) ket becomes
\[
|\psi(t)\rangle=e^{-i\Theta(t)/2}|+z\rangle.
\]
The density remains \(P_{+z}\) and purity stays one. Its instantaneous energy and rate of change are
\[
\langle H(t)\rangle=\frac{\hbar\omega(t)}2,
\qquad
\frac{d}{dt}\langle H\rangle=\frac{\hbar\dot\omega(t)}2.
\]
This is \(\langle\partial_t H\rangle\). Unitarity preserves the state spectrum, while the external change of the Hamiltonian changes its energy eigenvalue.

## 4. Counterexample: energy spread without density motion

Put \(B_\Omega=\boldsymbol\Omega\cdot\boldsymbol\sigma\) temporarily. Its square is \(B_\Omega^2=|\boldsymbol\Omega|^2 1\), and its mean is \(\boldsymbol\Omega\cdot\mathbf r\). The scalar shift \(h_0\) cancels from the variance:
\[
(\Delta H)^2
=\frac{\hbar^2}{4}
\left[|\boldsymbol\Omega|^2-(\boldsymbol\Omega\cdot\mathbf r)^2\right].
\]
The cross-product norm gives
\[
|\dot{\mathbf r}|^2
=|\boldsymbol\Omega|^2|\mathbf r|^2
-(\boldsymbol\Omega\cdot\mathbf r)^2.
\]
Subtracting proves
\[
\frac{4(\Delta H)^2}{\hbar^2}
-|\dot{\mathbf r}|^2
=|\boldsymbol\Omega|^2(1-|\mathbf r|^2).
\]
No constant-\(H\) assumption was used; this is an instantaneous identity.

For \(\boldsymbol\Omega=\omega e_3\) and \(\rho_\parallel=(1+\eta Z)/2\),
\[
\dot{\mathbf r}=0,\qquad
\langle H\rangle=h_0+\frac{\hbar\omega\eta}{2},\qquad
(\Delta H)^2=\frac{\hbar^2\omega^2}{4}(1-\eta^2).
\]
The mixture's two energy outcomes have probabilities \((1\pm\eta)/2\). They need not produce a changing density operator. At \(\eta=0\), the maximally mixed state has the largest possible energy variance for this Hamiltonian, \(\hbar^2\omega^2/4\), and still does not move.

Differentiability gives
\(\mathbf r(t+\epsilon)-\mathbf r(t)=\epsilon\dot{\mathbf r}+o(\epsilon)\).
Using the exact qubit trace-distance formula,
\[
v_D=\lim_{\epsilon\downarrow0}
\frac{|\epsilon\dot{\mathbf r}+o(\epsilon)|}{2\epsilon}
=\frac{|\dot{\mathbf r}|}{2}.
\]
Since \(|\mathbf r|\le1\), the variance identity yields
\(v_D\le\Delta H/\hbar\).
For \(\boldsymbol\Omega\ne0\), equality is equivalent to \(|\mathbf r|=1\). This includes stationary pure eigenstates, for which both sides are zero. For \(\boldsymbol\Omega=0\), \(H=h_0(t)1\), and both sides vanish for every state.

The positive mixedness contribution is a property of \(\rho\), not a reconstruction of its preparation. As chapter 1 showed, many ensembles can yield the same density; a subsystem of an entangled state can yield it as well. The identity does not distinguish those origins.

## 5. Assumption check: pure-state speed and target reachability

Normalization makes \(\langle\psi|\dot\psi\rangle\) purely imaginary. The part of the tangent parallel to \(|\psi\rangle\) therefore changes only its phase. Schrödinger evolution gives
\[
(1-|\psi\rangle\langle\psi|)|\dot\psi\rangle
=-\frac{i}{\hbar}(H-\langle H\rangle)|\psi\rangle.
\]
Its squared norm is
\[
\langle\dot\psi|\dot\psi\rangle
-|\langle\psi|\dot\psi\rangle|^2
=\frac{\langle H^2\rangle-\langle H\rangle^2}{\hbar^2}.
\]
Thus the metric speed is \(ds/dt=\Delta H/\hbar\), with the metric used in chapter 2.

For a qubit the Bloch sphere has metric radius \(1/2\). If the Bloch endpoints are separated by angle \(\gamma\), the shortest length is \(\gamma/2\), and the overlap magnitude is \(\cos(\gamma/2)\). The actual length is at least the shortest length, proving
\[
\arccos|\langle\psi_0|\psi_T\rangle|
\le\int_0^T\frac{\Delta H(t)}{\hbar}\,dt.
\]
With constant \(H\), its first two moments and variance are constant. Orthogonal endpoints have distance \(\pi/2\), giving \(T_\perp\ge\pi\hbar/(2\Delta H)\) when \(\Delta H>0\).

For the pure equatorial anchor,
\[
|\langle\psi_0|\psi_t\rangle|=|\cos(\omega t/2)|,
\qquad \Delta H=\frac{\hbar\omega}{2}.
\]
For \(0\le t\le\pi/\omega\), the endpoint distance is \(\omega t/2\), equal to the accumulated length. At \(t=\pi/\omega\) the endpoints are orthogonal and the bound is attained. Longer traversal can add length without increasing endpoint distance.

For a general initial polar angle, the Bloch scalar product is
\[
\mathbf n_0\cdot\mathbf n(t)
=\cos^2\theta+\sin^2\theta\cos\omega t.
\]
The pure-state transition probability is half of one plus this product:
\[
p_{\rm surv}(t)
=1-\sin^2\theta\sin^2(\omega t/2).
\]
For \(\theta=\pi/3\),
\[
\Delta H=\frac{\sqrt3\,\hbar\omega}{4},
\qquad
\min_t p_{\rm surv}=\frac14,
\qquad
T_\perp\ge\frac{2\pi}{\sqrt3\,\omega}
\quad\text{if orthogonalization were to occur}.
\]
The positive minimum proves that it never occurs for this fixed orbit. The speed bound constrains possible target-reaching times; it does not supply a reachable target. For \(\theta=0,\pi\), energy variance is zero and the ray is stationary, so the quotient defining the bound is not used.

Finally, for a fixed observable,
\[
\left|\frac{d}{dt}\langle A\rangle\right|
=\frac{|\langle[H,A]\rangle|}{\hbar}
\le\frac{2\Delta H\,\Delta A}{\hbar}.
\]
When the left-hand side is nonzero, divide to obtain
\[
\tau_A=\frac{\Delta A}{|d\langle A\rangle/dt|},
\qquad
\tau_A\Delta H\ge\frac{\hbar}{2}.
\]
If the derivative is zero, this finite time-scale definition is unavailable. The bound itself still holds. It is a bound on a rate of change of an expectation, not a relation involving a newly assumed time observable.

## 6. Transfer: composition order and a magnetic realization

Using \(ZX=iY\) and \(XZ=-iY\),
\[
\begin{aligned}
U_zU_x
&=\frac12(1-iZ)(1-iX)
=\frac12[1-i(X+Y+Z)],\\
U_xU_z
&=\frac12(1-iX)(1-iZ)
=\frac12[1-i(X-Y+Z)].
\end{aligned}
\]
Their difference is \(-iY\). The first action is the rightmost factor.

Applying them to \(|+z\rangle=(1,0)^T\) gives
\[
U_zU_x|+z\rangle
=\frac12\binom{1-i}{1-i}
=e^{-i\pi/4}|+x\rangle,
\]
and
\[
U_xU_z|+z\rangle
=\frac12\binom{1-i}{-1-i}
=e^{-i\pi/4}\frac{|+z\rangle-i|-z\rangle}{\sqrt2}
=e^{-i\pi/4}|-y\rangle.
\]
The Bloch vectors are \(e_1\) and \(-e_2\). Thus \(p_{+x}=1\) and \(1/2\), respectively. Their different rays cannot be made identical by a phase convention.

If each pulse has angular area \(\pi/2\), its integrated Hamiltonian is \(\hbar\pi X/4\) or \(\hbar\pi Z/4\). Adding them gives the same \(\hbar\pi(X+Z)/4\) in either protocol. Ordinary integration loses the order retained by the propagator product.

For general qubit Hamiltonians at two times, the scalar terms commute and
\[
\begin{aligned}
[H(t),H(t')]
&=\frac{\hbar^2}{4}
[\boldsymbol\Omega(t)\cdot\boldsymbol\sigma,
\boldsymbol\Omega(t')\cdot\boldsymbol\sigma]\\
&=\frac{i\hbar^2}{2}
[\boldsymbol\Omega(t)\times\boldsymbol\Omega(t')]
\cdot\boldsymbol\sigma.
\end{aligned}
\]
If these cross products vanish for every pair of times, the Hamiltonians commute pairwise. Products of their exponentials can then be combined into the exponential of the sum, yielding the ordinary integrated exponential in the continuum limit. A fixed axis with arbitrary scalar amplitude, including sign changes, satisfies this condition. The condition is sufficient; accidental equalities at particular endpoints need not imply pairwise commutation.

In the prescribed uniform-field \(g=2\) spin model,
\[
H_{\rm spin}
=-\frac{q\hbar}{2m}\mathbf B\cdot\boldsymbol\sigma
=\frac{\hbar}{2}\boldsymbol\Omega\cdot\boldsymbol\sigma,
\]
so \(\boldsymbol\Omega=-q\mathbf B/m\). For an electron, \(q=-e\) with \(e>0\), and \(\boldsymbol\Omega=+e\mathbf B/m\). A positive \(z\)-directed field therefore rotates an initial \(+x\) Bloch vector toward \(+y\) in these conventions.

Equivalently, \(\langle\mathbf S\rangle=\hbar\mathbf r/2\) obeys
\[
\dot{\langle\mathbf S\rangle}
=-\frac qm\mathbf B\times\langle\mathbf S\rangle
=\frac qm\langle\mathbf S\rangle\times\mathbf B
=\langle\boldsymbol\mu\rangle\times\mathbf B.
\]
This uses \(\boldsymbol\mu=q\mathbf S/m\), the chapter 3 Pauli choice. It assumes a prescribed field and a spin degree of freedom whose dynamics is not altered by coupling to unobserved orbital or environmental variables. Spatially dependent spin coupling can require a joint-state description, which is the subject of the next chapter.
