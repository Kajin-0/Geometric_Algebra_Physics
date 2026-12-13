# Can a material hide from spatial measurements and still propagate stably?

**Checkpoint 9; 2026-12-13.** This note gives a bounded consequence of the
spatial constitutive kernel. The scalar and electric-skew subfamilies have
direct propagation precedents [1, 2]; no priority claim is made for the combined
classification or its interpretation as an inverse-problem corollary.
[The verification script](check_vacuum_spatial_hyperbolicity.py) checks the
wave pencil, constraints, characteristic polynomial, exceptional roots and
growth rates.

## 1. A physical consistency condition can remove a data ambiguity

Suppose all closed spatial nodal first-jet measurements agree with normalized
vacuum. The most general real constitutive operator consistent with those
measurements is

\[
K=S+\alpha I_6+
\begin{pmatrix}rI_3&0\\[\ell]_\times&-rI_3\end{pmatrix},
\qquad
S=\begin{pmatrix}0&I_3\\-I_3&0\end{pmatrix}.
\tag{1}
\]

The scalar \(\alpha\) is the invisible identity or axion shift. The four real
parameters \(r,\ell\) are invisible skewon directions. The question is whether
the latter can survive the weak requirement that high-frequency wave
frequencies be real.

**Theorem.** Within the real instantaneous constitutive family (1), frozen
source-free Maxwell evolution is weakly hyperbolic relative to the stated
observer's time foliation only if

\[
\boxed{r=0,\qquad \ell=0.}
\tag{2}
\]

Conversely, these values give the vacuum principal part and are symmetric
hyperbolic. Thus the four-dimensional data ambiguity disappears if one adds
this Cauchy-evolution consistency requirement. The scalar identity remains.

The theorem concerns this particular equivalence class around vacuum. It does
not assert that every skewon in an arbitrary constitutive law destroys
hyperbolicity. The chosen time foliation matters.

## 2. The source-free evolution equations

Continue to use \(x^0=\tau=ct\), \(f=(e,b)\), \(b=-c\mathbf B\), and the
fixed two-form conventions. For constant coefficients, \(d(\alpha F)=0\)
whenever \(dF=0\), so \(\alpha\) drops out exactly.

Writing \(L=[\ell]_\times\), the equations reduce to

\[
\partial_\tau b=\nabla\times e,\qquad
(I-L)\partial_\tau e=-\nabla\times b-2r\nabla\times e,
\tag{3}
\]

with constraints

\[
\nabla\cdot b=0,\qquad
\nabla\cdot[(-I+L)e-rb]=0.
\tag{4}
\]

The matrix \(I-L\) is always invertible for real \(\ell\):
\(\det(I-L)=1+|\ell|^2\). There is therefore a genuine first-order evolution
system; its instability is not a failure to solve for time derivatives.

For varying coefficients, (3) is the frozen principal part at the event.
Coefficient gradients, including an axion gradient, are lower-order terms and
do not change its characteristic roots. The result is then a necessary
pointwise condition for the usual hyperbolic evolution framework.

## 3. One propagation direction proves the obstruction

If \(\ell\ne0\), choose a unit vector \(n\) parallel to it and write
\(\ell=h n\). If \(\ell=0\), choose any \(n\) and set \(h=0\). Analyze a real
nonzero spatial wave number \(k>0\) with plane-wave factor

\[
\exp[i(k n\cdot x-\omega\tau)].
\tag{5}
\]

The divergence constraints give \(n\cdot e=n\cdot b=0\). Indeed the
contribution \(n\cdot Le\) vanishes and the \(b\) term is already zero.
Thus the physical constrained mode space is four-dimensional.

On its transverse two-dimensional electric plane, let
\[
Jw=n\times w,\qquad J^2=-I.
\]
For \(\omega\ne0\), closure gives
\[
b=-\frac{k}{\omega}Je.
\]
Substitution into the sourced equation gives the wave pencil

\[
\boxed{
\left[(\omega^2-k^2)I-(h\omega^2+2rk\omega)J\right]e=0.
}
\tag{6}
\]

Since \(J^2=-I\), its determinant is

\[
\boxed{
(\omega^2-k^2)^2+(h\omega^2+2rk\omega)^2=0.
}
\tag{7}
\]

There is no lost zero-frequency mode. At \(\omega=0\), closure requires
\(Je=0\); together with transversality this gives \(e=0\). The other equation
then gives \(Jb=0\), hence \(b=0\).

Equivalently, set \(z=\omega/k\) and
\(R=(I-hJ)^{-1}\). The real constrained evolution symbol is

\[
\mathcal V=
\begin{pmatrix}
2rRJ&RJ\\-J&0
\end{pmatrix}.
\tag{8}
\]

Its monic characteristic polynomial is

\[
\boxed{
\det(zI_4-\mathcal V)
=\frac{(z^2-1)^2+(hz^2+2rz)^2}{1+h^2}.
}
\tag{9}
\]

This direct four-dimensional symbol calculation confirms that all roots of
(7) are physical constrained eigenfrequencies. The six-dimensional evolution
symbol adds two zero roots associated with longitudinal constraint-violating
directions; they do not remove the transverse instability.

## 4. Classification of all real roots

For real \(z\), the numerator of (9) is a sum of nonnegative squares. A real
root must satisfy both

\[
z^2=1,\qquad hz^2+2rz=0.
\tag{10}
\]

Therefore \(z=+1\) is a root only if \(h=-2r\), while \(z=-1\) is a root
only if \(h=2r\). Both can occur only when \(h=r=0\).

The complete classification is:

| Parameters | Real transverse phase velocities | Other roots |
|---|---|---|
| \(h=r=0\) | \(+1,-1\), each double | None |
| \(h=2r\ne0\) | \(-1\), double | \((1\pm ih)/(1+h^2)\) |
| \(h=-2r\ne0\) | \(+1\), double | \((-1\pm ih)/(1+h^2)\) |
| Otherwise, with \((h,r)\ne(0,0)\) | None | Four nonreal roots, counting multiplicity |

For example, at \(h=2r\),

\[
(z^2-1)^2+(hz^2+2rz)^2
=(z+1)^2[(z-1)^2+h^2z^2].
\tag{11}
\]

At either nonzero exceptional line the real root has multiplicity exactly
two: at a real root the second derivative of the sum of squares is
\(2(2z)^2+2(2hz+2r)^2>0\).

Thus every nonzero hidden perturbation has at least one complex-conjugate
pair of phase velocities in this direction. A real principal symbol with
nonreal characteristic speeds fails even the real-root requirement of weak
hyperbolicity. No appeal to passivity is needed for this conclusion.

## 5. The growing mode has an explicit rate

The quartic factors into two complex-conjugate quadratics:

\[
[(1-ih)z^2-2irz-1]
[(1+ih)z^2+2irz-1].
\tag{12}
\]

Let
\[
w=\sqrt{1-r^2-ih}=a+ib.
\]
Either choice of square-root branch gives the same unordered roots:

\[
z_\pm=\frac{ir\pm w}{1-ih},
\qquad \overline{z_\pm}.
\tag{13}
\]

The largest positive imaginary part is exactly

\[
\boxed{
\Gamma(r,h)=
\frac{|r|+|b+ha|}{1+h^2}.
}
\tag{14}
\]

For nonzero \((r,h)\), \(\Gamma>0\). If \(r\ne0\), this is immediate from
the numerator. If \(r=0,h\ne0\), the formula below makes positivity explicit.
The growing plane mode has amplitude

\[
\boxed{\exp[k\,\Gamma(r,h)\,\tau].}
\tag{15}
\]

The dimensional physical-time rate is \(ck\Gamma\).

Useful special cases are

\[
\boxed{
\Gamma(r,0)=
\begin{cases}
|r|,&|r|\le1,\\
|r|+\sqrt{r^2-1},&|r|>1,
\end{cases}
}
\tag{16}
\]

and

\[
\boxed{
\Gamma(0,h)=
\sqrt{\frac{\sqrt{1+h^2}-1}{2(1+h^2)}}.
}
\tag{17}
\]

On either exceptional line \(h=\pm2r\ne0\),
\(\Gamma=|h|/(1+h^2)\). For small parameters,
\(\Gamma=|r|+\tfrac12|h|+O((|r|+|h|)^3)\).

This is an ultraviolet instability of the instantaneous local model.
For any fixed \(\tau>0\), the growth factor is unbounded as \(k\to\infty\).
It dominates every fixed power of \(k\), so allowing a finite loss of
Sobolev derivatives does not produce a continuous solution estimate.
One can see this directly on a periodic domain aligned with \(n\), using
arbitrarily large integer wave numbers and their transverse eigenvectors.
Taking real parts produces real fields with the same exponential growth.

A finite wave-number cutoff or a dispersive material model is a different
evolution problem. The passive memory example in the physical-scope note
therefore does not contradict this result.

## 6. Exact solutions do not establish stable evolution

The affine fields used by the temporal reconstruction and Cauchy-control
notes remain exact solutions in their declared models. An unstable evolution
equation can have special exact solutions. The present calculation shows why
their existence alone cannot establish robustness against arbitrarily short
wavelength perturbations.

This also clarifies how to interpret the controlled near-vacuum experiment.
Its algebraic guarantee is an informative temporal jet, conditional on the
specified local solution and preparation. A physical medium additionally
needs a valid dynamical model over the excited bandwidth. Within the exact
vacuum spatial-data equivalence class, real instantaneous hidden parameters
cannot satisfy the weakly hyperbolic model assumption at all.

The inverse-problem consequence is therefore precise:

\[
\boxed{
\begin{gathered}
\text{all spatial nodal data equal normalized vacuum}\\
+\ \text{real local instantaneous law}\\
+\ \text{weak hyperbolicity in the measured time foliation}\\
\Longrightarrow\quad K=S+\alpha I.
\end{gathered}
}
\tag{18}
\]

This recovers the response modulo its scalar identity by combining
measurements with a physical consistency condition. It does not manufacture
four extra measured equations. A different constitutive prior, such as
temporal memory, changes the conclusion.

## 7. Prior art and exact checks

The scalar subfamily is directly represented in Perlick's analysis of
biisotropic media [1, Section XIV A, equations (103)–(104)]. His constitutive
matrix maps \((D,B)\) to \((E,H)\). For the present \(h=0,\alpha=0\) law,
its scalar blocks are
\[
\kappa=1,\quad \chi=r,\quad \gamma=-r,\quad \nu=1-r^2.
\]
Thus \(\kappa\nu-\chi\gamma=1\) and \(\chi-\gamma=2r\); his quartic becomes
(7) at \(h=0\), and his hyperbolicity condition forces \(r=0\).

Obukhov and Hehl [2, equations (53)–(54)] also give the scalar constitutive
law with their isotropic skewon parameter \(S=r\). Their electric-Faraday
subfamily [equation (74)], restricted to wave vectors parallel to the skewon
vector and with normalized units, gives the \(r=0\) specialization
\((1+h^2)\omega^4-2k^2\omega^2+k^4=0\). These precedents establish that
the propagation obstruction is not a newly discovered effect.

The present note makes the combined four-parameter conclusion, its relation
to the spatial measurement kernel, and its instability rate explicit.
Priority for that organization or finite inverse-problem corollary is not
established.

The script checks (6) directly using the two-form source matrices, verifies
the constrained and full-symbol polynomials, confirms the exceptional
factorizations and multiplicities, and compares (14) with eigenvalues for
representative parameter values. The argument excluding all other real roots
is the exact sum-of-squares proof in Section 4, not a numerical scan.

### Primary sources

1. V. Perlick, [On the hyperbolicity of Maxwell's equations with a local
   constitutive law](https://arxiv.org/abs/1011.2536), *Journal of Mathematical
   Physics* **52**, 042903 (2011).
   [Full paper](https://arxiv.org/pdf/1011.2536).
2. Y. N. Obukhov and F. W. Hehl, [On possible skewon effects on light
   propagation](https://arxiv.org/abs/physics/0409155), *Physical Review D*
   **70**, 125015 (2004).
   [Full paper](https://arxiv.org/pdf/physics/0409155).
