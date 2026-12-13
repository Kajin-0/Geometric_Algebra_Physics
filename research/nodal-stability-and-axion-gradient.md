# What a constitutive field node measures, and what it leaves behind

## Status and scope

This note audits the local measurement construction in
[source-tomography.md](source-tomography.md). The results are deductions within a
specified constitutive model, not a claim of a ready-made boundary experiment or
of new electromagnetic physics. The accompanying
[check_nodal_stability.py](check_nodal_stability.py) verifies the finite-dimensional
identities and the static obstruction exactly.

We assume an instantaneous, local, linear law

\[
H(x)=K(x)F(x),\qquad dF=0,\qquad dH=J,
\tag{1}
\]

where \(K\) is a continuously differentiable real endomorphism of the six-dimensional
space of two-forms. No material reciprocity, positivity, or isotropy is assumed.
Those restrictions would change the parameter space. Time is resolved and
\(x^0=ct\). All component norms below are Euclidean norms in one fixed observer's
orthonormal coordinate frame; they are not Lorentz-invariant norms.

The two-form convention is

\[
f=(e,b),\qquad
F=e_i\,dx^0\wedge dx^i
 +b_1\,dx^2\wedge dx^3+b_2\,dx^3\wedge dx^1+b_3\,dx^1\wedge dx^2.
\tag{2}
\]

Thus \(e=E\), \(b=-cB\), and \(\star(e,b)=(b,-e)\). Three-form coefficients are
represented by the fixed signed ordering in which

\[
W(k)(e,b)=k\wedge F
\longleftrightarrow
\begin{pmatrix}n\cdot b\\ k_0b-n\times e\end{pmatrix},
\qquad k=(k_0,n).
\tag{3}
\]

The ordering preserves Euclidean norms. Signs in (3) must not be interpreted as
a separate convention for physical charge and current without making the
three-form-to-four-current conversion.

## 1. Exact nodes remove coefficient gradients

At an event \(x_*\), the ordinary product rule gives

\[
J(x_*)=\sum_{\mu=0}^3 dx^\mu\wedge K(x_*)\partial_\mu F(x_*)
       +B_K(x_*)F(x_*),
\quad
B_K f:=\sum_\mu dx^\mu\wedge(\partial_\mu K)f.
\tag{4}
\]

Consequently a **realized full field node**, \(F(x_*)=0\), gives

\[
\boxed{J(x_*)=\sum_\mu dx^\mu\wedge K(x_*)\partial_\mu F(x_*).}
\tag{5}
\]

This is exact for an inhomogeneous material. It requires all six field
components to vanish at the same event. An electric node alone, a magnetic node
alone, or a zero time average is insufficient.

For example, let \(p=k\wedge a\) be a constant two-form. The field

\[
F(x)=p\sin\big(qk\cdot(x-x_*)\big)
\tag{6}
\]

is closed and has a node at \(x_*\), with

\[
J(x_*)=q\,k\wedge K(x_*)p.
\tag{7}
\]

A local potential is \(A=-a\cos(qk\cdot(x-x_*))/q\). A smooth cutoff applied to
this potential can make the construction compactly supported while preserving
the desired field in a neighborhood of the event.

For any chosen smooth \(K\), defining \(J=d(KF)\) produces a conserved source,
\(dJ=d^2(KF)=0\). This proves compatibility of the target field with some
distributed electric source. It does **not** prove that predetermined external
sources or boundary illuminations generate that field in an unknown material.
Choosing the required current after specifying \(K\) would be circular as an
experimental prescription. A reconstruction must use the **actual measured
field derivatives**, or separately establish the required control and
observability properties.

## 2. Reconstruction from actual jets

For measured experiments \(s=1,\ldots,m\), write
\(P_{s\mu}=\partial_\mu F_s(x_*)\), and choose positive weights \(w_s\). Define

\[
(\mathcal A Q)_s
 =\sqrt{w_s}\sum_\mu dx^\mu\wedge QP_{s\mu},
\qquad
V=\{Q:\operatorname{tr}Q=0\}.
\tag{8}
\]

Every actual closed field satisfies
\(\sum_\mu dx^\mu\wedge P_{s\mu}=0\), so
\(\mathcal A\operatorname{Id}=0\). Write

\[
K=\bar K+a\operatorname{Id},\qquad
a=\tfrac16\operatorname{tr}K,\quad \bar K\in V.
\tag{9}
\]

The nodal data determine \(\bar K(x_*)\) precisely when
\(\mathcal A|_V\) has rank 35. This rank is a property of the actual measured
jets. The rank of a target design does not establish the rank of the realized
experiment.

At exact nodes, even the replacement

\[
K(x)\longmapsto K(x)+a_1(x)\operatorname{Id}
\tag{10}
\]

is invisible for an **arbitrary scalar field** \(a_1(x)\): the additional source
is \(da_1\wedge F+a_1dF\), which vanishes at every tested node. Nodal tomography
at many events therefore recovers a field of equivalence classes, not merely
one unknown constant. Nonzero-field measurements are needed to recover the
gradient of the remaining scalar. This differs from the constant-axion
ambiguity of full, unrestricted closed-field data.

## 3. A stability bound that includes imperfect nodes

Let \(\widehat{\mathcal A}=\mathcal A+\mathcal E\) be the measured design,
restricted to \(V\), and let the measured source vector be

\[
\widehat y=\mathcal A\bar K+r+n,\qquad
r_s=\sqrt{w_s}B_KF_s(x_*).
\tag{11}
\]

Here \(n\) includes source measurement errors and other explicitly bounded
additive errors. Then

\[
\|r\|\le \|B_K\|_{\mathrm{op}}
 \left(\sum_s w_s\|F_s(x_*)\|^2\right)^{1/2}.
\tag{12}
\]

Suppose the actual design has smallest singular value
\(\sigma=\sigma_{\min}(\mathcal A|_V)>0\), and
\(\|\mathcal E\|_{\mathrm{op}}\le\epsilon<\sigma\). The least-squares estimate

\[
\widehat K=(\widehat{\mathcal A}|_V)^\dagger\widehat y
\tag{13}
\]

satisfies

\[
\boxed{\displaystyle
\|\widehat K-\bar K\|_F
\le
\frac{\epsilon\|\bar K\|_F+\|r\|+\|n\|}{\sigma-\epsilon}.}
\tag{14}
\]

Indeed, the smallest singular value of the measured restriction is at least
\(\sigma-\epsilon\), and

\[
\widehat K-\bar K
=(\widehat{\mathcal A}|_V)^\dagger
 (-\mathcal E\bar K+r+n).
\]

An equivalent bound uses the measured smallest singular value
\(\widehat\sigma\) directly in the denominator of (14). If a bound independent
of the unknown \(\|\bar K\|_F\) is desired and
\(\widehat\sigma>\epsilon\), a slightly weaker observable form is

\[
\|\widehat K-\bar K\|_F
\le
\frac{\epsilon\|\widehat K\|_F+\|r\|+\|n\|}
 {\widehat\sigma-\epsilon}.
\tag{15}
\]

The restriction to \(V\) matters. Noise can violate the measured closure
constraint and make the full 36-column design appear to determine an axion
coefficient that the physics cannot determine. Enforcing the trace gauge
avoids this artificial inference. Projecting measured jets onto the linear
closed-jet space is an optional additional way to impose the known Bianchi
constraint; it does not remove the need to state the gauge.

### Bounding design error from derivative error

The alternation operator

\[
\operatorname{Alt}:(\Lambda^2)^4\to\Lambda^3,
\qquad (u_\mu)\mapsto\sum_\mu dx^\mu\wedge u_\mu
\]

has observer-Euclidean operator norm \(\sqrt3\). Its product with its adjoint
is \(3\operatorname{Id}_{\Lambda^3}\): each three-form coefficient receives
three orthogonal contributions. Therefore derivative errors
\(\delta P_{s\mu}\) imply the valid bound

\[
\|\mathcal E\|_{\mathrm{op}}
\le \sqrt3\left(\sum_s w_s\sum_\mu
                     \|\delta P_{s\mu}\|^2\right)^{1/2},
\tag{16}
\]

and

\[
\|B_K\|_{\mathrm{op}}
\le \sqrt3\left(\sum_\mu
                 \|\partial_\mu K\|_{\mathrm{op}}^2\right)^{1/2}.
\tag{17}
\]

Using a measured or independently known bound on \(\|B_K\|\) directly is
sharper than (17). The constants in (16) and (17) are sufficient bounds; no
joint sharpness claim is needed for the reconstruction theorem.

### Why an approximate node requires a material-gradient bound

Small residual field amplitude alone gives no uniform bound on the nuisance
source. Let

\[
F=\delta\,dx^1\wedge dx^2,\qquad K(x)=M x^0\operatorname{Id}.
\]

At the origin, the field error has size \(\delta\), the constitutive value and
all field derivatives vanish, but

\[
J=M\delta\,dx^0\wedge dx^1\wedge dx^2.
\]

For any fixed \(\delta>0\), this can be arbitrarily large. Exact cancellation
is therefore stronger than a claim that a sufficiently small field is always
good enough.

### Estimating derivatives from samples

For a central difference with spacing \(h\), sample-vector errors bounded by
\(\eta\), and a directional third-derivative bound \(M_3\), Taylor's theorem
gives

\[
\|\widehat{\partial_\mu F}-\partial_\mu F\|
\le \frac{\eta}{h}+\frac{M_3h^2}{6}.
\tag{18}
\]

The error bound is minimized at
\(h=(3\eta/M_3)^{1/3}\), if that spacing lies within the region where the
smoothness bound applies. Its minimum is
\(3^{2/3}M_3^{1/3}\eta^{2/3}/2\). The limit \(h\to0\) is not automatically
better. Without a smoothness or bandwidth assumption there is no derivative
bound from amplitude error alone: \(\eta\sin(x/\eta^2)\) tends uniformly to
zero while its derivative at zero diverges. Temporal differences use the
coordinate \(x^0=ct\), so a physical time spacing \(\Delta t\) corresponds to
\(h=c\Delta t\).

## 4. Why a phasor node has a larger invisible family

A real-time node must not be silently replaced by a full single-frequency
phasor node. If

\[
F(x,t)=\operatorname{Re}\{\widetilde F(x)e^{-i\omega t}\},
\qquad \widetilde F(x_*)=0,
\]

then \(\partial_t F(x_*,t)=0\) for every \(t\) too. Such a node supplies only spatial
first derivatives. The spatial closed-jet space has 18 entries and four
independent closure equations, hence dimension 14. Even if every one of these
jets is available, the constitutive observation map has **rank 31, not 35**.

To see the complete obstruction, write

\[
Q=\begin{pmatrix}A&B\\ C&D\end{pmatrix}.
\]

For a spatial covector \(k=(0,n)\), a closed rank-one probe has
\(e=\alpha n\), \(b\perp n\). The requirement that \(Q\) be invisible on all
such probes is

\[
n\times(A\alpha n+Bb)=0,\qquad
n\cdot(C\alpha n+Db)=0.
\tag{19}
\]

These equations force

\[
\boxed{\displaystyle
Q=\begin{pmatrix}aI_3&0\\ C&dI_3\end{pmatrix},
\qquad C^T=-C.}
\tag{20}
\]

The proof is elementary. Every vector being an eigenvector forces
\(A=aI_3\) and \(D=dI_3\). For fixed \(b\), the vector \(Bb\) would have to be
parallel to every \(n\perp b\), so \(B=0\). Finally,
\(n^TCn=0\) for every \(n\) is equivalent to \(C\) being skew symmetric.
Conversely, (20) annihilates every closed spatial jet: the derivative of
\(a e\) preserves zero curl; the divergence of \(d b\) vanishes; and
\(\sum_{ij}C_{ij}\partial_i e_j=0\) because the gradient matrix of a curl-free
\(e\) is symmetric. Thus the kernel has exactly five parameters. The script
checks rank 31 on an explicit basis of all 14 closed spatial jets.

This argument applies over the real numbers and, with transpose rather than
complex conjugate transpose in the algebraic condition, over the complex
numbers. It is a statement about which first jets are available, independent
of source noise.

The five-dimensional obstruction concerns the unrestricted constitutive
family. It does not exclude reconstruction in a smaller material class. For
example, a wedge-self-adjoint (skewon-free) law has \(\mathsf P K\) symmetric for the
wedge-pairing matrix
\(\mathsf P=\bigl(\begin{smallmatrix}0&I_3\\I_3&0\end{smallmatrix}\bigr)\).
Intersecting this condition with (20) forces \(C=0\), \(a=d\), leaving only
the scalar-identity ambiguity. This is an algebraic restriction on the
admissible laws, not additional information in the same nodal measurements.
Wedge self-adjointness must not be silently identified with ordinary
electromagnetic port reciprocity; their conditions on axion/Tellegen terms
differ. See the discussion and primary reference in
[boundary-versus-local-data.md](boundary-versus-local-data.md).

Material memory requires a further distinction. For a dispersive law,
\(H(t)\) depends on the past field; \(F(t_*)=0\) need not imply that a
coefficient-gradient term involving the history vanishes. For example,
\(H(t)=K F(t-\tau)\) can be nonzero at a node of \(F(t)\). The instantaneous
model's node argument must not be extended to a convolutional constitutive
law without a new derivation. A phasor constitutive law is algebraically local
at a fixed frequency, but its full phasor nodes have the rank-31 restriction
just described.

## 5. A nonzero mixed field measures the remaining axion gradient

Suppose nodal tomography has recovered \(\bar K(x)\), including enough nearby
information to compute its derivatives. For an additional measured closed
field, subtract its predicted response:

\[
R:=J-d(\bar K F).
\tag{21}
\]

Since \(K=\bar K+a\operatorname{Id}\), the remaining equation is

\[
R=da\wedge F.
\tag{22}
\]

Knowledge of \(\bar K(x_*)\) alone is insufficient for (21): the derivative
of \(\bar K\) also appears in \(d(\bar K F)\). The residual must account for
those derivatives and their uncertainty.

Let \(p=da=(p_0,n)\), and use the three-form ordering in (3). The map to the
four measured residual coefficients is

\[
R=M_Fp,\qquad
M_F=\begin{pmatrix}0&b^T\\ b&[e]_\times\end{pmatrix},
\qquad [e]_\times n=e\times n.
\tag{23}
\]

Set \(s=e\cdot b\). Direct multiplication and the vector triple-product
identity give

\[
\det M_F=-s^2,\qquad
M_F^{-1}=\frac1s
 \begin{pmatrix}0&e^T\\ e&-[b]_\times\end{pmatrix}
\quad(s\ne0).
\tag{24}
\]

In components, if \(R=(R_0,r)\),

\[
\boxed{\displaystyle
p_0=\frac{e\cdot r}{e\cdot b},\qquad
n=\frac{eR_0-b\times r}{e\cdot b}.}
\tag{25}
\]

One mixed field therefore determines all four components of \(da\) exactly
when

\[
F\wedge F=2(e\cdot b)\,dx^0\wedge dx^1\wedge dx^2\wedge dx^3\ne0.
\tag{26}
\]

This is the nondegeneracy condition for a two-form in four dimensions. In
physical fields it is \(E\cdot B\ne0\), not merely the condition that the
electromagnetic field be non-null. A purely electric field is non-null but
simple; its map has rank two and cannot recover all four gradient components.
Every nonzero simple two-form has the same rank-two obstruction. Two or more
such backgrounds can nevertheless be useful if their kernels have trivial
intersection.

### Exact conditioning and an efficient field orientation

Let \(S=\|e\|^2+\|b\|^2\). The Gram characteristic polynomial is

\[
\det(\lambda I-M_F^TM_F)
 =[\lambda^2-S\lambda+s^2]^2.
\tag{27}
\]

Thus the two squared singular values, each with multiplicity two, are

\[
\sigma_\pm^2
=\frac{S\pm\sqrt{S^2-4s^2}}2.
\tag{28}
\]

At a fixed total squared field amplitude \(S\), the best condition number is
one. It occurs precisely when \(e\) and \(b\) are parallel or antiparallel
and have equal magnitudes. In physical variables this means
\(E\parallel B\), \(\|E\|=c\|B\|\). Both singular values then equal
\(\sqrt{S/2}\). For parallel fields with unequal magnitudes the singular
values are \(\|e\|\) twice and \(\|b\|\) twice. Orthogonal electric and
magnetic fields make \(s=0\), regardless of their amplitudes.

For exact \(F\), an additive residual error \(\delta R\) gives
\(\|\delta p\|\le\|\delta R\|/\sigma_-\). Field measurement error also
perturbs \(M_F\), and must be included as an operator perturbation; good
conditioning of the ideal background does not remove that requirement.

### From the gradient to the scalar

An exact reconstruction must satisfy \(dp=0\). On a contractible region this
condition permits integration of \(p=da\) to recover \(a\) up to a constant.
On a region with holes, zero loop periods are also needed for a globally
single-valued scalar. These are useful consistency tests, not additional
information fixing the additive constant. The final constant is invisible to
electric Maxwell data for closed \(F\), since \(d(a_0F)=a_0dF=0\).

The useful progression is therefore explicit: actual time-resolved nodal jets
recover \(K\) modulo a scalar field; nearby calibration supplies derivatives
of the recovered part; a nondegenerate mixed background recovers the scalar
gradient; integration leaves one constant on each connected component.

## 6. Conditional regional uniqueness

Let \(U\) be a connected open spacetime region. Suppose two continuously
differentiable laws \(K_1,K_2\) share all of the following internal data:

1. At every \(x\in U\), actual closed fields with nodes at \(x\), their first
   derivatives, and their calibrated sources give a rank-35 observation map.
2. An additional shared closed field \(F\) and its shared source are known
   throughout \(U\), with \(F\wedge F\) nowhere zero.

Then the first data set gives \(K_2-K_1=a(x)\operatorname{Id}\). Equality of
the second source gives

\[
0=d[(K_2-K_1)F]=da\wedge F.
\]

The pointwise invertibility proved in (24) forces \(da=0\) everywhere. Since
\(U\) is connected, \(a\) is one constant. Conversely, a constant multiple of
the identity is invisible to all electric-source data for closed fields.
These hypotheses therefore imply exactly constant-axion regional uniqueness.

This is a conditional internal-data result. The pointwise nodal fields are
generally separately centered preparations for different measurement events.
A fixed collection of fields cannot have full field nodes at every event of
an open region and still possess nonzero first derivatives there. The theorem
does not supply nine global nodal fields, ten boundary illuminations, or a
control theorem realizing the assumed measurements. Constructive recovery
also requires the derivatives of \(\bar K\) and the gradient-integrability
checks discussed above; the uniqueness argument by itself does not provide
error bounds for those derivative estimates.
