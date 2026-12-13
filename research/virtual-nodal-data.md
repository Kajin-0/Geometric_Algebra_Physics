# Cancel a field value in the data: virtual nodal Maxwell measurements

## 1. Why introduce virtual nodes?

The previous checkpoint used full electromagnetic field nodes to eliminate
derivatives of an unknown local constitutive law. It did not prove that a
specified apparatus could place every node exactly. Linearity gives another
possibility: combine separately measured experiments so their field values
cancel at the chosen point. The combination is made with coefficients held
constant while taking the local field derivatives.

This is a linear elimination of nuisance coefficients, closely related to
the internal-solution construction of Bal and Uhlmann [1, section 3.1,
equations (12)–(14)]. The Maxwell parameter count and finite certificate below
specialize that operation to the six-dimensional two-form response. No
priority claim is made for the cancellation method or its general inverse
problem interpretation.

## 2. Exact data model

Assume a repeatable, instantaneous, linear, local law

$$H=K(x)F,\qquad dF=0,\qquad dH=J,$$

with \(K\in C^1\). At one event \(x_0\), acquire \(m\) actual field/source
experiments. Define

$$v_s=F_s(x_0),\qquad P_{s\mu}=\partial_\mu F_s(x_0),\qquad j_s=J_s(x_0).$$

Use the fixed component convention in [source-tomography.md](source-tomography.md),
and form the matrices \(V=[v_1\cdots v_m]\in\mathbb R^{6\times m}\) and
\(Y=[j_1\cdots j_m]\in\mathbb R^{4\times m}\). The exact equations are

$$j_s=A_sK+B_Kv_s,\qquad
A_sK:=\sum_\mu dx^\mu\wedge KP_{s\mu},\qquad
B_Kv:=\sum_\mu dx^\mu\wedge(\partial_\mu K)v.$$

Here \(B_K:\mathbb R^6\to\mathbb R^4\) represents the unknown material-gradient
contribution. The actual jets satisfy
\(\sum_\mu dx^\mu\wedge P_{s\mu}=0\), so every \(A_s\) annihilates the scalar
identity constitutive map.

Let \(r=\operatorname{rank}V\), and choose a matrix
\(N\in\mathbb R^{m\times(m-r)}\) with orthonormal columns spanning \(\ker V\).
Then

$$\boxed{YN=\mathcal A_NK,\qquad
(\mathcal A_NK)_\ell=\sum_sN_{s\ell}A_sK.}$$

The nuisance term vanishes because \(VN=0\). The virtual field jets are

$$P'_{\ell\mu}=\sum_sN_{s\ell}P_{s\mu}.$$

They remain closed, and they are precisely the first derivatives of the
constant-coefficient combinations

$$F'_{\ell,x_0}(y)=\sum_sN_{s\ell}(x_0)F_s(y).$$

At \(y=x_0\), these combinations vanish. Their compatible source is the same
constant combination of the measured sources.

### Freeze the coefficients before differentiating

The correct derivative is \(\partial_yF'_{\ell,x_0}(y)|_{y=x_0}\).
It is not the derivative of the pointwise function
\(\sum_sN_{s\ell}(x)F_s(x)\), whose coefficients vary with \(x\). The latter
has additional product-rule terms. A separate frozen combination is used at
each reconstruction point. Therefore a virtual node at every point does not
produce a single globally vanishing field with nonzero derivatives.

For a linear medium, these combinations can be processed from data without
physically rerunning every combination. Nonlinear response, different material
states between runs, and an inappropriate instantaneous approximation invalidate
that inference.

## 3. Identifiability and a minimum raw-data count

The virtual data identify the trace-free part

$$\bar K=K-\frac16\operatorname{tr}(K)\mathrm{Id}$$

exactly when \(\mathcal A_N\) has rank 35 on the trace-free parameter space.
Its rank and smallest singular value must be computed from actual measured
jets. Choosing a different orthonormal basis for \(\ker V\) rotates the output
and leaves these singular values unchanged.

For unrestricted constitutive first derivatives, \(B_K\) is an arbitrary
\(4\times6\) linear map at one event. To see this, treat each of its six input
columns separately. The map

$$ (u_0,u_1,u_2,u_3)\longmapsto\sum_\mu dx^\mu\wedge u_\mu$$

from four two-forms to a three-form is surjective. The corresponding columns
of \(\partial_\mu K\) can therefore realize any desired column of \(B_K\),
independently of the value of \(K(x_0)\).

On the \(r\)-dimensional span of the measured field values, this nuisance map
has \(4r\) independent components. Eliminating it leaves at most \(4(m-r)\)
scalar measurements of \(\bar K\). Hence

$$\boxed{m\geq r+9.}$$

In particular, when the field values span all six dimensions,

$$\boxed{m\geq15.}$$

This is a necessary count for pointwise measured values, first derivatives
and electric-current values, with unrestricted unknown \(K\) and its first
derivatives. Additional constitutive assumptions, derivative data, known
gradients, or fields already arranged at nodes change the count. It is not a
universal count of illuminations over an extended spatial region.

### An exact finite witness

Take six reference fields with values equal to a basis of the two-form space
and zero derivatives at \(x_0\). Take the nine closed nodal jets constructed
in the preceding checkpoint, and add the first constant reference field to
each one. All fifteen raw fields now have nonzero values at \(x_0\), while
the value matrix has rank six.

Subtracting that reference from each of the nine augmented fields restores
the known rank-35 nodal design. The full joint observation matrix for
\((K,B_K)\) is \(60\times60\), with exact rank 59 and kernel generated by
\((\mathrm{Id},0)\). Thus the count fifteen is algebraically attainable.

This witness demonstrates finite local compatibility and rank. Its required
sources have not been produced by a universal apparatus independent of the
unknown medium. The controlled dielectric-ball construction and its
inhomogeneous extension provide a separate, restricted example where the
source and boundary data are specified first.

## 4. Source-free data cannot determine the admittance scale

If every measured current is zero, then \(YN=0\). The true \(K\) therefore
belongs to \(\ker\mathcal A_N\), in addition to \(\mathrm{Id}\). If \(K\) is
not a scalar identity, the rank is at most 34. Forming virtual nodes does not
remove the constitutive scale ambiguity of source-free bulk equations.

Calibrated nonzero sources are still necessary for the unrestricted rank-35
source/field reconstruction. Defining the source from an assumed \(K\) would
be circular.

## 5. Field-value errors become imperfect virtual nodes

Let measured field values and jets be \(\widehat V=V+\Delta V\) and
\(\widehat P=P+\Delta P\). Choose an orthonormal \(\widehat N\) satisfying
\(\widehat V\widehat N=0\), and build the measured virtual design
\(\widehat A\) from \(\widehat P\) and \(\widehat N\), restricted to
trace-free constitutive matrices.

The true residual field in the measured combination is

$$V\widehat N=-\Delta V\widehat N.$$

Suppose \(\|\Delta V\|_F\leq\epsilon_V\),
\(\|\Delta Y\|_F\leq\eta\), and the virtual design error due to
\(\Delta P\) is at most \(\epsilon_A\). One may take the explicit error upper bound

$$\epsilon_A=\sqrt3
\left(\sum_{s,\mu}\|\Delta P_{s\mu}\|^2\right)^{1/2}.$$

The \(\sqrt3\) is the Euclidean norm of alternation. Orthonormality of
\(\widehat N\) prevents the mixing itself from increasing the corresponding
stacked Frobenius error norm.

If \(\widehat\sigma=\sigma_{\min}(\widehat A)>0\), the trace-free least-squares
estimate obeys

$$\boxed{
\|\widehat K-\bar K\|_F
\leq\frac{\eta+\|B_K\|\epsilon_V+
\epsilon_A\|\bar K\|_F}{\widehat\sigma}.
}$$

Indeed, subtracting the measured-design prediction of \(\bar K\) from the
measured virtual source gives exactly the sum of source error, residual-node
contamination and design error. Applying the restricted pseudoinverse proves
the bound. If \(\widehat\sigma>\epsilon_A\), an observable version is

$$\|\widehat K-\bar K\|_F
\leq\frac{\eta+\|B_K\|\epsilon_V+
\epsilon_A\|\widehat K\|_F}{\widehat\sigma-\epsilon_A}.$$

A poorly conditioned value matrix can make its estimated nullspace unstable;
this can reduce the measured virtual-design singular value. The displayed
bound uses that actual measured singular value rather than assuming the ideal
nullspace was recovered. A material-gradient bound remains necessary for a
uniform error guarantee when the field values are noisy.

## 6. Electrostatic specialization and a concrete route

For \(\mathbf D=\varepsilon(x)\mathbf E\), Gauss's law is

$$\rho=\varepsilon:\nabla\mathbf E+
(\nabla\cdot\varepsilon)\cdot\mathbf E,$$

where \((\nabla\mathbf E)_{ij}=\partial_iE_j\), and symmetry of
\(\varepsilon\) makes the equivalent transpose convention immaterial.
The nuisance vector has three components. Three reference electric fields
forming a basis can cancel the field value of each of six informative
experiments. If the references are source-free, the virtual charge density
remains unchanged.

The dielectric-ball construction supplies six such informative experiments
for every constant positive definite \(\varepsilon\), with explicit fixed
quadratic boundary voltages and a calibrated uniform charge. Adding three
linear boundary-voltage references gives nine actual preparations. In a
sufficiently small \(C^{1,\alpha}\) neighborhood of a constant tensor,
elliptic continuity preserves the reference-field basis and the rank-six
virtual Hessian design. See
[controlled-data-audit.md](controlled-data-audit.md) for the hypotheses and
proof. This establishes a restricted inhomogeneous control result; it does
not establish global control for every anisotropic medium.

## Verification and primary reference

[check_virtual_nodes.py](check_virtual_nodes.py) verifies the exact full rank
59, the nuisance-map surjectivity, the rank-35 virtual design, and cancellation
for a nonconstant constitutive law with independently selected first
derivatives. It also checks the error estimate against perturbed data in the
declared finite model.

1. G. Bal and G. Uhlmann, [Reconstruction of coefficients in scalar second-order
   elliptic equations from knowledge of their solutions](https://arxiv.org/abs/1111.5051),
   Communications on Pure and Applied Mathematics 66 (2013), 1629–1652.
   Section 3.1 explicitly combines gradients to zero while retaining weighted
   Hessians, eliminating an unknown first-order coefficient. Theorems 4.1–4.2
   use polynomial boundary data and continuity near constant tensors. These
   are direct precedents for the elimination and control strategy, with a
   different scalar-elliptic coefficient and data model.
