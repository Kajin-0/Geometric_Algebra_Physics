# Chapter 5 audit and a radiation-probe design consequence

## Scope and review status

Reviewed on 2026-12-13: chapter 1 conventions and the chapter 5 rotor, connection and curvature-response calculations. This is a separate model calculation within the project, not outside peer review. The relevant algebra passes. The interpretation needs to keep the assumed transport data explicit. No experimental sensing protocol or publication priority is claimed.

## 1. Connection calculation and its domain

For a smooth Lorentz rotor, set

$$Q_\mu=(\partial_\mu R)\widetilde R,\qquad A_\mu=-Q_\mu.$$

Differentiating $R\widetilde R=1$ gives

$$\partial_\mu(RX\widetilde R)=R(\partial_\mu X)\widetilde R+[Q_\mu,RX\widetilde R].$$

Thus $D_\mu=\partial_\mu+[A_\mu,\cdot]$ has the claimed covariance. Its curvature is

$$K_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu],$$

and vanishes for the connection constructed solely from $R$. Signs and the factor of two in $\Omega_\mu=2Q_\mu$ are consistent.

Here $\Gamma^\mu=R\gamma^\mu\widetilde R$ is the Clifford-valued principal symbol accompanying the unchanged coordinate derivatives $\partial_\mu$. An arbitrary spacetime-dependent Lorentz transformation is not automatically the Jacobian of a coordinate transformation. If derivatives along a noncoordinate frame $e_a$ are later introduced, the curvature operator is

$$[D_{e_a},D_{e_b}]-D_{[e_a,e_b]},$$

so a raw directional commutator also includes frame noncommutativity. The present chapter's coordinate-index formulas avoid that extra term.

## 2. Two-probe algebra

Use the chapter 1 relative complex-vector representation and its positive Hermitian norm. For

$$L(k)=(k\times z_1,k\times z_2),\quad a=\|z_1\|^2,\quad b=\|z_2\|^2,\quad d=z_1^\dagger z_2,$$

direct contraction of the Levi-Civita symbols gives

$$L^\dagger L=(a+b)I-z_1z_1^\dagger-z_2z_2^\dagger.$$

The complex conjugations in this formula are essential. Its eigenvalues are

$$\frac{a+b-\sqrt{(a-b)^2+4|d|^2}}2,\quad
\frac{a+b+\sqrt{(a-b)^2+4|d|^2}}2,\quad a+b.$$

The geometric commutator corresponds to $2i\,k\times z_j$, so the actual squared commutator spectrum is four times this spectrum. Chapter 5 includes this factor correctly. For nonzero $F$, the equation $[K,F]=0$ has the two-real-dimensional solution space $\operatorname{span}_{\mathbb R}(F,IF)$. Two probes outside the same complex line therefore make the combined map injective, including for null probes.

There is also an explicit inverse when the map is injective. If $y_j=k\times z_j$, then

$$k=\left[(a+b)I-z_1z_1^\dagger-z_2z_2^\dagger\right]^{-1}
\left(\overline z_1\times y_1+\overline z_2\times y_2\right).$$

This follows from $L^\dagger(y_1,y_2)=\sum_j\overline z_j\times y_j$ and displays exactly which data are assumed known.

## 3. What is, and is not, reconstructed

The result is conditional reconstruction of one curvature bivector $K_{\mu\nu}$ from two known bivectors and their complete responses $[D_\mu,D_\nu]F_j$ for a specified oriented area pair. Maxwell evolution does not automatically provide those responses: it constrains exterior and contracted derivatives, and forming the uncontracted covariant derivatives requires a connection or independently calibrated transport.

A practical interpretation would require the full bivector responses, known local frames, specified loops and areas, and an account of amplitude and polarization transport. Intensity alone is insufficient. Recovering the curvature for all area inputs is also a different task from recovering one $K_{\mu\nu}$. An independent metric-reconstruction theorem does not follow from this algebraic injectivity statement.

In particular, the result does not remove the conformal ambiguity of classical Maxwell propagation. In four dimensions the Hodge star on two-forms is unchanged by $\widetilde g=\Omega^2g$, even though the Levi-Civita connection and curvature generally change. Thus the same covariant field two-forms may solve Maxwell's equations in both geometries while their full geometric transport responses differ. The latter are extra data.

When comparing conformal geometries, keep the covariant two-form distinct from its observer components. For corresponding rescaled orthonormal frames, the same two-form has electric and magnetic components scaled by $\Omega^{-2}$. The existing chapter's conditioning claims are observer-dependent, as stated there.

## 4. Extension: how many radiation probes allow isotropic reconstruction?

Injectivity and uniform sensitivity are different requirements. Two independent probes suffice for the first. We can determine the minimum number of null probes for the second without solving another differential equation.

Let each nonzero null probe have direction $n_j$, with $\|n_j\|=1$, and Hermitian strength $a_j=\|z_j\|^2>0$. At a point it can be written

$$z_j=E_j+i\,n_j\times E_j,\qquad n_j\cdot E_j=0,\qquad a_j=2\|E_j\|^2.$$

With $[n]_\times v=n\times v$, multiplication gives

$$\boxed{z_jz_j^\dagger=\frac{a_j}{2}
\left(I-n_jn_j^{\mathsf T}+i[n_j]_\times\right).}$$

For example, $n=\hat z$, $E=\sqrt{a/2}\,\hat x$ gives the upper-left block $\frac a2\left(\begin{smallmatrix}1&-i\\i&1\end{smallmatrix}\right)$, fixing the sign. The expression is independent of the probe's duality phase.

For $N$ probes define $S=\sum_j a_j$ and

$$L(k)=(k\times z_1,\ldots,k\times z_N).$$

Then

$$L^\dagger L=SI-\sum_j z_jz_j^\dagger,\qquad
\operatorname{tr}(L^\dagger L)=2S.$$

Consequently all singular values are equal precisely when $L^\dagger L=(2S/3)I$. Separating the real symmetric and imaginary antisymmetric parts of the projector identity yields the necessary and sufficient conditions

$$\boxed{\sum_j a_jn_j=0,\qquad
\sum_j a_jn_jn_j^{\mathsf T}=\frac S3 I.}$$

After normalization of the positive weights these are the first- and second-moment conditions of a weighted spherical 2-design: zero directional mean and isotropic directional covariance.

### Four attain the bound

Take equal strengths $a$ and directions

$$n_1=\frac{(1,1,1)}{\sqrt3},\quad
n_2=\frac{(1,-1,-1)}{\sqrt3},\quad
n_3=\frac{(-1,1,-1)}{\sqrt3},\quad
n_4=\frac{(-1,-1,1)}{\sqrt3}.$$

Their sum vanishes and $\sum_jn_jn_j^{\mathsf T}=\frac43I$. Hence

$$\boxed{L^\dagger L=\frac{8a}{3}I,\qquad\kappa(L)=1.}$$

The actual commutator Gram matrix is $(32a/3)I$. This is optimum at fixed total strength $S=4a$: the smallest eigenvalue of any positive three-dimensional matrix with trace $2S$ is at most $2S/3$, and this configuration attains equality.

### Three cannot attain it, even with unequal positive strengths

Suppose $N\leq3$ and the first moment vanishes. The nonzero coefficient vector $(a_1,\ldots,a_N)$ then gives a linear dependence among the $n_j$. Their span has dimension at most $N-1\leq2$, so $\sum_j a_jn_jn_j^{\mathsf T}$ has rank at most two. It cannot equal $(S/3)I$, which has rank three. Therefore **four is the exact minimum number of positive-strength null probes for isotropic ideal reconstruction**. This does not contradict the two-probe minimum for injectivity.

These are pointwise statements about ideal bivectors and a positive observer norm. They do not imply that four ordinary light beams directly measure spacetime curvature or prescribe a globally realizable sensing geometry.

## 5. Reproducible checks and evidence

The separate calculation used NumPy `default_rng(20261213)` and 500 independent pairs of complex three-vectors with normal real and imaginary components. It constructed each column of $L$ directly as the stacked cross products of a Cartesian basis vector with the probes. It compared both the full Gram matrix and its eigenspectrum to the formulas above. The maximum discrepancy normalized by $a+b$ was **1.0680128016601864e-15**. This is an independent implementation check within a model-assisted review, not independent human validation or a proof.

The companion [check_probe_design.py](check_probe_design.py) reproduces that check and constructs four explicit null vectors for the tetrahedral directions. It checks nullity, first and second directional moments, the projector identity, and the resulting Gram matrix. The analytic rank argument, rather than the numerical test, establishes minimality.

## 6. Primary references and priority status

- A. Lasenby, C. Doran and S. Gull, [*Gravity, Gauge Theories and Geometric Algebra*](https://arxiv.org/abs/gr-qc/0405033), *Philosophical Transactions of the Royal Society A* **356** (1998), 487–582; [DOI 10.1098/rsta.1998.0178](https://doi.org/10.1098/rsta.1998.0178). Primary PDF inspected for the connection and curvature framework.
- J. Côté, V. Faraoni and A. Giusti, [*Revisiting the conformal invariance of Maxwell's equations in curved spacetime*](https://arxiv.org/abs/1905.09968), *General Relativity and Gravitation* **51** (2019), article 117; [DOI 10.1007/s10714-019-2599-x](https://doi.org/10.1007/s10714-019-2599-x). Primary PDF inspected, especially the field and current conformal weights in equations (20)–(23).
- P. Delsarte, J. M. Goethals and J. J. Seidel, [*Spherical codes and designs*](https://doi.org/10.1007/BF03187604), *Geometriae Dedicata* **6** (1977), 363–388. The original paper's section 5 was inspected. Its rotational moment characterization supplies the standard spherical-design context for the conditions above; the present note supplies the weighted proof needed here.

The spherical-design and tetrahedral geometry is established mathematics. The connection to this particular commutator-response model is a derived presentation, with no originality claim. A targeted search also located *Spin-coherent quantum designs*, arXiv:2608.11310, as a directly related lead; its primary abstract was retrieved but the primary full text was unavailable during this audit, so no detailed theorem from it is relied upon here.
