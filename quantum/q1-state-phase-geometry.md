# Q1 — State, phase, and orientation

Date: 2026-12-13. Initial research/teaching seed, not a complete textbook chapter or originality claim.

## Physical starting point

A normalized two-component spinor represents the pure spin state of a spin-1/2 system. Its overall phase cannot be measured on an isolated copy. What information is present in the spinor beyond its measured spin direction? What happens if we compare three such states rather than two?

Work in the Euclidean geometric algebra Cl(3,0), with e_i e_j + e_j e_i = 2 delta_ij and J=e_1 e_2 e_3, J^2=-1. J is central in this algebra. The e_i here can also be identified with the relative spatial algebra of the EM book; J is its pseudoscalar. In the faithful Pauli matrix representation e_i maps to sigma_i and J to i times the identity. Reversion on even elements coincides with matrix adjoint. On arbitrary elements Euclidean reversion is the Hermitian adjoint in this representation; the spacetime reversion of the EM book is not the same on relative vectors.

## 1. A normalized spinor is a rotor with a reference direction

Write the real even element

$$ R=a+J(b e_1+c e_2+d e_3). $$

Its norm is $R\widetilde R=a^2+b^2+c^2+d^2$. For unit norm, R is a rotor. In the matrix representation the first column of R is

$$ \psi=R|+\rangle_z=(a+id,-c+ib)^T. $$

Every normalized complex pair determines exactly one such real unit rotor for the fixed reference ket. This is a real-linear correspondence before normalization. The spin direction is the vector

$$ n=R e_3\widetilde R,\quad n^2=1. $$

The density projector, in GA notation, is

$$ P_n=R(1+e_3)\widetilde R/2=(1+n)/2. $$

Its matrix representation is psi psi-dagger. A physical isolated pure state is a ray, not a particular normalized vector. Right multiplication by exp(J e_3 alpha) acts on the reference ket as exp(i alpha) and leaves n unchanged. Conversely, if two unit rotors give the same n, their relative rotor commutes with e_3, hence has only scalar and J e_3 components and equals exp(J e_3 alpha). The circle of such representatives over each n is precisely the phase freedom. This does not make spin a literal rotating classical particle.

A left spatial rotation U=exp(-J m theta/2) rotates n through theta about unit axis m. A right phase exp(J e_3 alpha) changes the representative but not the ray. The scalar-pseudoscalar central J acts as i in the full matrix algebra, while its action on the reference column can equivalently be produced by the right bivector generator J e_3. Keep these different actions explicit. At a 2pi spatial rotation U=-1; the isolated ray is unchanged, but a controlled rotation in one interferometer branch can reveal a relative minus sign. The spinor representative itself returns at 4pi.

The measurement postulate supplies probabilities. For ideal spin along a unit direction m, the two projectors are (1 +/- m)/2, so

$$ p_\pm=\operatorname{tr}(P_n P_{\pm m})=(1\pm n\cdot m)/2. $$

A trace in this algebra is twice the scalar-plus-pseudoscalar component, interpreted as a complex number. This probability law follows from the Born rule, not from algebra alone.

A useful contrast: the mixed state with density (1+r)/2, |r|<1, cannot be expressed as one unit rotor sandwich of the pure reference projector. Its square is not itself. For r=0 every spin direction has equal probabilities, unlike an isolated pure state whose own axis gives a certain outcome.

## 2. Multiply three projectors instead of two

For three unit Bloch directions a,b,c, write B=tr(P_a P_b P_c). Using ab=a dot b + J(a cross b),

$$ B=(1+a\cdot b+b\cdot c+c\cdot a+ i\,a\cdot(b\times c))/4. $$

In native GA the imaginary numerator is the coefficient of the oriented volume blade a wedge b wedge c; the trace maps J to i. The product has a real part determined by mutual angles and an imaginary part determined by orientation. Equivalently

$$ B=\langle a|b\rangle\langle b|c\rangle\langle c|a\rangle. $$

Here the kets denote normalized representatives of the three rays. All independent ket phases cancel. Reversing the order conjugates B.

For a=e_3,b=e_1,c=+e_2 or -e_2, all three pair probabilities are 1/2 in both cases, yet B=(1 +/- i)/4 and arg B=+/- pi/4. Thus pair probabilities fail to distinguish opposite orientation, even though the cyclic phase is gauge invariant. This does not mean a global phase of one isolated state is observable. It is a relational phase.

More quantitatively, with p_ab=(1+a dot b)/2 etc.,

$$ \Re B=(p_{ab}+p_{bc}+p_{ca}-1)/2,\qquad |B|^2=p_{ab}p_{bc}p_{ca}. $$

Therefore

$$ (\Im B)^2=p_{ab}p_{bc}p_{ca}-(p_{ab}+p_{bc}+p_{ca}-1)^2/4. $$

The same identity follows from the rank-two complex Gram determinant. Alternatively the squared scalar triple product equals det of the three-dimensional real Gram matrix, so the pairwise probabilities fix its magnitude. A nonzero determinant leaves exactly two ordered configurations up to a common proper rotation: opposite orientations. To see this, equal full-rank real Gram matrices give an orthogonal transformation between ordered triples, whose determinant is fixed by the two triple-product signs. If the rank is at most two, any improper transformation on their span can be extended as a proper one by reflecting an unused normal direction; then the imaginary part vanishes. If any pair is orthogonal as quantum rays, B=0 and its phase is undefined. This is an elementary specialization of established relational quantum geometry.

One way to access B without fixing arbitrary ket phases: prepare three independent copies in the three respective states, and coherently control the cyclic permutation |a,b,c> -> |b,c,a>. Its expectation in the product state is B. An ideal control initialized in |+> gives ancilla X and Y expectations Re B and Im B. These are ensemble estimates, not a deterministic single-shot readout; ordinary sequential projective probabilities alone do not recover the sign. Cycle tests are established (Oszmaniec, Brod and Galvao, 2024).

## 3. A flat rotor connection can yield curved quantum phase geometry

This is the strongest conceptual link to the EM book. The full rotor representation can have zero curvature while the phase obtained after projecting onto one state has nonzero curvature.

For the sphere direction n=(sin theta cos phi,sin theta sin phi,cos theta), choose the normalized north-patch ket

$$ \psi_N=(\cos(\theta/2),e^{i\phi}\sin(\theta/2))^T. $$

It is the first column of the SU(2) matrix

$$ R_N=\begin{pmatrix}\cos(\theta/2)&-e^{-i\phi}\sin(\theta/2)\\ e^{i\phi}\sin(\theta/2)&\cos(\theta/2)\end{pmatrix}. $$

Equivalently in GA, R_N=exp(-J e_3 phi/2) exp(-J e_2 theta/2) exp(+J e_3 phi/2). The right Maurer-Cartan convention of the EM book used (dR) R inverse; here we choose the left form W=R inverse dR. It satisfies dW+W wedge W=0. This is flat, locally.

Define the real phase connection using the sign convention

$$ \mathcal A=-i\psi^\dagger d\psi. $$

This is the J e_3 coefficient of the left rotor form W. It transforms to A+d alpha under psi -> exp(i alpha) psi. Direct differentiation gives

$$ \mathcal A_N=\sin^2(\theta/2)d\phi,\qquad d\mathcal A_N=\tfrac12\sin\theta\,d\theta\wedge d\phi. $$

The south-patch ket psi_S=exp(-i phi)psi_N gives A_S=A_N-d phi and the same curvature. Both patches are smooth where their respective excluded poles are removed, as can be seen by rewriting the spinor in terms of n components. A single globally smooth normalized representative cannot exist: if it did the sphere integral of the exact two-form dA would be zero by Stokes, but here

$$ \int_{S^2}d\mathcal A=2\pi. $$

The normalized flux is 1 for this sign convention. This is the Hopf bundle obstruction, not a gravitational field or physical magnetic flux in ordinary space. The gauge connection belongs to quantum state space. The standard Berry phase convention i psi-dagger d psi is minus our A; horizontal transport around a positively oriented loop gives phase - integral A. Adiabatic physical dynamics generally also contributes a dynamical phase. For the ordered octant triangle z -> x -> y -> z, the Bargmann arg is +pi/4, while horizontal transport phase is -pi/4. State the ordering and convention, not merely "the geometric phase."

Why is flatness not inherited? The projection from su(2) to its J e_3 component does not preserve brackets. For W=R inverse dR, project dW+[W_theta,W_phi] dtheta wedge dphi=0 onto J e_3; the commutator contributes the negative of dA. The discarded transverse rotations do not commute. For example [J e_1,J e_2]=-2 J e_3. In our explicit section, the J e_3 coefficient of [W_theta,W_phi] equals -sin theta/2. Thus dropping those components leaves a nonzero scalar curvature. This is the same mathematical mechanism as the noncommuting connection example in EM chapter 5, but the base space and observable are different.

## Scope and verification

Q1 establishes pedagogical bridges between rotor phase, relational orientation, and projected connection curvature. None is asserted new physics. The algebra does not derive the Hilbert-space state postulate or the Born rule. The curvature argument is about the pure-state ray bundle and its natural phase connection; it is not a proof of electromagnetic U(1) gauge coupling or a derivation of gravity.

Reproduce using python check_q1.py (SymPy). Executed 42 exact symbolic identities in the faithful Pauli representation, including arbitrary real vector coefficients, the rotor dictionary, cyclic trace and orientation sign, both patch connections, full matrix Maurer-Cartan flatness and projected commutator. No sampled directions or floating-point tolerances. The geometric interpretation and global obstruction use the written arguments above; computational equality checks are not independent peer review.

Primary foundations:
- D. Hestenes, Vectors, Spinors, and Complex Numbers in Classical and Quantum Physics, Am. J. Phys. 39 (1971) 1013–1027, https://davidhestenes.net/geocalc/pdf/VeSp%26ComUpdated.pdf
- T. Havel and C. Doran, Geometric Algebra in Quantum Information Processing, https://arxiv.org/abs/quant-ph/0004031
- M. V. Berry, Quantal phase factors accompanying adiabatic changes (1984), https://doi.org/10.1098/rspa.1984.0023
- J. Samuel and R. Bhandari, General Setting for Berry's Phase (1988), https://doi.org/10.1103/PhysRevLett.60.2339
- M. Oszmaniec, D. J. Brod and E. F. Galvao, Measuring relational information between quantum states, and applications, New J. Phys. 26 (2024) 013053, https://doi.org/10.1088/1367-2630/ad1a27

Next: make the rotor dictionary, phase distinction and pure/mixed contrast a complete chapter with six solved exercises before developing the phase chapter. Preserve the orientation and curvature results for that chapter. No S5/S6 originality claim.
