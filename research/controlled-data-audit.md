# Controlled electrostatic data: what a preparation actually supplies

## Question and result

Can a local constitutive reconstruction be supplied by boundary voltages and a calibrated charge distribution chosen without knowing the material?

For a ball filled with a homogeneous, symmetric positive definite dielectric, the answer is yes: quadratic boundary potentials and a prescribed uniform free-charge density produce explicitly solvable fields. Six such preparations determine the six entries of the permittivity tensor from their internal fields. More significantly, adding three reference preparations gives a concrete extension to sufficiently small smooth inhomogeneous perturbations of any constant positive definite tensor. The references allow measured fields to be combined into **virtual nodes** at every reconstruction point.

The nine-preparation construction below uses fixed boundary potentials and a fixed volume charge throughout. Its boundary controls do not depend on the unknown tensor. It assumes internal electric-field and field-gradient measurements. It is a prescribed-data elliptic experiment, not a completed hardware implementation or a boundary-only inverse theorem.

Preparation counts depend on the measured data. Three linear boundary potentials suffice for a homogeneous tensor when complete normal displacement flux is measured. A single richer voltage pattern can contain five independent shape constraints when its field is measured throughout the volume. These facts prevent a pointwise rank count from being promoted into a universal minimum number of experiments.

**Status.** Polynomial illuminations, reconstruction from internal solutions, and cancellation of lower-order terms by pointwise linear combinations have established prior art. The explicit formulas and counterexamples below are derived here as an audit of the proposed controlled experiment; priority for their particular packaging has not been established.

## 1. Specify the physical model and the measured quantities

Let \(B_R\subset\mathbb R^3\) be a ball with known radius and laboratory coordinates. The electrostatic constitutive model is

\[
\mathbf E=-\nabla u,\qquad
\mathbf D=\varepsilon(x)\mathbf E,\qquad
-\nabla\cdot(\varepsilon(x)\nabla u)=\rho,
\qquad u|_{\partial B_R}=g.
\tag{1}
\]

The tensor \(\varepsilon\) is real symmetric and uniformly positive definite. The charge \(\rho\) is **free charge prescribed independently of the dielectric response**. Bound polarization charge must not be substituted for this calibrated source.

The proposed inputs are the boundary potential \(g\) and a uniform, nonzero \(\rho\). The assumed internal data are \(\nabla u\) and \(D^2u\), equivalently the electric field and its spatial derivative. Potential measurements can supply the same information after differentiation. The resulting derivative-noise cost remains part of an experimental error budget.

This is a dielectric electrostatics model. In an ordinary conducting sample at electrostatic equilibrium, mobile charge need not remain uniform in the volume. A physical implementation needs a stable, calibrated charge distribution and reproducible linear material response. Patterned Dirichlet data also require independently controlled boundary regions; a single connected ideal conducting shell has only one potential. The continuum Dirichlet model is the ideal control specification, not a claim that a finite electrode apparatus realizes it exactly.

The conductivity equation has the same elliptic operator, but its distributed source represents injected current density rather than electrostatic volume charge. Prior conductivity results must be translated with that distinction intact.

## 2. The exact homogeneous solution

Assume first that \(\varepsilon\) is a constant positive definite matrix. Choose any symmetric matrix \(Q\) and prescribe

\[
g_Q(x)=\frac12x^TQx\quad (|x|=R).
\]

Define

\[
S=\operatorname{tr}\varepsilon,\qquad
A=\frac{\varepsilon}{S},\qquad \operatorname{tr}A=1.
\]

The unique solution of (1) is

\[
\boxed{
u_Q(x)=\frac12x^TQx+\frac{c_Q}{2}(R^2-|x|^2),
\qquad
c_Q=\frac{\rho+\varepsilon:Q}{S}
=\frac{\rho}{S}+A:Q.
}
\tag{2}
\]

Indeed, the correction vanishes on the boundary and

\[
D^2u_Q=Q-c_QI,
\qquad
-\varepsilon:D^2u_Q
=-\varepsilon:Q+c_QS=\rho.
\]

Uniqueness follows from the standard positive definite Dirichlet energy argument. The control \((g_Q,\rho)\) is independent of the unknown tensor; the measured coefficient \(c_Q\) is the response.

Every such field has a node at the center:

\[
\nabla u_Q(0)=0.
\tag{3}
\]

The complete interior quadratic field contains only one new scalar response, \(c_Q\), beyond the imposed \(Q\). It can be extracted from the isotropic correction to the Hessian, or from \(u_Q(0)=c_QR^2/2\) with the boundary potential reference fixed.

### Six preparations and the exact scope of the count

Choose six matrices \(Q_1,\ldots,Q_6\in\operatorname{Sym}_0(3)\) that are affinely independent. Their five independent differences span the five-dimensional space of trace-free symmetric matrices. Apply all six boundary potentials with the same calibrated \(\rho\ne0\).

The six response coefficients satisfy

\[
c_r=\frac{\rho}{S}+A:Q_r.
\tag{4}
\]

The differences recover the five shape parameters of \(A\); the common offset recovers \(\rho/S\), hence \(S\). A regular simplex in \(\operatorname{Sym}_0(3)\) is a convenient balanced choice, developed in [the controlled-design calculation](controlled-electrostatic-tomography.md).

Equivalently, the six actual Hessians

\[
H_r^0=Q_r-c_rI
\tag{5}
\]

form a basis of \(\operatorname{Sym}(3)\). To prove this, suppose a symmetric \(T\) obeys \(T:H_r^0=0\) for every \(r\). Subtracting equations gives

\[
T:(Q_r-Q_s)
=(\operatorname{tr}T)A:(Q_r-Q_s).
\]

Since the differences span \(\operatorname{Sym}_0(3)\),

\[
T=(\operatorname{tr}T)A.
\]

Substitution into any original equation gives

\[
0=-\frac{\rho}{S}\operatorname{tr}T.
\]

Thus \(T=0\). This rank statement holds for every constant positive definite \(\varepsilon\), not just an isotropic one.

Six is the minimum within this quadratic/full-internal-field response model, because each preparation supplies the single scalar \(c_r\). It is not a minimum for every possible electrostatic data set.

If \(\rho=0\), (4) contains no scale information. More generally, multiplying a constant tensor by a positive scalar leaves every source-free Dirichlet solution unchanged. Measuring displacement flux provides additional constitutive information and changes that conclusion.

## 3. Nine actual preparations for nearby inhomogeneous media

### 3.1 Acquire references without changing the volume charge

Keep the six quadratic preparations \(u_1,\ldots,u_6\), each solving (1) with the same uniform \(\rho\). In the linear reference voltages below, \(x_i\) means a voltage with a fixed known gradient scale \(\mathcal E_{\rm ref}\), set to one in the chosen units. Perform three more physical runs \(w_i\), with the same \(\rho\), but boundary potentials

\[
w_i|_{\partial B_R}=g_{Q_1}+x_i,
\qquad i=1,2,3.
\tag{6}
\]

By linearity, the measured differences

\[
v_i=w_i-u_1
\tag{7}
\]

satisfy

\[
-\nabla\cdot(\varepsilon\nabla v_i)=0,
\qquad v_i|_{\partial B_R}=x_i.
\tag{8}
\]

Thus nine actual voltage preparations create six charged fields and three source-free reference fields by subtraction. No change in the charge distribution is needed. An apparatus that can separately perform three source-free runs can use those directly instead.

For a constant tensor, \(v_i=x_i\) exactly. For a nearby inhomogeneous tensor, the reference solutions need not be linear; their actual gradients and Hessians are measured.

### 3.2 Cancel field values with coefficients frozen at the reconstruction point

At a point \(x\), form

\[
G(x)=\big[\nabla v_1(x)\ \nabla v_2(x)\ \nabla v_3(x)\big].
\tag{9}
\]

Assume \(G(x)\) is invertible. For each charged field define

\[
\theta_r(x)=G(x)^{-1}\nabla u_r(x).
\]

The entries of \(\theta_r(x)\) are now held constant while differentiating with respect to a separate spatial variable \(y\):

\[
u_r^{[x]}(y)
=u_r(y)-\sum_{i=1}^3\theta_{ri}(x)v_i(y).
\tag{10}
\]

This is a legitimate linear combination of solutions, so

\[
-\nabla_y\cdot(\varepsilon(y)\nabla_yu_r^{[x]}(y))=\rho,
\qquad
\nabla_yu_r^{[x]}(x)=0.
\tag{11}
\]

The reference fields have zero source, so the virtual node retains the same known charge \(\rho\). It is not necessary to physically synthesize this combination: linearity allows the relation to be evaluated from the measured data.

At the node, the coefficient-gradient term disappears:

\[
\boxed{
-\varepsilon(x):H_r(x)=\rho,
\qquad
H_r(x)=D^2u_r(x)-\sum_{i=1}^3\theta_{ri}(x)D^2v_i(x).
}
\tag{12}
\]

Only six linear equations in the six entries of \(\varepsilon(x)\) remain. Their rank is checked using the six measured \(H_r(x)\).

**The coefficients are frozen at \(x\).** Differentiating the globally defined expression \(u_r(y)-\sum_i\theta_{ri}(y)v_i(y)\) instead introduces derivatives of \(\theta_{ri}\), and it is generally not a solution with the same source. That is a different operation.

The virtual field is also different for different reconstruction points. Nine fixed physical fields need not vanish everywhere. The data are reused through pointwise algebra to form different locally centered combinations.

### 3.3 Proof that the design survives small inhomogeneity

Fix any constant positive definite tensor \(\varepsilon_0\), the ball, \(\rho\ne0\), and the six affinely independent \(Q_r\). Suppose \(\varepsilon(x)\) is uniformly positive definite and sufficiently close to \(\varepsilon_0\) in \(C^{1,\alpha}(\overline{B_R})\), with \(0<\alpha<1\).

Standard elliptic dependence estimates give \(C^{2,\alpha}\) convergence of these solutions to their constant-coefficient counterparts. For example, subtracting the equations for \(u\) and \(u^0\) gives a zero-boundary problem whose forcing is

\[
\nabla\cdot[(\varepsilon-\varepsilon_0)\nabla u^0].
\]

Its \(C^{0,\alpha}\) norm is controlled by \(\|\varepsilon-\varepsilon_0\|_{C^{1,\alpha}}\), with the fixed smooth input data included in the constant. Schauder estimates therefore imply

\[
\|u-u^0\|_{C^{2,\alpha}}
\le C\|\varepsilon-\varepsilon_0\|_{C^{1,\alpha}}.
\tag{13}
\]

The same estimate applies to the references. At \(\varepsilon_0\),

\[
G=I,
\qquad D^2v_i=0,
\qquad H_r(x)=H_r^0
\quad\text{at every }x.
\tag{14}
\]

Consequently \(G\) stays invertible under sufficiently small perturbations, and the six virtual Hessians stay uniformly close to the full-rank matrices (5). In particular, if the constant design has smallest singular value \(s_0>0\), then the actual design obeys

\[
\sigma_{\min}(L_x)\ge s_0-\|L_x-L_0\|>0,
\qquad
L_x(T)=\big(-T:H_r(x)\big)_{r=1}^6.
\tag{15}
\]

This proves pointwise reconstruction throughout a compact measurement subdomain. With ideal data up to the smooth boundary and the corresponding boundary regularity bounds, the estimates can be uniform on the closed ball.

The companion simplex design gives a useful explicit starting margin. If known bounds satisfy \(mI\le\varepsilon_0\le MI\), put \(\chi=M/m\), choose \(Q_r=qV_r\) as in that note, and prescribe \(\rho/q=\sqrt{3mM}\). In Frobenius-orthonormal tensor coordinates its homogeneous design obeys

\[
s_0\ge\frac{\sqrt6q}{\sqrt\chi}.
\tag{15a}
\]

Thus an actual virtual-Hessian design perturbation smaller than this margin preserves invertibility. Turning this matrix margin into an explicit radius in \(C^{1,\alpha}\) coefficient space still requires the constants in (13).

All nine prescribed voltages and the volume charge are independent of \(\varepsilon\). The neighborhood size in this proof is qualitative until the relevant ellipticity, geometry, input, and Schauder constants have been fixed. In an actual acquisition, the measured singular values of \(G\) and \(L_x\), together with their uncertainty estimates, provide the immediate algebraic checks. A measured rank alone does not remove derivative noise or modeling error.

The stronger \(C^{1,\alpha}\) assumption is used to justify pointwise Hessian continuity through standard Schauder estimates. Mere \(C^1\) coefficients do not automatically supply the same \(C^2\) estimate. A weaker-regularity formulation would need additional assumptions on the solutions or a reconstruction based on averaged/weak derivative data.

### 3.4 What is gained by the node?

Without cancellation, each electrostatic equation contains

\[
-\varepsilon:D^2u-(\nabla\cdot\varepsilon)\cdot\nabla u=\rho.
\tag{16}
\]

The node removes three unknown nuisance components \(\nabla\cdot\varepsilon\), while retaining the six components of \(\varepsilon\). That is the advantage over a homogeneous calculation, where those nuisance terms were already zero.

For pointwise equations based on the measured gradients and Hessians, let the gradient-value matrix have rank \(r\). Eliminating the arbitrary nuisance vector leaves at most \(m-r\) independent scalar equations from \(m\) preparations. Recovering six independent entries requires \(m-r\ge6\). When \(r=3\), the nine-preparation construction reaches this algebraic lower bound. This is a pointwise data-model count; a global inverse problem or a richer measured observable can obey a different count.

An uncorrected center node is not robust under arbitrary inhomogeneity. Even boundary data and a symmetric ball ensure a center node when the tensor is invariant under \(x\mapsto-x\); general smooth tensors need not have that symmetry. The virtual-node procedure uses the measured reference fields to restore the cancellation without assuming it.

## 4. Why richer measurements change the preparation count

### 4.1 Three linear boundary drives with complete flux data

For a constant tensor, source-free boundary potentials \(u_i=x_i\) give exactly uniform fields. If the complete normal displacement flux is measured, then

\[
g_i^{D}(n)=\mathbf D_i\cdot n=-n^T\varepsilon e_i.
\tag{17}
\]

On a sphere, the normals sample every direction, so one trace determines one vector \(\varepsilon e_i\). Three independent linear drives recover the entire tensor. Two such drives leave the exact symmetric ambiguity

\[
\delta\varepsilon=a\,vv^T,
\]

where \(v\) is perpendicular to both drive directions. Three is therefore minimal among these independent uniform-field/complete-flux experiments.

The three-drive result does not extend to arbitrary inhomogeneous tensors. For any smooth compactly supported function \(f\),

\[
T=(\Delta f)I-D^2f
\quad\Longrightarrow\quad
T^T=T,\qquad \nabla\cdot T=0.
\tag{18}
\]

Take \(\varepsilon(x)=\varepsilon_0I+tT(x)\), with sufficiently small \(t\) to preserve positivity. Every \(u_i=x_i\) is still an exact solution, while \(T=0\) near the boundary gives exactly the same three flux traces. These preparations cannot distinguish this inhomogeneous family, even if their full interior electric fields are also measured.

### 4.2 One quartic field can determine homogeneous anisotropy near isotropy

For a constant tensor, a measured source-free potential satisfies

\[
\varepsilon:D^2u(x)=0
\quad\text{for every measured point }x.
\tag{19}
\]

Different points can provide different linear constraints on the same six constant coefficients. Choose the fixed boundary voltage given by

\[
P_4=x_1^4+x_2^4+x_3^4
-3(x_1^2x_2^2+x_1^2x_3^2+x_2^2x_3^2).
\tag{20}
\]

It is Laplace-harmonic. At \(\varepsilon=\lambda I\), the actual solution is \(u=P_4\). Its Hessian entries include

\[
(D^2P_4)_{11}=12x_1^2-6x_2^2-6x_3^2,
\qquad
(D^2P_4)_{12}=-12x_1x_2,
\]

with cyclic counterparts. The Hessians over the ball span all five trace-free symmetric matrices: two diagonal directions and three off-diagonal directions. Their common annihilator is exactly \(\mathbb R I\).

Thus **one source-free quartic preparation with full spatial field data determines the constant tensor up to scale near isotropy**. A finite set of interior points already provides a nonzero rank-five minor; continuity of the constant-coefficient Dirichlet solution preserves it in a neighborhood of \(\lambda I\). A further grounded-ball uniform-charge preparation determines the scale through (2) with \(Q=0\).

This observation makes two source-free preparations sufficient but not minimal when arbitrary voltage patterns and full spatial internal data are allowed. It does not reduce the number of scalar constraints provided by a centered quadratic jet.

### 4.3 The quartic construction is not global on all positive definite tensors

There is an exact failure at a finite anisotropy. Set

\[
\varepsilon=\operatorname{diag}(1,1,t).
\]

The solution with boundary trace (20) can be written

\[
u=P_4+(R^2-|x|^2)
\big[h(x_1^2+x_2^2)+jx_3^2+R^2\ell\big],
\]

where

\[
h=-\frac{3(t-1)(4t+1)}{3t^2+24t+8},\qquad
j=\frac{3(t-1)(t+9)}{3t^2+24t+8},\qquad
\ell=\frac{2h+tj}{2+t}.
\tag{21}
\]

Substitution verifies \(u_{11}+u_{22}+tu_{33}=0\). Its \(x_1^2x_2^2\) coefficient is

\[
\frac{15(t^2-6t-2)}{3t^2+24t+8}.
\]

At \(t=3+\sqrt{11}\), this coefficient vanishes and \(u_{12}\equiv0\). Therefore every matrix

\[
\widetilde\varepsilon
=\operatorname{diag}(1,1,3+\sqrt{11})
+\eta(e_1e_2^T+e_2e_1^T),
\qquad |\eta|<1,
\tag{22}
\]

is positive definite and produces exactly the same potential for this boundary drive. The full internal-field measurement cannot distinguish them. This is why the quartic claim is restricted to a neighborhood where the measured Hessian design has rank five.

## 5. Relation to the general Maxwell virtual-node construction

The electrostatic cancellation is a concrete instance of a general linear-data operation. For actual Maxwell preparations at a point, let \(V\) collect field values and let the columns of \(N\) span \(\ker V\). Constant combinations with weights from \(N\) have zero field value at that point; the same combinations must be applied to source data and field derivatives. The coefficient-gradient term \(B_KF\) then disappears.

This removes the need to arrange an exact physical node in each original preparation. It still requires reproducible linear response, correctly combined calibrated sources, and an observable projected derivative design. If all original sources are zero, their combinations are zero as well: source-free data do not become calibrated nonzero-source data through postprocessing.

The coefficients of each combination must remain frozen while taking local derivatives. A basis chosen separately at every point is a family of local algebraic constructions, not a single globally source-free field with position-dependent coefficients.

## 6. Prior art and interpretation

The closest primary precedent is Bal and Uhlmann [1]. Their general scalar elliptic inverse problem reconstructs coefficients from internal solutions. Equations (12)–(14) choose coefficients satisfying \(\sum_j\theta_j^m\nabla v_j=0\) and form \(M_m=\sum_j\theta_j^mD^2v_j\), eliminating an unknown first-order term. Section 4.1 uses explicit harmonic-polynomial boundary traces and preserves rank near constant coefficients by elliptic continuity. Section 4.4 builds local quadratic solutions and uses Runge approximation. These are direct precedents for both nullspace cancellation and polynomial-field design. The present dielectric protocol specifies a different coefficient/source class and supplies an exact ball solution and a fixed-charge realization.

Bal, Guo, and Monard [2] reconstruct anisotropic conductivity from internal **current densities** and also use harmonic-polynomial constructions. Current density contains the material tensor itself, whereas internal potential or electric-field data do not. Their preparation counts cannot be transferred unchanged to the present data model. Monard and Bal [3] study yet another observable, internal power density.

The useful physical advance in the controlled example is the elimination of an unknown-dependent drive: one prescribes known voltages and free charge, measures the resulting fields, and constructs the algebra from those fields. Its scope remains explicit. Internal measurement is assumed; arbitrary anisotropy variation is not covered by the perturbative control theorem; singular values and measurement errors must be checked; and a different observable can make the same homogeneous calibration much simpler.

## Primary references

1. **Guillaume Bal and Gunther Uhlmann**, “Reconstruction of coefficients in scalar second-order elliptic equations from knowledge of their solutions,” *Communications on Pure and Applied Mathematics* **66** (2013), 1629–1652. [arXiv:1111.5051](https://arxiv.org/abs/1111.5051), [DOI:10.1002/cpa.21453](https://doi.org/10.1002/cpa.21453). See Section 3.1, Eqs. (12)–(14), Lemma 3.3, and Sections 4.1 and 4.4. Their full theorem includes lower-order coefficients and its own gauge; it is broader in some ways and uses a different pointwise parameter count.
2. **Guillaume Bal, Chenxi Guo, and François Monard**, “Inverse anisotropic conductivity from internal current densities,” *Inverse Problems* **30** (2014), 025001. [arXiv:1303.6665](https://arxiv.org/abs/1303.6665), [DOI:10.1088/0266-5611/30/2/025001](https://doi.org/10.1088/0266-5611/30/2/025001). Internal vector current data, specified rank conditions, derivative loss, and polynomial reference constructions.
3. **François Monard and Guillaume Bal**, “Inverse anisotropic conductivity from power densities in dimension \(n\ge3\),” *Communications in Partial Differential Equations* **38** (2013), 1183–1207. [arXiv:1208.6029](https://arxiv.org/abs/1208.6029), [DOI:10.1080/03605302.2013.787089](https://doi.org/10.1080/03605302.2013.787089). Rank-based reconstruction from internal power-density functionals, with a distinct measurement model.

## Verification record

Reproduce the polynomial and material counterexample checks with
[check_controlled_data_audit.py](check_controlled_data_audit.py).

The quadratic solution, six-Hessian rank argument, frozen-coefficient virtual-node source identity, and perturbative-rank argument were checked directly. Exact symbolic calculations verified that the quartic in (20) is harmonic, that five interior Hessian samples can have rank five on trace-free tensors, and that (21) solves the stated anisotropic equation with \(u_{12}=0\) at \(t=3+\sqrt{11}\). Equation (18) follows by commuting ordinary partial derivatives. These are mathematical checks, not experimental validation or a publication-priority determination.
