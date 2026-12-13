# Quantum volume conventions (initial)

- Euclidean Cl(3,0), e_i^2=1, I=e_1 e_2 e_3 central with I^2=-1. The Q1 research note uses J for the same pseudoscalar. This is not the electromagnetic current J. Euclidean reverse is the matrix adjoint in the Pauli representation; do not import spacetime reverse on relative vectors.
- e_i maps to Pauli X,Y,Z. The scalar identity is 1; the physical imaginary unit in the matrix translation is i. Trace is complex matrix trace (trace 1=2).
- Unit rotor R is even with R reverse(R)=1. The reference ket is |+z>. Right multiplication by exp(I e_3 alpha) represents global phase; left exp(-I m theta/2) actively rotates the spin. A full 2pi rotation changes the spinor sign but leaves the ray unchanged.
- State rho=(1+r)/2, |r|<=1; pure states have r=n unit. Spin observable along unit m is (hbar/2)m. Projectors P_{+/-m}=(1+/-m)/2. Born probabilities are assumed, not derived from geometry.
- Wedge norms in the Euclidean algebra are positive coefficient norms. In particular |r wedge m|^2=|r|^2-(r dot m)^2 for unit m.
- D(rho,sigma)=1/2 trace |rho-sigma| is trace distance; for qubits it is half the Euclidean Bloch-vector distance. D_m denotes complete nonselective dephasing in axis m, not the distance function.
- No generalization of these single-qubit formulas to higher dimension is automatic. State-space phase connection and electromagnetic spacetime connection will be distinguished in later chapters.

## Chapter 2 phase conventions

- For normalized pure rays, \(P_a=(1+\mathbf a)/2\), \(p_{ab}=\operatorname{tr}(P_aP_b)\). Ordered invariant \(\mathcal B_{abc}=\operatorname{tr}(P_aP_bP_c)=\langle a|b\rangle\langle b|c\rangle\langle c|a\rangle\). Its argument is undefined at zero.
- Forward projections \(a\to b\to c\to a\) yield amplitude \(\mathcal B_{abc}^*\). Forward overlap phase is \(+\arg\mathcal B\); horizontal transport on shortest geodesics is \(-\arg\mathcal B\). Orthogonal consecutive rays are excluded.
- \(\mathcal A=-i\langle\psi|d\psi\rangle\), \(\mathcal A'=\mathcal A+d\alpha\) under \(e^{i\alpha}\) rephasing. Horizontal phase is \(-\oint\mathcal A\) modulo \(2\pi\) in one patch; include gauge transitions on multiple patches. \(\mathcal F=d\mathcal A\), flux \(+2\pi\) on the outward-oriented pure-qubit sphere. A common Berry-connection convention is \(-\mathcal A\).
- Left rotor form \(W_\mu=\widetilde R\partial_\mu R\): flatness is \(\partial_\mu W_\nu-\partial_\nu W_\mu+[W_\mu,W_\nu]=0\) with full commutator. It differs from the right form used in volume I. Projecting onto the coefficient of \(I e_3\) need not preserve flatness.
- \(Q_{\mu\nu}=\operatorname{tr}(P\,\partial_\mu P\,\partial_\nu P)\), \(g=\Re Q\), \(\mathcal F_{\mu\nu}=2\Im Q_{\mu\nu}\). For pure qubits with two parameters, \(\mathcal F_{uv}^2=4\det g\). Parameter-space wedge products are distinguished from spatial GA wedge products. The state-space curvature is not electromagnetic spacetime curvature.
