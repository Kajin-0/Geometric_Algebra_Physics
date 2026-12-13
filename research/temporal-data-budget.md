# How much temporal information is necessary?

**Checkpoint 9; 2026-12-13.** Exact local first-derivative results for the
constitutive convention of chapters 7–8. These are data-model theorems, with
no claim of priority or of universal boundary controllability. The finite
certificates are reproduced by
[check_temporal_budget.py](check_temporal_budget.py).

## 1. Distinguish the number of experiments from their temporal content

Recovering an unrestricted local instantaneous constitutive response up to
its scalar identity requires at least nine real nodal profiles. Does every
profile need time derivatives? Conversely, if time resolution is available
for only one or two profiles, how many spatial profiles are necessary?

Write the field and constitutive response in the existing convention:

$$f=(e,b),\qquad K=\begin{pmatrix}A&B\\C&D\end{pmatrix},\qquad
b=-c\mathbf B,\quad x^0=ct.$$

At a full field node define

$$u=\partial_0e,\qquad v=\partial_0b,\qquad
\partial_i e=E_{:i},\qquad\partial_i b=M_{:i}.$$

Let

$$\mathcal C(X)=(X_{32}-X_{23},X_{13}-X_{31},X_{21}-X_{12}).$$

Closure and the sourced Maxwell equation give

$$v=\mathcal C(E),\qquad \operatorname{tr}M=0,$$

$$\boxed{
q=\operatorname{tr}(CE)+\operatorname{tr}(DM),\qquad
j=Cu+Dv-\mathcal C(AE+BM).
} \tag{1}$$

Here \((q,j)\) are the signed coefficients of the current three-form in
the fixed basis, not a newly assigned physical-current convention.
The node removes derivatives of \(K\); \(K\) need not be homogeneous.

A **spatial profile** has \(u=v=0\), and hence \(E=E^T\).
A **temporal profile** has at least one of \(u,v\) nonzero. These descriptions
refer to the measured jet at the event. They do not count the temporal
bandwidth of an instrument or the number of samples used to estimate a
derivative.

## 2. A sharp resource frontier

Let \(T\) be the permitted number of temporal profiles and \(N\) the total
number of real profiles. For the unrestricted 35-parameter quotient:

$$\boxed{
N_{\min}(T)=
\begin{cases}
\text{impossible},&T=0,\\
15,&T=1,\\
12,&T=2,\\
9,&T\geq3.
\end{cases}
} \tag{2}$$

The budget is “at most \(T\).” For \(T\geq3\) the same nine-profile design
with exactly three temporal profiles suffices.

### Lower bounds

Four real source outputs per profile give \(4N\geq35\), hence \(N\geq9\).
There is a stronger channel bound when temporal profiles are scarce.
Restrict attention to the 18-dimensional subspace

$$K=\begin{pmatrix}0&0\\C&D\end{pmatrix}.$$

This subspace has zero intersection with the scalar-identity kernel. Its
18 parameters must therefore be distinguished. Every profile supplies one
charge equation on them. Only the \(T\) temporal profiles supply current
equations on them, at most three each. Consequently

$$\boxed{N+3T\geq18.} \tag{3}$$

Together these imply \(N\geq\max(9,18-3T)\). When \(T=0\), even infinitely
many spatial profiles leave the five-dimensional kernel

$$K=\begin{pmatrix}aI&0\\L&dI\end{pmatrix},\qquad L^T=-L,$$

so the complete 35-parameter quotient cannot be recovered.

### Explicit attainments

Let \(U_{ij}\) denote elementary \(3\times3\) matrices and \(n_i\) the
three coordinate unit vectors. Begin with the following six spatial profiles:

| Profile | \(E\) | \(M\) |
|---:|---|---|
| 1 | \(U_{11}\) | \(U_{12}\) |
| 2 | \(U_{12}+U_{21}\) | \(U_{13}\) |
| 3 | \(U_{13}+U_{31}\) | \(U_{21}\) |
| 4 | \(U_{22}\) | \(U_{23}\) |
| 5 | \(U_{23}+U_{32}\) | \(U_{31}\) |
| 6 | \(U_{33}\) | \(U_{32}\) |

Each has \(u=v=0\). Introduce three temporal profiles

$$\mathcal T_i:\quad u=2n_i,\quad v=2n_i,\quad
E=[n_i]_\times,\quad M=0,\qquad i=1,2,3. \tag{4}$$

They are closed because \(\mathcal C([n_i]_\times)=2n_i\). Their linear
fields are \(e=2x^0n_i+n_i\times x,\ b=2x^0n_i\).

* For \(T=3\), use the six spatial profiles and all three \(\mathcal T_i\).
* For \(T=2\), use the six spatial profiles, \(\mathcal T_1,\mathcal T_2\),
  and four additional spatial profiles:
  \((E,M)=(U_{11},0),(U_{22},0),(U_{33},0),(0,U_{11}-U_{33})\).
* For \(T=1\), use the six spatial profiles and \(\mathcal T_1\), then
  append the six pure electric symmetric-basis profiles \((E,0)\) and
  \((0,U_{11}-U_{33}),(0,U_{22}-U_{33})\).

All three designs have exact rank 35. The last design's fourteen spatial
profiles span the entire fourteen-dimensional closed spatial-jet space.
The explicit \(35\times35\) minors and row selections are in the script:

| Spatial profiles | Temporal profiles | Total | Integer minor | Smallest positive singular value | Quotient condition number |
|---:|---:|---:|---:|---:|---:|
| 14 | 1 | 15 | 16 | 0.3355295052 | 10.3796506832 |
| 10 | 2 | 12 | 64 | 0.1351213261 | 25.9145567087 |
| 6 | 3 | 9 | 3072 | 0.2817028737 | 12.5311456175 |

These singular values use the full Frobenius norm of \(K\), the Euclidean
source norm, and the displayed unweighted amplitudes. They certify these
particular finite designs; they are not optimality claims about noise,
energy, bandwidth, or acquisition time. The exact count theorem does not
assert monotone conditioning as temporal profiles are added.

The six common spatial profiles have rank 17 on the upper blocks \((A,B)\);
their one-dimensional upper-block kernel is \(A=aI,B=0\). Their charge rows
probe the lower blocks. This makes the channel lower bound constructive:
time derivatives move lower-block information into the three current outputs.

## 3. Why a single frequency does not always supply that resource

A real instantaneous node and a full complex phasor node are different.
For a real instantaneous law, one monochromatic field can cross zero with
nonzero temporal derivative; the temporal reconstruction applies. The
[temporal-skewon note](temporal-skewon-tomography.md) gives an example.

For a stationary **complex frequency-domain response** \(K_\nu(x)\),
however, both its value and its spatial derivatives can be complex. Write

$$\widehat J=
\sum_i W_iK_\nu\partial_i\widehat f
-i\nu W_0K_\nu\widehat f+B_\nu\widehat f,\qquad
B_\nu=\sum_iW_i(\partial_iK_\nu), \tag{5}$$

where \(W_\mu\) represents \(dx^\mu\wedge\), and \(\nu=\omega/c\).
The field obeys

$$\sum_iW_i\partial_i\widehat f-i\nu W_0\widehat f=0.$$

Suppose only local source values, field values and first derivatives are
measured; no independent material-gradient information is supplied.

**Single-frequency first-jet obstruction.** In this unrestricted complex
model, no number of such local experiments can identify more than the
31-complex-dimensional constitutive quotient already accessible to spatial nodal
data. Allowing nonzero field values does not remove the extra ambiguity.

### Exact nuisance transformation

For the four spatially invisible skewon directions write, allowing \(r,\ell\)
to be complex in this frequency-domain section,

$$S(r,\ell)=
\begin{pmatrix}rI&0\\[\ell]_\times&-rI\end{pmatrix}.$$

On any closed phasor jet, its source contribution is

$$T_\nu(r,\ell)\widehat f,\qquad
T_\nu(r,\ell)=
\begin{pmatrix}
0&i\nu\ell^T\\
-i\nu[\ell]_\times&2i\nu rI
\end{pmatrix}. \tag{6}$$

This follows from \(u=-i\nu e,\ v=-i\nu b\) in
\(q=-\ell\cdot v,\ j=\ell\times u-2rv\).
Therefore every local experiment is invariant under

$$\boxed{
K_\nu\mapsto K_\nu+S(r,\ell),\qquad
B_\nu\mapsto B_\nu-T_\nu(r,\ell).
} \tag{7}$$

The scalar identity is independently invisible by field closure.

Every \(4\times6\) matrix \(B_\nu\) can be realized by spatial coefficient
derivatives at a point. This is not an artificially enlarged nuisance
space. To see it explicitly, let the rows of an arbitrary target matrix
\(R\) be \(R_0,R_1,R_2,R_3\). Set all entries of \(X_1,X_2\) to zero except

$$
(X_1)_{3,:}=R_0,\quad
(X_1)_{2,:}=R_2,\quad
(X_1)_{1,:}=-R_3,\quad
(X_2)_{2,:}=-R_1,
$$

using zero-based two-form row indices. Direct multiplication gives
\(W_1X_1+W_2X_2=R\). Choosing
\(\partial_1K_\nu=X_1,\partial_2K_\nu=X_2,\partial_3K_\nu=0\)
realizes the desired value. Smooth local coefficient functions can have
these prescribed values and first derivatives.

This is a **pointwise** identifiability obstruction. It does not assert a
global material transformation preserving complete boundary data,
neighboring measurements, known constitutive symmetry, a fixed parametric
dispersion model, or independently measured gradients.

### Why this does not contradict the instantaneous theorem

If \(K\) and its derivatives are known real, \(B\) must also be real.
For real \(r,\ell\), the compensator in (6) is purely imaginary and cannot
be absorbed into a real \(B\). Taking the real source at a real field zero
removes the real coefficient-gradient term exactly.

The obstruction in (7) concerns complex frequency-domain coefficients with
unrestricted complex spatial derivatives. A passive material with temporal
memory can belong to that broader setting; a zero of its instantaneous
field does not erase its past. Neither case should be silently substituted
for the other.

## 4. Interpretation and next question

The temporal resource is not merely “using a nonzero frequency.” It is
independent information about how the field changes, together with a
constitutive model that makes those changes informative about one common
material operator.

In a real instantaneous law, three temporal profiles allow the absolute
nine-profile minimum; one temporal profile suffices after fourteen spatial
profiles. In a general complex frequency-domain law with unknown gradients,
that same formal time derivative is tied to the field value and can be
confounded with coefficient variation.

The natural next problem is a specified passive memory model: which internal
state reset, additional excitation measurement, spatial information, or
frequency relation breaks that confounding? A finite answer requires stating
the memory class, rather than treating its parameters as arbitrary
independent matrices at every frequency.
