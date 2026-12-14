# Solutions to chapter 7: local phase and electromagnetic coupling

Use the [chapter's conventions](../07-local-phase-and-em.md): \(q\ne0\) is signed, \(m>0\), \(h=2\pi\hbar\), \(\mathscr D_\mu=\partial_\mu-i a_\mu\), \(a_i=qA_i/\hbar\), and \(a_t=-q\Phi/\hbar\). Coordinate derivatives commute on the smooth test fields used for local operator identities.

## 1. Derivation — repair the product rule

With \(\psi'=e^{i\lambda}\psi\),

\[
\begin{aligned}
\mathscr D'_\mu\psi'
&=(\partial_\mu-i a'_\mu)(e^{i\lambda}\psi)\\
&=e^{i\lambda}
\left[\partial_\mu\psi+i(\partial_\mu\lambda-a'_\mu)\psi\right].
\end{aligned}
\]

This equals \(e^{i\lambda}\mathscr D_\mu\psi\) for every \(\psi\) exactly when
\(a'_\mu=a_\mu+\partial_\mu\lambda\).
Putting \(\lambda=q\chi/\hbar\) gives

\[
A'_i=A_i+\partial_i\chi,\qquad
\Phi'=\Phi-\partial_t\chi.
\]

Multiplying the spatial covariant derivative by \(-i\hbar\) gives
\(\pi_i=-i\hbar\partial_i-qA_i\). Multiplying its temporal counterpart by \(i\hbar\) gives \(D_t=i\hbar\partial_t-q\Phi\). Both inherit covariance:

\[
\pi'_i\psi'=e^{i\lambda}\pi_i\psi,\qquad
D'_t\psi'=e^{i\lambda}D_t\psi.
\]

For the even-GA representative, let \(U_R=e^{B_0\lambda}\), with fixed
\(B_0=Ie_3\). Since \(\partial_\mu U_R=U_R B_0\partial_\mu\lambda\) and \(U_R\) commutes with \(B_0\),

\[
\begin{aligned}
\mathscr D'_\mu(\Psi U_R)
&=(\partial_\mu\Psi)U_R
+\Psi U_RB_0\partial_\mu\lambda
-(a_\mu+\partial_\mu\lambda)\Psi U_RB_0\\
&=(\partial_\mu\Psi-a_\mu\Psi B_0)U_R.
\end{aligned}
\]

Expanding the two ordered derivatives gives

\[
[\mathscr D_\mu,\mathscr D_\nu]\Psi
=-(\partial_\mu a_\nu-\partial_\nu a_\mu)\Psi B_0.
\]

The connection coefficients commute and the terms with derivatives of \(\Psi\) cancel. No local variation of \(B_0\) has been assumed.

For the time-dependent Hamiltonian law, differentiate \(\psi'=U\psi\), with \(U=e^{i\lambda}\):

\[
i\hbar\partial_t\psi'
=\left(UHU^\dagger+i\hbar(\partial_tU)U^\dagger\right)\psi'.
\]

Thus

\[
H'=UHU^\dagger-\hbar\,\partial_t\lambda.
\]

For the minimally coupled Schrödinger Hamiltonian, this is exactly the change supplied by \(\Phi'=\Phi-(\hbar/q)\partial_t\lambda\), together with the covariant spatial operator.

The argument specifies how a chosen derivative must transform. It does not determine the quantum state/Born rules, the numerical charge, a physical Hamiltonian, a magnetic moment coefficient, or equations governing the electromagnetic field itself.

## 2. Transfer — recover fields from operator order

Expand the ordered product on a test spinor:

\[
\mathscr D_\mu\mathscr D_\nu\psi
=\partial_\mu\partial_\nu\psi
-i(\partial_\mu a_\nu)\psi
-i a_\nu\partial_\mu\psi
-i a_\mu\partial_\nu\psi
-a_\mu a_\nu\psi.
\]

Subtract the expression with \(\mu,\nu\) exchanged:

\[
[\mathscr D_\mu,\mathscr D_\nu]\psi
=-i(\partial_\mu a_\nu-\partial_\nu a_\mu)\psi.
\]

The spatial curvature is
\(f_{ij}=(q/\hbar)(\partial_iA_j-\partial_jA_i)
=(q/\hbar)\epsilon_{ijk}B_k\).
The time–space curvature is
\[
f_{ti}=\frac q\hbar(\partial_tA_i+\partial_i\Phi)
=-\frac q\hbar E_i.
\]

Consequently,

\[
[\mathscr D_i,\mathscr D_j]
=-\frac{iq}{\hbar}\epsilon_{ijk}B_k,\qquad
[\mathscr D_t,\mathscr D_i]
=+\frac{iq}{\hbar}E_i.
\]

The factors \((-i\hbar)^2=-\hbar^2\) and
\((i\hbar)(-i\hbar)=+\hbar^2\) give

\[
[\pi_i,\pi_j]=iq\hbar\epsilon_{ijk}B_k,\qquad
[D_t,\pi_i]=iq\hbar E_i.
\]

For the spatial Clifford square, pairing off-diagonal terms yields

\[
\boldsymbol{\mathscr D}^{\,2}
=\sum_i\mathscr D_i^2
+e_1e_2[\mathscr D_1,\mathscr D_2]
+e_2e_3[\mathscr D_2,\mathscr D_3]
+e_1e_3[\mathscr D_1,\mathscr D_3].
\]

Use \(e_1e_2=Ie_3\), \(e_2e_3=Ie_1\), and \(e_1e_3=-Ie_2\), with \(i\leftrightarrow I\). The cross terms sum to
\((q/\hbar)(B_1e_1+B_2e_2+B_3e_3)\).
Multiplication by \(-\hbar^2\) recovers
\[
K^2=\pi^2-q\hbar\mathbf B,\qquad
K=-I\hbar\boldsymbol{\mathscr D}.
\]

For the Jacobi identities, a scalar multiplication operator \(F\) obeys

\[
[\pi_i,F]=-i\hbar\,\partial_iF,\qquad
[D_t,F]=i\hbar\,\partial_tF.
\]

Associativity of the operators on the common smooth domain implies

\[
\begin{aligned}
0&=[\pi_x,[\pi_y,\pi_z]]
+[\pi_y,[\pi_z,\pi_x]]
+[\pi_z,[\pi_x,\pi_y]]\\
&=q\hbar^2(\partial_xB_x+\partial_yB_y+\partial_zB_z).
\end{aligned}
\]

Since \(q\ne0\), \(\nabla\cdot\mathbf B=0\).
For the mixed identity,

\[
\begin{aligned}
0&=[D_t,[\pi_x,\pi_y]]
+[\pi_x,[\pi_y,D_t]]
+[\pi_y,[D_t,\pi_x]]\\
&=-q\hbar^2
(\partial_tB_z+\partial_xE_y-\partial_yE_x).
\end{aligned}
\]

The other two cyclic spatial pairs give the remaining components of
\(\partial_t\mathbf B+\nabla\times\mathbf E=0\).

These are consistency identities for a smooth potential connection. No source density or field action entered the calculation, so the inhomogeneous Maxwell equations have not been derived. Likewise the Pauli square becomes a particular magnetic interaction only after selecting a factorized Hamiltonian; covariance alone permits additional gauge-invariant terms and different magnetic-moment coefficients.

## 3. Prediction — solve the flux-threaded ring

The periodic modes
\[
f_n(x)=L^{-1/2}e^{i2\pi nx/L},\qquad n\in\mathbb Z,
\]
obey both boundary conditions, have norm one, and form the Fourier basis of \(L^2([0,L])\) with periodic identification. Their kinetic momenta are

\[
\pi f_n
=\left(\frac{hn}{L}-\frac{q\Phi_B}{L}\right)f_n
=\frac hL(n-\alpha)f_n.
\]

Therefore

\[
E_n=E_*(n-\alpha)^2,\qquad E_*=\frac{h^2}{2mL^2}.
\]

The Fourier representation makes this realization self-adjoint: it is multiplication of the Fourier coefficients by the real sequence \(E_n\), on the domain where \(\sum_n E_n^2|c_n|^2<\infty\). Since \(E_n\) grows quadratically with \(|n|\), this is the displayed periodic second-derivative domain. The mode calculation therefore gives the full spectrum of the stipulated one-dimensional model.

The connection integral is
\[
\oint a=\frac q\hbar\frac{\Phi_B}{L}L=2\pi\alpha,
\qquad U_{\mathrm{ring}}=e^{i2\pi\alpha}.
\]

For the probability current of a normalized mode,

\[
j_n
=\frac{\hbar}{m}\operatorname{Im}(f_n^*\partial_x f_n)
-\frac q m\frac{\Phi_B}{L}|f_n|^2
=\frac h{mL^2}(n-\alpha).
\]

Thus
\[
I_n=qj_n=\frac{qh}{mL^2}(n-\alpha).
\]

Direct differentiation of the energy at fixed \(n\) gives
\[
-\frac{\partial E_n}{\partial\Phi_B}
=2E_*(n-\alpha)\frac qh
=I_n.
\]

The ground label minimizes \((n-\alpha)^2\). At \(\alpha=0\), it is \(n=0\), with energy and current zero. At \(\alpha=1/4\), it is \(n=0\), with energy \(E_*/16\) and current \(-I_*/4\), where \(I_*=qh/(mL^2)\). At \(\alpha=1/2\), \(n=0,1\) both have energy \(E_*/4\), with currents \(-I_*/2,+I_*/2\). At \(\alpha=1\), \(n=1\) has energy and current zero.

At a general crossing \(\alpha=k+1/2\), the two orbital ground modes have opposite branch currents. Their mixtures and coherent superpositions can have intermediate current expectations, including zero. The cusp of the minimized energy does not select a state within that degenerate space. Fixed-branch derivatives remain well-defined.

For either charge sign, increasing the flux by \(h/|q|\) changes
\(\alpha\) by \(s=\operatorname{sgn}(q)\), and
\[
E_{n+s}(\alpha+s)=E_n(\alpha).
\]
This relabels the spectrum and the corresponding current branches. It is a period of the model's exterior response, not a quantization condition on the applied flux.

## 4. Assumption check — remove the potential without losing the physics

On \(0\le x\le L\), define
\[
g(x)=e^{-i2\pi\alpha x/L},\qquad f'(x)=g(x)f(x).
\]

This comes from \(\chi=-\Phi_Bx/L\), so
\(A'_\parallel=A_\parallel+\partial_x\chi=0\).
Multiplication by \(g\) preserves the norm and is invertible. The value boundary condition becomes

\[
f'(L)=g(L)f(L)=e^{-i2\pi\alpha}f'(0).
\]

Differentiating the transformed function,
\[
\partial_x f'=g(x)\left(\partial_xf-\frac{i2\pi\alpha}{L}f\right).
\]

Since both \(f\) and \(\partial_xf\) are periodic,
\[
(\partial_xf')(L)
=e^{-i2\pi\alpha}(\partial_xf')(0).
\]

The differential expression is free, but its self-adjoint domain is twisted. Its modes satisfy
\(e^{ikL}=e^{-i2\pi\alpha}\), giving
\[
k=\frac{2\pi}{L}(n-\alpha),\qquad
f'_n=L^{-1/2}e^{ikx},\qquad
E_n=\frac{\hbar^2k^2}{2m}.
\]
This is precisely the spectrum in solution 3. The derivative boundary condition is part of the operator domain; retaining only an algebraic change to the differential expression is insufficient.

The factor \(g\) defines a single-valued function on the circle exactly when
\[
g(L)=g(0)
\quad\Longleftrightarrow\quad
e^{-i2\pi\alpha}=1
\quad\Longleftrightarrow\quad
\alpha\in\mathbb Z.
\]

A real phase representative may change by \(2\pi N\) around the circle while its exponential is single-valued. Requiring the real \(\chi\) itself to be globally periodic would incorrectly exclude such integer-winding gauge factors.

For a closed loop, a permitted gauge factor changes the circulation of the connection by \(2\pi N\) at most, leaving its exponential unchanged. On a contractible flat patch, a single-valued phase can be constructed by integrating the connection from a base point, and it removes the connection. On the annular accessible domain surrounding a solenoid, a winding loop has no spanning disk wholly inside that domain. A disk through the hole includes the excluded flux. Stokes' theorem therefore does not turn the nonzero circulation into zero.

At noninteger \(\alpha\), the cut-interval transformation remains a valid unitary map to a different domain; it is not an admissible single-valued gauge within the original periodic description. At integer \(\alpha\), the domain is periodic again and the spectrum matches the zero-flux spectrum after relabeling. The magnetic field in the inaccessible solenoid can still differ physically from the zero-flux field.

## 5. Counterexample — change phase at fixed potentials

For \(i\hbar\partial_t\psi=[\pi^2/(2m)+q\Phi]\psi\), differentiate
\(\rho=\psi^\dagger\psi\). The real scalar potential cancels:

\[
\partial_t\rho
=\frac{i}{2m\hbar}
\left[(\pi^2\psi)^\dagger\psi-\psi^\dagger\pi^2\psi\right].
\]

Expand \(\pi^2\), keeping the product-rule terms from the vector potential. Rearranging as a divergence gives

\[
\partial_t\rho=-\nabla\cdot\left[
\frac{\hbar}{2mi}
\left(\psi^\dagger\nabla\psi-(\nabla\psi^\dagger)\psi\right)
-\frac q m\mathbf A\,\rho
\right].
\]

The bracket is
\[
\mathbf j
=\frac{\hbar}{m}\operatorname{Im}(\psi^\dagger\nabla\psi)
-\frac q m\mathbf A\,\rho.
\]

Under \(\psi'=e^{i\lambda}\psi\),
\[
(\psi')^\dagger\nabla\psi'
=\psi^\dagger\nabla\psi+i\rho\nabla\lambda.
\]

With \(\mathbf A'=\mathbf A+(\hbar/q)\nabla\lambda\), the extra contributions to \(\mathbf j\) cancel, proving \(\mathbf j'=\mathbf j\). The density is also unchanged.

If \(\mathbf A\) is held fixed instead, no cancellation occurs:
\[
\mathbf j_{\mathrm{new}}-\mathbf j
=\frac{\hbar}{m}\rho\nabla\lambda.
\]

For the one-dimensional Gaussian, specialize to the free Hamiltonian \(H=p^2/(2m)\), with both potentials zero:
\[
f_0(x)=(\pi w^2)^{-1/4}e^{-x^2/(2w^2)},
\qquad
|f_0|^2=\frac{e^{-x^2/w^2}}{\sqrt\pi\,w},
\]
the Gaussian integral gives normalization one and
\(\langle x^2\rangle=w^2/2\).
Since \(\partial_xf_0=-x f_0/w^2\),
\[
\langle p\rangle_0=0,\qquad
\langle p^2\rangle_0
=\hbar^2\int|\partial_x f_0|^2dx
=\frac{\hbar^2}{2w^2},\qquad
\langle H\rangle_0=\frac{\hbar^2}{4mw^2}.
\]

Integration by parts has no boundary term because of Gaussian decay. Acting on \(f_k=e^{ikx}f_0\),
\[
p f_k=e^{ikx}(p+\hbar k)f_0.
\]

Therefore, at the imprint time,
\[
\begin{aligned}
\langle p\rangle_k&=\hbar k,\\
\langle p^2\rangle_k&=\frac{\hbar^2}{2w^2}+\hbar^2k^2,\\
\langle H\rangle_k&=\frac{\hbar^2}{4mw^2}+\frac{\hbar^2k^2}{2m},\\
j_k(x)&=\frac{\hbar k}{m}|f_0(x)|^2.
\end{aligned}
\]

The original current is zero and the density has not changed. The state has nevertheless acquired mean momentum and kinetic energy. A real implementation of that imprint must change the state through an interaction. By comparison, a simultaneous gauge change would also introduce \(A'=\hbar k/q\), canceling the change in kinetic momentum and current.

The calculation concerns the stipulated spin-independent Schrödinger model. It does not select an additional magnetization-current convention from a relativistic spin theory.

## 6. Translation and projection — retain both parts of the derivative

Let \(u^\dagger u=1\), \(\psi=\varphi u\), and
\[
\mathcal A_{\mathrm B,\mu}=-i u^\dagger\partial_\mu u,\qquad
Q=1-uu^\dagger.
\]

Normalization makes \(u^\dagger\partial_\mu u\) purely imaginary, equal to
\(i\mathcal A_{\mathrm B,\mu}\). Thus
\[
u^\dagger\mathscr D_\mu(\varphi u)
=\partial_\mu\varphi+i\mathcal A_{\mathrm B,\mu}\varphi-i a_\mu\varphi
=\mathscr D_{\mathrm{eff},\mu}\varphi,
\]
where
\[
\mathscr D_{\mathrm{eff},\mu}
=\partial_\mu-i(a_\mu-\mathcal A_{\mathrm B,\mu}).
\]

Under an internal basis rephasing \(u'=e^{i\beta}u\), fixed total \(\psi\) requires
\(\varphi'=e^{-i\beta}\varphi\).
Direct differentiation gives
\[
\mathcal A'_{\mathrm B}=\mathcal A_{\mathrm B}+d\beta,\qquad
a'_{\mathrm{eff}}=a_{\mathrm{eff}}-d\beta.
\]

Hence
\[
\mathscr D'_{\mathrm{eff}}\varphi'
=e^{-i\beta}\mathscr D_{\mathrm{eff}}\varphi.
\]

For a spatial derivative,
\[
\partial_i u=u(u^\dagger\partial_i u)+Q\partial_i u.
\]
Substitution yields the full decomposition
\[
\mathscr D_i(\varphi u)
=u\,\mathscr D_{\mathrm{eff},i}\varphi
+\varphi Q\partial_i u.
\]

Because \(u^\dagger Q=0\), the cross term in the squared norm vanishes:
\[
\|\mathscr D_i(\varphi u)\|^2
=|\mathscr D_{\mathrm{eff},i}\varphi|^2
+|\varphi|^2\langle\partial_i u|Q|\partial_i u\rangle.
\]

The last matrix element is \(g_{ii}\ge0\). Summing over Cartesian spatial indices and integrating gives the exact compressed kinetic quadratic form

\[
\frac{\hbar^2}{2m}\int\sum_i
\|\mathscr D_i(\varphi u)\|^2\,d^3x
=\int\left[
\frac{\hbar^2}{2m}\sum_i|\mathscr D_{\mathrm{eff},i}\varphi|^2
+W_{\mathrm{geom}}|\varphi|^2
\right]d^3x,
\]

\[
W_{\mathrm{geom}}=\frac{\hbar^2}{2m}\sum_i g_{ii}.
\]

Use compact support or the compatible form domain. The sum is spatial; a time derivative is not part of this positive kinetic-energy norm.

For a pure qubit ray, chapter 2 gives
\[
g_{ij}=\frac14\partial_i\mathbf n\cdot\partial_j\mathbf n,
\]
so
\[
W_{\mathrm{geom}}
=\frac{\hbar^2}{8m}\sum_i|\partial_i\mathbf n|^2.
\]

For the explicit rotating-azimuth spinor, write
\(c=\cos(\vartheta/2)\), \(s=\sin(\vartheta/2)\), with \(\vartheta\) constant:
\[
u(x)=\begin{pmatrix}c\\s e^{ikx}\end{pmatrix},
\qquad
\partial_xu=\begin{pmatrix}0\\ik s e^{ikx}\end{pmatrix}.
\]
It follows that
\[
\mathcal A_{\mathrm B,x}
=-i u^\dagger\partial_xu=ks^2,
\]
and
\[
g_{xx}
=\|\partial_xu\|^2-|u^\dagger\partial_xu|^2
=k^2s^2-k^2s^4
=\frac{k^2}{4}\sin^2\vartheta.
\]
Therefore
\[
W_{\mathrm{geom}}=\frac{\hbar^2k^2}{8m}\sin^2\vartheta.
\]

At \(\vartheta=0\), the ket is constant. At \(\vartheta=\pi\), its only variation is the overall phase \(e^{ikx}\). In either case the ray is constant and \(g_{xx}=W_{\mathrm{geom}}=0\). At other polar angles and \(k\ne0\), the spin direction varies and the metric cost is positive. The constant one-dimensional connection has zero curvature; curvature alone does not determine this metric cost.

The phase signs follow the objects being transported. Electromagnetic parallel transport solves \((d-ia)\psi=0\), giving \(+\int a\). A horizontal lift of the internal ray, written \(e^{i\gamma}u\), satisfies
\[
0=\langle e^{i\gamma}u|d(e^{i\gamma}u)\rangle
=i\,d\gamma+i\mathcal A_{\mathrm B},
\]
so \(d\gamma=-\mathcal A_{\mathrm B}\). Equivalently, with \(a=0\), the projected coefficient has \(a_{\mathrm{eff}}=-\mathcal A_{\mathrm B}\) and its connection phase is \(-\int\mathcal A_{\mathrm B}\). Closed-loop formulas include any required transition phases if one smooth representative does not cover the loop.

Finally, an exact decomposition of derivatives does not prove that the full Hamiltonian preserves the selected internal ray family. Perpendicular components can generate transitions into \(Q\). A closed projected evolution requires an invariant subspace or a controlled approximation, commonly adiabatic following with an appropriate gap and slow motion. The effective curvature \(da-d\mathcal A_{\mathrm B}\) governs that coefficient description; it does not change the actual electromagnetic field strength.
