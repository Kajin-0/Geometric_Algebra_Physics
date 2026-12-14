# Worked solutions: chapter 4

Use \(V_A=\langle(\delta A)^2\rangle\), \(C_{AB}=\langle\{\delta A,\delta B\}\rangle/2\), and \(M_{AB}=\langle[A,B]\rangle/(2i)\). The full gap is \(\mathcal U_{AB}=V_AV_B-C_{AB}^2-M_{AB}^2\). All spin examples below first use dimensionless Pauli observables; the physical spin factors are restored explicitly.

## 1. Prediction: a zero expectation is not a zero commutator

For \(A=\sigma_x,B=\sigma_y\),

$$
V_A=1-r_x^2,\quad V_B=1-r_y^2,\quad
C_{AB}=-r_xr_y,\quad M_{AB}=r_z,
\quad \mathcal U_{AB}=1-|\mathbf r|^2.
$$

Thus:

| Bloch vector | \(V_A=V_B\) | \(C_{AB}\) | \(M_{AB}\) | Gap | Purity |
|---|---|---|---|---|---|
| \((e_1+e_2)/\sqrt2\) | \(1/2\) | \(-1/2\) | \(0\) | \(0\) | \(1\) |
| \((e_1+e_2)/2\) | \(3/4\) | \(-1/4\) | \(0\) | \(1/2\) | \(3/4\) |
| \(0\) | \(1\) | \(0\) | \(0\) | \(1\) | \(1/2\) |

The variance products are \(1/4,9/16,1\); the full lower bounds are \(1/4,1/16,0\). Only the first preparation saturates the full relation. None saturates the commutator-only relation, because each standard-deviation product is positive while \(|M_{AB}|=0\). Their variance sums are \(1,3/2,2\), so only the first saturates the \(x,y\) sum bound.

The operator commutator remains \(2i\sigma_z\) in all three cases. Its expectation vanishes because the states have no \(z\) polarization. For the first state, \(A+B\) has a sharp value \(\sqrt2\), so its zero variance requires the negative covariance \(C_{AB}=-1/2\). That statement does not assign simultaneous values to the separate \(x\) and \(y\) measurements.

## 2. Derivation: the exact geometric gap

The Clifford product and trace give

$$
AB=(\mathbf a\cdot\mathbf b)1
+i\boldsymbol\sigma\cdot(\mathbf a\times\mathbf b),
$$

$$
\langle A\rangle=\mathbf a\cdot\mathbf r,\qquad
\langle A^2\rangle=|\mathbf a|^2,
$$

and

$$
\langle\delta A\delta B\rangle
=\mathbf a\cdot\mathbf b
-(\mathbf a\cdot\mathbf r)(\mathbf b\cdot\mathbf r)
+i\mathbf r\cdot(\mathbf a\times\mathbf b).
$$

Taking real and imaginary parts yields the chapter's formulas for covariance and commutator expectation.

Put \(x=\mathbf a\cdot\mathbf r\), \(y=\mathbf b\cdot\mathbf r\), \(d=\mathbf a\cdot\mathbf b\). Expansion gives

$$
V_AV_B-C_{AB}^2
=|\mathbf a|^2|\mathbf b|^2-d^2
-|\mathbf b|^2x^2-|\mathbf a|^2y^2+2dxy.
$$

To calculate the remaining triple product geometrically, first suppose \(\mathbf a,\mathbf b\) are nonparallel and nonzero. Choose an orthonormal frame \(u,v,w\) with

$$
\mathbf a=a_0u,\qquad
\mathbf b=b_\parallel u+b_\perp v,\qquad
\mathbf r=r_1u+r_2v+r_3w,\qquad w=u\times v.
$$

The matrix whose columns are these vectors in this frame is

$$
T=\begin{pmatrix}
a_0&b_\parallel&r_1\\
0&b_\perp&r_2\\
0&0&r_3
\end{pmatrix}.
$$

Its determinant is the scalar triple product \(a_0b_\perp r_3\). Its Gram matrix is

$$
T^TT=
\begin{pmatrix}
|\mathbf a|^2&d&x\\
d&|\mathbf b|^2&y\\
x&y&|\mathbf r|^2
\end{pmatrix}.
$$

Since \(\det(T^TT)=(\det T)^2=M_{AB}^2\), expanding the last determinant gives

$$
M_{AB}^2
=|\mathbf r|^2(|\mathbf a|^2|\mathbf b|^2-d^2)
-|\mathbf b|^2x^2-|\mathbf a|^2y^2+2dxy.
$$

Subtracting proves

$$
\boxed{\mathcal U_{AB}
=|\mathbf a\wedge\mathbf b|^2(1-|\mathbf r|^2).}
$$

For parallel vectors, the centered observables are proportional, so the Gram determinant and the area both vanish. A zero vector gives a zero centered observable and the same conclusion. This handles those cases without choosing an undefined measurement-plane frame.

For nonzero area, the physical Bloch-ball condition implies that the gap is zero exactly for a pure state. Its relation to purity is

$$
\mathcal U_{AB}
=2|\mathbf a\wedge\mathbf b|^2(1-\operatorname{tr}\rho^2).
$$

For \(S_{\mathbf a}=(\hbar/2)A\), \(S_{\mathbf b}=(\hbar/2)B\), each variance, covariance, and commutator quantity is multiplied by \(\hbar^2/4\). Hence

$$
V_{S_{\mathbf a}}V_{S_{\mathbf b}}
-C_{S_{\mathbf a},S_{\mathbf b}}^2
-M_{S_{\mathbf a},S_{\mathbf b}}^2
=\frac{\hbar^4}{16}
|\mathbf a\wedge\mathbf b|^2(1-|\mathbf r|^2).
$$

The norm is the positive bivector coefficient norm, not the bivector's negative geometric square.

## 3. Translation: positivity, covariance, and equality

Set \(U=\delta A\sqrt\rho\), \(V=\delta B\sqrt\rho\). Then

$$
\operatorname{tr}(U^\dagger U)=V_A,\qquad
\operatorname{tr}(V^\dagger V)=V_B,
$$

$$
\operatorname{tr}(U^\dagger V)
=\operatorname{tr}(\rho\,\delta A\delta B)=C_{AB}+iM_{AB}.
$$

For any complex \(z_1,z_2\), the squared matrix norm of \(z_1U+z_2V\) is nonnegative. It equals

$$
\begin{pmatrix}z_1^*&z_2^*\end{pmatrix}
G\begin{pmatrix}z_1\\z_2\end{pmatrix}.
$$

Thus \(G\) is positive semidefinite and
\(V_AV_B\ge C_{AB}^2+M_{AB}^2\).

Equality in Cauchy–Schwarz means that \(U,V\) are linearly dependent. If \(V_A>0\), writing \(V=zU\) and taking the inner product with \(U\) gives

$$
z=(C_{AB}+iM_{AB})/V_A.
$$

If \(V_A=0\), then \(U=0\), its inner product with \(V\) is zero, and the determinant vanishes automatically. The case \(V_B=0\) is analogous. For both variances to vanish, the support of \(\rho\) must lie in the intersection of the eigenspaces \(A=\langle A\rangle\) and \(B=\langle B\rangle\).

The commutator-only bound is saturated precisely when the full relation is saturated and \(C_{AB}=0\), since the omitted term is nonnegative.

For a pure qubit, \(\langle\psi|\delta A|\psi\rangle=\langle\psi|\delta B|\psi\rangle=0\). Both fluctuation vectors lie in the one-dimensional complex orthogonal complement of \(|\psi\rangle\). This proves their dependence, including when one is zero.

For equal-unit observables, expanding the centered sum gives

$$
V_{A+B}=V_A+V_B+\langle\delta A\delta B+\delta B\delta A\rangle
=V_A+V_B+2C_{AB}.
$$

The three variances can be estimated on separate subsets of identically prepared copies. For Pauli observables, measuring \(A+B\ne0\) means measuring along \((\mathbf a+\mathbf b)/|\mathbf a+\mathbf b|\) and multiplying outcomes by \(|\mathbf a+\mathbf b|\). If the sum is zero, its variance is zero directly.

This experiment concerns preparation statistics. No joint sharp measurement of \(A,B\) or disturbance model has been assumed. Saturation is also state dependent: for \(x,y\), pure \(+x\), diagonal equatorial, and \(+z\) states all saturate the full relation while their variance products are \(0,1/4,1\).

## 4. Assumption check: a lower bound on the sum

For unit vectors, let \(S=\mathbf a\mathbf a^T+\mathbf b\mathbf b^T\) and \(d=\mathbf a\cdot\mathbf b\). Direct multiplication gives

$$
S(\mathbf a+\mathbf b)=(1+d)(\mathbf a+\mathbf b),
$$

$$
S(\mathbf a-\mathbf b)=(1-d)(\mathbf a-\mathbf b).
$$

Any vector perpendicular to their plane has eigenvalue zero. The maximum eigenvalue is \(1+|d|\). Therefore

$$
V_A+V_B=2-\mathbf r^TS\mathbf r
\ge2-(1+|d|)|\mathbf r|^2\ge1-|d|.
$$

For \(d>0\), choose
\(\mathbf r=(\mathbf a+\mathbf b)/\sqrt{2+2d}\).
Then both variances are \((1-d)/2\), attaining the lower bound.
For \(d<0\), choose
\(\mathbf r=(\mathbf a-\mathbf b)/\sqrt{2-2d}\).
Both variances are \((1+d)/2\), again attaining it.
For \(d=0\), any unit vector in the measurement plane has
\((\mathbf a\cdot\mathbf r)^2+(\mathbf b\cdot\mathbf r)^2=1\), so the sum is one.
At \(d=\pm1\), choose a shared spin eigenstate along \(\mathbf a\); both variances vanish.

For \(A=\sigma_x,B=\sigma_y\), the requested comparisons are:

| State | \(V_A\) | \(V_B\) | \(C_{AB}\) | \(M_{AB}\) | Gap | Purity |
|---|---|---|---|---|---|---|
| \(+x\) | \(0\) | \(1\) | \(0\) | \(0\) | \(0\) | \(1\) |
| \(+z\) | \(1\) | \(1\) | \(0\) | \(1\) | \(0\) | \(1\) |
| \(1_2/2\) | \(1\) | \(1\) | \(0\) | \(0\) | \(1\) | \(1/2\) |

The \(+x\) state saturates the sum bound. The \(+z\) and maximally mixed states have identical two variances and covariance, yet different purity and commutator expectation. Thus two variances alone do not identify purity. Attainment proves that the sum bound cannot be increased; it does not prove that every variance pair satisfying the sum inequality is physically realizable.

## 5. Counterexample: a pure state with a positive gap

Take \(Q=\xi\), \(P=-i\partial_\xi\), and

$$
\psi_1(\xi)=\sqrt2\,\pi^{-1/4}\xi e^{-\xi^2/2}.
$$

The Gaussian moments

$$
\int_{\mathbb R}e^{-\xi^2}d\xi=\sqrt\pi,\quad
\int_{\mathbb R}\xi^2e^{-\xi^2}d\xi=\frac{\sqrt\pi}{2},\quad
\int_{\mathbb R}\xi^4e^{-\xi^2}d\xi=\frac{3\sqrt\pi}{4}
$$

give \(\int|\psi_1|^2d\xi=1\). Parity gives \(\langle Q\rangle=0\).
Also \(\langle P\rangle=-i\int\psi_1\psi_1'd\xi=0\) by the vanishing boundary term.

The coordinate second moment is

$$
\langle Q^2\rangle
=\frac{2}{\sqrt\pi}\int\xi^4e^{-\xi^2}d\xi=\frac32.
$$

Since

$$
P\psi_1=-i\sqrt2\,\pi^{-1/4}(1-\xi^2)e^{-\xi^2/2},
$$

integration by parts, or the norm of \(P\psi_1\), gives

$$
\langle P^2\rangle
=\frac{2}{\sqrt\pi}\int(1-2\xi^2+\xi^4)e^{-\xi^2}d\xi
=\frac32.
$$

The ordered cross moment is

$$
\langle QP\rangle
=-\frac{i}{2}\int \xi\,\partial_\xi(\psi_1^2)d\xi
=\frac{i}{2}.
$$

Thus \(C_{QP}=0\), \(M_{QP}=1/2\), and

$$
\mathcal U_{QP}=\frac32\frac32-\frac14=2.
$$

The state has purity one but does not saturate. Its fluctuation vectors occupy an orthogonal complement of dimension greater than one, so orthogonality to \(|\psi_1\rangle\) no longer forces their linear dependence.

With \(x=\sqrt{\hbar/(m\omega)}Q\), \(p=\sqrt{m\hbar\omega}P\),

$$
V_x=\frac{3\hbar}{2m\omega},\qquad
V_p=\frac{3m\hbar\omega}{2},\qquad
C_{xp}=0,\qquad M_{xp}=\frac{\hbar}{2}.
$$

The variance product is \(9\hbar^2/4\) and the gap is \(2\hbar^2\). The qubit mixedness formula cannot be applied to this infinite-dimensional system.

## 6. Transfer: magnetic uncertainty and the orbital energy floor

Use a transverse state on \(\mathbb R^2\), and put
\(\ell^2=\hbar/|qB|\), \(s=\operatorname{sgn}(qB)\). The normalized density is

$$
|f|^2=\frac{1}{2\pi\ell^2}
e^{-(x^2+y^2)/(2\ell^2)}.
$$

Its coordinate moments are
\(\langle x\rangle=\langle y\rangle=\langle xy\rangle=0\) and
\(\langle x^2\rangle=\langle y^2\rangle=\ell^2\).
In symmetric gauge,

$$
\pi_x f=\frac{\hbar}{2\ell^2}(ix+sy)f,\qquad
\pi_y f=\frac{\hbar}{2\ell^2}(iy-sx)f.
$$

The means vanish by parity. Since the boundary terms vanish,

$$
\langle\pi_x^2\rangle=\|\pi_x f\|^2
=\frac{\hbar^2}{4\ell^4}\langle x^2+y^2\rangle
=\frac{\hbar^2}{2\ell^2}
=\frac{\hbar|qB|}{2}.
$$

The same expression holds for \(\pi_y\). For the ordered cross moment,

$$
\begin{aligned}
\langle\pi_x\pi_y\rangle
&=(\pi_x f,\pi_y f)\\
&=\frac{\hbar^2}{4\ell^4}
\left\langle(-ix+sy)(iy-sx)\right\rangle\\
&=\frac{is\hbar^2}{4\ell^4}\langle x^2+y^2\rangle
=\frac{iq\hbar B}{2}.
\end{aligned}
$$

Hence the covariance is zero, \(M_{\pi_x,\pi_y}=q\hbar B/2\), and the variance product exactly equals \(M_{\pi_x,\pi_y}^2\). Equivalently \(\pi_yf=is\pi_xf\), which is the equality condition with zero means.

For an arbitrary state in the common domain and uniform field,

$$
\begin{aligned}
2mE_{\rm orbital}
&=V_{\pi_x}+V_{\pi_y}
+\langle\pi_x\rangle^2+\langle\pi_y\rangle^2\\
&\ge2\sqrt{V_{\pi_x}V_{\pi_y}}
\ge\hbar|qB|.
\end{aligned}
$$

The Gaussian attains this lower bound because it has zero means, equal variances, zero covariance, and uncertainty saturation.

Tensoring this orbital state with either spin orientation leaves these orbital moments unchanged. To cancel the orbital energy in the \(g=2\) Pauli Hamiltonian, one must additionally choose \(\sigma_z=s\). Its spin energy is \(-q\hbar B s/(2m)=-\hbar|qB|/(2m)\). Momentum fluctuations do not vanish under that cancellation.

For nonuniform \(B_z\), the operator identity gives

$$
\langle[\pi_x,\pi_y]\rangle=iq\hbar\langle B_z\rangle,
\qquad M_{\pi_x,\pi_y}=\frac{q\hbar}{2}\langle B_z\rangle.
$$

The squared commutator contribution is therefore \(q^2\hbar^2\langle B_z\rangle^2/4\). It cannot be replaced by an average of \(B_z^2\), an average of \(|B_z|\), or a value at a selected point.

[Return to chapter 4](../04-uncertainty.md).
