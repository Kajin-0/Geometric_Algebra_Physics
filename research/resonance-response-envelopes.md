# Predict response without deciding how many resonances exist

**Checkpoint 11; 2026-12-13.** An explicit Maxwell–Lorentz specialization
of classical positive-moment and Gaussian quadrature bounds. These methods
have direct prior art [1]; no originality claim is made for the quadrature
mechanism. Exact identities and examples are checked in
[check_resonance_envelopes.py](check_resonance_envelopes.py).

## 1. Which physical quantity can finite moments bound?

Consider the scalar, nongyroscopic, common-damping polarization family of
the preceding chapter. Normalize strengths by the known instantaneous
background and write

$$d\mu(a)=\sum_j\beta_j\delta_{a_j},\qquad
\beta_j=b_j/\varepsilon_\infty>0,\qquad a_j>0.$$

The arguments below also allow positive measures with the indicated finite
moments, without assuming a finite resonance count. Let

$$m_k=\int a^k\,d\mu(a),\qquad
F(x)=\int\frac{d\mu(a)}{x+a},\qquad x>0.\tag{1}$$

For real Laplace variable \(s>0\), the physical susceptibility divided by
\(\varepsilon_\infty\) is \(F(s^2+\gamma s)\). The normalized electric
step response satisfies

$$\widehat e(s)=\frac1{s[1+F(s^2+\gamma s)]}.\tag{2}$$

Here \(e\) is the zero-state response to a unit displacement step, or the
increment produced by that step after subtracting the undriven continuation
with the same initial state. Formula (2) is not the Laplace transform of a
raw arbitrary-state trace. In contrast, the regular derivative jumps used
to infer \(m_k\) cancel an arbitrary pre-existing state locally.

Assume a known stiffness floor \(a\ge L\ge0\). A strictly positive floor
is extra material information. With no such information use \(L=0\) for
the closure of the positive-stiffness class.

## 2. Can a polynomial give a rigorous susceptibility lower bound?

For every real polynomial \(p\),

$$\frac1{x+a}-\left[2p(a)-(x+a)p(a)^2\right]
=\frac{[1-(x+a)p(a)]^2}{x+a}\ge0.\tag{3}$$

This elementary completed square is a physical prediction certificate.
Its polynomial part can be integrated using finitely many measured moments.
Let \(p(a)=\sum_{j=0}^{r-1}c_ja^j\), and define

$$H_r=(m_{i+j})_{i,j=0}^{r-1},\qquad
K_r=(m_{i+j+1})_{i,j=0}^{r-1},\qquad
v_r=(m_0,\ldots,m_{r-1})^T.$$

When \(H_r\) is positive definite, \(xH_r+K_r\) is positive definite.
Maximizing the integrated right side of (3) over \(c\) gives

$$\boxed{F(x)\ge L_r(x):=
v_r^T(xH_r+K_r)^{-1}v_r.}\tag{4}$$

Only \(m_0,\ldots,m_{2r-1}\) enter. The extremizing coefficients are
\(c=(xH_r+K_r)^{-1}v_r\). This is an orthogonal projection in the
weighted inner product \(\int(x+a)pq\,d\mu\).

The bound is the Stieltjes transform of the positive \(r\)-node Gaussian
quadrature measure. It is sharp among measures with those moments: that
quadrature measure matches all moments through degree \(2r-1\) and
attains (4). One way to see the equality is to interpolate
\(1/(x+a)\) at the Gaussian nodes by a polynomial of degree \(r-1\).
The normal equations in (4) hold because quadrature integrates their
polynomials, of degree at most \(2r-1\), exactly.

As \(r\) grows, the polynomial subspaces are nested, so \(L_r\) increases
whenever the required moments are available. If the measure already has
at most \(r\) support points, the reduced reconstruction is exact. At a
singular moment matrix, use its actual support rank instead of an ordinary
inverse of the singular matrix.

## 3. How does a known stiffness floor give an upper bound?

The positive shifted measure

$$d\nu(a)=(a-L)d\mu(a),\qquad
n_k=m_{k+1}-Lm_k$$

satisfies the exact identity

$$F(x)=\frac{m_0-F_\nu(x)}{x+L}.$$

Apply the lower-bound construction (4) to \(\nu\). With its moment
matrices \(H_r^\nu,K_r^\nu\) and vector \(v_r^\nu\),

$$\boxed{F(x)\le U_r(x):=
\frac{m_0-(v_r^\nu)^T(xH_r^\nu+K_r^\nu)^{-1}v_r^\nu}{x+L}.}
\tag{5}$$

This uses moments through \(m_{2r}\). The bounds enclose the response:

$$L_r(x)\le F(x)\le U_r(x).\tag{6}$$

More moments increase the lower bound and decrease the upper bound. This
is the classical Gaussian / lower-endpoint Gauss–Radau construction [1].

For completeness, the upper extremizer is constructive. Take the positive
\(r\)-node Gaussian measure of \(\nu\), with nodes \(t_i>L\) and
weights \(w_i\). Give \(\mu\) weights \(w_i/(t_i-L)\) at those nodes
and the remaining mass at \(L\). The remaining mass is nonnegative:
the Gaussian lower bound applied to \(1/(a-L)\), by a limit from
positive shifts, gives \(\sum_i w_i/(t_i-L)\le m_0\).
Polynomial division of \(a^k-L^k\) by \(a-L\) proves that this measure
matches \(m_0,\ldots,m_{2r}\) and attains (5).

If the shifted measure is rank deficient, reduce its quadrature order; if
it vanishes, all mass is at \(L\) and the response is known. At \(L=0\),
the upper extremizer can contain a zero-stiffness oscillator. It belongs
to the nonnegative closure; within a strictly positive class the same
formula remains an upper bound and may be a supremum rather than an
attained maximum. No claim of a positive stiffness floor follows from
passivity alone.

The data budgets differ: (4) is sharp for moments through degree \(2r-1\),
while (5) is sharp for moments through degree \(2r\). We do not claim
that (4) is always the attained lower extremum when the additional moment
\(m_{2r}\) and further support information are also fixed.

## 4. What can mean and variance alone predict?

Put \(\beta=m_0\), \(\bar a=m_1/\beta\),
\(\mathcal V=m_2/\beta-\bar a^2\), and \(d=\bar a-L>0\).
The first pair of bounds is

$$\boxed{
\frac{\beta}{x+\bar a}
\le F(x)\le
\frac{\beta}{x+L}
\left[1-\frac{d^2}{d(x+\bar a)+\mathcal V}\right].
}\tag{7}$$

The gap has the explicit form

$$U_1-L_1=
\frac{\beta\mathcal V d}
{(x+L)(x+\bar a)[d(x+\bar a)+\mathcal V]}.\tag{8}$$

It vanishes when all resonances coincide. For positive variance the upper
extremizer has two stiffnesses

$$L,\qquad \bar a+\mathcal V/d,$$

with normalized weights
\(\mathcal V/(d^2+\mathcal V)\) and
\(d^2/(d^2+\mathcal V)\). If \(\bar a=L\), positivity forces a single
support point, which is handled directly.

For \(\beta=1,\bar a=5,\mathcal V=16\) and \(x=1\), no positive
floor gives \(1/6\le F(1)\le21/46\). Knowing \(a\ge1\) improves the
upper bound to \(3/10\), attained by equal strengths at stiffnesses
\(1,9\). The floor supplies information that the moments do not contain.

For a three-resonance example, take nodes \(2,5,11\), weights
\(1/6,1/3,1/2\), and floor \(L=1\). At \(x=3\),

| Order | Lower bound | Exact response | Upper bound |
|---|---:|---:|---:|
| 1 | \(2/21\) | \(31/280\) | \(157/1304\) |
| 2 | \(1021/9316\) | \(31/280\) | \(3521/31685\) |

The interval narrows without assuming that the physical resonance count is
one or two.

## 5. How do these inequalities constrain an electric-field measurement?

For \(s>0\), set \(x=s^2+\gamma s\). Equation (2) gives

$$\boxed{
\frac1{s[1+U_r(x)]}\le\widehat e(s)
\le\frac1{s[1+L_r(x)]}.
}\tag{9}$$

These are bounds on a Laplace-weighted field integral. They are not
pointwise time-domain bounds or inequalities for real-frequency complex
susceptibility. A time-domain approximation theorem requires the separate
[resolution argument](resonance-resolution-and-noise.md).

## 6. Can the certificates survive noisy moments?

Suppose validated intervals \(|m_k-\widehat m_k|\le\epsilon_k\) are
available, in fixed physical/reference units. The interval conversion
from raw derivative or source errors is a separate calibration problem.
Ordinary inversion of a noisy Hankel matrix need not preserve positivity.
Instead retain the pointwise square certificate.

For any chosen real polynomial \(p\) of degree at most \(r-1\), define

$$\ell_p(a)=2p(a)-(x+a)p(a)^2=\sum_k\ell_k a^k,$$
$$u_p(a)=\frac{1-(a-L)\ell_p(a)}{x+L}=\sum_k u_k a^k.$$

On the stipulated support,

$$\ell_p(a)\le\frac1{x+a}\le u_p(a).$$

The lower inequality follows from (3). The upper error is

$$u_p(a)-\frac1{x+a}
=\frac{(a-L)[1-(x+a)p(a)]^2}{(x+L)(x+a)}\ge0.$$

Therefore the computable noisy-data certificates are

$$\boxed{
F(x)\ge\sum_k\ell_k\widehat m_k-\sum_k|\ell_k|\epsilon_k,
}\tag{10}$$
$$\boxed{
F(x)\le\sum_k u_k\widehat m_k+\sum_k|u_k|\epsilon_k.
}\tag{11}$$

Choose separate polynomials for the two sides; exact-data optimizers recover
(4)–(5). Polynomials selected using noisy estimates remain valid because
the square inequalities hold for every real polynomial. The lower bound
can be clipped at zero. The certificates expose uncertainty directly and
do not require declaring a small moment eigenvalue to be exactly zero.

## 7. Can early-time mean and variance bound the static susceptibility?

Without a positive stiffness floor, they cannot give a finite upper bound
when \(\mathcal V>0\). Fix \(\beta,\bar a,\mathcal V\), and choose any
\(0<t<\bar a\). Place normalized weights

$$w_t=\frac{\mathcal V}{\mathcal V+(\bar a-t)^2},\qquad 1-w_t$$

at stiffnesses

$$t,\qquad z_t=\bar a+\frac{\mathcal V}{\bar a-t}.$$

These are strictly positive resonances with exactly the same total strength,
mean and variance for every \(t\). Yet

$$F_t(0)=\beta\left(\frac{w_t}{t}+\frac{1-w_t}{z_t}\right)
\longrightarrow\infty\qquad(t\downarrow0).\tag{12}$$

They therefore have the same impulse jumps through order six (and the
next odd consistency jump) while their static susceptibility is unbounded.
Every member is a passive common-damping model. The softening restoring
force explains the divergence. If \(\mathcal V=0\), the unique single
resonance instead fixes the static response.

## Primary precedent and interpretation

1. G. H. Golub and G. Meurant, *Matrices, moments and quadrature*,
   original report / 1994 publication. [Author-hosted paper](https://www.gerard-meurant.fr/mmq_1993.pdf).
   Section 3, Theorems 3.1–3.2, gives Gaussian lower and endpoint-Radau upper
   bounds from quadrature remainder signs; Theorem 3.4 connects quadrature
   with the Jacobi-matrix response. The formulas here express those known
   mechanisms through Maxwell–Lorentz impulse moments and give explicit
   square certificates for deterministic moment errors.

Finite data can constrain an observable response without uniquely fixing
microscopic resonance count. A positive measure and a stated support floor
turn incomplete knowledge into a quantitative interval. The range of
possible static response also shows exactly which missing prior matters.
