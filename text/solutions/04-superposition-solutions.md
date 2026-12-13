# Chapter 4: worked solutions

These solutions accompany the [six core exercises](../04-superposition.md#six-core-exercises).
Use the [shared conventions](../conventions.md), \(E_0>0\), and positive
individual energy densities unless a limiting case is explicitly taken.
The commutator is \([A,B]=AB-BA\); the mutual scalar–pseudoscalar product
is \(K=(AB+BA)/2\). Complex component products are instantaneous field
products, without an implicit time average.

## 1. Prediction — copropagating fields can interfere while their product vanishes

Let

$$
F_1=E_0(\sigma_1+I\sigma_2),\qquad
F_2=e^{I\delta}F_1,\qquad
u_0=\epsilon_0E_0^2.
$$

Both constituents are null and have energy density \(u_0\).
Because the duality multiplier commutes with \(F_1\),

$$\boxed{F_1F_2=e^{I\delta}F_1^2=0.}$$

The sum is \((1+e^{I\delta})F_1\). Chapter 3's energy scaling gives

$$
|1+e^{i\delta}|^2=2+2\cos\delta=4\cos^2(\delta/2),
$$

so

$$
\boxed{
u=4u_0\cos^2(\delta/2),\qquad
\mathbf S=cu\,\hat z,\qquad
\chi=0.
}
$$

At \(\delta=0\), the field doubles and the energy is \(4u_0\), rather
than \(2u_0\). At \(\delta=\pi\), the fields cancel exactly:
\(F_1+F_2=0\), \(u=0\) and \(\mathbf S=0\).
The ratio \(\mathbf S/u\) is then undefined, not a zero velocity of
a nonzero field. Away from cancellation, the sum is nonzero and null,
with \(v_E=c\).

The Hermitian overlap explains the energy interference:

$$
\mathbf Z_1^\dagger\mathbf Z_2=2E_0^2e^{i\delta},
\qquad
u=2u_0+2u_0\cos\delta.
$$

Here \(K=0\) for every \(\delta\), yet the energy cross term ranges
from maximally constructive to complete cancellation. The geometric
bilinear product and the positive-energy product answer different
questions.

## 2. Derivation — separate mutual geometry from mutual energy

Write \(F_i=\mathbf E_i+Ic\mathbf B_i\). Expanding both product orders,
the terms symmetric under \(1\leftrightarrow2\) give

$$
\boxed{
K=P_{12}+IQ_{12},
}
$$

$$
P_{12}=\mathbf E_1\cdot\mathbf E_2-c^2\mathbf B_1\cdot\mathbf B_2,
\qquad
Q_{12}=c(\mathbf E_1\cdot\mathbf B_2+\mathbf E_2\cdot\mathbf B_1).
$$

Consequently,

$$
\boxed{
(F_1+F_2)^2
=(p_1+p_2+2P_{12})+I(q_1+q_2+2Q_{12}).
}
$$

For individually null fields, only the mutual contribution \(2K\)
remains. No null assumption was needed for the general expansion.

The dictionary \(\mathbf Z_i=\mathbf E_i+ic\mathbf B_i\) gives

$$K\ \longleftrightarrow\
\mathbf Z_1\cdot\mathbf Z_2=P_{12}+iQ_{12}.$$

Energy instead uses a conjugate:

$$
\begin{aligned}
u
&=\frac{\epsilon_0}{2}
(\mathbf Z_1+\mathbf Z_2)^\dagger(\mathbf Z_1+\mathbf Z_2)\\
&=u_1+u_2+\epsilon_0\operatorname{Re}
(\mathbf Z_1^\dagger\mathbf Z_2).
\end{aligned}
$$

In particular,

$$
\operatorname{Re}(\mathbf Z_1^\dagger\mathbf Z_2)
=\mathbf E_1\cdot\mathbf E_2+c^2\mathbf B_1\cdot\mathbf B_2.
$$

The magnetic dot product has the opposite sign from its contribution
to \(P_{12}\).

The antisymmetric terms give the exact full-bracket convention:

$$
\boxed{
\begin{aligned}
\frac12[F_1,F_2]
={}&I(\mathbf E_1\times\mathbf E_2-c^2\mathbf B_1\times\mathbf B_2)\\
&-c(\mathbf E_1\times\mathbf B_2+\mathbf B_1\times\mathbf E_2).
\end{aligned}
}
$$

This is precisely

$$[F_1,F_2]\ \longleftrightarrow\
2i\,\mathbf Z_1\times\mathbf Z_2.$$

Equivalently, with coefficients written using \(I\), the commutator
is \(2I\) times the corresponding bilinear cross product. The cross
product is the complex extension of the observer's three-component
operation; it is not a cross product of arbitrary spacetime vectors.

If \(F_1\ne0\), choose a nonzero component \(Z_{1k}\). A vanishing
cross product makes every two-component minor zero, so
\(Z_{1k}Z_{2j}=Z_{2k}Z_{1j}\) for every \(j\). Therefore
\(\mathbf Z_2=\lambda\mathbf Z_1\), where
\(\lambda=Z_{2k}/Z_{1k}=a+ib\). Conversely, proportional complex vectors
have zero cross product. Thus

$$\boxed{[F_1,F_2]=0\quad\Longleftrightarrow\quad
F_2=(a+Ib)F_1,\qquad F_1\ne0.}$$

This is pointwise. If both fields are \(C^1\) vacuum solutions and
\(F_1\) is non-null on a connected open region, chapter 3 additionally
forces these multiplier coefficients to be constant.

## 3. Translation — unequal waves traveling in opposite directions

At the event under consideration, abbreviate
\(f=f_+(z-ct)\) and \(g=f_-(z+ct)\). These are real signed amplitudes.
The total field has

$$
\boxed{
\mathbf E=(f+g)\hat x,\qquad
c\mathbf B=(f-g)\hat y.
}
$$

The invariants and energy quantities follow directly:

$$
p=4fg,\qquad q=0,\qquad
u=\epsilon_0(f^2+g^2),
$$

$$
\mathbf S=\epsilon_0c(f^2-g^2)\hat z,\qquad
\chi=2\epsilon_0|fg|.
$$

For a nonzero total field,

$$
\boxed{
\mathbf v_E=c\frac{f^2-g^2}{f^2+g^2}\hat z,\qquad
v_E=|\mathbf v_E|=c\frac{|f^2-g^2|}{f^2+g^2}.
}
$$

Where both profiles are nonzero, \(\chi>0\). The selected signed rest
velocity along \(z\) is

$$
\boxed{
v_{{\rm rest},z}
=c\frac{f^2-g^2}{f^2+g^2+2|fg|}
=c\frac{|f|-|g|}{|f|+|g|}.
}
$$

Its sign follows the stronger energy contribution. The absolute values
are essential: relative signs change electric versus magnetic dominance,
but do not change either constituent's positive energy.

For \(f=3E_0/2\) and \(g=E_0/2\),

$$
\mathbf E=2E_0\hat x,\qquad c\mathbf B=E_0\hat y,
$$

$$
u=\frac52\epsilon_0E_0^2,\qquad
\chi=\frac32\epsilon_0E_0^2,\qquad
v_E=\frac45c,\qquad v_{{\rm rest},z}=\frac12c.
$$

This recovers chapter 2's crossed-field example from two null
constituents.

If exactly one profile vanishes, the total is nonzero and null:
\(v_E=c\), while the formal signed rest expression reaches \(+c\) or
\(-c\) and does not describe a timelike rest observer.
If both profiles vanish, the total field is zero and both velocity
ratios are undefined.

## 4. Counterexample — rotating components while keeping the wavefront fixed

Here \(A\) is a dimensionless algebra element and \(B\) denotes the input
bivector:

$$
A=\sigma_3,\qquad
B=E_0h(x-ct)(\sigma_2+I\sigma_3).
$$

Since \(A^2=1\), \(A^{-1}=A\). Its conjugation reverses \(\sigma_1,\sigma_2\)
and preserves \(\sigma_3\). It also commutes with \(I\). Hence

$$
\boxed{M_A(B)=ABA^{-1}
=E_0h(x-ct)(-\sigma_2+I\sigma_3).}
$$

The resulting observer fields are

$$
\mathbf E'=-E_0h\,\hat y,\qquad
\mathbf B'=\frac{E_0}{c}h\,\hat z.
$$

Their square remains zero. Wherever \(h\ne0\), they are nonzero and
null, but their Poynting vector points along \(-\hat x\) while the
profile still moves along \(+\hat x\).

A prime on \(h\) means differentiation with respect to its argument.
Both divergences vanish. The Ampère–Maxwell residual is

$$
\nabla\times\mathbf B'
-\frac1{c^2}\partial_t\mathbf E'
=-\frac{2E_0}{c}h'\hat y.
$$

Thus the electric-source sector would require

$$
\boxed{\rho=0,\qquad
\mathbf j=-2\epsilon_0cE_0h'\hat y.}
$$

Faraday's residual is independently

$$
\boxed{
\partial_t\mathbf B'+\nabla\times\mathbf E'
=-2E_0h'\hat z.
}
$$

Ordinary electric current cannot repair that equation while these
fields remain fixed. Maxwell fails wherever \(h'\ne0\), despite the
preserved null square.

A complete spatial half-turn about \(z\) rotates the argument as well:
the old \(x\) coordinate becomes \(-x\). Set \(\eta=-x-ct\) and use

$$
\mathbf E_R=-E_0h(\eta)\hat y,\qquad
\mathbf B_R=\frac{E_0}{c}h(\eta)\hat z.
$$

Now

$$
\nabla\times\mathbf E_R=E_0h'\hat z
=-\partial_t\mathbf B_R,
$$

$$
\nabla\times\mathbf B_R=\frac{E_0}{c}h'\hat y
=\frac1{c^2}\partial_t\mathbf E_R.
$$

Both divergences still vanish. The fully rotated spatial field is
vacuum. Rotating only components at a fixed point and rotating an entire
spatial field are different operations.

## 5. Assumption check — exactly when can the total local flux vanish?

Use the chapter's polarization bases, with
\(0\le\varphi\le\pi\), \(u_1,u_2>0\), and relative duality angle
\(\delta\). Let \(s=\sqrt{u_1u_2}\). Subtracting the given formulas,

$$
\begin{aligned}
u-\chi
&=u_1+u_2+s(1+\cos\varphi)\cos\delta-s(1-\cos\varphi)\\
&=(\sqrt{u_1}-\sqrt{u_2})^2
+s(1+\cos\varphi)(1+\cos\delta)\\
&=\boxed{
(\sqrt{u_1}-\sqrt{u_2})^2
+2s(1+\cos\varphi)\cos^2(\delta/2).
}
\end{aligned}
$$

Both terms are nonnegative. At nonzero total energy, the identity
\(u^2-|\mathbf S|^2/c^2=\chi^2\) gives
\(\mathbf S=0\) precisely when \(u=\chi\).

For an interior crossing angle \(0<\varphi<\pi\), both terms vanish
exactly when

$$\boxed{u_1=u_2,\qquad\delta=\pi\pmod{2\pi}.}$$

Then \(u=\chi=u_1(1-\cos\varphi)>0\): this is a genuine nonzero field
with zero local flux.

For opposite directions, \(\varphi=\pi\), the second term vanishes
regardless of phase. Zero flux requires \(u_1=u_2\), with any \(\delta\).
Here \(u=\chi=2u_1>0\).

For coincident directions, \(\varphi=0\), we have \(\chi=0\).
The equality condition still requires equal densities and opposite
phases, but then \(u=0\) and the field cancels. It does not produce a
nonzero rest field. Any nonzero copropagating sum remains null and has
\(|\mathbf S|=cu\).

These are conditions at the event being evaluated. Amplitudes and phases
may vary across space and time; a local cancellation does not establish
zero flux throughout a region. Nor do local field values establish
finite total energy. The spatial profile and boundary behavior must
be supplied separately.

## 6. Transfer — a null sandwich is not a projection

For any bivectors \(A,B\), define \(K=(AB+BA)/2\). Then
\(BA=2K-AB\), and multiplication on the left by \(A\) gives

$$
ABA=2AK-A^2B.
$$

The element \(K\) has scalar and pseudoscalar parts, which commute with
the bivector \(A\). Therefore

$$\boxed{ABA=2KA-A^2B.}$$

Now choose the dimensionless null element and the specified input:

$$
A=\sigma_1+I\sigma_2,\qquad
B=E_0(\sigma_1-I\sigma_2),\qquad A^2=0.
$$

Their complex bilinear overlap is

$$
K\ \longleftrightarrow\
E_0(\hat x+i\hat y)\cdot(\hat x-i\hat y)
=2E_0.
$$

Thus, for \(N_A(B)=ABA\),

$$\boxed{N_A(B)=4E_0A\ne0.}$$

Applying the map a second time gives

$$
\boxed{
N_A^2(B)=A(ABA)A=A^2BA^2=0.
}
$$

Here \(N_A^2\) means composition of maps. The same identity holds for
every input, not just the displayed \(B\).

The formula \(N_A(B)=2KA\) shows that every output lies in the complex
line \(\{(a+Ib)A:a,b\in\mathbb R\}\). This is the real two-dimensional
span of \(A\) and \(IA\). The displayed input produces a nonzero real
multiple of \(A\), and multiplying the input by \(I\) produces its
dual, so the whole line is attained.

A projector satisfies \(P^2=P\) and fixes its image. This nonzero
sandwich instead satisfies \(N_A^2=0\) and maps its entire image to zero.
It is nilpotent, not a projector.

For a non-null \(A\), the normalized map
\(M_A(B)=ABA^{-1}\) behaves differently:

$$
M_A^2(B)=A^2BA^{-2}=B,
$$

because \(A^2\) is scalar–pseudoscalar and commutes with \(B\).
It is an involution: two applications restore the input.
It also preserves the field square,

$$[M_A(B)]^2=AB^2A^{-1}=B^2.$$

These are pointwise algebraic properties. Exercise 4 shows why preserving
a field square does not by itself preserve Maxwell's differential
equation.

Return to [chapter 4](../04-superposition.md), or continue to
[Rotating a field](../05-rotating-fields.md).
