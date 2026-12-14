# Quantum volume v1.0.0: final mathematical and teaching audit

Date: 2026-12-13, America/New_York.

## Scope and baseline

The bounded course contains a reader entrance, seven core chapters, 42 worked exercise solutions, a convention reference, and one integrated capstone with six closing answer checks. This is internal mathematical and editorial review, not external peer review or a measurement of learning outcomes.

Starting quantum commit: 2f8ddac111d27f75dc6d0115dac4cb75680071c8; tree: 25274f1bdff9e5180aea80576b6bef0c86e33934. All 129 baseline files matched their remote Git blob hashes before editing: 31 quantum and 98 electromagnetism files. Main remained at ca9d22f5cf841b15b56538ad7683262a8f0ca18d.

The [edition route](../edition/route.json) declares the complete reading order. The research seed and audit logs remain outside that path.

## Full-volume review: PASS

A separate reviewer read the actual seven chapters, all 42 solutions, the full convention reference, the reader guide, the capstone and all six closing answers. No unresolved mathematical, physical or pedagogical correction remained. Each core chapter has its promised guiding question, worked anchor, two contrasts and six matching solution sections.

| Area | Verified boundary |
|---|---|
| State geometry | Euclidean versus spacetime reverse; even rotor, right phase and left rotation; pure projector versus mixed density |
| Phase | Ordered-overlap and horizontal-transport signs; zero-overlap exceptions; Berry convention and metric factors |
| Operator squares | Signed charge and SI units; Pauli magnetic sign; stated Hamiltonian and Dirac/low-energy restrictions |
| Uncertainty | Full covariance-plus-commutator bound; mixed-state proof; equality and zero-variance cases; physical spin factors |
| Evolution | Spectral preservation versus energy conservation; active/Heisenberg signs; pure projective speed versus mixed-state motion |
| Composition | Tensor indices and shared complex structure; partial trace; concurrence assumptions; separable counterexamples |
| Connections | Native right phase versus central imaginary unit; curvature/Jacobi identities; holonomy and twisted domains |
| Kinetic geometry | Electromagnetic/Berry sign; exact derivative-norm split; additional conditions for projected dynamics |

Chapter 7's stale completion sentence was replaced by capstone navigation. The reader guide marks chapter 2's controlled comparison as an operational preview of chapter 6's composition formalism. Its chapter-1 route row explicitly names quotienting phase, dephasing and ensemble averaging.

## Capstone physics review: PASS

The proposed capstone was derived independently. Separate physics and whole-volume reviewers then read the actual text and convention appendix. They checked normalization and periodic domains; the rotor and local direction; partial trace, purity, concurrence and uncertainty; phase signs; direct and geometric energy; current; exact evolution; energy variance; the perpendicular Hamiltonian residual and finite-time departure from a fixed ray; and all six closing answers.

Two endpoint qualifications were adopted and read back: the Bloch direction winds only for \(0<\theta<\pi\), with constant directions at the poles; and the mixture contrast uses that interior range, with coincident pure product preparations at the endpoints. No equation or check target changed. The final physics verdict is PASS.

The identity \(\mathcal C^2=\mathcal U_{XY}=2(1-\mathcal P_{\rm spin})=4W_{\rm geom}/(E_*w^2)\) is restricted to the declared pure helical family with distinct orbital modes. The \(w=0\) case is recalculated before reduction. A separable mixture reproduces the listed reduced spin, energy and current observations, so those observations alone do not certify entanglement.

At \(\alpha=n+w/2\), all mixing angles have total energy \(E_*w^2/4\), redistributed between mean-momentum and metric terms. A stationary member does not make the entire fixed-ray family invariant. These degenerate states are ground states only for \(|w|=1\). The text therefore does not infer a universal energy-entanglement law.

## Exact suite: all nine scripts passed

The author read the separately written capstone script and ran it with all eight existing scripts. All returned code zero. [verification-v1.0.0.txt](verification-v1.0.0.txt) preserves their observed outputs and script SHA256 hashes.

| Script | Scope | Grouped checks |
|---|---|---:|
| check_q1.py | Preserved state/phase research seed | 42 |
| check_q2.py | Chapter 1 | 30 |
| check_q3.py | Chapter 2 | 36 |
| check_q4.py | Chapter 3 | 26 |
| check_q5.py | Chapter 4 | 23 |
| check_q6.py | Chapter 5 | 30 |
| check_q7.py | Chapter 6 | 41 |
| check_q8.py | Chapter 7 | 36 |
| check_capstone.py | Integrated capstone | 43 |
| **Total** | **Nine scripts** | **307** |

These are grouped check counts, not independent physical results; some identities recur. All are exact symbolic checks, without numerical tolerances or random sampling. Observed subprocess wall time totaled 13.720 seconds, including interpreter startup.

The capstone author run reported SymPy 1.14.0 and 2.047 seconds inside the script. Counts: 8 state/reduction/uncertainty, 7 GA/internal geometry, 8 energy/current/holonomy, 9 evolution/projection, 4 gauge/boundary and 7 limits/scope. The separate script author's first execution also passed. No mathematical change was needed to obtain either pass.

Written proofs carry general inequalities, global interpretations and domain arguments. Computation does not establish quantum postulates, experimental preparation, all self-adjoint domains, general mixed-state entanglement criteria, controlled adiabatic errors or teaching efficacy.

## Sources and originality

The primary Havel-Doran arXiv record and abstract were retrieved, confirming the geometric treatment of spinors, qubit composition and operations. Earlier chapter audits retain their detailed source comparisons. The published author-hosted Dalibard et al. review was retrieved; equations (7)-(9) and nearby adiabatic restrictions were inspected. They establish direct prior art for the internal-state connection and geometric scalar potential.

The Aharonov-Bohm primary record was retrieved; the original field-excluded phase discussion was already inspected for chapter 7. The Anandan-Aharonov primary record and abstract confirm the projective-path/energy-uncertainty connection. This course independently derives the metric normalization and explicit two-mode speed.

The capstone is an expository integration of established mechanisms and exact consequences of a stipulated model. No research-priority, new-law, experimental-performance or measured educational-effectiveness claim is made.

## Mathematical typography and assembly

PDF inspection found undelimited ASCII formulas in chapter 1, its solutions, chapter 2 solutions and the opening convention bullets. Targeted LaTeX normalization retained the calculations and answers. The parser also disables prose superscript/subscript interpretation.

The chapter-1 editor compared original and edited mathematics: all 16 original displays are byte-preserved, with one added display for the Pauli matrices. All six exercises remain. The normalized file has 158 mathematical nodes and zero prose superscript/subscript nodes or bare-math scan flags.

The solution-file reviewer retained all six solutions per file. Vector squares, reversion, roots, signs, traces, matrices and kets received mathematical notation. "Ordered triple product" became "ordered scalar triple product" where the original \(\pm1\) denoted orientation. Targeted Pandoc checks found 80 mathematical nodes in chapter 1 solutions and 64 in chapter 2 solutions, with zero prose superscript/subscript nodes or bare carets/underscores outside mathematics.

The [build manifest](../edition/build-manifest.json) records source/input hashes, ordered mathematical payloads, route and manuscript checksum. The builder rejects missing sources, broken links, duplicate anchors, wrong chapter/solution counts and altered mathematics. PDF export separately checks Pandoc's mathematical nodes. The edition verification record supplies final rendering and preservation evidence.

The completion boundary remains seven chapters, 42 solutions, the capstone, final audit and versioned assembly. Further errata need a concrete correction; another investigation or volume needs its own scope.
