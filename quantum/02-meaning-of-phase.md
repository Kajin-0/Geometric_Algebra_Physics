# 2. The meaning of quantum phase

**Guiding question.** If multiplying a ket by a constant phase changes no probabilities, how can a closed sequence of quantum states carry a measurable phase?

The answer involves relationships among rays rather than an absolute phase of a single ray. We will multiply projectors, compare nearby representatives, and differentiate the resulting phase rule. The same geometric product will ultimately describe both a distance and an oriented area.

Read [chapter 1](01-geometry-of-state.md) first. All states here are normalized pure two-level states unless indicated otherwise. We use Euclidean Cl(3,0), \(I=e_1e_2e_3\), its faithful Pauli representation, and the complex trace with \(\operatorname{tr}1=2\). The matrix imaginary unit is \(i\); the algebra's pseudoscalar is \(I\).

## 2.1 What does a product of projectors retain?

Let the unit Bloch vectors \(\mathbf a,\mathbf b,\mathbf c\) correspond to the normalized representatives \(|a\rangle,|b\rangle,|c\rangle\). Then \(P_a=(1+\mathbf a)/2=|a\rangle\langle a|\).

Two projectors give
$$p_{ab}=\operatorname{tr}(P_aP_b)=|\langle a|b\rangle|^2=(1+\mathbf a\cdot\mathbf b)/2.$$
This is the ideal Born transition probability for preparation \(a\) and a successful projection onto \(b\). It contains the mutual angle, but no phase of the overlap.

What happens if we multiply three instead? Define the ordered Bargmann invariant
$$\mathcal B_{abc}=\operatorname{tr}(P_aP_bP_c).$$
Expand:
$$8P_aP_bP_c=1+\mathbf a+\mathbf b+\mathbf c+\mathbf a\mathbf b+\mathbf a\mathbf c+\mathbf b\mathbf c+\mathbf a\mathbf b\mathbf c.$$
The trace removes vector and bivector grades. Pair products contribute their scalar parts; the triple product contributes its pseudoscalar part, \(\mathbf a\wedge\mathbf b\wedge\mathbf c=I\,\mathbf a\cdot(\mathbf b\times\mathbf c)\). Hence
$$\boxed{\mathcal B_{abc}=\frac{1+\mathbf a\cdot\mathbf b+\mathbf b\cdot\mathbf c+\mathbf c\cdot\mathbf a+i\,\mathbf a\cdot(\mathbf b\times\mathbf c)}4.}$$
The factor of \(1/4\), rather than \(1/8\), follows from \(\operatorname{tr}1=2\). The scalar records mutual angles. The pseudoscalar records the orientation of the ordered triple. In ordinary ket notation the same expression is
$$\mathcal B_{abc}=\langle a|b\rangle\langle b|c\rangle\langle c|a\rangle.$$
Every independently chosen ket phase occurs once with each sign, so the product is gauge invariant. Cyclic relabeling preserves it; reversing order conjugates it.

Since the magnitude squared is \(p_{ab}p_{bc}p_{ca}\), the real and imaginary parts obey
$$\Re\mathcal B=(p_{ab}+p_{bc}+p_{ca}-1)/2,$$
$$(\Im\mathcal B)^2=p_{ab}p_{bc}p_{ca}-(p_{ab}+p_{bc}+p_{ca}-1)^2/4.$$
Thus exact pair probabilities fix the magnitude of the imaginary part, not necessarily its sign. This is a restricted data model: full tomography in a common calibrated frame would determine all three vectors and therefore their orientation.

There is a useful geometric proof. Form the real Gram matrix \(G_{jk}=\mathbf n_j\cdot\mathbf n_k\) of the ordered triple. Its determinant is the squared scalar triple product. If it is positive, two triples with the same Gram matrix differ by an orthogonal map. There are two classes under common proper rotations, one for each sign of the triple product. An improper reflection changes that sign. If the rank is at most two, reflection of an unused perpendicular direction can change the determinant of an extending orthogonal map without affecting the vectors. No orientation ambiguity between proper-rotation classes then remains. In particular if any two rays are orthogonal (antipodal Bloch vectors), \(\mathcal B=0\) and its argument is undefined. A real nonzero \(\mathcal B\) may have phase zero or pi; zero imaginary part does not by itself mean zero phase.

## 2.2 Worked anchor: an oriented triangle of spin states

Consider the ordered preparations
$$\mathbf a=e_3,\quad\mathbf b=e_1,\quad\mathbf c=e_2.$$
All three pair probabilities equal \(1/2\). Their mutual scalar products vanish and \(\mathbf a\cdot(\mathbf b\times\mathbf c)=1\), so \(\mathcal B_+=(1+i)/4\), with argument \(+\pi/4\). Replace only \(e_2\) by \(-e_2\). The pair probabilities do not change but \(\mathcal B_-=(1-i)/4\), with argument \(-\pi/4\).

These configurations differ by orientation, not by a phase convention of any one state. The cyclic phases are separated by \(\pi/2\).

Can we measure the complex invariant? Prepare three independent systems in \(|a,b,c\rangle\), and define a cyclic permutation \(C|a,b,c\rangle=|b,c,a\rangle\). Then \(\langle C\rangle=\mathcal B_{abc}\). An ancilla prepared in \((|0\rangle+|1\rangle)/\sqrt2\) coherently controls whether \(C\) is applied. The final joint state is \((|0\rangle|\xi\rangle+|1\rangle C|\xi\rangle)/\sqrt2\) with \(|\xi\rangle=|a,b,c\rangle\). Its ancilla density has upper-right entry \(\mathcal B^*/2\), so the ancilla X and Y expectations are respectively \(\Re\mathcal B,\Im\mathcal B\). These are ensemble estimates. The apparatus uses coherent control of the permutation, not ordinary recorded spin transitions alone. Cycle tests are established quantum-information methods; this example is their simplest geometric interpretation.

A different operation is to start at \(|a\rangle\), project onto \(b\), then \(c\), then \(a\), retaining the successful branch:
$$P_aP_cP_b|a\rangle=\mathcal B_{abc}^*|a\rangle.$$
The operator on the right acts first. This conjugation is crucial. The ordered overlap product has phase \(+\arg\mathcal B\), whereas forward transport through the stated sequence has phase \(-\arg\mathcal B\). The unnormalized success amplitude has magnitude \(|\mathcal B|\); the success probability is its square, \(1/8\) in the octant example. Measuring only whether the projections succeed does not reveal the phase; observing the phase requires a coherent comparison with a reference.

**First contrast.** If \(a=b\), then \(\mathcal B_{aac}=p_{ac}\) is real and nonnegative. With nonorthogonal endpoints it has zero phase. A two-step return alone has no oriented triangle.

## 2.3 From discrete comparisons to continuous transport

Suppose we follow a smooth curve of rays represented locally by normalized kets \(|\psi(s)\rangle\). Differentiating normalization gives
$$\langle\psi|d\psi\rangle+\langle d\psi|\psi\rangle=0.$$
The first term is purely imaginary. Define the real one-form
$$\mathcal A=-i\langle\psi|d\psi\rangle.$$
A one-form assigns a number to a small displacement in parameter space; in coordinates \(\lambda^\mu\), it is \(\mathcal A_\mu d\lambda^\mu\). For a nearby state,
$$\langle\psi(s)|\psi(s+ds)\rangle=1+i\mathcal A_s ds+O(ds^2).$$
Thus the phase of a product of consecutive forward overlaps approaches the integral \(\int\mathcal A\). For a closed loop, include the final overlap with the initial representative, or use a periodic local representative. For a smooth loop lying in a patch with such a representative and a partition of vanishing mesh, the accumulated phase tends to \(+\oint\mathcal A\); the forward product of projections has the conjugate phase. This follows by expanding the logarithms of near-unit overlaps, with the sum of quadratic errors tending to zero. The limiting phase is modulo \(2\pi\).

Under a local rephasing \(|\psi'\rangle=e^{i\alpha}|\psi\rangle\),
$$\mathcal A'=\mathcal A+d\alpha.$$
Thus \(\mathcal A\) depends on the local representative. Its closed-loop phase is independent of any single-valued gauge factor (changes can be integer multiples of \(2\pi\)). If multiple patches are required, one must also include their transition phases.

We can alternatively choose a representative that changes only in the direction perpendicular to itself in Hilbert space:
$$\langle\psi_h|d\psi_h\rangle=0.$$
This is horizontal, or parallel, transport of the phase. Writing \(\psi_h=e^{i\alpha}\psi\) makes the condition \(d\alpha=-\mathcal A\) along the path. For a closed path in one gauge patch its final representative differs from the initial one by
$$\boxed{\gamma_h=-\oint\mathcal A\pmod{2\pi}.}$$
Our sign convention is deliberate: many texts call \(i\langle\psi|d\psi\rangle=-\mathcal A\) the Berry connection. Here we retain the same \(\mathcal A\) as the forward-overlap phase and keep the horizontal phase's minus sign explicit.

For two distinct nonantipodal rays, choose their representatives so \(\langle a|b\rangle>0\). With angular distance \(\theta\) between their Bloch vectors, decompose \(b=\cos(\theta/2)a+\sin(\theta/2)v\) with \(v\) orthogonal to \(a\) and normalized. The curve
$$|\psi(s)\rangle=\cos(s/2)|a\rangle+\sin(s/2)|v\rangle,\quad 0\le s\le\theta$$
is normalized and obeys \(\langle\psi|\partial_s\psi\rangle=0\). In the orthonormal basis \(a,v\), its Bloch coordinates are \((\sin s,0,\cos s)\), so it follows a shortest great-circle arc. Each horizontal edge therefore ends in the phase-adjusted endpoint with positive overlap. Combining the three edges produces the horizontal phase \(-\arg\mathcal B_{abc}\). Antipodal endpoints have zero overlap and no unique shortest arc, so this construction excludes them. Coincident endpoints use a constant edge. This proves the discrete-to-continuous connection for geodesic triangles without importing a solid-angle formula.

## 2.4 Differentiate the connection: curvature and solid angle

Use spherical coordinates for the Bloch vector and the normalized north-patch spinor
$$\mathbf n=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta),\qquad
|\psi_N\rangle=\begin{pmatrix}\cos(\theta/2)\\e^{i\phi}\sin(\theta/2)\end{pmatrix}.$$
Direct differentiation yields
$$\langle\psi_N|\partial_\theta\psi_N\rangle=0,\qquad
\langle\psi_N|\partial_\phi\psi_N\rangle=i\sin^2(\theta/2).$$
Therefore
$$\mathcal A_N=\sin^2(\theta/2)d\phi.$$
For a real one-form \(A=A_\theta d\theta+A_\phi d\phi\), its exterior derivative is \(dA=(\partial_\theta A_\phi-\partial_\phi A_\theta)d\theta\wedge d\phi\). Here the wedge acts on parameter-space displacements, not on the physical spatial basis vectors. This antisymmetric derivative measures the oriented small-loop circulation per coordinate area, as follows from the elementary two-dimensional circulation theorem.

Applying it gives
$$\boxed{\mathcal F=d\mathcal A_N=\tfrac12\sin\theta\,d\theta\wedge d\phi.}$$
The same derivative of \(d\alpha\) vanishes for smooth \(\alpha\), so \(\mathcal F\) is gauge invariant. The spherical area element is \(\sin\theta\,d\theta\,d\phi\), obtained from the norm of the cross product of the two tangent derivatives of \(\mathbf n\). Stokes' theorem (the surface version of the circulation theorem) now gives
$$\gamma_h=-\frac{\Omega}{2}\pmod{2\pi},$$
where \(\Omega\) is the oriented solid angle of a spanning surface. Initially take a surface within the patch; patch changes or the complementary surface alter the integral by an integer multiple of \(2\pi\). This is a state-space phase, not a magnetic flux through ordinary space.

For a latitude \(\theta=\theta_0\) traversed with increasing \(\phi\) from 0 to \(2\pi\),
$$\oint\mathcal A_N=\pi(1-\cos\theta_0),\qquad
\gamma_h=-\pi(1-\cos\theta_0).$$
At the equator the phase is \(-\pi\); at \(\theta_0=\pi/3\) it is \(-\pi/2\). At the north pole the ray is constant and the phase is zero. The octant triangle of section 2.2 encloses oriented solid angle \(\pi/2\), as one eighth of the sphere. It gives \(\gamma_h=-\pi/4\), matching the forward projection calculation. Reversing orientation reverses the phase.

The phase calculated here is geometric, independent of traversal rate. Actual Hamiltonian evolution may add a dynamical phase. The computation does not assume that a given laboratory protocol automatically produces horizontal transport.

## 2.5 Second contrast: how can a flat rotor have curved phase?

This question connects directly to volume I. In the Pauli representation the north-patch rotor is
$$R_N=\begin{pmatrix}\cos(\theta/2)&-e^{-i\phi}\sin(\theta/2)\\e^{i\phi}\sin(\theta/2)&\cos(\theta/2)\end{pmatrix},$$
whose first column is \(\psi_N\). In GA this is
$$R_N=e^{-I e_3\phi/2}e^{-I e_2\theta/2}e^{+I e_3\phi/2}.$$
Use the left rotor derivative \(W_\mu=\widetilde R\,\partial_\mu R\), as distinguished from volume I's right derivative \((\partial_\mu R)\widetilde R\). Differentiate \(\widetilde R R=1\) to find \(\partial_\mu\widetilde R=-\widetilde R(\partial_\mu R)\widetilde R\). Commuting second coordinate derivatives then gives
$$\partial_\mu W_\nu-\partial_\nu W_\mu+[W_\mu,W_\nu]=0.$$
The full connection is flat wherever a smooth local rotor is defined. Each \(W_\mu\) is a bivector since it is even and reverse-odd.

Project onto \(I e_3\) in the fixed reference frame. Its coefficient is \(-i\langle +z|W_\mu|+z\rangle=-i\langle\psi|\partial_\mu\psi\rangle=\mathcal A_\mu\). The other two generators, \(I e_1,I e_2\), do not commute:
$$[I e_1,I e_2]=-2I e_3.$$
Projecting the flatness equation thus yields
$$\mathcal F_{\mu\nu}=-\bigl([W_\mu,W_\nu]\bigr)_{I e_3}.$$
The subscript on the right means the real coefficient of the bivector, not a grade projection. The noncommuting transverse terms have precisely the phase-direction component needed to cancel the derivative contribution before projection. Discarding them destroys that cancellation. For the north-patch section it is \(-\sin\theta/2\) in the theta-phi commutator.

The two mathematical objects answer different questions. The full rotor connection describes a change of representative in a three-generator rotation group. The projected one describes phase transport of a ray. Flatness of the former does not imply flatness of the latter.

## 2.6 The sphere cannot have one smooth choice of spinor

The north-patch ket has a phase-dependent limit at the south pole. Set
$$|\psi_S\rangle=e^{-i\phi}|\psi_N\rangle
=\begin{pmatrix}e^{-i\phi}\cos(\theta/2)\\\sin(\theta/2)\end{pmatrix}.$$
It is smooth at the south pole, but not the north pole. The north representative is smooth away from the south pole; for example its second component can be written \((n_x+i n_y)/\sqrt{2(1+n_z)}\), with first component \(\sqrt{(1+n_z)/2}\). The analogous south formula has the denominator \(\sqrt{2(1-n_z)}\). On their overlap,
$$\mathcal A_S=\mathcal A_N-d\phi,\qquad d\mathcal A_S=d\mathcal A_N.$$
The local curvatures agree even where no one phase convention works everywhere.

Integrate the curvature over the sphere:
$$\int_{S^2}\mathcal F=\tfrac12(2\pi)\int_0^\pi\sin\theta\,d\theta=2\pi.$$
Suppose a globally smooth normalized representative existed. Its globally defined one-form \(\mathcal A\) would give an exact curvature \(d\mathcal A\), whose integral on the closed sphere would vanish by Stokes. Contradiction. Thus no single globally smooth normalized ket (or corresponding reference rotor) can represent all pure spin directions. This is a topological obstruction to a global section of the Hopf bundle. In the present sign convention the normalized curvature flux is \(+1\); the opposite connection convention reverses it. It does not imply that a single ket cannot be chosen at any particular point.

## 2.7 One product for distance and orientation

We can now ask whether transition probabilities and phase curvature are independent mathematical structures. Let \(P=(1+\mathbf n)/2\) depend smoothly on parameters \(\lambda^\mu\). Define
$$Q_{\mu\nu}=\operatorname{tr}(P\,\partial_\mu P\,\partial_\nu P).$$
Since \(\partial_\mu P=\partial_\mu\mathbf n/2\), the same trace calculation as in section 2.1 gives
$$\boxed{Q_{\mu\nu}=\tfrac14\left[\partial_\mu\mathbf n\cdot\partial_\nu\mathbf n+i\mathbf n\cdot(\partial_\mu\mathbf n\times\partial_\nu\mathbf n)\right].}$$
This is the quantum geometric tensor in a pure-state two-level system. To connect to conventional notation, differentiate \(P=|\psi\rangle\langle\psi|\): \((\partial_\mu P)|\psi\rangle=(1-P)|\partial_\mu\psi\rangle\). By taking the adjoint on the other factor,
$$Q_{\mu\nu}=\langle\partial_\mu\psi|(1-P)|\partial_\nu\psi\rangle.$$
The symmetric real part \(g_{\mu\nu}=\Re Q_{\mu\nu}\) gives the leading distinguishability between nearby rays. For a small real coordinate displacement \(d\lambda\),
$$1-p(\mathbf n,\mathbf n+d\mathbf n)=\tfrac14|d\mathbf n|^2+o(|d\lambda|^2)=g_{\mu\nu}d\lambda^\mu d\lambda^\nu+o(|d\lambda|^2).$$
In the first equality \(d\mathbf n\) denotes the first-order tangent increment; use the exact unit-vector chord formula \(1-p=|\mathbf n'-\mathbf n|^2/4\) to justify it. Differentiating \(\mathcal A_\mu=-i\langle\psi|\partial_\mu\psi\rangle\) gives
$$\mathcal F_{\mu\nu}=2\Im Q_{\mu\nu}=\tfrac12\mathbf n\cdot(\partial_\mu\mathbf n\times\partial_\nu\mathbf n).$$
The removed parallel term in \(Q\) is real because each normalized-ket inner product \(\langle\psi|\partial_\mu\psi\rangle\) is purely imaginary.

For two parameters \(u,v\), both tangent derivatives are perpendicular to unit \(\mathbf n\). Their cross product is parallel to \(\mathbf n\) (or zero). Thus the elementary area identity gives
$$\boxed{\mathcal F_{uv}^2=4(g_{uu}g_{vv}-g_{uv}^2).}$$
The local metric determines the magnitude, but not orientation, of the curvature in this pure-qubit setting. The spherical example has \(g_{\theta\theta}=1/4,\ g_{\phi\phi}=\sin^2\theta/4,\ g_{\theta\phi}=0\). The determinant identity holds also at a rank-deficient parameterization, where both sides vanish. It does not hold as an equality for arbitrary higher-dimensional pure states, and mixed-state geometry needs separate definitions.

The triple-projector formula and this local formula are two scales of the same construction. A small triangle based at \(\mathbf n\) with vertices displaced by \(\delta u,\delta v\) has \(\Im\mathcal B=\mathbf n\cdot(\partial_u\mathbf n\times\partial_v\mathbf n)\delta u\delta v/4+o(\epsilon^2)\) when both displacements are \(O(\epsilon)\). Since the real part tends to one, its forward-overlap phase is \(\mathcal F_{uv}\delta u\delta v/2+o(\epsilon^2)\). The factor \(1/2\) is the triangular rather than rectangular area. Thus orientation in a finite comparison becomes curvature density in the infinitesimal limit.

## Six core exercises

1. Prediction: calculate \(\mathcal B\) for \(e_3,e_1,\pm e_2\), all pair probabilities, and the phase and success probability of forward successive projections. What information is missing from the success probabilities?
2. Derivation: expand three projectors, obtain the scalar and pseudoscalar trace formula, prove rephasing invariance and the imaginary-part-squared identity. Explain what changes under an improper reflection.
3. Translation: calculate the north-patch phase connection, curvature and horizontal phase of a latitude at \(\theta=\pi/3\). Explain how the phase changes for reverse traversal and under a periodic gauge.
4. Counterexample: use the left rotor derivative to prove flatness of the full form, and explain why projection onto \(I e_3\) does not preserve it. Give the explicit noncommuting bracket.
5. Assumption check: derive the south-patch connection from its transition phase, prove the global section obstruction, and explain why orthogonal rays are excluded from the three-state phase construction.
6. Transfer: derive \(Q_{uv}\) from the projector, show the local metric-curvature equality, and calculate both quantities for coordinates \((u,v)=(\theta,2\phi)\), i.e. the state family \(\mathbf n(u,v)=(\sin u\cos(v/2),\sin u\sin(v/2),\cos u)\). Repeat the sign reasoning for the reflected family with \(\phi=-v/2\). What happens at a coordinate pole?

[Worked solutions](solutions/02-phase-solutions.md). The next chapter uses an operator square to connect geometric multiplication to spin dynamics. Chapter 4 will revisit the symmetric/antisymmetric split in the setting of uncertainty.

## References and status

- M. V. Berry, Quantal phase factors accompanying adiabatic changes, Proc. R. Soc. A 392 (1984), https://doi.org/10.1098/rspa.1984.0023.
- S. Chaturvedi et al., Bargmann invariants, null phase curves, and a theory of the geometric phase, Phys. Rev. A 67, 042114 (2003), https://doi.org/10.1103/PhysRevA.67.042114. Direct precedent for an invariant-first formulation of geometric phase.
- M. Oszmaniec, D. J. Brod and E. F. Galvão, Measuring relational information between quantum states, and applications, New J. Phys. 26, 013053 (2024), https://doi.org/10.1088/1367-2630/ad1a27. Direct precedent for cycle tests and relational information.
- Experimental measurement of the quantum geometric tensor using coupled qubits in diamond, Natl. Sci. Rev. 7, 254–260 (2020), https://doi.org/10.1093/nsr/nwz193. Includes the two-level metric and curvature.

The mechanisms and identities here are established or elementary specializations. The pedagogical sequence is the intended contribution. No research novelty or educational efficacy claim follows from the [symbolic checks](check_q3.py).
