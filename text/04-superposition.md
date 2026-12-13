# 4. Combining fields

**Core route.** Read §§4.1–4.2, §4.4 and the elementary sandwich identity
at the start of §4.5. The three-field triangle, angular/Fourier obstruction
and universal classification are optional extensions. The worked
[field laboratory](field-laboratory.md) supplies a concrete two-wave example.
Continue to [Rotating a field](05-rotating-fields.md).

Maxwell's equations are linear, but their solutions carry nonlinear geometric relationships. What happens when we multiply, rather than add, two electromagnetic fields?

## 4.1 Two crossing radiation fields

The product of two bivectors contains scalar, bivector and pseudoscalar grades. The anticommutator extracts the scalar and pseudoscalar; the commutator extracts the bivector. If \(F_1,F_2\) are individually null, then

$$(F_1+F_2)^2=F_1F_2+F_2F_1.$$

Let their local energy densities be \(u_1,u_2>0\) and their propagation directions enclose angle \(\varphi\). The proper energy density of their sum is exactly

$$\boxed{\chi=\sqrt{u_1u_2}(1-\cos\varphi).}$$

This does not depend on relative duality phase. To see why, choose directions \(\hat z\) and \(\sin\varphi\,\hat x+\cos\varphi\,\hat z\). With the complex bivector notation,

$$\mathbf Z_1=A_1e^{i\theta_1}(\hat x+i\hat y),\quad
\mathbf Z_2=A_2e^{i\theta_2}(\cos\varphi\,\hat x-\sin\varphi\,\hat z+i\hat y).$$

Their bilinear dot product is \(A_1A_2e^{i(\theta_1+\theta_2)}(\cos\varphi-1)\). Since \(u_i=\epsilon_0 A_i^2\) and \(\chi=\epsilon_0|\mathbf Z_1\cdot\mathbf Z_2|\), the law follows.

Any two nonzero null fields with distinct directions give a non-null sum. Co-propagating fields instead remain null or cancel. For equal individual densities \(u_0\), the ratio \(\chi/(2u_0)\) equals \(\sin^2(\varphi/2)\): 6.70% at 30 degrees, 50% at 90 degrees, 100% for opposite directions.

## 4.2 Can local energy flow stop?

The Hermitian overlap, unlike the bilinear dot product, gives

$$u=u_1+u_2+2\sqrt{u_1u_2}\cos^2(\varphi/2)\cos\delta,$$

where \(\delta=\theta_2-\theta_1\) in the chosen polarization bases. Then \(v_E/c=\sqrt{1-\chi^2/u^2}\) whenever \(u>0\).

For equal intensities and \(\delta=\pi\), the total energy density equals \(\chi>0\) for every nonzero crossing angle. Thus the net local Poynting vector vanishes, even for a very small angle. No individual photon has been stopped; interference changes the total field and its stress-energy. The local result does not imply global zero energy flux or a stationary pulse.

## 4.3 Three radiation fields: a triangle in the invariant plane

**Optional extension.** The core route resumes at §4.4.

For three null fields, the square of their sum is the sum of three mutual anticommutators. Define

$$L_{ij}=\sqrt{u_iu_j}(1-\cos\varphi_{ij}),\qquad L_\Sigma=L_{12}+L_{23}+L_{31}.$$

Independent duality rotations change the phases of the three complex mutual invariants by \(\theta_i+\theta_j\). These three phase sums can be prescribed independently: solve the invertible real linear system for the three angles and then reduce modulo \(2\pi\).

The attainable proper energy densities therefore form the interval

$$\boxed{\max(0,2L_{\max}-L_\Sigma)\le\chi\le L_\Sigma.}$$

Zero is attainable if and only if the three lengths satisfy triangle inequalities. The triangle closes in the scalar–pseudoscalar plane, not physical space. A zero invariant is either a null total field or the zero field; with three distinct directions the three nonzero polarization lines have linearly independent representatives (the projective null conic has no three collinear distinct points), so the sum cannot vanish. The last fact can also be verified via a Vandermonde parametrization of the null conic. Global nullity over an extended region is a different, differential question.

## 4.4 When do fields commute?

The commutator corresponds, up to the conventional overall sign and factor, to \(i\mathbf Z_1\times\mathbf Z_2\). Thus if \(F_1\ne0\),

$$[F_1,F_2]=0\quad\Longleftrightarrow\quad F_2=(a+Ib)F_1$$

for real \(a,b\). If both fields are vacuum solutions and \(F_1\) is non-null throughout a connected region, the result of Chapter 3 forces \(a,b\) to be constant. Algebraic commutation has become differential rigidity.

## 4.5 The sandwich product

Let \(K=(AB+BA)/2\). This scalar–pseudoscalar element commutes with both bivectors, and

$$ABA=2KA-A^2B.$$

For non-null \(A\), \(B\mapsto ABA^{-1}=2KA/A^2-B\) is an involution preserving \(B^2\). In an electromagnetic rest frame of \(A\), choose its common electric/magnetic axis as \(z\). The map is a half-turn of field components about \(z\), without rotating the coordinates.

For nonzero null \(A\), \(B\mapsto ABA=2KA\) has complex rank one and its square as a map is zero. It sends inputs to zero or to the null line of \(A\); it is not an ordinary projector.

Consider a constant non-null \(A\) and a vacuum plane wave \(Z_B=\mathbf b h(\mathbf n\cdot\mathbf x-ct)\), with \(\varphi\) the angle of \(\mathbf n\) to the axis of \(A\). The normalized sandwich has exact residual

$$\|\mathcal D(ABA^{-1})\|_{\rm RS}/|\mathbf b|=2|\sin\varphi|\,|h'|.$$

Here the norm denotes the combined Maxwell residual of the complex-vector representation, not a Clifford scalar norm. For a derivation take \(\mathbf n=(\sin\varphi,0,\cos\varphi)\), \(\mathbf b=\cos\varphi\,\hat x-\sin\varphi\,\hat z+i\hat y\) up to complex scaling. The transformed polarization is \(-\mathbf b-2\sin\varphi\,\hat z\); the first term already solves Maxwell's equations and the second has residual magnitude \(2|\sin\varphi|\,|\mathbf b||h'|\). Only the two principal directions survive for a nonconstant wave. Fourier decomposition in that rest frame implies that no nonzero spatially square-integrable vacuum field on all of space can be preserved by this constant sandwich: admissible Fourier support is confined to two lines, a set of measure zero. Assumptions include finite energy in this frame and sufficient regularity for the evolution.

## 4.6 Why nonlinear composition fails universally (advanced)

Let \(\Phi:\mathbb C^3\to\mathbb C^3\) be real \(C^1\), with fixed coordinates, no explicit spacetime dependence, and no field derivatives. Suppose \(\Phi(\mathbf Z(x))\) solves vacuum Maxwell for every smooth vacuum solution \(\mathbf Z(x)\).

Then

$$\boxed{\Phi(\mathbf Z)=\mathbf C+p\mathbf Z,\qquad p\in\mathbb C\text{ constant}.}$$

Proof: at any constant background \(\mathbf Z_0\), consider an exact plane-wave perturbation \(\mathbf Z=\mathbf Z_0+\mathbf b h(\mathbf n\cdot\mathbf x-ct)\), with real \(h\) vanishing at the chosen event and nonzero \(h'\). The chain rule forces \(L=D\Phi_{\mathbf Z_0}\) to preserve every complex polarization line \(L_{\mathbf n}=\{\mathbf b:\mathbf n\cdot\mathbf b=0,\mathbf n\times\mathbf b=-i\mathbf b\}\). Since \(L_{\mathbf n}\oplus L_{-\mathbf n}=\mathbf n^\perp_{\mathbb C}\), it preserves every complexified transverse plane and, by intersection, every complexified real spatial line.

Preserving coordinate lines forces \(L\) to act separately on each complex coordinate. Preserving the line spanned by \(\hat e_j+\hat e_k\) makes these real-linear complex-coordinate actions identical; thus \(L(\mathbf b)=p\mathbf b+q\overline{\mathbf b}\). Conjugation exchanges opposite polarization lines, so preserving each individually forces \(q=0\). This holds at every background. Off-diagonal derivatives vanish, so each output component depends only on its own input component. Their common complex derivative \(p\) must therefore be constant because the input coordinates vary independently. Integration proves the assertion.

For a real \(C^1\) map of \(N\) independent fields the same argument applied to each input gives \(C+\sum_j(a_j+Ib_j)F_j\). In detail, the partial derivative with respect to each complex input field is a scalar times the identity. Across the three spatial output components, dependence is separated into disjoint coordinate groups of all \(N\) inputs, so each common scalar must be constant. This proves the finite-input statement.

Linearity tells us superposition works; this theorem shows that there are no universal nonlinear pointwise substitutes under the stated assumptions. It does not rule out special solution classes, differential symmetries, coordinate transformations or nonlinear physical theories.

### Try it

- Calculate the proper energy density of two oppositely directed null fields of unequal intensity.
- For three equal-intensity fields with mutual angles of 120 degrees, construct duality phases satisfying the triangle criterion.
- Show that the null sandwich map is nilpotent directly from associativity.
- Why does a simultaneous rotation of field and coordinates evade the obstruction in Section 4.5?

The last question leads toward rotors, connections and covariance.

