# Chapter 1 — Worked solutions

## 1. Prediction

The coherent ket has \(\mathbf r=e_2\), because its off-diagonal entries are \(-i/2\) and \(i/2\). The mixture has \(\mathbf r=0\). Along \(x\) and \(z\), both have plus probability \(1/2\). Along \(y\), the coherent state gives \(+\) with probability one, the mixture with probability \(1/2\). For any unit \(\mathbf m\), the difference is \(m_y/2\); \(y\) or \(-y\) attains its maximum magnitude. A single shot does not perfectly distinguish these preparations.

## 2. Derivation

Set \(\mathbf v=b e_1+c e_2+d e_3\). Since \(I\) commutes with \(\mathbf v\) and reverses sign,

\[
(a+I\mathbf v)(a-I\mathbf v)
=a^2+|\mathbf v|^2
=a^2+b^2+c^2+d^2.
\]

In the Pauli representation, the first column of \(a1+i(bX+cY+dZ)\) is

\[
\begin{pmatrix}a+id\\-c+ib\end{pmatrix}.
\]

Conversely, the four real coefficients are the real and imaginary parts with the indicated signs. Right multiplying by \(V=\exp(Ie_3\alpha)\) multiplies the reference ket by \(\exp(i\alpha)\). The rotor \(V\) commutes with \(e_3\) and \(P_+\), so

\[
RVP_+\widetilde V\widetilde R
=RP_+\widetilde R.
\]

A spatial \(2\pi\) rotor is \(-1\), and its sandwich is the identity. The spinor's sign changes, but its isolated ray does not. With a controlled rotation relative to a coherent unrotated path, that sign is a relative phase.

## 3. Translation

The two eigenvalues of \(\mathbf r\) are \(\pm|\mathbf r|\), because \(\mathbf r^2=|\mathbf r|^2\) and \(\operatorname{tr}\mathbf r=0\). Hence \(\rho\) has eigenvalues \((1\pm|\mathbf r|)/2\), including the equal center eigenvalues if \(\mathbf r=0\). Positivity is equivalent to \(|\mathbf r|\le1\). Squaring and tracing yields

\[
\operatorname{tr}\rho^2=\frac{1+|\mathbf r|^2}{2}.
\]

The three data give \(\mathbf r=(0.6,0,0.8)\), with

\[
|\mathbf r|^2=0.36+0.64=1,
\]

so this is valid and pure. A finite sample estimate outside the ball would not itself be a valid state and would require statistical analysis.

## 4. Counterexample

The projectors \(P_{+\mathbf m}=(1+\mathbf m)/2\) and \(P_{-\mathbf m}=(1-\mathbf m)/2\) sum to \(1\) for any unit \(\mathbf m\). Their equal mixture is \(1/2\), independent of \(\mathbf m\). For every effect \(E\), the probability is \(\operatorname{tr}(E)/2\) in either case. No measurement solely on an identically prepared reduced state distinguishes them. Source labels, correlations between preparations, or a purification with accessible extra degrees of freedom can distinguish preparation mechanisms. The equality of the local density is not equality of all possible joint states.

## 5. Assumption check

Expand

\[
\frac{(1+\mathbf m)\rho(1+\mathbf m)}{4}
+\frac{(1-\mathbf m)\rho(1-\mathbf m)}{4}
=\frac{\rho+\mathbf m\rho\mathbf m}{2}.
\]

With \(\rho=(1+\mathbf r)/2\) and
\(\mathbf m\mathbf r\mathbf m=2(\mathbf m\cdot\mathbf r)\mathbf m-\mathbf r\), the result is

\[
\frac{1+(\mathbf m\cdot\mathbf r)\mathbf m}{2}.
\]

The initial purity is \((1+|\mathbf r|^2)/2\) and the final purity is \([1+(\mathbf m\cdot\mathbf r)^2]/2\); their difference is \(|\mathbf r\wedge\mathbf m|^2/2\). The difference vector

\[
\mathbf d=\mathbf r-(\mathbf m\cdot\mathbf r)\mathbf m
\]

gives a probability difference \(\mathbf d\cdot\mathbf k/2\) along \(\mathbf k\). Cauchy–Schwarz gives \(|\mathbf d|/2\), attained for \(\mathbf k\) parallel or antiparallel to \(\mathbf d\). This equals trace distance because the difference density has eigenvalues \(\pm|\mathbf d|/2\).

If \(\mathbf r\) is parallel to \(\mathbf m\), including zero, then \(\mathbf d=0\) and there is no loss. Nonselective measurement averages the outcomes; conditioned on a nonzero-probability result, the spin projector is instead \(P_{+\mathbf m}\) or \(P_{-\mathbf m}\). A zero-probability outcome has no conditional state.

## 6. Transfer

The measured expectation is \(z_0=0.8=4/5\). The transverse disk has radius

\[
\sqrt{1-\frac{16}{25}}=\frac35.
\]

The diameter is \(6/5\), so the largest trace distance is \(3/5\). A pair attaining it is

\[
\mathbf r_+=\left(\frac35,0,\frac45\right),
\qquad
\mathbf r_-=\left(-\frac35,0,\frac45\right),
\]

both pure. Their difference is along \(x\); \(x\) gives respective plus probabilities \(0.8\) and \(0.2\). Each has the same dephased vector \((0,0,4/5)\). The distance from either to it is \(3/10\), and the best equal-prior single-copy success probability is

\[
\frac{1+3/10}{2}=\frac{13}{20}.
\]

The purity loss is \(2(3/10)^2=9/50\), in agreement with the direct purity \(41/50\) after dephasing. These are exact ideal measurement statistics, not estimates from a finite number of shots.
