# How accurately can hidden resonances be resolved?

**Checkpoint 11; 2026-12-13.** Exact identifiability, finite-time
approximation, and noise stability are different questions. This note
treats positive scalar Lorentz resonances with common damping. Moment
inversion and Gaussian quadrature have established precedents; the explicit
Maxwell estimates below are derived here with publication priority
unverified. Checks are in [check_resonance_resolution.py](check_resonance_resolution.py).

## 1. What is measured, and which errors are controlled?

Use the uniform bulk-current Maxwell model

$$P_j''+\gamma P_j'+a_jP_j=b_jE,\quad
D=\varepsilon E+\sum_jP_j,\quad D'=-J_{\rm free},$$

with \(a_j,b_j,\varepsilon>0\) and common \(\gamma\geq0\). Work with one
spatial polarization; the same scalar transfer acts on every component, and
the field bounds also hold for Euclidean vector amplitudes. Define

$$\beta_j=b_j/\varepsilon,\quad \beta=\sum_j\beta_j,\quad
d\mu(a)=\sum_j\beta_j\delta_{a_j}(da),\quad m_k=\int a^k d\mu.$$

Repeated stiffnesses are combined. For zero initial state, the calibrated
displacement input \(u=D/\varepsilon\) has electric transfer

$$\frac{E(s)}{u(s)}=\frac1{1+F(s^2+\gamma s)},\qquad
F(x)=\int\frac{d\mu(a)}{x+a}.\tag{1}$$

The derivative jumps from the preceding chapter cancel arbitrary initial
memory. A complete future incremental trajectory is a different observable:
its unknown undriven continuation cannot be subtracted without additional
information. The finite-time bounds below therefore concern zero-state
responses, or driven-minus-undriven differences sharing the same initial
state. They do not bound outputs with arbitrary unmatched hidden states.
The noise impossibility results already hold with the favorable reset.

For field errors use \(\|\delta E\|_{L^\infty[0,T]}\), with input bound
\(|u(t)|\leq U\). A unit displacement step has \(u=1\) and initial
electric jump one. The moment-conditioning results below separately use
fixed reference units to remove dimensional ambiguity.

## 2. Why does resonance variance measure coupling into hidden directions?

Let \(q_j=P_j/\varepsilon\), \(y_j=q_j/\sqrt{\beta_j}\),
\(v_j=\sqrt{\beta_j}\), and \(n=v/\sqrt\beta\). Eliminating \(E\) gives

$$y''+\gamma y'+Ay=vu,\quad
A=\operatorname{diag}(a_j)+vv^T>0,\quad E=u-v^Ty.\tag{2}$$

The input and observed polarization use the same direction \(n\).
The orthogonal internal coordinates affect the field only through their
coupling to it. Put

$$\lambda=n^TAn=\bar a+\beta,\quad
\bar a=\sum_j(\beta_j/\beta)a_j,\quad c=An-\lambda n.$$

Then

$$\boxed{|c|^2=\operatorname{Var}_w(a)=|n\wedge An|^2.}\tag{3}$$

This wedge belongs to the Euclidean internal-coordinate space, not to
spacetime. It measures failure of the observable direction to remain
invariant under the stiffness operator. The sixth-jump variance is exactly
the squared coupling from that direction into hidden modes. If it vanishes,
all positively weighted stiffnesses coincide and the observable dynamics
close on one oscillator.

In a basis adapted to \(n\), write
\(A=\left(\begin{smallmatrix}\lambda&c^T\\c&B\end{smallmatrix}\right)\),
with \(B>0\). Let \(h_K\) be the impulse kernel of
\(z''+\gamma z'+Kz=f\), so \(h_K(0)=0,h_K'(0)=I\).
The energy identity implies

$$\|h_K(t)\|_2\leq t\qquad(t\geq0,\ K>0,\ \gamma\geq0).\tag{4}$$

Indeed, a homogeneous solution with initial velocity \(w\) has
\(|z'(t)|\leq|w|\), hence \(|z(t)|\leq t|w|\).
The Schur resolvent identity, or two Duhamel substitutions, gives

$$h_{A,nn}-h_\lambda
=h_\lambda*(c^Th_Bc)*h_{A,nn},$$

where \(*\) is causal convolution. Bounding each factor by \(t\) and
using \((t*t*t)(t)=t^5/5!\) yields

$$\boxed{|E_\mu(t)-E_{\rm single}(t)|
\leq U\beta\operatorname{Var}_w(a)\frac{t^6}{6!}.}\tag{5}$$

The effective single oscillator has strength \(\beta\), stiffness
\(\bar a\), and the same damping. For a unit step the leading error is
exactly \(-\beta\operatorname{Var}_w(a)t^6/6!\). The power and constant
are therefore attained asymptotically at short time.

## 3. Can the variance certificate control every Gaussian reduced model?

Let \(\mu_r\) be the positive \(r\)-node Gaussian quadrature measure for
\(\mu\), matching \(m_0,\ldots,m_{2r-1}\). Assume the degree-\((r-1)\)
moment Gram matrix is positive definite. Let \(p_r\) be the monic
degree-\(r\) orthogonal polynomial and define

$$\boxed{\Delta_r=\int p_r(a)^2d\mu(a).}\tag{6}$$

The [exact reconstruction note](resonance-moment-reconstruction.md) gives
its moment/Schur-complement expression. It is zero exactly when the positive
measure has exactly \(r\) support points under the stated Gram condition.

**Finite-time reduction theorem.** For every zero-state or matched
incremental input \(|u(t)|\leq U\), with common \(\gamma\geq0\),

$$\boxed{\sup_{0\leq t\leq T}|E_\mu(t)-E_{\mu_r}(t)|
\leq U\Delta_r\frac{T^{4r+2}}{(4r+2)!}.}\tag{7}$$

Both systems use the same background, damping and prescribed displacement.
For a unit step,

$$E_\mu(t)-E_{\mu_r}(t)
=-\Delta_r\frac{t^{4r+2}}{(4r+2)!}+O(t^{4r+3}).\tag{8}$$

The theorem covers finite positive mixtures, and finite positive measures
on a compact interval of strictly positive stiffnesses. No unbounded-spectrum
extension is asserted without additional operator-domain and moment assumptions.

### Why does Maxwell feedback preserve the error certificate?

Apply orthogonal Lanczos to \(A_0=\operatorname{diag}(a_j)\), starting at
\(n\). Its Jacobi matrix has diagonals \(\alpha_0,\alpha_1,\ldots\)
and off-diagonals \(\ell_1,\ell_2,\ldots\), positive before chain termination.
Set \(\ell_r=0\) when the chain has exactly \(r\) active states.
Orthogonal-polynomial
norms give

$$\Delta_r=\beta(\ell_1\ell_2\cdots\ell_r)^2.\tag{9}$$

The closed Maxwell stiffness is \(A=A_0+\beta nn^T\). This changes only
the first Lanczos diagonal, \(\alpha_0\mapsto\alpha_0+\beta\).
All later basis vectors are orthogonal to \(n\), so every other diagonal
and off-diagonal coefficient is unchanged. In particular, (9) is unchanged.

Let \(\nu\) be the unit-mass spectral measure of \(A\) at \(n\).
Its upper \(r\)-by-\(r\) Jacobi block is its Gaussian quadrature model.
The same block is the closed Maxwell realization of \(\mu_r\): truncate
the bare Jacobi matrix, then shift its first diagonal by \(\beta\).
The squared monic degree-\(r\) norm for \(\nu\) is \(\Delta_r/\beta\).
The field formula becomes

$$E_\mu=u-\beta\left[\int h_\kappa\,d\nu(\kappa)\right]*u,$$

while \(E_{\mu_r}\) uses the Gaussian rule for \(\nu\).
For compact positive measures the same proof works in
\(L^2(\mu/\beta)\), with \(A_0f(a)=af(a)\) and \(n=1\).

### How does positivity convert interpolation error into a field bound?

Laplace differentiation of the scalar oscillator kernel gives

$$\partial_\kappa^k h_\kappa
=(-1)^k k!h_\kappa^{*(k+1)},\qquad
|\partial_\kappa^k h_\kappa(t)|
\leq k!\frac{t^{2k+1}}{(2k+1)!}.\tag{10}$$

The bound follows from (4). Hermite interpolation at the \(r\) Gaussian
nodes matches a scalar function and its first derivative. Its remainder
is bounded by \(\sup|f^{(2r)}|/(2r)!\) times the square of the monic
nodal polynomial. Gaussian quadrature integrates the interpolating
polynomial exactly. Integrate the remainder against the positive \(\nu\)
and apply (10):

$$\left|\int h_\kappa(t)d\nu-
\int h_\kappa(t)d\nu_r\right|
\leq\frac{\Delta_r}{\beta}\frac{t^{4r+1}}{(4r+1)!}.$$

Multiplication by \(\beta\) and convolution with \(|u|\leq U\) prove
(7). The first unmatched stiffness moment has degree \(2r\) and differs
by the squared monic norm, which gives (8). The general Gaussian and
Jacobi-matrix tools have established precedent [1].

A sufficient accuracy rule for an absolute field tolerance \(\tau>0\) is

$$\boxed{T\leq
\left[\frac{(4r+2)!\,\tau}{U\Delta_r}\right]^{1/(4r+2)}.}\tag{11}$$

When \(\Delta_r=0\), the reduction is exact. Equation (11) is a sufficient
finite-time certificate, not an optimal observation-time threshold.

## 4. What can bounded noise make impossible?

If field noise may be any function of sup norm at most \(\eta\), two exact
records separated by at most \(2\eta\) share their midpoint as an
admissible observation. No estimator can always distinguish them.
Equation (7) supplies the sufficient ambiguity condition

$$\boxed{U\Delta_rT^{4r+2}/(4r+2)!\leq2\eta.}\tag{12}$$

This is not a claimed optimal minimax boundary. It covers every prescribed
input in the bounded-displacement class and displays the exact leading
short-time scale for a step.

Equal strengths at \(a-\delta,a+\delta\), \(0<\delta<a\), have
\(\Delta_1=\beta\delta^2\). Thus

$$\sup|E_{\rm pair}-E_{\rm single}|
\leq U\beta\delta^2T^6/720,$$

with sufficient ambiguity when

$$\delta\leq\sqrt{1440\eta/(U\beta T^6)}.\tag{13}$$

Here \(\delta\) is half the stiffness separation. The actual frequency
separation is \(\sqrt{a+\delta}-\sqrt{a-\delta}\), approximately
\(\delta/\sqrt a\) for small splitting.

Arbitrarily weak modes also defeat uniform model counting. Give a second
resonance weight fraction \(\epsilon\) at fixed separation. Its variance
vanishes as \(\epsilon\to0\), so the full finite response approaches
a single-resonance response. A separation floor alone does not fix weak
strength; a strength floor alone does not prevent coalescence.

If instead \(|J_{\rm free}|\leq J_0\) and the initial displacement is
zero, then \(|u(t)|\leq J_0t/\varepsilon\), giving

$$|E_\mu(t)-E_{\mu_r}(t)|
\leq\frac{J_0}{\varepsilon}\Delta_r
\frac{t^{4r+3}}{(4r+3)!}.\tag{14}$$

An excitation constraint is therefore part of a numerical resolution claim.

## 5. How does the moment geometry expose weak or coalescing resonances?

Choose fixed reference scales \(A_*,B_*>0\), and write
\(x_j=a_j/A_*\), \(w_j=\beta_j/B_*\), and
\(\widetilde m_k=m_k/(B_*A_*^k)=\sum_jw_jx_j^k\).
The following estimates use dimensionless nodes \(0<x_j\leq1\), ordered
and separated by at least \(\delta_x>0\), and weights \(w_j\geq w_*>0\).
For readability suppress the tilde on these normalized moments only.

Let \(V_{kj}=x_j^k\), \(0\leq k\leq r-1\). The moment Gram matrix is
\(H=V\operatorname{diag}(w_j)V^T\), so

$$\boxed{\det H=(\prod_jw_j)\prod_{i<j}(x_j-x_i)^2.}\tag{15}$$

This determinant is the squared exterior volume of the weighted feature
vectors \(\sqrt{w_j}(1,x_j,\ldots,x_j^{r-1})\). Weak weights shrink a
vector; coalescing nodes make vectors parallel. Either destroys a stable
volume measurement.

For the full \(2r\)-moment map, use interleaved coordinates
\((w_1,x_1,\ldots,w_r,x_r)\). Its Jacobian columns are
\(x_j^k\) and \(w_j kx_j^{k-1}\), \(0\leq k\leq2r-1\), and

$$\boxed{\det J=(\prod_jw_j)\prod_{i<j}(x_j-x_i)^4.}\tag{16}$$

The determinant follows by taking coincident-pair limits in an ordinary
Vandermonde determinant. It proves local invertibility for distinct active
nodes, but by itself does not quantify the most sensitive parameter.

### An explicit inverse differential

Define Lagrange cardinal polynomials

$$L_j(x)=\prod_{i\ne j}\frac{x-x_i}{x_j-x_i},$$

and the two Hermite cardinal polynomials

$$A_j(x)=[1-2L_j'(x_j)(x-x_j)]L_j(x)^2,
\qquad B_j(x)=(x-x_j)L_j(x)^2.$$

They satisfy
\(A_j(x_i)=\delta_{ij},A_j'(x_i)=0\) and
\(B_j(x_i)=0,B_j'(x_i)=\delta_{ij}\).
For a polynomial \(q\), the moment differential is

$$\delta\langle q,\mu\rangle
=\sum_j\delta w_jq(x_j)+\sum_jw_j\delta x_jq'(x_j).$$

Consequently, with polynomial coefficients ordered from degree zero,

$$\boxed{\delta w_j=\operatorname{coef}(A_j)\cdot\delta m,
\qquad
\delta x_j=\frac{\operatorname{coef}(B_j)\cdot\delta m}{w_j}.}\tag{17}$$

Let \(L=(2/\delta_x)^{r-1}\). Coefficient one-norms satisfy
\(\|L_j\|_1\leq L\) and
\(|L_j'(x_j)|\leq(r-1)/\delta_x\). Therefore

$$\boxed{\begin{aligned}
|\delta w_j|&\leq
L^2[1+4(r-1)/\delta_x]\,\|\delta m\|_\infty,\\
|\delta x_j|&\leq
\frac{2L^2}{w_j}\|\delta m\|_\infty.
\end{aligned}}\tag{18}$$

These are differential bounds, with explicit constants. They display
\(\delta_x^{-(2r-1)}\) weight sensitivity and
\(w_j^{-1}\delta_x^{-(2r-2)}\) node sensitivity. No optimal constants
are claimed. Confluent Prony conditioning and clustered positive-source
instability have direct broader precedents [2,3].

The ordinary cardinal coefficient bound also gives
\(\|V^{-1}\|_2\leq\sqrt r L\), hence

$$\lambda_{\min}(H)\geq\frac{w_*}{rL^2}.\tag{19}$$

If every measured moment has error at most \(\eta_m\), the induced
\(r\)-by-\(r\) Hankel error has spectral norm at most \(r\eta_m\).
Eigenvalues exceeding that uncertainty can certify a lower bound on visible
rank. An approximately zero eigenvalue cannot exclude an arbitrarily weak
extra resonance without further priors.

## 6. Is there a finite-error local inverse, rather than only a differential?

Yes, with a conservative explicit neighborhood. Suppose the true normalized
nodes lie in \([x_*,1]\), \(x_*>0\), have gap at least \(\delta_x\leq1\),
and all weights are at least \(w_*>0\). Put

$$\rho=\min(\delta_x/4,x_*/2,1/4),\quad
L_*=(6/\delta_x)^{r-1},$$
$$C_w=L_*^2[1+12(r-1)/\delta_x],\qquad
C_x=6L_*^2/w_*.$$

For every perturbed \(2r\)-moment vector with

$$\boxed{\|\widehat m-m\|_\infty=\eta_m
<\min\left(\frac{w_*}{2C_w},\frac\rho{C_x}\right),}\tag{20}$$

there is a positive ordered \(r\)-node solution on the local inverse
branch, and it obeys

$$\boxed{|\widehat w_j-w_j|\leq C_w\eta_m,
\qquad |\widehat x_j-x_j|\leq C_x\eta_m.}\tag{21}$$

To prove the finite statement, continue the local inverse along the straight
moment segment \(m+t(\widehat m-m)\). In the parameter box
\(|\delta w_j|<w_*/2,|\delta x_j|<\rho\), weights remain at least
\(w_*/2\), gaps at least \(\delta_x/2\), and nodes remain positive and
have absolute value at most two. Thus
\(\|L_j\|_1\leq(6/\delta_x)^{r-1}\),
\(\|x-x_j\|_1\leq3\), and
\(|L_j'(x_j)|\leq2(r-1)/\delta_x\).
Equation (17) then gives the uniform derivatives \(C_w,C_x\).
Integrating along the segment and using (20) prevents exit from the box.
The Jacobian remains nonsingular on its closure, so the inverse continues
to the endpoint. This proves (21), rather than merely assuming a finite
perturbation behaves like an infinitesimal one.

These conditions fix the model order \(r\) and a local branch. They do not
turn noisy finite data into an unconditional exact model-count certificate.
They also concern errors in converted moments. To infer \(\eta_m\) from
raw electric-field errors requires a justified bandwidth/derivative or
integral-estimation error model. Equations (7) and (12) avoid that conversion
for the finite-time approximation and impossibility statements.

## 7. What is established, and what has this calculation added?

Gaussian quadrature exactness, its scalar Hermite remainder, Jacobi
realization, Vandermonde determinants, and the basic Prony stability
mechanisms have clear prior art. Golub–Welsch explicitly construct Gaussian
rules from Jacobi eigenvalues and first eigenvector components [1].
Batenkov–Yomdin analyze inverse Prony accuracy and confluent Vandermonde
geometry [2]. Liu–Ammari show that positivity does not eliminate the
clustered-source instability in their bandlimited Fourier data problem [3].
Their Fourier minimax rates are not automatically rates for this Maxwell
measurement model.

The derivation here connects those mechanisms to calibrated Lorentz memory:
Maxwell feedback shifts one Jacobi diagonal, preserving the coupling
certificate; that certificate controls a complete bounded-input field
trajectory by (7), with an exact leading short-time term. The same scalar
quantity therefore certifies exact model order when zero, quantifies an
approximation when small, and supplies a bounded-noise ambiguity when too
small to resolve. Publication priority for this explicit physical
specialization remains unverified.

### Primary references

1. G. H. Golub and J. H. Welsch, *Calculation of Gauss Quadrature Rules*,
   Mathematics of Computation **23**(106), 221–230 (1969), especially
   pp. 221–223. DOI [10.1090/S0025-5718-69-99647-1](https://doi.org/10.1090/S0025-5718-69-99647-1).
   [Original paper](https://www.ams.org/journals/mcom/1969-23-106/S0025-5718-69-99647-1/S0025-5718-69-99647-1.pdf);
   [accessible original-paper mirror](https://csclub.uwaterloo.ca/~pbarfuss/GolubWelsch.pdf).
2. D. Batenkov and Y. Yomdin, *On the Accuracy of Solving Confluent Prony
   Systems*, SIAM Journal on Applied Mathematics **73**(1), 134–154 (2013).
   DOI [10.1137/110836584](https://doi.org/10.1137/110836584).
   [Author copy](https://dimabatenkov.info/pdf/batenkov2011accuracy.pdf).
3. P. Liu and H. Ammari, *Super-resolution of positive near-colliding point
   sources*, Information and Inference **12**(4), 3087–3111 (2023).
   DOI [10.1093/imaiai/iaad048](https://doi.org/10.1093/imaiai/iaad048).
   [Institutional full text](https://www.research-collection.ethz.ch/server/api/core/bitstreams/94d52935-4abc-4ad0-b520-89da8b849dd3/content).
