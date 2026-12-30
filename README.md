# Four intervals expose hidden bath dynamics

**Can a fluctuating classical field explain every experiment on a noisy probe?** A single qubit can give exactly the same data as a classical field in every three-interval experiment on a fixed schedule. A fourth interval can reveal a signal of magnitude one.

The four-interval guarantee holds more generally for finite systems coupled to a finite, initially maximally mixed bath by a time-independent Hamiltonian. Four equal intervals of a suitably chosen length suffice whenever no fixed bath basis reduces the evolution to a random choice of system Hamiltonian. The qubit example makes four the smallest uniform bound.

## What if the bath starts polarized?

A nonzero initial polarization cuts the shortest distinguishing grid to two intervals for unequal speeds. At equal speeds two suffice if the polarization has a component along the sum of the two unit axes. A nonzero polarization perpendicular to that sum requires three. The [classification and complete two-interval simulation](science/polarization.md) cover nonparallel axes, freely chosen durations and arbitrary recorded instruments. See the [matrix experiments](verification/check_polarization.py).

## When can a measurement record save one interval?

For a maximally mixed bath qubit with noncommuting conditional dephasing Hamiltonians, [an intermediate record distinguishes unequal rotation speeds](science/extension.md) in three intervals on one chosen timing grid. Equal speeds still require four intervals even with arbitrary adaptive instruments. The earlier three-interval simulation for unitary pulses applies at both speeds.

[Worked exercise](learning/MILESTONES.md) · [Finite check](verification/check_extension.py)

## The experiment

Prepare one of two opposite inputs. Let the system interact with the bath for four equal intervals. In the three gaps apply a rotation, a random pulse and the inverse rotation. Make a single final measurement. Repeat to compare the mean readouts for the two inputs.

For a qubit the middle pulse is chosen uniformly from I, X, Y and Z. Averaged over runs, this erases all information in the probe. A signal can still return through the bath.

| What generated the noise? | Half the difference of the mean readouts |
| --- | --- |
| A preselected random sequence of channels, even with time correlations | Exactly zero |
| Noncommuting bath coupling operators | A suitable signal starts at fourth order in time |
| Commuting couplings with a bath drift that rotates them | A suitable signal starts at sixth order |
| [Two spins at the optimal example time](science/spin.md) | −1 |

For commuting couplings rotated by the bath drift, a classical random Hamiltonian matches every pulse program through fifth order in time. The sixth power is therefore sharp for the best single-run separation. The number of trials needed to see it depends on the Hamiltonian.

The classical model draws its noise history independently of the input and pulses. A controller that learns something about the probe and uses feedback lies outside this test. The three-interval lower bound concerns **one common timing grid**. Comparing multiple schedules against one continuous classical field changes the question.

## Read the result

- [Model and theorem](science/model.md) · [Four-interval proof](science/witness.md) · [Exact three-interval simulation](science/three.md)
- [Sensitivity and shot cost](science/sensitivity.md) · [Why sixth order is unavoidable](science/approximation.md) · [Worked spin experiment](science/spin.md)
- [Start with the experiment](learning/TUTORIAL.md) · [Learning map](learning/MILESTONES.md) · [Review article bridge](learning/BRIDGE.md)
- [Closest results](references/RELATED_WORK.md) · [Bibliography](references/references.bib) · [Machine-readable guide](llms.txt)

## Reproduce the checks

From the repository root with Python 3, NumPy and SciPy, run

```bash
python3 -B verification/check.py
python3 -B verification/moments.py
```

The [verification guide](verification/README.md) explains how the checks compare complete matrix evolution with the classical simulation, spin formula and short-time predictions. Small examples complement the proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
