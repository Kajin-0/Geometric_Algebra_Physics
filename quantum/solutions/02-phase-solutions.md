# Chapter 2 — Worked solutions

## 1. Prediction

All pairwise dot products vanish, giving \(p_{ab}=p_{bc}=p_{ca}=1/2\). The ordered scalar triple product is \(+1\) for \(\mathbf c=e_2\) and \(-1\) for \(\mathbf c=-e_2\), so \(\mathcal B=(1\pm i)/4\), with argument \(\pm\pi/4\). Successive projection \(a\to b\to c\to a\) gives

\[
\begin{aligned}
P_aP_cP_b|a\rangle
&=\langle a|c\rangle\langle c|b\rangle
  \langle b|a\rangle\,|a\rangle\\
&=\mathcal B^*|a\rangle.
\end{aligned}
\]

The normalized successful representative carries phase \(\mp\pi/4\) relative to the chosen initial representative. Its squared unnormalized norm is \(1/8\) for either sign. Ordinary success statistics therefore miss orientation. To observe this phase requires a coherent reference or a suitable relational interference test.

## 2. Derivation

The product of the three factors \(1+\mathbf a\), \(1+\mathbf b\), \(1+\mathbf c\) contains a scalar \(1\), three vectors, three ordered pair products, and the ordered triple product. The trace extracts twice the complex scalar-pseudoscalar combination, so

\[
\mathcal B=\frac14\left[
1+\mathbf a\cdot\mathbf b+\mathbf b\cdot\mathbf c
+\mathbf c\cdot\mathbf a
+i\mathbf a\cdot(\mathbf b\times\mathbf c)
\right].
\]

Under rephasing by \(\alpha_a,\alpha_b,\alpha_c\), the three overlaps gain respective phases \(\alpha_b-\alpha_a,\alpha_c-\alpha_b,\alpha_a-\alpha_c\). They cancel. From \(p_{ab}=(1+\mathbf a\cdot\mathbf b)/2\),

\[
\Re\mathcal B=\frac{p_{ab}+p_{bc}+p_{ca}-1}{2}.
\]

Taking the modulus squared in the ket product gives

\[
|\mathcal B|^2=p_{ab}p_{bc}p_{ca}.
\]

Subtract the squared real part to obtain the requested formula. An improper reflection preserves dot products but flips the oriented scalar triple product, so it conjugates the invariant. A proper rotation preserves both. If the scalar triple product vanishes, this particular invariant is unchanged under reflection.

## 3. Translation

With \(c=\cos(\theta/2)\), \(s=\sin(\theta/2)\),

\[
\psi_N=\begin{pmatrix}c\\e^{i\phi}s\end{pmatrix},
\qquad
\partial_\theta\psi_N
=\frac12\begin{pmatrix}-s\\e^{i\phi}c\end{pmatrix},
\qquad
\partial_\phi\psi_N
=\begin{pmatrix}0\\i e^{i\phi}s\end{pmatrix}.
\]

The respective derivative inner products with \(\psi_N\) are zero and \(is^2\). Therefore

\[
\mathcal A_N=s^2\,d\phi,
\qquad
\mathcal F=\frac12\sin\theta\,d\theta\wedge d\phi.
\]

At \(\theta=\pi/3\), \(s^2=1/4\), so the integral for increasing \(\phi\) is \(2\pi/4=\pi/2\), and horizontal phase is \(-\pi/2\). Reverse traversal gives \(+\pi/2\). A single-valued periodic gauge factor changes the connection integral by \(2\pi k\) for integer \(k\); the phase modulo \(2\pi\) is unchanged. The geometric contribution is distinct from dynamical phase.

## 4. Counterexample

From \(W_\nu=\widetilde R\partial_\nu R\), the derivative of the inverse gives

\[
\partial_\mu W_\nu
=-W_\mu W_\nu+\widetilde R\partial_\mu\partial_\nu R.
\]

Subtracting its reversed-index form gives \(-[W_\mu,W_\nu]\), so the full curvature vanishes for a \(C^2\) local rotor and commuting coordinate derivatives. The fixed-axis projection \(\Pi\) returns the coefficient of \(Ie_3\). Although \(\Pi(Ie_1)=\Pi(Ie_2)=0\),

\[
[Ie_1,Ie_2]=-2Ie_3,
\qquad
\Pi([Ie_1,Ie_2])=-2.
\]

Projection is not a Lie-algebra homomorphism. It gives

\[
\partial_\mu\mathcal A_\nu-\partial_\nu\mathcal A_\mu
=-\Pi([W_\mu,W_\nu]),
\]

which may be nonzero. For the north section, \(\mathcal F_{\theta\phi}=(\sin\theta)/2\), establishing an actual curved phase connection from a flat rotor connection. This is on ray space; no physical spacetime curvature has been asserted.

## 5. Assumption check

The gauge factor \(e^{-i\phi}\) has local phase derivative \(-d\phi\). Thus

\[
\mathcal A_S=\mathcal A_N-d\phi
=-\cos^2(\theta/2)\,d\phi,
\]

giving the same curvature on the overlap. The flux is \(2\pi\); a globally smooth normalized section would yield one globally defined connection with exact curvature and zero flux by Stokes, an impossibility. Each patch remains smooth on its declared domain, and the curvature is global. At antipodal Bloch directions the overlap is zero, so the Bargmann product vanishes and no argument can be assigned. The shortest arc is also not unique. A phase formula requiring nonzero overlaps cannot be extended to that case by assigning an arbitrary value.

## 6. Transfer

Since \(\partial_\mu P=(\partial_\mu\mathbf n)/2\), multiply and take the trace to obtain

\[
\begin{aligned}
Q_{\mu\nu}
&=\frac14\,\partial_\mu\mathbf n\cdot\partial_\nu\mathbf n\\
&\quad+\frac{i}{4}\,
\mathbf n\cdot(\partial_\mu\mathbf n\times\partial_\nu\mathbf n).
\end{aligned}
\]

Normalization makes both derivatives tangent to the sphere. Therefore

\[
\begin{aligned}
\bigl[\mathbf n\cdot
(\partial_u\mathbf n\times\partial_v\mathbf n)\bigr]^2
&=|\partial_u\mathbf n|^2|\partial_v\mathbf n|^2\\
&\quad-(\partial_u\mathbf n\cdot\partial_v\mathbf n)^2.
\end{aligned}
\]

Since \(g=\Re Q\) and \(\mathcal F=2\Im Q\),

\[
\mathcal F_{uv}^2=4\det g.
\]

The coordinate change \(\theta=u,\phi=v/2\) gives

\[
|\partial_u\mathbf n|=1,\qquad
|\partial_v\mathbf n|=\frac{|\sin u|}{2},\qquad
\partial_u\mathbf n\cdot\partial_v\mathbf n=0,
\]

and oriented area \((\sin u)/2\). Thus

\[
g_{uu}=\frac14,\qquad
g_{vv}=\frac{\sin^2u}{16},\qquad
g_{uv}=0,\qquad
\mathcal F_{uv}=\frac{\sin u}{4}.
\]

Then \(4\det g=\sin^2u/16=\mathcal F_{uv}^2\). For \(\phi=-v/2\), the \(v\) tangent reverses relative orientation, giving the same metric and opposite curvature. At a coordinate pole, the \(v\) derivative vanishes: the pulled-back metric determinant and curvature component both vanish. This is coordinate degeneracy, not disappearance of the sphere's intrinsic curvature. The equality is a special feature of pure qubits; it is not a claim that probabilities fix orientation.
