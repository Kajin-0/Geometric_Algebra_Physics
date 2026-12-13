# Quantum volume conventions (initial)

- Euclidean Cl(3,0), e_i^2=1, I=e_1 e_2 e_3 central with I^2=-1. The Q1 research note uses J for the same pseudoscalar. This is not the electromagnetic current J. Euclidean reverse is the matrix adjoint in the Pauli representation; do not import spacetime reverse on relative vectors.
- e_i maps to Pauli X,Y,Z. The scalar identity is 1; the physical imaginary unit in the matrix translation is i. Trace is complex matrix trace (trace 1=2).
- Unit rotor R is even with R reverse(R)=1. The reference ket is |+z>. Right multiplication by exp(I e_3 alpha) represents global phase; left exp(-I m theta/2) actively rotates the spin. A full 2pi rotation changes the spinor sign but leaves the ray unchanged.
- State rho=(1+r)/2, |r|<=1; pure states have r=n unit. Spin observable along unit m is (hbar/2)m. Projectors P_{+/-m}=(1+/-m)/2. Born probabilities are assumed, not derived from geometry.
- Wedge norms in the Euclidean algebra are positive coefficient norms. In particular |r wedge m|^2=|r|^2-(r dot m)^2 for unit m.
- D(rho,sigma)=1/2 trace |rho-sigma| is trace distance; for qubits it is half the Euclidean Bloch-vector distance. D_m denotes complete nonselective dephasing in axis m, not the distance function.
- No generalization of these single-qubit formulas to higher dimension is automatic. State-space phase connection and electromagnetic spacetime connection will be distinguished in later chapters.
