# What is already known and what four intervals add

A classical common cause chooses an entire channel sequence in advance. A classical memory may instead acquire a record during the experiment. [Taranto et al., Definition 3 and Theorem 1](https://arxiv.org/abs/2307.11905v2) distinguish these classes. The [protocol](../science/witness.md) tests the former. It does not establish temporal entanglement or the inability of every adaptive classical simulator to reproduce a particular four-slot data set.

## The Hamiltonian question

[Goswami et al., Theorem 1 and Conjecture 1](https://arxiv.org/abs/2412.01998v2) give a common bath basis as a sufficient condition and ask for a converse for static Hamiltonians generating common-cause processes at all probing times. Here the bath state is specified, maximally mixed and initially uncorrelated. The [theorem](../science/model.md) gives a converse in this setting even with only unitary controls on four equal intervals and one final measurement. An unused bath sector in a different initial-state model need not be observable.

[Hamiltonian Quantum Memory](https://github.com/GoGoKo699/Hamiltonian-Quantum-Memory/blob/07c4bab22fad1c8f0ad19c9794d943402c0417b3/science/classical_boundary.md) already gives a controlled-basis criterion with a broader class of simulators, ancillary-assisted interventions and no common bound on the horizon. Its proof uses controllable factors and quantum storage. That classification leaves open what a bounded sequence of unitary pulses alone can reveal. Here we give a pulse sequence, prove its finite-depth sufficiency and construct an exact shorter simulation.

## Information across a break

[Milz and Modi, Sections V.D and VI.A](https://arxiv.org/abs/2012.01894v2) describe multi-time statistics and causal breaks. [Budini, Eqs. (4)–(7)](https://doi.org/10.1103/PhysRevA.103.012221) uses successive measurements and random preparation to test information exchange. [White, Modi and Hill](https://arxiv.org/abs/2210.15333v2) implement a depolarizing break by averaging unitaries. We use that established operation. The paired outer rotations turn the return signal into a signed squared norm at leading order. This yields a guarantee for every noncontrolled Hamiltonian in the stated model.

[White et al., Fig. 5 and Appendix A](https://doi.org/10.22331/q-2025-04-08-1695) develop witnesses using unitary sequences and final readout. The [spin calculation](../science/spin.md) checks their Eqs. (29)–(30) against this common-cause test. A common bath eigenbasis of the full generator suffices. Diagonalizing only the coupling can miss a noncommuting bath drift.

[Quantum Collision Memory Readout](https://github.com/GoGoKo699/Quantum-Collision-Memory-Readout/blob/960dc14e9963d6eda8665358ebe3648c584e96a6/science/model.md) uses partial swaps and a middle measurement or reset to infer a bath channel. Its signals concern memory under that specific interaction. Our lower bound concerns how much purely unitary data on one grid can be explained by a single distribution.

## Why correlation order alone is insufficient

[Wang, Chen and Liu](https://arxiv.org/abs/2009.10429) use higher correlations to single out a quantum target. [Wu et al., Fig. 1d and pp. 3–4](https://arxiv.org/abs/2206.05883) isolate a fourth-order pathway and identify an obstruction to certain third-order pathways with single-spin rotations. An inaccessible correlation does not imply a positive probability model for all finite pulse programs. The [three-interval construction](../science/three.md) gives such a model even at strong coupling. Correlation order and the power of short physical time are different quantities. The [classical approximation](../science/approximation.md) matches all terms through fifth order in time in the commuting-coupling regime.

[Sakuldee and Cywiński, Proposition 3](https://arxiv.org/abs/2111.14694) study consistency of repeated projective results under different measurement histories. Intermediate measurements and the quantifier over initial bath states are consequential differences. The present lower bound permits one terminal measurement on a common grid.

These comparisons identify the ingredients used and the scope of the claims. The [bibliography](references.bib) gives the corresponding records.
