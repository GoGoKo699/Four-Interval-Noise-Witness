# From a causal break to a four-interval measurement

Use Simon Milz and Kavan Modi, [*Quantum stochastic processes and quantum non-Markovian phenomena*, arXiv:2012.01894v2](https://arxiv.org/abs/2012.01894v2), published in [PRX Quantum 2, 030201 (2021)](https://doi.org/10.1103/PRXQuantum.2.030201). The page references below follow the preprint. The two passages explain how the laboratory's choices enter a multi-time experiment and how to tell whether information reaches the future through the environment.

## Reading the experiment as a process

Start with [Section V.D, pp. 40–42](https://arxiv.org/pdf/2012.01894v2#page=40). A process tensor accepts a sequence of operations and predicts the resulting statistics. Specifying a smaller collection of operations restricts what can be inferred. Here a program consists of an input sign, a rotation Q, a central pulse P, the inverse rotation and a terminal measurement. In the three-interval comparison the two rotations may instead be arbitrary and independent.

| In the review | In this experiment | Consequence |
| --- | --- | --- |
| Intervention times | A fixed grid with equal spacing for the witness | Vary the pulses while keeping the timing unchanged |
| Operations supplied to the process | Unitary maps on the probe alone | No hidden readout or auxiliary system is available |
| Multilinearity | Average over choices of the central pulse | The predicted mean equals that for the averaged map |
| Restricted reconstruction | One signed combination of terminal statistics | A violation is observable even without reconstructing the full process |

Try the map on the four Pauli matrices. The uniform conjugation average fixes the identity and annihilates X, Y and Z. Applied to the probe of a joint state it leaves the bath marginal untouched.

## Breaking the route through the probe

Read [Section VI.A, pp. 49–51, especially Fig. 27](https://arxiv.org/pdf/2012.01894v2#page=49). A causal break removes the route by which the probe itself could carry information from earlier times. The pulse average here implements a particular break with a fixed maximally mixed output. There is no intermediate outcome on which to condition. Keeping the central choice secret from the noise source matters.

A correlated random field can be non-Markovian. Its hidden history can link the two halves, yet it cannot learn the sign of a freshly randomized input. The [proof](../science/witness.md) conditions on the history before taking the difference. That is why nonzero contrast rejects this entire class while ordinary evidence of a temporal correlation would be inconclusive.

## The steps beyond the review

The review supplies the language of operations and breaks. The project supplies the matched outer rotations, the expansion in bath commutators and the [positive law for three intervals](../science/three.md). A further step is needed to interpret a small response. The [approximation](../science/approximation.md) constructs a common classical history that matches through degree five when the interaction coefficients commute. This explains a physical sensitivity limit without imposing a Gaussian model for the noise.

Continue to the [worked experiment](TUTORIAL.md) or use the [milestone map](MILESTONES.md) to follow the proof in order.
