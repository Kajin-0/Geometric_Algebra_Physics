# 3. Changing a field

**Core route.** The central lesson is §3.1's product rule, non-null rigidity
and null traveling-profile freedom. The candidate-field compatibility test
and §§3.2–3.4 are optional extensions. Continue to
[Combining fields](04-superposition.md) when you can explain why an inverse
and a kernel permit different kinds of modulation.

If an electromagnetic field is a solution, can its amplitude or polarization be changed locally without introducing sources? This question reveals an unexpected connection between energy flow, algebraic singularity and the geometry of radiation.

## 3.1 Duality and local modulation

Multiplication by \(e^{I\theta}\) mixes the electric and magnetic parts of \(F\). A constant angle preserves source-free Maxwell equations. Let both the amplitude and angle vary: \(F'=F e^{\alpha+I\theta}\), with real functions \(\alpha,\theta\). The product rule for a vacuum solution gives

$$\partial F'=[\partial\alpha+(\partial\theta)I]F'.$$

For a non-null field, multiplication by its inverse yields \(\partial\alpha=\partial\theta=0\) if \(F'\) is also source-free. The two grades are independent. On a connected non-null region only constant complex scaling is possible.

A null field has no inverse. For example, for a constant null \(F_0\) and null direction \(k\) with \(kF_0=0\),

$$F(x)=F_0 A(k\cdot x)e^{I\theta(k\cdot x)}$$

is a vacuum solution for any smooth real \(A,\theta\). Arbitrary traveling-wave shape emerges from algebraic noninvertibility.

A related compatibility test starts with a smooth invertible candidate bivector \(G\), not necessarily a Maxwell solution. Write \((\partial G)G^{-1}=V+WI\), where \(V,W\) are vectors. There exist real \(\alpha,\theta\) with \(Ge^{\alpha+I\theta}\) source-free precisely when \(V=-\partial\alpha,\ W=-\partial\theta\). On a simply connected open region this is equivalent to \(\partial\wedge V=\partial\wedge W=0\). This is a differential compatibility criterion, with connections to Rainich reconstruction.

## 3.2 How rigid is a nearly null field?

**Optional extension.** This quantifies the preceding core distinction.

The binary distinction above suggests a quantitative question. Write \(\mathbf Z=\mathbf E+ic\mathbf B\) and let \(h\) be a smooth complex multiplier. For a source-free base field,

$$\mathcal D(h\mathbf Z)=M_{\mathbf Z}(s,\mathbf q)
=\begin{pmatrix}\mathbf q\cdot\mathbf Z\\s\mathbf Z+i\mathbf q\times\mathbf Z\end{pmatrix},\quad
s=c^{-1}\partial_t h,\quad\mathbf q=\nabla h.$$

Use positive Euclidean/Hermitian norms in the chosen inertial frame. The four complex singular values squared are

$$\lambda_\pm=E^2+c^2B^2\pm2c|\mathbf E\times\mathbf B|
=\frac{2}{\epsilon_0}(u\pm|\mathbf S|/c),$$

each with complex multiplicity two. To prove this, choose a constant duality rotation making the real and imaginary vectors orthogonal, then choose spatial axes so \(\mathbf Z=a\hat x+ib\hat y\), \(a,b\ge0\). The map splits, in input order \((s,q_z)\) and \((q_x,q_y)\), into two blocks

$$\begin{pmatrix}a&b\\ib&ia\end{pmatrix},\qquad
\begin{pmatrix}a&ib\\-b&-ia\end{pmatrix}.$$

Both have squared singular values \(a^2+b^2\pm2ab\). This proves the formula, including degenerate cases by continuity.

In normalized units the singular values are \(\sqrt{1\pm v_E/c}\). The condition number is \(\sqrt{(1+v_E/c)/(1-v_E/c)}\), infinite for nonzero null fields. For example, it is 1 at zero flux, 4.36 at \(0.9c\), and 14.11 at \(0.99c\).

The sharp pointwise lower bound is

$$\boxed{\|\mathcal D(h\mathbf Z)\|^2\ge\frac{2}{\epsilon_0}(u-|\mathbf S|/c)(|\nabla h|^2+c^{-2}|\partial_t h|^2).}$$

The residual includes electric and magnetic Maxwell equation violations. It is not automatically a physically realizable electric source or a power expenditure. The observer-frame normalization is not Lorentz invariant. The spectral formula has been numerically checked; literature priority is not established.

## 3.3 Null fields: twist and coupled modulation (advanced)

For a nonzero null field let \(\mathbf n=\mathbf S/(cu)\), and define the null one-form \(\ell=c\,dt-\mathbf n\cdot d\mathbf x\). For a real amplitude-only modulation, source-free preservation requires \(d\alpha=f\ell\) for real \(f\). This follows because a real vector annihilating a nonzero null bivector must lie on its unique principal null line.

Exterior differentiation gives \(df\wedge\ell+f\,d\ell=0\), hence

$$f\ell\wedge d\ell=0.$$

If \(\ell\wedge d\ell\ne0\) throughout a connected region, \(\alpha\) must be constant. If \(\ell\wedge d\ell=0\) on an open region, Frobenius' theorem gives a local wavefront coordinate \(U\) with \(\ell=g\,dU\); any \(\alpha(U)\) works locally. Pure duality modulation obeys the same criterion. This is related to established null Rainich theory; global wavefront coordinates need not exist.

For coupled modulation, define \(D_t=\partial_t+c\mathbf n\cdot\nabla\), \(\nabla_\perp=(1-\mathbf n\mathbf n^{\mathsf T})\nabla\). In a local oriented frame with \(\mathbf n=\hat z\), \(\mathbf Z\) is proportional to \(\hat x+i\hat y\). Direct substitution into \(M_{\mathbf Z}\) gives, for \(h=e^{\alpha+i\theta}\),

$$\frac{\|\mathcal D(h\mathbf Z)\|^2}{|h\mathbf Z|^2}
=c^{-2}[(D_t\alpha)^2+(D_t\theta)^2]+|\nabla_\perp\theta-\mathbf n\times\nabla_\perp\alpha|^2.$$

The two terms must vanish independently. Both modulations are advected along the energy flow and their transverse gradients obey a Cauchy–Riemann-like relation. Their transverse gradients have equal lengths and are orthogonal. These are local necessary and sufficient conditions, not a guarantee of nonconstant globally defined multipliers.

## 3.4 Finite duration and aperture (advanced)

On all of space, for a finite-energy vacuum field and sufficiently regular \(Y=h\mathbf Z\) vanishing at \(t=0,T\), use the unitary evolution \(U(t)=e^{-ict\nabla\times}\). The interaction-picture variable \(W(t)=U(-t)Y(t)\) obeys \(W'=U(-t)(\partial_t+ic\nabla\times)Y\). Hilbert-space Dirichlet Poincaré gives

$$\int_0^T\int\|\mathcal D Y\|^2\,dVdt\ge\frac{\pi^2}{c^2T^2}\int_0^T\int|Y|^2\,dVdt.$$

This is sharp for a nonzero vacuum base field using \(h(t)=\sin(\pi t/T)\). The divergence term vanishes for this choice. It measures the residual needed to switch on and off a field globally; it is not a bandwidth or diffraction bound.

For a plane-fronted field \(\mathbf Z=A(\zeta)(\hat x+i\hat y)\), \(\zeta=z-ct\), the residual divided by \(|\mathbf Z|^2\) is

$$c^{-2}|\partial_t h|_\zeta^2+|\partial_xh+i\partial_yh|^2.$$

Let \(h\) vanish on the boundary of a fixed bounded transverse aperture \(\Omega\) and at times \(0,T\) in retarded coordinates. Integrate over the aperture, time and \(\zeta\), with weight \(|\mathbf Z(\zeta)|^2\) and finite nonzero integrals. Integration by parts makes the transverse cross term vanish; the two Dirichlet Poincaré inequalities yield the sharp normalized residual

$$\eta_{\min}^2=\frac{\pi^2}{c^2T^2}+\lambda_1(\Omega),\qquad
\eta^2=\frac{\int\|\mathcal D(h\mathbf Z)\|^2}{\int|h\mathbf Z|^2}.$$

Equality uses the first transverse Dirichlet eigenfunction times the fundamental temporal sine (and any admissible nonzero retarded-coordinate envelope). For a disk of radius \(R\), \(\lambda_1=j_{0,1}^2/R^2\), \(j_{0,1}\simeq2.404826\). The spatial and temporal contributions are equal at \(T=\pi R/(cj_{0,1})\), about 4.36 fs for \(R=1\,\mu\mathrm m\). The ideal base plane front is not spatially finite-energy, but the aperture-confined modification may be.

### Try it

- Recover the null modulation condition directly for \(\mathbf Z=\hat x+i\hat y\).
- Compare the residual for a slowly modulated field with \(v_E=0\) and \(v_E=0.99c\).
- Explain why nonzero twist prohibits independent real amplitude modulation, but does not by itself prohibit coupled complex modulation.

