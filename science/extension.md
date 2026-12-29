# When can a measurement record save one interval?

## Scope

The [pulse simulation](three.md) matches three intervals of pure dephasing on a fixed schedule for a maximally mixed bath. Its argument uses unitality between intervals. Here an experimenter can keep intermediate outcomes, reprepare the probe, use reference systems and apply arbitrary instruments, including conditioning on earlier records. The null hypothesis draws a sequence of probe channels before the trial, independently of the experimenter's choices, with arbitrary correlations between intervals. A single law must reproduce all programs on the chosen grid. A controller that observes the probe and adjusts later noise is excluded.

Let the bath be one initially independent qubit in I/2. After removing scalar phases, the two conditional bath unitaries on probe states 0 and 1 are

    V(t) = exp(−i b t f·σ),     U(t) = exp(−i a t e·σ),

for unit three-vectors e,f, positive a,b and Pauli vector σ. The corresponding Bloch rotation speeds are 2a and 2b. Scalar phases only give deterministic probe phases, which can be absorbed into the controls and the null.

**Minimum number of free intervals on one chosen grid.** For nonparallel axes, three suffice and are necessary when a ≠ b. Four suffice and are necessary when a = b. For commuting generators, including a zero speed, a common eigenbasis supplies a classical history at all lengths. The result is about the existence of a distinguishing grid. Special resonant grids can carry no signal.

## 1. An endpoint test for a given grid

Use durations t₁,t₂,t₃ and denote the corresponding blocks by V_j,U_j. Resolve the initial I/2 in eigenvectors p_i of V₁† U₁, with phases z_i. Conditional on i, interval one acts on the probe by diag(1,z_i) and leaves the bath in s_i = V₁ p_i, an eigenvector of U₁ V₁†. Use eigenvectors r_k of V₃† U₃ with phases w_k to trace out the bath in the final orthonormal basis V₃ r_k. Between these endpoint phases the middle interval contributes the diagonal operator

    diag(x_ki,y_ki),    x_ki = ⟨r_k| V₂ |s_i⟩,    y_ki = ⟨r_k| U₂ |s_i⟩.

Precisely, place this operator between the intervening Kraus operators, put the two phase gates at the ends and multiply the amplitude by 1/√2. Sum the resulting CP contributions over i,k and the instrument Kraus labels. This expansion holds on each recorded branch, with identities on any carried memory. It follows directly by resolving the initial mixture and final trace. No measurement on the bath is required.

If |x_ki| = |y_ki| for all i,k, sample (i,k) with probability |x_ki|²/2 and use middle phase y_ki/x_ki, skipping zero weights. Unitarity makes the probabilities sum to one. This reproduces all recorded branches with a single classical phase law. For two intervals the corresponding middle factor is the scalar ⟨r_k|s_i⟩, where r_k now refers to the second interval. Thus two always have a classical simulation. A scalar relative unitary at either end of a three-interval schedule leaves only a deterministic phase there and reduces the problem to two intervals, since the initial bath is maximally mixed and the final one is discarded.

Suppose instead the two outer relative unitaries have distinct eigenvalues and some moduli differ. Prepare plus in the first interval. Record a projection onto the vector orthogonal to diag(1,z_j)|+⟩ for j ≠ i. That event has positive probability and prepares the bath in s_i. Prepare a fresh probe in 0 or 1 for the second interval. Discard it and prepare plus for the last interval. In the selected branch the last probe is a mixture of diag(1,w_k)|+⟩ with probabilities |x_ki|² or |y_ki|² depending on the middle choice. The two pure states are distinct, and changing a probability changes the mixture. A transverse quadrature separates the two outputs.

For a preselected channel history, the first record only updates a posterior on that history. An independently chosen middle input followed by a full discard cannot change this posterior or affect the final fresh input. Thus a difference of the joint record and final readout statistics rejects the whole null. The test never conditions on an unreported middle outcome.

## 2. The rotations decide the moduli

For a duration t write x = at, y = bt, abbreviate s_x = sin x, c_x = cos x and similarly for y. Put

    X = s_x s_y e×f,     H = s_x c_y e − c_x s_y f,
    n = H+X,             m = H−X.

Pauli multiplication gives V†U and UV† with vector coefficients n and m respectively in the convention scalar I − i vector·σ. Thus the first postselected direction is ±m(t₁)/‖m(t₁)‖ and the last analysis direction is ±n(t₃)/‖n(t₃)‖.

When a = b, both directions for every duration are perpendicular to e+f. A rotation by π about e+f exchanges the two axes and negates both endpoint directions. Conjugating the middle rotation by that symmetry therefore preserves their transition probabilities. This gives equal moduli on **all** three-interval grids, including unequal durations, with scalar endpoints handled separately. Four intervals suffice by the [four-interval witness](witness.md) since the two bath generators do not commute.

When a ≠ b choose all three durations equal to t. Let R_e and R_f be the middle rotations by 2x and 2y. For positive endpoint signs the probability difference, input 1 minus input 0, is

    n·(R_e−R_f)m / (2 ‖n‖ ‖m‖).

To compute its numerator set C = ‖e×f‖². Rodrigues' formula yields

    n·R_e m = ‖H‖²−‖X‖² − 2s_x² (‖e×H‖²−‖X‖²)
               + 2 sin(2x) (e×H)·X.

Here e×H = −c_x s_y e×f and f×H = −s_x c_y e×f. Subtracting the analogous f expression gives

    n·(R_e−R_f)m = −8(c_x²−c_y²) s_x² s_y² C.

This is nonzero for all sufficiently small positive t. Then X is nonzero and both endpoint relative unitaries have distinct phases. The record test applies. No claim of an optimal shot count is needed for the distinction.

## Checks and comparison

The [related work](../references/RELATED_WORK.md) and the [multiple-grid discussion](three.md#what-changes-if-the-grid-changes) distinguish a common stochastic process across different schedules from a preselected channel history on just one. Here the equal-speed obstruction is an exact identity for arbitrary instruments on one schedule. It depends on the two-dimensional maximally mixed bath and pure dephasing.

Run `python verification/check_extension.py` with NumPy to compare the formula to direct two-spin unitaries, including unequal grids for the symmetric case.
