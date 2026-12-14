# Worked solutions: chapter 3

These solutions use the signed charge \(q\), SI units, and the column-spinor action of \(\mathrm{Cl}(3,0)\) specified in [chapter 3](../03-squaring-operators.md). The potentials are smooth and real. Differential identities are first understood on a common smooth test-function domain; the transverse Gaussian below belongs to the natural whole-plane magnetic operator domain.

## 1. Prediction: charge, spin, and the lowest energies

For \(B>0\), a \(\sigma_3\) eigenstate with eigenvalue \(\eta\) has

$$
E_{\rm spin}=-\frac{q\hbar B}{2m}\eta.
$$

A positive charge has lower energy for \(\eta=+1\), with spin parallel to the field. A negative charge has lower energy for \(\eta=-1\), with spin antiparallel to the field. In both cases the magnetic moment aligns with the field in the lower-energy state.

At fixed orbital state the separation is

$$
\left|E_{\rm spin}(+1)-E_{\rm spin}(-1)\right|
=\frac{e\hbar B}{m}=\hbar\omega_c.
$$

For either charge sign, the favored transverse ladder is \(n\hbar\omega_c\), and the other is \((n+1)\hbar\omega_c\). The lowest two distinct transverse energies are \(0\) and \(\hbar\omega_c\). The first excited energy occurs both at \(n=1,\eta=s\) and at \(n=0,\eta=-s\), in addition to each level's orbital-center degeneracy.

At the transverse ground level,

$$
E_{\rm orbital}=\frac12\hbar\omega_c,\qquad
E_{\rm spin}=-\frac12\hbar\omega_c.
$$

Their sum vanishes while the orbital kinetic energy remains positive. Since \([\pi_x,\pi_y]=iq\hbar B\ne0\), a nonzero state cannot have both momenta sharply equal to zero: applying their commutator to such a state would give both zero and \(iq\hbar B\psi\).

## 2. Derivation: keep the product rule and the order

For any smooth \(f\),

$$
\begin{aligned}
[p_i,A_j]f
&=-i\hbar\left[(\partial_iA_j)f+A_j\partial_i f\right]
  +i\hbar A_j\partial_i f\\
&=-i\hbar(\partial_iA_j)f.
\end{aligned}
$$

Expanding the kinetic-momentum commutator gives

$$
\begin{aligned}
[\pi_i,\pi_j]
&=[p_i,p_j]-q[p_i,A_j]-q[A_i,p_j]+q^2[A_i,A_j]\\
&=iq\hbar(\partial_iA_j-\partial_jA_i)
=iq\hbar\epsilon_{ijk}B_k.
\end{aligned}
$$

The first and last commutators vanish because coordinate derivatives commute and the potentials multiply by ordinary functions. The middle terms do not vanish.

For one component of the spinor,

$$
\begin{aligned}
\pi_i^2 f
&=(-i\hbar\partial_i-qA_i)(-i\hbar\partial_i f-qA_i f)\\
&=-\hbar^2\partial_i^2 f+iq\hbar(\partial_iA_i)f
+2iq\hbar A_i\partial_i f+q^2 A_i^2f.
\end{aligned}
$$

Summing over \(i\) gives the full \(\pi^2 f\) in section 3.2. This operator is spin independent but still has derivatives and position-dependent coefficients.

Pair the off-diagonal terms in the Clifford square:

$$
K^2=\sum_i\pi_i^2+
\sum_{i<j}e_i e_j(\pi_i\pi_j-\pi_j\pi_i).
$$

The contributions are

$$
\begin{aligned}
e_1e_2[\pi_1,\pi_2]&=(Ie_3)(Iq\hbar B_3)=-q\hbar B_3e_3,\\
e_2e_3[\pi_2,\pi_3]&=(Ie_1)(Iq\hbar B_1)=-q\hbar B_1e_1,\\
e_1e_3[\pi_1,\pi_3]&=(-Ie_2)(-Iq\hbar B_2)=-q\hbar B_2e_2.
\end{aligned}
$$

Hence \(K^2=\pi^2-q\hbar\mathbf B\).

Replacing \(\pi_i\pi_j\) by \(\pi_j\pi_i\) would be invalid. In cross-product notation, declaring \(\boldsymbol\pi\times\boldsymbol\pi=0\) makes the same mistake. Another wrong route is making \([p_i,A_j]=0\) by omitting the derivative of \(A_j\).

## 3. Translation and gauge covariance

Write

$$
U=e^{iq\chi/\hbar},\qquad
A_i'=A_i+\partial_i\chi,\qquad
\Phi'=\Phi-\partial_t\chi,\qquad
\psi'=U\psi.
$$

Since \(\partial_iU=(iq/\hbar)(\partial_i\chi)U\),

$$
\begin{aligned}
\pi_i'(U\psi)
&=-i\hbar(\partial_iU)\psi-i\hbar U\partial_i\psi
-q(A_i+\partial_i\chi)U\psi\\
&=U(-i\hbar\partial_i-qA_i)\psi
=U\pi_i\psi.
\end{aligned}
$$

For the temporal energy operator,

$$
\begin{aligned}
D_t'(U\psi)
&=i\hbar(\partial_tU)\psi+i\hbar U\partial_t\psi
-q(\Phi-\partial_t\chi)U\psi\\
&=U(i\hbar\partial_t-q\Phi)\psi
=UD_t\psi.
\end{aligned}
$$

Here \(i\hbar\partial_tU=-q(\partial_t\chi)U\), so the gauge terms cancel with the stated signs.

The Pauli matrices commute with the scalar phase, so \(K'(U\psi)=UK\psi\). Apply this identity again to \(K\psi\):

$$
K'^2(U\psi)=UK^2\psi,\qquad
\left(D_t'-\frac{K'^2}{2m}\right)\psi'
=U\left(D_t-\frac{K^2}{2m}\right)\psi.
$$

The transformed Pauli equation is satisfied whenever the original one is. The phase need not be spatially or temporally constant.

Starting from \(\mathbf A=0,\Phi=0\) produces
\(\mathbf A'=\nabla\chi,\Phi'=-\partial_t\chi\), with both fields zero. The transformed wavefunction gives the same probability density and covariantly transformed mechanical observables.

By contrast, \(\mathbf B=0\) alone allows \(\mathbf E\ne0\). For example \(\mathbf A=0,\Phi=-E_0x\) gives a uniform electric field. Even when both fields vanish locally, a global phase transformation must respect topology and boundary conditions. The calculation proves no general claim that every curl-free potential can be removed everywhere.

## 4. Transfer: a normalized transverse zero mode

Put \(\ell=\ell_B\), so \(qB=s\hbar/\ell^2\), with \(s=\pm1\). For

$$
f=C\exp\left[-\frac{x^2+y^2}{4\ell^2}\right],
$$

normalization on the plane requires

$$
1=|C|^2\int_0^{2\pi}d\theta\int_0^\infty
r e^{-r^2/(2\ell^2)}\,dr=|C|^2\,2\pi\ell^2.
$$

Choose the irrelevant overall phase so \(C=1/\sqrt{2\pi\ell^2}\).
In the symmetric gauge,

$$
\pi_x=-i\hbar\partial_x+\frac{qB}{2}y,\qquad
\pi_y=-i\hbar\partial_y-\frac{qB}{2}x.
$$

Since \(\partial_x f=-x f/(2\ell^2)\) and likewise for \(y\),

$$
\pi_x f=\frac{\hbar}{2\ell^2}(ix+sy)f,\qquad
\pi_y f=\frac{\hbar}{2\ell^2}(iy-sx)f.
$$

Their required combination vanishes:

$$
(\pi_x+is\pi_y)f
=\frac{\hbar}{2\ell^2}
\bigl[ix+sy+is(iy-sx)\bigr]f=0.
$$

Therefore \(a f=0\). The transverse first-order matrix is

$$
K_\perp=\sigma_x\pi_x+\sigma_y\pi_y
=\begin{pmatrix}0&\pi_x-i\pi_y\\\pi_x+i\pi_y&0\end{pmatrix}.
$$

If \(s=+1\), take \(\chi_s=(1,0)^T\); its only possible output is the lower component \((\pi_x+i\pi_y)f=0\). If \(s=-1\), take \(\chi_s=(0,1)^T\); its only possible output is the upper component \((\pi_x-i\pi_y)f=0\). In either case \(K_\perp(f\chi_s)=0\).

The ladder identity gives

$$
(\pi_x^2+\pi_y^2)f
=2\hbar|qB|\left(a^\dagger a+\frac12\right)f
=\hbar|qB|f.
$$

The orbital energy is \(\hbar|qB|/(2m)=\hbar\omega_c/2\).
The spin interaction is its negative, since \(qB\,s=|qB|\).

The same planar wavefunction extended constantly in \(z\) has infinite norm on \(\mathbb R^3\). Instead take a normalized smooth longitudinal packet \(g(z)\). Then

$$
\psi(\mathbf x)=f(x,y)\chi_s g(z),\qquad
\langle H_{\rm P}\rangle
=\frac{\hbar^2}{2m}\int_{\mathbb R}|g'(z)|^2\,dz.
$$

This is positive for every normalized \(g\) in the kinetic-energy form domain: zero derivative would make it constant, and no nonzero constant lies in \(L^2(\mathbb R)\). Broadening a fixed normalized packet makes its energy arbitrarily small. More generally the transverse Hamiltonian and \(p_z^2/(2m)\) are separately nonnegative, so any full zero-energy eigenstate would have to satisfy \(\partial_z\psi=0\) and could not be normalized on all of \(\mathbb R^3\). The spectral infimum is zero without a normalizable three-dimensional zero eigenstate. Transverse zero energy and a three-dimensional bound state are different statements.

## 5. Assumption check: factorization and the low-energy limit

Every Hermitian two-by-two matrix can be written
\(\beta=b_0 1_2+b_j\sigma_j\), with real coefficients. Thus

$$
\{\beta,\sigma_i\}=2b_0\sigma_i+2b_i1_2.
$$

Linear independence forces \(b_0=b_1=b_2=b_3=0\) if all three anticommutators vanish. This contradicts \(\beta^2=1\).

Why is choosing the three Pauli matrices general enough? For any two-by-two Hermitian triple obeying the spatial Clifford relations, each \(\alpha_i\) is conjugated to \(-\alpha_i\) by another generator. Its trace is therefore zero. Write \(\alpha_i=\mathbf a_i\cdot\boldsymbol\sigma\); their anticommutators require \(\mathbf a_i\cdot\mathbf a_j=\delta_{ij}\). These three vectors span all traceless Hermitian matrices. Anticommutation with this whole span is the same obstruction just proved. This excludes the stated massive, three-dimensional, Hermitian linear ansatz in two components, not every two-component relativistic model in every dimension.

For the four-by-four matrices in the chapter, block multiplication gives

$$
\alpha_i\alpha_j=
\begin{pmatrix}\sigma_i\sigma_j&0\\0&\sigma_i\sigma_j\end{pmatrix},
\qquad
\alpha_i\beta=-\beta\alpha_i,\qquad
\beta^2=1_4.
$$

Therefore

$$
\begin{aligned}
H_{\rm D,0}^2
&=c^2\sum_i p_i^2
+c^2\sum_{i<j}\{\alpha_i,\alpha_j\}p_i p_j\\
&\quad+mc^3\sum_i\{\alpha_i,\beta\}p_i+m^2c^4\\
&=(c^2p^2+m^2c^4)1_4.
\end{aligned}
$$

The free momenta commute; this is where their order could be interchanged.
After minimal coupling and removing the rest-energy phase, the exact equations are

$$
D_tu=cKw,\qquad (2mc^2+D_t)w=cKu.
$$

Neglecting \(D_tw\) compared with \(2mc^2w\) at leading order gives
\(w\simeq Ku/(2mc)\). Substitution, without commuting \(K\) through a position-dependent quantity, gives

$$
D_tu\simeq\frac{K^2u}{2m}
=\left(\frac{\pi^2}{2m}
-\frac{q\hbar}{2m}\boldsymbol\sigma\cdot\mathbf B\right)u.
$$

Adding \(q\Phi u\) produces the Pauli Hamiltonian. The approximation needs small kinetic couplings and residual covariant derivatives on the relevant positive-energy states. It is not justified merely by a gauge choice making a displayed potential small, and is not uniform over arbitrarily high momenta. Higher-order terms require the normalization correction as well as operator ordering.

Finally, every

$$
H_g=\frac{\pi^2}{2m}+q\Phi-g\frac{q}{2m}\mathbf S\cdot\mathbf B
$$

has the same free limit and is rotation covariant and electromagnetically gauge covariant. For nonzero \(q\), these facts cannot distinguish \(g=0,2\), or another value. The minimally coupled Dirac parent supplies the dynamical input selecting \(g=2\) at this order. For \(q=0\), the charge-based definition does not determine \(g\). The Born rule and spin representation were assumed throughout.

## 6. Counterexample and extension: a square need not be an equivalent equation

### A first-order constraint lost on squaring

Take a free periodic box of volume \(V\) so a constant spatial wavefunction is normalizable. Let

$$
v_-=\begin{pmatrix}0\\0\\1\\0\end{pmatrix},
\qquad \beta v_-=-v_-,
\qquad
\Psi(t,\mathbf x)=V^{-1/2}e^{-imc^2t/\hbar}v_-.
$$

It has zero spatial momentum and satisfies

$$
\bigl[(i\hbar\partial_t)^2-m^2c^4\bigr]\Psi=0.
$$

But

$$
(i\hbar\partial_t-\beta mc^2)\Psi
=(mc^2+mc^2)\Psi=2mc^2\Psi\ne0.
$$

The negative-\(\beta\) eigenspinor requires \(e^{+imc^2t/\hbar}\) in the first-order free equation. Squaring lost the relation between the time dependence and the internal component. This enlarged solution set is a mathematical fact, independent of the subsequent physical interpretation of the negative-energy sector.

### The electric commutator

Acting on a smooth test component,

$$
\begin{aligned}
[D_t,\pi_i]
&=[i\hbar\partial_t,-qA_i]+[-q\Phi,-i\hbar\partial_i]\\
&=-iq\hbar\partial_t A_i-iq\hbar\partial_i\Phi
=iq\hbar E_i.
\end{aligned}
$$

The other commutators vanish because ordinary coordinate derivatives commute and multiplication by the potentials commutes.

The block algebra gives

$$
K_{\rm D}^2
=c^2\left(\pi^2-q\hbar\boldsymbol\Sigma\cdot\mathbf B\right)+m^2c^4,
\qquad
[D_t,K_{\rm D}]
=iq\hbar c\,\boldsymbol\alpha\cdot\mathbf E.
$$

Preserve the factor order:

$$
\begin{aligned}
(D_t+K_{\rm D})(D_t-K_{\rm D})
&=D_t^2-D_tK_{\rm D}+K_{\rm D}D_t-K_{\rm D}^2\\
&=D_t^2-K_{\rm D}^2-[D_t,K_{\rm D}].
\end{aligned}
$$

Any solution of the first-order Dirac equation therefore satisfies

$$
\left[
D_t^2-c^2\pi^2-m^2c^4
+q\hbar c^2\boldsymbol\Sigma\cdot\mathbf B
-iq\hbar c\boldsymbol\alpha\cdot\mathbf E
\right]\Psi=0.
$$

The multiplication order fixes the minus sign of the electric term. Reversing the two first-order factors is a different operator calculation.

There are two errors in calling this an automatically equivalent scalar wave equation. Dropping commutators discards the actual magnetic and electric matrix terms. Even the correct squared equation admits solutions excluded by the original first-order constraint.

For an explicitly time-dependent Hamiltonian, the product rule also gives

$$
\begin{aligned}
(i\hbar\partial_t)^2\Psi
&=i\hbar\partial_t(H_{\rm D}\Psi)\\
&=i\hbar(\partial_tH_{\rm D})\Psi
+H_{\rm D}(i\hbar\partial_t\Psi)\\
&=\left[i\hbar(\partial_tH_{\rm D})+H_{\rm D}^2\right]\Psi.
\end{aligned}
$$

The electric term in the covariant equation is not an imaginary energy assigned to the particle. It belongs to a second-order differential consequence of a Hermitian first-order dynamics, with its inherited constraints.

[Return to chapter 3](../03-squaring-operators.md).
