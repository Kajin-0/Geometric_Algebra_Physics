# Chapter 5: worked solutions

These solutions accompany the [six core exercises](../05-rotating-fields.md#six-core-exercises).
Use the [shared conventions](../conventions.md), \(E_0>0\), the full
commutator \([A,B]=AB-BA\), and \(x^0=ct\). Rotors are dimensionless.
First-derivative identities require \(C^1\) fields; the curvature
calculations assume enough regularity to commute second partial
derivatives, with \(C^2\) sufficient.

## 1. Prediction — a rotor and a duality multiplier perform different operations

The rotation-plane bivector satisfies

$$
Q=I\sigma_3=\sigma_1\sigma_2,\qquad
Q^2=-1,\qquad \widetilde Q=-Q.
$$

Separate the even and odd powers in the exponential series:

$$
\boxed{
R=\cos(\theta/2)-Q\sin(\theta/2),\qquad
\widetilde R=\cos(\theta/2)+Q\sin(\theta/2).
}
$$

In particular \(R\widetilde R=1\). The products
\(Q\sigma_1=-\sigma_2\), \(\sigma_1Q=\sigma_2\),
\(Q\sigma_2=\sigma_1\), and \(\sigma_2Q=-\sigma_1\) give

$$
\boxed{
R\sigma_1\widetilde R=\cos\theta\,\sigma_1+\sin\theta\,\sigma_2,
}
$$

$$
\boxed{
R\sigma_2\widetilde R=-\sin\theta\,\sigma_1+\cos\theta\,\sigma_2.
}
$$

The axis \(\sigma_3\) commutes with \(Q\), so
\(R\sigma_3\widetilde R=\sigma_3\). These are the usual three-dimensional
rotation formulas about \(+\hat z\), obtained from multiplication in
the rotation plane.

Both rotor factors contribute: their half-angle terms combine through
\(\cos^2(\theta/2)-\sin^2(\theta/2)=\cos\theta\) and
\(2\sin(\theta/2)\cos(\theta/2)=\sin\theta\). Thus the physical
rotation angle is \(\theta\). At \(\theta=2\pi\), \(R=-1\), but
\((-1)X(-1)=X\) for every multivector. Opposite rotor signs describe
the same conjugation action.

For \(F_0=E_0\sigma_1\), a spatial quarter-turn gives

$$
RF_0\widetilde R=E_0\sigma_2,
\qquad \mathbf E'=E_0\hat y,\quad \mathbf B'=0.
$$

Its invariants remain \(p'=E_0^2,q'=0\). A quarter-turn in the
duality plane instead gives

$$
e^{I\pi/2}F_0=IE_0\sigma_1,
\qquad \mathbf E'=0,\quad c\mathbf B'=E_0\hat x,
$$

with \(p'=-E_0^2,q'=0\). Both have energy density
\(\epsilon_0E_0^2/2\) and zero flux, but they are different fields.
A proper Lorentz rotor preserves \(F^2=p+Iq\); duality generally
rotates this scalar–pseudoscalar pair.

## 2. Derivation — remove the derivative of the changing frame

Differentiate \(R\widetilde R=1\) and multiply on the left by
\(\widetilde R\):

$$
\boxed{\partial_\mu\widetilde R
=-\widetilde R(\partial_\mu R)\widetilde R.}
$$

Define \(W_\mu=(\partial_\mu R)\widetilde R\) and
\(\Omega_\mu=2W_\mu\). Reversing the product,

$$
\widetilde W_\mu=R(\partial_\mu\widetilde R)=-W_\mu,
\qquad \widetilde\Omega_\mu=-\Omega_\mu.
$$

Because \(R\) is even, \(W_\mu\) contains only spacetime grades
0, 2 and 4. Reversion preserves grades 0 and 4 and reverses grade 2.
The displayed minus sign therefore leaves only grade 2: the connection
generator is a bivector, not an arbitrary multivector.

For \(X'=RX\widetilde R\), keep all three product-rule terms:

$$
\begin{aligned}
\partial_\mu X'
&=(\partial_\mu R)X\widetilde R
+R(\partial_\mu X)\widetilde R
+RX(\partial_\mu\widetilde R)\\
&=W_\mu X'+R(\partial_\mu X)\widetilde R-X'W_\mu.
\end{aligned}
$$

Hence

$$
\boxed{
\partial_\mu X'
=R(\partial_\mu X)\widetilde R+\tfrac12[\Omega_\mu,X'].
}
$$

The corrected derivative

$$
D_\mu Y=\partial_\mu Y-\tfrac12[\Omega_\mu,Y]
$$

therefore satisfies \(D_\mu X'=R(\partial_\mu X)\widetilde R\).
The correction subtracts the variation of the representation itself.
The coordinate index has not been rotated: \(\partial_\mu\) still
differentiates with respect to the original \(x^\mu\). For a constant
rotor, \(\Omega_\mu=0\), and this reduces to ordinary differentiation
followed by the same constant rotation.

It is a product-rule derivative on arbitrary multivectors, since

$$
[\Omega_\mu,YZ]=[\Omega_\mu,Y]Z+Y[\Omega_\mu,Z].
$$

Combining this identity with the ordinary product rule gives
\(D_\mu(YZ)=(D_\mu Y)Z+Y(D_\mu Z)\).

## 3. Translation — a spatially twisted electric field fails Faraday's law

With \(\theta=\kappa z\), exercise 1 gives the laboratory fields

$$
\mathbf E=E_0(\cos\kappa z\,\hat x+\sin\kappa z\,\hat y),
\qquad \mathbf B=0.
$$

Thus

$$
p=E_0^2,\qquad q=0,\qquad
u=\frac{\epsilon_0E_0^2}{2},\qquad \mathbf S=0.
$$

The two divergence equations and Ampère–Maxwell equation give

$$
\nabla\cdot\mathbf E=0\ \Rightarrow\ \rho=0,\qquad
\nabla\cdot\mathbf B=0,
$$

$$
\nabla\times\mathbf B-c^{-2}\partial_t\mathbf E=0
\ \Rightarrow\ \mathbf j=0.
$$

However, the remaining equation has residual

$$
\boxed{
\partial_t\mathbf B+\nabla\times\mathbf E
=(-\partial_zE_y,\partial_zE_x,0)
=-\kappa\mathbf E\ne0.
}
$$

The fixed pair cannot satisfy ordinary Maxwell equations for any
electric charge or current. Electric sources do not enter Faraday's
law. Preserving the field invariants has not preserved the field law.
At every event this is an algebraically admissible, non-null pure
electric field with zero local flux. The failure appears when Maxwell
compares neighboring events. Since \(\kappa\) has inverse-length units,
the residual has electric-field units divided by length, as required.
At \(\kappa=0\), the twist and the residual both disappear.

For the frame description,

$$
\Omega_z=-\kappa Q,\qquad
\partial_zF'=\kappa E_0(-\sin\kappa z\,\sigma_1
+\cos\kappa z\,\sigma_2)
=\tfrac12[\Omega_z,F'].
$$

Consequently \(D_zF'=0\), and all other \(D_\mu F'\) also vanish.
Rotate the reciprocal basis to
\(\Gamma^\mu=R\gamma^\mu\widetilde R\). Then

$$
\boxed{
\Gamma^\mu D_\mu F'
=R(\gamma^\mu\partial_\mu F_0)\widetilde R=0.
}
$$

This describes the original constant vacuum field with all geometric
objects transformed consistently. It uses the unchanged coordinate
labels but a changed representation and derivative. Interpreting the
same displayed \(F'\) as a new physical field in the fixed laboratory
basis instead requires the ordinary derivative, which fails above.

## 4. Counterexample — a rotating electric direction requires current but no local power

For \(\theta=\omega t\),

$$
\Omega_0=-\frac{\omega}{c}Q,\qquad
\mathbf E(t)=E_0(\cos\omega t\,\hat x+\sin\omega t\,\hat y),
\qquad \mathbf B=0.
$$

The factor \(1/c\) follows from \(\partial_0=c^{-1}\partial_t\).
Spatial uniformity makes both divergences and both curls vanish.
Faraday's equation is satisfied, while Ampère–Maxwell requires

$$
\boxed{
\rho=0,\qquad
\mathbf j=-\epsilon_0\partial_t\mathbf E
=\epsilon_0E_0\omega
(\sin\omega t\,\hat x-\cos\omega t\,\hat y).
}
$$

Therefore \(|\mathbf j|=\epsilon_0E_0|\omega|\).
The spatially uniform current also has zero divergence, consistent
with charge continuity. There is no magnetic Maxwell residual.

Current is perpendicular to the instantaneous electric field:

$$
\mathbf j\cdot\mathbf E
=-\frac{\epsilon_0}{2}\partial_t(E^2)=0.
$$

Since \(u=\epsilon_0E_0^2/2\) is constant and \(\mathbf S=0\),
Poynting's identity reads

$$
\boxed{\partial_tu+\nabla\cdot\mathbf S
=-\mathbf j\cdot\mathbf E=0.}
$$

A source can change the field's direction without changing its local
energy density. This does not specify the dynamics or energy costs of
whatever supplies that current. A globally uniform nonzero field has
infinite total energy; the example is a local idealization.

In a frame-only rewriting of \(F_0\), the connection cancels the time
dependence and the represented physical source remains zero. For the
actively rotating field at fixed laboratory coordinates, the displayed
electric current is required. These are distinct uses of the same
rotor formula.
The limit \(\omega=0\) returns the constant field and zero current.
For nonzero \(\omega\), the calculation supplies a consistent prescribed
total source; it does not derive that source from a particular model
of charged matter.

## 5. Assumption check — a changing frame need not have curvature

For \(D_\mu=\partial_\mu+[A_\mu,\cdot]\), expand once before
antisymmetrizing:

$$
\begin{aligned}
D_\mu D_\nu X={}&\partial_\mu\partial_\nu X
+[\partial_\mu A_\nu,X]
+[A_\nu,\partial_\mu X]\\
&+[A_\mu,\partial_\nu X]
+[A_\mu,[A_\nu,X]].
\end{aligned}
$$

Subtract the expression with \(\mu,\nu\) exchanged. Commuting
coordinate partials cancel, as do the terms containing first derivatives
of \(X\). The commutator identity

$$
[A_\mu,[A_\nu,X]]-[A_\nu,[A_\mu,X]]
=[[A_\mu,A_\nu],X]
$$

leaves

$$
\boxed{
[D_\mu,D_\nu]X=[K_{\mu\nu},X],\qquad
K_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu
+[A_\mu,A_\nu].
}
$$

The first two terms measure how the connection changes across the
coordinate directions. The last measures whether the two connection
actions commute. Both contributions are necessary: constant connection
coefficients can still have nonzero curvature.

For a rotor-generated connection, set
\(W_\mu=(\partial_\mu R)\widetilde R\), so \(A_\mu=-W_\mu\).
Exercise 2's inverse derivative gives

$$
\partial_\mu W_\nu
=(\partial_\mu\partial_\nu R)\widetilde R-W_\nu W_\mu.
$$

For \(C^2\) rotors, the mixed second derivatives cancel. Hence

$$
\partial_\mu W_\nu-\partial_\nu W_\mu=[W_\mu,W_\nu],
$$

$$
\boxed{K_{\mu\nu}=-[W_\mu,W_\nu]+[W_\mu,W_\nu]=0.}
$$

No Maxwell equation or special choice of \(X\) entered this proof.
The cancellation holds for the connection acting on every multivector.

Nonzero \(\Omega_\mu\) can simply record a varying frame. It does not
establish curvature or a physical electromagnetic source. With
length-valued coordinates, \(A_\mu\) has units of inverse length and
\(K_{\mu\nu}\) of inverse length squared.

These formulas use commuting coordinate derivatives. An arbitrary
position-dependent Lorentz frame is not automatically a coordinate
Jacobian. If derivatives along noncommuting directions \(e_a\) are
introduced, the curvature operator is
\([D_{e_a},D_{e_b}]-D_{[e_a,e_b]}\); the extra term removes the
directions' own failure to commute. That additional frame bookkeeping
is not needed for this calculation.

The proof establishes that one smooth rotor produces zero curvature.
Reversing the implication requires a separate existence argument.
Extending such a representation over an entire domain also raises
global questions, including transport around noncontractible closed
loops. The calculation alone is not a global converse or a theorem
about holonomy, the net transformation from transport around a loop.

## 6. Transfer — one field can be blind to nonzero curvature

The prescribed constant connection has

$$
A_x=\frac\kappa2 I\sigma_1,\qquad
A_y=\frac\kappa2 I\sigma_2,
$$

with other components zero. Its ordinary derivatives vanish, but its
components do not commute:

$$
[I\sigma_1,I\sigma_2]
=-[\sigma_1,\sigma_2]=-2I\sigma_3.
$$

Therefore

$$\boxed{K_{xy}=[A_x,A_y]=-\frac{\kappa^2}{2}I\sigma_3\ne0.}$$

Since \([I\sigma_3,\sigma_1]=-2\sigma_2\), the response of
\(F=E_0\sigma_1\) is

$$
\boxed{
[D_x,D_y]F=[K_{xy},F]=\kappa^2E_0\sigma_2.
}
$$

One can see the order dependence directly. For this constant field,

$$
D_xF=0,\qquad D_yF=\kappa E_0\sigma_3,\qquad
D_xD_yF=\kappa^2E_0\sigma_2,\qquad D_yD_xF=0.
$$

Ordinary derivatives of the constant field vanish; the prescribed
connection contributes the nonzero response. Its units are field
divided by length squared, and its size is quadratic in \(\kappa\).

For \(F=E_0\sigma_3\), however,

$$
[K_{xy},F]=0,
$$

because \(I\sigma_3\) commutes with \(\sigma_3\). One vanishing
field response does not establish flatness: the curvature generator
may commute with that particular probe.

Exercise 5 proves that this connection cannot equal
\(-(\partial_\mu R)\widetilde R\) for a single smooth rotor on
any open patch where \(\kappa>0\). Its nonzero curvature is an
obstruction even though its coefficients are constant.
The connection here is additional specified input. No gravitational
interpretation follows from this algebraic example alone.

Return to [chapter 5](../05-rotating-fields.md), or complete the core
with the [field laboratory](../field-laboratory.md).
