# How much of a constitutive law can all vacuum Maxwell fields reveal?

**Status:** advanced working note, 2026-12-13. The classification below is an elementary, derivative-free specialization of established Maxwell local cohomology. Its finite-probe proof and exact stability coefficient are derived here; no originality claim is made. This note concerns all local solution germs, not finite boundary measurements.

## The question

Suppose we know every source-free electromagnetic field allowed by Minkowski vacuum. Could a complicated, anisotropic, or even nonlinear local constitutive law permit precisely the same fields?

Write the field strength as a real two-form \(\mathcal F\), and the excitation as a real two-form \(\mathcal H\), after fixing an orientation. The equations are

$$d\mathcal F=0,\qquad d\mathcal H=0,\qquad
\mathcal H=\Phi(x,\mathcal F).$$

For normalized vacuum, \(\mathcal H=\star\mathcal F\). Here \(\star\) is the Minkowski Hodge operator, and \(\star^2=-1\) on two-forms. The question fixes the coordinates and the identity of \(\mathcal F\); it does not allow an unrecorded relabeling of fields, sources, or spacetime points.

There are obvious ambiguities. Constants \(a,b\) give

$$\mathcal H=a\mathcal F+b\star\mathcal F.$$

For \(b\ne0\), these equations have precisely the vacuum solutions. The term \(a\mathcal F\) is the constant axion contribution; the nonzero \(b\) changes the overall excitation scale. A prescribed closed two-form \(C(x)\) is also invisible to \(d\mathcal H\).

The result below proves that these are the only ambiguities among smooth pointwise constitutive laws.

## 1. Precise theorem

Let \(U\) be a connected open subset of Minkowski spacetime, with its fixed metric, orientation, and inertial coordinates. Let

$$\Phi:U\times\Lambda^2\mathbb R^{4*}\longrightarrow
\Lambda^2\mathbb R^{4*}$$

be \(C^1\). Assume that for **every local smooth vacuum Maxwell field** \(\mathcal F\),

$$d\mathcal F=d\star\mathcal F=0
\quad\Longrightarrow\quad
d\bigl[\Phi(x,\mathcal F(x))\bigr]=0.$$

Then

$$\boxed{\Phi(x,\mathcal F)
=C(x)+a\mathcal F+b\star\mathcal F,\qquad
dC=0, \quad a,b\in\mathbb R\text{ constant}.}$$

Conversely, every such law has the implication in the hypothesis. Its full source-free solution family equals the vacuum family if and only if \(b\ne0\).

Requiring \(\Phi(x,0)=0\) removes \(C\). Requiring local linearity at the outset makes the field-space integration step below unnecessary. No reciprocity, passivity, or nonbirefringence assumption is needed: preservation of **every** vacuum solution is itself a very strong requirement.

The field domain has deliberately been taken to be all of \(\mathbb R^6\). On smaller domains the argument is local in field space and gives the same conclusion on connected overlapping neighborhoods; global domain issues should be stated separately.

## 2. Conventions for an explicit calculation

Put \(x^0=ct\), use signature \(+---\), and orient spacetime by
\(dx^0\wedge dx^1\wedge dx^2\wedge dx^3\). Use the ordered two-form basis

$$
(dx^0\wedge dx^1,\;dx^0\wedge dx^2,\;dx^0\wedge dx^3,\;
dx^2\wedge dx^3,\;dx^3\wedge dx^1,\;dx^1\wedge dx^2).
$$

Write a two-form as a six-vector \(f=(e,b)\) in this basis. Then

$$Jf=\star f=(b,-e),\qquad
J=\begin{pmatrix}0&1_3\\-1_3&0\end{pmatrix}.$$

These are two-form coefficients. Lowering both vector indices of the bivector used in chapter 1 gives \(e=\mathbf E\), \(b=-c\mathbf B\). Thus the complex representation \(z=e-ib\) agrees with chapter 1's \(\mathbf E+ic\mathbf B\), and \(J\) acts as multiplication by \(i\).

For a covector \(k=(k_0,n)\), the equation \(k\wedge f=0\) is equivalent to

$$W(k)f=0,\qquad
W(k)(e,b)=\begin{pmatrix}n\cdot b\\k_0b-n\times e\end{pmatrix}.$$

The scalar and three-vector entries differ from the four ordered three-form coefficients only by permutations and signs. Their squared Euclidean norm is consequently the same.

A null covector \(k=(1,n)\), with \(|n|=1\), has vacuum polarization

$$f_{n,e}=(e,n\times e),\qquad n\cdot e=0.$$

Both \(W(k)f_{n,e}\) and \(W(k)Jf_{n,e}\) vanish. Therefore
\(\mathcal F(x)=f_{n,e}h(k\cdot x)\) is an exact vacuum solution for arbitrary smooth real \(h\). With the sign used for \(k\), its energy propagation direction is \(-n\).

## 3. The elementary linear algebra lemma

Let \(K:\mathbb R^6\to\mathbb R^6\) be real linear. Suppose

$$W(1,n)Kf_{n,e}=0$$

for every unit \(n\) and every \(e\perp n\). Then

$$\boxed{K=a1_6+bJ.}$$

To see this, write

$$K=\begin{pmatrix}P&Q\\R&S\end{pmatrix},\qquad N v=n\times v.$$

The assumption says

$$n\cdot(Re+SNe)=0,$$

$$Re+SNe=N(Pe+QNe).$$

Apply these equations to \(n\) and \(-n\), with the same \(e\). The even and odd parts give

$$n\cdot Re=0,\qquad n\cdot SNe=0,$$

$$Re=NQNe,\qquad SNe=NPe.$$

Since \(Ne\) ranges over \(n^\perp\), the first line says that both \(R\) and \(S\) preserve every plane \(n^\perp\). A real linear map preserving every such plane is scalar: its transpose makes every vector an eigenvector. Hence \(R=r1_3\), \(S=s1_3\).

Now \(SNe=NPe\) becomes \(N(P-s1_3)e=0\). For fixed \(e\), let \(n\) vary over the circle perpendicular to it. The vector \((P-s1_3)e\) would have to be parallel to every one of these \(n\), so it is zero. Thus \(P=s1_3\).

Similarly set \(v=Ne\). Since \(Nv=-e\), \(Re=NQNe\) becomes

$$N(Q+r1_3)v=0\qquad(v\perp n).$$

The same argument gives \(Q=-r1_3\). Therefore \(K=s1_6-rJ\), which has the stated form.

There is no appeal here to a fitted dispersion relation. The calculation preserves both allowed polarizations at each null direction.

## 4. From linear algebra to a nonlinear constitutive law

Fix a spacetime point \(x_0\) and an arbitrary constant field value \(F_0\). Compare the two exact vacuum solutions

$$\mathcal F_0(x)=F_0,$$

$$\mathcal F_1(x)=F_0+f_{n,e}\,k_\mu(x^\mu-x_0^\mu).$$

They have the same field value at \(x_0\) and different first derivatives. Subtracting the two equations \(d\Phi=0\) at \(x_0\) cancels the explicit spacetime derivative of \(\Phi\) and leaves

$$k\wedge\left(D_F\Phi(x_0,F_0)f_{n,e}\right)=0.$$

The lemma applies at every \(x_0,F_0\):

$$D_F\Phi(x,F)=a(x,F)1_6+b(x,F)J.$$

This Jacobian is much more restrictive than a generic complex-linear derivative. In \(z\in\mathbb C^3\), every diagonal component has the **same** complex multiplier \(p=a+ib\), and all cross-component derivatives vanish.

Here is a \(C^1\) integration argument that does not interchange second derivatives. At fixed \(x\), vanishing cross-component derivatives imply that each complex output component \(\Phi_j\) depends only on \(z_j\). Its derivative is multiplication by \(p\), so \(p\) depends only on \(z_j\). This is true for every \(j\). Since \(z_1,z_2,z_3\) vary independently, \(p\) is independent of all of them. Integrating along a straight segment in field space yields

$$\Phi(x,F)=C(x)+a(x)F+b(x)JF.$$

Although the initial Jacobian coefficients were only known to be continuous, the displayed expression determines \(a(x),b(x)\) from fixed finite differences of the \(C^1\) function \(\Phi\). They are therefore \(C^1\) in \(x\).

Set \(F=0\): the hypothesis gives \(dC=0\). Next use arbitrary constant \(F\):

$$da\wedge F+db\wedge\star F=0\qquad\text{for all }F.$$

This implies \(da=db=0\). For an explicit coefficient proof, take \(F=dx^0\wedge dx^i\), so that \(\star F\) is minus the complementary spatial two-form. The purely spatial three-form coefficients force each spatial component of \(db\) to vanish. The coefficient of \(dx^0\) wedged with that complementary spatial plane forces \(\partial_0b=0\). The remaining coefficients, as \(i\) varies, force all spatial components of \(da\) to vanish. Finally a spatial basis two-form forces \(\partial_0a=0\).

Connectedness of \(U\) now makes \(a,b\) constant.

For the converse, \(dC=0\) gives

$$d\Phi=a\,dF+b\,d\star F.$$

If \(b\ne0\), imposing \(dF=0\) and \(d\Phi=0\) is exactly equivalent to vacuum Maxwell. If \(b=0\), the second equation is redundant, and many closed, non-coclosed fields are admitted. For example \(F=(x^1)^2dx^0\wedge dx^1\) is closed but generally not coclosed.

## 5. Only twelve plane-wave polarization tests are needed

The all-directions lemma has a finite version. At a fixed point, use the six axial null covectors

$$k=(1,n),\qquad n\in\{\pm\hat x,\pm\hat y,\pm\hat z\},$$

and, for each direction, the two unit coordinate polarizations \(e\perp n\). There are twelve polarized tests.

For a \(6\times6\) real matrix \(K\), define

$$
\mathscr C(K)=
\left(W(1,n)K(e,n\times e)\right)_{n,e}\in\mathbb R^{48}.
$$

Then

$$\boxed{\ker\mathscr C=\operatorname{span}_{\mathbb R}\{1_6,J\},\qquad
\operatorname{rank}\mathscr C=34.}$$

This finite result follows from the block proof, with coordinate choices. The scalar equations first make \(R,S\) diagonal. The vector equations for the six ordered perpendicular coordinate pairs then make \(P,Q\) diagonal and equate their diagonal entries in precisely the combinations \(P=S=a1_3,\;Q=-R=b1_3\).

The tests concern local first jets: arbitrary field backgrounds can be added without changing the proof. They are not twelve boundary illuminations guaranteed to recover an unknown medium globally.

## 6. A sharp quantitative version

Use the Frobenius norm on \(K\), and the sum of the squared Euclidean norms of the twelve four-component residuals. These positive norms refer to the fixed inertial frame and fixed probe normalization.

The exact eigenvalues of \(\mathscr C^\mathsf T\mathscr C\) are

| Squared singular value | Multiplicity |
|---|---:|
| \(0\) | 2 |
| \(4-2\sqrt2\) | 12 |
| \(2\) | 4 |
| \(6\) | 4 |
| \(4+2\sqrt2\) | 12 |
| \(8\) | 2 |

Consequently,

$$\boxed{
(4-2\sqrt2)\,
\operatorname{dist}_{F}\!\left(K,\operatorname{span}\{1_6,J\}\right)^2
\le \|\mathscr C(K)\|^2
\le
8\,
\operatorname{dist}_{F}\!\left(K,\operatorname{span}\{1_6,J\}\right)^2.
}$$

Both coefficients are optimal. The orthogonal projection is explicit:

$$K_{\rm invisible}
=\frac{\operatorname{tr}K}{6}1_6
+\frac{\operatorname{tr}(J^\mathsf TK)}6J.$$

The smallest nonzero squared singular value is
\(4-2\sqrt2\approx1.1715728753\); the condition number on the 34-dimensional observable quotient is

$$\sqrt{\frac8{4-2\sqrt2}}=\sqrt{4+2\sqrt2}
\approx2.6131259298.$$

Thus these particular finite directions give a stable algebraic certificate: small failures of the twelve vacuum-polarization tests force a local linear constitutive matrix to be close to the constant-axion/vacuum-admittance subspace at that point. The pointwise estimate alone does **not** control spatial derivatives of its two remaining coefficients, nor the integrability of a nonlinear constitutive law. Constant-background tests supply the additional differential information in the exact theorem.

### Why these eigenvalues?

The quadratic form splits into two 18-variable sectors, \((P,S)\) and \((Q,R)\). Each sector has the same spectrum.

In the \((P,S)\) sector, every paired off-diagonal entry \((P_{ij},S_{ji})\), \(i\ne j\), contributes

$$2P_{ij}^2+4P_{ij}S_{ji}+6S_{ji}^2.$$

The corresponding matrix
\(\left(\begin{smallmatrix}2&2\\2&6\end{smallmatrix}\right)\)
has eigenvalues \(4\pm2\sqrt2\). There are six such pairs per sector.

The diagonal contribution is

$$2\sum_{j\ne k}(S_{kk}-P_{jj})^2.$$

Writing \(p_j=P_{jj}\), \(s_j=S_{jj}\), its matrix is

$$
\begin{pmatrix}
4\,1_3 & -2(\mathbf1\mathbf1^\mathsf T-1_3)\\
-2(\mathbf1\mathbf1^\mathsf T-1_3) & 4\,1_3
\end{pmatrix}.
$$

The matrix \(\mathbf1\mathbf1^\mathsf T-1_3\) has eigenvalues \(2,-1,-1\). Hence this diagonal sector contributes \(0,8,2,2,6,6\). In the \((Q,R)\) sector, sign changes and an exchange of variables give the identical spectrum. Combining both sectors proves the table.

The companion [exact symbolic script](check_constitutive_rigidity.py) constructs the 48-by-36 matrix, checks the two-dimensional kernel, verifies its full characteristic polynomial, and checks the rank-eight constant-background gradient constraint. These are reproducible algebra checks; the proofs above do not rely on floating-point fitting.

## 7. What information remains invisible?

Within this exact model, complete source-free **field-strength** dynamics fixes the pointwise constitutive law only up to the constants \(a,b\) and a prescribed closed offset.

- A calibrated nonzero electric source fixes \(b\), because \(dH=J_3\) becomes \(b\,d\star F=J_3\). Source-free equations cannot fix that normalization.
- A constant axion term remains absent from the bulk equations as long as \(dF=0\). Interfaces, magnetic sources, or direct excitation measurements can change what is observable.
- An arbitrary closed offset \(C\) changes \(H\) while leaving \(dH\) unchanged. Requiring zero excitation at zero field removes it.
- If one additionally assumes \(H=\star_{\widehat g}F\) for an oriented Lorentz metric, the Hodge operator has zero trace and squares to \(-1\), removing the continuous axion and admittance ambiguities. Its underlying metric is still determined only up to a positive conformal factor. A metric sign convention and orientation must be fixed.

The last point is the link to the main conformal-observability chapter. A local metric supplies ten symmetric coefficients; its conformal class supplies nine. Classical four-dimensional Maxwell dynamics contains no independent local absolute scale.

## 8. The scope boundary matters

Equality of full solution germs is much stronger than equality of a characteristic light cone or equality of a measured scattering matrix. The proof uses all backgrounds, both polarizations, and arbitrary first derivatives compatible with vacuum Maxwell. It therefore does not by itself solve an inverse boundary problem.

The no-derivative hypothesis is also essential. If \(Q[F]\) is any suitably local one-form, then

$$H\longmapsto H+dQ[F]$$

leaves \(dH\) unchanged by \(d^2=0\), even off shell. Such terms can depend nonlinearly on \(F\) and its derivatives. They may alter excitation data at a boundary even though they do not alter the bulk equation. A general inverse theory must explicitly quotient these ambiguities or specify the extra data that fixes them.

Likewise, allowing nonlocal response, dispersion, memory, field-dependent coordinate changes, or restricted families of incident fields leads to different problems. None is ruled out by the theorem.

## 9. Relation to established results

S. C. Anco and D. The, *Symmetries, conservation laws, and cohomology of Maxwell's equations using potentials*, Acta Applicandae Mathematicae **89** (2005), 1–52, [arXiv:math-ph/0501052](https://arxiv.org/abs/math-ph/0501052), prove a substantially broader finite-derivative-order local cohomology theorem. Theorem III.1, equation (3.6), classifies on-shell closed local two-forms as

$$P[F]=c_1F+c_2\star F+dQ[F].$$

The present note is compatible with that classification. Its value is the direct finite-polarization derivation, a precise constitutive interpretation, and the explicit stability coefficient. The nonlinear derivative-free proof is included rather than assuming that the absence of derivatives can be read off automatically from a cohomology statement containing \(dQ\).

For constitutive reconstruction, the earlier literature includes F. W. Hehl, Y. N. Obukhov and G. F. Rubilar, *Spacetime metric from linear electrodynamics II*, [arXiv:gr-qc/9911096](https://arxiv.org/abs/gr-qc/9911096), and F. W. Hehl, *Axion and dilaton + metric emerge from local and linear electrodynamics*, [arXiv:1601.00320](https://arxiv.org/abs/1601.00320). Those works investigate geometric reconstruction using constitutive and propagation conditions. Their hypotheses should not be conflated with equality of every solution germ used here.

The promising broader problem is quantitative: identify a physically accessible set of measurements and prove stable recovery of the observable equivalence class for inhomogeneous, dispersive, or nonlinear media. The finite-dimensional bound here is an algebraic starting point, not a completed solution to that problem.
