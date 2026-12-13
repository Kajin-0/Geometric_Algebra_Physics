# 5. Rotating a field: discovering connections and curvature

**Core route.** Read §§5.1–5.3 for the product rule, frame connection and
curvature. Sections 5.4–5.5 are optional applications requiring calibrated
transport responses. Finish the core with the
[field laboratory](field-laboratory.md), which revisits all five chapters.

If the electromagnetic field is a geometric plane element, why not rotate it at every point? This experiment exposes the difference between changing a physical field and changing the frame used to describe it. It also introduces the covariant derivative without requiring general relativity in advance.

## 5.1 Rotate, then differentiate

Use chapter 1's flat spacetime conventions. Let \(R(x)\) be a smooth proper orthochronous spacetime rotor, with \(R\widetilde R=1\). It acts on any multivector \(X\) by \(X'=RX\widetilde R\). Define

$$\Omega_\mu=2(\partial_\mu R)\widetilde R.$$

Differentiating the normalization shows that the reverse of \(\Omega_\mu\) is its negative. For a Lorentz rotor it is a bivector (an infinitesimal generator of rotations and boosts). The product rule now gives

$$\partial_\mu X'=R(\partial_\mu X)\widetilde R+\frac12[\Omega_\mu,X'].$$

Here \([U,V]=UV-VU\), without a factor of one half. The first contribution is the rotated original derivative; the second is due to the changing rotation itself.

## 5.2 A derivative that respects the frame

Remove the frame contribution by defining

$$D_\mu X'=\partial_\mu X'-\frac12[\Omega_\mu,X'].$$

Then \(D_\mu X'=R(\partial_\mu X)\widetilde R\). Rotate the reciprocal basis too, \(\Gamma^\mu=R\gamma^\mu\widetilde R\). In particular \(D_\mu\Gamma^\nu=0\). Consequently

$$\Gamma^\mu D_\mu F'=R(\partial F)\widetilde R=J'.$$

This is a change of local representation, not a transformation of the spacetime coordinates. Both the field and the geometric objects used to express the derivative must be transformed. A local frame need not be a coordinate basis. A physical change of field at fixed laboratory coordinates is different.

More precisely, \(\Gamma^\mu\) is the Clifford-valued principal symbol accompanying the unchanged coordinate derivatives \(\partial_\mu\). An arbitrary position-dependent Lorentz transformation is not a coordinate Jacobian. If derivatives along a noncoordinate frame \(e_a\) are introduced, the curvature operator is \([D_{e_a},D_{e_b}]-D_{[e_a,e_b]}\); a raw directional commutator also contains frame noncommutativity.

For example, start with a constant electric field of magnitude \(E_0\) and zero magnetic field. Physically rotate the electric field at angular velocity \(\omega\):

$$\mathbf E(t)=E_0(\cos\omega t\,\hat{\mathbf x}+\sin\omega t\,\hat{\mathbf y}),\qquad\mathbf B=0.$$

All electromagnetic scalar invariants remain fixed, but Ampere–Maxwell's equation requires \(\mathbf j=-\epsilon_0\partial_t\mathbf E\), of magnitude \(\epsilon_0 E_0|\omega|\). Charge density vanishes, as does the magnetic Maxwell residual. This idealized uniform configuration has infinite energy on all of space; it is a local example, not a laboratory device proposal. In a mere frame change no such physical source is introduced.

## 5.3 Differentiate in two orders

Write \(A_\mu=-\Omega_\mu/2\) and \(D_\mu=\partial_\mu+[A_\mu,\cdot]\). For a general smooth bivector connection in commuting coordinates, the product rule and Jacobi identity give

$$[D_\mu,D_\nu]X=[K_{\mu\nu},X],$$

$$K_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu].$$

Indeed, the terms differentiating \(X\) cancel; the double commutator reduces by Jacobi to \([[A_\mu,A_\nu],X]\). The remaining bivector \(K\) is curvature, with units of inverse length squared when \(x^0=ct\). For \(A_\mu=-(\partial_\mu R)\widetilde R\), differentiating twice and using commuting partial derivatives gives \(K_{\mu\nu}=0\). Equivalently \(D_\mu D_\nu X'=R(\partial_\mu\partial_\nu X)\widetilde R\).

A nonzero connection is therefore not evidence of curvature. In curved spacetime one uses a metric-compatible spin connection and appropriate tetrad; for the torsion-free Levi-Civita choice this curvature represents the Riemann curvature. An arbitrary bivector connection is not automatically a gravitational field.

## 5.4 Can an electromagnetic field detect geometric curvature?

The core route can now continue to the [field laboratory](field-laboratory.md).
The remaining sections ask an additional measurement question and are not
needed for that closing analysis.

Consider one coordinate pair \(\mu,\nu\), and abbreviate \(K=K_{\mu\nu}\). The algebraic response of a bivector probe \(F\) to the curvature is \([K,F]\), the commutator of covariant derivatives. This can also describe the leading change under infinitesimal loop transport, up to the loop's sign convention and oriented area. It is not the ordinary Maxwell residual.

In the complex three-vector representation of chapter 1 the bivector commutator corresponds to \(2i\,\mathbf k\times\mathbf z\) (an overall sign change does not affect the following). Hence \([K,F]=0\) for nonzero \(F\) precisely when \(\mathbf k\) is a complex multiple of \(\mathbf z\). A single probe cannot detect a two-real-dimensional subspace of curvature generators. This holds even when the field is null.

Two nonzero probes \(F_1,F_2\) whose complex vectors are not proportional suffice: if both commutators vanish then \(K=0\). This tests one curvature bivector at a time, not all Riemann components with one physical loop.

This is conditional reconstruction from complete geometric transport responses. Knowing the fields and their source-free Maxwell evolution does not by itself provide \([D_\mu,D_\nu]F_j\): the covariant derivatives depend on the connection. Independent transport measurements, calibrated directions and loop areas, or additional geometric data are needed. Consequently the two-probe result does not remove the conformal ambiguity of vacuum Maxwell theory, developed in [chapter 6](06-what-light-can-reveal.md).

**Quantitative extension.** Use the observer's positive Hermitian norm. Define the response operator \(L(\mathbf k)=(\mathbf k\times\mathbf z_1,\mathbf k\times\mathbf z_2)\); the actual commutator norm is twice this norm. Let \(a=\|\mathbf z_1\|^2\), \(b=\|\mathbf z_2\|^2\), \(d=\mathbf z_1^\dagger\mathbf z_2\), \(S=a+b\). The complex cross product identity gives

$$L^\dagger L=S\,1-\mathbf z_1\mathbf z_1^\dagger-\mathbf z_2\mathbf z_2^\dagger.$$

The rank-two sum has nonzero eigenvalues (including a possible zero in the degenerate case) equal to those of the two-by-two Gram matrix \(\left(\begin{smallmatrix}a&d\\\overline d&b\end{smallmatrix}\right)\). Thus the squared singular values of \(L\) are

$$\lambda_-= \frac{S-\sqrt{(a-b)^2+4|d|^2}}2,\quad
\lambda_+= \frac{S+\sqrt{(a-b)^2+4|d|^2}}2,\quad S.$$

In particular

$$\sum_{j=1}^2\|[K,F_j]\|^2\ge4\lambda_-\|\mathbf k\|^2.$$

All norms here refer to the same observer and complex representation, not a Lorentz-invariant positive metric. The bound is sharp, from the smallest eigenvalue. For two equal norm probes \(a=b\), define \(r=|d|/a\). The normalized minimum squared singular value of \(L/\sqrt a\) is \(1-r\), and its condition number is \(\sqrt{2/(1-r)}\). The most stable equal-strength probes have orthogonal Hermitian vectors. Nearly proportional probes make curvature reconstruction poorly conditioned.

For two null probes the previous crossing-angle calculation gives \(r=\cos^2(\varphi/2)\), independent of duality phase. The normalized minimum singular value becomes \(|\sin(\varphi/2)|\). Counterpropagating equal-strength null probes are optimal; copropagating ones are blind to the same generators. This is an algebraic curvature observability result for ideal bivector probes, not an experimental claim that arbitrary optical beams measure gravity directly. Real measurements would require specifying transport, observers, calibration and access to the response.

## 5.5 Can more radiation probes make sensitivity uniform?

Two independent probes detect every algebraic curvature direction, but their sensitivities differ. For \(N\) null probes with positive strengths \(a_j=\|\mathbf z_j\|^2\) and propagation directions \(\mathbf n_j\), the null-field identity is

$$\mathbf z_j\mathbf z_j^\dagger
=\frac{a_j}{2}\left(1-\mathbf n_j\mathbf n_j^{\mathsf T}
+i[\mathbf n_j]_\times\right),$$

where \([\mathbf n]_\times v=\mathbf n\times v\). Thus the combined response has equal singular values precisely when

$$\sum_j a_j\mathbf n_j=0,\qquad
\sum_j a_j\mathbf n_j\mathbf n_j^{\mathsf T}
=\frac{\sum_j a_j}{3}\,1.$$

These are a zero directional mean and an isotropic directional second moment, the conditions of a weighted spherical 2-design. Four equally strong radiation directions pointing toward the vertices of a regular tetrahedron satisfy them. For strength \(a\) per probe,

$$L^\dagger L=\frac{8a}{3}\,1,\qquad \kappa(L)=1.$$

Three or fewer positive-strength null probes cannot do this: the zero-mean condition makes their directions linearly dependent, so their second-moment matrix has rank at most two. It cannot be isotropic in three dimensions.

Therefore the exact minimum is two for injectivity and four for isotropic ideal response. The [proof and audit note](../research/chapter5-audit-and-probe-design.md) derives the result and places it in the established spherical-design framework. The operational assumptions about transport responses are the same as above.

## 5.6 Try it

1. Derive the reverse of \((\partial_\mu R)\widetilde R\) using the rotor normalization.
2. Verify that \(D_\mu\) obeys the product rule on arbitrary multivectors.
3. Expand \([D_\mu,D_\nu]\) and show that the derivative-of-field terms cancel.
4. Take two equal-strength pure electric probes along orthogonal axes. Find the three eigenvalues of \(L^\dagger L\).
5. Explain why a zero response for one probe need not mean flat spacetime. Why does two-probe algebraic completeness not guarantee a practical curvature measurement?
6. Verify the first and second directional moments for the four vectors \((1,1,1)/\sqrt3\), \((1,-1,-1)/\sqrt3\), \((-1,1,-1)/\sqrt3\), and \((-1,-1,1)/\sqrt3\).

## Further reading and status

The rotor connection and curvature construction is established. See A. Lasenby, C. Doran and S. Gull, [Gravity, gauge theories and geometric algebra](https://arxiv.org/abs/gr-qc/0405033), Phil. Trans. R. Soc. A 356 (1998), 487–582, DOI 10.1098/rsta.1998.0178. The probe spectrum and tetrahedral design received a separate model derivation check and reproducible numerical checks; this is not outside peer review. Priority for this presentation remains unverified. The text does not claim a new theory of gravity.
