# Solutions to chapter 6: combining systems

These solutions use the assumptions and index conventions of [chapter 6](../06-combining-systems.md). In particular, the first ket index belongs to \(A\), \(Y|0\rangle=i|1\rangle\), and a joint density operator is positive with trace one. The composite system is \(\mathbb C^2\otimes_{\mathbb C}\mathbb C^2\).

## 1. Prediction — follow the anchor

Local operators on different factors commute. Therefore
\(K^2=(X_A)^2(Y_B)^2=1_4\), and its exponential is

\[
U=\exp(-i\theta K/2)
=\cos(\theta/2)1_4-i\sin(\theta/2)K.
\]

Since \(X|0\rangle=|1\rangle\) and \(Y|0\rangle=i|1\rangle\),
\(K|00\rangle=i|11\rangle\). Put \(c=\cos(\theta/2)\),
\(s=\sin(\theta/2)\). The evolved state is

\[
|\psi_\theta\rangle=c|00\rangle+s|11\rangle,\qquad
\rho_{AB}=
\begin{pmatrix}
c^2&0&0&cs\\
0&0&0&0\\
0&0&0&0\\
cs&0&0&s^2
\end{pmatrix}.
\]

Both reductions are

\[
\rho_A=\rho_B=\begin{pmatrix}c^2&0\\0&s^2\end{pmatrix}
=\frac12(1_2+\cos\theta\,Z).
\]

Thus \(\mathbf r=\mathbf s=\cos\theta\,e_z\).
The \(XX\) expectation is \(2cs=\sin\theta\).
Because \(YY|00\rangle=-|11\rangle\) and
\(YY|11\rangle=-|00\rangle\), its expectation is
\(-2cs\). Both occupied basis states have \(ZZ=+1\).
The \(XY\) and \(YX\) expectations vanish because the amplitudes are real; products with exactly one transverse and one \(Z\) operator connect to the unoccupied \(|01\rangle,|10\rangle\) sector. Therefore

\[
T=\operatorname{diag}(\sin\theta,-\sin\theta,1),\qquad
\Gamma=T-\mathbf r\mathbf s^T
=\operatorname{diag}(\sin\theta,-\sin\theta,\sin^2\theta).
\]

The state is a normalized rank-one projector, so
\(\mathcal P_{AB}=1\). Locally,

\[
\mathcal P_A=\mathcal P_B=c^4+s^4
=\frac{1+\cos^2\theta}{2},\qquad
\mathcal C=2|cs|=|\sin\theta|.
\]

At \(\theta=0\) the state is \(|00\rangle\), with local vector \(+e_z\), local purity \(1\), and zero concurrence. At \(\theta=\pi/2\) it is \(|\Phi^+\rangle\), with zero local vectors, local purity \(1/2\), and concurrence \(1\). At \(\theta=\pi\) it is \(|11\rangle\), with local vector \(-e_z\), local purity \(1\), and zero concurrence.

Finally,

\[
|\mathbf r|^2+|\mathbf s|^2+\|T\|_F^2
=2\cos^2\theta+1+2\sin^2\theta=3.
\]

This identity concerns the full joint purity. The local purities need not be conserved by a joint interaction.

## 2. Derivation — separate the algebra sectors

Tensor multiplication gives

\[
(\sigma_i\otimes1)(1\otimes\sigma_j)
=\sigma_i\otimes\sigma_j
=(1\otimes\sigma_j)(\sigma_i\otimes1).
\]

Within each factor,
\(\sigma_i\sigma_j=\delta_{ij}1+i\epsilon_{ijk}\sigma_k\).
Consequently the local pseudoscalars both equal \(i1_4\) in the complex tensor representation.

For the optional unrestricted real tensor product, set
\(Q=I_AI_B\). The two pseudoscalars commute, square to \(-1\), and are central, so \(Q^2=1\). Hence

\[
E^2=\frac{1-2Q+Q^2}{4}=E.
\]

Also

\[
I_AE=\frac{I_A+I_B}{2}=I_BE,\qquad
(I_AE)^2=I_A^2E^2=-E.
\]

The common \(i\) representation selects \(Q=-1_4\), so \(E=1_4\) there.

Set \(\sigma_0=1_2\) and
\(B_{\mu\nu}=\sigma_\mu\otimes\sigma_\nu\), with
\(\mu,\nu=0,1,2,3\). Then

\[
\operatorname{tr}(B_{\mu\nu}B_{\alpha\beta})
=4\delta_{\mu\alpha}\delta_{\nu\beta}.
\]

Writing
\(\rho=\frac14\sum_{\mu\nu}c_{\mu\nu}B_{\mu\nu}\)
therefore gives \(c_{\mu\nu}=\operatorname{tr}(\rho B_{\mu\nu})\),
where \(c_{00}=1\), \(c_{i0}=r_i\), \(c_{0j}=s_j\), and \(c_{ij}=T_{ij}\).
The local projector product is

\[
P_{\alpha\mathbf a}\otimes P_{\beta\mathbf b}
=\frac14\left[
1+\alpha a_i e_i^A+\beta b_j e_j^B
+\alpha\beta a_i b_j e_i^Ae_j^B
\right],
\]

with repeated spatial indices summed. Taking its expectation yields

\[
p_{\alpha\beta}
=\frac14(1+\alpha\mathbf a\cdot\mathbf r
+\beta\mathbf b\cdot\mathbf s
+\alpha\beta\mathbf a^TT\mathbf b).
\]

Taking a partial trace instead uses
\(\operatorname{tr}_B B_{\mu\nu}=2\delta_{\nu0}\sigma_\mu\):

\[
\rho_A=\frac12(1+\mathbf r\cdot\boldsymbol\sigma),
\qquad
\rho_B=\frac12(1+\mathbf s\cdot\boldsymbol\sigma).
\]

Squaring the expansion and taking the full trace gives

\[
\operatorname{tr}\rho^2
=\frac14\sum_{\mu\nu}c_{\mu\nu}^2
=\frac14(1+|\mathbf r|^2+|\mathbf s|^2+\|T\|_F^2).
\]

Expanding \(\rho_A\otimes\rho_B\) has joint coefficient
\(r_i s_j\). Uniqueness of the trace-orthogonal expansion therefore gives
\(\rho=\rho_A\otimes\rho_B\) if and only if \(T=\mathbf r\mathbf s^T\).

For a local unitary representing a rotation, write
\(U_A\sigma_jU_A^\dagger=\sum_i(O_A)_{ij}\sigma_i\), and similarly for \(B\).
Conjugating the joint expansion gives

\[
r'_i=(O_A)_{ik}r_k,\quad
s'_j=(O_B)_{j\ell}s_\ell,\quad
T'_{ij}=(O_A)_{ik}T_{k\ell}(O_B)_{j\ell}.
\]

Thus \(T'=O_ATO_B^T\). Orthogonal left and right multiplication preserve singular values and the Frobenius norm.

## 3. Translation and assumption check — read entanglement from a pure state

Write the ket as \(\sum_{ij}W_{ij}|i\rangle|j\rangle\). Directly tracing its projector gives

\[
(\rho_A)_{ii'}=\sum_jW_{ij}W^*_{i'j},\qquad
(\rho_B)_{jj'}=\sum_iW_{ij}W^*_{ij'}.
\]

In matrix form,

\[
\rho_A=WW^\dagger,\qquad
\rho_B=W^TW^*.
\]

For clarity, the second matrix has upper-right entry \(ab^*+cd^*\).
It is generally not \(W^\dagger W\), whose upper-right entry is
\(a^*b+c^*d\). These two matrices have the same eigenvalues but different entries in general.

Take a singular-value decomposition
\(W=U\operatorname{diag}(\sqrt p,\sqrt{1-p})V^\dagger\).
Normalization makes the squared singular values sum to one. Using columns of \(U\) for Alice's kets and columns of \(V^*\) for Bob's gives

\[
|\psi\rangle=\sqrt p\,|a_0b_0\rangle
+\sqrt{1-p}\,|a_1b_1\rangle.
\]

Both reduced states therefore have eigenvalues \(p,1-p\).
A nonzero \(W\) is a product coefficient matrix exactly when it has rank one, which for a two-by-two matrix is equivalent to \(\det W=ad-bc=0\).
Since

\[
\det\rho_A=\det\rho_B=|\det W|^2
=p(1-p),
\]

and the eigenvalues of \((1+\mathbf r\cdot\boldsymbol\sigma)/2\) are
\((1\pm|\mathbf r|)/2\),

\[
\mathcal C^2=4|ad-bc|^2
=1-|\mathbf r|^2=1-|\mathbf s|^2.
\]

The local purity is \(p^2+(1-p)^2=1-\mathcal C^2/2\).
The bounds \(0\le p(1-p)\le1/4\) give \(0\le\mathcal C\le1\).

Under local unitaries the coefficient matrix becomes
\(W'=U_AWU_B^T\). Both unitary determinants have modulus one, so
\(|\det W'|=|\det W|\). Concurrence is consequently invariant.

Chapter 4 gives, for Alice's dimensionless observables,

\[
\mathcal U_{\mathbf u,\mathbf v}
=|\mathbf u\wedge\mathbf v|^2(1-|\mathbf r|^2)
=|\mathbf u\wedge\mathbf v|^2\mathcal C^2.
\]

When the pair is known to be pure and the observable axes have nonzero area, a positive full gap is equivalent to entanglement. A zero gap then means a product pure state. Parallel or zero observables have no resolving power. If joint purity is unknown, the local gap measures local mixedness but does not identify its origin; exercise 5 supplies counterexamples. For physical spin observables, multiply the displayed gap by \(\hbar^4/16\).

## 4. Transfer — identify the radial motion

Use \(\dot r_k=(i/\hbar)\langle[H,\sigma_k^A]\rangle\).
Bob's local term commutes with Alice's observable. For the interaction,

\[
[\sigma_i^A\sigma_j^B,\sigma_k^A]
=2i\epsilon_{ik\ell}\sigma_\ell^A\sigma_j^B.
\]

Multiplying by \(i/2\) changes
\(-\epsilon_{ik\ell}\) into \(\epsilon_{ki\ell}\). Hence

\[
\dot r_k=\epsilon_{ki\ell}(\Omega_A)_i r_\ell
+\sum_{ij\ell}G_{ij}\epsilon_{ki\ell}T_{\ell j}.
\]

Define columns \(\mathbf g_j=G_{:j}\), \(\mathbf t_j=T_{:j}\).
The equation is

\[
\dot{\mathbf r}=\boldsymbol\Omega_A\times\mathbf r
+\sum_j\mathbf g_j\times\mathbf t_j.
\]

Since \(\mathbf t_j=s_j\mathbf r+\boldsymbol\Gamma_j\),

\[
\dot{\mathbf r}
=(\boldsymbol\Omega_A+G\mathbf s)\times\mathbf r
+\sum_j\mathbf g_j\times\boldsymbol\Gamma_j.
\]

Every vector cross itself has zero projection onto itself. Dotting with \(\mathbf r\) gives

\[
\dot{\mathcal P}_A
=\mathbf r\cdot\dot{\mathbf r}
=\sum_j\mathbf r\cdot
(\mathbf g_j\times\boldsymbol\Gamma_j).
\]

For the anchor,
\(\mathbf g_y=\kappa e_x\) and
\(\mathbf t_y=\boldsymbol\Gamma_y=-\sin\theta\,e_y\).
Therefore

\[
\dot{\mathbf r}=-\kappa\sin\theta\,e_z,\qquad
\dot{\mathcal P}_A=-\kappa\sin\theta\cos\theta.
\]

Expanding the exact purity near \(t=0\),

\[
\frac{1+\cos^2(\kappa t)}2
=1-\frac{\kappa^2t^2}{2}+O(t^4).
\]

An initially zero purity derivative is compatible with a quadratic purity loss. The concurrence itself grows as \(\mathcal C=\kappa t+O(t^3)\) for small positive \(t\).

For the separable counterexample,

\[
\mathbf r=\mathbf s=\frac12(e_x+e_z),\qquad
T=\frac12\operatorname{diag}(1,0,1),
\]

because it is the equally weighted mixture of \(+z,+z\) and \(+x,+x\) products. Its connected tensor is

\[
\Gamma=\frac14
\begin{pmatrix}
1&0&-1\\
0&0&0\\
-1&0&1
\end{pmatrix}.
\]

Now \(G_{yx}=\kappa\), so
\(\mathbf g_x=\kappa e_y\) and \(\mathbf t_x=e_x/2\). At the stated instant,

\[
\boxed{
\dot{\mathbf r}=-\frac\kappa2e_z,\qquad
\dot{\mathcal P}_A
=\frac12(e_x+e_z)\cdot\left(-\frac\kappa2e_z\right)
=-\frac\kappa4.
}
\]

The initial local purity is \(3/4\). The state is explicitly separable at that instant despite its nonzero purity derivative. This excludes using that derivative alone as a certificate of pre-existing entanglement. It does not assert that the subsequent interacting state remains separable.

## 5. Counterexample — test joint information

For \(\rho_{\mathrm{Bell}}\), exercise 1 at \(\theta=\pi/2\) gives
\(\mathbf r=\mathbf s=0\),
\(T=\operatorname{diag}(1,-1,1)\), and joint purity \(1\).
For \(\rho_{\mathrm{cl}}\), averaging the two product states cancels both local \(Z\) polarizations but preserves \(ZZ=1\). Thus
\(\mathbf r=\mathbf s=0\),
\(T=\operatorname{diag}(0,0,1)\), and joint purity \(1/2\).
For \(\rho_{\mathrm{ind}}=1_4/4\), every traceless expectation vanishes and its four eigenvalues are \(1/4\), so \(T=0\) and joint purity \(1/4\).

Every local state is \(1_2/2\), with purity \(1/2\). The second joint state has an explicit product-state mixture and the third is a product of its marginals. Neither is entangled.

Insert the Bell moments into the complete joint expansion:

\[
P_{\Phi^+}=\frac14(1_4+XX-YY+ZZ).
\]

For any joint state,

\[
F_{\Phi^+}=\operatorname{tr}(\rho P_{\Phi^+})
=\frac14(1+T_{xx}-T_{yy}+T_{zz}).
\]

For a product state, \(T=\mathbf a\mathbf b^T\), where
\(|\mathbf a|,|\mathbf b|\le1\). With
\(D=\operatorname{diag}(1,-1,1)\), Cauchy–Schwarz gives

\[
F_{\Phi^+}=\frac14(1+\mathbf a\cdot D\mathbf b)
\le\frac14(1+|\mathbf a||D\mathbf b|)
\le\frac12.
\]

Since \(|D\mathbf b|=|\mathbf b|\), the last bound holds even for mixed local factors. Convexity then gives the same upper bound for every separable mixture. Therefore exceeding \(1/2\) proves entanglement.

The three comparison states have overlaps \(1,1/2,1/4\), respectively.
For the anchor,

\[
F_{\Phi^+}
=|\langle\Phi^+|\psi_\theta\rangle|^2
=\frac12\left(\cos\frac\theta2+\sin\frac\theta2\right)^2
=\frac{1+\sin\theta}{2}.
\]

It exceeds \(1/2\) exactly on \(0<\theta<\pi\) in the stated interval. The endpoints are products. The distinct maximally entangled state \(|\Phi^-\rangle\) has zero overlap with \(|\Phi^+\rangle\) and is missed completely. A witness is a sufficient test, not a full classification. Its three correlation measurements also assume the local two-level observable calibration used in the derivation.

## 6. Conditional measurements — retain or discard the record

Let \(P=(1+\beta\mathbf b\cdot\boldsymbol\sigma)/2\), with
\(|\mathbf b|=1\) and \(\beta=\pm1\). Then \(P^2=P\),
\(\operatorname{tr}P=1\), and
\(\operatorname{tr}(\sigma_jP)=\beta b_j\).
For operators acting only on the traced factor, partial-trace cyclicity gives

\[
\operatorname{tr}_B[(1\otimes P)\rho(1\otimes P)]
=\operatorname{tr}_B[\rho(1\otimes P)].
\]

Apply these trace identities term by term to the joint expansion:

\[
\widetilde\rho_{A|\beta,\mathbf b}
=\frac14\left[
(1+\beta\mathbf s\cdot\mathbf b)1
+(\mathbf r+\beta T\mathbf b)\cdot\boldsymbol\sigma
\right].
\]

Its trace is
\(p_\beta=(1+\beta\mathbf s\cdot\mathbf b)/2\).
When \(p_\beta>0\), division puts it in the normalized Bloch form and yields

\[
\mathbf r_{A|\beta,\mathbf b}
=\frac{\mathbf r+\beta T\mathbf b}
{1+\beta\mathbf s\cdot\mathbf b}.
\]

For a physical state a zero-probability branch is a positive operator of trace zero, hence the zero operator. It has no normalized conditional state; division at that point is invalid.

For \(|\Phi^+\rangle\), \(T=D\) and both local vectors vanish. Thus
\(p_\beta=1/2\) and \(\mathbf r_{A|\beta,\mathbf b}=\beta D\mathbf b\):

| Bob's measurement | Alice if \(\beta=+1\) | Alice if \(\beta=-1\) |
|---|---|---|
| \(Z\) | \(+e_z\) | \(-e_z\) |
| \(X\) | \(+e_x\) | \(-e_x\) |
| \(Y\) | \(-e_y\) | \(+e_y\) |

For an arbitrary Bob ket \(|v\rangle=v_0|0\rangle+v_1|1\rangle\),
\((1\otimes\langle v|)|\Phi^+\rangle=|v^*\rangle/\sqrt2\).
Complex conjugation reverses the \(Y\) Bloch component. This conditional assignment is not a deterministic operation implementing complex conjugation on an arbitrary unknown state.

Summing the unnormalized branches gives

\[
\sum_\beta\widetilde\rho_{A|\beta,\mathbf b}
=\frac12(1+\mathbf r\cdot\boldsymbol\sigma)=\rho_A.
\]

In particular, every Bell example above averages to \(1_2/2\).

For general Bob operators with
\(\sum_kM_k^\dagger M_k=1_2\), take any Alice observable \(A\). Full-trace cyclicity and the separation of tensor factors give

\[
\begin{aligned}
\operatorname{tr}[\rho'_{AB}(A\otimes1)]
&=\sum_k\operatorname{tr}[
(1\otimes M_k)\rho_{AB}(1\otimes M_k^\dagger)(A\otimes1)]\\
&=\operatorname{tr}\left[
\rho_{AB}\left(A\otimes\sum_kM_k^\dagger M_k\right)\right]\\
&=\operatorname{tr}[\rho_{AB}(A\otimes1)].
\end{aligned}
\]

Equality for every \(A\) proves \(\rho'_A=\rho_A\).
Keeping only a selected branch removes the completeness step and changes the normalized conditional state. The outcome record is needed to identify that subensemble.

Finally, applying Bob's unrecorded \(Z\) projectors to the Bell projector gives

\[
\sum_{\beta=\pm1}
(1\otimes P_{\beta z})P_{\Phi^+}(1\otimes P_{\beta z})
=\frac12(|00\rangle\langle00|+|11\rangle\langle11|)
=\rho_{\mathrm{cl}}.
\]

The joint off-diagonal terms disappear; \(XX\) and \(YY\) correlations vanish; joint purity falls from \(1\) to \(1/2\). Alice's reduced density remains \(1_2/2\). Taking the partial trace alone had never changed the pair—it only specified which of its statistics Alice could access.
