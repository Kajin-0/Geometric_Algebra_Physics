# 4. Uncertainty, covariance, and geometric area

**Guiding question.** What prevents two observables from both having sharp values, and what does a zero uncertainty bound actually tell us?

Chapter 3 showed that the antisymmetric part of an operator product can carry a magnetic field. Here we retain both parts of a product of fluctuations. Its real symmetric part will describe covariance; its imaginary antisymmetric part will describe the expectation of a commutator. For a single qubit, their combination gives an exact identity whose remaining gap measures mixedness.

The main example uses spin measurements on identically prepared systems. One measures \(A\) on some copies and \(B\) on others, then estimates the distributions. These are preparation uncertainties: the spreads predicted for a specified state. A theorem about those spreads does not by itself specify the accuracy or disturbance of a joint measuring apparatus. The state and Born postulates remain the physical input.

## 4.1 What information is in a product of fluctuations?

For a normalized density operator \(\rho\), let

$$
\langle O\rangle=\operatorname{tr}(\rho O),\qquad
\delta A=A-\langle A\rangle1,\qquad
V_A=\langle(\delta A)^2\rangle=(\Delta A)^2.
$$

\(V_A\) is the variance and \(\Delta A\) its nonnegative square root. The symbol \(\delta A\) denotes a centered operator, not a standard deviation. We initially take Hermitian operators on a finite-dimensional Hilbert space.

Split the ordered product:

$$
\delta A\,\delta B
=\frac12\{\delta A,\delta B\}+\frac12[A,B].
$$

Here \(\{A,B\}=AB+BA\) and \([A,B]=AB-BA\). Define the two real numbers

$$
C_{AB}=\frac12\langle\{\delta A,\delta B\}\rangle,\qquad
M_{AB}=\frac{1}{2i}\langle[A,B]\rangle.
$$

Then

$$
\boxed{\langle\delta A\,\delta B\rangle=C_{AB}+iM_{AB}.}
$$

The symmetric number \(C_{AB}\) is the covariance. The antisymmetric number \(M_{AB}\) is a state-dependent commutator expectation. The distinction between an operator and its expectation will be essential: \([A,B]\ne0\) does not imply \(M_{AB}\ne0\) in every state.

When \(A\) and \(B\) have the same physical units, covariance can be obtained from variances of separately measured observables:

$$
C_{AB}=\frac12\left[V_{A+B}-V_A-V_B\right].
$$

Expand \((\delta A+\delta B)^2\) to verify this. Thus symmetrized covariance is operationally meaningful without assuming simultaneous sharp values or an ordinary joint probability distribution for incompatible observables. For spin, a nonzero \(A+B\) is another spin component multiplied by a known scale.

## 4.2 Why must that product obey an uncertainty bound?

Start with a pure state \(|\psi\rangle\). The two fluctuation vectors are

$$
|u\rangle=\delta A|\psi\rangle,\qquad
|v\rangle=\delta B|\psi\rangle.
$$

Their squared lengths are \(V_A,V_B\), and their inner product is \(C_{AB}+iM_{AB}\). Cauchy–Schwarz therefore gives

$$
\boxed{V_AV_B\ge C_{AB}^2+M_{AB}^2.}
$$

This is the Robertson–Schrödinger preparation uncertainty relation. Dropping the nonnegative covariance term gives the weaker Robertson form,

$$
\Delta A\,\Delta B\ge |M_{AB}|.
$$

For a mixed state, use the matrices \(U=\delta A\sqrt\rho\) and \(V=\delta B\sqrt\rho\), where \(\sqrt\rho\) is the positive square root of the density operator. Regard their entries as components of vectors, with inner product \((U,V)=\operatorname{tr}(U^\dagger V)\). Cyclicity of trace gives the same squared lengths and inner product. Cauchy–Schwarz proves the identical bound for arbitrary density operators.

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

What does equality require? The two fluctuation vectors must be linearly dependent. If \(V_A>0\), this means

$$
\delta B\sqrt\rho=z\,\delta A\sqrt\rho,\qquad
z=\frac{C_{AB}+iM_{AB}}{V_A}.
$$

If either fluctuation vector is zero, the determinant already vanishes; no division by a zero variance is needed. Both variances vanish exactly when the state's support lies in a common eigenspace of the two observables for their respective mean eigenvalues. Operators can fail to commute elsewhere on the Hilbert space while sharing such a subspace. Equality in the commutator-only bound additionally requires \(C_{AB}=0\). “Saturation” means equality for that state and those observables. It does not necessarily mean the variance product is the smallest obtainable product across all states.

For the differential operators later in the chapter, assume normalized wavefunctions with finite required moments on a common domain where the displayed products and integrations by parts are valid. Our explicit oscillator and magnetic examples are smooth rapidly decaying functions, so those operations are justified.

## 4.3 What does the geometric product add for a spin?

Return to the qubit of chapter 1:

$$
\rho=\frac{1+\mathbf r}{2},\qquad |\mathbf r|\le1.
$$

The GA vectors act by the faithful Pauli representation \(e_i\mapsto\sigma_i\), \(I\mapsto i1_2\). Write two Hermitian observables, after removing irrelevant identity offsets, as

$$
A=\mathbf a\longleftrightarrow\mathbf a\cdot\boldsymbol\sigma,
\qquad
B=\mathbf b\longleftrightarrow\mathbf b\cdot\boldsymbol\sigma.
$$

The real vectors \(\mathbf a,\mathbf b\) may include observable scale factors; they need not be unit vectors. The geometric product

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
\(|\mathbf a\wedge\mathbf b|^2=|\mathbf a|^2|\mathbf b|^2-(\mathbf a\cdot\mathbf b)^2\). The bivector's geometric square itself is negative; the norm in this formula is positive.

To verify the factorization, put \(x=\mathbf a\cdot\mathbf r\), \(y=\mathbf b\cdot\mathbf r\), and \(d=\mathbf a\cdot\mathbf b\). Expanding the two real terms gives

$$
V_AV_B-C_{AB}^2
=|\mathbf a|^2|\mathbf b|^2-d^2
-|\mathbf b|^2x^2-|\mathbf a|^2y^2+2dxy.
$$

The determinant of the real Gram matrix of \(\mathbf a,\mathbf b,\mathbf r\) equals their squared scalar triple product:

$$
M_{AB}^2
=|\mathbf r|^2\left(|\mathbf a|^2|\mathbf b|^2-d^2\right)
-|\mathbf b|^2x^2-|\mathbf a|^2y^2+2dxy.
$$

Subtracting proves the result. Exercise 2 also proves the determinant statement using an orthonormal frame in the measurement plane.

The two factors have distinct meanings. The area vanishes for parallel observables, where the measurements are functions of the same spin component. The other factor vanishes for a pure state, whose Bloch vector reaches the sphere. Therefore, for nonparallel nonzero qubit observables, full uncertainty saturation is equivalent to purity. For parallel or zero vectors, every state saturates and the gap supplies no purity information.

Why does every pure qubit saturate? Both \(\delta A|\psi\rangle\) and \(\delta B|\psi\rangle\) are orthogonal to \(|\psi\rangle\). In a two-dimensional complex Hilbert space, that orthogonal complement has dimension one. The two fluctuation vectors must be dependent. This explains the equality geometrically without interpreting a pure spin as having definite values along every direction.

For physical spin components \(S_{\mathbf a}=(\hbar/2)\mathbf a\cdot\boldsymbol\sigma\), variances, covariance, and \(M\) each acquire \(\hbar^2/4\). The whole gap acquires \(\hbar^4/16\). Keep these factors when translating the dimensionless Pauli examples into angular momentum units.

## 4.4 Worked anchor: a zero commutator expectation with nonzero uncertainty

Prepare

$$
\mathbf r=\lambda\frac{e_1+e_2}{\sqrt2},
\qquad 0\le\lambda\le1,
\qquad A=\sigma_x,\quad B=\sigma_y.
$$

Operationally this family is the mixture
\(\rho_\lambda=\lambda P_{\mathbf n}+(1-\lambda)1_2/2\), with
\(\mathbf n=(e_1+e_2)/\sqrt2\). For \(\lambda>0\) it has the same polarization direction and varying length; at zero it is unpolarized. The ideal plus probabilities along \(x,y\) are both
\((1+\lambda/\sqrt2)/2\).

The moments are

$$
V_A=V_B=1-\frac{\lambda^2}{2},\qquad
C_{AB}=-\frac{\lambda^2}{2},\qquad M_{AB}=0.
$$

The operators still satisfy \([\sigma_x,\sigma_y]=2i\sigma_z\); only its expectation vanishes. The commutator-only lower bound is zero throughout the family. The complete identity reads

$$
\boxed{
\left(1-\frac{\lambda^2}{2}\right)^2
=\underbrace{\frac{\lambda^4}{4}}_{\text{covariance squared}}
+\underbrace{0}_{\text{commutator expectation squared}}
+\underbrace{1-\lambda^2}_{\text{mixedness gap}}.
}
$$

| Preparation | \(V_A=V_B\) | \(C_{AB}\) | Variance product | Full lower bound | Gap |
|---|---|---|---|---|---|
| \(\lambda=1\), pure | \(1/2\) | \(-1/2\) | \(1/4\) | \(1/4\) | \(0\) |
| \(\lambda=1/\sqrt2\) | \(3/4\) | \(-1/4\) | \(9/16\) | \(1/16\) | \(1/2\) |
| \(\lambda=0\), maximally mixed | \(1\) | \(0\) | \(1\) | \(0\) | \(1\) |

At the pure endpoint, covariance supplies the entire lower bound. Its negative sign has a direct meaning: the state is an eigenstate of \(A+B=\sqrt2\,\mathbf n\cdot\boldsymbol\sigma\), so \(V_{A+B}=0\). Consequently \(C_{AB}=-(V_A+V_B)/2=-1/2\), and \(\delta B|\psi\rangle=-\delta A|\psi\rangle\). Each separate spin component fluctuates, while the combined component is sharp.

At the center, the noncommuting operators remain the same, but both terms on the right of the inequality are zero. The exact identity records the positive gap that the bound alone leaves unspecified.

For nonparallel directions, the gap determines

$$
\operatorname{tr}\rho^2
=1-\frac{\mathcal U_{AB}}{2|\mathbf a\wedge\mathbf b|^2}.
$$

This requires the covariance and commutator expectation as well as both variances. Two variances alone do not generally determine purity. The identity also cannot identify why a state is mixed: different ensembles or an inaccessible entangled partner can produce the same local density operator, as chapter 1 explained. No reduction in measurement cost is implied.

## 4.5 First contrast: can a saturated bound still hide incompatibility?

Take the pure \(+x\) state and continue to measure \(A=\sigma_x,B=\sigma_y\). Then

$$
V_A=0,\qquad V_B=1,\qquad C_{AB}=M_{AB}=0.
$$

Even the full product relation is the saturated statement \(0\ge0\). This is consistent with a sharp \(x\) component and an uncertain \(y\) component. It supplies no positive product lower bound across all states, because an eigenstate of either observable makes that product zero.

To ask whether both components could become sharp, use their variance sum. For unit measurement directions \(\mathbf a,\mathbf b\),

$$
V_A+V_B
=2-\mathbf r^{T}
\left(\mathbf a\mathbf a^{T}+\mathbf b\mathbf b^{T}\right)\mathbf r.
$$

Put \(d=\mathbf a\cdot\mathbf b\). In their plane, \(\mathbf a+\mathbf b\) and \(\mathbf a-\mathbf b\) are eigenvectors of the real matrix in parentheses with eigenvalues \(1+d\) and \(1-d\). A perpendicular vector has eigenvalue zero. The parallel endpoints follow directly or by continuity.

Since the largest eigenvalue is \(1+|d|\) and \(|\mathbf r|\le1\),

$$
\boxed{V_A+V_B\ge1-|\mathbf a\cdot\mathbf b|.}
$$

For nonparallel axes the bound is positive and forbids both variances vanishing. It is independent of the prepared state.

This is the best possible lower bound on this sum. For \(d>0\), choose a pure polarization along \(\mathbf a+\mathbf b\); for \(d<0\), choose it along \(\mathbf a-\mathbf b\). When \(d=0\), every pure direction in the measurement plane attains the bound. When \(|d|=1\), a shared spin eigenstate attains zero. Attainability of this sum bound does not mean it describes every allowed pair of variances; complete uncertainty regions contain more information.

For \(x,y\), the sum is at least one. Both the sharp-\(x\) state with variances \((0,1)\) and the diagonal pure state with \((1/2,1/2)\) attain it. A \(+z\) state instead has variances \((1,1)\) and \(M_{AB}=1\); it saturates the full product relation with product one. Thus full-product saturation can occur at products zero, one quarter, or one in these three pure preparations. It should not be confused with a universal minimum product.

The \(+z\) state and the maximally mixed state also have the same \(x,y\) variances. Their commutator expectations are respectively one and zero. This is a concrete reason that two variances alone do not recover the mixedness gap.

## 4.6 Second contrast: does purity imply saturation outside a qubit?

Change mathematical space explicitly: consider a one-dimensional particle wavefunction in \(L^2(\mathbb R)\). In dimensionless oscillator coordinates, take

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

The number state \(|n\rangle\) has
\(\langle a_{\rm osc}\rangle=\langle a_{\rm osc}^2\rangle=0\) and
\(\langle a_{\rm osc}^\dagger a_{\rm osc}\rangle=n\).
Expanding the squares and the symmetrized product gives

$$
V_Q=V_P=n+\frac12,\qquad C_{QP}=0,\qquad M_{QP}=\frac12.
$$

Therefore

$$
\mathcal U_{QP}=\left(n+\frac12\right)^2-\frac14=n(n+1).
$$

The ground state saturates. The first excited state is also pure, but its variance product is \(9/4\), its lower bound is \(1/4\), and its gap is two. Its normalized wavefunction is

$$
\psi_1(\xi)=\sqrt2\,\pi^{-1/4}\xi e^{-\xi^2/2}.
$$

Exercise 5 verifies the moments directly from this function. No finite-dimensional matrices are being substituted for the canonical commutator.

For physical position and momentum,
\(x=\sqrt{\hbar/(m\omega)}\,Q\) and
\(p=\sqrt{m\hbar\omega}\,P\), so the variance product and its gap acquire a factor \(\hbar^2\).

The failure of pure-state saturation is now easy to interpret. The orthogonal complement of \(|\psi\rangle\) is no longer one-dimensional. Its two fluctuation vectors need not be dependent. The exact mixedness factorization in section 4.3 is a qubit result, not a general identity identifying uncertainty with mixedness.

## 4.7 How does uncertainty recover the magnetic zero-point energy?

Return to chapter 3's transverse wavefunction and a static uniform field \(\mathbf B=B e_3\), with \(qB\ne0\). The kinetic momenta satisfy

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

With \(s=\operatorname{sgn}(qB)\), its equality condition is

$$
\pi_yf=is\,\pi_xf,
\qquad\text{equivalently}\qquad
(\pi_x+is\pi_y)f=0.
$$

This is exactly the annihilation equation used in chapter 3. Attainment of the uncertainty bound and membership in the lowest orbital level meet in the same first-order condition here.

These orbital moments are independent of a separate spin factor. The uncertainty relation alone does not select the spin orientation. In the \(g=2\) Pauli model, choosing the spin branch \(\sigma_z=s\) adds the energy \(-\hbar\omega_c/2\), canceling the positive orbital term. The cancellation leaves the momentum fluctuations intact.

For a spatially varying field, the commutator contribution is instead

$$
M_{\pi_x,\pi_y}=\frac{q\hbar}{2}\langle B_z\rangle.
$$

The expectation is taken in the state. One cannot replace it by a pointwise field, an RMS field, or \(\langle|B_z|\rangle\). A vanishing average can make this particular lower bound uninformative. The uniform-field energy formula used constancy explicitly.

## 4.8 What should we carry into dynamics?

The ordered fluctuation product separates covariance from a commutator expectation. Positivity gives an inequality; the qubit geometric product refines it to an exact identity. That identity separates measurement geometry from state mixedness, while its exceptional cases explain why a vanishing lower bound can be misleading.

For fixed qubit observables, rotating the state can change individual variances, covariance, and commutator expectation, but leaves their combined gap unchanged: a rotation preserves \(|\mathbf r|\). This follows immediately from the area-times-mixedness factorization. Chapter 5 will turn to evolution and ask what is preserved by unitary dynamics, and how the rotation itself follows from a generator.

## Six core exercises

1. **Prediction.** For \(A=\sigma_x,B=\sigma_y\), calculate \(V_A,V_B,C_{AB},M_{AB}\), the full gap, and the purity for \(\mathbf r=(e_1+e_2)/\sqrt2\), \(\mathbf r=(e_1+e_2)/2\), and \(\mathbf r=0\). Which bounds are saturated? Why does \(M_{AB}=0\) not make these observables compatible?
2. **Derivation.** Starting with the geometric product, derive all qubit moments and the exact gap. Prove the Gram-determinant identity by resolving \(\mathbf a,\mathbf b,\mathbf r\) in an orthonormal measurement-plane frame. Include parallel and zero-vector cases. Restore the factors for physical spin observables.
3. **Translation.** Prove the Gram positivity argument for a mixed state and the full equality condition, including zero variance. Derive covariance from \(V_{A+B}\). Explain what is being measured and why saturation need not minimize the product across all states.
4. **Assumption check.** Derive the optimal variance-sum lower bound for unit qubit directions and give attaining states for positive, negative, and zero \(\mathbf a\cdot\mathbf b\). Compare the \(+x\), \(+z\), and maximally mixed states for \(A=\sigma_x,B=\sigma_y\). Can the two variances alone identify purity?
5. **Counterexample.** Normalize \(\psi_1(\xi)\), calculate its position and derivative-momentum moments directly, and show that this pure state does not saturate the full relation. Restore the physical \(x,p\) units. Identify the dimension-dependent step of the pure-qubit argument that fails.
6. **Transfer.** Use the signed symmetric-gauge Gaussian to calculate the two kinetic-momentum means, second moments, and ordered cross moment. Recover both uncertainty saturation and the orbital energy bound. State the extra spin choice needed for the Pauli cancellation and the correct commutator expectation for nonuniform \(B_z\).

[Worked solutions](solutions/04-uncertainty-solutions.md).

## References and status

- E. Schrödinger, *About Heisenberg Uncertainty Relation* (1930), [translated and annotated text](https://arxiv.org/abs/quant-ph/9903100). The covariance improvement and product-based derivation are established.
- S. Mal, T. Pramanik, and A. S. Majumdar, *Detecting mixedness of qutrit systems using the uncertainty relation*, Physical Review A **87**, 012105 (2013), [DOI](https://doi.org/10.1103/PhysRevA.87.012105), [author preprint](https://arxiv.org/abs/1206.0884). Despite its title, equation (5) gives the exact single-qubit area-times-mixedness identity used here for unit axes. The [erratum](https://doi.org/10.1103/PhysRevA.87.039909) corrects qutrit formulas (10) and (14); the qubit result is separate.
- A. A. Abbott, P.-L. Alzieu, M. J. W. Hall, and C. Branciard, *Tight State-Independent Uncertainty Relations for Qubits*, Mathematics **4**, 8 (2016), [article](https://doi.org/10.3390/math4010008), [preprint](https://arxiv.org/abs/1512.02383). Geometric treatment of allowed uncertainty regions, including the distinction between an attainable sum bound and a complete region.
- J. C. Gutiérrez-Vega, *Robertson–Schrödinger uncertainty relation for qubits: a visual approach*, European Journal of Physics **42**, 035401 (2021), [DOI](https://doi.org/10.1088/1361-6404/abd98a), [author's institutional record](https://research.tec.mx/vivo-tec/display/AcademicArticleSCO_85102169184). Direct precedent for a conceptual Bloch-sphere treatment of covariance and pure-qubit equality.

The identities and physical mechanisms are established. The contribution intended here is their organization into an explicit route from geometric multiplication to fluctuation statistics and magnetic energy, with assumptions and exceptional cases visible. See the [exact checks](check_q5.py) and [internal audit](audits/04-uncertainty-audit.md). Neither verification nor this teaching sequence establishes research novelty or measured learning effectiveness.
